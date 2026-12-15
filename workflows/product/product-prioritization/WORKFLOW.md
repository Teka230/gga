---
name: product-prioritization
version: "0.1.0"
description: Roadmap Prioritization
workflow_spec: "0.1.0"
entry: intake
terminal: [done, cancelled]
uses:
  - approval-gate@0.3.0
  - decision-matrix@0.3.0
  - inference-action@0.3.0
  - priority-board@0.3.0
  - review-board@0.3.0
  - structured-form@0.3.0
---
# Roadmap Prioritization
## Input and output
Business Skill supplies domain evidence, policy, permissions, and current instance state. Closed fixture starts with missing effort estimates. Output: reviewed roadmap proposal; no external operational action implied.
## Nodes
| ID | GGA | Output | Exit condition |
|---|---|---|---|
| intake | structured-form@0.3.0 | candidate register | candidate scope known |
| score | decision-matrix@0.3.0 | scored candidates | weights and scores supported |
| rank | priority-board@0.3.0 | ranked backlog | dependencies and capacity assessed |
| plan | review-board@0.3.0 | roadmap proposal | tradeoffs and exclusions documented |
| final-approval | approval-gate@0.3.0 | explicit decision on roadmap proposal | current revision explicitly approved |
## Transitions
| ID | From → to | Trigger | Guard | Failure |
|---|---|---|---|---|---|
| advance-intake | intake → score | human | candidate scope known | stay |
| advance-score | score → rank | inference | weights and scores supported | stay |
| advance-rank | rank → plan | inference | dependencies and capacity assessed | stay |
| advance-plan | plan → final-approval | inference | tradeoffs and exclusions documented | stay |
| advance-final-approval | final-approval → done | human | current revision explicitly approved | stay |
| revise-final-approval | final-approval → plan | human | explicit reject or request_changes on current revision | stay |

Any active node allows explicit human cancellation. Unknown guard blocks advancement; surface asks for missing evidence or a human decision through structured-form. Model proposals are not approvals. Defer stays awaiting_human; reject/request_changes returns to prior artifact for revision. Invalidate affected downstream outputs and approvals on changed evidence.
## State and continuation
Use common contract in SPECIFICATION.md. L2 edits and selections are local draft state only. Explicit continuation transfers actual selected values, instance ID, revision, current node, transition ID, accepted outputs and unknowns required by destination. Each accepted transition increments revision. See workflow.json for edge-level transfer mappings.
## Fallback
Text tables and explicit manual continuation with copyable state; no fabricated UI, persistence or approval. No MCP required.
## Acceptance
Preserve unknown effort estimates; next stage requires its declared guard, final outcome explicitly reviewed. See conformance.md.
