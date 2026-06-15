#!/usr/bin/env python3
"""
Minimal Gemini runner for the agentic literature workflow.

Usage:
  export GEMINI_API_KEY=your_key
  python3 run_gemini_workflow.py --stage all

By default this runs stages 2-5 because stage 1 requires real literature
search. If outputs/01_Domain_Context.md already exists, downstream stages can
run from it.
"""

from __future__ import annotations

import argparse
import json
import os
import sys
import urllib.error
import urllib.request
from pathlib import Path


ROOT = Path(__file__).resolve().parent
PROJECT_ROOT = ROOT.parent
OUTPUTS = ROOT / "outputs"
AGENTS = ROOT / "agents"
SCRIPT_IDEA = ROOT / "script_idea.md"
if not SCRIPT_IDEA.exists():
    SCRIPT_IDEA = PROJECT_ROOT / "script_idea.md"


STAGES = {
    "sota": {
        "agent": AGENTS / "sota_synthesizer" / "AGENT.md",
        "skill": AGENTS / "sota_synthesizer" / "SKILL.md",
        "inputs": [OUTPUTS / "01_Domain_Context.md", SCRIPT_IDEA],
        "output": OUTPUTS / "02_SOTA_Synthesis.md",
    },
    "gap": {
        "agent": AGENTS / "gap_analyst" / "AGENT.md",
        "skill": AGENTS / "gap_analyst" / "SKILL.md",
        "inputs": [
            OUTPUTS / "01_Domain_Context.md",
            OUTPUTS / "02_SOTA_Synthesis.md",
            SCRIPT_IDEA,
        ],
        "output": OUTPUTS / "03_Deep_Gap_Analysis.md",
    },
    "opportunity": {
        "agent": AGENTS / "research_opportunity_architect" / "AGENT.md",
        "skill": AGENTS / "research_opportunity_architect" / "SKILL.md",
        "inputs": [
            OUTPUTS / "02_SOTA_Synthesis.md",
            OUTPUTS / "03_Deep_Gap_Analysis.md",
            SCRIPT_IDEA,
        ],
        "output": OUTPUTS / "04_Research_Opportunity_and_Storyline.md",
    },
    "review": {
        "agent": AGENTS / "final_reviewer" / "AGENT.md",
        "skill": AGENTS / "final_reviewer" / "SKILL.md",
        "inputs": [
            OUTPUTS / "02_SOTA_Synthesis.md",
            OUTPUTS / "03_Deep_Gap_Analysis.md",
            OUTPUTS / "04_Research_Opportunity_and_Storyline.md",
        ],
        "output": OUTPUTS / "05_Final_Review_and_Revision_Notes.md",
    },
}


def read_text(path: Path) -> str:
    if not path.exists():
        raise FileNotFoundError(f"Missing required file: {path}")
    return path.read_text(encoding="utf-8")


def build_prompt(stage_name: str, user_idea: str) -> str:
    stage = STAGES[stage_name]
    parts = [
        f"You are running the `{stage_name}` stage of a sequential multi-agent workflow.",
        "Follow AGENT.md and SKILL.md strictly.",
        "Return only the final Markdown content for the required output file.",
        "Do not wrap the result in code fences.",
        "",
        "## User Research Idea",
        user_idea.strip() or "Use script_idea.md as the user research idea.",
        "",
        "## AGENT.md",
        read_text(stage["agent"]),
        "",
        "## SKILL.md",
        read_text(stage["skill"]),
    ]

    for input_path in stage["inputs"]:
        parts.extend(
            [
                "",
                f"## Input File: {input_path.name}",
                read_text(input_path),
            ]
        )

    parts.extend(
        [
            "",
            f"Write the result for: {stage['output'].as_posix()}",
        ]
    )
    return "\n".join(parts)


def gemini_generate(prompt: str, api_key: str, model: str) -> str:
    url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent"
    payload = {
        "contents": [
            {
                "role": "user",
                "parts": [{"text": prompt}],
            }
        ]
    }
    data = json.dumps(payload).encode("utf-8")
    request = urllib.request.Request(
        url,
        data=data,
        headers={
            "Content-Type": "application/json",
            "x-goog-api-key": api_key,
        },
        method="POST",
    )

    try:
        with urllib.request.urlopen(request, timeout=180) as response:
            raw = response.read().decode("utf-8")
    except urllib.error.HTTPError as exc:
        details = exc.read().decode("utf-8", errors="replace")
        raise RuntimeError(f"Gemini API HTTP {exc.code}: {details}") from exc

    result = json.loads(raw)
    candidates = result.get("candidates") or []
    if not candidates:
        raise RuntimeError(f"Gemini returned no candidates: {raw[:1000]}")

    parts = candidates[0].get("content", {}).get("parts", [])
    text = "".join(part.get("text", "") for part in parts)
    if not text.strip():
        raise RuntimeError(f"Gemini returned empty text: {raw[:1000]}")
    return text.strip() + "\n"


def run_stage(stage_name: str, api_key: str, model: str, user_idea: str, dry_run: bool) -> None:
    stage = STAGES[stage_name]
    prompt = build_prompt(stage_name, user_idea)

    if dry_run:
        print(f"[dry-run] {stage_name}: would write {stage['output']}")
        print(f"[dry-run] prompt length: {len(prompt)} characters")
        return

    print(f"[run] {stage_name} -> {stage['output']}")
    markdown = gemini_generate(prompt, api_key, model)
    stage["output"].write_text(markdown, encoding="utf-8")
    print(f"[ok] wrote {stage['output']}")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--stage",
        choices=["all", *STAGES.keys()],
        default="all",
        help="Stage to run. `all` runs sota, gap, opportunity, review.",
    )
    parser.add_argument("--model", default="gemini-2.5-flash")
    parser.add_argument("--user-idea", default="")
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()

    api_key = os.environ.get("GEMINI_API_KEY", "")
    if not api_key and not args.dry_run:
        print("Missing GEMINI_API_KEY environment variable.", file=sys.stderr)
        return 2

    OUTPUTS.mkdir(parents=True, exist_ok=True)
    stage_names = list(STAGES.keys()) if args.stage == "all" else [args.stage]

    for stage_name in stage_names:
        run_stage(stage_name, api_key, args.model, args.user_idea, args.dry_run)

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
