---
name: qa-defect-triage
version: "0.1.0"
description: Defect Triage
workflow_spec: "0.1.0"
entry: intake
terminal: [done, cancelled]
uses:
  - approval-gate@0.3.0
  - evidence-board@0.3.0
  - inference-action@0.3.0
  - priority-board@0.3.0
  - review-board@0.3.0
  - structured-form@0.3.0
---
# Defect Triage
## Input and output
Business Skill supplies domain evidence, policy, permissions, and current instance state. Closed fixture starts with missing reproduction environment. Output: reviewed triage and assignment proposal; no external operational action implied.
## Nodes
| ID | GGA | Output | Exit condition |
|---|---|---|---|
| intake | structured-form@0.3.0 | defect record | symptom and environment recorded |
| investigate | evidence-board@0.3.0 | reproduction evidence | reproduction result recorded including unknowns |
| classify | priority-board@0.3.0 | severity and priority proposal | impact and urgency evidenced |
| route | review-board@0.3.0 | routing proposal | owner and scope identified |
| final-approval | approval-gate@0.3.0 | explicit decision on triage and assignment proposal | current revision explicitly approved |
## Transitions
| ID | From → to | Trigger | Guard | Failure |
|---|---|---|---|---|---|
| advance-intake | intake → investigate | human | symptom and environment recorded | stay |
| advance-investigate | investigate → classify | inference | reproduction result recorded including unknowns | stay |
| advance-classify | classify → route | inference | impact and urgency evidenced | stay |
| advance-route | route → final-approval | inference | owner and scope identified | stay |
| advance-final-approval | final-approval → done | human | current revision explicitly approved | stay |
| revise-final-approval | final-approval → route | human | explicit reject or request_changes on current revision | stay |

Any active node allows explicit human cancellation. Unknown guard blocks advancement; surface asks for missing evidence or a human decision through structured-form. Model proposals are not approvals. Defer stays awaiting_human; reject/request_changes returns to prior artifact for revision. Invalidate affected downstream outputs and approvals on changed evidence.
## State and continuation
Use common contract in SPECIFICATION.md. L2 edits and selections are local draft state only. Explicit continuation transfers actual selected values, instance ID, revision, current node, transition ID, accepted outputs and unknowns required by destination. Each accepted transition increments revision. See workflow.json for edge-level transfer mappings.
## Fallback
Text tables and explicit manual continuation with copyable state; no fabricated UI, persistence or approval. No MCP required.
## Acceptance
Preserve unknown reproduction environment; next stage requires its declared guard, final outcome explicitly reviewed. See conformance.md.
