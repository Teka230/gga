# Conformance levels L0 to L3

The canonical definition is [GGA Specification v0.3.0](../gga/SPECIFICATION.md), section 3. This page restates that contract for readers of the repository. If the two texts differ, the specification wins.

Levels describe the delivered experience. They do not describe an assumed host API. L0 is always required. L4 and L5 are reserved and are not certified under specification v0.3.0.

## L0 — Semantic

The response carries accurate, structured, usable information. Text or Markdown is sufficient.

Observable acceptance: identity, value, units, provenance, unknowns, and intent are correct. An unknown is not zero. An absent field is not a default. A critical factual mismatch fails L0 and blocks any cumulative certification.

## L1 — Visual

The response adds a meaningful visual encoding beyond plain prose and tables.

Observable acceptance: the rendered visual conveys the correct data, labels, and relationships. A table of the same facts can satisfy L0. It does not by itself satisfy L1.

## L2 — Local interaction

The user can select, filter, edit, or deterministically recalculate without a new model turn.

Observable acceptance: a changed input updates the corresponding visual or state locally, and the result is correct. Invalid values are rejected or clearly flagged before a dependent action. A result that was precomputed for a finite set of options can satisfy L2 when it is correct and local. Calling the model again to imitate that recalculation does not.

L2 is not required for every pattern. A stateless action can declare L2 not applicable. In this library, `inference-action`, `inference-choices`, and `approval-gate` list L0 as required and omit L2 from both `required` and `desired`. That gap is an explicit profile, not a skipped test of a claimed capability.

## L3 — Contextual inference

An explicit user control starts a new model turn with the action intent and the relevant current context.

Observable acceptance: two distinct non-default states each reach a new model turn and are interpreted without manual re-entry. The turn receives the state captured at activation, not the initial defaults. Generating the control visually is not proof of L3. A manual prompt that asks the user to retype the state is a fallback, and it does not pass L3.

L3 does not require an editable L2 surface when the action is intrinsically stateless. The contextual identity and intent still have to be correct.

## Reporting a result

Report the highest cumulative level only when every level through that level passes. Also report each declared capability on its own. A pattern can pass a declared L3 capability without claiming cumulative L3 when an intermediate level is not applicable.

Minimum compliance is a pass on every required capability and on the mandatory pattern tests. Desired capabilities determine whether the target is met.

Separate three judgments:

| Judgment | Question |
| --- | --- |
| Host availability | Can this host do it? |
| Delivered implementation | Did this response attempt it? |
| Observed behavior | Did an evaluator see it work? |

Statuses are PASS, FAIL, UNSUPPORTED, UNVERIFIED, BLOCKED, and NOT_APPLICABLE. The evaluator assigns PASS. The generating agent does not certify itself. Screenshots can support L1. L2 needs observed local behavior. L3 needs the resulting new turn.

## Fallback

| Missing capability | Faithful fallback | Level not claimed |
| --- | --- | --- |
| Visual rendering | Structured text, tables, exact values | L1 |
| Local interaction | Static view with explicit alternatives | L2 |
| Native continuation | Manual follow-up or a copyable prompt carrying the actual values | L3 |
| Shared state | Independent controls with a disclosed scope | Composite synchronization |
| Required source data | An explicit unknown, or a question only when the answer is blocking | Invented facts |

Disclose a degraded level briefly. The fallback does not change the level the contract required.

## Where the levels are declared

Each pattern states `minimum`, `target`, `required`, and `desired` in its `GGA.md` frontmatter. The catalog repeats the minimum and target. The structural validator checks that L0 is required, that `required` and `desired` are disjoint, that `minimum` is the highest required level, and that `target` is the highest declared level.

Workflow progression reuses these levels for each node and adds its own checks in [workflows/SPECIFICATION.md](../workflows/SPECIFICATION.md). Those checks cover guards, human decisions, and continuation. They do not create an L4.
