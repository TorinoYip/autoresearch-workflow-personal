#!/usr/bin/env python3
"""Basic smoke test for the AutoResearch Workflow repository."""

from __future__ import annotations

import importlib.util
import py_compile
import subprocess
import sys
import tempfile
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


REQUIRED_FILES = [
    "README.md",
    "LICENSE",
    "requirements.txt",
    "script_idea.md",
    "run_gemini_workflow.py",
    "autoresearch_product/autoresearch_api.py",
    "autoresearch_product/README.md",
    "autoresearch_product/PRODUCT_BRIEF.md",
    "agents/chief_orchestrator/AGENT.md",
    "agents/chief_orchestrator/workflow.md",
    "agents/scholar_scout/AGENT.md",
    "agents/scholar_scout/SKILL.md",
]


SAMPLE_ARTIFACTS = [
    "autoresearch_product/sample_artifacts/02_SOTA_Synthesis.md",
    "autoresearch_product/sample_artifacts/03_Deep_Gap_Analysis.md",
    "autoresearch_product/sample_artifacts/04_Research_Opportunity_and_Storyline.md",
    "autoresearch_product/sample_artifacts/05_Final_Review_and_Revision_Notes.md",
]


def check_required_files() -> None:
    missing = [path for path in REQUIRED_FILES if not (ROOT / path).exists()]
    if missing:
        raise AssertionError(f"Missing required files: {missing}")


def check_sample_artifacts() -> None:
    missing = [path for path in SAMPLE_ARTIFACTS if not (ROOT / path).exists()]
    if missing:
        raise AssertionError(f"Missing sample artifacts: {missing}")

    for relative_path in SAMPLE_ARTIFACTS:
        text = (ROOT / relative_path).read_text(encoding="utf-8")
        if "Compact sample output" not in text:
            raise AssertionError(f"Sample artifact is missing its sample marker: {relative_path}")


def check_python_compiles() -> None:
    with tempfile.TemporaryDirectory() as tmp_dir:
        tmp_path = Path(tmp_dir)
        for relative_path in ["run_gemini_workflow.py", "autoresearch_product/autoresearch_api.py"]:
            cache_file = tmp_path / f"{Path(relative_path).stem}.pyc"
            py_compile.compile(str(ROOT / relative_path), cfile=str(cache_file), doraise=True)


def load_autoresearch_api():
    module_path = ROOT / "autoresearch_product" / "autoresearch_api.py"
    spec = importlib.util.spec_from_file_location("autoresearch_api", module_path)
    if spec is None or spec.loader is None:
        raise AssertionError(f"Unable to load module spec for {module_path}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def check_api_helpers() -> None:
    module = load_autoresearch_api()
    product = module.PRODUCT
    if product["name"] != "AutoResearch Workflow":
        raise AssertionError("Unexpected product name")

    stages = module.stage_payloads()
    if len(stages) != 5:
        raise AssertionError(f"Expected 5 stages, got {len(stages)}")

    artifacts = module.artifacts_payload(include_content=False)
    expected_artifact = artifacts.get("02_sota_synthesis")
    if not expected_artifact or expected_artifact["status"] != "ready":
        raise AssertionError("Expected 02_sota_synthesis sample artifact to be ready")


def check_runner_dry_run() -> None:
    completed = subprocess.run(
        [sys.executable, "run_gemini_workflow.py", "--stage", "all", "--dry-run"],
        cwd=ROOT,
        text=True,
        capture_output=True,
        timeout=30,
        check=False,
    )
    if completed.returncode != 0:
        raise AssertionError(
            "Dry-run failed:\n"
            f"stdout:\n{completed.stdout}\n"
            f"stderr:\n{completed.stderr}"
        )
    if "[dry-run] review" not in completed.stdout:
        raise AssertionError("Dry-run did not reach the review stage")


def main() -> int:
    checks = [
        check_required_files,
        check_sample_artifacts,
        check_python_compiles,
        check_api_helpers,
        check_runner_dry_run,
    ]

    for check in checks:
        check()
        print(f"ok - {check.__name__}")

    print("Smoke test passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
