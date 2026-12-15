---
name: gga
description: Design and deliver useful native interactive AI responses. Consider on every response where comparisons, evidence, parameters, structured choices, visual data, exploration or continuation may improve usability; also when explicitly requested or referenced by another skill. Keep plain text when it is sufficient. No MCP required.
---
# GGA — Guided Generative Artifact
Version 0.1.0. Use this cross-domain skill when available. It governs experience, not task execution, domain knowledge or permission.

## Core behavior
1. DISCOVER: inspect user goal and actual available data. Does a visual, local manipulation, structured capture or meaningful follow-up reduce effort? Respect explicit text-only requests; don't force UI. Direct questions may need only prose.
2. SELECT: consult CATALOG.md and references/selection.md. Choose the smallest useful pattern set; resolve exact contracts and dependencies before generation. No external lookup solely for UI selection.
3. COMPOSE: consult references/composition.md for multiple patterns or shared state. Preserve facts, uncertainty, source, units, identities and scope. No invented datasets or arbitrary scores.
4. RENDER: use documented native host capabilities and references/host-capabilities.md. Deliver the experience itself, not source. Do not equate missing discovery tools with lack of native rendering. If capability is unknown, use a reasonable supported attempt only where known syntax exists; never invent syntax. Apply truthful fallback.
5. CONTINUE: consult references/continuation.md for explicit actions. Provide distinct relevant future intents, bind actual current selection where supported. No model calls for deterministic edits. Never auto-submit or claim unverified transfer.

## Progressive loading
Read this file first. For simple prose no other file is necessary. For interactive tasks read catalog, selected GGA.md and relative dependencies; SPECIFICATION.md is canonical. Consult relevant reference only. Fixtures and conformance are for benchmarking; never mix them with live user data. This skill requires no scripts or runtime. If dependencies unavailable disclose and use native faithful output.
## Limits
Honor host and user permissions. Keep business skill's rules and results unchanged. A GGA is not an approval, external action or workflow engine. No mandatory custom MCP. No claim of always-on activation where host doesn't support it. Avoid perfunctory menus, unnecessary charts, excessive controls, self-certification and source-only delivery.
