#!/usr/bin/env python3
"""Structural and semantic validator for GGA declarative contracts.

Checks Markdown/YAML frontmatter, required sections, relative references,
catalog membership, discovery fixtures, workflow pins, and the Linked Findings
Explorer subject/pair-link invariants. It does not execute a model, render a
host UI, or certify L0–L3 behavior. Python standard library only.
"""

from __future__ import annotations

from itertools import combinations
import json
import re
import sys
from pathlib import Path

LEVELS = ("L0", "L1", "L2", "L3")
LEVEL_INDEX = {level: index for index, level in enumerate(LEVELS)}
LINKED_FINDINGS_PATTERN = "linked-findings-explorer"
OPTIONAL_PATTERNS = {"prompt-wheel", LINKED_FINDINGS_PATTERN}
PATTERN_TYPES = {"primitive", "pattern", "composite"}
PATTERN_SECTIONS = (
    "Purpose",
    "Input contract",
    "Visual contract",
    "Composition",
    "Interaction contract",
    "State contract",
    "Inference contract",
    "Fallback",
    "Acceptance criteria",
)
WORKFLOW_SECTIONS = (
    "Input and output",
    "Nodes",
    "Transitions",
    "State and continuation",
    "Fallback",
    "Acceptance",
)
PROGRESSIVE = (
    "CATALOG.md",
    "SPECIFICATION.md",
    "references/selection.md",
    "references/composition.md",
    "references/host-capabilities.md",
    "references/continuation.md",
)
SLUG = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
SEMVER = re.compile(r"^\d+\.\d+\.\d+$")
PIN = re.compile(r"^([a-z0-9]+(?:-[a-z0-9]+)*)@(\d+\.\d+\.\d+)$")
HEADING = re.compile(r"^## (.+?)\s*$", re.MULTILINE)
LINK = re.compile(r"\[[^\]]+\]\(([^)]+)\)")
CATALOG_ROW = re.compile(r"^\|\s*([a-z0-9]+(?:-[a-z0-9]+)*)\s*\|")


class Report:
    def __init__(self) -> None:
        self.failures: list[str] = []
        self.notes: list[str] = []

    def fail(self, message: str) -> None:
        self.failures.append(message)

    def note(self, message: str) -> None:
        self.notes.append(message)


def parse_scalar(value: str):
    value = value.strip()
    if value in {"", "null", "~"}:
        return None
    if value == "[]":
        return []
    if value.startswith("[") and value.endswith("]"):
        return [parse_scalar(part) for part in split_list(value[1:-1])]
    if len(value) >= 2 and value[0] == value[-1] and value[0] in {'"', "'"}:
        return value[1:-1]
    return value


def split_list(inner: str) -> list[str]:
    items: list[str] = []
    buf: list[str] = []
    quote = ""
    for char in inner:
        if quote:
            buf.append(char)
            if char == quote:
                quote = ""
            continue
        if char in {'"', "'"}:
            quote = char
            buf.append(char)
            continue
        if char == ",":
            items.append("".join(buf).strip())
            buf = []
            continue
        buf.append(char)
    tail = "".join(buf).strip()
    if tail:
        items.append(tail)
    return [item for item in items if item]


def parse_yaml_block(text: str) -> dict:
    """Parse the small YAML subset used by GGA frontmatter.

    Block lists may place ``-`` at the same column as their key. That is
    valid YAML and is how several pattern contracts are written.
    """
    root: dict = {}
    stack: list[tuple[int, object]] = [(-1, root)]
    lines = text.splitlines()

    def next_content(start: int) -> tuple[int, str] | None:
        for nxt in lines[start:]:
            if nxt.strip() and not nxt.strip().startswith("#"):
                return len(nxt) - len(nxt.lstrip(" ")), nxt.strip()
        return None

    for index, raw in enumerate(lines):
        if not raw.strip() or raw.strip().startswith("#"):
            continue
        indent = len(raw) - len(raw.lstrip(" "))
        line = raw.strip()
        while len(stack) > 1:
            parent_indent, container = stack[-1]
            if isinstance(container, list):
                same_level_sibling = indent == parent_indent and not line.startswith("- ")
                if indent < parent_indent or same_level_sibling:
                    stack.pop()
                    continue
            elif indent <= parent_indent:
                stack.pop()
                continue
            break
        container = stack[-1][1]
        if line.startswith("- "):
            if not isinstance(container, list):
                raise ValueError(f"list item outside a list: {line}")
            container.append(parse_scalar(line[2:]))
            continue
        if ":" not in line:
            raise ValueError(f"expected key: {line}")
        key, _, rest = line.partition(":")
        key = key.strip()
        rest = rest.strip()
        if not isinstance(container, dict):
            raise ValueError(f"key inside a list: {key}")
        if rest:
            container[key] = parse_scalar(rest)
            continue
        nxt = next_content(index + 1)
        if nxt and nxt[0] >= indent and nxt[1].startswith("- "):
            child: object = []
            stack.append((indent, child))
        elif nxt and nxt[0] > indent:
            child = {}
            stack.append((indent, child))
        else:
            child = None
        container[key] = child
    return root


def split_frontmatter(text: str) -> tuple[dict | None, str]:
    match = re.match(r"^---\r?\n(.*?)\r?\n---\r?\n", text, re.DOTALL)
    if not match:
        return None, text
    return parse_yaml_block(match.group(1)), text[match.end() :]


def headings(body: str) -> list[str]:
    return HEADING.findall(body)


def as_str_list(value, label: str, report: Report, path: Path) -> list[str]:
    if value is None:
        return []
    if not isinstance(value, list) or not all(isinstance(item, str) for item in value):
        report.fail(f"{path}: {label} must be a list of strings")
        return []
    return value


def check_levels(frontmatter: dict, path: Path, report: Report) -> None:
    conformance = frontmatter.get("conformance")
    if not isinstance(conformance, dict):
        report.fail(f"{path}: conformance map is missing")
        return
    minimum = conformance.get("minimum")
    target = conformance.get("target")
    required = as_str_list(conformance.get("required"), "required", report, path)
    desired = as_str_list(conformance.get("desired"), "desired", report, path)
    for level in required + desired + [minimum, target]:
        if level not in LEVEL_INDEX:
            report.fail(f"{path}: unknown level {level!r}")
            return
    if "L0" not in required:
        report.fail(f"{path}: L0 must be required")
    overlap = sorted(set(required) & set(desired))
    if overlap:
        report.fail(f"{path}: required and desired overlap: {', '.join(overlap)}")
    if required and minimum != max(required, key=lambda level: LEVEL_INDEX[level]):
        report.fail(f"{path}: minimum must be the highest required level")
    declared = required + desired
    if declared and target != max(declared, key=lambda level: LEVEL_INDEX[level]):
        report.fail(f"{path}: target must be the highest declared level")
    if LEVEL_INDEX[minimum] > LEVEL_INDEX[target]:
        report.fail(f"{path}: minimum is above target")
    missing = [level for level in LEVELS if level not in set(declared) and LEVEL_INDEX[level] <= LEVEL_INDEX[target]]
    if missing:
        report.note(f"{path}: undeclared {', '.join(missing)} treated as not applicable")


def resolve_use(use: str, source: Path, root: Path) -> Path | None:
    if PIN.match(use):
        return None
    candidate = (source.parent / use).resolve()
    try:
        candidate.relative_to(root)
    except ValueError:
        return candidate
    return candidate


def walk_cycles(graph: dict[str, list[str]], report: Report) -> None:
    visiting: set[str] = set()
    visited: set[str] = set()

    def visit(node: str, trail: list[str]) -> None:
        if node in visiting:
            cycle = " -> ".join(trail + [node])
            report.fail(f"dependency cycle: {cycle}")
            return
        if node in visited:
            return
        visiting.add(node)
        for nxt in graph.get(node, []):
            visit(nxt, trail + [node])
        visiting.remove(node)
        visited.add(node)

    for node in graph:
        visit(node, [])


def parse_catalog(text: str) -> tuple[list[str], list[str]]:
    core: list[str] = []
    optional: list[str] = []
    bucket = core
    for line in text.splitlines():
        if line.startswith("## Optional"):
            bucket = optional
        match = CATALOG_ROW.match(line)
        if match:
            bucket.append(match.group(1))
    return core, optional


def _nonempty_string(value) -> bool:
    return isinstance(value, str) and bool(value.strip())


def _valid_provenance(record: dict) -> bool:
    provenance = record.get("provenance")
    if provenance is not None and not _nonempty_string(provenance):
        return False
    return record.get("status") != "fact" or _nonempty_string(provenance)


def check_linked_findings_fixture(document, path: Path, report: Report) -> None:
    """Validate the subject and complete pair-link contract of one fixture."""
    if not isinstance(document, dict):
        report.fail(f"{path}: fixture must be a JSON object")
        return

    subject = document.get("subject")
    if not isinstance(subject, dict):
        report.fail(f"{path}: subject must be an object with id, label, statement, and status")
        subject = {}
    for field in ("id", "label", "statement", "status"):
        if not _nonempty_string(subject.get(field)):
            report.fail(f"{path}: subject.{field} must be a non-empty string")
    if subject.get("status") not in {"fact", "derived", "hypothesis", "user_input"}:
        report.fail(f"{path}: subject has invalid status {subject.get('status')!r}")
    if not _valid_provenance(subject):
        report.fail(f"{path}: subject provenance must be a non-empty string when supplied and is required for fact")
    subject_id = subject.get("id") if _nonempty_string(subject.get("id")) else None

    for field in ("surface_id", "source_id"):
        if field in document and not _nonempty_string(document.get(field)):
            report.fail(f"{path}: {field} must be a non-empty string when supplied")
    revision = document.get("revision")
    if revision is not None and (isinstance(revision, bool) or not isinstance(revision, (int, str))):
        report.fail(f"{path}: revision must be an integer or string when supplied")

    findings = document.get("findings")
    links = document.get("links")
    if not isinstance(findings, list) or not isinstance(links, list):
        report.fail(f"{path}: findings and links must be arrays")
        return

    finding_ids: list[str] = []
    for index, finding in enumerate(findings):
        if not isinstance(finding, dict):
            report.fail(f"{path}: finding {index} must be an object")
            continue
        finding_id = finding.get("id")
        if not _nonempty_string(finding_id):
            report.fail(f"{path}: finding {index} has no valid id")
            continue
        finding_ids.append(finding_id)
        for field in ("label", "summary", "status"):
            if not _nonempty_string(finding.get(field)):
                report.fail(f"{path}: finding {finding_id} has no valid {field}")
        if finding.get("status") not in {"fact", "derived", "hypothesis", "user_input"}:
            report.fail(f"{path}: finding {finding_id} has invalid status {finding.get('status')!r}")
        if not _valid_provenance(finding):
            report.fail(f"{path}: finding {finding_id} provenance must be a non-empty string when supplied and is required for fact")
        if finding.get("group") is not None and not _nonempty_string(finding.get("group")):
            report.fail(f"{path}: finding {finding_id} group must be a non-empty string or null")

    if len(finding_ids) != len(set(finding_ids)):
        report.fail(f"{path}: finding ids must be unique")
    finding_id_set = set(finding_ids)
    if subject_id and subject_id in finding_id_set:
        report.fail(f"{path}: subject.id must not reuse a finding id")

    subject_link_counts = {finding_id: 0 for finding_id in finding_ids}
    pair_link_counts: dict[tuple[str, str], int] = {}
    link_ids: set[str] = set()
    valid_endpoint_ids = finding_id_set | ({subject_id} if subject_id else set())

    def valid_handoff(value) -> bool:
        return (
            isinstance(value, dict)
            and _nonempty_string(value.get("from"))
            and _nonempty_string(value.get("to"))
        )

    for index, link in enumerate(links):
        if not isinstance(link, dict):
            report.fail(f"{path}: link {index} must be an object")
            continue
        link_id = link.get("id")
        if not _nonempty_string(link_id):
            report.fail(f"{path}: link {index} has no valid id")
            link_id = f"index {index}"
        elif link_id in link_ids:
            report.fail(f"{path}: duplicate link id {link_id}")
        else:
            link_ids.add(link_id)

        for field in ("type", "direction", "verb", "rationale", "status"):
            if not _nonempty_string(link.get(field)):
                report.fail(f"{path}: link {link_id} has no valid {field}")
        if link.get("direction") not in {"directed", "undirected"}:
            report.fail(f"{path}: link {link_id} has invalid direction {link.get('direction')!r}")
        if link.get("status") not in {"fact", "derived", "hypothesis"}:
            report.fail(f"{path}: link {link_id} has invalid status {link.get('status')!r}")
        if not _valid_provenance(link):
            report.fail(f"{path}: link {link_id} provenance must be a non-empty string when supplied and is required for fact")
        if "handoff" in link and link.get("handoff") is not None and not valid_handoff(link.get("handoff")):
            report.fail(f"{path}: link {link_id} has an invalid handoff")

        source = link.get("source_id")
        target = link.get("target_id")
        if source not in valid_endpoint_ids or target not in valid_endpoint_ids:
            report.fail(f"{path}: link {link_id} references an unknown endpoint")
            continue
        if source == target:
            report.fail(f"{path}: link {link_id} is a self-link")
            continue

        is_subject_link = bool(subject_id) and ((source == subject_id) != (target == subject_id))
        if is_subject_link:
            topic_id = target if source == subject_id else source
            if topic_id not in finding_id_set:
                report.fail(f"{path}: link {link_id} must connect the subject to a finding")
                continue
            subject_link_counts[topic_id] += 1
            if "example" in link:
                report.fail(f"{path}: subject link {link_id} must omit example")
        elif source in finding_id_set and target in finding_id_set:
            pair = tuple(sorted((source, target)))
            pair_link_counts[pair] = pair_link_counts.get(pair, 0) + 1
            if not valid_handoff(link.get("handoff")):
                report.fail(f"{path}: topic-pair link {link_id} requires handoff.from and handoff.to")
            if not _nonempty_string(link.get("example")):
                report.fail(f"{path}: topic-pair link {link_id} requires a non-empty example")
        else:
            report.fail(f"{path}: link {link_id} must connect subject-topic or two topics")

    missing_subject_links = [finding_id for finding_id in finding_ids if subject_link_counts.get(finding_id, 0) == 0]
    duplicate_subject_links = {
        finding_id: count for finding_id, count in subject_link_counts.items() if count > 1
    }
    if missing_subject_links:
        report.fail(f"{path}: missing subject links for {missing_subject_links}")
    if duplicate_subject_links:
        report.fail(f"{path}: duplicate subject links for {duplicate_subject_links}")

    expected_pairs = set(combinations(sorted(finding_id_set), 2))
    actual_pairs = set(pair_link_counts)
    missing_pairs = sorted(expected_pairs - actual_pairs)
    duplicate_pairs = {pair: count for pair, count in pair_link_counts.items() if count > 1}
    if missing_pairs:
        report.fail(f"{path}: missing {len(missing_pairs)} topic-pair links, starting with {missing_pairs[:5]}")
    if duplicate_pairs:
        report.fail(f"{path}: duplicate topic-pair links for {duplicate_pairs}")

    expected_total = len(finding_ids) + len(expected_pairs)
    if len(links) != expected_total:
        report.fail(f"{path}: link count is {len(links)}, expected {expected_total}")


def load_patterns(skill: Path, root: Path, report: Report) -> dict[str, dict]:
    patterns: dict[str, dict] = {}
    graph: dict[str, list[str]] = {}
    pattern_root = skill / "patterns"
    for directory in sorted(path for path in pattern_root.iterdir() if path.is_dir()):
        contract = directory / "GGA.md"
        fixture = directory / "fixture.json"
        conformance = directory / "conformance.md"
        for required in (contract, fixture, conformance):
            if not required.is_file():
                report.fail(f"{directory.name}: missing {required.name}")
        if not contract.is_file():
            continue
        text = contract.read_text(encoding="utf-8")
        try:
            frontmatter, body = split_frontmatter(text)
        except ValueError as exc:
            report.fail(f"{contract}: {exc}")
            continue
        if not isinstance(frontmatter, dict):
            report.fail(f"{contract}: missing YAML frontmatter")
            continue
        name = frontmatter.get("name")
        version = frontmatter.get("version")
        kind = frontmatter.get("type")
        description = frontmatter.get("description")
        if name != directory.name or not isinstance(name, str) or not SLUG.match(name):
            report.fail(f"{contract}: name must be the directory slug")
        if not isinstance(version, str) or not SEMVER.match(version):
            report.fail(f"{contract}: version must be a quoted semantic version")
        if kind not in PATTERN_TYPES:
            report.fail(f"{contract}: type must be primitive, pattern, or composite")
        if not isinstance(description, str) or not description.strip():
            report.fail(f"{contract}: description is empty")
        found = headings(body)
        if found != list(PATTERN_SECTIONS):
            report.fail(f"{contract}: sections are {found}")
        check_levels(frontmatter, contract, report)
        uses = as_str_list(frontmatter.get("uses"), "uses", report, contract)
        resolved: list[str] = []
        for use in uses:
            if PIN.match(use):
                report.fail(f"{contract}: pattern uses must be relative files, found pin {use}")
                continue
            target = resolve_use(use, contract, root)
            if target is None or not target.is_file():
                report.fail(f"{contract}: missing relative dependency {use}")
                continue
            resolved.append(target.parent.name)
            try:
                dependency_frontmatter, _ = split_frontmatter(target.read_text(encoding="utf-8"))
            except ValueError as exc:
                report.fail(f"{target}: {exc}")
                continue
            dependency_version = (dependency_frontmatter or {}).get("version")
            if dependency_version != version:
                report.fail(
                    f"{contract}: dependency {use} version {dependency_version} != {version}"
                )
        graph[name] = resolved
        try:
            fixture_document = json.loads(fixture.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as exc:
            report.fail(f"{fixture}: {exc}")
        else:
            if name == LINKED_FINDINGS_PATTERN:
                check_linked_findings_fixture(fixture_document, fixture, report)
        if conformance.is_file() and not conformance.read_text(encoding="utf-8").strip():
            report.fail(f"{conformance}: empty")
        patterns[name] = frontmatter
    walk_cycles(graph, report)
    return patterns


def check_skill(root: Path, report: Report) -> dict[str, dict]:
    skill = root / "gga"
    skill_file = skill / "SKILL.md"
    if not skill_file.is_file():
        report.fail("gga/SKILL.md is missing")
        return {}
    text = skill_file.read_text(encoding="utf-8")
    try:
        frontmatter, _ = split_frontmatter(text)
    except ValueError as exc:
        report.fail(f"gga/SKILL.md: {exc}")
        frontmatter = None
    if not frontmatter or frontmatter.get("name") != "gga":
        report.fail("gga/SKILL.md: frontmatter name must be gga")
    for relative in PROGRESSIVE:
        if not (skill / relative).is_file():
            report.fail(f"progressive file missing: gga/{relative}")
        elif relative not in text:
            report.fail(f"gga/SKILL.md does not reference {relative}")
    catalog_path = skill / "CATALOG.md"
    core: list[str] = []
    optional: list[str] = []
    if catalog_path.is_file():
        core, optional = parse_catalog(catalog_path.read_text(encoding="utf-8"))
    if len(core) != 24 or len(set(core)) != 24:
        report.fail(f"catalog core count is {len(core)}, expected 24 unique patterns")
    if len(optional) != len(OPTIONAL_PATTERNS) or set(optional) != OPTIONAL_PATTERNS:
        report.fail(f"catalog optional extension is {optional}, expected {sorted(OPTIONAL_PATTERNS)}")
    patterns = load_patterns(skill, root, report)
    expected = set(core + optional)
    if set(patterns) != expected:
        missing = sorted(expected - set(patterns))
        extra = sorted(set(patterns) - expected)
        report.fail(f"pattern directories differ from catalog; missing={missing} extra={extra}")
    discovery_path = skill / "tests" / "discovery-fixtures.json"
    try:
        discovery = json.loads(discovery_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        report.fail(f"{discovery_path}: {exc}")
        discovery = []
    if not isinstance(discovery, list) or len(discovery) != 18:
        report.fail(f"discovery fixtures count is {len(discovery) if isinstance(discovery, list) else 'invalid'}, expected 18")
    seen: set[str] = set()
    for item in discovery if isinstance(discovery, list) else []:
        if not isinstance(item, dict):
            report.fail("discovery fixture is not an object")
            continue
        identifier = item.get("id")
        if not isinstance(identifier, str) or identifier in seen:
            report.fail(f"discovery fixture id is missing or duplicated: {identifier!r}")
        else:
            seen.add(identifier)
        candidates = item.get("candidate_patterns")
        if not isinstance(candidates, list):
            report.fail(f"{identifier}: candidate_patterns must be a list")
            continue
        for candidate in candidates:
            if candidate not in patterns:
                report.fail(f"{identifier}: unknown pattern {candidate}")
    return patterns


def check_pin(pin: str, patterns: dict[str, dict], path: Path, report: Report) -> None:
    match = PIN.match(pin)
    if not match:
        report.fail(f"{path}: invalid pin {pin}")
        return
    name, version = match.groups()
    frontmatter = patterns.get(name)
    if frontmatter is None:
        report.fail(f"{path}: pin {pin} does not resolve to a core pattern")
        return
    if frontmatter.get("version") != version:
        report.fail(f"{path}: pin {pin} does not match contract version {frontmatter.get('version')}")


def check_workflows(root: Path, patterns: dict[str, dict], report: Report) -> int:
    library = root / "workflows"
    readme = library / "README.md"
    specification = library / "SPECIFICATION.md"
    if not readme.is_file() or not specification.is_file():
        report.fail("workflows/README.md or workflows/SPECIFICATION.md is missing")
        return 0
    readme_text = readme.read_text(encoding="utf-8")
    linked: dict[str, tuple[str, int]] = {}
    for match in LINK.finditer(readme_text):
        href = match.group(1).split("#", 1)[0]
        if href.startswith(("http://", "https://")):
            continue
        target = (readme.parent / href).resolve()
        try:
            target.relative_to(library.resolve())
        except ValueError:
            report.fail(f"workflows/README.md link escapes the library: {href}")
            continue
        if not target.is_file():
            report.fail(f"workflows/README.md broken link: {href}")
            continue
        row = re.search(rf"\({re.escape(href)}\)\s*\|[^|]*\|\s*(\d+)\s*\|", readme_text)
        linked[target.parent.name] = (href, int(row.group(1)) if row else -1)
    count = 0
    for contract in sorted(library.rglob("WORKFLOW.md")):
        count += 1
        directory = contract.parent
        slug = directory.name
        text = contract.read_text(encoding="utf-8")
        try:
            frontmatter, body = split_frontmatter(text)
        except ValueError as exc:
            report.fail(f"{contract}: {exc}")
            continue
        if not isinstance(frontmatter, dict):
            report.fail(f"{contract}: missing frontmatter")
            continue
        if frontmatter.get("name") != slug:
            report.fail(f"{contract}: name must match directory {slug}")
        version = frontmatter.get("version")
        if version != "0.1.0" or frontmatter.get("workflow_spec") != "0.1.0":
            report.fail(f"{contract}: expected version and workflow_spec 0.1.0")
        if headings(body) != list(WORKFLOW_SECTIONS):
            report.fail(f"{contract}: sections are {headings(body)}")
        uses = as_str_list(frontmatter.get("uses"), "uses", report, contract)
        for pin in uses:
            check_pin(pin, patterns, contract, report)
        companion = directory / "workflow.json"
        fixture = directory / "fixture.json"
        conformance = directory / "conformance.md"
        for required in (companion, fixture, conformance):
            if not required.is_file():
                report.fail(f"{directory}: missing {required.name}")
        try:
            document = json.loads(companion.read_text(encoding="utf-8"))
            json.loads(fixture.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as exc:
            report.fail(f"{directory}: {exc}")
            continue
        if document.get("name") != slug or document.get("version") != version:
            report.fail(f"{companion}: name or version differs from WORKFLOW.md")
        if document.get("entry") != frontmatter.get("entry"):
            report.fail(f"{companion}: entry differs from WORKFLOW.md")
        if document.get("terminal") != frontmatter.get("terminal"):
            report.fail(f"{companion}: terminal differs from WORKFLOW.md")
        nodes = document.get("nodes")
        terminals = document.get("terminal")
        if not isinstance(nodes, list) or not isinstance(terminals, list):
            report.fail(f"{companion}: nodes and terminal must be lists")
            continue
        node_ids = [node.get("id") for node in nodes if isinstance(node, dict)]
        if len(node_ids) != len(set(node_ids)) or any(not isinstance(node_id, str) for node_id in node_ids):
            report.fail(f"{companion}: node ids must be unique strings")
        if document.get("entry") not in node_ids:
            report.fail(f"{companion}: entry is not a node")
        if set(node_ids) & set(terminals):
            report.fail(f"{companion}: a terminal name collides with a node id")
        node_pins: list[str] = []
        decision_nodes = 0
        for node in nodes:
            if not isinstance(node, dict):
                report.fail(f"{companion}: node is not an object")
                continue
            if node.get("kind") not in {"artifact", "decision", "terminal"}:
                report.fail(f"{companion}: node {node.get('id')} has kind {node.get('kind')}")
            if node.get("kind") == "decision":
                decision_nodes += 1
            pin = node.get("gga")
            if not isinstance(pin, str):
                report.fail(f"{companion}: node {node.get('id')} has no gga pin")
                continue
            check_pin(pin, patterns, companion, report)
            node_pins.append(pin)
            if pin not in uses:
                report.fail(f"{companion}: node pin {pin} is absent from uses")
        if decision_nodes < 1:
            report.fail(f"{companion}: no decision node")
        transitions = list(document.get("transitions") or [])
        global_transition = document.get("global_transition")
        if isinstance(global_transition, dict):
            transitions.append(global_transition)
        human = 0
        transition_ids: list[str] = []
        for edge in transitions:
            if not isinstance(edge, dict):
                report.fail(f"{companion}: transition is not an object")
                continue
            transition_ids.append(str(edge.get("id")))
            source = edge.get("source")
            target = edge.get("target")
            if source != "any nonterminal" and source not in node_ids:
                report.fail(f"{companion}: transition source {source} is unknown")
            if target not in node_ids and target not in terminals:
                report.fail(f"{companion}: transition target {target} is unknown")
            if edge.get("trigger") not in {"local", "inference", "human"}:
                report.fail(f"{companion}: trigger {edge.get('trigger')} is invalid")
            if edge.get("trigger") == "human":
                human += 1
            if not edge.get("guard"):
                report.fail(f"{companion}: transition {edge.get('id')} has no guard")
        if human < 1:
            report.fail(f"{companion}: no human transition")
        if len(transition_ids) != len(set(transition_ids)):
            report.fail(f"{companion}: duplicate transition ids")
        href, expected_nodes = linked.get(slug, ("", -1))
        if not href:
            report.fail(f"workflows/README.md does not link {slug}")
        elif expected_nodes != len(nodes):
            report.fail(f"workflows/README.md node count for {slug} is {expected_nodes}, JSON has {len(nodes)}")
    if count != 15:
        report.fail(f"workflow count is {count}, expected 15")
    if "15 workflows" not in readme_text:
        report.fail("workflows/README.md does not state 15 workflows")
    return count


def main() -> int:
    root = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else Path(__file__).resolve().parents[1]
    report = Report()
    patterns = check_skill(root, report)
    workflows = check_workflows(root, patterns, report)
    core = [name for name in patterns if name not in OPTIONAL_PATTERNS]
    print(f"root: {root}")
    print(f"patterns: {len(patterns)} ({len(core)} core + {len(patterns) - len(core)} optional)")
    print(f"workflows: {workflows}")
    for note in report.notes:
        print(f"NOTE {note}")
    if report.failures:
        print(f"FAIL {len(report.failures)}")
        for failure in report.failures:
            print(f"FAIL {failure}")
        return 1
    print("PASS structural and semantic contracts")
    return 0


if __name__ == "__main__":
    sys.exit(main())
