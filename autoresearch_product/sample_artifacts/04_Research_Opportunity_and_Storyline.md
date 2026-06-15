# 04_Research_Opportunity_and_Storyline.md

Compact sample output for local review.

## 1. Highest-value Research Opportunities

- Counterfactual attribution of storage withholding under private degradation information
- Degradation-consistent operating envelopes for market monitoring
- Lightweight AutoResearch workflow for early-stage research idea validation

## 2. Opportunity-Gap-SOTA Mapping

| Opportunity | Linked Gap | Relevant SOTA | Differentiation Logic | Evidence Strength | Claim Boundary |
|---|---|---|---|---|---|
| Degradation-aware withholding attribution | G1 | Storage bidding, market simulation, agent behavior | Focuses on attribution rather than only profit optimization | Medium | Early-stage claim only |
| Personal AutoResearch workflow | G4 | Agent workflows, prompt templates | Converts expert research discussion into a reusable pipeline | Strong from user feedback | Internal tool, not full SaaS |

## 3. Recommended Core Research Opportunity

Build a counterfactual attribution framework that evaluates whether observed BESS withholding can be explained by any admissible degradation-consistent behavior before classifying it as harmful unexplained withholding risk.

## 4. Core Research Question

How can a market monitor distinguish legitimate battery-life preservation from harmful strategic withholding when degradation state and marginal degradation cost are privately observed?

## 5. Proposed Methodological Architecture

1. Construct a market-neutral counterfactual price scenario.
2. Define admissible degradation and effective-capacity parameter sets.
3. Generate a degradation-consistent withholding envelope.
4. Compare observed dispatch or bids against the envelope.
5. Flag only unexplained deviations with measurable market impact.

## 6. Paper Storyline

Electricity markets increasingly rely on storage resources, but storage behavior is harder to interpret than generator withholding. A storage unit can withhold discharge to manipulate prices, but it can also behave conservatively to preserve battery life. This creates an attribution problem. The proposed story is to shift from direct price-based judgment to counterfactual, degradation-aware explainability.

## 7. Candidate Contributions

- A regulator-facing definition of harmful unexplained storage withholding risk
- A degradation-consistent operating envelope for non-strategic storage behavior
- A counterfactual evaluation logic that avoids overclaiming manipulation
- A scoped workflow for translating literature gaps into defensible research opportunities

## 8. Validation Logic

The validation should test whether the framework can separate explainable conservative behavior from unexplained deviations under congestion, scarcity, and pivotal-resource scenarios.

## 9. Scope Control

The work should avoid claiming to recover true private degradation states. It should frame the output as a risk signal for enhanced monitoring rather than a definitive manipulation verdict.

## 10. Final Recommended Story

The most defensible story is not "storage withholding is always manipulation"; it is "market monitors need a degradation-aware attribution layer before labeling storage withholding as harmful."
