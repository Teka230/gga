---
name: hypothesis-explorer
version: "0.3.0"
description: Compare competing hypotheses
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
- ../evidence-board/GGA.md
---

## Purpose
Compare competing hypotheses

## Input contract
Hypothesis IDs, claims, status, supporting and contradicting evidence IDs, source.

## Visual contract
Clearly label hypotheses and evidence; no invented probabilities.

## Composition
Compose evidence-board; references must resolve.

## Interaction contract
Filter status and select hypothesis; reveal evidence locally.

## State contract
hypothesis_id,status_filter; no automatic status change.

## Inference contract
Challenge or investigate selected hypothesis; distinguish evidence and missing tests.

## Fallback
List claims and evidence.

## Acceptance criteria
Apply the normative specification and pattern-specific conformance.md to the closed fixture. Render the experience directly. No external data or custom infrastructure required. All applicable common tests remain mandatory.
