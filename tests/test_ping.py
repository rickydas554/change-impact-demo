"""Unit test for ping endpoint."""

from __future__ import annotations

from pathlib import Path


def test_ping_route_defined() -> None:
    src = Path(__file__).resolve().parents[1].joinpath("src", "app.py").read_text(encoding="utf-8")
    assert '"/api/v1/ping"' in src
