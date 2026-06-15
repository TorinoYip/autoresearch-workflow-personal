# AutoResearch Workflow

AutoResearch Workflow is a lightweight multi-agent academic workflow for early-stage research idea validation. It helps individual researchers, undergraduate students, and lab members turn an initial research idea into structured literature context, SOTA synthesis, gap analysis, research opportunity framing, and reviewer-style feedback.

The project is intentionally local-first. It does not require a user system, database, or collaboration backend. The core product value is the reusable workflow structure: specialized agents, context-isolated handoffs, quality gates, and Markdown artifacts that can be inspected and revised.

## What It Does

Starting from `script_idea.md`, the workflow is organized into five stages:

1. **Scholar Scout**: collect traceable literature evidence and source context.
2. **SOTA Synthesizer**: synthesize the corpus into SOTA boundaries and research idea coverage.
3. **Gap Analyst**: classify and rank evidence-backed research gaps.
4. **Research Opportunity Architect**: turn high-value gaps into a scoped research storyline.
5. **Final Reviewer**: stress-test novelty, evidence, feasibility, and experiment design.

## Repository Layout

```text
.
├── agents/                         # Agent roles, skills, and orchestration rules
├── autoresearch_product/            # Local API-first product wrapper and documentation
│   ├── autoresearch_api.py          # Local HTTP API and minimal Web interface
│   ├── sample_artifacts/            # Example outputs for local review
│   ├── PRODUCT_BRIEF.md             # Product positioning and boundaries
│   ├── PORTFOLIO_COPY.md            # Resume and portfolio copy
│   └── README.md                    # User guide and API notes
├── outputs/                         # Local run outputs; ignored by git
├── tests/
│   └── smoke_test.py                # Basic repository smoke test
├── run_gemini_workflow.py           # Gemini API runner for downstream stages
├── script_idea.md                   # Example research idea input
└── requirements.txt
```

## Quick Start on macOS

Use Python 3.9+.

```bash
cd agentic_workflow
python3 autoresearch_product/autoresearch_api.py --port 8765
```

Open:

```text
http://127.0.0.1:8765
```

If port `8765` is already in use, the service may already be running. Open the URL directly, or use another port:

```bash
python3 autoresearch_product/autoresearch_api.py --port 8766
```

## Run the Smoke Test

The default smoke test does not require an API key or network access.

```bash
python3 tests/smoke_test.py
```

It checks that the core files exist, Python files compile, the local product wrapper can be imported, sample artifacts are readable, and the Gemini runner can execute in dry-run mode.

## Running With Gemini API

The first stage, Scholar Scout, usually needs live literature search. It can be executed manually with Gemini CLI or another research-capable assistant by following `agents/scholar_scout/AGENT.md` and `agents/scholar_scout/SKILL.md`.

For downstream stages, set `GEMINI_API_KEY` in zsh:

```bash
export GEMINI_API_KEY="your_key"
python3 run_gemini_workflow.py --stage all
```

The runner executes stages 2-5 from the existing `outputs/01_Domain_Context.md`.

## Sample Artifacts

The repository keeps compact example outputs in:

```text
autoresearch_product/sample_artifacts/
```

These are for local review and product demonstration. Generated run outputs under `outputs/` and `autoresearch_product/runs/` are ignored by git.

## Product Boundary

This is a personal and lab-internal academic workflow tool. It does not attempt to replace a formal systematic literature review, citation verification, user management, database storage, or multi-user collaboration.

The workflow is designed to make uncertainty explicit. When evidence is insufficient, agents should mark it as `Needs more evidence` rather than inventing papers, repositories, results, or novelty claims.
