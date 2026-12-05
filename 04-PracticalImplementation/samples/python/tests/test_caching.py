"""Client response-cache behavior against the caching lesson's server."""

import asyncio
import importlib.util
import json
import subprocess
import sys
from dataclasses import replace
from pathlib import Path

import pytest
from mcp import Client, types
from mcp.client.caching import CacheConfig, InMemoryResponseCacheStore
from mcp.server.subscriptions import InMemorySubscriptionBus
from mcp.shared.exceptions import MCPError
from mcp.shared.subscriptions import ResourcesListChanged, ResourceUpdated

SPEC = "2026-07-28"
EVENT_TIMEOUT_SECONDS = 5
LESSON = Path(__file__).resolve().parents[3] / "caching"
_spec = importlib.util.spec_from_file_location("caching_lesson_server", LESSON / "server.py")
lesson = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(lesson)
_client_spec = importlib.util.spec_from_file_location("caching_lesson_client", LESSON / "client.py")
cache_client = importlib.util.module_from_spec(_client_spec)
_client_spec.loader.exec_module(cache_client)
AUTHORIZATION = cache_client.AuthorizationContext(
    issuer="https://issuer.example",
    subject="alice",
    tenant="team-a",
    audience="https://catalog.example/mcp",
    scopes=frozenset({"profile:read", "profile:private"}),
    credential_id="fixture-credential-1",
    policy_revision="fixture-policy-1",
)


class Clock:
    """A wall clock the test advances by hand."""

    def __init__(self) -> None:
        self.now = 1_000.0

    def __call__(self) -> float:
        return self.now


async def read(client: Client, uri: str, **options: str) -> str:
    return (await client.read_resource(uri, **options)).contents[0].text


def served(counters: lesson.Counters, method: str, key: str | None = None) -> int:
    """Count requests that reached the server for one method and cursor or URI."""
    return counters.requests.count((method, key))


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
            context = replace(
                AUTHORIZATION, subject=principal, credential_id=f"fixture-{principal}",
            )
            return CacheConfig(
                store=store, partition=context.cache_partition(), target_id="cached-catalog",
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


@pytest.mark.parametrize("change", [
    {"scopes": frozenset({"profile:read"})},
    {"credential_id": "fixture-credential-2"},
    {"policy_revision": "fixture-policy-2"},
    {"tenant": "team-b"},
], ids=["reduced-scopes", "rotated-credential", "changed-policy", "different-tenant"])
def test_same_subject_cannot_reuse_private_results_after_context_changes(
    change: dict[str, str | frozenset[str]],
) -> None:
    async def check() -> None:
        counters = lesson.Counters()
        server = lesson.build_server(counters)
        store = InMemoryResponseCacheStore()

        def config(context: cache_client.AuthorizationContext) -> CacheConfig:
            return CacheConfig(
                store=store, partition=context.cache_partition(), target_id="cached-catalog",
                share_public=True,
            )

        async with Client(server, mode=SPEC, cache=config(AUTHORIZATION)) as original:
            original_profile = await read(original, lesson.PROFILE_URI)
        async with Client(server, mode=SPEC, cache=config(replace(AUTHORIZATION))) as same:
            assert await read(same, lesson.PROFILE_URI) == original_profile
        assert counters.reads == 1

        changed_context = replace(AUTHORIZATION, **change)
        async with Client(server, mode=SPEC, cache=config(changed_context)) as changed:
            changed_profile = await read(changed, lesson.PROFILE_URI)
            assert changed_profile != original_profile
            assert await read(changed, lesson.PROFILE_URI) == changed_profile
        assert counters.reads == 2
    asyncio.run(check())


def test_cold_warm_and_expired_reads_count_server_requests() -> None:
    async def check() -> None:
        counters, clock = lesson.Counters(), Clock()
        item = "catalog://items/001"
        async with Client(lesson.build_server(counters), mode=SPEC, cache=CacheConfig(clock=clock)) as client:
            cold = await read(client, item)
            assert served(counters, "resources/read", item) == 1
            clock.now += lesson.ITEM_TTL_MS / 1000 - 1
            assert await read(client, item) == cold
            assert served(counters, "resources/read", item) == 1
            clock.now += 1
            # Expiry alone sends nothing: a TTL isn't a polling interval.
            assert served(counters, "resources/read", item) == 1
            expired = await read(client, item)
            assert expired != cold
            assert served(counters, "resources/read", item) == 2
            assert await read(client, item) == expired
        assert counters.requests == [("resources/read", item)] * 2
    asyncio.run(check())


def test_each_distinct_cursor_reaches_the_server() -> None:
    async def check() -> None:
        counters = lesson.Counters()
        async with Client(lesson.build_server(counters), mode=SPEC) as client:
            first = await client.list_resources()
            assert await client.list_resources() == first
            second = await client.list_resources(cursor=first.next_cursor)
            await client.list_resources(cursor=first.next_cursor)
            # An empty cursor is still a cursor, so the cached first page isn't served for it.
            with pytest.raises(MCPError) as error:
                await client.list_resources(cursor="")
            assert error.value.code == types.INVALID_PARAMS
        assert first.cache_scope == second.cache_scope == "public"
        assert counters.requests == [
            ("resources/list", None),
            ("resources/list", lesson.SECOND_PAGE),
            ("resources/list", lesson.SECOND_PAGE),
            ("resources/list", ""),
        ]
    asyncio.run(check())


def test_caller_switch_never_serves_another_contexts_private_entry() -> None:
    async def check() -> None:
        counters = lesson.Counters()
        store = InMemoryResponseCacheStore()

        def client_for(principal: str) -> Client:
            context = replace(AUTHORIZATION, subject=principal, credential_id=f"fixture-{principal}")
            # One target, two callers: the server answers for whoever its middleware resolved.
            cache = CacheConfig(
                store=store, partition=context.cache_partition(), target_id="cached-catalog",
            )
            return Client(lesson.build_server(counters, caller=principal), mode=SPEC, cache=cache)

        async with client_for("alice") as alice:
            alice_profile = await read(alice, lesson.PROFILE_URI)
            assert await read(alice, lesson.PROFILE_URI) == alice_profile
        assert alice_profile == "Profile for alice (response 1)"
        async with client_for("bob") as bob:
            bob_profile = await read(bob, lesson.PROFILE_URI)
            assert bob_profile == "Profile for bob (response 2)"
            assert await read(bob, lesson.PROFILE_URI) == bob_profile
        async with client_for("alice") as alice_again:
            assert await read(alice_again, lesson.PROFILE_URI) == alice_profile
        assert served(counters, "resources/read", lesson.PROFILE_URI) == 2
    asyncio.run(check())


def test_list_changed_invalidates_a_fresh_entry_once() -> None:
    async def check() -> None:
        counters, bus = lesson.Counters(), InMemorySubscriptionBus()
        item = "catalog://items/001"
        async with Client(lesson.build_server(counters, bus=bus), mode=SPEC) as client:
            await client.list_resources()
            await read(client, item)
            async with client.listen(resources_list_changed=True) as stream:
                await client.list_resources()
                assert served(counters, "resources/list") == 1
                await bus.publish(ResourcesListChanged())
                event = await asyncio.wait_for(anext(stream), EVENT_TIMEOUT_SECONDS)
                assert isinstance(event, ResourcesListChanged)
                # The SDK evicted the fresh entry before handing over the event.
                for _ in range(3):
                    await client.list_resources()
                assert served(counters, "resources/list") == 2
                # A list change doesn't evict resource contents.
                await read(client, item)
                assert served(counters, "resources/read", item) == 1
    asyncio.run(check())


def test_resource_updated_invalidates_only_that_uri() -> None:
    async def check() -> None:
        counters, bus = lesson.Counters(), InMemorySubscriptionBus()
        changed, unchanged = "catalog://items/001", "catalog://items/002"
        async with Client(lesson.build_server(counters, bus=bus), mode=SPEC) as client:
            before = [await read(client, changed), await read(client, unchanged)]
            async with client.listen(resource_subscriptions=[changed]) as stream:
                await bus.publish(ResourceUpdated(uri=changed))
                event = await asyncio.wait_for(anext(stream), EVENT_TIMEOUT_SECONDS)
                assert event == ResourceUpdated(uri=changed)
                after = [await read(client, changed), await read(client, unchanged)]
                assert await read(client, changed) == after[0]
        assert after[0] != before[0]
        assert after[1] == before[1]
        assert (served(counters, "resources/read", changed), served(counters, "resources/read", unchanged)) == (2, 1)
    asyncio.run(check())


def test_prompt_prefix_stability_is_measured_separately_from_cache_hits() -> None:
    async def check() -> None:
        counters, clock, bus = lesson.Counters(), Clock(), InMemorySubscriptionBus()
        server = lesson.build_server(counters, bus=bus)
        async with Client(server, mode=SPEC, cache=CacheConfig(clock=clock)) as client:

            async def turn() -> tuple[bool, str, str]:
                """One model turn: was the first page a cache hit, and which prefixes result?"""
                before = served(counters, "resources/list")
                resources = await cache_client.full_catalog(client)
                hit = served(counters, "resources/list") == before
                stable = cache_client.catalog_prompt_prefix(resources)
                # Anti-pattern: a fetch timestamp changes the prefix on every turn.
                volatile = f"Catalog fetched at {clock.now}\n{stable}"
                return hit, stable, volatile

            turns = [await turn()]  # cold
            clock.now += 1
            turns.append(await turn())  # warm
            clock.now += lesson.CATALOG_TTL_MS / 1000
            turns.append(await turn())  # expired
            async with client.listen(resources_list_changed=True) as stream:
                await bus.publish(ResourcesListChanged())
                await asyncio.wait_for(anext(stream), EVENT_TIMEOUT_SECONDS)
                clock.now += 1
                turns.append(await turn())  # invalidated by the list change
                clock.now += 1
                turns.append(await turn())  # warm again
        hits = [hit for hit, _, _ in turns]
        assert hits == [False, True, False, False, True]
        # Catalog-cache hit rate: 2 of 5 first-page reads.
        assert sum(hits) / len(hits) == 0.4
        # Prompt-prefix stability: one prefix across all five turns, hit or miss.
        stable_prefixes = {stable for _, stable, _ in turns}
        assert len(stable_prefixes) == 1
        listed = json.loads(stable_prefixes.pop().split("\n", 1)[1])
        assert [entry["uri"] for entry in listed] == [str(r.uri) for r in lesson.RESOURCES]
        # The volatile prefix changes on every turn, even on the two cache hits.
        assert len({volatile for _, _, volatile in turns}) == 5
    asyncio.run(check())


def test_mrtr_results_and_seeded_retries_are_never_cached() -> None:
    async def check() -> None:
        counters = lesson.Counters()
        prompts: list[str] = []

        async def choose_csv(_context: object, params: types.ElicitRequestParams) -> types.ElicitResult:
            prompts.append(params.message)
            return types.ElicitResult(action="accept", content={"format": "csv"})

        server = lesson.build_server(counters)
        async with Client(server, mode=SPEC, elicitation_callback=choose_csv) as client:
            # Each read is an input_required round, then a retry that carries the answer.
            first = await read(client, lesson.REPORT_URI)
            second = await read(client, lesson.REPORT_URI)
            assert served(counters, "resources/read", lesson.REPORT_URI) == 4
            assert prompts == ["Choose an export format."] * 2
            seeded = await client.read_resource(
                lesson.REPORT_URI,
                input_responses={"format": types.ElicitResult(action="accept", content={"format": "json"})},
                request_state=lesson.REPORT_STATE,
            )
            assert served(counters, "resources/read", lesson.REPORT_URI) == 5
            third = await read(client, lesson.REPORT_URI)
            assert served(counters, "resources/read", lesson.REPORT_URI) == 7
        assert first == "Report for the signed-in user as csv (response 2)"
        assert second == "Report for the signed-in user as csv (response 4)"
        # The server marked the result cacheable; the client still mustn't cache an MRTR retry.
        assert (seeded.ttl_ms, seeded.cache_scope) == (lesson.REPORT_TTL_MS, "private")
        assert seeded.contents[0].text == "Report for the signed-in user as json (response 5)"
        assert third == "Report for the signed-in user as csv (response 7)"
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
