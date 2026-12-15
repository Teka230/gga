---
name: comparator
version: "0.3.0"
description: Compare entities using aligned metrics.
type: pattern
conformance:
  minimum: L1
  target: L3
  required: [L0, L1]
  desired: [L2, L3]
uses: []
---

## Purpose
Compare entities using aligned metrics.

## Input contract
Stable entity IDs, metric IDs, values, units, provenance; missing values explicitly unknown.

## Visual contract
Use common zero-based scale for nonnegative bar counts; exact labels and values; do not compare incompatible units or unknowns.

## Composition
May consume shared entity selection; metric state local unless explicitly shared.

## Interaction contract
Select common metric; update values and signed A-minus-B delta locally without a model turn.

## State contract
Default metric from fixture; preserve entity identity across order changes. Current metric and IDs projected.

## Inference contract
Explain selected difference with exact values, units and direction; avoid unsupported causality.

## Fallback
Static chart or exact comparison table; manual explanation request if no native action.

## Acceptance criteria
Follow SPECIFICATION.md. Apply the fixture and all applicable common tests; pattern-specific tests are defined in conformance.md. Render the experience directly, not its source. No external data or custom infrastructure required.
