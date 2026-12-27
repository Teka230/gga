---
name: response-posture-selector
version: "0.3.0"
description: Let the user choose how to answer one pending request.
type: composite
conformance:
  minimum: L0
  target: L3
  required: [L0]
  desired: [L1, L3]
uses:
  - ../inference-choices/GGA.md
  - ../inference-action/GGA.md
---

# response-posture-selector

## Purpose
Offer a small set of response approaches for a specific pending request. A posture changes how the agent handles that request for one response while preserving its objective and applicable instructions. Use only when the user asks to choose an approach or when the choice is useful and the user has not already specified one. Answer directly when a choice would add friction.

## Input contract
Require the pending request or a resolvable reference to it, a stable context ID, and a non-empty list of postures. Each posture has a unique ID, a concise label, a short description and a concrete instruction. The caller supplies the postures or the agent proposes them for this context. An optional surface ID and revision identify the rendered snapshot when available. Do not invent a pending request or silently reuse a completed one. If the target is ambiguous, ask which request to apply the posture to.

## Visual contract
Show compact, individually labeled choices with a short description of their effect. Prefer a single activation per posture. State that the choice applies to one response and sends a follow-up when that is the host behavior. Avoid a separate preview panel or confirmation step for a simple choice. Text labels must distinguish options without relying on color.

## Composition
Use inference-choices for the alternatives and one inference-action per posture. A posture is an instruction about response handling, not a permission grant, a persistent preference, or a model setting. The caller retains ownership of the original request and domain facts.

## Interaction contract
Displaying choices or focusing a control does not trigger inference. An explicit activation sends only the chosen posture with its context to the next turn. No separate local editing is required, so L2 is not applicable. If delivery fails, show the error and allow retry without claiming the choice was applied.

## State contract
The rendered context and posture definitions are immutable for that surface revision. A click captures the selected posture ID and instruction against that context. The surface owns no durable preference. If the context changes or the choice becomes stale, rebind or ask the user to choose again. A new request has no active posture unless the user selects one again.

## Inference contract
Declare an action ID such as `apply-posture`, the chosen posture ID and instruction, the context ID and request text or resolvable reference, and the surface ID and revision when available. Send the actual selection through a documented host continuation mechanism. A visible follow-up message is valid if it carries the required semantics. The receiver validates the selection and context, applies the instruction to the named request for one response, and respects higher-priority instructions. Reject or clarify missing or stale context. Selection grants no authority for external actions.

## Fallback
When interactive controls are unavailable, list the postures with numbered labels and a copyable follow-up that names the selected posture and request. Manual selection or re-entry does not pass L3. If the request is already clear and no choice was requested, answer directly.

## Acceptance criteria
Apply the specification's common checks and the pattern-specific matrix in conformance.md. L0 requires distinct choices and a clear target. L1 requires an actual usable visual presentation. L3 requires observing two different activations reach new turns with their respective instructions and the same intended request. Record host, mode, evidence and status independently. Do not certify from a rendered button alone.
