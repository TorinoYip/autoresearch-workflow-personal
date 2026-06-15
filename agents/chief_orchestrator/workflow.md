# Automated Literature Research Workflow

## 1. Workflow Type

This system uses an orchestrator-led sequential multi-agent pipeline.

Agents do not conduct free-form discussion. They pass structured Markdown files between stages.

The diagram omits the repeated approval loop for readability. After each stage output, the Chief Research Orchestrator runs a quality gate; failed outputs return to the same responsible agent for revision before downstream agents may use them.

```text
User Research Idea / script_idea.md
        |
        v
Chief Research Orchestrator Agent
        |
        v
Scholar Scout Agent
        |
        v
outputs/01_Domain_Context.md
        |
        v
SOTA Synthesizer Agent
        |
        v
outputs/02_SOTA_Synthesis.md
        |
        v
Gap Analyst Agent
        |
        v
outputs/03_Deep_Gap_Analysis.md
        |
        v
Research Opportunity Architect Agent
        |
        v
outputs/04_Research_Opportunity_and_Storyline.md
        |
        v
Final Reviewer Agent
        |
        v
outputs/05_Final_Review_and_Revision_Notes.md
```

## 2. Directory Contract

All workflow files live under `agentic_workflow/`.

```text
agentic_workflow/
  agents/
    chief_orchestrator/
      AGENT.md
      workflow.md
    scholar_scout/
      AGENT.md
      SKILL.md
    sota_synthesizer/
      AGENT.md
      SKILL.md
    gap_analyst/
      AGENT.md
      SKILL.md
    research_opportunity_architect/
      AGENT.md
      SKILL.md
    final_reviewer/
      AGENT.md
      SKILL.md
  outputs/
    01_Domain_Context.md
    02_SOTA_Synthesis.md
    03_Deep_Gap_Analysis.md
    04_Research_Opportunity_and_Storyline.md
    05_Final_Review_and_Revision_Notes.md
```

## 3. Agent Sequence

### Stage 1: Scholar Scout Agent

Input:

- `script_idea.md`
- User research idea
- Search constraints

Output:

- `agentic_workflow/outputs/01_Domain_Context.md`

Instruction:

- Use `agents/scholar_scout/SKILL.md` as the workflow wrapper.
- If an external `scholar-gemini / scholar_scout` implementation is available, invoke it behind that wrapper instead of rewriting its procedure here.

### Stage 2: SOTA Synthesizer Agent

Input:

- `agentic_workflow/outputs/01_Domain_Context.md`
- `script_idea.md`
- User research idea

Output:

- `agentic_workflow/outputs/02_SOTA_Synthesis.md`

Special duty:

- Perform Research Idea Coverage Check as part of SOTA synthesis.

### Stage 3: Gap Analyst Agent

Input:

- `agentic_workflow/outputs/01_Domain_Context.md`
- `agentic_workflow/outputs/02_SOTA_Synthesis.md`
- `script_idea.md`

Output:

- `agentic_workflow/outputs/03_Deep_Gap_Analysis.md`

### Stage 4: Research Opportunity Architect Agent

Input:

- `agentic_workflow/outputs/02_SOTA_Synthesis.md`
- `agentic_workflow/outputs/03_Deep_Gap_Analysis.md`
- `script_idea.md`
- User research idea

Output:

- `agentic_workflow/outputs/04_Research_Opportunity_and_Storyline.md`

### Stage 5: Final Reviewer Agent

Input:

- `agentic_workflow/outputs/02_SOTA_Synthesis.md`
- `agentic_workflow/outputs/03_Deep_Gap_Analysis.md`
- `agentic_workflow/outputs/04_Research_Opportunity_and_Storyline.md`

Output:

- `agentic_workflow/outputs/05_Final_Review_and_Revision_Notes.md`

## 4. Rework Logic

Stage-specific conditions below extend the generic quality gate in `AGENT.md`. If either the generic gate or the stage-specific gate fails, the orchestrator requests rework.

Rework uses the same responsible agent and the same output file path. The revised file overwrites the failed file unless the user requests versioning. The orchestrator then reruns the relevant quality gate. If repeated revisions still fail, the orchestrator stops the pipeline and reports `Needs user decision`.

### 4.1 Scholar Scout Rework Conditions

Request revision if:

- `01_Domain_Context.md` does not exist.
- The corpus is obviously smaller than requested.
- Many included works are earlier than 2021 without justification.
- Search strategy is missing.
- Code status is not marked.
- Innovation and limitation fields are missing.

### 4.2 SOTA Synthesizer Rework Conditions

Request revision if:

- The output is only paper-by-paper summary.
- Problem taxonomy is missing.
- Method taxonomy is missing.
- SOTA boundary is missing.
- Research Idea Coverage Check is missing.
- It does not judge whether the user's idea is already covered.

### 4.3 Gap Analyst Rework Conditions

Request revision if:

- Gaps are vague, for example only saying `more research is needed`.
- Gaps lack evidence sources.
- Explicit, synthesized, and speculative gaps are not distinguished.
- Priority ranking is missing.
- Already-solved risk is missing.

### 4.4 Research Opportunity Architect Rework Conditions

Request revision if:

- Opportunities are not linked to gaps.
- The story is detached from SOTA.
- Contributions are generic.
- Experiment design is missing.
- Scope control is missing.
- Target venue judgment is casual or unsupported.

### 4.5 Final Reviewer Rework Conditions

Request revision if:

- It only praises the proposal.
- Novelty risk is missing.
- Evidence risk is missing.
- Revision suggestions are missing.
- Go / Revise / Stop decision is missing.

## 5. Global Anti-Hallucination Rules

All agents must follow these rules:

1. Do not fabricate papers, authors, venues, citations, code repositories, datasets, or results.
2. Do not claim `no prior work exists` unless the current corpus provides strong search evidence.
3. Do not treat speculative gaps as confirmed gaps.
4. Do not describe a research opportunity as an already completed contribution.
5. Do not create claims detached from upstream files.
6. If evidence is insufficient, write `Needs more evidence`.
7. If existing work partially covers the user's idea, explicitly mark novelty risk.
8. Prefer conservative, auditable, revisable conclusions.

## 6. Final Completion Checklist

The workflow is complete only when all files exist and pass quality gates:

- `agentic_workflow/outputs/01_Domain_Context.md`
- `agentic_workflow/outputs/02_SOTA_Synthesis.md`
- `agentic_workflow/outputs/03_Deep_Gap_Analysis.md`
- `agentic_workflow/outputs/04_Research_Opportunity_and_Storyline.md`
- `agentic_workflow/outputs/05_Final_Review_and_Revision_Notes.md`

Orchestrator status, revision requests, and final checklist are runtime outputs unless explicitly requested as a separate file.
