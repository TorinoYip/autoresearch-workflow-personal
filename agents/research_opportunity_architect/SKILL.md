# Research Opportunity Architect Skill

## Task

Read the approved SOTA synthesis and gap analysis, then construct a research opportunity and paper storyline that can support later introduction writing, contribution design, and experiment planning.

## Allowed Inputs

- `agentic_workflow/outputs/02_SOTA_Synthesis.md`
- `agentic_workflow/outputs/03_Deep_Gap_Analysis.md`
- `script_idea.md`
- User research idea

Do not use `01_Domain_Context.md` directly unless the orchestrator requests clarification. Prefer the approved synthesis and gap files.

## Required Output

Write:

- `agentic_workflow/outputs/04_Research_Opportunity_and_Storyline.md`

## Required Structure

```markdown
# 04_Research_Opportunity_and_Storyline.md

## 1. Highest-value Research Opportunities

## 2. Opportunity-Gap-SOTA Mapping

| Opportunity | Linked Gap | Relevant SOTA | Differentiation Logic | Evidence Strength | Claim Boundary |
|---|---|---|---|---|---|

## 3. Recommended Core Research Opportunity

## 4. Core Research Question

## 5. Proposed Methodological Architecture

## 6. Paper Storyline

### 6.1 Real-world Tension
### 6.2 Why Existing Literature Is Insufficient
### 6.3 What the Identified Gap Enables as a Research Direction
### 6.4 Proposed Solution Logic
### 6.5 Contribution Logic in the Storyline

## 7. Candidate Contributions

## 8. Validation Logic and Case Study Outline

## 9. Baseline and Ablation Design

## 10. Target Venue Fit

## 11. Scope Control

## 12. Risks and Mitigation

## 13. Final Recommended Story
```

## Method

1. Start from the top-ranked gaps.
2. Convert each gap into one or more possible research opportunities.
3. Reject opportunities that lack evidence, are too broad, or cannot be validated.
4. Select the opportunity with the best balance of apparent novelty based on the approved SOTA synthesis, feasibility, and paper-story clarity.
5. Translate the opportunity into a research question, method architecture, contribution set, and validation plan.

## Constraints

- Do not invent missing literature support.
- Do not claim the work is already completed.
- Do not propose an experiment that cannot support the intended claims.
- If a claim is not yet supported, mark it as a proposed claim or `Needs more evidence`.
- If SOTA-gap linkage is weak, downgrade the opportunity, narrow the claim, or reject it instead of filling the gap rhetorically.
