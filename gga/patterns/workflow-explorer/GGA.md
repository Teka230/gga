---
name: workflow-explorer
version: "0.3.0"
description: Navigate a staged process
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
Navigate a staged process

## Input contract
Step IDs, order/dependencies, statuses, source and allowed actions.

## Visual contract
Steps and statuses; blocked prerequisites explicit.

## Composition
May compose review-board and approval-gate.

## Interaction contract
Select steps and inspect prerequisites locally; no execution from selection.

## State contract
selected_step; statuses authoritative unless explicitly edited in scenario.

## Inference contract
Explain or request next step; actual execution subject to host authorization.

## Fallback
Ordered steps with status.

## Acceptance criteria
Apply the normative specification and pattern-specific conformance.md to the closed fixture. Render the experience directly. No external data or custom infrastructure required. All applicable common tests remain mandatory.
