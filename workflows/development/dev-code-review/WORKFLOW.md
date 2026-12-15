---
name: dev-code-review
version: "0.1.0"
description: Code Change Review
workflow_spec: "0.1.0"
entry: intake
terminal: [done, cancelled]
uses:
  - approval-gate@0.3.0
  - decision-matrix@0.3.0
  - inference-action@0.3.0
  - review-board@0.3.0
  - structured-form@0.3.0
---
# Code Change Review
## Input and output
Business Skill supplies domain evidence, policy, permissions, and current instance state. Closed fixture starts with missing actual diff. Output: reviewed review disposition (not merge); no external operational action implied.
## Nodes
| ID | GGA | Output | Exit condition |
|---|---|---|---|
| intake | structured-form@0.3.0 | change scope | actual diff supplied |
| inspect | review-board@0.3.0 | findings with line references | findings grounded in diff |
| risk | decision-matrix@0.3.0 | risk assessment | severity rationale recorded |
| recommend | review-board@0.3.0 | review disposition | blocking findings resolved or rejection recommended |
| final-approval | approval-gate@0.3.0 | explicit decision on review disposition (not merge) | current revision explicitly approved |
## Transitions
| ID | From → to | Trigger | Guard | Failure |
|---|---|---|---|---|---|
| advance-intake | intake → inspect | human | actual diff supplied | stay |
| advance-inspect | inspect → risk | inference | findings grounded in diff | stay |
| advance-risk | risk → recommend | inference | severity rationale recorded | stay |
| advance-recommend | recommend → final-approval | inference | blocking findings resolved or rejection recommended | stay |
| advance-final-approval | final-approval → done | human | current revision explicitly approved | stay |
| revise-final-approval | final-approval → recommend | human | explicit reject or request_changes on current revision | stay |

Any active node allows explicit human cancellation. Unknown guard blocks advancement; surface asks for missing evidence or a human decision through structured-form. Model proposals are not approvals. Defer stays awaiting_human; reject/request_changes returns to prior artifact for revision. Invalidate affected downstream outputs and approvals on changed evidence.
## State and continuation
Use common contract in SPECIFICATION.md. L2 edits and selections are local draft state only. Explicit continuation transfers actual selected values, instance ID, revision, current node, transition ID, accepted outputs and unknowns required by destination. Each accepted transition increments revision. See workflow.json for edge-level transfer mappings.
## Fallback
Text tables and explicit manual continuation with copyable state; no fabricated UI, persistence or approval. No MCP required.
## Acceptance
Preserve unknown actual diff; next stage requires its declared guard, final outcome explicitly reviewed. See conformance.md.
