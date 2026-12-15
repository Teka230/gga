---
name: qa-release-readiness
version: "0.1.0"
description: Release Readiness
workflow_spec: "0.1.0"
entry: coverage
terminal: [done, cancelled]
uses:
  - approval-gate@0.3.0
  - decision-matrix@0.3.0
  - evidence-board@0.3.0
  - inference-action@0.3.0
  - metric-table@0.3.0
  - review-board@0.3.0
  - structured-form@0.3.0
---
# Release Readiness
## Input and output
Business Skill supplies domain evidence, policy, permissions, and current instance state. Closed fixture starts with missing blocker disposition. Output: reviewed release recommendation (not deployment); no external operational action implied.
## Nodes
| ID | GGA | Output | Exit condition |
|---|---|---|---|
| coverage | metric-table@0.3.0 | coverage register | test denominator known |
| risks | evidence-board@0.3.0 | risk and failure register | critical failure disposition known |
| recommend | decision-matrix@0.3.0 | go/no-go recommendation | release policy evaluated |
| handoff | review-board@0.3.0 | release decision record | decision scope and residual risks recorded |
| final-approval | approval-gate@0.3.0 | explicit decision on release recommendation (not deployment) | current revision explicitly approved |
## Transitions
| ID | From → to | Trigger | Guard | Failure |
|---|---|---|---|---|---|
| advance-coverage | coverage → risks | inference | test denominator known | stay |
| advance-risks | risks → recommend | inference | critical failure disposition known | stay |
| advance-recommend | recommend → handoff | inference | release policy evaluated | stay |
| advance-handoff | handoff → final-approval | inference | decision scope and residual risks recorded | stay |
| advance-final-approval | final-approval → done | human | current revision explicitly approved | stay |
| revise-final-approval | final-approval → handoff | human | explicit reject or request_changes on current revision | stay |

Any active node allows explicit human cancellation. Unknown guard blocks advancement; surface asks for missing evidence or a human decision through structured-form. Model proposals are not approvals. Defer stays awaiting_human; reject/request_changes returns to prior artifact for revision. Invalidate affected downstream outputs and approvals on changed evidence.
## State and continuation
Use common contract in SPECIFICATION.md. L2 edits and selections are local draft state only. Explicit continuation transfers actual selected values, instance ID, revision, current node, transition ID, accepted outputs and unknowns required by destination. Each accepted transition increments revision. See workflow.json for edge-level transfer mappings.
## Fallback
Text tables and explicit manual continuation with copyable state; no fabricated UI, persistence or approval. No MCP required.
## Acceptance
Preserve unknown blocker disposition; next stage requires its declared guard, final outcome explicitly reviewed. See conformance.md.
