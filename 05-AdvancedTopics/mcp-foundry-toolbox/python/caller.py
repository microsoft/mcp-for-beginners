"""Talk to the local hosted agent and ask a person before any approval-gated tool runs.

Usage (with the agent from main.py running on http://localhost:8088):

    python caller.py "What's the weather in Seattle?"

When the agent wants to call a tool that needs approval, it stops and returns
an ``mcp_approval_request``. This script shows you the tool name and arguments,
asks ``y/N``, and sends your answer back as an ``mcp_approval_response`` in the
same conversation (``previous_response_id``).

Don't add ``"store": false`` to these requests. The hosting library keeps the
pending approval in its state store only for stored responses, so the
follow-up approval can't resume an unstored response.
"""

from __future__ import annotations

import json
import os
import sys
import urllib.error
import urllib.request
from typing import Any

from approval import approval_response, decide, find_approval_requests

DEFAULT_AGENT_URL = "http://localhost:8088/responses"
MAX_APPROVAL_ROUNDS = 5


def post(url: str, body: dict[str, Any]) -> dict[str, Any]:
    data = json.dumps(body).encode("utf-8")
    request = urllib.request.Request(url, data=data, headers={"Content-Type": "application/json"}, method="POST")
    try:
        with urllib.request.urlopen(request, timeout=300) as response:
            return json.loads(response.read().decode("utf-8"))
    except urllib.error.HTTPError as error:
        detail = error.read().decode("utf-8", errors="replace")
        raise SystemExit(f"Agent returned HTTP {error.code}: {detail}") from None
    except urllib.error.URLError as error:
        raise SystemExit(f"Couldn't reach the agent at {url}: {error.reason}. Is main.py running?") from None


def print_text(response: dict[str, Any]) -> None:
    for item in response.get("output") or []:
        if not isinstance(item, dict) or item.get("type") != "message":
            continue
        for part in item.get("content") or []:
            if isinstance(part, dict) and part.get("type") == "output_text":
                print(f"Agent: {part.get('text', '')}")


def main() -> int:
    if len(sys.argv) < 2:
        print('Usage: python caller.py "<your question>"', file=sys.stderr)
        return 2

    url = os.environ.get("AGENT_URL", DEFAULT_AGENT_URL)
    interactive = sys.stdin.isatty()
    response = post(url, {"input": " ".join(sys.argv[1:])})

    for _ in range(MAX_APPROVAL_ROUNDS):
        print_text(response)
        pending = find_approval_requests(response.get("output") or [])
        if not pending:
            return 0
        answers = [
            approval_response(request_id, decide(pending, request_id, ask=input, interactive=interactive))
            for request_id in pending
        ]
        response = post(url, {"input": answers, "previous_response_id": response["id"]})

    print_text(response)
    print(f"Stopped after {MAX_APPROVAL_ROUNDS} approval rounds.", file=sys.stderr)
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
