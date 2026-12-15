---
name: dev-incident-analysis
version: "0.1.0"
description: Incident Root Cause Analysis
workflow_spec: "0.1.0"
entry: timeline
terminal: [done, cancelled]
uses:
  - approval-gate@0.3.0
  - evidence-board@0.3.0
  - inference-action@0.3.0
  - priority-board@0.3.0
  - root-cause-explorer@0.3.0
  - structured-form@0.3.0
  - timeline-explorer@0.3.0
---
# Incident Root Cause Analysis
## Input and output
Business Skill supplies domain evidence, policy, permissions, and current instance state. Closed fixture starts with missing incident logs. Output: reviewed RCA and action plan; no external operational action implied.
## Nodes
| ID | GGA | Output | Exit condition |
|---|---|---|---|
| timeline | timeline-explorer@0.3.0 | event timeline | timestamps or explicit gaps recorded |
| evidence | evidence-board@0.3.0 | evidence register | sources and missing logs recorded |
| root | root-cause-explorer@0.3.0 | causal hypotheses | confidence and alternatives documented |
| actions | priority-board@0.3.0 | mitigation and prevention plan | owners and verification criteria specified |
| final-approval | approval-gate@0.3.0 | explicit decision on RCA and action plan | current revision explicitly approved |
## Transitions
| ID | From → to | Trigger | Guard | Failure |
|---|---|---|---|---|---|
| advance-timeline | timeline → evidence | inference | timestamps or explicit gaps recorded | stay |
| advance-evidence | evidence → root | inference | sources and missing logs recorded | stay |
| advance-root | root → actions | inference | confidence and alternatives documented | stay |
| advance-actions | actions → final-approval | inference | owners and verification criteria specified | stay |
| advance-final-approval | final-approval → done | human | current revision explicitly approved | stay |
| revise-final-approval | final-approval → actions | human | explicit reject or request_changes on current revision | stay |

Any active node allows explicit human cancellation. Unknown guard blocks advancement; surface asks for missing evidence or a human decision through structured-form. Model proposals are not approvals. Defer stays awaiting_human; reject/request_changes returns to prior artifact for revision. Invalidate affected downstream outputs and approvals on changed evidence.
## State and continuation
Use common contract in SPECIFICATION.md. L2 edits and selections are local draft state only. Explicit continuation transfers actual selected values, instance ID, revision, current node, transition ID, accepted outputs and unknowns required by destination. Each accepted transition increments revision. See workflow.json for edge-level transfer mappings.
## Fallback
Text tables and explicit manual continuation with copyable state; no fabricated UI, persistence or approval. No MCP required.
## Acceptance
Preserve unknown incident logs; next stage requires its declared guard, final outcome explicitly reviewed. See conformance.md.
