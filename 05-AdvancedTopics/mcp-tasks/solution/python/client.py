"""A client that opts in to MCP Tasks, persists the handle, and resumes after a restart.

The Python SDK 2.3.0 ships only the 2025-11-25 experimental task types, so the
2026-07-28 `io.modelcontextprotocol/tasks` models and requests are defined here.
The SDK's `ClientExtension` and `ResultClaim` hooks carry them on the wire.
"""

from __future__ import annotations

import argparse
import asyncio
import json
import random
import shutil
import sys
from collections.abc import Awaitable, Callable
from pathlib import Path
from typing import Any, Literal

from mcp import Client, MCPError, StdioServerParameters, types
from mcp.client import ClaimContext, ClientExtension, ClientSession, ResultClaim

TASKS_EXTENSION = "io.modelcontextprotocol/tasks"
SPEC = "2026-07-28"
# Practice, not spec: backoff when the server suggests no interval, plus jitter.
FALLBACK_POLL_MS = 1_000
MAX_POLL_MS = 30_000
JITTER_RATIO = 0.1
TERMINAL_STATUSES = frozenset({"completed", "failed", "cancelled"})
HERE = Path(__file__).resolve().parent

TaskStatus = Literal["working", "input_required", "completed", "cancelled", "failed"]
Sleep = Callable[[float], Awaitable[None]]
Answer = Callable[[str, dict[str, Any]], Awaitable[types.ElicitResult]]
Random = Callable[[], float]


def next_poll_delay_ms(suggested_ms: int | None, misses: int, rand: Random = random.random) -> int:
    """Choose the wait before the next `tasks/get`.

    Practice, not spec: use the server's `pollIntervalMs` when it sends one
    (the spec says clients SHOULD respect it). Without one, back off
    exponentially from 1 second up to 30 seconds. Then add up to 10% random
    jitter so many clients that restart together don't poll in lockstep.
    Jitter only ever adds time, so the client never polls sooner than asked.
    """
    if suggested_ms is not None:
        base = suggested_ms
    else:
        base = min(FALLBACK_POLL_MS * 2**misses, MAX_POLL_MS)
    return base + int(base * JITTER_RATIO * rand())


class Task(types.Result):
    """The extension's `Task` fields (wire names are camelCase, for example `pollIntervalMs`)."""

    task_id: str
    status: TaskStatus
    status_message: str | None = None
    created_at: str
    last_updated_at: str
    ttl_ms: int | None
    poll_interval_ms: int | None = None


class CreateTaskResult(Task):
    """A task handle returned in place of a `CallToolResult`."""

    result_type: Literal["task"] = "task"


class GetTaskResult(Task):
    """A `tasks/get` result: the `DetailedTask` variant for the current status."""

    result_type: Literal["complete"] = "complete"
    input_requests: types.InputRequests | None = None
    result: dict[str, Any] | None = None
    error: types.ErrorData | None = None


class AckResult(types.Result):
    """The empty acknowledgement for `tasks/update` and `tasks/cancel`."""

    result_type: Literal["complete"] = "complete"


class TaskIdParams(types.RequestParams):
    task_id: str


class UpdateTaskParams(TaskIdParams):
    input_responses: types.InputResponses


class GetTaskRequest(types.Request[TaskIdParams, Literal["tasks/get"]]):
    method: Literal["tasks/get"] = "tasks/get"
    params: TaskIdParams
    # The SDK copies params.taskId into the Mcp-Name header for Streamable HTTP.
    name_param = "taskId"


class UpdateTaskRequest(types.Request[UpdateTaskParams, Literal["tasks/update"]]):
    method: Literal["tasks/update"] = "tasks/update"
    params: UpdateTaskParams
    name_param = "taskId"


class CancelTaskRequest(types.Request[TaskIdParams, Literal["tasks/cancel"]]):
    method: Literal["tasks/cancel"] = "tasks/cancel"
    params: TaskIdParams
    name_param = "taskId"


class TaskCancelledError(RuntimeError):
    """The task reached the `cancelled` terminal state."""


async def decline_all(key: str, request: dict[str, Any]) -> types.ElicitResult:
    """Default answer policy: refuse anything the host hasn't reviewed."""
    return types.ElicitResult(action="decline")


async def approve(key: str, request: dict[str, Any]) -> types.ElicitResult:
    """Stand-in for a person who reviews the prompt and approves it."""
    return types.ElicitResult(action="accept", content={"approved": True})


async def approve_and_show(key: str, request: dict[str, Any]) -> types.ElicitResult:
    """Approve, and print the prompt so you can see the input request arrive."""
    print(f"  input requested ({key}): {request['params']['message']} -> approve", flush=True)
    return await approve(key, request)


class TaskClient:
    """Poll, answer, and cancel tasks with nothing but a session and a task ID."""

    def __init__(
        self,
        session: ClientSession,
        *,
        sleep: Sleep = asyncio.sleep,
        answer: Answer = decline_all,
        rand: Random = random.random,
    ) -> None:
        self._session = session
        self._sleep = sleep
        self._answer = answer
        self._rand = rand

    async def get(self, task_id: str) -> GetTaskResult:
        return await self._session.send_request(GetTaskRequest(params=TaskIdParams(task_id=task_id)), GetTaskResult)

    async def update(self, task_id: str, responses: types.InputResponses) -> AckResult:
        request = UpdateTaskRequest(params=UpdateTaskParams(task_id=task_id, input_responses=responses))
        return await self._session.send_request(request, AckResult)

    async def cancel(self, task_id: str) -> AckResult:
        return await self._session.send_request(CancelTaskRequest(params=TaskIdParams(task_id=task_id)), AckResult)

    async def wait(self, handle: Task) -> GetTaskResult:
        """Poll until the task is terminal, answering each input request once."""
        answered: set[str] = set()
        interval = handle.poll_interval_ms
        misses = 0
        while True:
            await self._sleep(next_poll_delay_ms(interval, misses, self._rand) / 1_000)
            misses = 0 if interval is not None else misses + 1
            state = await self.get(handle.task_id)
            if state.status in TERMINAL_STATUSES:
                return state
            interval = state.poll_interval_ms
            if state.status == "input_required" and state.input_requests:
                responses: types.InputResponses = {}
                for key, request in state.input_requests.items():
                    # Keys are unique for the task's lifetime, so answer each one once.
                    if key not in answered:
                        payload = request.model_dump(by_alias=True, mode="json", exclude_none=True)
                        responses[key] = await self._answer(key, payload)
                        answered.add(key)
                if responses:
                    await self.update(handle.task_id, responses)


def final_result(state: GetTaskResult) -> types.CallToolResult:
    """Turn a terminal task into what `tools/call` would have returned."""
    if state.status == "completed" and state.result is not None:
        return types.CallToolResult.model_validate(state.result, by_name=False)
    if state.status == "failed" and state.error is not None:
        raise MCPError.from_error_data(state.error)
    if state.status == "cancelled":
        raise TaskCancelledError(state.status_message or "Task was cancelled")
    raise ValueError(f"Task {state.task_id} isn't terminal: {state.status}")


class TasksClientExtension(ClientExtension):
    """Declare Tasks support so `Client.call_tool` resolves task handles transparently."""

    identifier = TASKS_EXTENSION

    def __init__(self, *, sleep: Sleep = asyncio.sleep, answer: Answer = decline_all, rand: Random = random.random) -> None:
        self._sleep = sleep
        self._answer = answer
        self._rand = rand

    def claims(self) -> tuple[ResultClaim[CreateTaskResult], ...]:
        return (ResultClaim(result_type="task", model=CreateTaskResult, resolve=self._resolve),)

    async def _resolve(self, handle: CreateTaskResult, ctx: ClaimContext) -> types.CallToolResult:
        tasks = TaskClient(ctx.session, sleep=self._sleep, answer=self._answer, rand=self._rand)
        return final_result(await tasks.wait(handle))


def save_handle(path: Path, handle: Task) -> None:
    """Persist only what's needed to resume: the handle's wire fields."""
    path.write_text(handle.model_dump_json(by_alias=True, exclude_none=True), encoding="utf-8")


def load_handle(path: Path) -> CreateTaskResult:
    return CreateTaskResult.model_validate_json(path.read_text(encoding="utf-8"), by_name=False)


def server_params(db: Path) -> StdioServerParameters:
    return StdioServerParameters(command=sys.executable, args=[str(HERE / "server.py"), "--db", str(db)])


async def run_demo(state_dir: Path) -> dict[str, Any]:
    state_dir.mkdir(parents=True, exist_ok=True)
    db, handle_file = state_dir / "tasks.db", state_dir / "handle.json"
    arguments = {"topic": "quarterly incidents", "require_approval": True}
    report: dict[str, Any] = {}

    print("1. Call without opting in to Tasks", flush=True)
    async with Client(server_params(db), mode="auto") as plain:
        report["protocolVersion"] = plain.protocol_version
        immediate = await plain.call_tool("generate_report", {"topic": "quarterly incidents"})
        report["withoutExtension"] = {"resultType": immediate.result_type, "text": immediate.content[0].text}
        try:
            await plain.call_tool("generate_report", arguments)
        except MCPError as error:
            report["approvalWithoutExtension"] = {"code": error.code, "message": error.message}

    print("2. Call with Tasks, save the handle, and disconnect", flush=True)
    async with Client(server_params(db), mode="auto", extensions=[TasksClientExtension()]) as first:
        handle = await first.session.call_tool("generate_report", arguments, allow_claimed=True)
        assert isinstance(handle, CreateTaskResult)
        save_handle(handle_file, handle)
        report["handle"] = {"resultType": handle.result_type, "status": handle.status}

    print("3. New client and new server process resume from the saved handle", flush=True)
    async with Client(server_params(db), mode="auto", extensions=[TasksClientExtension()]) as second:
        saved = load_handle(handle_file)
        state = await TaskClient(second.session, answer=approve_and_show).wait(saved)
        report["resumed"] = {"status": state.status, "text": final_result(state).content[0].text}
    return report


def main() -> None:
    parser = argparse.ArgumentParser(description="Run the MCP Tasks lab client.")
    parser.add_argument("--state-dir", type=Path, default=HERE / ".task-state", help="where to keep tasks.db")
    parser.add_argument("--keep-state", action="store_true", help="keep the state directory afterward")
    args = parser.parse_args()
    try:
        report = asyncio.run(run_demo(args.state_dir))
        print(json.dumps(report, indent=2))
    finally:
        if not args.keep_state:
            shutil.rmtree(args.state_dir, ignore_errors=True)


if __name__ == "__main__":
    main()
