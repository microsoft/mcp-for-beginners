"""Caller-side approval gate for MCP tool calls made by a hosted agent.

A Foundry toolbox tool configured with ``require_approval: always`` is only
*metadata*. The toolbox MCP endpoint does not block ``tools/call``. The hosted
agent pauses and emits an ``mcp_approval_request`` item, and *this* code is
what actually asks a person before the call goes ahead.

The gate is deliberately strict: anything it can't show clearly to a person
is denied.

This module uses only the standard library so it can be tested offline.
"""

from __future__ import annotations

import json
from dataclasses import dataclass
from typing import Any, Callable, Iterable, Mapping

APPROVAL_REQUEST_TYPE = "mcp_approval_request"
APPROVAL_RESPONSE_TYPE = "mcp_approval_response"
PROMPT = "Approve this MCP tool call? (y/N): "


@dataclass(frozen=True)
class ApprovalRequest:
    """One pending tool call that needs a human decision."""

    id: str
    name: str
    arguments: str
    server_label: str = ""


def _text(value: Any) -> str:
    return value if isinstance(value, str) else ""


def find_approval_requests(output: Iterable[Any]) -> dict[str, ApprovalRequest]:
    """Return pending approval requests from a Responses ``output`` list.

    Items of any other type (messages, tool results, reasoning) are ignored.
    Items without a string ``id`` are skipped, because there is nothing to
    reply to.
    """
    pending: dict[str, ApprovalRequest] = {}
    for item in output or []:
        if not isinstance(item, Mapping) or item.get("type") != APPROVAL_REQUEST_TYPE:
            continue
        request_id = _text(item.get("id"))
        if not request_id:
            continue
        pending[request_id] = ApprovalRequest(
            id=request_id,
            name=_text(item.get("name")),
            arguments=_text(item.get("arguments")),
            server_label=_text(item.get("server_label")),
        )
    return pending


def _parse_arguments(raw: str) -> dict[str, Any] | None:
    """Return the arguments as a dict, or ``None`` if they aren't a JSON object."""
    if raw == "":
        return {}
    try:
        value = json.loads(raw)
    except (TypeError, ValueError):
        return None
    return value if isinstance(value, dict) else None


def describe(request: ApprovalRequest) -> str:
    """Return the text shown to the person before they decide."""
    arguments = _parse_arguments(request.arguments) or {}
    server = f" (server: {request.server_label})" if request.server_label else ""
    shown = json.dumps(arguments, indent=2, sort_keys=True)
    return f"The agent wants to call tool '{request.name}'{server} with arguments:\n{shown}"


def decide(
    pending: Mapping[str, ApprovalRequest],
    request_id: str,
    *,
    ask: Callable[[str], str],
    interactive: bool,
    show: Callable[[str], None] = print,
) -> bool:
    """Ask a person whether to approve one request. Returns ``True`` only on an explicit yes.

    Denies without asking when:
    - the request id isn't one the agent sent (unknown or replayed),
    - the tool name is missing,
    - the arguments aren't a JSON object (we can't show them reliably), or
    - stdin isn't interactive (nobody is there to answer).
    """
    request = pending.get(request_id)
    if request is None:
        show(f"Denied: unknown approval request '{request_id}'.")
        return False
    if not request.name:
        show(f"Denied: approval request '{request_id}' has no tool name.")
        return False
    if _parse_arguments(request.arguments) is None:
        show(f"Denied: approval request '{request_id}' has arguments that aren't a JSON object.")
        return False
    if not interactive:
        show(f"Denied: no interactive user to approve '{request.name}'.")
        return False

    show(describe(request))
    try:
        answer = ask(PROMPT)
    except (EOFError, KeyboardInterrupt):
        show("Denied: no answer.")
        return False
    approved = answer.strip().lower() in {"y", "yes"}
    show("Approved." if approved else "Denied.")
    return approved


def approval_response(request_id: str, approve: bool) -> dict[str, Any]:
    """Build the ``mcp_approval_response`` input item that resumes the agent."""
    return {
        "type": APPROVAL_RESPONSE_TYPE,
        "approval_request_id": request_id,
        "approve": bool(approve),
    }
