"""Expose a configured Azure ML pipeline and registered model through MCP."""

import asyncio
import os
from pathlib import Path

from azure.ai.ml import MLClient, load_job
from azure.ai.ml.entities import Job
from azure.identity import DefaultAzureCredential
from mcp import types
from mcp.server.mcpserver import MCPServer


def create_server(client: MLClient, job: Job, model_name: str, model_version: str) -> MCPServer:
    """Keep resource selection in trusted server configuration, not model input."""
    server = MCPServer("Azure ML integration", version="1.0.0")

    @server.tool(annotations=types.ToolAnnotations(read_only_hint=True))
    async def model_metadata() -> dict[str, str]:
        """Read metadata for the exact registered model configured by the operator."""
        model = await asyncio.to_thread(client.models.get, name=model_name, version=model_version)
        return {"name": model.name, "version": model.version, "id": model.id}

    @server.tool(
        annotations=types.ToolAnnotations(read_only_hint=False, destructive_hint=True, idempotent_hint=False)
    )
    async def submit_pipeline() -> dict[str, str]:
        """Submit the pre-reviewed job; requires host approval and may incur compute charges."""
        submitted = await asyncio.to_thread(client.jobs.create_or_update, job)
        return {"name": submitted.name, "status": submitted.status, "id": submitted.id}

    return server


async def main() -> None:
    """Launch a local stdio process authorized by its configured Azure identity."""
    job = load_job(source=Path(os.environ["AZURE_ML_JOB_FILE"]).resolve(strict=True))
    with DefaultAzureCredential() as credential:
        client = MLClient(
            credential,
            os.environ["AZURE_SUBSCRIPTION_ID"],
            os.environ["AZURE_RESOURCE_GROUP"],
            os.environ["AZURE_ML_WORKSPACE"],
        )
        await create_server(
            client, job, os.environ["AZURE_ML_MODEL_NAME"], os.environ["AZURE_ML_MODEL_VERSION"]
        ).run_stdio_async()


if __name__ == "__main__":
    asyncio.run(main())
