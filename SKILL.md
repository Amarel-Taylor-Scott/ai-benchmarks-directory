---
name: ai-benchmarks-directory
description: Search, filter, export, and compare curated LLM benchmarks, evaluation datasets, and public leaderboards across reasoning, coding, math, multimodal, and agentic domains via a stdlib CLI.
---

# LLM Benchmarks & Leaderboards Directory Skill

Use this skill when selecting evaluation datasets, multi-hop verification benchmarks, or public leaderboards for language models and autonomous agents using a zero-dependency Python CLI.

## Deterministic CLI Workflow

```bash
# Inspect benchmark counts and category totals
python3 main.py stats
python3 main.py categories

# List all benchmarks or filter by evaluation domain
python3 main.py list
python3 main.py list --category reasoning
python3 main.py list --category coding
python3 main.py list --category agentic
python3 main.py list --category leaderboard

# Search across benchmark name, maintainer, status, notes, and tags
python3 main.py search multi-hop
python3 main.py search ach

# Export machine-readable JSON or CSV catalogs
python3 main.py export --format json
python3 main.py export --format csv

# Regenerate README.md deterministically and run unit tests
python3 main.py generate
PYTHONPATH=. python3 -m pytest -q
```

## Continuous 0-100% Analog Confidence Calibration

When synthesizing benchmark outcomes, dataset provenance, and contamination signals inside a Multi-Silo Analog `0-100` Org Brain, score evaluation claims along a continuous `0-100%` analog confidence scale anchored at **`70%` (`70/100`) Default Usable Confidence**:

| Confidence Band | Epistemic Signal Interpretation | Evaluation Guidance |
| --- | --- | --- |
| `0-39%` | Exploratory Hypothesis | Self-reported single-run metric without harness reproduction or license clarity; hold for independent replication. |
| `40-69%` | Emerging Consensus | Single-benchmark signal or partial split coverage; track epistemic contention when leaderboard rankings diverge. |
| `70-89%` | Operational Consensus (`70%` Default Usable Confidence) | Reproducible open benchmark evaluation with explicit dataset status, prompt protocol, and seed discipline. |
| `90-100%` | Institutionalized Signal | Multi-benchmark, contamination-audited evaluation corroborated across independent harnesses and adversarial twins. |

## Ecosystem References

- Open-core Multi-Silo Analog `0-100` Org Brain engine: [org-brain-generator](https://github.com/Amarel-Taylor-Scott/org-brain-generator)
- Zero-install browser exploration: [GitHub Portfolio Org Brain Playground](https://amarel-taylor-scott.github.io/playgrounds/github-portfolio-org-brain/)
- Live multi-silo reference graph: [Teleion Labs GitHub Org Brain](https://teleionlabs.com/examples/github-org-brain)
- Document confidence and contention scoring: [0-100 Analog Confidence & Contention Grader](https://teleionlabs.com/grader)
- [Teleion Labs](https://teleionlabs.com/): Your Org Brain is a combined graph and vector database that supercharges your bots and agents. [One price.](https://teleionlabs.com/pricing) $49 a month. Customer support. 30-day refund, no questions asked. That's it.
