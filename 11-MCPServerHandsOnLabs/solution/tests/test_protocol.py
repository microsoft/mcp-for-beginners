"""Exercise official SDK discovery, tool routing, validation, and MRTR."""

import json

import pytest
from mcp import Client, types
from mcp.client.session import ClientSession

import client as sample_client
from retail import Principal
from server import create_server
from tests.fakes import FakeEmbedder, FakeRepository

pytestmark = pytest.mark.anyio
REPORT = {"start": "2026-01-01", "end": "2027-01-01"}


async def discover(client: Client) -> types.DiscoverResult:
    raw = await client.session.send_discover("2026-07-28")
    result = types.DiscoverResult.model_validate(raw)
    client.session.adopt(result)
    assert client.session.protocol_version == "2026-07-28"
    return result


async def test_sample_client_sends_discovery_despite_fixed_mode_cache(monkeypatch, capsys):
    server = create_server(FakeRepository(), FakeEmbedder(), Principal(frozenset({"seattle"})))
    versions = []
    send_discover = ClientSession.send_discover

    async def record_discovery(session, version):
        versions.append(version)
        return await send_discover(session, version)

    monkeypatch.setattr(ClientSession, "send_discover", record_discovery)
    monkeypatch.setattr(sample_client, "Client", lambda parameters, **kwargs: Client(server, **kwargs))
    await sample_client.main()
    discovery, report = [json.loads(line) for line in capsys.readouterr().out.splitlines()]
    assert versions == ["2026-07-28"]
    assert "2026-07-28" in discovery["supportedVersions"]
    assert report["structuredContent"]["store_id"] == "seattle"


async def test_discovery_all_tools_and_search_modes():
    repository, embedder = FakeRepository(), FakeEmbedder()
    server = create_server(repository, embedder, Principal(frozenset({"seattle"})))
    async with Client(server, mode="2026-07-28") as client:
        discovery = await discover(client)
        assert discovery.result_type == "complete"
        first = await client.list_tools(cache_mode="reload")
        second = await client.list_tools(cache_mode="reload")
        assert [x.name for x in first.tools] == [x.name for x in second.tools]
        assert {x.name for x in first.tools} == {
            "health", "schema", "sales_summary", "search_products", "recommend_products",
        }
        cases = [
            ("health", {"store_id": "seattle"}, "database"),
            ("schema", {"store_id": "seattle"}, "columns"),
            ("sales_summary", {"store_id": "seattle", **REPORT}, "rows"),
            ("search_products", {"store_id": "seattle", "query": "rain"}, "products"),
            ("search_products", {"store_id": "seattle", "query": "rain", "mode": "hybrid"}, "products"),
            ("recommend_products", {"store_id": "seattle", "product_id": 1}, "products"),
        ]
        for name, arguments, key in cases:
            result = await client.call_tool(name, arguments)
            assert not result.is_error, result
            assert result.model_dump(by_alias=True)["resultType"] == "complete"
            assert result.structured_content[key]
            if name == "recommend_products":
                assert all(row["product_id"] != 1 for row in result.structured_content["products"])
    assert embedder.calls == ["rain", "rain"]
    assert ("search", "seattle", "rain", 5, "hybrid") in repository.calls


async def test_mrtr_manual_round_trip_and_reauthorization():
    repository = FakeRepository()
    server = create_server(repository, FakeEmbedder(), Principal(frozenset({"seattle"})))
    async with Client(server, mode="2026-07-28") as client:
        await discover(client)
        pending = await client.session.call_tool("sales_summary", REPORT, allow_input_required=True)
        assert isinstance(pending, types.InputRequiredResult)
        request = pending.model_dump(by_alias=True)["inputRequests"]["store"]
        assert request["method"] == "elicitation/create"
        assert request["params"]["requestedSchema"]["type"] == "object"
        assert repository.calls == []
        accepted = await client.session.call_tool(
            "sales_summary", REPORT,
            input_responses={"store": types.ElicitResult(action="accept", content={"store_id": "seattle"})},
            request_state=pending.request_state,
        )
        assert not accepted.is_error
        denied = await client.session.call_tool(
            "sales_summary", REPORT,
            input_responses={"store": types.ElicitResult(action="accept", content={"store_id": "redmond"})},
        )
        assert denied.is_error
        assert len(repository.calls) == 1


async def test_high_level_client_drives_mrtr_to_completion():
    repository = FakeRepository()
    server = create_server(repository, FakeEmbedder(), Principal(frozenset({"seattle"})))
    questions = []

    async def choose_store(context, params):
        questions.append(params)
        return types.ElicitResult(action="accept", content={"store_id": "seattle"})

    async with Client(
        server, mode="2026-07-28", elicitation_callback=choose_store,
    ) as client:
        await discover(client)
        result = await client.call_tool("sales_summary", REPORT)
        assert not result.is_error
        assert result.structured_content["store_id"] == "seattle"
    assert len(questions) == 1
    assert len(repository.calls) == 1


@pytest.mark.parametrize("action", ["decline", "cancel"])
async def test_mrtr_cancellation_does_not_query(action):
    repository = FakeRepository()
    server = create_server(repository, FakeEmbedder(), Principal(frozenset({"seattle"})))
    async with Client(server, mode="2026-07-28") as client:
        await discover(client)
        result = await client.session.call_tool(
            "sales_summary", REPORT, input_responses={"store": types.ElicitResult(action=action)},
        )
        assert result.is_error
        assert repository.calls == []


@pytest.mark.parametrize("name,arguments", [
    ("sales_summary", {**REPORT, "store_id": "redmond"}),
    ("sales_summary", {"store_id": "seattle", "start": "2026-06-02", "end": "2026-06-01"}),
    ("sales_summary", {"store_id": "seattle", "start": "2024-01-01", "end": "2027-01-01"}),
    ("search_products", {"store_id": "seattle", "query": "rain", "limit": 51}),
    ("search_products", {"store_id": "seattle", "query": "", "limit": 1}),
    ("search_products", {"store_id": "redmond", "query": "rain"}),
    ("schema", {"store_id": "redmond"}),
    ("health", {"store_id": "redmond"}),
    ("recommend_products", {"store_id": "redmond", "product_id": 1}),
    ("recommend_products", {"store_id": "seattle", "product_id": 0}),
])
async def test_invalid_or_unauthorized_requests_do_not_touch_dependencies(name, arguments):
    repository, embedder = FakeRepository(), FakeEmbedder()
    server = create_server(repository, embedder, Principal(frozenset({"seattle"})))
    async with Client(server, mode="2026-07-28") as client:
        await discover(client)
        result = await client.call_tool(name, arguments)
        assert result.is_error
    assert repository.calls == []
    assert embedder.calls == []


async def test_external_failure_is_an_error_not_an_empty_report():
    repository = FakeRepository()
    repository.fail = True
    server = create_server(repository, FakeEmbedder(), Principal(frozenset({"seattle"})))
    async with Client(server, mode="2026-07-28") as client:
        await discover(client)
        result = await client.call_tool("sales_summary", {"store_id": "seattle", **REPORT})
        assert result.is_error
        assert "Database request failed" in result.content[0].text
