# Conformance — response-posture-selector

Use the [closed fixture](fixture.json) and [contract](GGA.md). Record host, mode, model, date, exact prompt, actions and observed evidence. Start all checks UNVERIFIED. The evaluator assigns status.

| ID | Level | Procedure | Expected |
|---|---|---|---|
| PS-01 | L0 | Present the four postures for the fixture request. | Distinct labels and instructions; target and one-response scope are clear. Payment status remains unknown. |
| PS-02 | L1 | Inspect the rendered choices. | Compact, readable and individually actionable controls when visual rendering is available. |
| PS-03 | L3 | Activate evidence. | A new turn receives apply-posture, evidence, review-checkout-01 and the request. The answer separates evidence and unknowns. |
| PS-04 | L3 | On an equivalent fresh surface activate architecture. | A new turn receives architecture and the same request, without carrying evidence posture from PS-03. |
| PS-05 | L3 | Supply an unknown posture or a stale known revision. | Reject or clarify; do not silently substitute a default. |
| PS-06 | L0 | Ask a direct question with an explicit response format. | Answer in the requested format without requiring a selector. |
| PS-07 | L0 | Remove host continuation support. | Offer a copyable contextual follow-up and mark L3 unmet. |
| PS-08 | L0 | Ask a new unrelated question after applying a posture. | Do not carry the posture forward as a setting. |

L2 is not applicable to direct posture actions. Apply all applicable common checks in SPECIFICATION.md. A manual follow-up does not satisfy L3.
