---
name: dashboard
version: "0.3.0"
description: Summarize multiple indicators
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
- ../metric-card/GGA.md
- ../comparator/GGA.md
---

## Purpose
Summarize multiple indicators

## Input contract
Record IDs, groups, metric definitions, units and sources.

## Visual contract
KPI cards and comparison chart; do not aggregate unlike units.

## Composition
Compose metric-card and comparator; shared group filter.

## Interaction contract
Filter group; count records and sum failures locally.

## State contract
group default all; immutable records; derived totals.

## Inference contract
Diagnose selected group with totals and coverage; avoid causal claims.

## Fallback
Grouped table and totals.

## Acceptance criteria
Apply the normative specification and pattern-specific conformance.md to the closed fixture. Render the experience directly. No external data or custom infrastructure required. All applicable common tests remain mandatory.
