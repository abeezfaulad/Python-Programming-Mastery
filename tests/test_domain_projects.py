"""Smoke tests covering all 500 domain-project modules."""

from __future__ import annotations

import importlib.util
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1] / "domain-projects"
DOMAINS = [
    "sales_orders",
    "warehouse_inventory",
    "employee_attendance",
    "library_loans",
    "support_tickets",
    "subscriptions",
    "invoices",
    "expenses",
    "shipments",
    "job_candidates",
    "course_enrollments",
    "exam_results",
    "appointments",
    "room_bookings",
    "sensor_readings",
    "website_events",
    "customer_feedback",
    "product_catalog",
    "customer_accounts",
    "project_portfolio",
    "task_register",
    "donation_records",
    "energy_consumption",
    "fleet_trips",
    "training_sessions",
]
OPERATIONS = [
    "status_counts",
    "numeric_total",
    "numeric_average",
    "numeric_range",
    "duplicate_keys",
    "missing_fields",
    "text_normalization",
    "sorted_records",
    "top_values",
    "group_counts",
    "distinct_values",
    "date_filter",
    "monthly_rollup",
    "percentage_share",
    "moving_average",
    "iqr_outliers",
    "nonnegative_validation",
    "merge_by_identifier",
    "snapshot_diff",
    "grouped_numeric_summary",
]


def load_project(domain: str, operation: str):
    """Load one standalone project from its hyphenated directory."""
    path = ROOT / domain / f"{operation}.py"
    spec = importlib.util.spec_from_file_location(f"project_{domain}_{operation}", path)
    if spec is None or spec.loader is None:
        raise AssertionError(f"Cannot load {path}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_exactly_500_domain_projects_are_catalogued():
    assert (
        sum(
            1
            for domain in DOMAINS
            for operation in OPERATIONS
            if (ROOT / domain / f"{operation}.py").is_file()
        )
        == 500
    )


def test_every_project_has_a_callable_run_function():
    for domain in DOMAINS:
        for operation in OPERATIONS:
            assert callable(load_project(domain, operation).run)


def test_every_project_rejects_invalid_records_container():
    for domain in DOMAINS:
        for operation in OPERATIONS:
            module = load_project(domain, operation)
            try:
                module.run({})
            except TypeError:
                continue
            raise AssertionError(f"{domain}/{operation} accepted invalid records")


def test_every_project_handles_empty_records():
    for domain in DOMAINS:
        for operation in OPERATIONS:
            load_project(domain, operation).run([])
