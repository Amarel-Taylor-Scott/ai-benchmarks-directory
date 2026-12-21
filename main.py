"""LLM Benchmarks & Leaderboards Directory - CLI.

Search, filter, and export a curated registry of LLM benchmarks/leaderboards,
and regenerate the README from it.
"""

from __future__ import annotations

import argparse
import json
import sys
from dataclasses import asdict
from pathlib import Path

from __version__ import __version__
from data import BENCHMARKS, Category, Benchmark


def _matches(b: Benchmark, query: str) -> bool:
    q = query.lower()
    hay = " ".join([b.name, b.org, b.category.value, b.status,
                    b.note, " ".join(b.tags)]).lower()
    return q in hay


def _to_dict(b: Benchmark) -> dict:
    out = asdict(b)
    out["category"] = b.category.value
    out["tags"] = list(b.tags)
    return out


def _print_table(benchmarks: list[Benchmark]) -> None:
    if not benchmarks:
        print("No benchmarks matched.")
        return
    width = max(len(b.name) for b in benchmarks)
    for b in sorted(benchmarks, key=lambda b: (b.category.value, b.name.lower())):
        glyph = "🟢" if b.open else "🔒"
        print(f"{glyph} {b.name.ljust(width)}  {b.org:<26} [{b.category.label}]")


def cmd_list(args: argparse.Namespace) -> int:
    benchmarks = list(BENCHMARKS)
    if args.category:
        benchmarks = [b for b in benchmarks if b.category.value == args.category]
    _print_table(benchmarks)
    print(f"\n{len(benchmarks)} benchmark(s).")
    return 0


def cmd_search(args: argparse.Namespace) -> int:
    benchmarks = [b for b in BENCHMARKS if _matches(b, args.query)]
    _print_table(benchmarks)
    print(f"\n{len(benchmarks)} match(es) for {args.query!r}.")
    return 0


def cmd_categories(_: argparse.Namespace) -> int:
    counts: dict[str, int] = {}
    for b in BENCHMARKS:
        counts[b.category.label] = counts.get(b.category.label, 0) + 1
    width = max(len(k) for k in counts)
    for label in sorted(counts):
        print(f"{label.ljust(width)}  {counts[label]}")
    print(f"\n{len(counts)} categories, {len(BENCHMARKS)} benchmarks.")
    return 0


def cmd_stats(_: argparse.Namespace) -> int:
    open_count = sum(1 for b in BENCHMARKS if b.open)
    print(f"benchmarks:  {len(BENCHMARKS)}")
    print(f"open:        {open_count}")
    print(f"categories:  {len({b.category for b in BENCHMARKS})}")
    return 0


def cmd_export(args: argparse.Namespace) -> int:
    rows = [_to_dict(b) for b in BENCHMARKS]
    if args.format == "json":
        print(json.dumps(rows, indent=2))
    else:
        import csv
        cols = ["name", "org", "category", "open", "status", "url"]
        w = csv.writer(sys.stdout)
        w.writerow(cols)
        for r in rows:
            w.writerow([r.get(c, "") for c in cols])
    return 0


def cmd_generate(_: argparse.Namespace) -> int:
    from report import generate
    readme = Path(__file__).parent / "README.md"
    readme.write_text(generate() + "\n", encoding="utf-8")
    print(f"Wrote {readme} ({len(BENCHMARKS)} benchmarks).")
    return 0


def cmd_version(_: argparse.Namespace) -> int:
    print(f"ai-benchmarks-directory {__version__}")
    return 0


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(prog="bench-dir", description="LLM Benchmarks & Leaderboards Directory CLI")
    p.add_argument("-V", "--version", action="version", version=f"%(prog)s {__version__}")
    sub = p.add_subparsers(dest="command")

    pl = sub.add_parser("list", help="List benchmarks")
    pl.add_argument("--category", choices=[c.value for c in Category])
    pl.set_defaults(func=cmd_list)

    ps = sub.add_parser("search", help="Search name/org/note/tags")
    ps.add_argument("query")
    ps.set_defaults(func=cmd_search)

    sub.add_parser("categories", help="List categories + counts").set_defaults(func=cmd_categories)
    sub.add_parser("stats", help="Registry statistics").set_defaults(func=cmd_stats)

    pe = sub.add_parser("export", help="Export the registry")
    pe.add_argument("--format", choices=["json", "csv"], default="json")
    pe.set_defaults(func=cmd_export)

    sub.add_parser("generate", help="Regenerate README.md").set_defaults(func=cmd_generate)
    sub.add_parser("version", help="Print version").set_defaults(func=cmd_version)
    return p


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()
    if not getattr(args, "command", None):
        parser.print_help()
        sys.exit(0)
    sys.exit(args.func(args))


if __name__ == "__main__":
    main()
