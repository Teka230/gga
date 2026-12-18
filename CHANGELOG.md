# Changelog

This repository follows the skill package version. Specification and pattern contracts keep the version declared in their own files.

## Unreleased

### Added

- Optional Linked Findings Explorer composite with a complete revision 2 synthetic fixture and 16 evaluator checks.
- Semantic validation for subject and topic-pair link invariants, with 12 regression tests.

### Changed

- GitHub Actions runs the regression tests before contract validation on `main` and eligible pull requests.

## 0.1.0 — 2026-12-15

### Added

- GGA Skill package 0.1.0, imported without rewriting its contracts.
- GGA Specification v0.3.0 and the Core Library: 24 patterns plus the optional Prompt Wheel composite.
- Optional GGA Workflow Library v0.1.0: 15 declarative workflows across quality, product, development, research, and decision. The skill does not require this library.
- Repository guide, L0–L3 levels document, and contributing guide.
- Dependency-free structural validator (`tools/validate_gga.py`) and a GitHub Actions check that runs it.

### Notes

- Pattern contracts are version 0.3.0. That version identifies the specification layer, not the skill package.
- `inference-action`, `inference-choices`, and `approval-gate` omit L2 from their declared profile.
- Host and runtime conformance remains unverified. The validator checks structure only.
- No license is included.
