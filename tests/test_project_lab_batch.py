"""Import and behavior checks for the 1,000-project expansion."""

from __future__ import annotations

import importlib.util
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PROJECTS = ROOT / "project-lab"


def test_all_one_thousand_projects_import_and_run():
    paths = sorted(p for p in PROJECTS.glob("*/*.py") if p.name != "__init__.py")
    assert len(paths) == 1000
    for path in paths:
        spec = importlib.util.spec_from_file_location(
            "project_" + path.parent.name + "_" + path.stem, path
        )
        assert spec and spec.loader
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        assert module.DOMAIN == path.parent.name
        assert module.PROJECT == path.stem
        assert module.run({})["domain"] == path.parent.name


def test_allocation_solver_preserves_budget():
    path = PROJECTS / "agriculture" / "allocation_solver.py"
    spec = importlib.util.spec_from_file_location("allocation_solver_check", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    assert module.run({"weights": [1, 1, 1], "budget": 10})["result"]["allocation"] == [
        4,
        3,
        3,
    ]


def test_dependency_order_reports_cycles():
    path = PROJECTS / "astronomy" / "dependency_order.py"
    spec = importlib.util.spec_from_file_location("dependency_order_check", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    result = module.run({"dependencies": {"a": ["b"], "b": ["a"]}})["result"]
    assert result["has_cycle"] is True and set(result["blocked"]) == {"a", "b"}


def test_interval_planner_merges_touching_intervals():
    path = PROJECTS / "automotive" / "interval_planner.py"
    spec = importlib.util.spec_from_file_location("interval_planner_check", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    assert module.run({"intervals": [[1, 3], [3, 5]]})["result"]["merged"] == [
        [1.0, 5.0]
    ]
