---
name: research-hypothesis
version: "0.1.0"
description: Hypothesis Investigation
workflow_spec: "0.1.0"
entry: observe
terminal: [done, cancelled]
uses:
  - approval-gate@0.3.0
  - evidence-board@0.3.0
  - hypothesis-explorer@0.3.0
  - inference-action@0.3.0
  - review-board@0.3.0
  - structured-form@0.3.0
---
# Hypothesis Investigation
## Input and output
Business Skill supplies domain evidence, policy, permissions, and current instance state. Closed fixture starts with missing comparison data. Output: reviewed hypothesis assessment; no external operational action implied.
## Nodes
| ID | GGA | Output | Exit condition |
|---|---|---|---|
| observe | evidence-board@0.3.0 | observations | provenance recorded |
| hypothesize | hypothesis-explorer@0.3.0 | competing hypotheses | alternatives explicit |
| test | structured-form@0.3.0 | test design | falsification criteria specified |
| interpret | review-board@0.3.0 | assessment | observed results supplied or conclusion remains inconclusive |
| final-approval | approval-gate@0.3.0 | explicit decision on hypothesis assessment | current revision explicitly approved |
## Transitions
| ID | From → to | Trigger | Guard | Failure |
|---|---|---|---|---|---|
| advance-observe | observe → hypothesize | inference | provenance recorded | stay |
| advance-hypothesize | hypothesize → test | inference | alternatives explicit | stay |
| advance-test | test → interpret | human | falsification criteria specified | stay |
| advance-interpret | interpret → final-approval | inference | observed results supplied or conclusion remains inconclusive | stay |
| advance-final-approval | final-approval → done | human | current revision explicitly approved | stay |
| revise-final-approval | final-approval → interpret | human | explicit reject or request_changes on current revision | stay |

Any active node allows explicit human cancellation. Unknown guard blocks advancement; surface asks for missing evidence or a human decision through structured-form. Model proposals are not approvals. Defer stays awaiting_human; reject/request_changes returns to prior artifact for revision. Invalidate affected downstream outputs and approvals on changed evidence.
## State and continuation
Use common contract in SPECIFICATION.md. L2 edits and selections are local draft state only. Explicit continuation transfers actual selected values, instance ID, revision, current node, transition ID, accepted outputs and unknowns required by destination. Each accepted transition increments revision. See workflow.json for edge-level transfer mappings.
## Fallback
Text tables and explicit manual continuation with copyable state; no fabricated UI, persistence or approval. No MCP required.
## Acceptance
Preserve unknown comparison data; next stage requires its declared guard, final outcome explicitly reviewed. See conformance.md.
