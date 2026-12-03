"""Generate real seed embeddings outside the read-only MCP process."""

import asyncio
import os

import asyncpg
import httpx2 as httpx
from azure.identity.aio import DefaultAzureCredential

from retail import FoundryEmbedder, Settings, vector_literal


async def main() -> None:
    """Use a separate operator credential; never expose ingestion as an MCP tool."""
    settings = Settings.from_env()
    connection = await asyncpg.connect(os.environ["INGEST_DATABASE_URL"], command_timeout=30)
    try:
        async with DefaultAzureCredential() as credential, httpx.AsyncClient(
            timeout=20, follow_redirects=False,
        ) as client:
            embedder = FoundryEmbedder(settings.endpoint, settings.deployment, credential, client)
            for store in sorted(settings.principal.stores):
                async with connection.transaction():
                    await connection.execute("SELECT set_config('app.store_id', $1, true)", store)
                    rows = await connection.fetch(
                        "SELECT product_id, description FROM retail.products WHERE store_id = $1", store,
                    )
                for row in rows:
                    vector = await embedder.embed(row["description"])
                    async with connection.transaction():
                        await connection.execute(
                            "SELECT set_config('app.store_id', $1, true)", store,
                        )
                        await connection.execute(
                            "INSERT INTO retail.product_embeddings VALUES ($1, $2, $3::text::vector) "
                            "ON CONFLICT (store_id, product_id) DO UPDATE SET embedding = EXCLUDED.embedding",
                            store, row["product_id"], vector_literal(vector),
                        )
    finally:
        await connection.close()


if __name__ == "__main__":
    asyncio.run(main())
