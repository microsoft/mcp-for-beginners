"""Client response-cache behavior against the caching lesson's server."""

import asyncio
import importlib.util
import json
import subprocess
import sys
from pathlib import Path

import pytest
from mcp import Client, types
from mcp.client.caching import CacheConfig, InMemoryResponseCacheStore
from mcp.shared.exceptions import MCPError

SPEC = "2026-07-28"
LESSON = Path(__file__).resolve().parents[3] / "caching"
_spec = importlib.util.spec_from_file_location("caching_lesson_server", LESSON / "server.py")
lesson = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(lesson)


class Clock:
    """A wall clock the test advances by hand."""

    def __init__(self) -> None:
        self.now = 1_000.0

    def __call__(self) -> float:
        return self.now


async def read(client: Client, uri: str, **options: str) -> str:
    return (await client.read_resource(uri, **options)).contents[0].text


def test_list_hint_is_honored_until_it_expires() -> None:
    async def check() -> None:
        counters, clock = lesson.Counters(), Clock()
        server = lesson.build_server(counters)
        async with Client(server, mode=SPEC, cache=CacheConfig(clock=clock)) as client:
            page = await client.list_resources()
            assert (page.ttl_ms, page.cache_scope) == (lesson.CATALOG_TTL_MS, "public")
            assert page.result_type == "complete"
            await client.list_resources()
            clock.now += lesson.CATALOG_TTL_MS / 1000 - 1
            await client.list_resources()
            assert counters.lists == 1
            clock.now += 1
            await client.list_resources()
            assert counters.lists == 2
    asyncio.run(check())


def test_continuation_pages_skip_the_cache_and_stale_cursors_evict() -> None:
    async def check() -> None:
        counters = lesson.Counters()
        async with Client(lesson.build_server(counters), mode=SPEC) as client:
            first = await client.list_resources()
            assert first.next_cursor == lesson.SECOND_PAGE
            for _ in range(2):
                second = await client.list_resources(cursor=first.next_cursor)
                assert second.next_cursor is None
            assert counters.lists == 3
            with pytest.raises(MCPError) as error:
                await client.list_resources(cursor="catalog-v0:3")
            assert error.value.code == types.INVALID_PARAMS
            await client.list_resources()
            assert counters.lists == 5
    asyncio.run(check())


def test_zero_ttl_refresh_and_bypass() -> None:
    async def check() -> None:
        async with Client(lesson.build_server(lesson.Counters()), mode=SPEC) as client:
            live = [await read(client, lesson.STATUS_URI) for _ in range(2)]
            assert live == ["Live status (response 1)", "Live status (response 2)"]
            profile = lesson.PROFILE_URI
            assert await read(client, profile) == await read(client, profile)
            refreshed = await read(client, profile, cache_mode="refresh")
            assert refreshed.endswith("(response 4)")
            assert await read(client, profile) == refreshed
            bypassed = await read(client, profile, cache_mode="bypass")
            assert bypassed.endswith("(response 5)")
            assert await read(client, profile) == refreshed
    asyncio.run(check())


def test_partitions_isolate_private_entries_in_a_shared_store() -> None:
    async def check() -> None:
        counters = lesson.Counters()
        server = lesson.build_server(counters)
        store = InMemoryResponseCacheStore()

        def config(principal: str, share_public: bool = False) -> CacheConfig:
            return CacheConfig(
                store=store, partition=principal, target_id="cached-catalog",
                share_public=share_public,
            )

        async with Client(server, mode=SPEC, cache=config("alice")) as alice:
            await alice.list_resources()
            alice_profile = await read(alice, lesson.PROFILE_URI)
        async with Client(server, mode=SPEC, cache=config("bob")) as bob:
            await bob.list_resources()
            assert await read(bob, lesson.PROFILE_URI) != alice_profile
        assert counters.lists == 2

        async with Client(server, mode=SPEC, cache=config("carol", True)) as carol:
            await carol.list_resources()
            carol_item = await read(carol, "catalog://items/001")
            carol_profile = await read(carol, lesson.PROFILE_URI)
        async with Client(server, mode=SPEC, cache=config("dave", True)) as dave:
            await dave.list_resources()
            assert await read(dave, "catalog://items/001") == carol_item
            assert await read(dave, lesson.PROFILE_URI) != carol_profile
        assert counters.lists == 3
    asyncio.run(check())


def test_documented_caching_client() -> None:
    result = subprocess.run(
        [sys.executable, str(LESSON / "client.py")],
        capture_output=True, text=True, timeout=30, check=True,
    )
    output = json.loads(result.stdout)
    assert SPEC in output["supported_versions"]
    assert output["catalog"] == {"ttl_ms": lesson.CATALOG_TTL_MS, "cache_scope": "public"}
    assert output["item_reads"] == ["Item 001 (response 1)"] * 2
    assert output["live_reads"] == ["Live status (response 2)", "Live status (response 3)"]
    profile = "Profile for the signed-in user (response {})"
    assert output["profile_reads"] == [profile.format(n) for n in (4, 4, 5, 5)]
