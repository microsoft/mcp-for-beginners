"""A catalog that tells clients how long each result stays fresh."""

import asyncio
from dataclasses import dataclass, field

from mcp import types
from mcp.server import Server, ServerRequestContext
from mcp.server.caching import CacheHint
from mcp.server.stdio import stdio_server
from mcp.server.subscriptions import InMemorySubscriptionBus, ListenHandler
from mcp.shared.exceptions import MCPError

PAGE_SIZE = 3
CATALOG_TTL_MS = 60_000
ITEM_TTL_MS = 300_000
PROFILE_TTL_MS = 30_000
REPORT_TTL_MS = 30_000
SECOND_PAGE = f"catalog-v1:{PAGE_SIZE}"
ITEMS = {f"catalog://items/{number:03d}": f"Item {number:03d}" for number in range(1, 4)}
PROFILE_URI = "account://profile"
STATUS_URI = "status://live"
REPORT_URI = "report://export"
# Names the step the exchange is on. It carries no data; seal real state (see lesson 3.18).
REPORT_STATE = "awaiting-format"
FORMAT_SCHEMA = {
    "type": "object",
    "properties": {"format": {"type": "string", "enum": ["csv", "json"]}},
    "required": ["format"],
}
RESOURCES = (
    *(types.Resource(uri=uri, name=name, mime_type="text/plain") for uri, name in ITEMS.items()),
    types.Resource(uri=PROFILE_URI, name="Signed-in user's profile", mime_type="text/plain"),
    types.Resource(uri=STATUS_URI, name="Live status", mime_type="text/plain"),
    types.Resource(uri=REPORT_URI, name="Export report (asks for a format)", mime_type="text/plain"),
)


@dataclass
class Counters:
    """How many requests reached the server, so tests can tell hits from misses."""

    lists: int = 0
    reads: int = 0
    # Every request that reached a handler, in order, as (method, cursor or URI).
    requests: list[tuple[str, str | None]] = field(default_factory=list)


def ask_for_format() -> types.InputRequiredResult:
    """Ask the caller which format to export; this interim result isn't cacheable."""
    return types.InputRequiredResult(
        input_requests={"format": types.ElicitRequest(params=types.ElicitRequestFormParams(
            message="Choose an export format.", requested_schema=FORMAT_SCHEMA,
        ))},
        request_state=REPORT_STATE,
    )


def build_server(
    counters: Counters,
    *,
    caller: str = "the signed-in user",
    bus: InMemorySubscriptionBus | None = None,
) -> Server:
    """Create the catalog server; each read reports its server response number.

    ``caller`` stands in for the identity your authentication middleware
    resolves. Publish change events on ``bus`` to reach `subscriptions/listen`
    streams.
    """
    bus = InMemorySubscriptionBus() if bus is None else bus

    async def list_resources(
        _ctx: ServerRequestContext, params: types.PaginatedRequestParams | None
    ) -> types.ListResourcesResult:
        counters.lists += 1
        cursor = params.cursor if params else None
        counters.requests.append(("resources/list", cursor))
        if cursor is None:
            offset = 0
        elif cursor == SECOND_PAGE:
            offset = PAGE_SIZE
        else:
            raise MCPError(types.INVALID_PARAMS, "Invalid or stale catalog cursor")
        end = offset + PAGE_SIZE
        return types.ListResourcesResult(
            resources=list(RESOURCES[offset:end]),
            next_cursor=SECOND_PAGE if end < len(RESOURCES) else None,
        )

    async def read_resource(
        ctx: ServerRequestContext, params: types.ReadResourceRequestParams
    ) -> types.ReadResourceResult | types.InputRequiredResult:
        counters.reads += 1
        uri = str(params.uri)
        counters.requests.append(("resources/read", uri))
        if uri in ITEMS:
            text, ttl_ms, scope = ITEMS[uri], ITEM_TTL_MS, "public"
        elif uri == PROFILE_URI:
            # Private results may be reused only within one authorization context.
            text, ttl_ms, scope = f"Profile for {caller}", PROFILE_TTL_MS, "private"
        elif uri == STATUS_URI:
            text, ttl_ms, scope = "Live status", 0, "private"
        elif uri == REPORT_URI:
            capabilities = ctx.session.client_capabilities
            if capabilities is None or capabilities.elicitation is None:
                raise MCPError(
                    -32021, "Form elicitation capability required",
                    data={"requiredCapabilities": {"elicitation": {"form": {}}}},
                )
            answer = (params.input_responses or {}).get("format")
            if params.request_state != REPORT_STATE or not isinstance(answer, types.ElicitResult):
                return ask_for_format()
            export_format = (answer.content or {}).get("format")
            if answer.action != "accept" or export_format not in {"csv", "json"}:
                raise MCPError(types.INVALID_PARAMS, "The export needs a csv or json format")
            # The answer isn't part of the cache key, so clients must never cache this result.
            text, ttl_ms, scope = f"Report for {caller} as {export_format}", REPORT_TTL_MS, "private"
        else:
            raise MCPError(types.INVALID_PARAMS, "Unknown catalog resource")
        return types.ReadResourceResult(
            contents=[types.TextResourceContents(
                uri=params.uri, mime_type="text/plain",
                text=f"{text} (response {counters.reads})",
            )],
            ttl_ms=ttl_ms,
            cache_scope=scope,
        )

    return Server(
        "cached-catalog",
        version="1.0.0",
        cache_hints={"resources/list": CacheHint(ttl_ms=CATALOG_TTL_MS, scope="public")},
        on_list_resources=list_resources,
        on_read_resource=read_resource,
        on_subscriptions_listen=ListenHandler(bus),
    )


async def main() -> None:
    """Serve the catalog over the official SDK stdio transport."""
    server = build_server(Counters())
    async with stdio_server() as (reader, writer):
        await server.run(reader, writer, server.create_initialization_options())


if __name__ == "__main__":
    asyncio.run(main())
