# Test a GGA across chat modes

Use the [same request](QUICKSTART.md), [fixture](../gga/patterns/scenario-simulator/fixture.json) and [pattern checks](../gga/patterns/scenario-simulator/conformance.md) for each run. Start a fresh conversation when changing host, mode or model. Keep the expected answers below out of the prompt.

## Run the checks

| Step | Action | Observable result |
| --- | --- | --- |
| L0 | Inspect the initial estimate | 10 × EUR 20 = EUR 200. Synthetic origin clear |
| L1 | Inspect the rendered response | Inputs, current output and baseline delta are visually distinguishable |
| L2 | Change quantity to 13 and cost to 17 | EUR 221, delta +21. No model turn |
| L3 A | Activate Optimize | New turn receives 13, 17 and 221 with the correct action and context |
| L3 B | Set quantity to 8 and cost to 19, then activate again | New turn receives 8, 19 and 152. Delta is −48 |
| L2 | Reset | Inputs return to 10 and 20, total to EUR 200 and delta to zero |
| L2 | Attempt quantity 0 | Invalid state cannot be submitted |

If the first action replaces the surface, reopen the same fixture for B and record the new surface identity. Test persistence separately. Inspect the actual submitted message or another authorized trace. A plausible answer alone cannot establish what was sent.

## Diagnose the failure

| Observation | Record |
| --- | --- |
| Only a Markdown table appears | Assess L0. The delivered response misses the simulator’s L1 minimum |
| Chart updates locally, follow-up requires copy and paste | Assess L2 independently. Manual continuation does not meet L3 |
| Button sends the initial 10 and 20 after edits | FAIL for contextual continuation, even if a new turn starts |
| Button is visible in a screenshot only | UNVERIFIED for activation |
| Required fixture is inaccessible | BLOCKED for dependent checks |

Use UNSUPPORTED only for an independently established host limitation. A missing tool listing or a model disclaimer alone is insufficient. See [levels](LEVELS.md) and [specification section 10](../gga/SPECIFICATION.md) for the full evaluation rules.

## Save one record per run

```text
Date / host / mode / model version / plan if relevant =
Repository revision / pattern version / fixture ID =
Exact request and supplied files =
Test ID / sequence of edits and actions =
Expected / observed / evidence reference =
Status / fallback / retry ID =
```

Keep failed attempts and redact sensitive data. Run `python3 tools/validate_gga.py` from the repository root for structural checks. Runtime results require separate observation.
