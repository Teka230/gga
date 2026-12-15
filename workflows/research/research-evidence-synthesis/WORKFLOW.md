---
name: research-evidence-synthesis
version: "0.1.0"
description: Evidence Synthesis
workflow_spec: "0.1.0"
entry: scope
terminal: [done, cancelled]
uses:
  - approval-gate@0.3.0
  - evidence-board@0.3.0
  - inference-action@0.3.0
  - metric-table@0.3.0
  - review-board@0.3.0
  - structured-form@0.3.0
---
# Evidence Synthesis
## Input and output
Business Skill supplies domain evidence, policy, permissions, and current instance state. Closed fixture starts with missing source material. Output: reviewed synthesis; no external operational action implied.
## Nodes
| ID | GGA | Output | Exit condition |
|---|---|---|---|
| scope | structured-form@0.3.0 | research question and inclusion rules | scope defined |
| screen | evidence-board@0.3.0 | included/excluded source register | actual sources assessed |
| compare | metric-table@0.3.0 | comparable findings | units and limitations documented |
| synthesis | review-board@0.3.0 | qualified synthesis | claims trace to sources |
| final-approval | approval-gate@0.3.0 | explicit decision on synthesis | current revision explicitly approved |
## Transitions
| ID | From → to | Trigger | Guard | Failure |
|---|---|---|---|---|---|
| advance-scope | scope → screen | human | scope defined | stay |
| advance-screen | screen → compare | inference | actual sources assessed | stay |
| advance-compare | compare → synthesis | inference | units and limitations documented | stay |
| advance-synthesis | synthesis → final-approval | inference | claims trace to sources | stay |
| advance-final-approval | final-approval → done | human | current revision explicitly approved | stay |
| revise-final-approval | final-approval → synthesis | human | explicit reject or request_changes on current revision | stay |

Any active node allows explicit human cancellation. Unknown guard blocks advancement; surface asks for missing evidence or a human decision through structured-form. Model proposals are not approvals. Defer stays awaiting_human; reject/request_changes returns to prior artifact for revision. Invalidate affected downstream outputs and approvals on changed evidence.
## State and continuation
Use common contract in SPECIFICATION.md. L2 edits and selections are local draft state only. Explicit continuation transfers actual selected values, instance ID, revision, current node, transition ID, accepted outputs and unknowns required by destination. Each accepted transition increments revision. See workflow.json for edge-level transfer mappings.
## Fallback
Text tables and explicit manual continuation with copyable state; no fabricated UI, persistence or approval. No MCP required.
## Acceptance
Preserve unknown source material; next stage requires its declared guard, final outcome explicitly reviewed. See conformance.md.
