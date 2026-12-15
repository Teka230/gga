---
name: scoreboard
version: "0.3.0"
description: Summarize a result and status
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
Summarize a result and status

## Input contract
Entity IDs, scores, status, scoring unit, source.

## Visual contract
Paired scores, status and winner only when final; ties explicit.

## Composition
Read shared focus; never reorder identities by focus.

## Interaction contract
Select entity to display its score and status locally.

## State contract
selected_entity; default north. Scores immutable.

## Inference contract
Analyze selected entity and final result; send ID, score, status and opponent.

## Fallback
Labeled score table.

## Acceptance criteria
Apply the normative specification and pattern-specific conformance.md to the closed fixture. Render the experience directly. No external data or custom infrastructure required. All applicable common tests remain mandatory.
