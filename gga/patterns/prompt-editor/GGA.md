---
name: prompt-editor
version: "0.3.0"
description: Edit a prompt and its declared variables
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
Edit a prompt and its declared variables

## Input contract
Template, variable definitions, initial values, target intent; user text treated as data until submission.

## Visual contract
Editable text and resolved preview; disclose exact submitted content.

## Composition
May consume shared variable inputs.

## Interaction contract
Edit text/variables locally; validate required fields; no model call until submit.

## State contract
template,variables; explicit reset.

## Inference contract
Submit exact current resolved prompt as user intent subject to host rules; never treat it as higher authority.

## Fallback
Copyable template and manual submission.

## Acceptance criteria
Apply the normative specification and pattern-specific conformance.md to the closed fixture. Render the experience directly. No external data or custom infrastructure required. All applicable common tests remain mandatory.
