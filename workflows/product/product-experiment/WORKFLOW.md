---
name: product-experiment
version: "0.1.0"
description: Experiment Design & Review
workflow_spec: "0.1.0"
entry: design
terminal: [done, cancelled]
uses:
  - approval-gate@0.3.0
  - evidence-board@0.3.0
  - inference-action@0.3.0
  - metric-table@0.3.0
  - review-board@0.3.0
  - structured-form@0.3.0
---
# Experiment Design & Review
## Input and output
Business Skill supplies domain evidence, policy, permissions, and current instance state. Closed fixture starts with missing baseline. Output: reviewed experiment design and final interpretation; no external operational action implied.
## Nodes
| ID | GGA | Output | Exit condition |
|---|---|---|---|
| design | structured-form@0.3.0 | experiment design | metric baseline and decision rule defined |
| review | review-board@0.3.0 | design proposal | measurement and guardrails reviewed |
| intermediate-approval | approval-gate@0.3.0 | explicit approval of design proposal | current revision explicitly approved |
| results | metric-table@0.3.0 | observed result record | actual results supplied after design approval |
| interpret | evidence-board@0.3.0 | conclusion and limitations | results evaluated against prespecified rule |
| final-approval | approval-gate@0.3.0 | explicit decision on experiment design and final interpretation | current revision explicitly approved |
## Transitions
| ID | From → to | Trigger | Guard | Failure |
|---|---|---|---|---|---|
| advance-design | design → review | human | metric baseline and decision rule defined | stay |
| advance-review | review → intermediate-approval | inference | measurement and guardrails reviewed | stay |
| advance-intermediate-approval | intermediate-approval → results | human | current revision explicitly approved | stay |
| revise-intermediate-approval | intermediate-approval → review | human | explicit reject or request_changes on current revision | stay |
| advance-results | results → interpret | inference | actual results supplied after design approval | stay |
| advance-interpret | interpret → final-approval | inference | results evaluated against prespecified rule | stay |
| advance-final-approval | final-approval → done | human | current revision explicitly approved | stay |
| revise-final-approval | final-approval → interpret | human | explicit reject or request_changes on current revision | stay |

Any active node allows explicit human cancellation. Unknown guard blocks advancement; surface asks for missing evidence or a human decision through structured-form. Model proposals are not approvals. Defer stays awaiting_human; reject/request_changes returns to prior artifact for revision. Invalidate affected downstream outputs and approvals on changed evidence.
## State and continuation
Use common contract in SPECIFICATION.md. L2 edits and selections are local draft state only. Explicit continuation transfers actual selected values, instance ID, revision, current node, transition ID, accepted outputs and unknowns required by destination. Each accepted transition increments revision. See workflow.json for edge-level transfer mappings.
## Fallback
Text tables and explicit manual continuation with copyable state; no fabricated UI, persistence or approval. No MCP required.
## Acceptance
Preserve unknown baseline; next stage requires its declared guard, final outcome explicitly reviewed. See conformance.md.
