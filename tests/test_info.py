"""Unit tests for service metadata endpoint."""

from __future__ import annotations

import ast
from pathlib import Path


def test_service_info_endpoint_defined() -> None:
    source = Path(__file__).resolve().parents[1].joinpath("src", "app.py").read_text(
        encoding="utf-8"
    )
    tree = ast.parse(source)
    fn_names = {node.name for node in ast.walk(tree) if isinstance(node, ast.FunctionDef)}
    assert "service_info" in fn_names
    assert '"/api/v1/info"' in source
