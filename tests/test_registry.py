"""Registry integrity + CLI smoke tests (pure stdlib, no network)."""

from __future__ import annotations

import json

import data
import report
import main as cli


def test_registry_nonempty():
    assert len(data.BENCHMARKS) >= 18


def test_unique_names():
    names = [b.name for b in data.BENCHMARKS]
    assert len(names) == len(set(names)), "duplicate names"


def test_every_entry_has_link_and_fields():
    for b in data.BENCHMARKS:
        assert b.url.startswith("http"), f"{b.name} has no url"
        assert isinstance(b.category, data.Category)
        assert b.org.strip() and b.status.strip() and b.note.strip()


def test_open_not_proprietary():
    for b in data.BENCHMARKS:
        if b.open:
            assert b.status != "Proprietary", f"{b.name} marked open but Proprietary status"


def test_report_generates_markdown():
    md = report.generate()
    assert md.startswith("<!-- AUTO-GENERATED")
    assert "# 📊 LLM Benchmarks & Leaderboards Directory" in md
    for label in {b.category.label for b in data.BENCHMARKS}:
        assert f"### {label}" in md


def test_export_json_roundtrips():
    rows = [cli._to_dict(b) for b in data.BENCHMARKS]
    back = json.loads(json.dumps(rows))
    assert len(back) == len(data.BENCHMARKS)
    assert all("name" in r and "category" in r for r in back)


def test_cli_parser_builds():
    parser = cli.build_parser()
    ns = parser.parse_args(["list", "--category", "coding"])
    assert ns.func is cli.cmd_list and ns.category == "coding"
    ns = parser.parse_args(["search", "mmlu"])
    assert ns.func is cli.cmd_search
