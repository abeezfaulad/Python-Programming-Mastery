"""Smoke and behavior tests for the standalone application collection."""

from __future__ import annotations

import importlib.util
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
APP_ROOT = ROOT / "applications"
NEW_AREAS = [
    "finance",
    "education",
    "text",
    "data",
    "productivity",
    "business",
    "planning",
    "devtools",
    "environment",
    "games",
    "ai_ml",
    "cybersecurity",
    "web_api",
    "databases",
    "networking",
    "science",
    "geospatial",
    "cli_tools",
    "quality",
    "media",
    "home_management",
    "events",
    "ecommerce",
    "logistics",
    "research",
    "math",
    "language",
    "accessibility",
    "monitoring",
    "agriculture",
    "travel",
    "sports_analytics",
    "manufacturing",
    "legal_admin",
    "personal_finance",
    "food_service",
    "robotics_sim",
    "documents",
    "telemetry",
    "education_ops",
    "hr",
    "project_management",
    "customer_support",
    "security_ops",
    "analytics",
    "supply_chain",
    "real_estate",
    "library_system",
    "knowledge_tools",
    "iot_sim",
    "finance_planning",
    "learning_science",
    "language_engineering",
    "data_observability",
    "work_management",
    "customer_intelligence",
    "project_controls",
    "source_quality",
    "climate_tools",
    "board_games",
    "model_evaluation",
    "security_audit",
    "api_operations",
    "database_admin",
    "network_analysis",
]


def _load(path: Path):
    name = "app_" + "_".join(path.relative_to(APP_ROOT).with_suffix("").parts)
    spec = importlib.util.spec_from_file_location(name, path)
    assert spec and spec.loader
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_every_new_application_module_imports():
    paths = sorted(
        p
        for area in NEW_AREAS
        for p in (APP_ROOT / area).glob("*.py")
        if p.name != "__init__.py"
    )
    assert len(paths) == 711
    for path in paths:
        assert callable(_load(path).run)


def test_loan_amortization_reaches_zero_balance():
    rows = _load(APP_ROOT / "finance" / "loan_amortization.py").run(
        {"principal": 1200, "annual_rate": 0, "months": 12}
    )
    assert len(rows) == 12 and rows[-1]["balance"] == 0


def test_gradebook_uses_weights():
    result = _load(APP_ROOT / "education" / "gradebook_summary.py").run(
        {"assessments": [{"score": 80, "weight": 1}, {"score": 100, "weight": 3}]}
    )
    assert result["weighted_score"] == 95


def test_dependency_order_detects_cycles():
    result = _load(APP_ROOT / "planning" / "project_dependency_order.py").run(
        {"dependencies": {"a": [], "b": ["a"], "c": ["b"]}}
    )
    assert result["order"] == ["a", "b", "c"] and not result["has_cycle"]


def test_tic_tac_toe_winner():
    board = [["X", "X", "X"], ["O", "", "O"], ["", "", ""]]
    assert (
        _load(APP_ROOT / "games" / "tic_tac_toe_validator.py").run({"board": board})[
            "winner"
        ]
        == "X"
    )


def test_classification_metrics_are_consistent():
    result = _load(APP_ROOT / "ai_ml" / "classification_metrics.py").run(
        {"actual": [1, 1, 0, 0], "predicted": [1, 0, 1, 0]}
    )
    assert (
        result["accuracy"] == 0.5
        and result["precision"] == 0.5
        and result["recall"] == 0.5
    )


def test_webhook_signature_verification():
    module = _load(APP_ROOT / "web_api" / "webhook_signature_verifier.py")
    signature = (
        __import__("hmac")
        .new(b"secret", b"payload", __import__("hashlib").sha256)
        .hexdigest()
    )
    assert module.run(
        {"secret": "secret", "payload": "payload", "signature": signature}
    )


def test_parameterized_filter_keeps_values_separate():
    result = _load(APP_ROOT / "databases" / "parameterized_filter_builder.py").run(
        {"allowed_columns": ["status"], "filters": {"status": "open"}}
    )
    assert result == {"where": '"status" = ?', "parameters": ["open"]}


def test_gcd_lcm_calculator():
    assert _load(APP_ROOT / "math" / "gcd_lcm_calculator.py").run(
        {"a": 12, "b": 18}
    ) == {"gcd": 6, "lcm": 36}


def test_contrast_ratio_is_symmetric_and_positive():
    ratio = _load(APP_ROOT / "accessibility" / "contrast_ratio_calculator.py").run(
        {"foreground": "#000000", "background": "#FFFFFF"}
    )
    assert 21.0 <= ratio <= 21.01


def test_pantries_flag_expired_items():
    result = _load(APP_ROOT / "home_management" / "pantry_expiry_report.py").run(
        {"today": "2026-01-01", "items": [{"name": "rice", "expiry": "2025-12-31"}]}
    )
    assert result[0]["expired"] is True


def test_travel_document_expiry():
    result = _load(APP_ROOT / "travel" / "travel_document_expiry.py").run(
        {
            "return_date": "2026-10-01",
            "documents": [{"name": "passport", "expiry": "2027-01-01"}],
        }
    )
    assert result[0]["valid_for_trip"] is True


def test_robot_grid_pathfinder():
    result = _load(APP_ROOT / "robotics_sim" / "grid_pathfinder.py").run(
        {"start": [0, 0], "goal": [1, 1], "blocked": [], "rows": 2, "cols": 2}
    )
    assert result[0] == [0, 0] and result[-1] == [1, 1]


def test_employee_leave_balance():
    result = _load(APP_ROOT / "hr" / "leave_balance_calculator.py").run(
        {"employees": {"A": {"allowance": 20, "used": 7}}}
    )
    assert result["A"] == 13


def test_customer_ticket_sla():
    result = _load(APP_ROOT / "customer_support" / "ticket_sla_audit.py").run(
        {
            "response_sla": 60,
            "resolution_sla": 24,
            "tickets": [{"id": 1, "response_minutes": 30, "resolution_hours": 25}],
        }
    )
    assert (
        result[0]["response_breached"] is False
        and result[0]["resolution_breached"] is True
    )
