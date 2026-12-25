"""Regression tests for the automation utilities expansion."""

from pathlib import Path

import pytest

from automation.backup_manifest import build_manifest
from automation.command_timeout import run_command
from automation.csv_deduplicator import deduplicate_rows
from automation.file_extension_report import count_extensions
from automation.ini_parser import parse_ini
from automation.json_path_getter import get_path
from automation.log_level_report import summarize_levels
from automation.markdown_toc import make_toc
from automation.retry_schedule import retry_delays
from automation.safe_filename import safe_filename


def test_backup_manifest(tmp_path: Path):
    target = tmp_path / "data.txt"
    target.write_text("hello", encoding="utf-8")
    assert len(build_manifest([target])[str(target)]) == 64


def test_csv_deduplicator():
    assert deduplicate_rows([{"id": "a"}, {"id": "a"}, {"id": "b"}], "id") == [
        {"id": "a"},
        {"id": "b"},
    ]
    with pytest.raises(KeyError):
        deduplicate_rows([{}], "id")


def test_log_levels():
    result = summarize_levels(["INFO started", "error failed", "WARNING retry"])
    assert result["INFO"] == result["ERROR"] == result["WARNING"] == 1


def test_extensions():
    assert count_extensions(["A.TXT", "b.txt", "README"]) == {"": 1, ".txt": 2}


def test_json_path():
    assert get_path({"a": {"b": 3}}, "a.b") == 3
    assert get_path({}, "a.b", 7) == 7


def test_ini_parser():
    assert parse_ini("[server]\nport=8000")["server"]["port"] == "8000"
    with pytest.raises(ValueError):
        parse_ini("broken")


def test_markdown_toc():
    assert make_toc("# Intro\n## Setup") == "- [Intro](#intro)\n  - [Setup](#setup)"


def test_retry_schedule():
    assert retry_delays(4, 1, 4) == [1, 2, 4, 4]
    with pytest.raises(ValueError):
        retry_delays(-1)


def test_safe_filename():
    assert safe_filename("Quarterly Report / 2026") == "quarterly-report-2026"
    assert safe_filename("///") == "untitled"


def test_command_timeout():
    assert run_command(["python", "-c", "print('ok')"]).stdout.strip() == "ok"
    with pytest.raises(ValueError):
        run_command([], 1)
