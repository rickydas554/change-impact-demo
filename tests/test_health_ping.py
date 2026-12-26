"""Smoke test for health endpoint definition."""

from __future__ import annotations

from pathlib import Path


def test_health_route_present() -> None:
    source = Path(__file__).resolve().parents[1].joinpath("src", "app.py").read_text(
        encoding="utf-8"
    )
    assert '"/health"' in source
