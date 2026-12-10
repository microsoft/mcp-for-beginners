"""Verify the provider adapter through its real HTTP client, without Azure calls."""

from types import SimpleNamespace
from unittest.mock import AsyncMock

import httpx2 as httpx
import pytest
from azure.core.exceptions import ClientAuthenticationError
from azure.identity.aio import DefaultAzureCredential

from retail import DIMENSIONS, FoundryEmbedder, Settings, UnavailableError


@pytest.mark.anyio
async def test_default_async_credential_initializes_with_declared_dependencies():
    async with DefaultAzureCredential():
        pass


@pytest.mark.anyio
async def test_embeddings_uses_deployment_and_separate_provider_audience():
    credential = SimpleNamespace(get_token=AsyncMock(return_value=SimpleNamespace(token="synthetic-test-token")))
    vector = [1.0] + [0.0] * (DIMENSIONS - 1)

    async def handler(request):
        import json
        assert str(request.url) == "https://example.openai.azure.com/openai/v1/embeddings"
        assert request.headers["authorization"] == "Bearer synthetic-test-token"
        assert json.loads(request.content) == {
            "model": "my-deployment", "input": "rain", "dimensions": DIMENSIONS,
        }
        return httpx.Response(200, json={"data": [{"embedding": vector}]})

    async with httpx.AsyncClient(transport=httpx.MockTransport(handler)) as client:
        result = await FoundryEmbedder(
            "https://example.openai.azure.com", "my-deployment", credential, client,
        ).embed("rain")
    assert result == vector
    credential.get_token.assert_awaited_once_with("https://cognitiveservices.azure.com/.default")


@pytest.mark.anyio
async def test_provider_http_failure_is_explicit_and_redacted():
    credential = SimpleNamespace(get_token=AsyncMock(return_value=SimpleNamespace(token="synthetic")))

    async def handler(request):
        return httpx.Response(429, json={"error": "private provider detail"})

    async with httpx.AsyncClient(transport=httpx.MockTransport(handler)) as client:
        with pytest.raises(UnavailableError, match="^Embedding provider unavailable$"):
            await FoundryEmbedder(
                "https://example.openai.azure.com", "deployment", credential, client,
            ).embed("rain")


@pytest.mark.anyio
async def test_provider_authentication_failure_is_redacted_before_http():
    credential = SimpleNamespace(get_token=AsyncMock(side_effect=ClientAuthenticationError("private identity")))
    async with httpx.AsyncClient() as client:
        with pytest.raises(UnavailableError, match="^Embedding provider unavailable$"):
            await FoundryEmbedder(
                "https://example.openai.azure.com", "deployment", credential, client,
            ).embed("rain")


@pytest.mark.anyio
async def test_malformed_provider_data_is_not_a_success():
    credential = SimpleNamespace(get_token=AsyncMock(return_value=SimpleNamespace(token="synthetic")))

    async def handler(request):
        return httpx.Response(200, json={"data": [{"embedding": [1.0]}]})

    async with httpx.AsyncClient(transport=httpx.MockTransport(handler)) as client:
        with pytest.raises(UnavailableError, match="^Embedding provider returned an invalid vector$"):
            await FoundryEmbedder(
                "https://example.openai.azure.com", "deployment", credential, client,
            ).embed("rain")


@pytest.mark.parametrize("endpoint", [
    "http://example.openai.azure.com", "https://user:pass@example.com",
    "https://example.com/projects/test", "https://example.com?token=private",
])
def test_invalid_endpoint_fails_before_network(monkeypatch, endpoint):
    monkeypatch.setenv("DATABASE_URL", "postgresql://example")
    monkeypatch.setenv("ALLOWED_STORES", "seattle")
    monkeypatch.setenv("AZURE_OPENAI_ENDPOINT", endpoint)
    with pytest.raises(ValueError, match="HTTPS"):
        Settings.from_env()
