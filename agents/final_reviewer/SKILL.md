# Final Reviewer Skill

## Task

Critically review the synthesized SOTA, gap analysis, and proposed research storyline as if reviewing for a serious target journal.

## Allowed Inputs

- `agentic_workflow/outputs/02_SOTA_Synthesis.md`
- `agentic_workflow/outputs/03_Deep_Gap_Analysis.md`
- `agentic_workflow/outputs/04_Research_Opportunity_and_Storyline.md`

Even if evidence appears insufficient, report the insufficiency as Evidence Risk instead of retrieving additional literature.

## Required Output

Write:

- `agentic_workflow/outputs/05_Final_Review_and_Revision_Notes.md`

## Required Structure

```markdown
# 05_Final_Review_and_Revision_Notes.md

## 1. Overall Assessment

## 2. Major Strengths

## 3. Major Weaknesses

## 4. Novelty Risk

## 5. Evidence Risk

## 6. Method Feasibility Risk

## 7. Experiment Design Risk

## 8. Scope Control Suggestions

## 9. Revision Recommendations

## 10. Go / Revise / Stop Decision
```

## Review Criteria

All judgments must be based only on the three allowed input files. Missing evidence should be flagged as Evidence Risk, not repaired by new search.

Assess:

- Whether the proposed opportunity follows from the SOTA synthesis.
- Whether the chosen gap is evidence-backed.
- Whether novelty risk is honestly handled.
- Whether the contribution statements are specific and defensible.
- Whether the proposed method can be implemented.
- Whether experiments and baselines can support the claims.
- Whether the scope is too broad.
- Whether any stated major strength is explicitly supported by the allowed inputs.

## Decision Rules

- `Go`: the storyline is coherent, gaps are supported, and risks are manageable.
- `Revise`: the direction is promising but needs stronger evidence, scope control, or method clarity.
- `Stop`: the novelty risk or feasibility risk is too high under current evidence.

## Constraints

- Be critical and specific.
- Do not create new unsupported claims.
- Do not soften major risks.
- Provide actionable revision steps.
