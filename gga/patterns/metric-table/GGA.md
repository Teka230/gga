---
name: metric-table
version: "0.3.0"
description: Explore structured records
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
Explore structured records

## Input contract
Stable row IDs, typed columns, units, nullable cells and source.

## Visual contract
Headers, exact values, unknown labels; sort direction visible.

## Composition
Expose selected row to entity-explorer only by declared binding.

## Interaction contract
Sort ascending/descending; filter status; select a row. Null sorts last in both directions.

## State contract
sort_key, direction, status_filter, row_id; clear selection if filtered out.

## Inference contract
Interpret selected row using its ID and actual values.

## Fallback
Static table with explicit filter alternatives.

## Acceptance criteria
Apply the normative specification and pattern-specific conformance.md to the closed fixture. Render the experience directly. No external data or custom infrastructure required. All applicable common tests remain mandatory.
