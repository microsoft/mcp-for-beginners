"""A report server that returns MCP Tasks for long-running work.

The official `io.modelcontextprotocol/tasks` extension (MCP 2026-07-28) lets a
server answer `tools/call` with a durable task handle instead of a final
result. The Python SDK 2.3.0 has no built-in Tasks implementation, so this
module implements the extension's wire contract with the SDK's generic
extension hooks: `Extension.intercept_tool_call` and `MethodBinding`.
"""

from __future__ import annotations

import argparse
import json
import secrets
import sqlite3
import time
from collections.abc import Callable
from datetime import UTC, datetime
from pathlib import Path
from typing import Any, Literal

from mcp import MCPError, types
from mcp.server.context import CallNext, HandlerResult, ServerRequestContext
from mcp.server.mcpserver import (
    Extension,
    MCPServer,
    MethodBinding,
    authenticated_principal,
    require_client_extension,
)
from mcp.shared.inbound import MCP_NAME_HEADER, decode_header_value
from pydantic import BaseModel, ValidationError

SPEC = "2026-07-28"
TASKS_EXTENSION = "io.modelcontextprotocol/tasks"
REPORT_TOOL = "generate_report"
APPROVAL_KEY = "approval-1"

# Practice, not spec: these numbers are this lab's choices.
WORK_STEP_MS = 1_000
POLL_INTERVAL_MS = 250
INPUT_POLL_INTERVAL_MS = 1_000
TASK_TTL_MS = 15 * 60 * 1_000
LOCAL_PRINCIPAL = "local:stdio"

TERMINAL_STATUSES = frozenset({"completed", "failed", "cancelled"})
TASK_NOT_FOUND = "Failed to retrieve task: Task not found"
TASK_EXPIRED = "Failed to retrieve task: Task has expired"

Clock = Callable[[], int]


def wall_clock_ms() -> int:
    """Return the current Unix time in milliseconds."""
    return time.time_ns() // 1_000_000


def iso_timestamp(ms: int) -> str:
    """Format a millisecond timestamp as ISO 8601 in UTC."""
    moment = datetime.fromtimestamp(ms / 1_000, UTC)
    return moment.isoformat(timespec="milliseconds").replace("+00:00", "Z")


class ReportArguments(BaseModel):
    """Arguments accepted by the `generate_report` tool."""

    topic: str
    require_approval: bool = False
    simulate: Literal["success", "server_error"] = "success"


class TaskIdParams(types.RequestParams):
    """Params for `tasks/get` and `tasks/cancel` (wire name `taskId`)."""

    task_id: str


class UpdateTaskParams(TaskIdParams):
    """Params for `tasks/update` (wire names `taskId` and `inputResponses`)."""

    input_responses: types.InputResponses


def render_report(arguments: ReportArguments) -> types.CallToolResult:
    """Produce the final tool result, or raise the JSON-RPC error the tool would raise."""
    if arguments.simulate == "server_error":
        raise MCPError(types.INTERNAL_ERROR, "Report renderer is unavailable")
    return types.CallToolResult(
        content=[types.TextContent(type="text", text=f"Report on {arguments.topic}: 3 findings, 0 blockers.")]
    )


class TaskStore:
    """Durable task records in SQLite, so a handle outlives client and server restarts."""

    def __init__(self, path: str | Path = ":memory:") -> None:
        self._db = sqlite3.connect(str(path), check_same_thread=False)
        with self._db:
            self._db.execute(
                "CREATE TABLE IF NOT EXISTS tasks "
                "(task_id TEXT PRIMARY KEY, owner TEXT NOT NULL, record TEXT NOT NULL)"
            )

    def insert(self, task_id: str, owner: str, record: dict[str, Any]) -> None:
        """Commit a new task before anyone learns its ID."""
        with self._db:
            self._db.execute("INSERT INTO tasks VALUES (?, ?, ?)", (task_id, owner, json.dumps(record)))

    def load(self, task_id: str, owner: str) -> dict[str, Any] | None:
        """Return the record only when `owner` created it."""
        row = self._db.execute(
            "SELECT record FROM tasks WHERE task_id = ? AND owner = ?", (task_id, owner)
        ).fetchone()
        return None if row is None else json.loads(row[0])

    def save(self, task_id: str, record: dict[str, Any]) -> None:
        """Persist a changed record."""
        with self._db:
            self._db.execute("UPDATE tasks SET record = ? WHERE task_id = ?", (json.dumps(record), task_id))

    def delete(self, task_id: str) -> None:
        """Purge a record, for example after its TTL elapses."""
        with self._db:
            self._db.execute("DELETE FROM tasks WHERE task_id = ?", (task_id,))

    def count(self) -> int:
        """Return how many task records exist."""
        return self._db.execute("SELECT COUNT(*) FROM tasks").fetchone()[0]

    def close(self) -> None:
        """Close the database connection."""
        self._db.close()


def client_declared_tasks(ctx: ServerRequestContext[Any, Any]) -> bool:
    """Report whether THIS request declared the Tasks extension in its `_meta`."""
    capabilities = ctx.session.client_capabilities
    return bool(capabilities and capabilities.extensions and TASKS_EXTENSION in capabilities.extensions)


def principal_of(ctx: ServerRequestContext[Any, Any]) -> str:
    """Bind tasks to the authenticated caller; stdio has one local user."""
    return authenticated_principal(ctx) or LOCAL_PRINCIPAL


def check_routing_header(ctx: ServerRequestContext[Any, Any], task_id: str) -> None:
    """On Streamable HTTP, require `Mcp-Name` to equal `params.taskId`.

    The SDK checks `Mcp-Name` only for `tools/call`, `prompts/get`, and
    `resources/read`, so this server applies the core Server Validation rule
    to the routing header the Tasks extension defines for `tasks/*`.
    """
    headers = getattr(ctx.request, "headers", None)
    if headers is None:
        return  # stdio and in-process calls have no HTTP headers.
    if decode_header_value(headers.get(MCP_NAME_HEADER)) != task_id:
        raise MCPError(types.HEADER_MISMATCH, "Header mismatch: Mcp-Name must equal params.taskId")


def approval_request(topic: str) -> dict[str, Any]:
    """The elicitation the task surfaces while it waits for a human."""
    return {
        "method": "elicitation/create",
        "params": {
            "mode": "form",
            "message": f"Publish the report on {topic!r}?",
            "requestedSchema": {
                "type": "object",
                "properties": {"approved": {"type": "boolean", "title": "Approve publishing"}},
                "required": ["approved"],
            },
        },
    }


class TasksExtension(Extension):
    """Serve `io.modelcontextprotocol/tasks` for the long-running report tool."""

    identifier = TASKS_EXTENSION

    def __init__(self, store: TaskStore, clock: Clock = wall_clock_ms) -> None:
        self._store = store
        self._clock = clock

    def methods(self) -> tuple[MethodBinding, ...]:
        versions = frozenset({SPEC})
        return (
            MethodBinding("tasks/get", TaskIdParams, self._get, protocol_versions=versions),
            MethodBinding("tasks/update", UpdateTaskParams, self._update, protocol_versions=versions),
            MethodBinding("tasks/cancel", TaskIdParams, self._cancel, protocol_versions=versions),
        )

    async def intercept_tool_call(
        self,
        params: types.CallToolRequestParams,
        ctx: ServerRequestContext[Any, Any],
        call_next: CallNext,
    ) -> HandlerResult:
        if params.name != REPORT_TOOL:
            return await call_next(ctx)
        try:
            arguments = ReportArguments.model_validate(params.arguments or {})
        except ValidationError:
            # Let the SDK report invalid arguments the usual way.
            return await call_next(ctx)
        if not client_declared_tasks(ctx):
            if arguments.require_approval:
                # Mid-flight approval needs a task, so reject with -32021.
                require_client_extension(ctx, TASKS_EXTENSION)
            # Graceful degradation: run synchronously and return a core result.
            return await call_next(ctx)
        record = self._create(principal_of(ctx), arguments)
        return {"resultType": "task", **self._task_view(record)}

    def _create(self, owner: str, arguments: ReportArguments) -> dict[str, Any]:
        now = self._clock()
        record = {
            "taskId": secrets.token_urlsafe(32),
            "status": "working",
            "statusMessage": "Gathering sources.",
            "createdMs": now,
            "lastUpdatedMs": now,
            "ttlMs": TASK_TTL_MS,
            "phase": "gather",
            "stepStartedMs": now,
            "arguments": arguments.model_dump(),
            "cancelRequested": False,
            "answeredKeys": [],
        }
        # Committed before the CreateTaskResult is returned, so tasks/get resolves at once.
        self._store.insert(record["taskId"], owner, record)
        return record

    def _load(self, ctx: ServerRequestContext[Any, Any], task_id: str) -> dict[str, Any]:
        check_routing_header(ctx, task_id)
        require_client_extension(ctx, TASKS_EXTENSION)
        # Practice: another caller's task gets the same answer as a missing one.
        record = self._store.load(task_id, principal_of(ctx))
        if record is None:
            raise MCPError(types.INVALID_PARAMS, TASK_NOT_FOUND)
        now = self._clock()
        if record["ttlMs"] is not None and now >= record["createdMs"] + record["ttlMs"]:
            self._store.delete(task_id)
            raise MCPError(types.INVALID_PARAMS, TASK_EXPIRED)
        if self._advance(record, now):
            self._store.save(task_id, record)
        return record

    def _advance(self, record: dict[str, Any], now: int) -> bool:
        """Move the simulated worker forward to `now`, one step boundary at a time."""
        changed = False
        while record["status"] == "working" and now >= record["stepStartedMs"] + WORK_STEP_MS:
            boundary = record["stepStartedMs"] + WORK_STEP_MS
            arguments = ReportArguments.model_validate(record["arguments"])
            if record["cancelRequested"]:
                self._finish(record, boundary, "cancelled", "Cancelled at the client's request.")
            elif record["phase"] == "gather" and arguments.require_approval:
                record.update(
                    status="input_required",
                    phase="approval",
                    statusMessage="Waiting for approval to publish.",
                    lastUpdatedMs=boundary,
                )
            elif record["phase"] == "gather":
                record.update(
                    phase="render",
                    stepStartedMs=boundary,
                    statusMessage="Rendering the report.",
                    lastUpdatedMs=boundary,
                )
            else:
                self._complete(record, boundary, arguments)
            changed = True
        return changed

    def _complete(self, record: dict[str, Any], at: int, arguments: ReportArguments) -> None:
        try:
            result = render_report(arguments)
        except MCPError as error:
            record["error"] = error.error.model_dump(by_alias=True, mode="json", exclude_none=True)
            self._finish(record, at, "failed", f"Tool execution failed: {error.message}")
            return
        record["result"] = result.model_dump(by_alias=True, mode="json", exclude_none=True)
        self._finish(record, at, "completed", "Report ready.")

    @staticmethod
    def _finish(record: dict[str, Any], at: int, status: str, message: str) -> None:
        record.update(status=status, statusMessage=message, lastUpdatedMs=at, phase="done")

    @staticmethod
    def _task_view(record: dict[str, Any]) -> dict[str, Any]:
        """The `Task` fields shared by `CreateTaskResult` and `tasks/get`."""
        view: dict[str, Any] = {
            "taskId": record["taskId"],
            "status": record["status"],
            "statusMessage": record["statusMessage"],
            "createdAt": iso_timestamp(record["createdMs"]),
            "lastUpdatedAt": iso_timestamp(record["lastUpdatedMs"]),
            "ttlMs": record["ttlMs"],
        }
        if record["status"] == "working":
            view["pollIntervalMs"] = POLL_INTERVAL_MS
        elif record["status"] == "input_required":
            # Waiting on a person, so suggest slower polling.
            view["pollIntervalMs"] = INPUT_POLL_INTERVAL_MS
        return view

    def _detailed_view(self, record: dict[str, Any]) -> dict[str, Any]:
        view = self._task_view(record)
        if record["status"] == "input_required":
            view["inputRequests"] = {APPROVAL_KEY: approval_request(record["arguments"]["topic"])}
        elif record["status"] == "completed":
            view["result"] = record["result"]
        elif record["status"] == "failed":
            view["error"] = record["error"]
        return view

    async def _get(self, ctx: ServerRequestContext[Any, Any], params: TaskIdParams) -> dict[str, Any]:
        record = self._load(ctx, params.task_id)
        return {"resultType": "complete", **self._detailed_view(record)}

    async def _update(self, ctx: ServerRequestContext[Any, Any], params: UpdateTaskParams) -> dict[str, Any]:
        record = self._load(ctx, params.task_id)
        outstanding = record["status"] == "input_required" and APPROVAL_KEY not in record["answeredKeys"]
        response = params.input_responses.get(APPROVAL_KEY)
        # Keys that aren't outstanding (unknown or already answered) are ignored.
        if outstanding and response is not None:
            now = self._clock()
            record["answeredKeys"].append(APPROVAL_KEY)
            approved = (
                isinstance(response, types.ElicitResult)
                and response.action == "accept"
                and (response.content or {}).get("approved") is True
            )
            if approved:
                record.update(
                    status="working",
                    phase="render",
                    stepStartedMs=now,
                    statusMessage="Approved. Rendering the report.",
                    lastUpdatedMs=now,
                )
            else:
                # A declined approval is a tool-level outcome, so the task completes with isError.
                declined = types.CallToolResult(
                    content=[types.TextContent(type="text", text="Publishing was not approved.")],
                    is_error=True,
                )
                record["result"] = declined.model_dump(by_alias=True, mode="json", exclude_none=True)
                self._finish(record, now, "completed", "Publishing was not approved.")
            self._store.save(params.task_id, record)
        return {"resultType": "complete"}

    async def _cancel(self, ctx: ServerRequestContext[Any, Any], params: TaskIdParams) -> dict[str, Any]:
        record = self._load(ctx, params.task_id)
        if record["status"] not in TERMINAL_STATUSES:
            record["cancelRequested"] = True
            if record["status"] == "input_required":
                # Nothing is running while we wait for a person, so stop now.
                self._finish(record, self._clock(), "cancelled", "Cancelled while waiting for approval.")
            # A working task stops at its next step boundary.
            self._store.save(params.task_id, record)
        return {"resultType": "complete"}


def build_server(store: TaskStore, *, clock: Clock = wall_clock_ms, **options: Any) -> MCPServer:
    """Create the report server. `options` pass through to `MCPServer` (for example, auth)."""
    server = MCPServer("report-tasks", version="1.0.0", extensions=[TasksExtension(store, clock)], **options)

    @server.tool(name=REPORT_TOOL)
    def generate_report(
        topic: str,
        require_approval: bool = False,
        simulate: Literal["success", "server_error"] = "success",
    ) -> types.CallToolResult:
        """Write a short report. Clients that opt in to Tasks get a task handle instead."""
        arguments = ReportArguments(topic=topic, require_approval=require_approval, simulate=simulate)
        return render_report(arguments)

    @server.tool()
    def word_count(text: str) -> int:
        """Count words. Always fast, so it never returns a task."""
        return len(text.split())

    return server


def main() -> None:
    """Serve over stdio. Pass --db to keep tasks across server restarts."""
    parser = argparse.ArgumentParser(description="Serve the Tasks lab report server over stdio.")
    parser.add_argument("--db", default=":memory:", help="SQLite file that stores tasks")
    store = TaskStore(parser.parse_args().db)
    try:
        build_server(store).run()
    finally:
        store.close()


if __name__ == "__main__":
    main()
