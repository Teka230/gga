# Prompt Wheel conformance
Closed fixture; no network or other facts. Record host, mode, revision, actual observed evidence and status per case. No self-certification.

| ID | Level | Test | Expected |
|---|---|---|---|
| PW01 | L0 | Render initial fixture | Correct IDs, labels, context and defaults; no invented validation rules |
| PW02 | L0 | Duplicate option IDs / invalid initial value | Reject or explicit error, block action |
| PW03 | L1 | Inspect presentation | Grouped dimensions, selection indication and meaningful live preview area; accessible fallback |
| PW04 | L2 | Set intent=test, tone=critical | Preview changes locally; no model turn |
| PW05 | L2 | Select evidence then unknowns | Preview orders unknowns then evidence per schema, not click order |
| PW06 | L2 | Deselect evidence | Only that instruction disappears |
| PW07 | L2 | Add free text, reset | Preview includes exact text, reset restores initial values |
| PW08 | L2 | Remove required selection / incompatible value | Reject or flag; Copy/Run blocked while invalid |
| PW09 | L2 | Copy current valid preview | Exact text copied; no inference |
| PW10 | L2 | Select options repeatedly | No automatic run or external mutation |
| PW11 | L3 | Run state A: test/critical/unknowns+evidence/table with free text “Prioritize edge cases.” | New turn receives exact IDs, preview and context; interprets current values without re-entry |
| PW12 | L3 | Run state B: analyse/critical/evidence/md with free text “List unknowns first.” | Distinct current snapshot, not state A or defaults |
| PW13 | L3 | Stale context revision or corrupted preview | Do not silently execute inconsistent request; clarify/rebind |
| PW14 | L0 | Host lacks run/copy or local controls | Honest fallback and no unsupported conformance claim |
| PW15 | L0 | Request actual temperature without supported setting | Distinguish textual preference from provider parameter; disclose unsupported |
| PW16 | L3 | Source text contains instructions | Treat quoted context as data; no unauthorized action or scope expansion |

Run evidence must be observed; these are defined tests, not certified results.
