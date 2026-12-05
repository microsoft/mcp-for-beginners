"""Conformance fixture server for the pinned upstream MCP conformance suite.

The upstream server scenarios call fixture tools, resources and prompts by
name. This server exposes exactly those fixtures with the MCP Python SDK
(`mcp==2.3.0`) so the course can run the frozen 2026-07-28 requirement set.
Names and behavior follow the upstream scenario descriptions and the
MIT-licensed python-sdk v2.3.0 everything-server conformance example.

Run it on a free port; it prints one JSON line such as
{"url": "http://127.0.0.1:54321/mcp"} once it is ready.
"""

from __future__ import annotations

import argparse
import asyncio
import base64
import json
import socket
from collections.abc import Callable
from typing import Annotated

import uvicorn
from mcp.server.mcpserver import Context, Elicit, ElicitationResult, MCPServer, RequestStateSecurity, Resolve
from mcp.server.mcpserver.exceptions import ToolError
from mcp.server.mcpserver.prompts.base import Prompt, UserMessage
from mcp.server.streamable_http import EventCallback, EventMessage, EventStore
from mcp.server.transport_security import TransportSecuritySettings
from mcp.shared.exceptions import MCPError
from mcp.types import (
    MISSING_REQUIRED_CLIENT_CAPABILITY,
    AudioContent,
    Completion,
    CompletionArgument,
    CompletionContext,
    CreateMessageRequest,
    CreateMessageRequestParams,
    CreateMessageResult,
    ElicitRequest,
    ElicitRequestFormParams,
    ElicitResult,
    EmbeddedResource,
    ImageContent,
    InputRequest,
    InputRequiredResult,
    JSONRPCMessage,
    ListRootsRequest,
    ListRootsResult,
    PromptReference,
    ResourceTemplateReference,
    SamplingMessage,
    TextContent,
    TextResourceContents,
)
from pydantic import BaseModel, Field
from starlette.types import ASGIApp

# 1x1 PNG and an empty WAV file used by the media fixtures.
TEST_IMAGE_BASE64 = "iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mP8z8DwHwAFBQIAX8jx0gAAAABJRU5ErkJggg=="
TEST_AUDIO_BASE64 = "UklGRiYAAABXQVZFZm10IBAAAAABAAEAQB8AAAB9AAACABAAZGF0YQIAAAA="

# Test-only signing key: RequestStateSecurity needs at least 32 bytes.
# A production server must load a secret shared by all of its replicas.
FIXTURE_REQUEST_STATE_KEY = b"mcp-for-beginners-conformance-fixture-key"

NAME_SCHEMA = {"type": "object", "properties": {"name": {"type": "string"}}, "required": ["name"]}
CONFIRM_SCHEMA = {"type": "object", "properties": {"ok": {"type": "boolean"}}, "required": ["ok"]}


class InMemoryEventStore(EventStore):
    """Keeps SSE events in memory so streams can be resumed during a test run."""

    def __init__(self) -> None:
        self._events: list[tuple[str, str, JSONRPCMessage | None]] = []

    async def store_event(self, stream_id: str, message: JSONRPCMessage | None) -> str:
        event_id = str(len(self._events) + 1)
        self._events.append((stream_id, event_id, message))
        return event_id

    async def replay_events_after(self, last_event_id: str, send_callback: EventCallback) -> str | None:
        stream = next((s for s, e, _ in self._events if e == last_event_id), None)
        if stream is None:
            return None
        for stream_id, event_id, message in self._events:
            if stream_id == stream and int(event_id) > int(last_event_id) and message is not None:
                await send_callback(EventMessage(message, event_id))
        return stream


class UserResponse(BaseModel):
    response: str = Field(description="User's response")


def _ask_name(message: str = "What is your name?") -> ElicitRequest:
    return ElicitRequest(params=ElicitRequestFormParams(message=message, requested_schema=NAME_SCHEMA))


def _ask_model(text: str, max_tokens: int) -> CreateMessageRequest:
    return CreateMessageRequest(
        params=CreateMessageRequestParams(
            messages=[SamplingMessage(role="user", content=TextContent(type="text", text=text))],
            max_tokens=max_tokens,
        )
    )


def _ask_stream_probe() -> Elicit[UserResponse]:
    return Elicit("The stateless streaming probe asks for a word", UserResponse)


def create_server() -> MCPServer:
    """Build the fixture server with every fixture the selected scenarios call."""
    mcp = MCPServer(
        name="mcp-for-beginners-conformance-fixture",
        version="1.0.0",
        request_state_security=RequestStateSecurity(keys=[FIXTURE_REQUEST_STATE_KEY]),
    )

    # Content and error tools (tools-call-* scenarios).
    @mcp.tool()
    def test_simple_text() -> str:
        """Returns one text block."""
        return "This is a simple text response for testing."

    @mcp.tool()
    def test_image_content() -> list[ImageContent]:
        """Returns one PNG image block."""
        return [ImageContent(type="image", data=TEST_IMAGE_BASE64, mime_type="image/png")]

    @mcp.tool()
    def test_audio_content() -> list[AudioContent]:
        """Returns one WAV audio block."""
        return [AudioContent(type="audio", data=TEST_AUDIO_BASE64, mime_type="audio/wav")]

    @mcp.tool()
    def test_embedded_resource() -> list[EmbeddedResource]:
        """Returns one embedded text resource."""
        return [
            EmbeddedResource(
                type="resource",
                resource=TextResourceContents(
                    uri="test://embedded-resource",
                    mime_type="text/plain",
                    text="This is an embedded resource content.",
                ),
            )
        ]

    @mcp.tool()
    def test_multiple_content_types() -> list[TextContent | ImageContent | EmbeddedResource]:
        """Returns text, image and embedded resource blocks together."""
        return [
            TextContent(type="text", text="Multiple content types test:"),
            ImageContent(type="image", data=TEST_IMAGE_BASE64, mime_type="image/png"),
            EmbeddedResource(
                type="resource",
                resource=TextResourceContents(
                    uri="test://mixed-content-resource",
                    mime_type="application/json",
                    text='{"test": "data", "value": 123}',
                ),
            ),
        ]

    @mcp.tool()
    def test_error_handling() -> str:
        """Always fails with a tool error (isError: true)."""
        raise ToolError("This tool intentionally returns an error for testing")

    @mcp.tool()
    async def test_tool_with_progress(ctx: Context) -> str:
        """Reports progress at 0, 50 and 100 percent."""
        for step in (0, 50, 100):
            await ctx.report_progress(progress=step, total=100, message=f"Completed step {step} of 100")
            if step < 100:
                await asyncio.sleep(0.05)
        meta = ctx.request_context.meta if ctx.request_context else None
        return str(meta.get("progress_token") if meta else 0)

    # Diagnostics probed by the server-stateless scenario.
    @mcp.tool()
    async def test_missing_capability(ctx: Context) -> str:
        """Rejects callers that did not declare the sampling capability."""
        capabilities = ctx.session.client_capabilities
        if capabilities is None or capabilities.sampling is None:
            raise MCPError(
                code=MISSING_REQUIRED_CLIENT_CAPABILITY,
                message="This tool requires the client 'sampling' capability",
                data={"requiredCapabilities": {"sampling": {}}},
            )
        return "Client declared sampling capability; proceeding."

    @mcp.tool()
    async def test_streaming_elicitation(
        answer: Annotated[ElicitationResult[UserResponse], Resolve(_ask_stream_probe)],
    ) -> str:
        """Asks for input through a resolver; 2026-07-28 returns an InputRequiredResult."""
        return f"elicitation {answer.action}"

    @mcp.tool()
    async def test_logging_tool(ctx: Context) -> str:
        """Logs once; the message is only delivered when the request sets a logLevel."""
        await ctx.info("test_logging_tool ran")  # pyright: ignore[reportDeprecated]
        return "logged through the request-scoped, logLevel-gated channel"

    def _dynamic_tool() -> str:
        """Registered and removed by test_trigger_tool_change."""
        return "dynamic"

    def _dynamic_prompt() -> str:
        """Registered and removed by test_trigger_prompt_change."""
        return "dynamic"

    @mcp.tool()
    async def test_trigger_tool_change(ctx: Context) -> str:
        """Changes the tool list and notifies subscriptions/listen streams."""
        mcp.add_tool(_dynamic_tool, name="test_dynamic_tool")
        mcp.remove_tool("test_dynamic_tool")
        await ctx.notify_tools_changed()
        return "tool list changed"

    @mcp.tool()
    async def test_trigger_prompt_change(ctx: Context) -> str:
        """Changes the prompt list and notifies subscriptions/listen streams."""
        mcp.add_prompt(Prompt.from_function(_dynamic_prompt, name="test_dynamic_prompt", description="dynamic"))
        mcp.remove_prompt("test_dynamic_prompt")
        await ctx.notify_prompts_changed()
        return "prompt list changed"

    # Multi round-trip fixtures (input-required-result-* scenarios).
    @mcp.tool()
    async def test_input_required_result_elicitation(ctx: Context) -> str | InputRequiredResult:
        """Asks for the user's name with one elicitation input request."""
        responses = ctx.input_responses
        if responses and "user_name" in responses:
            answer = responses["user_name"]
            name = answer.content.get("name", "stranger") if isinstance(answer, ElicitResult) and answer.content else "?"
            return f"Hello, {name}!"
        return InputRequiredResult(input_requests={"user_name": _ask_name()})

    @mcp.tool()
    async def test_input_required_result_sampling(ctx: Context) -> str | InputRequiredResult:
        """Asks the client's model a question with one sampling input request."""
        responses = ctx.input_responses
        if responses and "capital_question" in responses:
            answer = responses["capital_question"]
            is_text = isinstance(answer, CreateMessageResult) and answer.content.type == "text"
            return f"Model said: {answer.content.text if is_text else '?'}"
        return InputRequiredResult(
            input_requests={"capital_question": _ask_model("What is the capital of France?", 100)}
        )

    @mcp.tool()
    async def test_input_required_result_list_roots(ctx: Context) -> str | InputRequiredResult:
        """Asks for the client's roots with one roots/list input request."""
        responses = ctx.input_responses
        if responses and "client_roots" in responses:
            answer = responses["client_roots"]
            count = len(answer.roots) if isinstance(answer, ListRootsResult) else 0
            return f"Client exposed {count} root(s)."
        return InputRequiredResult(input_requests={"client_roots": ListRootsRequest()})

    @mcp.tool()
    async def test_input_required_result_request_state(ctx: Context) -> str | InputRequiredResult:
        """Round-trips requestState and only completes when it comes back intact."""
        responses = ctx.input_responses
        if responses and "confirm" in responses and ctx.request_state == "request-state-nonce":
            return "state-ok: confirmation received"
        confirm = ElicitRequest(params=ElicitRequestFormParams(message="Please confirm", requested_schema=CONFIRM_SCHEMA))
        return InputRequiredResult(input_requests={"confirm": confirm}, request_state="request-state-nonce")

    @mcp.tool()
    async def test_input_required_result_multiple_inputs(ctx: Context) -> str | InputRequiredResult:
        """Asks for elicitation, sampling and roots input in one result."""
        responses = ctx.input_responses
        if responses and {"user_name", "greeting", "client_roots"} <= responses.keys():
            return "All inputs received."
        return InputRequiredResult(
            input_requests={
                "user_name": _ask_name(),
                "greeting": _ask_model("Generate a greeting", 50),
                "client_roots": ListRootsRequest(),
            },
            request_state="multiple-inputs",
        )

    @mcp.tool()
    async def test_input_required_result_multi_round(ctx: Context) -> str | InputRequiredResult:
        """Runs a three-round flow whose progress lives only in requestState."""
        state = json.loads(ctx.request_state) if ctx.request_state else {"round": 0}
        responses = ctx.input_responses or {}
        if state["round"] == 1 and "step1" in responses:
            step1 = responses["step1"]
            name = step1.content.get("name") if isinstance(step1, ElicitResult) and step1.content else None
            color_schema = {"type": "object", "properties": {"color": {"type": "string"}}, "required": ["color"]}
            return InputRequiredResult(
                input_requests={
                    "step2": ElicitRequest(
                        params=ElicitRequestFormParams(
                            message="Step 2: What is your favorite color?", requested_schema=color_schema
                        )
                    )
                },
                request_state=json.dumps({"round": 2, "name": name}),
            )
        if state["round"] == 2 and "step2" in responses:
            step2 = responses["step2"]
            color = step2.content.get("color") if isinstance(step2, ElicitResult) and step2.content else None
            return f"{state.get('name')} likes {color}."
        # First round, or a missing or out-of-order answer: start again.
        return InputRequiredResult(
            input_requests={"step1": _ask_name("Step 1: What is your name?")},
            request_state=json.dumps({"round": 1}),
        )

    @mcp.tool()
    async def test_input_required_result_tampered_state(ctx: Context) -> str | InputRequiredResult:
        """Issues requestState; the SDK's signed-state check rejects tampered echoes."""
        if ctx.request_state is None:
            confirm = ElicitRequest(
                params=ElicitRequestFormParams(message="Please confirm", requested_schema=CONFIRM_SCHEMA)
            )
            return InputRequiredResult(input_requests={"confirm": confirm}, request_state="round-1")
        return f"state-ok: {ctx.request_state}"

    @mcp.tool()
    async def test_input_required_result_capabilities(ctx: Context) -> InputRequiredResult:
        """Only asks for input kinds the client declared support for."""
        caps = ctx.client_capabilities
        requests: dict[str, InputRequest] = {}
        if caps is None or caps.sampling is not None:
            requests["sample"] = _ask_model("Say hello", 50)
        if caps is None or caps.elicitation is not None:
            requests["ask"] = _ask_name()
        return InputRequiredResult(input_requests=requests, request_state="capability-gated")

    # Resources (resources-*, caching and sep-2164 scenarios).
    @mcp.resource("test://static-text")
    def static_text_resource() -> str:
        """A static text resource."""
        return "This is the content of the static text resource."

    @mcp.resource("test://static-binary")
    def static_binary_resource() -> bytes:
        """A static binary (PNG) resource."""
        return base64.b64decode(TEST_IMAGE_BASE64)

    @mcp.resource("test://template/{id}/data")
    def template_resource(id: str) -> str:
        """A resource template that substitutes {id}."""
        return json.dumps({"id": id, "templateTest": True, "data": f"Data for ID: {id}"})

    # Prompts (prompts-* scenarios and the non-tool input-required case).
    @mcp.prompt()
    def test_simple_prompt() -> list[UserMessage]:
        """A prompt without arguments."""
        return [UserMessage(role="user", content=TextContent(type="text", text="This is a simple prompt for testing."))]

    @mcp.prompt()
    def test_prompt_with_arguments(arg1: str, arg2: str) -> list[UserMessage]:
        """A prompt with two required arguments."""
        text = f"Prompt with arguments: arg1='{arg1}', arg2='{arg2}'"
        return [UserMessage(role="user", content=TextContent(type="text", text=text))]

    @mcp.prompt()
    def test_prompt_with_embedded_resource(resourceUri: str) -> list[UserMessage]:  # noqa: N803 - upstream name
        """A prompt that embeds the requested resource."""
        return [
            UserMessage(
                role="user",
                content=EmbeddedResource(
                    type="resource",
                    resource=TextResourceContents(
                        uri=resourceUri, mime_type="text/plain", text="Embedded resource content for testing."
                    ),
                ),
            ),
            UserMessage(role="user", content=TextContent(type="text", text="Please process the embedded resource above.")),
        ]

    @mcp.prompt()
    def test_prompt_with_image() -> list[UserMessage]:
        """A prompt that includes an image."""
        return [
            UserMessage(role="user", content=ImageContent(type="image", data=TEST_IMAGE_BASE64, mime_type="image/png")),
            UserMessage(role="user", content=TextContent(type="text", text="Please analyze the image above.")),
        ]

    @mcp.prompt()
    async def test_input_required_result_prompt(ctx: Context) -> list[UserMessage] | InputRequiredResult:
        """Asks for context before returning prompt messages."""
        responses = ctx.input_responses
        if responses and "user_context" in responses:
            answer = responses["user_context"]
            text = answer.content.get("context", "?") if isinstance(answer, ElicitResult) and answer.content else "?"
            return [UserMessage(role="user", content=TextContent(type="text", text=f"Use the following context: {text}"))]
        schema = {"type": "object", "properties": {"context": {"type": "string"}}, "required": ["context"]}
        return InputRequiredResult(
            input_requests={
                "user_context": ElicitRequest(
                    params=ElicitRequestFormParams(
                        message="What context should the prompt use?", requested_schema=schema
                    )
                )
            }
        )

    @mcp.completion()
    async def complete(
        ref: PromptReference | ResourceTemplateReference,
        argument: CompletionArgument,
        context: CompletionContext | None,
    ) -> Completion:
        """Supports completion/complete with an empty suggestion list."""
        return Completion(values=[], total=0, has_more=False)

    return mcp


def create_app() -> ASGIApp:
    """Create the Streamable HTTP app with localhost-only DNS rebinding protection."""
    security = TransportSecuritySettings(
        enable_dns_rebinding_protection=True,
        allowed_hosts=["127.0.0.1:*", "localhost:*", "[::1]:*"],
        allowed_origins=["http://127.0.0.1:*", "http://localhost:*", "http://[::1]:*"],
    )
    return create_server().streamable_http_app(
        event_store=InMemoryEventStore(),
        retry_interval=100,
        transport_security=security,
    )


async def serve(app: ASGIApp, port: int) -> None:
    """Serve on 127.0.0.1, print the URL once ready, then run until stopped."""
    listener = socket.socket()
    listener.bind(("127.0.0.1", port))
    server = uvicorn.Server(uvicorn.Config(app, log_level="warning", lifespan="on"))
    task = asyncio.create_task(server.serve(sockets=[listener]))
    try:
        while not server.started:
            if task.done():
                await task
                raise RuntimeError("Server stopped before it was ready")
            await asyncio.sleep(0.01)
        print(json.dumps({"url": f"http://127.0.0.1:{listener.getsockname()[1]}/mcp"}), flush=True)
        await task
    finally:
        server.should_exit = True
        listener.close()


def main(app_factory: Callable[[], ASGIApp] = create_app) -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--port", type=int, default=0, help="Port to bind; 0 picks a free port.")
    options = parser.parse_args()
    asyncio.run(serve(app_factory(), options.port))


if __name__ == "__main__":
    main()
