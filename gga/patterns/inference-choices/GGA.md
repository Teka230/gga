---
name: inference-choices
version: "0.3.0"
description: Generate distinct contextual continuation options.
type: pattern
conformance:
  minimum: L0
  target: L3
  required: [L0]
  desired: [L1, L3]
uses: ["../inference-action/GGA.md"]
---

## Purpose
Generate distinct contextual continuation options.

## Input contract
Topic/context ID, allowed intent scope, requested option count and domain facts; options may be supplied or generated.

## Visual contract
Present distinct concise labeled choices, each with a meaningful purpose; exactly requested count when feasible.

## Composition
Each choice is an inference-action; bind its own intent and context.

## Interaction contract
No local interaction required for direct choices. A click initiates a new turn.

## State contract
Each generated choice has a stable ID and immutable intent within the rendered revision.

## Inference contract
Transmit chosen ID, exact intent and context plus parent projection if required. Do not execute every option.

## Fallback
Numbered manual follow-up prompts; no L3 claim.

## Acceptance criteria
Follow SPECIFICATION.md. Apply the fixture and all applicable common tests; pattern-specific tests are defined in conformance.md. Render the experience directly, not its source. No external data or custom infrastructure required.
