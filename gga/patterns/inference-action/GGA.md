---
name: inference-action
version: "0.3.0"
description: Trigger a contextual model turn from an explicit control.
type: primitive
conformance:
  minimum: L0
  target: L3
  required: [L0]
  desired: [L1, L3]
uses: []
---

## Purpose
Trigger a contextual model turn from an explicit control.

## Input contract
An action ID, label, intent, stable context ID and allowed state fields; optional revision. No external mutation implied.

## Visual contract
Show an explicit action with meaningful label and concise context; no misleading approval language.

## Composition
May consume a parent state projection; never invent inaccessible fields.

## Interaction contract
Activation only; no local editing required. If inputs are supplied by parent, capture them at click time.

## State contract
Context ID and action-required fields remain bound to the current source. No independent mutable state required.

## Inference contract
Send action, intent, context and current required fields. Receiver validates before responding. Never interpret activation as authorization for unrelated operations.

## Fallback
Offer a manual prompt containing current known context. Do not claim L3.

## Acceptance criteria
Follow SPECIFICATION.md. Apply the fixture and all applicable common tests; pattern-specific tests are defined in conformance.md. Render the experience directly, not its source. No external data or custom infrastructure required.
