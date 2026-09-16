"""Offline regression checks; these do not replace a publication review."""

import copy
import importlib.util
import json
from pathlib import Path
import re
import unittest
from urllib.parse import unquote, urlsplit


ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location(
    "validate_trace", ROOT / "samples" / "validate_trace.py"
)
TRACE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(TRACE)


class TraceTests(unittest.TestCase):
    def setUp(self):
        self.trace = json.loads((ROOT / "samples" / "workflow.json").read_text())

    def test_complete_synthetic_trace(self):
        TRACE.validate(self.trace)

    def test_every_required_gate_is_needed(self):
        for phase in TRACE.PHASES:
            with self.subTest(phase=phase):
                changed = copy.deepcopy(self.trace)
                changed["events"] = [
                    event for event in changed["events"] if event["phase"] != phase
                ]
                with self.assertRaises(ValueError):
                    TRACE.validate(changed)

    def test_agent_cannot_authorize_release(self):
        for event in self.trace["events"]:
            if event["phase"] == "release_approval":
                event["actor"] = "assistant"
        with self.assertRaises(ValueError):
            TRACE.validate(self.trace)

    def test_wrong_deployed_revision_cannot_pass(self):
        for event in self.trace["events"]:
            if event["phase"] == "deployment_verification" and event["status"] == "passed":
                event["observed_revision"] = "synthetic-other-revision"
        with self.assertRaises(ValueError):
            TRACE.validate(self.trace)

    def test_blocked_attempt_requires_containment(self):
        self.trace["events"] = [
            event for event in self.trace["events"] if event["phase"] != "containment"
        ]
        with self.assertRaises(ValueError):
            TRACE.validate(self.trace)

    def test_changed_candidate_invalidates_evidence(self):
        self.trace["events"][-1]["candidate"] = "synthetic-other-revision"
        with self.assertRaises(ValueError):
            TRACE.validate(self.trace)

    def test_reordered_or_undated_events_fail(self):
        changed = copy.deepcopy(self.trace)
        changed["events"][1]["at"] = "2026-09-14T09:00:00Z"
        with self.assertRaises(ValueError):
            TRACE.validate(changed)
        self.trace["events"][0]["at"] = "2026-09-15T09:00:00"
        with self.assertRaises(ValueError):
            TRACE.validate(self.trace)

    def test_real_or_incomplete_trace_is_rejected(self):
        self.trace["synthetic"] = False
        with self.assertRaises(ValueError):
            TRACE.validate(self.trace)


class PublicationTests(unittest.TestCase):
    def test_required_artifacts(self):
        paths = [
            "README.md", "architecture.md", "PROVENANCE.md", "SECURITY.md",
            "CONTRIBUTING.md", "SUPPORT.md", "LICENSE", "LICENSE-DOCS",
            "screenshots/README.md", "samples/workflow.json",
            "decisions/001-evidence-ownership.md", "decisions/002-approval-boundary.md",
            "decisions/003-verification-and-containment.md", ".github/workflows/test.yml",
        ]
        for path in paths:
            with self.subTest(path=path):
                self.assertTrue((ROOT / path).is_file())

    def test_relative_markdown_links_resolve(self):
        for path in ROOT.rglob("*.md"):
            for target in re.findall(r"\[[^\]]*\]\(([^)]+)\)", path.read_text()):
                parsed = urlsplit(target)
                if parsed.scheme or not parsed.path:
                    continue
                resolved = (path.parent / unquote(parsed.path)).resolve()
                self.assertTrue(resolved.is_relative_to(ROOT), path)
                self.assertTrue(resolved.exists(), (path, target))

    def test_public_content_has_no_obvious_disclosure(self):
        private_address = re.compile(
            r"\b(?:10\.\d+\.\d+\.\d+|192\.168\.\d+\.\d+|"
            r"172\.(?:1[6-9]|2\d|3[01])\.\d+\.\d+|"
            r"100\.(?:6[4-9]|[7-9]\d|1[01]\d|12[0-7])\.\d+\.\d+)\b"
        )
        for folder in (ROOT / "samples", ROOT / "decisions"):
            for path in folder.rglob("*"):
                if path.is_file() and "__pycache__" not in path.parts:
                    content = path.read_text()
                    self.assertFalse(private_address.search(content), path)
                    self.assertNotRegex(content, r"/(?:Users|home)/[A-Za-z0-9]")
                    self.assertNotRegex(content, r"-----BEGIN [A-Z ]*PRIVATE KEY-----")

    def test_ci_is_hosted_and_read_only(self):
        workflow = (ROOT / ".github/workflows/test.yml").read_text()
        self.assertIn("runs-on: ubuntu-latest", workflow)
        self.assertIn("contents: read", workflow)
        self.assertNotRegex(workflow, r"self-hosted|secrets\.|contents: write|pull_request_target")
        actions = re.findall(r"uses:\s+(\S+)", workflow)
        self.assertTrue(actions)
        for action in actions:
            self.assertRegex(action, r"^[\w/-]+@[a-f0-9]{40}$")
        self.assertIn(
            "actions/checkout@d23441a48e516b6c34aea4fa41551a30e30af803",
            workflow,
        )
        self.assertIn("persist-credentials: false", workflow)


if __name__ == "__main__":
    unittest.main()
