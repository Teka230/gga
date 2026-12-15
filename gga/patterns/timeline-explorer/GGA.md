---
name: timeline-explorer
version: "0.3.0"
description: Explore ordered dated events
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
Explore ordered dated events

## Input contract
Stable event IDs, timestamps with timezone, descriptions and provenance.

## Visual contract
Chronological sequence with explicit gaps; no fabricated interpolation.

## Composition
May share period with evidence-board.

## Interaction contract
Filter inclusive UTC date interval and select event.

## State contract
start,end,event_id; clear incompatible event.

## Inference contract
Analyze actual selected interval and event IDs; distinguish sequence from causation.

## Fallback
Ordered dated list.

## Acceptance criteria
Apply the normative specification and pattern-specific conformance.md to the closed fixture. Render the experience directly. No external data or custom infrastructure required. All applicable common tests remain mandatory.
