"""Prove the migration rules against frozen local peers.

Every peer runs on this machine, so the tests are offline. Nothing sleeps:
a peer that never answers is bounded by an explicit, injectable timeout.

Run from this folder:

    python -W error -m unittest -v test_migration
"""

from __future__ import annotations

import asyncio
import json
import logging
import os
import subprocess
import sys
import tempfile
import time
import unittest
from collections.abc import Awaitable, Callable
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path
from typing import Annotated, Any
from unittest.mock import patch

import jsonschema
from mcp import Client, ClientSession, MCPError, types
from mcp.client.streamable_http import streamable_http_client
from mcp.server.mcpserver import MCPServer
from mcp.server.mcpserver.exceptions import InvalidSignature
from mcp.shared.message import SessionMessage
from pydantic import Field, ValidationError

import probe_client as pc
import observe_learn
from frozen_wire import LEGACY, MODERN
from http_peer import HttpPeer

SILENT = 0.5  # seconds to wait for a peer that never answers
ANSWER = 20.0  # seconds for a peer that does answer, including its start-up
FORECAST = {"city": "Seattle", "temperature_c": 21.5, "conditions": "sunny"}


@dataclass
class Run:
    records: list[dict[str, Any]]
    result: pc.Negotiated | pc.NegotiationError
    outcome: Any = None
    seconds: float = 0.0


def sent(records: list[dict[str, Any]]) -> list[str]:
    """Methods the client put on the wire, in order."""
    return [
        record["message"]["method"]
        for record in records
        if record.get("dir") == "client->server" and "method" in record.get("message", {})
    ]


def reply_to(records: list[dict[str, Any]], method: str) -> dict[str, Any]:
    """The peer's reply to the last `method` request."""
    request_id = next(
        record["message"]["id"]
        for record in reversed(records)
        if record.get("dir") == "client->server" and record["message"].get("method") == method
    )
    return next(
        record["message"]
        for record in records
        if record.get("dir") == "server->client" and record.get("message", {}).get("id") == request_id
    )


def events(records: list[dict[str, Any]], name: str) -> list[dict[str, Any]]:
    return [{k: v for k, v in record.items() if k not in {"seq", "event"}} for record in records
            if record.get("event") == name]


def call_forecast(session: ClientSession) -> Awaitable[pc.Outcome]:
    return pc.try_tool(session, "get_forecast", {"city": "Seattle"})


class PeerTestCase(unittest.IsolatedAsyncioTestCase):
    def setUp(self) -> None:
        self.errlog = open(os.devnull, "w")
        self.addCleanup(self.errlog.close)

    async def asyncSetUp(self) -> None:
        # The test loop runs in debug mode. Starting a peer process briefly
        # blocks it, which isn't worth a "slow callback" warning.
        asyncio.get_running_loop().slow_callback_duration = ANSWER

    async def probe(
        self,
        *peer: str,
        env: dict[str, str] | None = None,
        then: Callable[[ClientSession], Awaitable[Any]] | None = None,
        **policy: Any,
    ) -> Run:
        """Start a stdio peer, negotiate under `policy`, then optionally use the session."""
        policy.setdefault("probe_timeout", ANSWER)
        policy.setdefault("handshake_timeout", ANSWER)
        recorder = pc.TraceRecorder()
        run = Run(recorder.records, pc.NegotiationError("not negotiated"))
        transport = pc.stdio_transport(pc.peer_parameters(*peer, env=env), recorder, self.errlog)
        try:
            async with pc.open_session(transport) as session:
                started = time.monotonic()
                try:
                    run.result = await pc.negotiate(session, recorder, **policy)
                finally:
                    run.seconds = time.monotonic() - started
                if then is not None:
                    run.outcome = await then(session)
        except pc.NegotiationError as error:
            run.result = error
        return run

    async def http_probe(self, discover_status: int, **policy: Any) -> Run:
        recorder = pc.TraceRecorder()
        run = Run(recorder.records, pc.NegotiationError("not negotiated"))
        with HttpPeer(discover_status) as peer:
            try:
                async with pc.open_session(pc.http_transport(peer.url, recorder)) as session:
                    run.result = await pc.negotiate(
                        session, recorder, transport="http", probe_timeout=ANSWER, handshake_timeout=ANSWER, **policy
                    )
            except pc.NegotiationError as error:
                run.result = error
        return run

    def assertNegotiated(self, run: Run, era: str, version: str) -> None:
        self.assertIsInstance(run.result, pc.Negotiated, run.result)
        self.assertEqual((run.result.era, run.result.version), (era, version))
        proof = pc.prove_revision(run.records)
        self.assertEqual((proof.era, proof.version), (era, version), proof.detail)


class ModernErrorStub:
    """A session whose peer answers the probe with one recognized modern error.

    It writes the exchange to the trace the way the real transport does, and it
    fails the test if the client ever falls back to `initialize`.
    """

    def __init__(self, recorder: pc.TraceRecorder, code: int, data: Any = None) -> None:
        self.recorder, self.code, self.data = recorder, code, data

    async def send_discover(self, version: str) -> dict[str, Any]:
        params = {"_meta": {types.PROTOCOL_VERSION_META_KEY: version}}
        request = types.JSONRPCRequest(jsonrpc="2.0", id=1, method="server/discover", params=params)
        error = types.ErrorData(code=self.code, message="refused", data=self.data)
        self.recorder.message("client->server", SessionMessage(message=request))
        self.recorder.message("server->client", SessionMessage(message=types.JSONRPCError(jsonrpc="2.0", id=1, error=error)))
        raise MCPError(self.code, "refused", self.data)

    async def initialize(self) -> None:
        raise AssertionError("the client fell back to initialize after a modern error")


class StdioCompatibilityTests(PeerTestCase):
    """The four peer behaviors in the stdio backward-compatibility rules."""

    async def test_discover_success_runs_modern(self) -> None:
        run = await self.probe("modern_peer.py")
        self.assertNegotiated(run, "modern", MODERN)
        self.assertEqual(sent(run.records), ["server/discover"])

    async def test_unsupported_version_error_retries_without_fallback(self) -> None:
        for peer in ("modern_peer.py", "auth_error_peer.py"):
            with self.subTest(peer=peer):
                run = await self.probe(peer, first_version="2099-01-01", allow_legacy=True)
                self.assertNegotiated(run, "modern", MODERN)
                errors = [
                    record["message"]["error"]
                    for record in run.records
                    if record.get("dir") == "server->client" and "error" in record["message"]
                ]
                self.assertEqual([error["code"] for error in errors], [types.UNSUPPORTED_PROTOCOL_VERSION])
                self.assertEqual(errors[0]["data"], {"supported": [MODERN], "requested": "2099-01-01"})
                self.assertEqual(events(run.records, "retry"), [{"version": MODERN, "supported": [MODERN]}])
                self.assertEqual(sent(run.records), ["server/discover", "server/discover"])

    async def test_no_mutual_version_never_falls_back(self) -> None:
        recorder = pc.TraceRecorder()
        stub = ModernErrorStub(
            recorder, types.UNSUPPORTED_PROTOCOL_VERSION, {"supported": ["2099-01-01"], "requested": MODERN}
        )
        with self.assertRaises(pc.NoMutualVersionError):
            await pc.negotiate(stub, recorder, allow_legacy=True)  # type: ignore[arg-type]

    async def test_other_modern_errors_never_fall_back(self) -> None:
        for code in (types.HEADER_MISMATCH, types.MISSING_REQUIRED_CLIENT_CAPABILITY):
            with self.subTest(code=code):
                recorder = pc.TraceRecorder()
                with self.assertRaises(pc.ModernPeerError):
                    await pc.negotiate(ModernErrorStub(recorder, code), recorder, allow_legacy=True)  # type: ignore[arg-type]

    async def test_unrecognized_legacy_replies_fall_back_when_allowed(self) -> None:
        replies = {
            "method-not-found": -32601,
            "invalid-params": -32602,
            "implementation-defined": -32000,
            "empty-result": None,
        }
        for flavor, code in replies.items():
            with self.subTest(flavor=flavor):
                run = await self.probe("legacy_peer.py", "--discover-error", flavor, allow_legacy=True)
                self.assertNegotiated(run, "legacy", LEGACY)
                reply = reply_to(run.records, "server/discover")
                self.assertEqual(reply.get("error", {}).get("code"), code)
                self.assertEqual(sent(run.records), ["server/discover", "initialize", "notifications/initialized"])

    async def test_silent_peer_times_out_then_falls_back_when_allowed(self) -> None:
        allowed = await self.probe("legacy_peer.py", "--discover-error", "silent", allow_legacy=True, probe_timeout=SILENT)
        self.assertNegotiated(allowed, "legacy", LEGACY)
        self.assertEqual(events(allowed.records, "probe-timeout"), [{"seconds": SILENT}])

        refused = await self.probe("legacy_peer.py", "--discover-error", "silent", probe_timeout=SILENT)
        self.assertIsInstance(refused.result, pc.DowngradeRefusedError)
        self.assertNotIn("initialize", sent(refused.records))

    async def test_dead_peer_fails_within_the_bound(self) -> None:
        for mode in ("silent", "garbage"):
            with self.subTest(mode=mode):
                bounds = {"probe_timeout": SILENT, "handshake_timeout": SILENT, "allow_legacy": True}
                if mode == "garbage":
                    with self.assertLogs("mcp.client.stdio", "ERROR"):
                        run = await self.probe("broken_peer.py", "--mode", mode, **bounds)
                    self.assertTrue(any("unparseable" in record for record in run.records))
                else:
                    run = await self.probe("broken_peer.py", "--mode", mode, **bounds)
                self.assertIsInstance(run.result, pc.PeerUnavailableError)
                self.assertLess(run.seconds, 2 * SILENT + 5)
                self.assertEqual(pc.prove_revision(run.records).era, "unproven")


class SilentDowngradeTests(PeerTestCase):
    async def test_client_requiring_modern_fails_loudly_on_old_peer(self) -> None:
        run = await self.probe("legacy_peer.py")
        self.assertIsInstance(run.result, pc.DowngradeRefusedError)
        self.assertEqual(sent(run.records), ["server/discover"])
        with self.assertRaises(pc.SilentDowngradeError):
            pc.require_modern(run.records)

    async def test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it(self) -> None:
        recorder = pc.TraceRecorder()
        transport = pc.stdio_transport(pc.peer_parameters("legacy_peer.py"), recorder, self.errlog)
        with self.assertRaises(Exception) as caught:
            async with Client(transport, mode=MODERN) as client:
                await client.call_tool("get_forecast", {"city": "Seattle"})
        error = caught.exception
        if isinstance(error, BaseExceptionGroup):
            self.assertIsNotNone(error.subgroup(ValidationError), error)
        else:
            self.assertIsInstance(error, ValidationError)
        # No probe went out, and the old server ran the call before the client noticed.
        self.assertEqual(sent(recorder.records), ["tools/call"])
        self.assertEqual(reply_to(recorder.records, "tools/call")["result"]["structuredContent"], FORECAST)
        with self.assertRaises(pc.SilentDowngradeError):
            pc.require_modern(recorder.records)


class PermissionTests(PeerTestCase):
    async def test_permission_error_on_the_probe_never_falls_back(self) -> None:
        run = await self.probe("auth_error_peer.py", "--guard-discover", allow_legacy=True)
        self.assertIsInstance(run.result, pc.PermissionDeniedError)
        self.assertEqual(reply_to(run.records, "server/discover")["error"]["code"], pc.PERMISSION_DENIED)
        self.assertNotIn("initialize", sent(run.records))

    async def test_permission_error_on_a_call_fails_without_downgrading(self) -> None:
        denied = await self.probe("auth_error_peer.py", allow_legacy=True, then=call_forecast)
        self.assertNegotiated(denied, "modern", MODERN)
        self.assertEqual(denied.outcome.status, "failed")
        self.assertIn(str(pc.PERMISSION_DENIED), denied.outcome.detail)
        self.assertNotIn("initialize", sent(denied.records))

        granted = await self.probe("auth_error_peer.py", env={"WEATHER_TOKEN": "let-me-in"}, then=call_forecast)
        self.assertEqual((granted.outcome.status, granted.outcome.structured), ("ok", FORECAST))

    async def test_http_401_and_403_never_trigger_downgrade(self) -> None:
        for status in (401, 403):
            with self.subTest(status=status):
                run = await self.http_probe(status, allow_legacy=True)
                self.assertIsInstance(run.result, pc.PermissionDeniedError)
                self.assertIn({"method": "server/discover", "status": status}, events(run.records, "http-status"))
                self.assertNotIn("initialize", sent(run.records))

    async def test_http_empty_400_falls_back_only_when_allowed(self) -> None:
        allowed = await self.http_probe(400, allow_legacy=True)
        self.assertNegotiated(allowed, "legacy", LEGACY)

        refused = await self.http_probe(400)
        self.assertIsInstance(refused.result, pc.DowngradeRefusedError)
        self.assertNotIn("initialize", sent(refused.records))

    async def test_sdk_auto_mode_downgrades_on_a_bare_401(self) -> None:
        """Why the lab's policy is stricter than `Client(mode="auto")` in mcp 2.3.0."""
        recorder = pc.TraceRecorder()
        with HttpPeer(401) as peer:
            async with Client(pc.RecordingTransport(streamable_http_client(peer.url), recorder), mode="auto") as client:
                version = client.session.protocol_version
        self.assertEqual(version, LEGACY)
        self.assertEqual(sent(recorder.records)[:2], ["server/discover", "initialize"])


class OutputSchemaTests(PeerTestCase):
    async def test_structured_content_matches_the_output_schema(self) -> None:
        run = await self.probe("modern_peer.py", then=call_forecast)
        self.assertEqual((run.outcome.status, run.outcome.structured), ("ok", FORECAST))
        schema = reply_to(run.records, "tools/list")["result"]["tools"][0]["outputSchema"]
        jsonschema.validate(run.outcome.structured, schema)

    async def test_structured_content_that_breaks_the_schema_is_rejected(self) -> None:
        peers = {
            "modern": (("auth_error_peer.py", "--bad-output"), {"env": {"WEATHER_TOKEN": "let-me-in"}}),
            "legacy": (("legacy_peer.py", "--bad-output"), {"allow_legacy": True}),
        }
        for era, (peer, options) in peers.items():
            with self.subTest(era=era):
                run = await self.probe(*peer, then=call_forecast, **options)
                self.assertEqual(run.result.era, era)
                self.assertEqual(run.outcome.status, "failed")
                self.assertIn("Invalid structured content", run.outcome.detail)
                schema = reply_to(run.records, "tools/list")["result"]["tools"][0]["outputSchema"]
                on_the_wire = reply_to(run.records, "tools/call")["result"]["structuredContent"]
                with self.assertRaises(jsonschema.ValidationError):
                    jsonschema.validate(on_the_wire, schema)


class UnsupportedTests(PeerTestCase):
    async def test_unsupported_feature_is_reported_not_failed(self) -> None:
        async def resources_and_alerts(session: ClientSession) -> tuple[pc.Outcome, pc.Outcome]:
            return await pc.try_resources(session), await pc.try_tool(session, "get_alerts", {"city": "Seattle"})

        run = await self.probe("legacy_peer.py", allow_legacy=True, then=resources_and_alerts)
        resources, alerts = run.outcome
        self.assertEqual((resources.status, alerts.status), ("unsupported", "unsupported"))
        self.assertNotIn("resources/list", sent(run.records))
        self.assertNotIn("tools/call", sent(run.records))


class TraceTests(PeerTestCase):
    def test_committed_traces_prove_old_and_new(self) -> None:
        before = pc.read_trace(pc.TRACES / "before-2025-11-25.jsonl")
        after = pc.read_trace(pc.TRACES / "after-2026-07-28.jsonl")
        fallback = pc.read_trace(pc.TRACES / "fallback-legacy-peer.jsonl")

        self.assertEqual(pc.prove_revision(before).era, "legacy")
        self.assertEqual(pc.prove_revision(before).version, LEGACY)
        self.assertEqual(sent(before)[:2], ["initialize", "notifications/initialized"])

        self.assertEqual(pc.require_modern(after).version, MODERN)
        self.assertEqual(sent(after)[0], "server/discover")
        self.assertNotIn("initialize", sent(after))

        self.assertEqual(pc.prove_revision(fallback).version, LEGACY)
        self.assertEqual(reply_to(fallback, "server/discover")["error"]["code"], -32601)

    async def test_fresh_captures_match_the_committed_traces(self) -> None:
        for name, capture in pc.CAPTURES.items():
            with self.subTest(trace=name):
                recorder = await capture(self.errlog)
                self.assertEqual(recorder.records, pc.read_trace(pc.TRACES / name))


class RegistrationTests(unittest.TestCase):
    def test_x_mcp_header_is_validated_at_registration(self) -> None:
        # MCPServer calls logging.basicConfig. Keep it from changing logging
        # for the tests that run after this one.
        root = logging.getLogger()
        handlers, level = root.handlers[:], root.level
        self.addCleanup(setattr, root, "level", level)
        self.addCleanup(setattr, root, "handlers", handlers)
        server = MCPServer("header-check", log_level="WARNING")
        with self.assertRaisesRegex(InvalidSignature, "x-mcp-header"):

            @server.tool()
            def by_number(region: Annotated[float, Field(json_schema_extra={"x-mcp-header": "Region"})]) -> str:
                return str(region)

        @server.tool()
        def by_name(region: Annotated[str, Field(json_schema_extra={"x-mcp-header": "Region"})]) -> str:
            return region


class RemoteObservationTests(PeerTestCase):
    async def test_observer_refuses_legacy_without_sending_initialize(self) -> None:
        with HttpPeer(400) as peer, patch.object(observe_learn, "ENDPOINT", peer.url):
            observation = await observe_learn.observe()
        self.assertEqual(observation["result"], "modern-required-refused")
        self.assertEqual(sent(observation["records"]), ["server/discover"])
        self.assertEqual(observation["proof"]["era"], "unproven")

    async def test_explicit_legacy_observer_lists_without_calling_tools(self) -> None:
        with HttpPeer(400) as peer, patch.object(observe_learn, "ENDPOINT", peer.url):
            observation = await observe_learn.observe(legacy_server=True)
        self.assertEqual(observation["result"], "observed")
        self.assertEqual(
            sent(observation["records"]), ["initialize", "notifications/initialized", "tools/list"]
        )
        self.assertEqual(observation["proof"]["version"], LEGACY)
        self.assertIn("get_forecast", observation["catalog_page"]["tool_names"])

    async def test_observer_does_not_report_auth_failure_as_legacy_support(self) -> None:
        for status in (401, 403):
            with self.subTest(status=status), HttpPeer(status) as peer:
                with patch.object(observe_learn, "ENDPOINT", peer.url):
                    with self.assertRaises(pc.PermissionDeniedError):
                        await observe_learn.observe()

    def test_cli_requires_live_opt_in_before_writing_or_connecting(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory) / "observation.json"
            run = subprocess.run(
                [sys.executable, str(Path(observe_learn.__file__)), "--output", str(output)],
                capture_output=True, text=True, timeout=20,
            )
            self.assertEqual(run.returncode, 2)
            self.assertIn("--live is required", run.stderr)
            self.assertFalse(output.exists())

    def test_dated_remote_traces_never_certify_modern_support_from_a_legacy_catalog(self) -> None:
        folder = pc.HERE.parent.parent / "remote-observations"
        for mode in ("modern-required", "explicit-legacy"):
            with self.subTest(mode=mode):
                observation = json.loads(
                    (folder / f"2026-12-05-learn-{mode}.json").read_text(encoding="utf-8")
                )
                self.assertEqual(observation["endpoint"], observe_learn.ENDPOINT)
                self.assertEqual(observation["mode"], mode)
                started = datetime.fromisoformat(observation["observed_at_utc"])
                completed = datetime.fromisoformat(observation["completed_at_utc"])
                self.assertIsNotNone(started.utcoffset())
                self.assertGreaterEqual(completed, started)
                records = observation["records"]
                allowed = {"server/discover"} if mode == "modern-required" else {
                    "initialize", "notifications/initialized", "tools/list"
                }
                self.assertEqual(set(sent(records)), allowed)
                with self.assertRaises(pc.SilentDowngradeError):
                    pc.require_modern(records)
                proof = pc.prove_revision(records)
                self.assertEqual(observation["proof"]["era"], proof.era)
                self.assertEqual(observation["proof"]["version"], proof.version)
                if mode == "modern-required":
                    self.assertEqual(reply_to(records, "server/discover")["error"]["code"], -32601)
                    self.assertEqual(observation["result"], "modern-required-refused")
                else:
                    self.assertEqual(proof.version, "2025-06-18")
                    self.assertIn("microsoft_docs_search", observation["catalog_page"]["tool_names"])


if __name__ == "__main__":
    unittest.main()
