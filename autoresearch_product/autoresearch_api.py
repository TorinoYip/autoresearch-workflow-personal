#!/usr/bin/env python3
"""Local API-first wrapper for the AutoResearch Workflow."""

from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
import sys
import time
import urllib.parse
from http import HTTPStatus
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from typing import Any


PRODUCT_DIR = Path(__file__).resolve().parent
ROOT = PRODUCT_DIR.parent
OUTPUTS_DIR = ROOT / "outputs"
RUNS_DIR = PRODUCT_DIR / "runs"
SAMPLE_ARTIFACTS_DIR = PRODUCT_DIR / "sample_artifacts"
SCRIPT_IDEA = ROOT / "script_idea.md"
RUNNER = ROOT / "run_gemini_workflow.py"
VERSION = "0.1.0"


STAGES = [
    {
        "id": "scholar_scout",
        "name": "Scholar Scout",
        "artifact": "01_domain_context",
        "purpose": "Collect traceable literature evidence and source context.",
    },
    {
        "id": "sota_synthesizer",
        "name": "SOTA Synthesizer",
        "artifact": "02_sota_synthesis",
        "purpose": "Synthesize the corpus into SOTA boundaries and idea coverage.",
    },
    {
        "id": "gap_analyst",
        "name": "Gap Analyst",
        "artifact": "03_deep_gap_analysis",
        "purpose": "Classify and rank evidence-backed research gaps.",
    },
    {
        "id": "opportunity_architect",
        "name": "Research Opportunity Architect",
        "artifact": "04_research_opportunity",
        "purpose": "Turn high-value gaps into a scoped paper storyline.",
    },
    {
        "id": "final_reviewer",
        "name": "Final Reviewer",
        "artifact": "05_final_review",
        "purpose": "Stress-test novelty, evidence, feasibility, and experiments.",
    },
]


ARTIFACTS = {
    "01_domain_context": {
        "label": "Domain Context",
        "path": OUTPUTS_DIR / "01_Domain_Context.md",
        "sample_path": SAMPLE_ARTIFACTS_DIR / "01_Domain_Context.md",
    },
    "02_sota_synthesis": {
        "label": "SOTA Synthesis",
        "path": OUTPUTS_DIR / "02_SOTA_Synthesis.md",
        "sample_path": SAMPLE_ARTIFACTS_DIR / "02_SOTA_Synthesis.md",
    },
    "03_deep_gap_analysis": {
        "label": "Deep Gap Analysis",
        "path": OUTPUTS_DIR / "03_Deep_Gap_Analysis.md",
        "sample_path": SAMPLE_ARTIFACTS_DIR / "03_Deep_Gap_Analysis.md",
    },
    "04_research_opportunity": {
        "label": "Research Opportunity",
        "path": OUTPUTS_DIR / "04_Research_Opportunity_and_Storyline.md",
        "sample_path": SAMPLE_ARTIFACTS_DIR / "04_Research_Opportunity_and_Storyline.md",
    },
    "05_final_review": {
        "label": "Final Review",
        "path": OUTPUTS_DIR / "05_Final_Review_and_Revision_Notes.md",
        "sample_path": SAMPLE_ARTIFACTS_DIR / "05_Final_Review_and_Revision_Notes.md",
    },
}


PRODUCT = {
    "name": "AutoResearch Workflow",
    "version": VERSION,
    "positioning": "Personal API-first academic workflow for research idea validation and literature review planning.",
    "target_users": ["本科生", "科研初学者", "课题组成员"],
    "core_jobs": [
        "判断一个 research idea 是否已有相近研究覆盖",
        "梳理 SOTA、gap、研究机会和审稿风险",
        "把模糊选题转换成可讨论的论文故事线",
    ],
    "boundaries": [
        "个人本地使用",
        "不做用户系统",
        "不做数据库",
        "不做多人协作",
        "不替代正式系统性综述",
        "证据不足时必须标注 Needs more evidence",
    ],
    "stages": STAGES,
}


def read_text(path: Path) -> str:
    if not path.exists():
        return ""
    return path.read_text(encoding="utf-8", errors="replace")


def trim_text(text: str, limit: int = 520) -> str:
    clean = re.sub(r"\s+", " ", text).strip()
    if len(clean) <= limit:
        return clean
    return clean[: limit - 1].rstrip() + "..."


def artifact_status(content: str, exists: bool) -> str:
    if not exists:
        return "missing"
    if "Status: Pending generation" in content:
        return "template_ready"
    if "Needs more evidence" in content:
        return "needs_more_evidence"
    return "ready"


def resolve_artifact_file(meta: dict[str, Any]) -> tuple[Path, str]:
    path = meta["path"]
    content = read_text(path)
    if path.exists() and artifact_status(content, True) != "template_ready":
        return path, "workflow_output"

    sample_path = meta.get("sample_path")
    if sample_path and sample_path.exists():
        return sample_path, "sample_artifact"

    return path, "workflow_output"


def artifact_payload(artifact_id: str, include_content: bool = True) -> dict[str, Any]:
    meta = ARTIFACTS[artifact_id]
    path, source = resolve_artifact_file(meta)
    exists = path.exists()
    content = read_text(path)
    payload: dict[str, Any] = {
        "id": artifact_id,
        "label": meta["label"],
        "path": str(path),
        "source": source,
        "exists": exists,
        "status": artifact_status(content, exists),
        "chars": len(content),
        "summary": trim_text(content),
    }
    if include_content:
        payload["content"] = content
    return payload


def artifacts_payload(include_content: bool = True) -> dict[str, Any]:
    return {
        artifact_id: artifact_payload(artifact_id, include_content=include_content)
        for artifact_id in ARTIFACTS
    }


def stage_payloads() -> list[dict[str, Any]]:
    artifacts = artifacts_payload(include_content=False)
    result = []
    for stage in STAGES:
        artifact = artifacts[stage["artifact"]]
        if artifact["status"] == "ready":
            status = "done"
        elif artifact["status"] == "needs_more_evidence":
            status = "needs_more_evidence"
        elif artifact["status"] == "template_ready":
            status = "template_ready"
        else:
            status = "missing"
        result.append({**stage, "status": status, "artifact_status": artifact["status"]})
    return result


def default_idea() -> str:
    return read_text(SCRIPT_IDEA).strip()


def write_run_record(research_idea: str, mode: str, status: str, extra: dict[str, Any]) -> dict[str, Any]:
    RUNS_DIR.mkdir(parents=True, exist_ok=True)
    stamp = time.strftime("%Y%m%d-%H%M%S")
    safe_mode = re.sub(r"[^a-z0-9_-]+", "-", mode.lower()).strip("-") or "sample"
    run_id = f"{stamp}-{safe_mode}"
    run_dir = RUNS_DIR / run_id
    run_dir.mkdir(parents=True, exist_ok=True)

    record = {
        "run_id": run_id,
        "created_at": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
        "mode": mode,
        "status": status,
        "research_idea": research_idea,
        "stages": stage_payloads(),
        "artifacts": artifacts_payload(include_content=False),
        **extra,
    }
    (run_dir / "input.md").write_text(research_idea.strip() + "\n", encoding="utf-8")
    (run_dir / "run.json").write_text(json.dumps(record, ensure_ascii=False, indent=2), encoding="utf-8")
    return record


def run_live_workflow(research_idea: str) -> tuple[str, dict[str, Any]]:
    if not os.environ.get("GEMINI_API_KEY"):
        return "blocked", {"message": "Live mode requires GEMINI_API_KEY. Use sample mode for local review."}
    if not RUNNER.exists():
        return "blocked", {"message": f"Runner not found: {RUNNER}"}

    completed = subprocess.run(
        [sys.executable, str(RUNNER), "--stage", "all", "--user-idea", research_idea],
        cwd=str(ROOT),
        text=True,
        capture_output=True,
        timeout=900,
        check=False,
    )
    status = "completed" if completed.returncode == 0 else "failed"
    return status, {
        "returncode": completed.returncode,
        "stdout": completed.stdout[-4000:],
        "stderr": completed.stderr[-4000:],
    }


def json_bytes(payload: Any) -> bytes:
    return json.dumps(payload, ensure_ascii=False, indent=2).encode("utf-8")


def html_page() -> str:
    return """<!doctype html>
<html lang="zh-CN">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>AutoResearch Workflow</title>
  <style>
    :root {
      color-scheme: light;
      --bg: #f6f7f9;
      --surface: #ffffff;
      --ink: #1d2430;
      --muted: #657080;
      --line: #dce1e8;
      --blue: #2563eb;
      --green: #138a55;
      --amber: #b7791f;
      --red: #b42318;
      --chip: #eef2f7;
    }
    * { box-sizing: border-box; }
    body {
      margin: 0;
      background: var(--bg);
      color: var(--ink);
      font-family: Inter, ui-sans-serif, system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
      font-size: 14px;
      line-height: 1.5;
    }
    button, textarea, select {
      font: inherit;
    }
    .app {
      min-height: 100vh;
      display: grid;
      grid-template-columns: 280px minmax(0, 1fr);
    }
    aside {
      background: #171c24;
      color: #f7f8fb;
      padding: 22px 18px;
      border-right: 1px solid #10141a;
    }
    main {
      padding: 22px;
      max-width: 1280px;
      width: 100%;
      margin: 0 auto;
    }
    h1, h2, h3, p { margin-top: 0; }
    h1 { font-size: 22px; line-height: 1.2; margin-bottom: 8px; }
    h2 { font-size: 16px; margin-bottom: 10px; }
    h3 { font-size: 14px; margin-bottom: 8px; }
    .muted { color: var(--muted); }
    aside .muted { color: #a9b3c2; }
    .chips { display: flex; flex-wrap: wrap; gap: 8px; margin-top: 14px; }
    .chip {
      display: inline-flex;
      align-items: center;
      min-height: 26px;
      padding: 4px 8px;
      border-radius: 6px;
      background: var(--chip);
      color: #334155;
      border: 1px solid var(--line);
      white-space: nowrap;
    }
    aside .chip {
      background: #26303d;
      border-color: #323d4d;
      color: #eef2f7;
    }
    .grid {
      display: grid;
      grid-template-columns: minmax(320px, 420px) minmax(0, 1fr);
      gap: 16px;
      align-items: start;
    }
    .panel {
      background: var(--surface);
      border: 1px solid var(--line);
      border-radius: 8px;
      padding: 16px;
      min-width: 0;
    }
    textarea {
      width: 100%;
      min-height: 260px;
      resize: vertical;
      padding: 12px;
      border: 1px solid var(--line);
      border-radius: 8px;
      color: var(--ink);
      background: #fbfcfe;
    }
    .row { display: flex; gap: 10px; align-items: center; flex-wrap: wrap; }
    .toolbar { margin-top: 12px; }
    button {
      border: 1px solid #1d4ed8;
      border-radius: 7px;
      background: var(--blue);
      color: #fff;
      min-height: 36px;
      padding: 7px 12px;
      cursor: pointer;
    }
    button.secondary {
      background: #fff;
      color: var(--ink);
      border-color: var(--line);
    }
    button:disabled {
      cursor: not-allowed;
      opacity: .65;
    }
    select {
      min-height: 36px;
      border-radius: 7px;
      border: 1px solid var(--line);
      background: #fff;
      color: var(--ink);
      padding: 6px 10px;
    }
    .pipeline {
      display: grid;
      gap: 10px;
    }
    .stage {
      display: grid;
      grid-template-columns: 28px minmax(0, 1fr) auto;
      gap: 10px;
      align-items: start;
      padding: 11px;
      border: 1px solid var(--line);
      border-radius: 8px;
      background: #fbfcfe;
    }
    .num {
      width: 26px;
      height: 26px;
      border-radius: 50%;
      background: #e8eef8;
      color: #1d4ed8;
      display: grid;
      place-items: center;
      font-size: 12px;
      font-weight: 700;
    }
    .status {
      border-radius: 999px;
      padding: 4px 8px;
      font-size: 12px;
      background: #eef2f7;
      color: #475569;
      white-space: nowrap;
    }
    .status.done, .status.ready { color: var(--green); background: #eaf7f0; }
    .status.template_ready { color: var(--amber); background: #fff5df; }
    .status.missing, .status.failed { color: var(--red); background: #fff0ee; }
    .status.needs_more_evidence { color: var(--amber); background: #fff5df; }
    .tabs {
      display: flex;
      gap: 8px;
      flex-wrap: wrap;
      border-bottom: 1px solid var(--line);
      padding-bottom: 8px;
      margin-bottom: 12px;
    }
    .tab {
      border-color: var(--line);
      background: #fff;
      color: var(--ink);
      min-height: 32px;
      padding: 5px 9px;
    }
    .tab.active {
      border-color: var(--blue);
      background: #eff6ff;
      color: #1d4ed8;
    }
    pre {
      margin: 0;
      white-space: pre-wrap;
      overflow-wrap: anywhere;
      background: #0f172a;
      color: #e2e8f0;
      border-radius: 8px;
      padding: 14px;
      max-height: 520px;
      overflow: auto;
      font-size: 12px;
      line-height: 1.55;
    }
    .stack { display: grid; gap: 16px; }
    .notice {
      border: 1px solid #c7d2fe;
      background: #eef2ff;
      color: #27346a;
      border-radius: 8px;
      padding: 11px 12px;
      margin-bottom: 16px;
    }
    .kv {
      display: grid;
      grid-template-columns: 130px minmax(0, 1fr);
      gap: 8px;
      margin: 0;
    }
    .kv dt { color: var(--muted); }
    .kv dd { margin: 0; }
    code {
      background: #eef2f7;
      border: 1px solid var(--line);
      border-radius: 5px;
      padding: 1px 5px;
    }
    @media (max-width: 900px) {
      .app { grid-template-columns: 1fr; }
      aside { border-right: 0; }
      .grid { grid-template-columns: 1fr; }
      main { padding: 16px; }
    }
  </style>
</head>
<body>
  <div class="app">
    <aside>
      <h1>AutoResearch Workflow</h1>
      <p class="muted">个人版 API-first 学术工作流，用于科研 early-stage idea validation。</p>
      <div class="chips">
        <span class="chip">Personal Tool</span>
        <span class="chip">API-first</span>
        <span class="chip">No DB</span>
        <span class="chip">No Login</span>
      </div>
      <div style="height:18px"></div>
      <h2>边界</h2>
      <p class="muted">当前版本展示 workflow 闭环，不替代正式系统性综述，不承诺自动证明 novelty。</p>
      <h2>API</h2>
      <p class="muted"><code>POST /api/workflow/run</code></p>
      <p class="muted"><code>GET /api/workflow/artifacts</code></p>
    </aside>
    <main>
      <div class="notice">
        这是一个个人/课题组内部使用的本地工具：用 API 包装 agentic workflow，用极简界面展示输入、五阶段 agent pipeline、结构化输出和产品边界。
      </div>
      <div class="grid">
        <section class="panel">
          <h2>Research Idea</h2>
          <textarea id="idea" spellcheck="false"></textarea>
          <div class="row toolbar">
            <button id="runBtn">Run Sample</button>
            <button id="reloadBtn" class="secondary">Reload Artifacts</button>
            <select id="mode">
              <option value="sample">sample</option>
              <option value="live">live if GEMINI_API_KEY exists</option>
            </select>
          </div>
        </section>
        <div class="stack">
          <section class="panel">
            <h2>Agent Pipeline</h2>
            <div id="pipeline" class="pipeline"></div>
          </section>
          <section class="panel">
            <h2>Run Summary</h2>
            <dl class="kv">
              <dt>Status</dt><dd id="runStatus">Not started</dd>
              <dt>Run ID</dt><dd id="runId">-</dd>
              <dt>Mode</dt><dd id="runMode">-</dd>
              <dt>Decision</dt><dd>Review stage outputs Go / Revise / Stop when live artifacts are generated.</dd>
            </dl>
          </section>
        </div>
      </div>
      <div style="height:16px"></div>
      <section class="panel">
        <h2>Outputs</h2>
        <div id="tabs" class="tabs"></div>
        <pre id="artifact"></pre>
      </section>
    </main>
  </div>
  <script>
    const stageNames = {
      scholar_scout: "Scholar Scout",
      sota_synthesizer: "SOTA Synthesizer",
      gap_analyst: "Gap Analyst",
      opportunity_architect: "Research Opportunity Architect",
      final_reviewer: "Final Reviewer"
    };
    let artifacts = {};
    let activeArtifact = "01_domain_context";

    async function api(path, options = {}) {
      const res = await fetch(path, options);
      const text = await res.text();
      let data;
      try { data = JSON.parse(text); } catch (_) { data = text; }
      if (!res.ok) throw new Error(typeof data === "string" ? data : JSON.stringify(data));
      return data;
    }

    function statusLabel(status) {
      return String(status || "unknown").replaceAll("_", " ");
    }

    function renderPipeline(stages) {
      const el = document.getElementById("pipeline");
      el.innerHTML = "";
      stages.forEach((stage, index) => {
        const item = document.createElement("div");
        item.className = "stage";
        item.innerHTML = `
          <div class="num">${index + 1}</div>
          <div>
            <h3>${stage.name || stageNames[stage.id] || stage.id}</h3>
            <div class="muted">${stage.purpose || ""}</div>
          </div>
          <div class="status ${stage.status}">${statusLabel(stage.status)}</div>
        `;
        el.appendChild(item);
      });
    }

    function renderTabs() {
      const tabs = document.getElementById("tabs");
      tabs.innerHTML = "";
      Object.entries(artifacts).forEach(([id, artifact]) => {
        const btn = document.createElement("button");
        btn.className = "tab" + (id === activeArtifact ? " active" : "");
        btn.textContent = `${artifact.label} · ${statusLabel(artifact.status)}`;
        btn.onclick = () => {
          activeArtifact = id;
          renderTabs();
          renderArtifact();
        };
        tabs.appendChild(btn);
      });
    }

    function renderArtifact() {
      const artifact = artifacts[activeArtifact];
      document.getElementById("artifact").textContent = artifact ? artifact.content || artifact.summary || "" : "";
    }

    async function loadTemplate() {
      const data = await api("/api/workflow/template");
      document.getElementById("idea").value = data.default_research_idea || "";
      renderPipeline(data.stages || []);
    }

    async function loadArtifacts() {
      const data = await api("/api/workflow/artifacts");
      artifacts = data.artifacts || {};
      renderPipeline(data.stages || []);
      renderTabs();
      renderArtifact();
    }

    async function runWorkflow() {
      const btn = document.getElementById("runBtn");
      btn.disabled = true;
      document.getElementById("runStatus").textContent = "Running";
      try {
        const payload = {
          research_idea: document.getElementById("idea").value,
          mode: document.getElementById("mode").value
        };
        const data = await api("/api/workflow/run", {
          method: "POST",
          headers: {"Content-Type": "application/json"},
          body: JSON.stringify(payload)
        });
        document.getElementById("runStatus").textContent = data.status;
        document.getElementById("runId").textContent = data.run_id;
        document.getElementById("runMode").textContent = data.mode;
        renderPipeline(data.stages || []);
        await loadArtifacts();
      } catch (err) {
        document.getElementById("runStatus").textContent = err.message;
      } finally {
        btn.disabled = false;
      }
    }

    document.getElementById("runBtn").onclick = runWorkflow;
    document.getElementById("reloadBtn").onclick = loadArtifacts;
    loadTemplate().then(loadArtifacts);
  </script>
</body>
</html>"""


class Handler(BaseHTTPRequestHandler):
    server_version = "AutoResearchWorkflow/0.1"

    def log_message(self, fmt: str, *args: Any) -> None:
        sys.stderr.write("%s - - [%s] %s\n" % (self.address_string(), self.log_date_time_string(), fmt % args))

    def send_json(self, payload: Any, status: HTTPStatus = HTTPStatus.OK) -> None:
        body = json_bytes(payload)
        self.send_response(status.value)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")
        self.send_header("Access-Control-Allow-Methods", "GET, POST, OPTIONS")
        self.end_headers()
        self.wfile.write(body)

    def send_html(self, html: str) -> None:
        body = html.encode("utf-8")
        self.send_response(HTTPStatus.OK.value)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def read_json_body(self) -> dict[str, Any]:
        length = int(self.headers.get("Content-Length", "0") or "0")
        if length <= 0:
            return {}
        raw = self.rfile.read(length).decode("utf-8")
        try:
            data = json.loads(raw)
        except json.JSONDecodeError as exc:
            raise ValueError(f"Invalid JSON body: {exc}") from exc
        if not isinstance(data, dict):
            raise ValueError("JSON body must be an object.")
        return data

    def do_OPTIONS(self) -> None:
        self.send_response(HTTPStatus.NO_CONTENT.value)
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")
        self.send_header("Access-Control-Allow-Methods", "GET, POST, OPTIONS")
        self.end_headers()

    def do_GET(self) -> None:
        parsed = urllib.parse.urlparse(self.path)
        path = parsed.path.rstrip("/") or "/"

        if path == "/":
            self.send_html(html_page())
            return

        if path == "/api/health":
            self.send_json(
                {
                    "ok": True,
                    "service": "AutoResearch Workflow",
                    "version": VERSION,
                    "root": str(ROOT),
                    "live_enabled": bool(os.environ.get("GEMINI_API_KEY")),
                    "artifacts": artifacts_payload(include_content=False),
                }
            )
            return

        if path == "/api/product":
            self.send_json(PRODUCT)
            return

        if path == "/api/workflow/template":
            self.send_json(
                {
                    "input_schema": {
                        "research_idea": "string",
                        "mode": "sample | live",
                    },
                    "default_research_idea": default_idea(),
                    "stages": stage_payloads(),
                }
            )
            return

        if path == "/api/workflow/artifacts":
            self.send_json({"stages": stage_payloads(), "artifacts": artifacts_payload(include_content=True)})
            return

        artifact_prefix = "/api/workflow/artifacts/"
        if path.startswith(artifact_prefix):
            artifact_id = path[len(artifact_prefix) :]
            if artifact_id not in ARTIFACTS:
                self.send_json({"error": f"Unknown artifact: {artifact_id}"}, HTTPStatus.NOT_FOUND)
                return
            self.send_json(artifact_payload(artifact_id, include_content=True))
            return

        run_prefix = "/api/workflow/runs/"
        if path.startswith(run_prefix):
            run_id = path[len(run_prefix) :]
            run_file = RUNS_DIR / run_id / "run.json"
            if not run_file.exists():
                self.send_json({"error": f"Unknown run: {run_id}"}, HTTPStatus.NOT_FOUND)
                return
            self.send_json(json.loads(read_text(run_file)))
            return

        self.send_json({"error": "Not found"}, HTTPStatus.NOT_FOUND)

    def do_POST(self) -> None:
        parsed = urllib.parse.urlparse(self.path)
        path = parsed.path.rstrip("/") or "/"

        if path != "/api/workflow/run":
            self.send_json({"error": "Not found"}, HTTPStatus.NOT_FOUND)
            return

        try:
            body = self.read_json_body()
        except ValueError as exc:
            self.send_json({"error": str(exc)}, HTTPStatus.BAD_REQUEST)
            return

        research_idea = str(body.get("research_idea") or default_idea() or "Use script_idea.md as the research idea.")
        mode = str(body.get("mode") or "sample").lower().strip()
        if mode == "demo":
            mode = "sample"
        if mode not in {"sample", "live"}:
            self.send_json({"error": "mode must be sample or live"}, HTTPStatus.BAD_REQUEST)
            return

        if mode == "live":
            status, extra = run_live_workflow(research_idea)
        else:
            status, extra = "completed", {
                "message": "Sample mode created a local run record from current workflow artifacts.",
            }

        record = write_run_record(research_idea, mode, status, extra)
        record["outputs_url"] = f"/api/workflow/runs/{record['run_id']}"
        self.send_json(record)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", default=8765, type=int)
    args = parser.parse_args()

    RUNS_DIR.mkdir(parents=True, exist_ok=True)
    server = ThreadingHTTPServer((args.host, args.port), Handler)
    print(f"AutoResearch Workflow running at http://{args.host}:{args.port}")
    print("Press Ctrl+C to stop.")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nStopping server.")
    finally:
        server.server_close()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
