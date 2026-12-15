---
name: qa-specification-to-tests
version: "0.1.0"
description: Requirements to Tests
workflow_spec: "0.1.0"
entry: readiness
terminal: [done, cancelled]
uses:
  - approval-gate@0.3.0
  - inference-action@0.3.0
  - review-board@0.3.0
  - structured-form@0.3.0
---
# Requirements to Tests
## Input and output
Business Skill supplies domain evidence, policy, permissions, and current instance state. Closed fixture starts with missing email validation. Output: reviewed acceptance criteria and test coverage; no external operational action implied.
## Nodes
| ID | GGA | Output | Exit condition |
|---|---|---|---|
| readiness | structured-form@0.3.0 | readiness register | readiness assessed including unknowns |
| clarify | structured-form@0.3.0 | confirmed rules and unknowns | answers explicitly submitted and all critical upstream rules confirmed (exclude criteria approval itself) |
| criteria | review-board@0.3.0 | traceable acceptance criteria | draft criteria trace to confirmed rules |
| intermediate-approval | approval-gate@0.3.0 | explicit approval of traceable acceptance criteria | current revision explicitly approved |
| tests | review-board@0.3.0 | traceable test cases | criteria approved and each test traces to a rule |
| final-approval | approval-gate@0.3.0 | explicit decision on acceptance criteria and test coverage | current revision explicitly approved |
## Transitions
| ID | From → to | Trigger | Guard | Failure |
|---|---|---|---|---|---|
| advance-readiness | readiness → clarify | human | readiness assessed including unknowns | stay |
| advance-clarify | clarify → criteria | human | answers explicitly submitted and all critical upstream rules confirmed (exclude criteria approval itself) | stay |
| advance-criteria | criteria → intermediate-approval | inference | draft criteria trace to confirmed rules | stay |
| advance-intermediate-approval | intermediate-approval → tests | human | current revision explicitly approved | stay |
| revise-intermediate-approval | intermediate-approval → criteria | human | explicit reject or request_changes on current revision | stay |
| advance-tests | tests → final-approval | inference | criteria approved and each test traces to a rule | stay |
| advance-final-approval | final-approval → done | human | current revision explicitly approved | stay |
| revise-final-approval | final-approval → tests | human | explicit reject or request_changes on current revision | stay |

Any active node allows explicit human cancellation. Unknown guard blocks advancement; surface asks for missing evidence or a human decision through structured-form. Model proposals are not approvals. Defer stays awaiting_human; reject/request_changes returns to prior artifact for revision. Invalidate affected downstream outputs and approvals on changed evidence.
## State and continuation
Use common contract in SPECIFICATION.md. L2 edits and selections are local draft state only. Explicit continuation transfers actual selected values, instance ID, revision, current node, transition ID, accepted outputs and unknowns required by destination. Each accepted transition increments revision. See workflow.json for edge-level transfer mappings.
## Fallback
Text tables and explicit manual continuation with copyable state; no fabricated UI, persistence or approval. No MCP required.
## Acceptance
Preserve unknown email validation; next stage requires its declared guard, final outcome explicitly reviewed. See conformance.md.
