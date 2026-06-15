# Scholar Scout Skill Wrapper

## Purpose

This is a workflow wrapper for the existing `scholar-gemini / scholar_scout` skill.

Do not duplicate, rewrite, or override the existing Scholar Scout skill here. If a rewrite is requested, handle it as a separate task outside this wrapper.

## Execution Rule

When invoked by the Chief Research Orchestrator:

1. Read the user research idea and `script_idea.md`.
2. Use the existing `scholar-gemini / scholar_scout` skill to conduct literature search and extraction.
3. Write the result to `agentic_workflow/outputs/01_Domain_Context.md`.
4. Include enough traceable evidence for downstream SOTA synthesis to assess coverage.

## Required Output File

`agentic_workflow/outputs/01_Domain_Context.md`

## Minimum Quality Requirements

- Literature should be primarily from 2021 onward, with earlier foundational papers allowed when justified.
- Search strategy must be recorded.
- Screening criteria must be recorded.
- Inclusion/exclusion rationale must be recorded.
- Paper-level summaries must be structured and evidence-based.
- Innovation, limitation, and open problem fields must be present.
- Code availability should be marked when known.
- Uncertain evidence must be marked as `Needs more evidence`.
