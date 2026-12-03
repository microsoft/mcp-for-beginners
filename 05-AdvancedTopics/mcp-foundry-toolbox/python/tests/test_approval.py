"""Offline tests for the caller-side approval gate. No Azure access needed."""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from approval import (  # noqa: E402
    PROMPT,
    approval_response,
    decide,
    find_approval_requests,
)

REQUEST = {
    "type": "mcp_approval_request",
    "id": "mcpr_123",
    "name": "send_email",
    "arguments": '{"to": "ada@example.com"}',
    "server_label": "mail",
}


def pending():
    return find_approval_requests([REQUEST])


def never_ask(_prompt: str) -> str:
    raise AssertionError("The gate must not ask in this case.")


def test_approves_only_on_explicit_yes():
    prompts: list[str] = []
    shown: list[str] = []

    def ask(prompt: str) -> str:
        prompts.append(prompt)
        return " Y "

    assert decide(pending(), "mcpr_123", ask=ask, interactive=True, show=shown.append) is True
    assert prompts == [PROMPT]
    assert "send_email" in shown[0] and "ada@example.com" in shown[0]


def test_denies_any_other_answer():
    for answer in ["", "n", "no", "maybe", "yes please"]:
        assert decide(pending(), "mcpr_123", ask=lambda _p, a=answer: a, interactive=True, show=lambda _m: None) is False


def test_denies_when_not_interactive():
    assert decide(pending(), "mcpr_123", ask=never_ask, interactive=False, show=lambda _m: None) is False


def test_denies_unknown_request_id():
    assert decide(pending(), "mcpr_other", ask=never_ask, interactive=True, show=lambda _m: None) is False


def test_denies_malformed_requests():
    bad_arguments = find_approval_requests([{**REQUEST, "arguments": "not json"}])
    list_arguments = find_approval_requests([{**REQUEST, "arguments": "[1, 2]"}])
    no_name = find_approval_requests([{**REQUEST, "name": None}])
    for requests in (bad_arguments, list_arguments, no_name):
        assert decide(requests, "mcpr_123", ask=never_ask, interactive=True, show=lambda _m: None) is False


def test_denies_when_input_ends():
    def ask(_prompt: str) -> str:
        raise EOFError

    assert decide(pending(), "mcpr_123", ask=ask, interactive=True, show=lambda _m: None) is False


def test_builds_approval_response_payload():
    assert approval_response("mcpr_123", True) == {
        "type": "mcp_approval_response",
        "approval_request_id": "mcpr_123",
        "approve": True,
    }
    assert approval_response("mcpr_123", False)["approve"] is False


def test_ignores_non_approval_items():
    output = [
        {"type": "message", "content": [{"type": "output_text", "text": "hi"}]},
        {"type": "mcp_call", "id": "mcp_1", "name": "search"},
        {"type": "mcp_approval_request", "name": "no_id"},
        "not a dict",
        REQUEST,
    ]
    assert list(find_approval_requests(output)) == ["mcpr_123"]
