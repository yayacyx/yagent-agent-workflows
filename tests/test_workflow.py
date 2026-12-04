import json
from pathlib import Path
import unittest

from agent_workflows.workflow import critique, handoff


class WorkflowTests(unittest.TestCase):
    def setUp(self):
        fixture = Path(__file__).resolve().parents[1] / "examples" / "atlas-mini" / "project.json"
        self.project = json.loads(fixture.read_text(encoding="utf-8"))

    def test_single_agent_returns_a_specific_revision(self):
        result = critique(self.project["brief"], self.project["observations"]["v1"])
        self.assertEqual(result.verdict, "REVISE")
        self.assertEqual(result.findings, ("Lower the camera so the transfer point is visible.",))

    def test_missing_observations_require_revision(self):
        self.assertEqual(critique(self.project["brief"], {}).verdict, "REVISE")

    def test_passing_review_waits_for_human_decision(self):
        trace = handoff(self.project)
        self.assertIn("Independent critique [v2]: PASS", trace)
        self.assertIn("Human decision [v2]: delivery=pending, reuse=undecided", trace)

    def test_delivery_and_reuse_are_separate_for_each_version(self):
        trace = handoff(self.project, approve_delivery="v2")
        self.assertIn("Human decision [v1]: delivery=held for revision, reuse=undecided", trace)
        self.assertIn("Human decision [v2]: delivery=approved, reuse=undecided", trace)
        reuse_trace = handoff(self.project, grant_reuse="v2")
        self.assertIn("Human decision [v2]: delivery=pending, reuse=granted", reuse_trace)

    def test_duplicate_version_cannot_receive_approval(self):
        duplicate = dict(self.project["candidates"][-1], shot="A closer angle on the handoff.")
        self.project["candidates"].append(duplicate)
        with self.assertRaisesRegex(ValueError, "Duplicate candidate version v2"):
            handoff(self.project, approve_delivery="v2")

    def test_delivery_and_reuse_require_a_passing_known_version(self):
        for flag in ("approve_delivery", "grant_reuse"):
            for version in ("v1", "v3"):
                with self.subTest(flag=flag, version=version):
                    with self.assertRaisesRegex(ValueError, "needs a passing review"):
                        handoff(self.project, **{flag: version})

    def test_shot_description_does_not_change_verdicts(self):
        def verdicts():
            return [
                line for line in handoff(self.project)
                if line.startswith("Independent critique")
            ]

        expected = verdicts()
        self.project["candidates"][0]["shot"] = "Editorial wide shot."
        self.assertEqual(verdicts(), expected)

    def test_unsupported_claim_stops_handoff(self):
        self.project["candidates"][0]["claim"] = "Unverified operating range"
        with self.assertRaisesRegex(ValueError, "unsupported claim"):
            handoff(self.project)

    def test_reference_requires_a_shared_source(self):
        self.project["reference"]["source_id"] = "unrelated-model-record"
        with self.assertRaisesRegex(ValueError, "shared, checked model source"):
            handoff(self.project)
