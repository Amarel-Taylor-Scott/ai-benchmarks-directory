# Contributing

This is a curated directory of public **LLM benchmarks, datasets & leaderboards**.
Listings are pointers to canonical papers/datasets/leaderboards (name, maintainer,
category, status) — no datasets or third-party content are vendored.

## Add or update an entry

1. Edit [`data.py`](data.py) — add a `Benchmark(...)` with the correct category,
   the maintainer, the `open` flag, a `status` (license, or `"Open dataset"` /
   `"Leaderboard"`), a short note, and the canonical link. Don't guess a license —
   use `"Open dataset"` if unsure. Omit anything you can't verify.
2. Run `python main.py generate` to refresh `README.md`.
3. Run `pytest -q`.
4. Open a PR linking the canonical paper/dataset/leaderboard.

## Quality bar

- Catalog the **benchmarks themselves** — not the eval frameworks/harnesses that
  run them.
- Link the canonical source; categorize accurately; respect each benchmark's own
  license and intended use.
- `python main.py generate` must leave `README.md` unchanged in CI.
