#!/usr/bin/env python3
"""Regression tests for the Linked Findings Explorer semantic validator."""

import copy
import json
from pathlib import Path
import unittest

import validate_gga

ROOT = Path(__file__).resolve().parents[1]
FIXTURE = ROOT / "gga/patterns/linked-findings-explorer/fixture.json"
VALID_DOCUMENT = json.loads(FIXTURE.read_text(encoding="utf-8"))


class LinkedFindingsValidationTests(unittest.TestCase):
    def setUp(self):
        self.document = copy.deepcopy(VALID_DOCUMENT)

    def failures_for(self, document):
        report = validate_gga.Report()
        validate_gga.check_linked_findings_fixture(document, Path("fixture.json"), report)
        return report.failures

    def assert_failure(self, fragment, document=None):
        failures = self.failures_for(self.document if document is None else document)
        self.assertTrue(
            any(fragment in failure for failure in failures),
            msg=f"Expected {fragment!r} in {failures}",
        )

    def test_closed_fixture_is_valid_and_complete(self):
        self.assertEqual(2, self.document["revision"])
        self.assertEqual(9, len(self.document["findings"]))
        self.assertEqual(45, len(self.document["links"]))
        self.assertEqual([], self.failures_for(self.document))

    def test_empty_generation_is_valid(self):
        document = {
            "subject": self.document["subject"],
            "findings": [],
            "links": [],
        }
        self.assertEqual([], self.failures_for(document))

    def test_missing_subject_is_rejected(self):
        del self.document["subject"]
        self.assert_failure("subject must be an object")
        self.assert_failure("missing subject links")

    def test_missing_subject_link_is_rejected(self):
        self.document["links"] = [
            link for link in self.document["links"]
            if link["id"] != "subject-link-item-a"
        ]
        self.assert_failure("missing subject links for ['item-a']")

    def test_missing_topic_pair_is_rejected(self):
        self.document["links"] = [
            link for link in self.document["links"]
            if link["id"] != "pair-item-a-item-c"
        ]
        self.assert_failure("missing 1 topic-pair links")

    def test_incomplete_topic_pair_is_rejected(self):
        link = next(link for link in self.document["links"] if link["id"] == "edge-1")
        del link["rationale"]
        del link["handoff"]
        del link["example"]
        self.assert_failure("link edge-1 has no valid rationale")
        self.assert_failure("topic-pair link edge-1 requires handoff.from and handoff.to")
        self.assert_failure("topic-pair link edge-1 requires a non-empty example")

    def test_duplicate_topic_pair_is_rejected(self):
        duplicate = copy.deepcopy(next(link for link in self.document["links"] if link["id"] == "edge-1"))
        duplicate["id"] = "edge-duplicate"
        self.document["links"].append(duplicate)
        self.assert_failure("duplicate topic-pair links")

    def test_unknown_endpoint_is_rejected(self):
        invalid = copy.deepcopy(next(link for link in self.document["links"] if link["id"] == "edge-1"))
        invalid["id"] = "edge-unknown"
        invalid["target_id"] = "item-unknown"
        self.document["links"].append(invalid)
        self.assert_failure("link edge-unknown references an unknown endpoint")

    def test_subject_cannot_be_a_finding(self):
        self.document["findings"].append({
            "id": "subject-records",
            "label": "Duplicate subject",
            "summary": "Invalid topic identity.",
            "status": "derived",
        })
        self.assert_failure("subject.id must not reuse a finding id")

    def test_subject_link_must_omit_example(self):
        link = next(link for link in self.document["links"] if link["id"] == "subject-link-item-a")
        link["example"] = "Not allowed on a subject link."
        self.assert_failure("subject link subject-link-item-a must omit example")

    def test_fact_requires_provenance(self):
        for record_type in ("subject", "finding", "link"):
            with self.subTest(record_type=record_type):
                document = copy.deepcopy(self.document)
                if record_type == "subject":
                    document["subject"]["status"] = "fact"
                    document["subject"]["provenance"] = None
                elif record_type == "finding":
                    document["findings"][0]["provenance"] = None
                else:
                    link = next(link for link in document["links"] if link["id"] == "edge-1")
                    link["provenance"] = None
                self.assert_failure("provenance must be a non-empty string", document)

    def test_invalid_subject_status_is_rejected(self):
        self.document["subject"]["status"] = "unknown"
        self.assert_failure("subject has invalid status")


if __name__ == "__main__":
    unittest.main()
