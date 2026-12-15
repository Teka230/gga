---
name: product-discovery
version: "0.1.0"
description: Product Discovery
workflow_spec: "0.1.0"
entry: frame
terminal: [done, cancelled]
uses:
  - approval-gate@0.3.0
  - evidence-board@0.3.0
  - hypothesis-explorer@0.3.0
  - inference-action@0.3.0
  - review-board@0.3.0
  - structured-form@0.3.0
---
# Product Discovery
## Input and output
Business Skill supplies domain evidence, policy, permissions, and current instance state. Closed fixture starts with missing target population evidence. Output: reviewed experiment proposal; no external operational action implied.
## Nodes
| ID | GGA | Output | Exit condition |
|---|---|---|---|
| frame | structured-form@0.3.0 | problem statement | target population specified |
| research | evidence-board@0.3.0 | evidence register | evidence assessed and uncertainty retained |
| hypotheses | hypothesis-explorer@0.3.0 | testable hypotheses | hypotheses linked to evidence |
| experiment | review-board@0.3.0 | experiment proposal | success metric and decision rule specified |
| final-approval | approval-gate@0.3.0 | explicit decision on experiment proposal | current revision explicitly approved |
## Transitions
| ID | From → to | Trigger | Guard | Failure |
|---|---|---|---|---|---|
| advance-frame | frame → research | human | target population specified | stay |
| advance-research | research → hypotheses | inference | evidence assessed and uncertainty retained | stay |
| advance-hypotheses | hypotheses → experiment | inference | hypotheses linked to evidence | stay |
| advance-experiment | experiment → final-approval | inference | success metric and decision rule specified | stay |
| advance-final-approval | final-approval → done | human | current revision explicitly approved | stay |
| revise-final-approval | final-approval → experiment | human | explicit reject or request_changes on current revision | stay |

Any active node allows explicit human cancellation. Unknown guard blocks advancement; surface asks for missing evidence or a human decision through structured-form. Model proposals are not approvals. Defer stays awaiting_human; reject/request_changes returns to prior artifact for revision. Invalidate affected downstream outputs and approvals on changed evidence.
## State and continuation
Use common contract in SPECIFICATION.md. L2 edits and selections are local draft state only. Explicit continuation transfers actual selected values, instance ID, revision, current node, transition ID, accepted outputs and unknowns required by destination. Each accepted transition increments revision. See workflow.json for edge-level transfer mappings.
## Fallback
Text tables and explicit manual continuation with copyable state; no fabricated UI, persistence or approval. No MCP required.
## Acceptance
Preserve unknown target population evidence; next stage requires its declared guard, final outcome explicitly reviewed. See conformance.md.
