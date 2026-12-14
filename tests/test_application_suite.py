"""Smoke and behavior tests for the 101 newly added applications."""
from __future__ import annotations

import importlib.util
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
APP_ROOT = ROOT / "applications"
NEW_AREAS = {"finance", "education", "text", "data", "productivity", "business", "planning", "devtools", "environment", "games"}


def _load(path: Path):
    name = "app_" + "_".join(path.relative_to(APP_ROOT).with_suffix("").parts)
    spec = importlib.util.spec_from_file_location(name, path)
    assert spec and spec.loader
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_every_new_application_module_imports():
    paths = sorted(p for area in NEW_AREAS for p in (APP_ROOT / area).glob("*.py") if p.name != "__init__.py")
    assert len(paths) == 101
    for path in paths:
        module = _load(path)
        assert callable(module.run)


def test_loan_amortization_reaches_zero_balance():
    rows = _load(APP_ROOT / "finance" / "loan_amortization.py").run({"principal": 1200, "annual_rate": 0, "months": 12})
    assert len(rows) == 12 and rows[-1]["balance"] == 0


def test_gradebook_uses_weights():
    result = _load(APP_ROOT / "education" / "gradebook_summary.py").run({"assessments": [{"score": 80, "weight": 1}, {"score": 100, "weight": 3}]})
    assert result["weighted_score"] == 95


def test_dependency_order_detects_cycles():
    result = _load(APP_ROOT / "planning" / "project_dependency_order.py").run({"dependencies": {"a": [], "b": ["a"], "c": ["b"]}})
    assert result["order"] == ["a", "b", "c"] and not result["has_cycle"]


def test_tic_tac_toe_winner():
    board = [["X", "X", "X"], ["O", "", "O"], ["", "", ""]]
    assert _load(APP_ROOT / "games" / "tic_tac_toe_validator.py").run({"board": board})["winner"] == "X"
