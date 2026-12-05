"""Tests for the MCP Tasks lab (io.modelcontextprotocol/tasks, MCP 2026-07-28).

Most tests run the real Streamable HTTP app in memory (see `wire_trace.py`)
with two demo callers, Alice and Bob. A fake clock drives the simulated worker
and the poll loop, so nothing sleeps and every run is deterministic.
"""

from __future__ import annotations

import asyncio
import copy
import functools
import json
import shutil
import subprocess
import sys
import unittest
import uuid
from collections.abc import Awaitable, Callable
from contextlib import AsyncExitStack
from pathlib import Path
from typing import Any

import httpx2
from mcp import Client, MCPError, types
from mcp.server.mcpserver import Extension

from client import (
    AckResult,
    CreateTaskResult,
    TaskCancelledError,
    TaskClient,
    TasksClientExtension,
    approve,
    final_result,
    load_handle,
    next_poll_delay_ms,
    save_handle,
)
from server import (
    APPROVAL_KEY,
    REPORT_TOOL,
    SPEC,
    TASK_EXPIRED,
    TASK_NOT_FOUND,
    TASK_TTL_MS,
    TASKS_EXTENSION,
    TaskStore,
)
from wire_trace import (
    BASE_URL,
    PROTOCOL_VERSION_KEY,
    FakeClock,
    capture,
    check_trace,
    connect,
    load_fixture,
    serve,
)

HERE = Path(__file__).resolve().parent
ALICE, BOB = "alice-token", "bob-token"
REPORT_ARGS = {"topic": "quarterly incidents"}
APPROVAL_ARGS = {"topic": "quarterly incidents", "require_approval": True}
REPORT_TEXT = "Report on quarterly incidents: 3 findings, 0 blockers."
REQUIRED_TASKS = {"requiredCapabilities": {"extensions": {TASKS_EXTENSION: {}}}}


def no_jitter() -> float:
    return 0.0


def accept(approved: bool = True) -> types.ElicitResult:
    return types.ElicitResult(action="accept", content={"approved": approved})


def in_lab(test: Callable[[Any], Awaitable[None]]) -> Callable[[Any], Awaitable[None]]:
    """Run a test inside one server lifetime.

    anyio cancel scopes must close in the task that opened them, and
    `IsolatedAsyncioTestCase` runs setup, test, and cleanup as separate tasks,
    so the server and clients are opened and closed inside the test itself.
    """

    @functools.wraps(test)
    async def run(self: TasksLabTestCase) -> None:
        async with AsyncExitStack() as stack:
            self.clock = FakeClock()
            self.store = TaskStore()
            stack.callback(self.store.close)
            self.app = await stack.enter_async_context(serve(self.store, self.clock))
            self._stack = stack
            await test(self)

    return run


class LabAsyncTestCase(unittest.IsolatedAsyncioTestCase):
    async def asyncSetUp(self) -> None:
        # IsolatedAsyncioTestCase runs asyncio in debug mode, which logs any step
        # slower than 100 ms. Cold imports in the HTTP stack can cross that, and
        # it isn't a test signal, so only report steps slower than 5 seconds.
        asyncio.get_running_loop().slow_callback_duration = 5.0


class TasksLabTestCase(LabAsyncTestCase):
    """Base for tests that run against one in-memory HTTP server and task store."""

    clock: FakeClock
    store: TaskStore
    app: Any
    _stack: AsyncExitStack

    async def connect_as(self, token: str, *, opted_in: bool = True, log: list[dict[str, Any]] | None = None) -> Client:
        extensions = [TasksClientExtension(sleep=self.clock.sleep, answer=approve, rand=no_jitter)] if opted_in else []
        return await self._stack.enter_async_context(connect(self.app, token=token, extensions=extensions, log=log))

    async def start_task(self, client: Client, arguments: dict[str, Any]) -> CreateTaskResult:
        handle = await client.session.call_tool(REPORT_TOOL, arguments, allow_claimed=True)
        self.assertIsInstance(handle, CreateTaskResult)
        return handle

    def tasks(self, client: Client) -> TaskClient:
        return TaskClient(client.session, sleep=self.clock.sleep, answer=approve, rand=no_jitter)

    def assert_mcp_error(self, error: BaseException, code: int, message: str) -> None:
        self.assertIsInstance(error, MCPError)
        self.assertEqual((error.code, error.message), (code, message))


class NegotiationTests(TasksLabTestCase):
    """SEP-2133 extension negotiation applied to Tasks."""

    @in_lab
    async def test_without_opt_in_same_call_returns_complete_result_and_creates_no_task(self) -> None:
        plain = await self.connect_as(ALICE, opted_in=False)
        result = await plain.call_tool(REPORT_TOOL, REPORT_ARGS)
        self.assertEqual(result.result_type, "complete")
        self.assertEqual(result.content[0].text, REPORT_TEXT)
        self.assertEqual(self.store.count(), 0, "Tasks must stay unused without opt-in")

        opted_in = await self.connect_as(ALICE)
        handle = await self.start_task(opted_in, REPORT_ARGS)
        self.assertEqual(handle.result_type, "task")
        self.assertEqual(self.store.count(), 1)

    @in_lab
    async def test_tasks_methods_without_negotiation_are_rejected_with_32021(self) -> None:
        opted_in = await self.connect_as(ALICE)
        handle = await self.start_task(opted_in, REPORT_ARGS)
        # Same caller, but this connection doesn't declare the extension.
        plain = self.tasks(await self.connect_as(ALICE, opted_in=False))
        attempts = {
            "tasks/get": lambda: plain.get(handle.task_id),
            "tasks/update": lambda: plain.update(handle.task_id, {APPROVAL_KEY: accept()}),
            "tasks/cancel": lambda: plain.cancel(handle.task_id),
        }
        for method, attempt in attempts.items():
            with self.subTest(method=method):
                with self.assertRaises(MCPError) as caught:
                    await attempt()
                self.assertEqual(caught.exception.code, types.MISSING_REQUIRED_CLIENT_CAPABILITY)
                self.assertEqual(caught.exception.data, REQUIRED_TASKS)

        self.clock.advance(2_000)
        state = await self.tasks(opted_in).get(handle.task_id)
        self.assertEqual(state.status, "completed", "the rejected cancel had no effect")

    @in_lab
    async def test_call_that_needs_a_task_is_rejected_with_32021_without_opt_in(self) -> None:
        plain = await self.connect_as(ALICE, opted_in=False)
        with self.assertRaises(MCPError) as caught:
            await plain.call_tool(REPORT_TOOL, APPROVAL_ARGS)
        self.assertEqual(caught.exception.code, types.MISSING_REQUIRED_CLIENT_CAPABILITY)
        self.assertEqual(caught.exception.data, REQUIRED_TASKS)
        self.assertEqual(self.store.count(), 0)

    @in_lab
    async def test_server_advertises_tasks_and_identifiers_need_a_vendor_prefix(self) -> None:
        plain = await self.connect_as(ALICE, opted_in=False)
        self.assertEqual(plain.protocol_version, SPEC)
        self.assertIn(TASKS_EXTENSION, plain.server_capabilities.extensions or {})
        with self.assertRaises(TypeError):
            # The SDK checks the identifier when the subclass is defined.
            class Unprefixed(Extension):
                identifier = "tasks"


class ResultShapeTests(TasksLabTestCase):
    """The same server answers immediately or with a task."""

    @in_lab
    async def test_opted_in_client_gets_immediate_result_for_fast_tool_and_task_for_long_tool(self) -> None:
        client = await self.connect_as(ALICE)
        quick = await client.session.call_tool("word_count", {"text": "one two three"}, allow_claimed=True)
        self.assertIsInstance(quick, types.CallToolResult)
        self.assertEqual(quick.result_type, "complete")
        self.assertEqual(self.store.count(), 0)

        handle = await self.start_task(client, REPORT_ARGS)
        self.assertEqual((handle.result_type, handle.status, handle.poll_interval_ms), ("task", "working", 250))
        self.assertEqual(self.store.count(), 1)

        # Negative: invalid arguments never become a task.
        invalid = await client.session.call_tool(REPORT_TOOL, {"require_approval": True}, allow_claimed=True)
        self.assertIsInstance(invalid, types.CallToolResult)
        self.assertTrue(invalid.is_error)
        self.assertEqual(self.store.count(), 1)

    @in_lab
    async def test_call_tool_resolves_a_task_transparently(self) -> None:
        client = await self.connect_as(ALICE)
        result = await client.call_tool(REPORT_TOOL, APPROVAL_ARGS)
        self.assertIsInstance(result, types.CallToolResult)
        self.assertEqual(result.content[0].text, REPORT_TEXT)
        self.assertEqual(self.store.count(), 1, "the result came through a task")


class RestartTests(LabAsyncTestCase):
    """A persisted handle outlives the client and the server instance."""

    async def test_task_survives_client_and_server_restart(self) -> None:
        state_dir = HERE / f".test-state-{uuid.uuid4().hex}"
        state_dir.mkdir()
        self.addCleanup(shutil.rmtree, state_dir, True)
        db, handle_file = state_dir / "tasks.db", state_dir / "handle.json"
        clock = FakeClock()
        extension = [TasksClientExtension()]

        first_store = TaskStore(db)
        try:
            async with serve(first_store, clock) as app, connect(app, token=ALICE, extensions=extension) as client:
                handle = await client.session.call_tool(REPORT_TOOL, APPROVAL_ARGS, allow_claimed=True)
                save_handle(handle_file, handle)
        finally:
            first_store.close()
        saved_fields = json.loads(handle_file.read_text(encoding="utf-8"))
        self.assertEqual(saved_fields["resultType"], "task")
        self.assertNotIn("owner", saved_fields)

        clock.advance(5_000)  # Time passes while no client is connected.
        second_store = TaskStore(db)
        try:
            async with serve(second_store, clock) as app, connect(app, token=ALICE, extensions=extension) as client:
                tasks = TaskClient(client.session, sleep=clock.sleep, answer=approve, rand=no_jitter)
                state = await tasks.wait(load_handle(handle_file))
        finally:
            second_store.close()
        self.assertEqual(state.status, "completed")
        self.assertEqual(final_result(state).content[0].text, REPORT_TEXT)

        # Negative: a server without the persisted record can't resume the handle.
        empty_store = TaskStore(state_dir / "empty.db")
        try:
            async with serve(empty_store, clock) as app, connect(app, token=ALICE, extensions=extension) as client:
                with self.assertRaises(MCPError) as caught:
                    await TaskClient(client.session).get(load_handle(handle_file).task_id)
        finally:
            empty_store.close()
        self.assertEqual((caught.exception.code, caught.exception.message), (types.INVALID_PARAMS, TASK_NOT_FOUND))


class PollingTests(TasksLabTestCase):
    @in_lab
    async def test_poll_loop_honours_suggested_interval_and_sends_task_id_in_mcp_name(self) -> None:
        log: list[dict[str, Any]] = []
        client = await self.connect_as(ALICE, log=log)
        handle = await self.start_task(client, APPROVAL_ARGS)
        state = await self.tasks(client).wait(handle)

        self.assertEqual(state.status, "completed")
        # 250 ms while working, then the server raises it to 1000 ms while waiting for input.
        self.assertEqual(self.clock.slept, [0.25, 0.25, 0.25, 0.25, 1.0])
        task_requests = [e["request"] for e in log if e["request"]["body"]["method"].startswith("tasks/")]
        self.assertEqual(len(task_requests), 6)
        for request in task_requests:
            self.assertEqual(request["headers"]["mcp-name"], handle.task_id)

    def test_poll_delay_adds_bounded_jitter_and_backs_off_without_a_suggestion(self) -> None:
        for rand in (0.0, 0.5, 0.999999):
            delay = next_poll_delay_ms(250, 0, lambda: rand)
            self.assertGreaterEqual(delay, 250, "jitter must never poll sooner than the server asked")
            self.assertLess(delay, 275, "jitter stays under 10%")
        backoff = [next_poll_delay_ms(None, misses, no_jitter) for misses in range(7)]
        self.assertEqual(backoff, [1_000, 2_000, 4_000, 8_000, 16_000, 30_000, 30_000])

    @in_lab
    async def test_tasks_request_with_wrong_mcp_name_is_rejected_with_32020(self) -> None:
        handle = await self.start_task(await self.connect_as(ALICE), REPORT_ARGS)
        meta = {
            PROTOCOL_VERSION_KEY: SPEC,
            "io.modelcontextprotocol/clientInfo": {"name": "raw-http", "version": "1.0.0"},
            "io.modelcontextprotocol/clientCapabilities": {"extensions": {TASKS_EXTENSION: {}}},
        }
        body = {"jsonrpc": "2.0", "id": 1, "method": "tasks/get", "params": {"taskId": handle.task_id, "_meta": meta}}
        headers = {
            "Authorization": f"Bearer {ALICE}",
            "Accept": "application/json, text/event-stream",
            "MCP-Protocol-Version": SPEC,
            "Mcp-Method": "tasks/get",
        }
        transport = httpx2.ASGITransport(app=self.app)
        async with httpx2.AsyncClient(transport=transport, base_url=BASE_URL, headers=headers) as http:
            wrong = await http.post("/mcp", json=body, headers={"Mcp-Name": "some-other-task"})
            missing = await http.post("/mcp", json=body)
            right = await http.post("/mcp", json=body, headers={"Mcp-Name": handle.task_id})

        for response in (wrong, missing):
            self.assertEqual(response.status_code, 400)
            self.assertEqual(response.json()["error"]["code"], types.HEADER_MISMATCH)
        self.assertEqual(right.status_code, 200)
        self.assertEqual(right.json()["result"]["status"], "working")


class InputTests(TasksLabTestCase):
    @in_lab
    async def test_tasks_update_supplies_requested_input_and_task_resumes(self) -> None:
        client = await self.connect_as(ALICE)
        tasks = self.tasks(client)
        handle = await self.start_task(client, APPROVAL_ARGS)
        self.clock.advance(1_000)

        state = await tasks.get(handle.task_id)
        self.assertEqual((state.status, state.poll_interval_ms), ("input_required", 1_000))
        self.assertEqual(state.input_requests[APPROVAL_KEY].method, "elicitation/create")

        # Negative: a key the task didn't ask for is acknowledged but ignored.
        self.assertIsInstance(await tasks.update(handle.task_id, {"not-requested": accept()}), AckResult)
        self.assertEqual((await tasks.get(handle.task_id)).status, "input_required")

        await tasks.update(handle.task_id, {APPROVAL_KEY: accept()})
        state = await tasks.get(handle.task_id)
        self.assertEqual((state.status, state.input_requests), ("working", None))

        # Keys are unique for the task's lifetime, so a second answer is ignored.
        await tasks.update(handle.task_id, {APPROVAL_KEY: accept(approved=False)})
        self.clock.advance(1_000)
        state = await tasks.get(handle.task_id)
        self.assertEqual(state.status, "completed")
        self.assertEqual(final_result(state).content[0].text, REPORT_TEXT)

    @in_lab
    async def test_declined_input_completes_with_tool_error_not_failed(self) -> None:
        client = await self.connect_as(ALICE)
        tasks = self.tasks(client)
        handle = await self.start_task(client, APPROVAL_ARGS)
        self.clock.advance(1_000)
        await tasks.update(handle.task_id, {APPROVAL_KEY: accept(approved=False)})

        state = await tasks.get(handle.task_id)
        self.assertEqual(state.status, "completed")
        self.assertIsNone(state.error)
        result = final_result(state)
        self.assertTrue(result.is_error)
        self.assertEqual(result.content[0].text, "Publishing was not approved.")


class TerminalStateTests(TasksLabTestCase):
    @in_lab
    async def test_completed_task_carries_the_tool_result(self) -> None:
        client = await self.connect_as(ALICE)
        tasks = self.tasks(client)
        handle = await self.start_task(client, REPORT_ARGS)

        self.clock.advance(1_000)
        state = await tasks.get(handle.task_id)
        self.assertEqual((state.status, state.result), ("working", None))
        with self.assertRaises(ValueError):
            final_result(state)

        self.clock.advance(1_000)
        state = await tasks.get(handle.task_id)
        self.assertEqual((state.status, state.poll_interval_ms), ("completed", None))
        self.assertEqual(final_result(state).content[0].text, REPORT_TEXT)

    @in_lab
    async def test_failed_task_carries_the_json_rpc_error(self) -> None:
        client = await self.connect_as(ALICE)
        handle = await self.start_task(client, {"topic": "outage", "simulate": "server_error"})
        self.clock.advance(2_000)

        state = await self.tasks(client).get(handle.task_id)
        self.assertEqual(state.status, "failed")
        self.assertIsNone(state.result)
        self.assertEqual(state.error.code, types.INTERNAL_ERROR)
        self.assertEqual(state.status_message, "Tool execution failed: Report renderer is unavailable")
        with self.assertRaises(MCPError) as caught:
            final_result(state)
        self.assert_mcp_error(caught.exception, types.INTERNAL_ERROR, "Report renderer is unavailable")


class CancellationTests(TasksLabTestCase):
    @in_lab
    async def test_cancel_is_intent_and_task_stops_at_next_step(self) -> None:
        client = await self.connect_as(ALICE)
        tasks = self.tasks(client)
        handle = await self.start_task(client, REPORT_ARGS)

        self.assertIsInstance(await tasks.cancel(handle.task_id), AckResult)
        state = await tasks.get(handle.task_id)
        self.assertEqual(state.status, "working", "the ack confirms the request, not the outcome")

        self.clock.advance(1_000)
        state = await tasks.get(handle.task_id)
        self.assertEqual(state.status, "cancelled")
        with self.assertRaises(TaskCancelledError):
            final_result(state)

    @in_lab
    async def test_cancel_after_completion_keeps_completed_and_waiting_task_cancels_at_once(self) -> None:
        client = await self.connect_as(ALICE)
        tasks = self.tasks(client)
        finished = await self.start_task(client, REPORT_ARGS)
        waiting = await self.start_task(client, APPROVAL_ARGS)
        self.clock.advance(2_000)

        await tasks.cancel(finished.task_id)
        self.assertEqual((await tasks.get(finished.task_id)).status, "completed")

        self.assertEqual((await tasks.get(waiting.task_id)).status, "input_required")
        await tasks.cancel(waiting.task_id)
        self.assertEqual((await tasks.get(waiting.task_id)).status, "cancelled")


class AccessTests(TasksLabTestCase):
    @in_lab
    async def test_different_principal_is_denied_the_handle(self) -> None:
        alice = await self.connect_as(ALICE)
        handle = await self.start_task(alice, REPORT_ARGS)
        bob = self.tasks(await self.connect_as(BOB))
        attempts = {
            "tasks/get": lambda: bob.get(handle.task_id),
            "tasks/update": lambda: bob.update(handle.task_id, {APPROVAL_KEY: accept()}),
            "tasks/cancel": lambda: bob.cancel(handle.task_id),
        }
        for method, attempt in attempts.items():
            with self.subTest(method=method):
                with self.assertRaises(MCPError) as caught:
                    await attempt()
                # The same error as a missing task, so Bob can't learn the task exists.
                self.assert_mcp_error(caught.exception, types.INVALID_PARAMS, TASK_NOT_FOUND)

        self.clock.advance(2_000)
        state = await self.tasks(alice).get(handle.task_id)
        self.assertEqual(state.status, "completed", "Bob's cancel attempt had no effect")

    @in_lab
    async def test_unknown_and_expired_task_ids_are_invalid_params(self) -> None:
        tasks = self.tasks(await self.connect_as(ALICE))
        with self.assertRaises(MCPError) as caught:
            await tasks.get("no-such-task")
        self.assert_mcp_error(caught.exception, types.INVALID_PARAMS, TASK_NOT_FOUND)

        handle = await self.start_task(await self.connect_as(ALICE), REPORT_ARGS)
        self.clock.advance(TASK_TTL_MS)
        with self.assertRaises(MCPError) as caught:
            await tasks.get(handle.task_id)
        self.assert_mcp_error(caught.exception, types.INVALID_PARAMS, TASK_EXPIRED)
        with self.assertRaises(MCPError) as caught:
            await tasks.get(handle.task_id)
        self.assert_mcp_error(caught.exception, types.INVALID_PARAMS, TASK_NOT_FOUND)
        self.assertEqual(self.store.count(), 0)


class WireTraceTests(LabAsyncTestCase):
    """The committed fixture proves which protocol revision ran."""

    def test_committed_trace_proves_a_2026_07_28_tasks_run(self) -> None:
        trace = load_fixture()
        self.assertEqual(trace["protocolVersion"], SPEC)
        self.assertEqual(check_trace(trace["exchanges"]), [])
        methods = [exchange["request"]["body"]["method"] for exchange in trace["exchanges"]]
        self.assertEqual(methods[:2], ["server/discover", "tools/call"])
        self.assertIn("tasks/update", methods)

        downgraded = copy.deepcopy(trace["exchanges"])
        downgraded[1]["request"]["body"]["params"]["_meta"][PROTOCOL_VERSION_KEY] = "2025-11-25"
        self.assertTrue(any("'2025-11-25'" in problem for problem in check_trace(downgraded)))

        unrouted = copy.deepcopy(trace["exchanges"])
        del unrouted[2]["request"]["headers"]["mcp-name"]
        self.assertTrue(any("Mcp-Name" in problem for problem in check_trace(unrouted)))

    async def test_fresh_capture_matches_the_committed_trace(self) -> None:
        self.assertEqual(await capture(), load_fixture())


class DocumentedClientTests(unittest.TestCase):
    def test_documented_client_resumes_in_new_processes(self) -> None:
        state_dir = HERE / f".test-state-{uuid.uuid4().hex}"
        self.addCleanup(shutil.rmtree, state_dir, True)
        completed = subprocess.run(
            [sys.executable, "-W", "error", "client.py", "--state-dir", str(state_dir)],
            cwd=HERE,
            capture_output=True,
            text=True,
            timeout=120,
            check=False,
        )
        self.assertEqual(completed.returncode, 0, completed.stderr)
        report = json.loads(completed.stdout[completed.stdout.index("{") :])
        self.assertEqual(report["protocolVersion"], SPEC)
        self.assertEqual(report["withoutExtension"]["resultType"], "complete")
        self.assertEqual(report["approvalWithoutExtension"]["code"], types.MISSING_REQUIRED_CLIENT_CAPABILITY)
        self.assertEqual(report["handle"], {"resultType": "task", "status": "working"})
        self.assertEqual(report["resumed"], {"status": "completed", "text": REPORT_TEXT})
        self.assertFalse(state_dir.exists(), "the client removes its state directory")


if __name__ == "__main__":
    unittest.main()
