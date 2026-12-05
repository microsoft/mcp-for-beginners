"""Echo protected state without interpreting it; ask the user before retrying."""

import argparse
import asyncio
from pathlib import Path
import sys

import httpx2
from mcp import Client, StdioServerParameters
from mcp.client.streamable_http import streamable_http_client
from mcp.types import DiscoverResult, ElicitResult, InputRequiredResult

# A 2026-07-28 client recognizes only the core values unless it negotiates an extension.
KNOWN_RESULT_TYPES = {"complete", "input_required"}


def known(result):
    """Reject an unrecognized resultType instead of treating it as complete."""
    if result.result_type not in KNOWN_RESULT_TYPES:
        raise RuntimeError(f"Unrecognized resultType {result.result_type!r}; the result is invalid")
    return result


async def user_answer(context, params) -> ElicitResult:
    print(params.message)
    answer = input("brief / detailed / decline / cancel: ").strip()
    if answer in {"brief", "detailed"}:
        return ElicitResult(action="accept", content={"style": answer})
    if answer == "decline":
        return ElicitResult(action="decline")
    print("Cancelled; unrecognized input is never approval.")
    return ElicitResult(action="cancel")


async def main(url: str | None) -> None:
    async with httpx2.AsyncClient(headers={"Authorization": "Bearer local-alice"}, trust_env=False) as http:
        transport = streamable_http_client(url, http_client=http) if url else StdioServerParameters(
            command=sys.executable, args=[str(Path(__file__).with_name("server.py"))],
        )
        async with Client(transport, mode="2026-07-28", elicitation_callback=user_answer) as client:
            discovery = DiscoverResult.model_validate(await client.session.send_discover("2026-07-28"))
            client.session.adopt(discovery)
            arguments = {"topic": "MCP"}
            pending = known(await client.session.call_tool("preview_note", arguments, allow_input_required=True))
            if not isinstance(pending, InputRequiredResult):
                raise RuntimeError("Expected an input_required result")
            print("input_required: original request has ended")
            responses = {}
            for key, request in (pending.input_requests or {}).items():
                if request.method != "elicitation/create":
                    raise RuntimeError("Unsupported input request")
                responses[key] = await user_answer(None, request.params)
            result = known(await client.session.call_tool(
                "preview_note", arguments, input_responses=responses,
                request_state=pending.request_state, allow_input_required=True,
            ))
            if isinstance(result, InputRequiredResult):
                raise RuntimeError("Another input round was requested; restart the exercise")
            print(f"complete: {result.content[0].text}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--url")
    asyncio.run(main(parser.parse_args().url))
