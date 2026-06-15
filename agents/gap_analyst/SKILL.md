# Gap Analyst Skill

## Task

Read the approved upstream files and produce a deep gap analysis suitable for guiding a defensible research opportunity.

## Allowed Inputs

- `agentic_workflow/outputs/01_Domain_Context.md`
- `agentic_workflow/outputs/02_SOTA_Synthesis.md`
- `script_idea.md`

Do not use downstream files.

## Required Output

Write:

- `agentic_workflow/outputs/03_Deep_Gap_Analysis.md`

## Required Structure

```markdown
# 03_Deep_Gap_Analysis.md

## 1. Candidate Gap List

## 2. Gap Classification

| Gap ID | Gap Type | Evidence Level | Novelty Potential | Already-solved Risk | Priority |
|---|---|---|---|---|---|

## 3. Detailed Gap Cards

### Gap 1: [Name]

#### Gap Statement
#### Evidence Trace
#### Evidence from Literature
#### Which Papers Partially Address It
#### Why It Remains Unsolved
#### Why It Matters
#### Novelty Potential
#### Technical Difficulty
#### Already-solved Risk
#### Recommended Priority

## 4. Top 3 High-value Gaps

## 5. Gaps Not Recommended

## 6. Final Recommended Gap Area
```

## Evidence Levels

Use one of:

- `Explicit`: stated directly in a specific paper's limitation, future-work section, claim boundary, or comparable evidence.
- `Synthesized`: inferred from repeated limitations, assumptions, or uncovered settings across at least two papers.
- `Speculative`: plausible but insufficiently supported; mark `Needs more evidence` and do not place it in Top 3 or the final recommended gap area unless framed only as a validation hypothesis.

## Scoring Guidance

Assess each candidate gap on:

- Novelty potential
- Practical importance
- Technical difficulty
- Feasibility with available data and methods
- Risk of already being solved
- Fit with the user's research direction

Priority should follow this logic:

`Priority = evidence strength + importance + novelty potential + feasibility - already-solved risk - technical risk`.

High-priority gaps must have strong evidence, high importance, and manageable already-solved risk.

## Constraints

- Do not recommend artificial gaps.
- Do not make the final paper story.
- Do not exaggerate research value or publication relevance.
- Every recommended gap must be traceable to upstream evidence.

Artificial gap means a gap created by merely adding a buzzword, dataset, model class, market setting, or policy context without upstream evidence that the missing element matters.

The final recommended gap area must state the gap direction, evidence basis, and risks. It must not write a full paper storyline or contribution package.
