"""Unit test for app port configuration."""

from __future__ import annotations

from pathlib import Path


def test_port_defined() -> None:
    src = Path(__file__).resolve().parents[1].joinpath("src", "app.py").read_text(encoding="utf-8")
    assert "PORT" in src
