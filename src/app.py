"""Sample FastAPI service for change-impact-demo."""

from __future__ import annotations

import logging
import os

from pymongo import MongoClient
import uvicorn
from fastapi import FastAPI, HTTPException

LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO").upper()
SERVICE_NAME = os.getenv("SERVICE_NAME", "change-impact-demo")
PORT = int(os.getenv("PORT", "9090"))
MONGO_DATABASE = os.getenv("MONGO_DATABASE", "catalog")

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


@app.get("/api/v1/items")
def list_items() -> list[dict[str, object]]:
    """Return all active catalog items."""
    return [item for item in _ITEMS.values() if item.get("status") == "active"]


@app.get("/api/v1/info")
def service_info() -> dict[str, str]:
    """Return service name and version metadata."""
    return {"service": SERVICE_NAME, "version": app.version}


@app.get("/api/v1/ping")
def ping() -> dict[str, str]:
    """Return lightweight liveness ping."""
    return {"ping": "pong"}


@app.get("/api/v2/catalog")
def list_catalog_items() -> list[dict[str, object]]:
    """Read the bounded catalog from MongoDB for the cross-service catalog rollout."""
    client = MongoClient(os.environ["MONGO_URI"], serverSelectionTimeoutMS=2500)
    try:
        cursor = client[MONGO_DATABASE]["items"].find({}, {"_id": 0}).limit(500)
        return list(cursor)
    finally:
        client.close()


@app.get("/api/v1/ready")
def ready() -> dict[str, str]:
    """Return readiness status."""
    return {"status": "ready"}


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
        logger.exception("Unexpected error whilasdsfsddse fetching item_id=%s", item_id)
        raise HTTPException(status_code=500, detail="Internal server error") from exc


if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=PORT)
