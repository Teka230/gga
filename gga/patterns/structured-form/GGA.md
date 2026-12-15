---
name: structured-form
version: "0.3.0"
description: Collect typed structured inputs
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
Collect typed structured inputs

## Input contract
Field IDs, types, defaults, required rules and conditional visibility; explicit consent when relevant.

## Visual contract
Labeled inputs, errors, conditional fields and summary.

## Composition
May feed parameter-editor; only declared validated fields shared.

## Interaction contract
Validate locally; hidden fields excluded from submission; clear or independently retain with disclosure.

## State contract
values, visible_fields, errors; no implicit defaults for required missing inputs.

## Inference contract
Submit actual valid visible values; receiver revalidates.

## Fallback
Numbered questions and manual response.

## Acceptance criteria
Apply the normative specification and pattern-specific conformance.md to the closed fixture. Render the experience directly. No external data or custom infrastructure required. All applicable common tests remain mandatory.
