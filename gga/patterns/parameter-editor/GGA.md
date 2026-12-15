---
name: parameter-editor
version: "0.3.0"
description: Edit typed parameters and previews locally.
type: pattern
conformance:
  minimum: L2
  target: L3
  required: [L0, L1, L2]
  desired: [L3]
uses: []
---

## Purpose
Edit typed parameters and previews locally.

## Input contract
Parameter IDs, types, units, initial values, ranges/steps, optional deterministic formulas and action intent.

## Visual contract
Show current values, units, limits, validation and derived outputs. Controls must be meaningful.

## Composition
Expose declared shared values to simulator or inference-action; keep local scope otherwise.

## Interaction contract
Validate each edit locally, recompute formula, reset explicitly. Reject out-of-range values and block invalid continuation.

## State contract
Mutable local values initialized once; derived total is read-only. Project current relevant inputs at activation.

## Inference contract
Optimize or explain current valid scenario; send actual inputs and derived values; receiver recomputes.

## Fallback
Static parameter table and manual edit instructions; clearly disclose no local calculation or action.

## Acceptance criteria
Follow SPECIFICATION.md. Apply the fixture and all applicable common tests; pattern-specific tests are defined in conformance.md. Render the experience directly, not its source. No external data or custom infrastructure required.
