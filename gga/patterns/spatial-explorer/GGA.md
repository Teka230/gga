---
name: spatial-explorer
version: "0.3.0"
description: Explore spatial observations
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
Explore spatial observations

## Input contract
Coordinate system, bounds, points with IDs and units, optional zones.

## Visual contract
Plot exact coordinates with axis orientation and legend; no interpolation.

## Composition
May share selected zone with metric-table.

## Interaction contract
Select a zone; locally count points within declared bounds.

## State contract
zone_id; half-open interior boundaries; outer maximum inclusive.

## Inference contract
Interpret selected zone and point IDs; no invented density or causal mechanism.

## Fallback
Coordinate table grouped by zone.

## Acceptance criteria
Apply the normative specification and pattern-specific conformance.md to the closed fixture. Render the experience directly. No external data or custom infrastructure required. All applicable common tests remain mandatory.
