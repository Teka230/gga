---
name: review-board
version: "0.3.0"
description: Review proposed changes and comments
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
Review proposed changes and comments

## Input contract
Proposal ID/revision, change IDs, before/after values and source.

## Visual contract
Side-by-side or diff view, exact changes, per-change review status.

## Composition
May share proposal revision and review decisions with approval-gate.

## Interaction contract
Select change, mark accepted/rejected/needs-review locally; no external mutation.

## State contract
decisions keyed by change ID, proposal revision; reset or invalidate on revision change.

## Inference contract
Request revision or summarize actual decisions and comments.

## Fallback
Numbered diff and manual decisions.

## Acceptance criteria
Apply the normative specification and pattern-specific conformance.md to the closed fixture. Render the experience directly. No external data or custom infrastructure required. All applicable common tests remain mandatory.
