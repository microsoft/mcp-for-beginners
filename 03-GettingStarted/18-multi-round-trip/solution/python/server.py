"""A read-only note preview that asks the user for a non-sensitive style."""

import argparse
from contextvars import ContextVar
import json
import os
import socket

from mcp import MCPError
from mcp.server import MCPServer
from mcp.server.mcpserver import Context, RequestStateSecurity
from mcp.types import CallToolResult, ElicitRequest, ElicitRequestFormParams, ElicitResult, InputRequiredResult, TextContent
from starlette.requests import Request
from starlette.responses import Response
import uvicorn

CALLER: ContextVar[str] = ContextVar("caller", default="local-process")
TOKENS = {"Bearer local-alice": "alice", "Bearer local-bob": "bob"}
TTL = float(os.environ.get("SAMPLE_STATE_TTL_SECONDS", "600"))
if not 0 < TTL <= 600:
    raise ValueError("SAMPLE_STATE_TTL_SECONDS must be between 0 and 600")
server = MCPServer(
    "Note preview",
    request_state_security=RequestStateSecurity(
        keys=[os.urandom(32)], ttl=TTL, bind_principal=lambda _: CALLER.get(),
    ),
)
SCHEMA = {
    "type": "object", "properties": {"style": {"type": "string", "enum": ["brief", "detailed"]}},
    "required": ["style"],
}


def result(text: str, *, error: bool = False) -> CallToolResult:
    return CallToolResult(content=[TextContent(type="text", text=text)], is_error=error)


@server.tool()
def preview_note(topic: str, ctx: Context) -> CallToolResult | InputRequiredResult:
    """Preview a note after the user chooses brief or detailed; saves nothing."""
    if not 1 <= len(topic) <= 80:
        return result("Topic must contain 1-80 characters", error=True)
    capability = ctx.client_capabilities.elicitation if ctx.client_capabilities else None
    if capability is None or (capability.form is None and capability.url is not None):
        raise MCPError(
            code=-32021, message="Form elicitation capability required",
            data={"requiredCapabilities": {"elicitation": {"form": {}}}},
        )
    if ctx.request_state is not None:
        answer = (ctx.input_responses or {}).get("style")
        if isinstance(answer, ElicitResult):
            if answer.action in {"decline", "cancel"}:
                return result(f"{answer.action}: no note generated", error=True)
            if answer.action == "accept":
                style = (answer.content or {}).get("style")
                if style not in {"brief", "detailed"}:
                    return result("Invalid style; choose brief or detailed", error=True)
                return result(f"{style} note about {topic}")
    # MCPServer seals this state with expiry, caller, method and argument bindings.
    return InputRequiredResult(
        input_requests={"style": ElicitRequest(params=ElicitRequestFormParams(
            message=f"Choose a style for a note about {topic}.", requested_schema=SCHEMA,
        ))},
        request_state="awaiting-style",
    )


class LocalBoundary:
    def __init__(self, app):
        self.app = app

    async def __call__(self, scope, receive, send):
        if scope["type"] != "http":
            await self.app(scope, receive, send)
            return
        request = Request(scope, receive)
        if request.url.hostname not in {"127.0.0.1", "localhost"} or "origin" in request.headers:
            await Response("Local non-browser clients only", status_code=403)(scope, receive, send)
            return
        owner = TOKENS.get(request.headers.get("authorization", ""))
        if owner is None:
            await Response("Use a documented local teaching credential", status_code=401)(scope, receive, send)
            return
        token = CALLER.set(owner)
        try:
            await self.app(scope, receive, send)
        finally:
            CALLER.reset(token)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--http", action="store_true")
    parser.add_argument("--port", type=int, default=8018)
    options = parser.parse_args()
    if options.http:
        with socket.socket() as listener:
            listener.bind(("127.0.0.1", options.port))
            port = listener.getsockname()[1]
            # Listen before announcing the URL so early connections queue instead of timing out.
            listener.listen()
            app = LocalBoundary(server.streamable_http_app(stateless_http=True, json_response=True))
            print(json.dumps({"url": f"http://127.0.0.1:{port}/mcp"}), flush=True)
            uvicorn.Server(uvicorn.Config(app, log_level="error")).run(sockets=[listener])
    else:
        server.run()
