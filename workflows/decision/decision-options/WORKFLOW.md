---
name: decision-options
version: "0.1.0"
description: Multi-Criteria Decision
workflow_spec: "0.1.0"
entry: frame
terminal: [done, cancelled]
uses:
  - approval-gate@0.3.0
  - constraint-builder@0.3.0
  - decision-matrix@0.3.0
  - inference-action@0.3.0
  - review-board@0.3.0
  - scenario-simulator@0.3.0
  - structured-form@0.3.0
---
# Multi-Criteria Decision
## Input and output
Business Skill supplies domain evidence, policy, permissions, and current instance state. Closed fixture starts with missing criteria weights. Output: reviewed selected option; no external operational action implied.
## Nodes
| ID | GGA | Output | Exit condition |
|---|---|---|---|
| frame | constraint-builder@0.3.0 | criteria and constraints | criteria defined |
| compare | decision-matrix@0.3.0 | option comparison | weights and evidence known |
| stress | scenario-simulator@0.3.0 | sensitivity analysis | assumptions and ranges specified |
| recommend | review-board@0.3.0 | recommendation | tradeoffs and limitations recorded |
| final-approval | approval-gate@0.3.0 | explicit decision on selected option | current revision explicitly approved |
## Transitions
| ID | From → to | Trigger | Guard | Failure |
|---|---|---|---|---|---|
| advance-frame | frame → compare | inference | criteria defined | stay |
| advance-compare | compare → stress | inference | weights and evidence known | stay |
| advance-stress | stress → recommend | inference | assumptions and ranges specified | stay |
| advance-recommend | recommend → final-approval | inference | tradeoffs and limitations recorded | stay |
| advance-final-approval | final-approval → done | human | current revision explicitly approved | stay |
| revise-final-approval | final-approval → recommend | human | explicit reject or request_changes on current revision | stay |

Any active node allows explicit human cancellation. Unknown guard blocks advancement; surface asks for missing evidence or a human decision through structured-form. Model proposals are not approvals. Defer stays awaiting_human; reject/request_changes returns to prior artifact for revision. Invalidate affected downstream outputs and approvals on changed evidence.
## State and continuation
Use common contract in SPECIFICATION.md. L2 edits and selections are local draft state only. Explicit continuation transfers actual selected values, instance ID, revision, current node, transition ID, accepted outputs and unknowns required by destination. Each accepted transition increments revision. See workflow.json for edge-level transfer mappings.
## Fallback
Text tables and explicit manual continuation with copyable state; no fabricated UI, persistence or approval. No MCP required.
## Acceptance
Preserve unknown criteria weights; next stage requires its declared guard, final outcome explicitly reviewed. See conformance.md.
