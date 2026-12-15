---
name: priority-board
version: "0.3.0"
description: Reorder work items and inspect priorities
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
Reorder work items and inspect priorities

## Input contract
Unique item IDs, labels, initial ordered IDs and optional constraints.

## Visual contract
Ordered list with visible ranks and status.

## Composition
May share item selection with workflow-explorer.

## Interaction contract
Move item up/down or equivalent; no duplicate/lost IDs.

## State contract
ordered_ids, selected_id; explicit reset.

## Inference contract
Recommend arbitration using actual order and selected item; no external write.

## Fallback
Numbered list with manual reorder prompt.

## Acceptance criteria
Apply the normative specification and pattern-specific conformance.md to the closed fixture. Render the experience directly. No external data or custom infrastructure required. All applicable common tests remain mandatory.
