---
name: constraint-builder
version: "0.3.0"
description: Define hard requirements and soft preferences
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
Define hard requirements and soft preferences

## Input contract
Constraint IDs, type hard/preference, allowed operators and values, optional units.

## Visual contract
Separate mandatory requirements from preferences; highlight contradictions.

## Composition
May feed decision-matrix or scenario-simulator.

## Interaction contract
Edit value/type; check same-field incompatible bounds locally.

## State contract
constraints keyed by ID; validate before submission.

## Inference contract
Propose options respecting actual hard constraints; preferences not silently made mandatory.

## Fallback
Structured constraint list.

## Acceptance criteria
Apply the normative specification and pattern-specific conformance.md to the closed fixture. Render the experience directly. No external data or custom infrastructure required. All applicable common tests remain mandatory.
