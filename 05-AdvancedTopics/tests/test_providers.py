"""Test real SDK request shapes using mocks, without cloud credentials."""

import asyncio
import json
import time
from types import SimpleNamespace
from unittest.mock import AsyncMock, MagicMock

import pytest
import httpx2
from azure.core.credentials import AccessToken
from mcp import Client
from openai import AsyncOpenAI

from advanced_server import create_server
from foundry_bridge import run_agent
from generation_server import create_server as generation_server, get_bearer_token_provider
from debate import debate
from ml_server import create_server as ml_server
from azure.ai.ml import command, MLClient


def test_direct_generation_presets_and_provider_errors():
    async def scenario():
        provider = AsyncMock(spec=AsyncOpenAI)
        provider.responses = SimpleNamespace(
            create=AsyncMock(return_value=SimpleNamespace(status="completed", output_text="An explanation"))
        )
        async with Client(generation_server(provider, "deployment-from-environment"), mode="2026-07-28") as client:
            for task, effort, output_limit in (
                ("extract", "none", 256),
                ("explain", "low", 512),
                ("brainstorm", "medium", 768),
            ):
                result = await client.call_tool("generate", {"text": "MCP", "task": task})
                assert result.structured_content == {"result": "An explanation"}
                args = provider.responses.create.call_args.kwargs
                assert args["model"] == "deployment-from-environment"
                assert args["reasoning"] == {"effort": effort}
                assert args["max_output_tokens"] == output_limit
                assert "temperature" not in args
            assert (await client.call_tool("generate", {"text": "", "task": "extract"})).is_error
            provider.responses.create.return_value = SimpleNamespace(status="incomplete", output_text="")
            assert (await client.call_tool("generate", {"text": "MCP"})).is_error
            provider.responses.create.side_effect = RuntimeError("Provider unavailable")
            assert (await client.call_tool("generate", {"text": "MCP"})).is_error

    asyncio.run(scenario())


def test_real_openai_sdk_with_async_entra_credential():
    async def scenario():
        credential = SimpleNamespace(
            get_token=AsyncMock(return_value=AccessToken("test-token-not-a-secret", int(time.time()) + 3600))
        )
        requests = []

        def respond(request):
            requests.append(request)
            assert request.headers["Authorization"] == "Bearer test-token-not-a-secret"
            body = json.loads(request.content)
            assert body["model"] == "configured-deployment"
            assert body["reasoning"] == {"effort": "none"}
            assert body["max_output_tokens"] == 256
            assert "temperature" not in body
            return httpx2.Response(200, json={
                "id": "response-test", "object": "response", "created_at": 1,
                "status": "completed", "model": "configured-deployment",
                "output": [{"id": "message-test", "type": "message", "role": "assistant", "status": "completed",
                            "content": [{"type": "output_text", "text": "Provider answer", "annotations": []}]}],
            })

        token = get_bearer_token_provider(credential, "https://ai.azure.com/.default")
        async with AsyncOpenAI(
            base_url="https://foundry.example/openai/v1/", api_key=token,
            http_client=httpx2.AsyncClient(transport=httpx2.MockTransport(respond)),
        ) as provider:
            async with Client(generation_server(provider, "configured-deployment"), mode="2026-07-28") as client:
                result = await client.call_tool("generate", {"text": "MCP", "task": "extract"})
                assert not result.is_error
                assert result.structured_content == {"result": "Provider answer"}
        assert len(requests) == 1
        credential.get_token.assert_awaited_once()

    asyncio.run(scenario())


@pytest.mark.parametrize("approval", ["yes", "no"])
def test_foundry_function_bridge_approval_and_cleanup(approval):
    async def scenario():
        project = MagicMock()
        project.agents.create_version.return_value = SimpleNamespace(name="test-agent", version="1")
        responses = project.get_openai_client.return_value.__enter__.return_value
        responses.conversations.create.return_value = SimpleNamespace(id="test-conversation")
        responses.responses.create.side_effect = [
            SimpleNamespace(
                status="completed",
                output=[SimpleNamespace(type="function_call", name="route_query", arguments='{"topic":"weather"}', call_id="c1")],
            ),
            SimpleNamespace(status="completed", output=[], output_text="A cited answer"),
        ]
        async with Client(create_server(), mode="2026-07-28") as client:
            answer = await run_agent(project, client, "configured-deployment", lambda _: approval)
        assert answer == "A cited answer"
        definition = project.agents.create_version.call_args.kwargs["definition"]
        project.get_openai_client.assert_called_once_with()
        assert responses.responses.create.call_args.kwargs["extra_body"] == {
            "agent_reference": {"type": "agent_reference", "name": "test-agent", "version": "1"}
        }
        assert definition.model == "configured-deployment"
        assert [tool.name for tool in definition.tools] == ["route_query"]
        submitted = responses.responses.create.call_args.kwargs["input"][0]
        assert submitted["call_id"] == "c1"
        if approval == "yes":
            assert json.loads(submitted["output"])["source"] == "weather"
        else:
            assert "Denied" in submitted["output"]
        responses.conversations.delete.assert_called_once_with(conversation_id="test-conversation")
        project.agents.delete_version.assert_called_once_with(agent_name="test-agent", agent_version="1")

    asyncio.run(scenario())


def test_foundry_rejects_unadvertised_tool_and_cleans_up():
    async def scenario():
        project = MagicMock()
        project.agents.create_version.return_value = SimpleNamespace(name="test-agent", version="1")
        responses = project.get_openai_client.return_value.__enter__.return_value
        responses.conversations.create.return_value = SimpleNamespace(id="test-conversation")
        responses.responses.create.return_value = SimpleNamespace(
            status="completed",
            output=[SimpleNamespace(type="function_call", name="delete_everything", arguments="{}", call_id="c1")],
        )
        async with Client(create_server(), mode="2026-07-28") as client:
            with pytest.raises(ValueError, match="allowlist"):
                await run_agent(project, client, "configured-deployment", lambda _: "yes")
        responses.conversations.delete.assert_called_once()
        project.agents.delete_version.assert_called_once()

    asyncio.run(scenario())


def test_azure_ml_uses_configured_entities_and_surfaces_failures():
    async def scenario():
        provider = MagicMock(spec=MLClient)
        provider.models.get.return_value = SimpleNamespace(name="configured-model", version="7", id="model-id")
        provider.jobs.create_or_update.return_value = SimpleNamespace(name="job-1", status="Queued", id="job-id")
        job = command(command="echo curriculum", environment="azureml:reviewed-environment:1", compute="cpu-cluster")
        async with Client(ml_server(provider, job, "configured-model", "7"), mode="2026-07-28") as client:
            result = await client.call_tool("model_metadata")
            assert result.structured_content == {"name": "configured-model", "version": "7", "id": "model-id"}
            result = await client.call_tool("submit_pipeline")
            assert result.structured_content["status"] == "Queued"
            provider.jobs.create_or_update.assert_called_once_with(job)
            provider.models.get.assert_called_once_with(name="configured-model", version="7")
            provider.jobs.create_or_update.side_effect = RuntimeError("Azure unavailable")
            assert (await client.call_tool("submit_pipeline")).is_error

    asyncio.run(scenario())


def test_debate_shares_evidence_not_agent_history():
    async def scenario():
        calls = []

        async def respond(**kwargs):
            calls.append(kwargs)
            return SimpleNamespace(status="completed", output_text=f"response-{len(calls)}")

        provider = AsyncMock(spec=AsyncOpenAI)
        provider.responses = SimpleNamespace(create=AsyncMock(side_effect=respond))
        async with Client(create_server(), mode="2026-07-28") as client:
            result = await debate(provider, client, "configured-deployment", "Weather observations never become stale")
            assert result == {"for": "response-1", "against": "response-2", "verdict": "response-3"}
            assert len(calls) == 3
            assert calls[0]["input"] == calls[1]["input"]
            assert "Argue for" in calls[0]["instructions"]
            assert "Argue against" in calls[1]["instructions"]
            assert "response-1" in calls[2]["input"] and "response-2" in calls[2]["input"]
            assert [call["max_output_tokens"] for call in calls] == [400, 400, 500]
            provider.responses.create.side_effect = RuntimeError("Provider unavailable")
            with pytest.raises(ExceptionGroup):
                await debate(provider, client, "configured-deployment", "claim")

    asyncio.run(scenario())
