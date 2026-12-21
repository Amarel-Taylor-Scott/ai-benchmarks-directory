"""LLM Benchmarks & Leaderboards Directory - curated registry.

A catalog of the **benchmarks, datasets, and leaderboards** used to evaluate LLMs:
knowledge/QA, reasoning, math, coding, multimodal, agentic tasks, and the
public leaderboards that aggregate results.

This catalogs the benchmarks *themselves*, distinct from the eval *frameworks /
harnesses* that run them. Each entry records: name, maintainer (org/author),
category, a canonical link (paper, dataset, or leaderboard), an `open` flag, a
status (license or "Open dataset" / "Leaderboard"), and a short note. Where a
benchmark's exact license is unclear it is marked "Open dataset" rather than
guessed; entries that can't be linked accurately are omitted.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum


class Category(Enum):
    knowledge = "knowledge"
    reasoning = "reasoning"
    math = "math"
    coding = "coding"
    multimodal = "multimodal"
    agentic = "agentic"
    leaderboard = "leaderboard"

    @property
    def label(self) -> str:
        return {
            "knowledge": "Knowledge & QA",
            "reasoning": "Reasoning",
            "math": "Math",
            "coding": "Coding",
            "multimodal": "Multimodal",
            "agentic": "Agentic",
            "leaderboard": "Leaderboards",
        }[self.value]


@dataclass(frozen=True)
class Benchmark:
    name: str
    org: str               # maintainer / authors
    category: Category
    url: str               # canonical paper / dataset / leaderboard
    open: bool             # publicly accessible dataset/leaderboard
    status: str            # license, "Open dataset", or "Leaderboard"
    note: str = ""
    tags: tuple[str, ...] = field(default_factory=tuple)


# ---------------------------------------------------------------------------
# Registry - curated, public LLM benchmarks/leaderboards (links only).
# Exact licenses marked "Open dataset" where unverified; uncertain ones omitted.
# ---------------------------------------------------------------------------
BENCHMARKS: list[Benchmark] = [
    # --- Knowledge & QA ---
    Benchmark("MMLU", "Hendrycks et al. / CAIS", Category.knowledge,
              "https://huggingface.co/datasets/cais/mmlu", True, "MIT",
              note="57-subject multiple-choice knowledge benchmark.",
              tags=("knowledge", "mcq", "classic")),
    Benchmark("MMLU-Pro", "TIGER-Lab", Category.knowledge,
              "https://huggingface.co/datasets/TIGER-Lab/MMLU-Pro", True, "Open dataset",
              note="Harder, more robust 10-option successor to MMLU.",
              tags=("knowledge", "mcq")),
    Benchmark("ARC", "Allen AI (AI2)", Category.knowledge,
              "https://allenai.org/data/arc", True, "Open dataset",
              note="Grade-school science questions (Easy / Challenge).",
              tags=("science", "qa")),
    Benchmark("TruthfulQA", "Lin et al.", Category.knowledge,
              "https://github.com/sylinrl/TruthfulQA", True, "Open dataset",
              note="Measures truthfulness against common human misconceptions.",
              tags=("truthfulness", "qa")),

    # --- Reasoning ---
    Benchmark("GPQA", "Rein et al.", Category.reasoning,
              "https://github.com/idavidrein/gpqa", True, "Open dataset",
              note="'Google-proof' graduate-level science QA.",
              tags=("hard", "science")),
    Benchmark("BIG-Bench-Hard", "Suzgun et al.", Category.reasoning,
              "https://github.com/suzgunmirac/BIG-Bench-Hard", True, "Open dataset",
              note="23 of the hardest BIG-Bench tasks for reasoning.",
              tags=("reasoning", "bbh")),
    Benchmark("HellaSwag", "Zellers et al.", Category.reasoning,
              "https://rowanz.com/hellaswag/", True, "Open dataset",
              note="Adversarial commonsense sentence-completion.",
              tags=("commonsense",)),
    Benchmark("DROP", "Allen AI (AI2)", Category.reasoning,
              "https://allenai.org/data/drop", True, "Open dataset",
              note="Discrete reasoning over paragraphs (reading comprehension).",
              tags=("reading", "reasoning")),
    Benchmark("pacer-ach-safety-verifier", "Teleion Labs", Category.reasoning,
              "https://github.com/Amarel-Taylor-Scott/pacer-ach-safety-verifier", True, "MIT",
              note="Synthetic 128-item Analysis of Competing Hypotheses (ACH) adversarial + benign-twin benchmark and pre-split collision certifier.",
              tags=("ach", "safety", "adversarial", "reasoning")),

    # --- Math ---
    Benchmark("GSM8K", "OpenAI", Category.math,
              "https://github.com/openai/grade-school-math", True, "MIT",
              note="Grade-school math word problems.",
              tags=("math", "word-problems")),
    Benchmark("MATH", "Hendrycks et al.", Category.math,
              "https://github.com/hendrycks/math", True, "MIT",
              note="Competition mathematics problems with step-by-step solutions.",
              tags=("math", "competition")),

    # --- Coding ---
    Benchmark("HumanEval", "OpenAI", Category.coding,
              "https://github.com/openai/human-eval", True, "MIT",
              note="Python function synthesis from docstrings (pass@k).",
              tags=("code", "pass@k", "classic")),
    Benchmark("MBPP", "Google", Category.coding,
              "https://huggingface.co/datasets/google-research-datasets/mbpp", True, "Open dataset",
              note="Mostly Basic Python Problems.",
              tags=("code", "python")),
    Benchmark("SWE-bench", "Princeton NLP", Category.coding,
              "https://www.swebench.com", True, "MIT",
              note="Resolve real GitHub issues across software repositories.",
              tags=("code", "agentic", "popular")),
    Benchmark("LiveCodeBench", "LiveCodeBench", Category.coding,
              "https://livecodebench.github.io", True, "Open dataset",
              note="Contamination-free, continuously updated coding problems.",
              tags=("code", "live")),

    # --- Multimodal ---
    Benchmark("MMMU", "MMMU team", Category.multimodal,
              "https://mmmu-benchmark.github.io", True, "Open dataset",
              note="College-level multimodal understanding & reasoning.",
              tags=("multimodal", "vision")),
    Benchmark("MathVista", "MathVista team", Category.multimodal,
              "https://mathvista.github.io", True, "Open dataset",
              note="Visual mathematical reasoning benchmark.",
              tags=("multimodal", "math")),

    # --- Agentic ---
    Benchmark("GAIA", "GAIA team", Category.agentic,
              "https://huggingface.co/datasets/gaia-benchmark/GAIA", True, "Open dataset",
              note="General-assistant tasks needing tools, web, and reasoning.",
              tags=("agents", "tools")),
    Benchmark("WebArena", "CMU", Category.agentic,
              "https://webarena.dev", True, "Open dataset",
              note="Realistic web-agent tasks on self-hosted live sites.",
              tags=("web", "agents")),
    Benchmark("AgentBench", "THUDM", Category.agentic,
              "https://github.com/THUDM/AgentBench", True, "Open dataset",
              note="Multi-environment evaluation of LLMs as agents.",
              tags=("agents", "environments")),
    Benchmark("Bad Investigator Multi-Hop Benchmark", "Teleion Labs", Category.agentic,
              "https://github.com/Amarel-Taylor-Scott/bad-investigator-multi-hop-benchmark", True, "Open dataset",
              note="Multi-hop investigative verification benchmark replaying red-team grades and evidence-grounded claim selections.",
              tags=("multi-hop", "verification", "agents", "red-team")),

    # --- Leaderboards ---
    Benchmark("LMArena (Chatbot Arena)", "LMSYS / LMArena", Category.leaderboard,
              "https://lmarena.ai", True, "Leaderboard",
              note="Crowd-voted, pairwise human-preference leaderboard.",
              tags=("human-pref", "elo", "popular")),
    Benchmark("Open LLM Leaderboard", "Hugging Face", Category.leaderboard,
              "https://huggingface.co/spaces/open-llm-leaderboard/open_llm_leaderboard", True, "Leaderboard",
              note="Standardized leaderboard for open models.",
              tags=("open-models",)),
    Benchmark("HELM", "Stanford CRFM", Category.leaderboard,
              "https://crfm.stanford.edu/helm/", True, "Leaderboard",
              note="Holistic, multi-metric evaluation framework & leaderboards.",
              tags=("holistic", "metrics")),
    Benchmark("SEAL Leaderboards", "Scale AI", Category.leaderboard,
              "https://scale.com/leaderboard", True, "Leaderboard",
              note="Private, expert-curated leaderboards resistant to contamination.",
              tags=("private", "expert")),
]
