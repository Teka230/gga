---
name: research-source-audit
version: "0.1.0"
description: Source Reliability Audit
workflow_spec: "0.1.0"
entry: claim
terminal: [done, cancelled]
uses:
  - approval-gate@0.3.0
  - evidence-board@0.3.0
  - inference-action@0.3.0
  - relationship-graph@0.3.0
  - review-board@0.3.0
  - structured-form@0.3.0
---
# Source Reliability Audit
## Input and output
Business Skill supplies domain evidence, policy, permissions, and current instance state. Closed fixture starts with missing original source. Output: reviewed source audit; no external operational action implied.
## Nodes
| ID | GGA | Output | Exit condition |
|---|---|---|---|
| claim | structured-form@0.3.0 | claim register | claim scope defined |
| provenance | relationship-graph@0.3.0 | source lineage | original evidence located or gap labeled |
| assess | evidence-board@0.3.0 | credibility assessment | independence and limitations assessed |
| report | review-board@0.3.0 | verified/unverified claim report | uncertainty retained |
| final-approval | approval-gate@0.3.0 | explicit decision on source audit | current revision explicitly approved |
## Transitions
| ID | From → to | Trigger | Guard | Failure |
|---|---|---|---|---|---|
| advance-claim | claim → provenance | human | claim scope defined | stay |
| advance-provenance | provenance → assess | inference | original evidence located or gap labeled | stay |
| advance-assess | assess → report | inference | independence and limitations assessed | stay |
| advance-report | report → final-approval | inference | uncertainty retained | stay |
| advance-final-approval | final-approval → done | human | current revision explicitly approved | stay |
| revise-final-approval | final-approval → report | human | explicit reject or request_changes on current revision | stay |

Any active node allows explicit human cancellation. Unknown guard blocks advancement; surface asks for missing evidence or a human decision through structured-form. Model proposals are not approvals. Defer stays awaiting_human; reject/request_changes returns to prior artifact for revision. Invalidate affected downstream outputs and approvals on changed evidence.
## State and continuation
Use common contract in SPECIFICATION.md. L2 edits and selections are local draft state only. Explicit continuation transfers actual selected values, instance ID, revision, current node, transition ID, accepted outputs and unknowns required by destination. Each accepted transition increments revision. See workflow.json for edge-level transfer mappings.
## Fallback
Text tables and explicit manual continuation with copyable state; no fabricated UI, persistence or approval. No MCP required.
## Acceptance
Preserve unknown original source; next stage requires its declared guard, final outcome explicitly reviewed. See conformance.md.
