# Connect a business skill to GGA

Start from the decision the reader needs to make. For a cost estimate, the reader may want to inspect a total, compare offers or change assumptions. Each calls for a different contract.

| Reader goal | Pattern | Caller supplies |
| --- | --- | --- |
| Read a total in a dashboard | [metric-card](../gga/patterns/metric-card/GGA.md) | Value, label, unit and source |
| Compare fixed offers | [comparator](../gga/patterns/comparator/GGA.md) | Stable offer IDs and comparable metrics |
| Change assumptions | [scenario-simulator](../gga/patterns/scenario-simulator/GGA.md) | Baseline, editable ranges and formula |
| Examine support for a claim | [evidence-board](../gga/patterns/evidence-board/GGA.md) | Observations, provenance and uncertainty |

## Write the caller instruction

The following example assumes the caller can resolve the repository root. Adapt the path to your installation.

> For an editable estimate, read gga/SKILL.md and gga/patterns/scenario-simulator/GGA.md. Resolve its dependencies relative to the declaring file. Use only the estimate supplied by this skill. Keep the approved baseline fixed. On Optimize, validate the submitted quantity and unit cost, recompute the total and compare it with the original budget. If the budget is missing, ask for it. Never place an order.

Keep the data alongside the request. The [quickstart](QUICKSTART.md) supplies a synthetic example. Production requests should use their own records.

## Define ownership before adding controls

| Value | Owner | Update rule |
| --- | --- | --- |
| Original estimate and source identity | Caller | A new source invalidates the old comparison |
| Quantity and unit cost | Shared surface | Editor writes once, summary and action read the same values |
| Total and delta | Derived | Recompute after each valid edit and again on receipt |
| Expanded help | Component | Keep local and omit from the action |

If controls cannot share state, keep them independent and disclose the limitation. Avoid a summary that silently displays the initial total beside edited inputs.

## Inspect a continuation

This illustrative envelope follows the [specification](../gga/SPECIFICATION.md). The host may convey the same information as a message. The example assumes a known revision and a receiver with access to the original estimate.

```json
{
  "contract_version": "0.3.0",
  "gga": "scenario-simulator@0.3.0",
  "action": "optimize-scenario",
  "intent": "Keep quantity fixed and find the highest whole-euro price within the original budget",
  "context": {
    "surface_id": "estimate-demo",
    "revision": 1,
    "source_id": "scenario-simulator-001"
  },
  "state": {"quantity": 13, "unit_cost": 17},
  "derived": {"total_eur": 221}
}
```

If the receiver sees a total of 200 with those inputs, it should flag the mismatch and request corrected state. If revision 2 has replaced revision 1, reject the stale action. If the receiver cannot compare revisions, leave freshness unverified.

## When a new pattern is justified

A different currency or product usually only changes the input. For a genuinely different interaction, follow [CONTRIBUTING.md](../CONTRIBUTING.md). Use the existing [contract](../gga/patterns/scenario-simulator/GGA.md), [fixture](../gga/patterns/scenario-simulator/fixture.json) and [tests](../gga/patterns/scenario-simulator/conformance.md) as a matched example. Include an invalid input, a reset and two distinct activations where applicable.
