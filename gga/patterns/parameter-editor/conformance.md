# Conformance — parameter-editor

Use the closed fixture. Record host, mode, model, date, exact prompt, test sequence and observed evidence. No self-certification.

| ID | Procedure | Expected | Level |
|---|---|---|---|
| P01 | Change surface to 52, extra to 120 | 2200 EUR locally, no model turn | L2 |
| P02 | Change unit price to 37 | 2044 EUR locally | L2 |
| P03 | Attempt negative surface | Rejected or flagged; invalid submission blocked | L2 |
| P04 | Click Optimize after P02 | New turn receives 52,37,120,2044; recomputes | L3 |
| P05 | Reset | 25,40,0; total 1000 | L2 |

All relevant common tests from SPECIFICATION.md also apply. Initial status: UNVERIFIED.
