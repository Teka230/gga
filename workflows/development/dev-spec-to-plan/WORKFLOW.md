---
name: dev-spec-to-plan
version: "0.1.0"
description: Specification to Implementation Plan
workflow_spec: "0.1.0"
entry: requirements
terminal: [done, cancelled]
uses:
  - approval-gate@0.3.0
  - inference-action@0.3.0
  - priority-board@0.3.0
  - relationship-graph@0.3.0
  - review-board@0.3.0
  - structured-form@0.3.0
---
# Specification to Implementation Plan
## Input and output
Business Skill supplies domain evidence, policy, permissions, and current instance state. Closed fixture starts with missing CSV format. Output: reviewed implementation plan (not execution); no external operational action implied.
## Nodes
| ID | GGA | Output | Exit condition |
|---|---|---|---|
| requirements | structured-form@0.3.0 | requirements register | scope and format confirmed |
| design | relationship-graph@0.3.0 | component dependency proposal | interfaces and constraints assessed |
| plan | priority-board@0.3.0 | ordered implementation tasks | dependencies and acceptance checks mapped |
| review | review-board@0.3.0 | implementation plan | risks and testing recorded |
| final-approval | approval-gate@0.3.0 | explicit decision on implementation plan (not execution) | current revision explicitly approved |
## Transitions
| ID | From → to | Trigger | Guard | Failure |
|---|---|---|---|---|---|
| advance-requirements | requirements → design | human | scope and format confirmed | stay |
| advance-design | design → plan | inference | interfaces and constraints assessed | stay |
| advance-plan | plan → review | inference | dependencies and acceptance checks mapped | stay |
| advance-review | review → final-approval | inference | risks and testing recorded | stay |
| advance-final-approval | final-approval → done | human | current revision explicitly approved | stay |
| revise-final-approval | final-approval → review | human | explicit reject or request_changes on current revision | stay |

Any active node allows explicit human cancellation. Unknown guard blocks advancement; surface asks for missing evidence or a human decision through structured-form. Model proposals are not approvals. Defer stays awaiting_human; reject/request_changes returns to prior artifact for revision. Invalidate affected downstream outputs and approvals on changed evidence.
## State and continuation
Use common contract in SPECIFICATION.md. L2 edits and selections are local draft state only. Explicit continuation transfers actual selected values, instance ID, revision, current node, transition ID, accepted outputs and unknowns required by destination. Each accepted transition increments revision. See workflow.json for edge-level transfer mappings.
## Fallback
Text tables and explicit manual continuation with copyable state; no fabricated UI, persistence or approval. No MCP required.
## Acceptance
Preserve unknown CSV format; next stage requires its declared guard, final outcome explicitly reviewed. See conformance.md.
