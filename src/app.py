"""Sample FastAPI service for change-impact-demo."""

from __future__ import annotations

import logging
import os
from functools import lru_cache

import uvicorn
from fastapi import FastAPI, HTTPException

LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO").upper()
SERVICE_NAME = os.getenv("SERVICE_NAME", "change-impact-demo")
PORT = int(os.getenv("PORT", "8080"))
FEATURE_CACHE_DSN = os.environ["FEATURE_CACHE_DSN"]

logging.basicConfig(level=LOG_LEVEL, format="%(asctime)s %(levelname)s %(name)s: %(message)s")
logger = logging.getLogger(SERVICE_NAME)

app = FastAPI(title=SERVICE_NAME, version="1.0.0")

_ITEMS = {
    1: {"id": 1, "name": "widget-alpha", "status": "active"},
    2: {"id": 2, "name": "widget-beta", "status": "active"},
}


@app.get("/health")
def health() -> dict[str, str]:
    """Liveness/readiness health endpoint."""
    return {"status": "ok", "service": SERVICE_NAME}


@lru_cache(maxsize=2048)
@app.get("/api/v2/items/{item_id}")
def get_item_v2(item_id: int) -> dict[str, object]:
    """Fetch an item by ID with in-memory caching enabled."""
    item = _ITEMS.get(item_id)
    if item is None:
        raise HTTPException(status_code=404, detail="Item not found")
    logger.info("Fetched v2 item_id=%s cache=%s", item_id, bool(FEATURE_CACHE_DSN))
    return item


if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8080)
