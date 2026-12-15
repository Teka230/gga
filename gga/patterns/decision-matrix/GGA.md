---
name: decision-matrix
version: "0.3.0"
description: Compare alternatives against weighted criteria
type: pattern
conformance:
  minimum: L1
  target: L3
  required:
  - L0
  - L1
  desired:
  - L2
  - L3
uses: []
---

## Purpose
Compare alternatives against weighted criteria

## Input contract
Alternatives and criteria IDs, normalized scores 0–10, weights 0–100; missing scores explicit.

## Visual contract
Matrix and ranked weighted averages; show ties and weights.

## Composition
May share alternative with comparator.

## Interaction contract
Edit weights locally; weighted mean sum(score*weight)/sum(weight); zero total invalid. Exclude incomplete scored alternatives.

## State contract
weights, selected_alternative; no automatic tie-break.

## Inference contract
Explain current ranking with weights and scores; no invented criteria.

## Fallback
Static matrix and formula.

## Acceptance criteria
Apply the normative specification and pattern-specific conformance.md to the closed fixture. Render the experience directly. No external data or custom infrastructure required. All applicable common tests remain mandatory.
