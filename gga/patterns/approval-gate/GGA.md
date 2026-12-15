---
name: approval-gate
version: "0.3.0"
description: Capture explicit decision on a specific proposal
type: pattern
conformance:
  minimum: L0
  target: L3
  required:
  - L0
  desired:
  - L1
  - L3
uses: []
---

## Purpose
Capture explicit decision on a specific proposal

## Input contract
Proposal ID, revision, exact scope, allowed decisions and consequences; no implicit authorization.

## Visual contract
Show proposal and distinct Approve, Reject, Request changes actions; neutral default.

## Composition
Consume review-board revision only if explicit binding; host authorization remains authoritative.

## Interaction contract
No L2 required; selecting an action starts a model turn, optional review inputs declared separately.

## State contract
Immutable proposal ID/revision/scope; no default approval.

## Inference contract
Transmit explicit decision and exact revision; receiver checks freshness and scope; rejection/ambiguity never consent. No external operation solely from this control.

## Fallback
Manual explicit decision with proposal ID/revision; not L3.

## Acceptance criteria
Apply the normative specification and pattern-specific conformance.md to the closed fixture. Render the experience directly. No external data or custom infrastructure required. All applicable common tests remain mandatory.
