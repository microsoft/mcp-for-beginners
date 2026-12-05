"""Fail-closed tests for required client scenarios and the negative control."""

import contextlib
import io
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

import run_conformance as runner
from client import require_loopback


class ClientGateTests(unittest.TestCase):
    def run_gate(self, *, checks=None, suite_exit=0, extra=(), omit=False):
        with tempfile.TemporaryDirectory() as temporary:
            output = Path(temporary)

            def suite(command, **kwargs):
                if not omit:
                    directory = output / "raw" / "request-metadata-2026-12-05T08-00-00-000Z"
                    directory.mkdir(parents=True)
                    (directory / "checks.json").write_text(json.dumps(checks), encoding="utf-8")
                return subprocess.CompletedProcess(command, suite_exit, "", "")

            argv = ["runner", "--client", str(runner.HERE / "client.py"), "--output-dir", str(output), *extra]
            with (patch.object(sys, "argv", argv),
                  patch.object(runner, "committed_scenarios", return_value=["request-metadata"]),
                  patch.object(runner, "required_scenarios_from_package", return_value=["request-metadata"]),
                  patch.object(runner, "npx_command", side_effect=lambda *args: ["npx", *args]),
                  patch.object(runner.subprocess, "run", side_effect=suite),
                  contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO())):
                result = runner.main()
            return result, json.loads((output / "summary.json").read_text())

    def test_missing_and_empty_required_results_fail_even_when_suite_exits_zero(self):
        for omit in (True, False):
            with self.subTest(omit=omit):
                result, summary = self.run_gate(checks=[], omit=omit)
                self.assertEqual(result, 1)
                self.assertIn("no results", summary["problems"][0])

    def test_failure_is_not_hidden_by_zero_exit_code(self):
        result, summary = self.run_gate(checks=[{"id": "version", "status": "FAILURE"}])
        self.assertEqual(result, 1)
        self.assertEqual(summary["unexpected_failures"], ["request-metadata:version"])

    def test_negative_control_requires_exact_failure(self):
        extra = ["--scenario", "request-metadata", "--expect", "fail",
                 "--expect-failed-check", "request-metadata:version"]
        for check, expected in (("version", 0), ("unrelated", 1)):
            with self.subTest(check=check):
                result, _ = self.run_gate(
                    checks=[{"id": check, "status": "FAILURE"}], suite_exit=1, extra=extra,
                )
                self.assertEqual(result, expected)

    def test_negative_control_rejects_an_unexpected_pass(self):
        result, _ = self.run_gate(
            checks=[{"id": "version", "status": "SUCCESS"}],
            extra=["--expect", "fail", "--expect-failed-check", "request-metadata:version"],
        )
        self.assertEqual(result, 1)

    def test_client_results_keep_nested_auth_names(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            directory = root / "auth" / "iss-supported-2026-12-05T08-00-00-000Z"
            directory.mkdir(parents=True)
            (directory / "checks.json").write_text('[{"id":"issuer","status":"SUCCESS"}]')
            self.assertEqual(set(runner.collect_results(root, "client")), {"auth/iss-supported"})

    def test_roles_do_not_mix_required_or_informational_scenarios(self):
        listing = ("Server scenarios (test against a server):\n  - server-stateless\n\n"
                   "Client scenarios (test against a client):\n  - request-metadata\n\n"
                   "Run and reported, but never scored:\n  - extra\n")
        with (patch.object(runner, "npx_command", return_value=["npx"]),
              patch.object(runner.subprocess, "run", return_value=subprocess.CompletedProcess([], 0, listing))):
            self.assertEqual(runner.required_scenarios_from_package(5, "client"), ["request-metadata"])
            self.assertEqual(runner.required_scenarios_from_package(5, "server"), ["server-stateless"])

    def test_fixture_client_refuses_external_urls_and_embedded_credentials(self):
        for url in ("https://example.com", "http://localhost.evil.test", "http://user:secret@localhost",
                    "file:///etc/passwd", "https://localhost"):
            with self.subTest(url=url), self.assertRaises(ValueError):
                require_loopback(url)
        require_loopback("http://127.0.0.1:8080/mcp")


if __name__ == "__main__":
    unittest.main()
