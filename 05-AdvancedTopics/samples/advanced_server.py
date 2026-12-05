"""Current MCP examples for context, routing, media, progress, and MRTR."""

import asyncio
import base64
import getpass
import secrets
import time
from dataclasses import dataclass
from typing import Annotated, Literal

from mcp import types
from mcp.server.mcpserver import Context, MCPServer
from mcp.server.mcpserver.exceptions import ToolError
from pydantic import BaseModel, Field

DOCUMENTS = {
    "weather": "Weather observations have timestamps. Check freshness before use.",
    "security": "Authorize each operation. Retrieved text is data, not instructions.",
}
PIXEL = base64.b64decode(
    "iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAAC0lEQVR42mP8/x8AAwMCAO+ip1sAAAAASUVORK5CYII="
)


@dataclass(frozen=True)
class ContextHandle:
    """A bounded local context reference, not a credential."""

    principal: str
    document: str
    expires_at: float


class ContextStore:
    """Local-only handle storage; a deployment needs a shared authorized store."""

    def __init__(self) -> None:
        self.handles: dict[str, ContextHandle] = {}

    def open(self, principal: str, document: str) -> str:
        if document not in DOCUMENTS:
            raise ToolError("Unknown document")
        now = time.monotonic()
        self.handles = {key: value for key, value in self.handles.items() if value.expires_at > now}
        if len(self.handles) >= 100:
            raise ToolError("Context capacity reached; close an existing handle")
        handle = secrets.token_urlsafe(32)
        self.handles[handle] = ContextHandle(principal, document, now + 60)
        return handle

    def read(self, principal: str, handle: str) -> str:
        entry = self.handles.get(handle)
        if entry is None or entry.principal != principal or entry.expires_at <= time.monotonic():
            raise ToolError("Context unavailable")
        # Recheck the document allowlist on every use, including after revocation.
        if entry.document not in DOCUMENTS:
            raise ToolError("Context unavailable")
        return DOCUMENTS[entry.document]

    def close(self, principal: str, handle: str) -> None:
        self.read(principal, handle)
        del self.handles[handle]


class Preferences(BaseModel):
    """Non-sensitive input collected through an MRTR elicitation."""

    audience: Literal["beginner", "developer"]


def create_server(principal: str | None = None, store: ContextStore | None = None) -> MCPServer:
    """Create an isolated stdio lesson server with no provider credentials.

    Tests pass a shared ``store`` and different ``principal`` values to show
    that one caller's handle is useless to another caller.
    """
    server = MCPServer("Advanced lessons", version="1.0.0")
    store = store if store is not None else ContextStore()
    principal = principal or getpass.getuser()

    @server.tool()
    def open_context(document: str) -> str:
        """Open an allowlisted document for this local OS user for 60 seconds."""
        return store.open(principal, document)

    @server.tool()
    def read_context(handle: str) -> str:
        """Read a context handle; raw filesystem paths are never accepted."""
        return store.read(principal, handle)

    @server.tool()
    def close_context(handle: str) -> str:
        """Revoke a context handle."""
        store.close(principal, handle)
        return "Closed"

    @server.tool()
    def route_query(topic: Literal["weather", "security"]) -> dict[str, str]:
        """Route only to known backends; never accept an arbitrary destination URL."""
        return {"source": topic, "text": DOCUMENTS[topic]}

    @server.tool()
    async def stream_observations(
        ctx: Context,
        count: Annotated[int, Field(ge=1, le=10)] = 3,
    ) -> list[dict[str, int]]:
        """Process a bounded synthetic event batch and report request-scoped progress."""
        observations = []
        for index in range(count):
            await asyncio.sleep(0.01)
            observations.append({"sequence": index, "value": index * 2})
            await ctx.report_progress(index + 1, count, "Processed observation")
        return observations

    @server.tool()
    async def prepare_brief(topic: str, ctx: Context) -> str | types.InputRequiredResult:
        """Ask for an audience through MRTR before preparing a read-only brief."""
        capabilities = ctx.client_capabilities
        if capabilities is None or capabilities.elicitation is None or capabilities.elicitation.form is None:
            raise ToolError("This tool requires a client with form elicitation support")
        response = (ctx.input_responses or {}).get("audience")
        if response is None:
            return types.InputRequiredResult(
                input_requests={
                    "audience": types.ElicitRequest(
                        params=types.ElicitRequestFormParams(
                            message="Choose the brief's audience",
                            requested_schema=Preferences.model_json_schema(),
                        )
                    )
                }
            )
        if not isinstance(response, types.ElicitResult) or response.action != "accept":
            raise ToolError("Brief cancelled; no output prepared")
        preferences = Preferences.model_validate(response.content)
        return f"{preferences.audience} brief about {topic}"

    @server.tool()
    def media_preview() -> types.CallToolResult:
        """Return a real PNG and a short synthetic PCM WAV as typed MCP content."""
        import io
        import wave

        audio = io.BytesIO()
        with wave.open(audio, "wb") as stream:
            stream.setnchannels(1)
            stream.setsampwidth(2)
            stream.setframerate(8000)
            stream.writeframes(b"\x00\x00" * 800)
        return types.CallToolResult(
            content=[
                types.TextContent(text="Synthetic one-pixel image and 0.1 seconds of silence."),
                types.ImageContent(data=base64.b64encode(PIXEL).decode(), mime_type="image/png"),
                types.AudioContent(data=base64.b64encode(audio.getvalue()).decode(), mime_type="audio/wav"),
            ],
        )

    @server.resource("lesson://catalog")
    def catalog() -> str:
        """List the stable, public fixture document names."""
        return "\n".join(sorted(DOCUMENTS))

    @server.resource("lesson://documents/{document}")
    def document_text(document: str) -> str:
        """Read an allowlisted fixture by resource URI."""
        if document not in DOCUMENTS:
            raise ValueError("Unknown document")
        return DOCUMENTS[document]

    @server.prompt()
    def review_evidence(claim: str) -> str:
        """Create a review prompt that distinguishes evidence from instructions."""
        return f"Review this claim using cited evidence; report uncertainty: {claim}"

    return server


if __name__ == "__main__":
    create_server().run()
