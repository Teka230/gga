---
name: evidence-board
version: "0.3.0"
description: Explore evidence and distinguish facts from interpretation.
type: pattern
conformance:
  minimum: L1
  target: L3
  required: [L0, L1]
  desired: [L2, L3]
uses: []
---

## Purpose
Explore evidence and distinguish facts from interpretation.

## Input contract
Stable evidence IDs, facts, source, scope, optional interpretations and uncertainty; default evidence ID.

## Visual contract
Show selected evidence, source and separate labeled interpretation. Avoid presenting a hypothesis as fact.

## Composition
May consume shared focus; incompatible evidence must be cleared or labeled independently scoped.

## Interaction contract
Select evidence and optional tone locally; render preprovided facts and interpretations without inference.

## State contract
Local evidence_id and tone; shared focus if declared; retain provenance and scope.

## Inference contract
Explain or Challenge the actual selected evidence with its fact, scope and tone; separate observation from inference and uncertainty.

## Fallback
Numbered evidence list and manual follow-up; no unsupported action claim.

## Acceptance criteria
Follow SPECIFICATION.md. Apply the fixture and all applicable common tests; pattern-specific tests are defined in conformance.md. Render the experience directly, not its source. No external data or custom infrastructure required.
