---
name: scenario-simulator
version: "0.3.0"
description: Evaluate deterministic what-if scenarios
type: composite
conformance:
  minimum: L1
  target: L3
  required:
  - L0
  - L1
  desired:
  - L2
  - L3
uses:
- ../parameter-editor/GGA.md
---

## Purpose
Evaluate deterministic what-if scenarios

## Input contract
Typed parameters, valid ranges, explicit safe formula, units, baseline.

## Visual contract
Inputs plus current output and baseline delta; clearly synthetic.

## Composition
Compose parameter-editor; shared inputs are single source of truth.

## Interaction contract
Edit allowed values and calculate locally; reset baseline.

## State contract
quantity,unit_cost; totals derived; no arbitrary expression execution.

## Inference contract
Optimize current scenario; receiver independently recalculates.

## Fallback
Static scenario table, manual inputs.

## Acceptance criteria
Apply the normative specification and pattern-specific conformance.md to the closed fixture. Render the experience directly. No external data or custom infrastructure required. All applicable common tests remain mandatory.
