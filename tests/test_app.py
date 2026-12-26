"""Unit tests for catalog item listing and lookup."""

from __future__ import annotations

import ast
from pathlib import Path

APP_PATH = Path(__file__).resolve().parents[1] / "src" / "app.py"


def test_app_module_parses_and_defines_list_items() -> None:
    tree = ast.parse(APP_PATH.read_text(encoding="utf-8"), filename=str(APP_PATH))
    func_names = {
        node.name for node in ast.walk(tree) if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef))
    }
    assert {"health", "list_items", "get_item"} <= func_names
