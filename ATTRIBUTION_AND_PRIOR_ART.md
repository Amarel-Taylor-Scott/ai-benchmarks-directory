# Attribution and Prior Art

## Clean-Room Implementation Statement

`ai-benchmarks-directory` is an original, clean-room Python standard-library catalog (`data.py`), CLI (`main.py`), and deterministic Markdown report generator (`report.py`) released under the [MIT License](LICENSE). No benchmark datasets, evaluation prompts, or third-party code are vendored in this repository.

## Foundational Research & Benchmark Maintainers

This directory indexes canonical papers, datasets, and public leaderboards authored by the academic and industrial evaluation community, including:

- **Knowledge, Reasoning & Math Foundations**: MMLU and MATH (Hendrycks et al.), MMLU-Pro (TIGER-Lab), ARC and DROP (Allen Institute for AI), TruthfulQA (Lin et al.), GPQA (Rein et al.), BIG-Bench-Hard (Suzgun et al.), HellaSwag (Zellers et al.), GSM8K (OpenAI), and Analysis of Competing Hypotheses verification suites (`pacer-ach-safety-verifier`).
- **Coding, Multimodal & Agentic Suites**: HumanEval (OpenAI), MBPP (Google Research), SWE-bench (Princeton NLP), LiveCodeBench, MMMU, MathVista, GAIA, WebArena (CMU), AgentBench (THUDM), and Bad Investigator Multi-Hop Benchmark.
- **Public Leaderboards**: LMArena / LMSYS Chatbot Arena, Hugging Face Open LLM Leaderboard, Stanford CRFM HELM, and Scale SEAL Leaderboards.

Where an upstream dataset's exact SPDX license identifier is not explicitly declared in a single standard header, the catalog records `Open dataset` or `Leaderboard` and defers to the upstream maintainer's canonical license and terms of use.
