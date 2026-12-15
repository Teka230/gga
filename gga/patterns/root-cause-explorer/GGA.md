---
name: root-cause-explorer
version: "0.3.0"
description: Explore candidate causal paths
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
- ../hypothesis-explorer/GGA.md
- ../evidence-board/GGA.md
---

## Purpose
Explore candidate causal paths

## Input contract
Node IDs, parent links, evidence, status and root symptom; detect cycles.

## Visual contract
Tree or graph with candidate vs verified labels.

## Composition
Compose hypothesis-explorer and evidence-board.

## Interaction contract
Expand/collapse branches; select node and show path.

## State contract
expanded IDs, selected_node; immutable graph.

## Inference contract
Investigate selected path and propose verification; do not assert root cause without evidence.

## Fallback
Indented candidate tree.

## Acceptance criteria
Apply the normative specification and pattern-specific conformance.md to the closed fixture. Render the experience directly. No external data or custom infrastructure required. All applicable common tests remain mandatory.
