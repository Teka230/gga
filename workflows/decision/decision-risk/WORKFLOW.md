---
name: decision-risk
version: "0.1.0"
description: Risk Assessment & Mitigation
workflow_spec: "0.1.0"
entry: identify
terminal: [done, cancelled]
uses:
  - approval-gate@0.3.0
  - decision-matrix@0.3.0
  - inference-action@0.3.0
  - priority-board@0.3.0
  - review-board@0.3.0
  - structured-form@0.3.0
---
# Risk Assessment & Mitigation
## Input and output
Business Skill supplies domain evidence, policy, permissions, and current instance state. Closed fixture starts with missing likelihood evidence. Output: reviewed risk treatment proposal; no external operational action implied.
## Nodes
| ID | GGA | Output | Exit condition |
|---|---|---|---|
| identify | structured-form@0.3.0 | risk register | scope and impacts defined |
| assess | decision-matrix@0.3.0 | risk evaluation | likelihood and impact supported or unknown |
| prioritize | priority-board@0.3.0 | mitigation priorities | residual risk and owners identified |
| review | review-board@0.3.0 | risk treatment proposal | acceptance authority and verification defined |
| final-approval | approval-gate@0.3.0 | explicit decision on risk treatment proposal | current revision explicitly approved |
## Transitions
| ID | From → to | Trigger | Guard | Failure |
|---|---|---|---|---|---|
| advance-identify | identify → assess | human | scope and impacts defined | stay |
| advance-assess | assess → prioritize | inference | likelihood and impact supported or unknown | stay |
| advance-prioritize | prioritize → review | inference | residual risk and owners identified | stay |
| advance-review | review → final-approval | inference | acceptance authority and verification defined | stay |
| advance-final-approval | final-approval → done | human | current revision explicitly approved | stay |
| revise-final-approval | final-approval → review | human | explicit reject or request_changes on current revision | stay |

Any active node allows explicit human cancellation. Unknown guard blocks advancement; surface asks for missing evidence or a human decision through structured-form. Model proposals are not approvals. Defer stays awaiting_human; reject/request_changes returns to prior artifact for revision. Invalidate affected downstream outputs and approvals on changed evidence.
## State and continuation
Use common contract in SPECIFICATION.md. L2 edits and selections are local draft state only. Explicit continuation transfers actual selected values, instance ID, revision, current node, transition ID, accepted outputs and unknowns required by destination. Each accepted transition increments revision. See workflow.json for edge-level transfer mappings.
## Fallback
Text tables and explicit manual continuation with copyable state; no fabricated UI, persistence or approval. No MCP required.
## Acceptance
Preserve unknown likelihood evidence; next stage requires its declared guard, final outcome explicitly reviewed. See conformance.md.
