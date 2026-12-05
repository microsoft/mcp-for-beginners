"""Omitted and empty-string cursors are different requests.

The fixture server issues ``""`` as a real cursor, which the specification
allows: "an empty string is a valid cursor and thus MUST NOT be treated as the
end of results".
"""

import asyncio
import importlib.util
from pathlib import Path

from mcp import Client, types
from mcp.server import Server, ServerRequestContext
from mcp.server.caching import CacheHint
from mcp.shared.exceptions import MCPError

SPEC = "2026-07-28"
LESSON = Path(__file__).resolve().parents[3] / "pagination"
_spec = importlib.util.spec_from_file_location("pagination_lesson_client", LESSON / "client.py")
pagination_client = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(pagination_client)

TTL_MS = 60_000
ITEMS = [
    types.Resource(uri=f"fixture://items/{number}", name=f"Item {number}", mime_type="text/plain")
    for number in range(1, 6)
]
# Each cursor this server issues maps to (offset, next cursor). The first page's cursor is "".
PAGES = {None: (0, ""), "": (2, "page-3"), "page-3": (4, None)}


def build_server(requests: list[str | None]) -> Server:
    """A server whose first continuation cursor is the empty string."""

    async def list_resources(
        _ctx: ServerRequestContext, params: types.PaginatedRequestParams | None
    ) -> types.ListResourcesResult:
        cursor = params.cursor if params else None
        requests.append(cursor)
        if cursor not in PAGES:
            raise MCPError(types.INVALID_PARAMS, "Invalid or stale cursor")
        offset, next_cursor = PAGES[cursor]
        return types.ListResourcesResult(resources=ITEMS[offset:offset + 2], next_cursor=next_cursor)

    return Server(
        "empty-cursor-fixture",
        version="1.0.0",
        # One hint for the whole list, so every page shares the same cacheScope.
        cache_hints={"resources/list": CacheHint(ttl_ms=TTL_MS, scope="public")},
        on_list_resources=list_resources,
    )


def test_omitted_cursor_requests_the_first_page() -> None:
    async def check() -> None:
        requests: list[str | None] = []
        async with Client(build_server(requests), mode=SPEC, cache=None) as client:
            page = await client.list_resources()
        assert requests == [None]
        assert [str(item.uri) for item in page.resources] == ["fixture://items/1", "fixture://items/2"]
        # More results follow: the next cursor is present, even though it's empty.
        assert page.next_cursor == ""
    asyncio.run(check())


def test_empty_cursor_requests_the_page_it_names() -> None:
    async def check() -> None:
        requests: list[str | None] = []
        async with Client(build_server(requests), mode=SPEC, cache=None) as client:
            page = await client.list_resources(cursor="")
        assert requests == [""]
        assert [str(item.uri) for item in page.resources] == ["fixture://items/3", "fixture://items/4"]
        assert page.next_cursor == "page-3"
    asyncio.run(check())


def test_traversal_continues_past_an_empty_cursor() -> None:
    async def check() -> None:
        requests: list[str | None] = []
        async with Client(build_server(requests), mode=SPEC, cache=None) as client:
            pages = [page async for page in pagination_client.iter_pages(client)]
        assert requests == [None, "", "page-3"]
        assert [item.name for page in pages for item in page.resources] == [item.name for item in ITEMS]
        # Servers MUST apply the same cacheScope to every page of one list request.
        assert {(page.ttl_ms, page.cache_scope) for page in pages} == {(TTL_MS, "public")}
    asyncio.run(check())


def test_empty_cursor_is_never_served_the_cached_first_page() -> None:
    async def check() -> None:
        requests: list[str | None] = []
        async with Client(build_server(requests), mode=SPEC) as client:
            first = await client.list_resources()
            second = await client.list_resources(cursor="")
            assert await client.list_resources() == first
        assert second.resources != first.resources
        # The cursor-less first page was cached; the "" page always reaches the server.
        assert requests == [None, ""]
    asyncio.run(check())
