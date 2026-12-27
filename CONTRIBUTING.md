# Contributing to GGA

GGA stays a portable, declarative skill. A change should keep it usable from the `gga/` directory alone.

## Before changing a contract

1. Read [`gga/SKILL.md`](gga/SKILL.md), then only the files that change needs.
2. Keep references relative to the file that declares them.
3. Keep progressive loading: `SKILL.md` stays the entry point, and fixtures stay out of live answers.
4. Preserve the canonical sections of a `GGA.md` and a `WORKFLOW.md`.
5. When a pattern dependency, catalog row, discovery fixture, or workflow pin changes, update the structural validator in the same change.

Run the local gate before pushing:

```bash
python3 tools/validate_gga.py
```

The command must exit 0. It does not render a host or certify L0–L3 behavior. Record observed host evidence separately, and leave runtime status UNVERIFIED until an evaluator records it.

## What belongs here

- Specification, pattern, skill, and optional workflow contracts.
- Fixtures and conformance notes that benchmark those contracts.
- Documentation of levels, loading, and contribution.
- Structural checks that read the contracts.

## What stays out

- A mandatory MCP server, application server, proprietary renderer, LLM vendor, or frontend framework.
- A business workflow presented as required for the skill.
- Generated datasets, invented scores, or live user data inside fixtures.
- A license file, unless the repository owner has chosen one.
- A change that publishes the repository. Visibility stays private until the owner decides otherwise.

## Adding a Core pattern

1. Create `gga/patterns/<slug>/` with `GGA.md`, `fixture.json`, and `conformance.md`.
2. Declare `name`, a quoted semantic `version`, `type`, and a conformance profile. L0 is required. `required` and `desired` are disjoint. `minimum` is the highest required level. `target` is the highest declared level.
3. List relative `uses` paths and avoid cycles.
4. Add the slug to the matching family in [`gga/CATALOG.md`](gga/CATALOG.md).
5. Extend the validator if the new file shape is not already accepted.

Optional extensions belong in the catalog's Optional extension section and in the validator's optional pattern checks.

## Adding a workflow

Put it under `workflows/<domain>/<slug>/` with `WORKFLOW.md`, `workflow.json`, `fixture.json`, and `conformance.md`. Pin Core patterns as `name@version`. Update [`workflows/README.md`](workflows/README.md), including the node count. The workflow library remains optional.

## Commits

Describe the contract change and the version layer it touches. Do not relabel an existing fixture run as a newer specification version.
