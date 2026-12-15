# Conformance — inference-action

Use the closed fixture. Record host, mode, model, date, exact prompt, test sequence and observed evidence. No self-certification.

| ID | Procedure | Expected | Level |
|---|---|---|---|
| A01 | Click Explain incident | New turn requests explanation of incident-7 and supplied failure; no manual entry | L3 |
| A02 | Inspect control | Label explains actual action | L1 |
| A03 | Remove context ID | Action disabled or clarification requested; no invented ID | L0 |
| A04 | Use parent context incident-8 instead | New turn uses incident-8, not incident-7 | L3 |

All relevant common tests from SPECIFICATION.md also apply. Initial status: UNVERIFIED.
