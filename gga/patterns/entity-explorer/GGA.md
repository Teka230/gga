---
name: entity-explorer
version: "0.3.0"
description: Inspect an entity and its attributes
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
Inspect an entity and its attributes

## Input contract
Stable entity IDs, labels, attributes, provenance, optional categories.

## Visual contract
List selector plus detail panel; unknown explicitly marked.

## Composition
Shared selected_entity only via declared binding.

## Interaction contract
Select entity and filter category locally.

## State contract
entity_id, category; reset selection if excluded.

## Inference contract
Deepen selected entity using ID and known attributes.

## Fallback
Numbered entity records.

## Acceptance criteria
Apply the normative specification and pattern-specific conformance.md to the closed fixture. Render the experience directly. No external data or custom infrastructure required. All applicable common tests remain mandatory.
