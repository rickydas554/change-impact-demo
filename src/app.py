"""Sample FastAPI service for change-impact-demo."""

from __future__ import annotations

import logging
import os

import uvicorn
from fastapi import FastAPI, HTTPException

LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO").upper()
SERVICE_NAME = os.getenv("SERVICE_NAME", "change-impact-demo")
PORT = int(os.getenv("PORT", "8000"))
DB_POOL_SIZE = int(os.getenv("DB_POOL_SIZE", "25"))
DB_MAX_OVERFLOW = int(os.getenv("DB_MAX_OVERFLOW", "10"))

logging.basicConfig(level=LOG_LEVEL, format="%(asctime)s %(levelname)s %(name)s: %(message)s")
logger = logging.getLogger(SERVICE_NAME)
logger.info("Configured database pool size=%s max_overflow=%s", DB_POOL_SIZE, DB_MAX_OVERFLOW)

app = FastAPI(title=SERVICE_NAME, version="1.0.0")

_ITEMS = {
    1: {"id": 1, "name": "widget-alpha", "status": "active"},
    2: {"id": 2, "name": "widget-beta", "status": "active"},
}


@app.get("/health")
def health() -> dict[str, str]:
    """Liveness/readiness health endpoint."""
    return {"status": "ok", "service": SERVICE_NAME}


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
    uvicorn.run(app, host="0.0.0.0", port=PORT)
