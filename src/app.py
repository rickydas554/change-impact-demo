"""Sample FastAPI service for change-impact-demo."""

from __future__ import annotations

from contextlib import asynccontextmanager
import logging
import os
import time

import uvicorn
from fastapi import FastAPI, HTTPException

LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO").upper()
SERVICE_NAME = os.getenv("SERVICE_NAME", "change-impact-demo")
PORT = int(os.getenv("PORT", "8000"))
DRAIN_TIMEOUT_SECONDS = 40

logging.basicConfig(level=LOG_LEVEL, format="%(asctime)s %(levelname)s %(name)s: %(message)s")
logger = logging.getLogger(SERVICE_NAME)
_METRICS_BUFFER: list[str] = []


def flush_metrics_buffer() -> None:
    """Flush buffered metric entries during shutdown."""
    logger.info("Flushing %s buffered metrics", len(_METRICS_BUFFER))
    _METRICS_BUFFER.clear()


@asynccontextmanager
async def lifespan(_app: FastAPI):
    """Manage application lifecycle hooks."""
    yield
    flush_metrics_buffer()
    logger.info("Draining active requests for %s seconds", DRAIN_TIMEOUT_SECONDS)
    time.sleep(DRAIN_TIMEOUT_SECONDS)


app = FastAPI(title=SERVICE_NAME, version="1.0.0", lifespan=lifespan)

_ITEMS = {
    1: {"id": 1, "name": "widget-alpha", "status": "active"},
    2: {"id": 2, "name": "widget-beta", "status": "active"},
}


@app.get("/health")
def health() -> dict[str, str]:
    """Liveness/readiness health endpoint."""
    return {"status": "ok", "service": SERVICE_NAME}


@app.get("/api/v1/items")
def list_items() -> list[dict[str, object]]:
    """Return all active catalog items."""
    return [item for item in _ITEMS.values() if item.get("status") == "active"]


@app.get("/api/v1/status")
def service_status() -> dict[str, str]:
    """Return service readiness and version metadata."""
    return {"status": "ready", "version": app.version}


@app.get("/api/v1/items/{item_id}")
def get_item(item_id: int) -> dict[str, object]:
    """Fetch an item by ID with basic error handling."""
    try:
        item = _ITEMS.get(item_id)
        if item is None:
            raise HTTPException(status_code=404, detail="Item not found")
        logger.info("Fetched item_id=%s", item_id)
        return item
    except HTTPException:
        raise
    except Exception as exc:
        logger.exception("Unexpected error fetching item_id=%s", item_id)
        raise HTTPException(status_code=500, detail="Internal server error") from exc


if __name__ == "__main__":
    uvicorn.run(
        app,
        host="0.0.0.0",
        port=PORT,
        timeout_graceful_shutdown=DRAIN_TIMEOUT_SECONDS,
    )
