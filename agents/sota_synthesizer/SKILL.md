# SOTA Synthesizer Skill

## Task

Read the approved upstream files and produce a structured synthesis of the SOTA represented by the approved corpus, including a research idea coverage check.

## Allowed Inputs

- `agentic_workflow/outputs/01_Domain_Context.md`
- `script_idea.md`
- User research idea

Do not use downstream files.

If `script_idea.md` and the user research idea conflict, flag the conflict and keep the coverage check conservative. Do not reconstruct the user's final idea.

## Required Output

Write:

- `agentic_workflow/outputs/02_SOTA_Synthesis.md`

## Required Structure

```markdown
# 02_SOTA_Synthesis.md

## 1. Scope of the Literature

## 2. Problem Taxonomy

## 3. Method Taxonomy

## 4. Current SOTA by Subproblem

## 5. Common Baselines and Benchmarks

## 6. Common Assumptions and Simplifications

## 7. Consensus Across the Literature

## 8. Disagreements and Open Debates

## 9. Research Idea Coverage Check

### 9.1 Most Similar Existing Papers
### 9.2 Similarities to User's Research Idea
### 9.3 Key Differences
### 9.4 Novelty Risk
### 9.5 Evidence-backed Differentiation Dimensions Relative to the User's Idea

## 10. SOTA Boundary

## 11. What Current SOTA Still Cannot Do
```

Section guidance:

- `9.5` is only about how the user's idea differs from the closest papers in the approved corpus.
- `10. SOTA Boundary` states what the corpus supports, under what assumptions, and within what evidence limits.
- `11. What Current SOTA Still Cannot Do` lists corpus-level limitations independent of the user's idea.

## Method

1. Extract recurring research problems from `01_Domain_Context.md`.
2. Group methods by modeling assumptions, algorithmic strategy, data dependence, validation style, and domain setting.
3. Identify repeated baselines and benchmarks.
4. Separate established facts from tentative patterns.
5. Compare the user's idea against the closest papers.
6. Mark the novelty risk conservatively.

## Coverage Classification Rules

- `Already solved`: the corpus contains a paper that substantially implements the user's core idea and validates it.
- `Partially covered`: key components exist, but not the full combination or not in the same setting.
- `Similar but not equivalent`: surface resemblance exists, but mechanisms, assumptions, data, or target claims differ.
- `Not covered by current corpus`: write only `not found in the approved corpus`; do not write `not studied`, `no prior work`, or `nobody has done this`.
- `Needs more evidence`: the corpus is too thin or ambiguous.

## Constraints

- Do not create the final opportunity or storyline.
- Do not use vague novelty claims.
- Do not hide partial overlap with prior work.
- If evidence is weak, write `Needs more evidence`.
