---
name: metric-card
version: "0.3.0"
description: Present a single meaningful metric.
type: primitive
conformance:
  minimum: L1
  target: L1
  required: [L0, L1]
  desired: []
uses: []
---

## Purpose
Present a single meaningful metric.

## Input contract
Stable entity and metric IDs, numeric or unknown value, unit, source and optional baseline with same unit.

## Visual contract
Emphasize current value and label; show baseline and signed delta only when comparable; unknown explicitly displayed.

## Composition
May consume shared selected entity; no independent action required.

## Interaction contract
None required; parent may change bound data.

## State contract
Read-only input; no mutable local state.

## Inference contract
None required; compose inference-action when explanation is needed.

## Fallback
Use labeled text with exact value and units.

## Acceptance criteria
Follow SPECIFICATION.md. Apply the fixture and all applicable common tests; pattern-specific tests are defined in conformance.md. Render the experience directly, not its source. No external data or custom infrastructure required.
