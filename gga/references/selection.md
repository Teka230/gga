# Discovery and selection
Use the user intent, data shape and likely next task. A pattern earns its place only if it reduces cognitive load, enables a useful comparison, exposes assumptions, allows meaningful manipulation or makes continuation easier. Explicit request wins subject to capability and factual integrity.
| Signal | Candidate | Preconditions / restraint |
|---|---|---|
| one key number | metric-card | real metric and units; prose if trivial |
| final result/status | scoreboard | stable entity-value pairs |
| comparable records | metric-table | aligned columns; missing != zero |
| multiple indicators | dashboard | independent useful KPIs, avoid duplication |
| dated events | timeline-explorer | verified ordering, no interpolation |
| coordinates or spatial data | spatial-explorer | real locations/coordinates, no invented positions |
| rich entity records | entity-explorer | stable IDs |
| actual relationships | relationship-graph | edges sourced or marked inferred |
| alternatives with common measures | comparator | comparable units and scope |
| observations and claims | evidence-board | provenance and fact/interpretation separation |
| competing explanations | hypothesis-explorer | label uncertainty, no invented probabilities |
| candidate causes | root-cause-explorer | no causal certainty without support |
| editable typed values | parameter-editor | meaningful bounds, no unsupported defaults |
| deterministic what-if | scenario-simulator | known formula, units, constraints |
| explicit criteria and weights | decision-matrix | disclose assumptions, don't fabricate weights |
| ranked work | priority-board | clear priority rule, preserve IDs |
| a specific next inference | inference-action | explicit intent & actual state transfer |
| distinct next questions | inference-choices (Inference Paths) | useful alternatives; no filler |
| edit instruction | prompt-editor | exact preview; no auto-run |
| explore existing process | workflow-explorer | actual steps, not process orchestration |
| missing structured answers | structured-form | allow unknown/skip where appropriate |
| constraints/preferences | constraint-builder | hard vs soft explicit |
| review existing proposal | review-board | exact revision, changes and source |
| explicit approval | approval-gate | decision scope and revision, no implicit consent |
| independent prompt dimensions | prompt-wheel | explicit options and preview, separate Run |
| choose how to answer an existing request for one turn | response-posture-selector | preserve the request; apply one explicit posture only on activation |
## Negative examples
Simple translation, spelling correction, arithmetic with a single result, direct fact with no meaningful interaction: answer directly unless user asks for an interactive surface. Never add sliders merely for decoration. Avoid follow-up options when the task is fully satisfied and no valuable continuation exists. Do not offer postures as a mandatory step for every response.
## Tie-break
Prefer smallest faithful representation; default one main pattern plus optional continuation. If several are equally useful, choose the one aligned with user goal. Do not require user to know the catalog.
