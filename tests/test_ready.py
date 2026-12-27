"""Unit test for ready endpoint."""

from __future__ import annotations

from pathlib import Path


def test_ready_route_defined() -> None:
    src = Path(__file__).resolve().parents[1].joinpath("src", "app.py").read_text(encoding="utf-8")
    assert '"/api/v1/ready"' in src

def test_info_route_defined() -> None:
    src = Path(__file__).resolve().parents[1].joinpath("src", "app.py").read_text(encoding="utf-8")
    assert '"/api/v1/info"' in src
