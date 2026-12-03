"""Bounded retail data access, shared by the MCP tools and ingestion."""

import json
import logging
import math
import os
from collections.abc import AsyncIterator
from contextlib import asynccontextmanager
from dataclasses import dataclass
from datetime import date
from typing import Any, Literal, Protocol
from urllib.parse import urlparse

import asyncpg
import httpx2 as httpx
from azure.core.exceptions import AzureError
from azure.identity.aio import DefaultAzureCredential

logger = logging.getLogger("retail")
DIMENSIONS = 1536
SearchMode = Literal["semantic", "hybrid"]


class UnavailableError(RuntimeError):
    """An external dependency failed without exposing its private details."""


def vector_literal(values: list[float]) -> str:
    """Validate a provider vector before passing it as a SQL value."""
    if len(values) != DIMENSIONS or not all(math.isfinite(x) for x in values):
        raise ValueError(f"Expected {DIMENSIONS} finite embedding values")
    if not any(values):
        raise ValueError("A cosine-search embedding must not be a zero vector")
    return json.dumps(values, allow_nan=False)


@dataclass(frozen=True)
class Principal:
    """Trusted authorization configuration for one local stdio process."""

    stores: frozenset[str]

    def authorize(self, store_id: str) -> None:
        """Recheck the requested store on every operation."""
        if store_id not in self.stores:
            raise PermissionError("Store access denied")


class Repository(Protocol):
    """The database boundary used by the tools."""

    async def schema(self, store_id: str) -> list[dict[str, Any]]: ...
    async def sales(self, store_id: str, start: date, end: date) -> list[dict[str, Any]]: ...
    async def search(
        self, store_id: str, vector: list[float], query: str, limit: int,
        mode: SearchMode, exclude_product: int = -1,
    ) -> list[dict[str, Any]]: ...
    async def product_vector(self, store_id: str, product_id: int) -> list[float]: ...
    async def health(self, store_id: str) -> list[dict[str, Any]]: ...


class Embedder(Protocol):
    """The provider boundary used by search and ingestion."""

    async def embed(self, text: str) -> list[float]: ...


@dataclass(frozen=True)
class Settings:
    """Fail-fast local process settings; no implicit privileged identity."""

    database_url: str
    principal: Principal
    endpoint: str
    deployment: str

    @classmethod
    def from_env(cls) -> "Settings":
        """Read environment supplied by the operator or the host."""
        database_url = os.environ["DATABASE_URL"]
        stores = frozenset(s.strip() for s in os.environ["ALLOWED_STORES"].split(",") if s.strip())
        if not database_url or not stores:
            raise ValueError("DATABASE_URL and ALLOWED_STORES must be nonempty")
        if int(os.environ.get("EMBEDDING_DIMENSIONS", str(DIMENSIONS))) != DIMENSIONS:
            raise ValueError("EMBEDDING_DIMENSIONS must match schema.sql (1536)")
        endpoint = os.environ.get("AZURE_OPENAI_ENDPOINT", "").rstrip("/")
        if endpoint:
            parsed = urlparse(endpoint)
            if (
                parsed.scheme != "https"
                or not parsed.hostname
                or parsed.path not in ("", "/")
                or parsed.username
                or parsed.password
                or parsed.query
                or parsed.fragment
                or parsed.port not in (None, 443)
            ):
                raise ValueError("Use an HTTPS Azure OpenAI resource endpoint without a path")
        return cls(
            database_url, Principal(stores), endpoint,
            os.environ.get("AZURE_OPENAI_EMBEDDING_DEPLOYMENT", ""),
        )


class FoundryEmbedder:
    """Call the Azure OpenAI embeddings v1 API using a separate Entra token."""

    def __init__(
        self, endpoint: str, deployment: str,
        credential: DefaultAzureCredential, client: httpx.AsyncClient,
    ) -> None:
        self.endpoint = endpoint
        self.deployment = deployment
        self.credential = credential
        self.client = client

    async def embed(self, text: str) -> list[float]:
        """Vectorize with the configured deployment; never substitute fake vectors."""
        if not self.endpoint or not self.deployment:
            raise UnavailableError("Configure the embedding endpoint and deployment first")
        try:
            token = await self.credential.get_token("https://cognitiveservices.azure.com/.default")
            response = await self.client.post(
                f"{self.endpoint}/openai/v1/embeddings",
                headers={"Authorization": f"Bearer {token.token}"},
                json={"model": self.deployment, "input": text, "dimensions": DIMENSIONS},
            )
            response.raise_for_status()
        except (httpx.HTTPError, AzureError) as exc:
            logger.error("embedding_request_failed kind=%s", type(exc).__name__)
            raise UnavailableError("Embedding provider unavailable") from exc
        try:
            values = [float(x) for x in response.json()["data"][0]["embedding"]]
            vector_literal(values)
        except (KeyError, IndexError, TypeError, ValueError) as exc:
            logger.error("embedding_response_invalid kind=%s", type(exc).__name__)
            raise UnavailableError("Embedding provider returned an invalid vector") from exc
        return values


SALES_SQL = """
SELECT p.name, sum(i.quantity)::bigint AS units,
       sum(i.quantity * i.unit_price)::text AS revenue
FROM retail.sale_items i
JOIN retail.sales s USING (store_id, sale_id)
JOIN retail.products p USING (store_id, product_id)
WHERE s.store_id = $1 AND s.sold_on >= $2 AND s.sold_on < $3
GROUP BY p.product_id, p.name
ORDER BY sum(i.quantity * i.unit_price) DESC, p.product_id
LIMIT 50
"""

SEARCH_SQL = """
SELECT p.product_id, p.name, p.description,
       1 - (e.embedding <=> $2::text::vector) AS similarity
FROM retail.products p
JOIN retail.product_embeddings e USING (store_id, product_id)
WHERE p.store_id = $1 AND p.product_id <> $5
ORDER BY
  CASE WHEN $4::boolean THEN
    0.7 * (1 - (e.embedding <=> $2::text::vector)) +
    0.3 * ts_rank_cd(to_tsvector('english', p.description),
                    plainto_tsquery('english', $3))
  ELSE 1 - (e.embedding <=> $2::text::vector) END DESC,
  p.product_id
LIMIT $6
"""

SCHEMA_SQL = """
SELECT table_name, column_name, data_type
FROM information_schema.columns
WHERE table_schema = 'retail'
ORDER BY table_name, ordinal_position
"""


class PostgresRepository:
    """Parameterize values and scope pooled connections to one transaction."""

    def __init__(self, pool: asyncpg.Pool) -> None:
        self.pool = pool

    @asynccontextmanager
    async def connection(self, store_id: str) -> AsyncIterator[asyncpg.Connection]:
        """Keep tenant context local, including on failure or cancellation."""
        async with self.pool.acquire() as connection:
            async with connection.transaction(readonly=True):
                await connection.execute(
                    "SELECT set_config('app.store_id', $1, true)", store_id,
                )
                yield connection

    async def _fetch(self, store_id: str, sql: str, *args: Any) -> list[dict[str, Any]]:
        try:
            async with self.connection(store_id) as connection:
                return [dict(row) for row in await connection.fetch(sql, *args)]
        except (asyncpg.PostgresError, OSError, TimeoutError) as exc:
            logger.error("database_request_failed kind=%s", type(exc).__name__)
            raise UnavailableError("Database request failed") from exc

    async def schema(self, store_id: str) -> list[dict[str, Any]]:
        """Expose metadata visible to the restricted database role."""
        return await self._fetch(store_id, SCHEMA_SQL)

    async def sales(self, store_id: str, start: date, end: date) -> list[dict[str, Any]]:
        """Run a bounded read-only aggregate, not caller-provided SQL."""
        return await self._fetch(store_id, SALES_SQL, store_id, start, end)

    async def search(
        self, store_id: str, vector: list[float], query: str, limit: int,
        mode: SearchMode, exclude_product: int = -1,
    ) -> list[dict[str, Any]]:
        """Rank authorized products; the query remains a bound value."""
        return await self._fetch(
            store_id, SEARCH_SQL, store_id, vector_literal(vector), query,
            mode == "hybrid", exclude_product, limit,
        )

    async def product_vector(self, store_id: str, product_id: int) -> list[float]:
        """Read an authorized seed product for recommendations."""
        rows = await self._fetch(
            store_id,
            "SELECT embedding::text AS vector FROM retail.product_embeddings "
            "WHERE store_id = $1 AND product_id = $2",
            store_id, product_id,
        )
        if not rows:
            raise ValueError("Product embedding not found")
        return json.loads(rows[0]["vector"])

    async def health(self, store_id: str) -> list[dict[str, Any]]:
        """Check the database through the same scoped access path as tools."""
        return await self._fetch(store_id, "SELECT 1 AS ready")


@asynccontextmanager
async def dependencies(settings: Settings) -> AsyncIterator[tuple[Repository, Embedder]]:
    """Own and close database, HTTP, and credential resources together."""
    pool = await asyncpg.create_pool(
        settings.database_url, min_size=1, max_size=5, command_timeout=10,
        server_settings={"application_name": "zava-mcp", "statement_timeout": "10000"},
    )
    try:
        async with pool.acquire() as connection:
            role = await connection.fetchrow(
                "SELECT rolsuper, rolbypassrls FROM pg_roles WHERE rolname = current_user"
            )
            if role["rolsuper"] or role["rolbypassrls"]:
                raise PermissionError("Runtime database role must not bypass RLS")
        async with DefaultAzureCredential() as credential, httpx.AsyncClient(
            timeout=20, follow_redirects=False,
        ) as client:
            yield PostgresRepository(pool), FoundryEmbedder(
                settings.endpoint, settings.deployment, credential, client,
            )
    finally:
        await pool.close()
