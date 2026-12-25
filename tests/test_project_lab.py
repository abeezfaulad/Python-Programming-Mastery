"""Smoke and contract checks for all project-lab modules.

These checks verify importability, the documented JSON-object interface, and
module metadata. They do not claim that every domain template is deeply
specialized or production-ready.
"""
from __future__ import annotations

import importlib.util
from pathlib import Path
from types import ModuleType

ROOT = Path(__file__).resolve().parents[1] / "project-lab"
PROJECTS = sorted(ROOT.rglob("*.py"))


def load_project(path: Path) -> ModuleType:
    """Load a standalone project module directly from its file path."""
    relative = path.relative_to(ROOT).with_suffix("")
    module_name = "project_lab_" + "_".join(relative.parts)
    spec = importlib.util.spec_from_file_location(module_name, path)
    if spec is None or spec.loader is None:
        raise AssertionError(f"Cannot load {path}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_exactly_1000_project_lab_modules_are_present() -> None:
    assert len(PROJECTS) == 1000


def test_every_project_lab_module_imports_and_exposes_run() -> None:
    for path in PROJECTS:
        module = load_project(path)
        assert callable(getattr(module, "run", None)), path


def test_every_project_lab_module_obeys_json_object_contract() -> None:
    for path in PROJECTS:
        module = load_project(path)
        result = module.run({})
        assert isinstance(result, dict), path
        assert result.get("domain") == path.parent.name, path
        assert result.get("project") == path.stem, path


def test_every_project_lab_module_rejects_non_object_input() -> None:
    for path in PROJECTS:
        module = load_project(path)
        try:
            module.run([])
        except TypeError:
            continue
        raise AssertionError(f"{path} accepted a non-object input")
