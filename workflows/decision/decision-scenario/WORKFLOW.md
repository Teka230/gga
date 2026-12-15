---
name: decision-scenario
version: "0.1.0"
description: Scenario Planning
workflow_spec: "0.1.0"
entry: parameters
terminal: [done, cancelled]
uses:
  - approval-gate@0.3.0
  - comparator@0.3.0
  - inference-action@0.3.0
  - parameter-editor@0.3.0
  - review-board@0.3.0
  - scenario-simulator@0.3.0
  - structured-form@0.3.0
---
# Scenario Planning
## Input and output
Business Skill supplies domain evidence, policy, permissions, and current instance state. Closed fixture starts with missing uncertainty range. Output: reviewed scenario selection; no external operational action implied.
## Nodes
| ID | GGA | Output | Exit condition |
|---|---|---|---|
| parameters | parameter-editor@0.3.0 | parameter register | units and bounds defined |
| simulate | scenario-simulator@0.3.0 | scenario outcomes | formula and assumptions validated |
| compare | comparator@0.3.0 | scenario comparison | common metrics and units used |
| recommend | review-board@0.3.0 | scenario recommendation | sensitivity and caveats recorded |
| final-approval | approval-gate@0.3.0 | explicit decision on scenario selection | current revision explicitly approved |
## Transitions
| ID | From → to | Trigger | Guard | Failure |
|---|---|---|---|---|---|
| advance-parameters | parameters → simulate | inference | units and bounds defined | stay |
| advance-simulate | simulate → compare | inference | formula and assumptions validated | stay |
| advance-compare | compare → recommend | inference | common metrics and units used | stay |
| advance-recommend | recommend → final-approval | inference | sensitivity and caveats recorded | stay |
| advance-final-approval | final-approval → done | human | current revision explicitly approved | stay |
| revise-final-approval | final-approval → recommend | human | explicit reject or request_changes on current revision | stay |

Any active node allows explicit human cancellation. Unknown guard blocks advancement; surface asks for missing evidence or a human decision through structured-form. Model proposals are not approvals. Defer stays awaiting_human; reject/request_changes returns to prior artifact for revision. Invalidate affected downstream outputs and approvals on changed evidence.
## State and continuation
Use common contract in SPECIFICATION.md. L2 edits and selections are local draft state only. Explicit continuation transfers actual selected values, instance ID, revision, current node, transition ID, accepted outputs and unknowns required by destination. Each accepted transition increments revision. See workflow.json for edge-level transfer mappings.
## Fallback
Text tables and explicit manual continuation with copyable state; no fabricated UI, persistence or approval. No MCP required.
## Acceptance
Preserve unknown uncertainty range; next stage requires its declared guard, final outcome explicitly reviewed. See conformance.md.
