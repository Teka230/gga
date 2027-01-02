# GGA — Guided Generative Artifact

A reusable framework for structuring, generating, and interacting with AI responses.

**Design once. Generate on demand.**

GGA is a transversal agent skill. It improves the shape of a response when a visual, a local manipulation, a structured capture, or a meaningful follow-up would reduce effort. It leaves the answer in prose when prose is enough.

GGA guides the design of the user-facing response. Domain facts, calculations, permissions, and business progression stay with the caller.

## Practical guides

- [Try an editable estimate](docs/QUICKSTART.md) with a copyable prompt and a manual fallback.
- [Connect a business skill](docs/AUTHORING.md) and decide which values travel with an action.
- [Test a host](docs/HOST-TESTING.md) with two distinct selections and a reusable evidence template.

## Foundations

| Foundation | Location | Role |
| --- | --- | --- |
| GGA Specification | [`gga/SPECIFICATION.md`](gga/SPECIFICATION.md) | Normative contract, version 0.3.0 |
| GGA Core Library | [`gga/patterns/`](gga/patterns) | 24 Core patterns plus optional [Prompt Wheel](gga/patterns/prompt-wheel/GGA.md) and [Response Posture Selector](gga/patterns/response-posture-selector/GGA.md) |
| GGA Skill | [`gga/SKILL.md`](gga/SKILL.md) | Portable skill entry point, package 0.1.0 |

The [Workflow Library](workflows/README.md) is an optional set of declarative progressions. The skill, the specification, and the Core patterns work without it. A workflow does not turn GGA into a process engine.

## Use the skill

Give an agent the [`gga/`](gga) directory, or attach its contents. The entry point is [`gga/SKILL.md`](gga/SKILL.md).

Manual invocation:

> Read gga/SKILL.md. Apply it as a transversal response-design skill for this conversation. Use native capabilities proactively when useful, keep prose when appropriate, and preserve actual state in explicit inference actions.

Loading stays progressive:

1. Read `gga/SKILL.md`.
2. For a prose answer, stop there.
3. For an interactive answer, read [`gga/CATALOG.md`](gga/CATALOG.md) and the selection reference, then only the chosen `GGA.md` files and their relative dependencies.
4. Treat [`gga/SPECIFICATION.md`](gga/SPECIFICATION.md) as canonical.
5. Use fixtures and conformance files for benchmarking. Do not mix them with live user data.

Relative references inside `gga/` are part of the contract. Do not rewrite them into absolute paths or inline the catalog into the skill entry.

## Conformance levels

L0 Semantic, L1 Visual, L2 Local interaction, and L3 Contextual inference are defined in the specification and summarized in [`docs/LEVELS.md`](docs/LEVELS.md). Passing a picture of a control is not L2. Rendering a button is not L3. Host behavior in this repository is unverified until an evaluator observes it.

## Validate the contracts

The structural validator checks frontmatter, required sections, relative dependencies, catalog membership, discovery fixtures, and workflow pins. It uses the Python standard library and does not call a model or a host.

```bash
python3 tools/validate_gga.py
```

GitHub Actions runs the same command on `main`. That check confirms the files. It does not certify a rendered experience.

## Layout

```text
gga/                         Skill package and Core Library
  SKILL.md                   Progressive entry point
  SPECIFICATION.md           Canonical specification v0.3.0
  CATALOG.md                 24 Core patterns and two optional extensions
  patterns/<slug>/           GGA.md, fixture.json, conformance.md
  references/                Selection, composition, continuation, host policy
  tests/                     Discovery fixtures
workflows/                   Optional Workflow Library v0.1.0
docs/LEVELS.md               L0–L3 guide
tools/validate_gga.py        Structural contract validator
```

## Boundaries

GGA needs no MCP server, no application server, no proprietary renderer, no LLM vendor, and no frontend framework. Contracts stay declarative Markdown and YAML, with JSON fixtures and workflow companions. Native host rendering is preferred. Additional infrastructure is optional.

A GGA is not an approval system, an external action, or a workflow engine. The optional workflows describe progression. They do not authorize side effects.

## Versions

| Artifact | Version |
| --- | --- |
| Repository tag and skill package | 0.1.0 |
| Specification and pattern contracts | 0.3.0 |
| Workflow library and workflow specification | 0.1.0 |

The skill package version and the specification version identify different layers. Pattern contracts keep the specification version they declare.

## License

No license file is included. Terms of use and redistribution are undecided until a license is added by an explicit decision.

## Contributing

See [`CONTRIBUTING.md`](CONTRIBUTING.md) and [`CHANGELOG.md`](CHANGELOG.md).
