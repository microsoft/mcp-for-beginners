"""Hosted agent that uses a Microsoft Foundry toolbox as its tools.

Runs a Responses-compatible server on http://localhost:8088. Use caller.py to
talk to it, so that a person approves any tool marked ``require_approval: always``.

Required environment variables (see .env.example):
- FOUNDRY_PROJECT_ENDPOINT
- AZURE_AI_MODEL_DEPLOYMENT_NAME
- TOOLBOX_NAME, or TOOLBOX_ENDPOINT to pin a specific toolbox version
"""

from __future__ import annotations

import asyncio
import os

from agent_framework import Agent
from agent_framework.foundry import FoundryChatClient
from agent_framework_foundry_hosting import FoundryToolbox, ResponsesHostServer
from azure.identity import DefaultAzureCredential
from dotenv import load_dotenv

INSTRUCTIONS = (
    "You are a helpful assistant. Use the toolbox tools when they help answer the question. "
    "If the toolbox offers tool_search, search for a suitable tool before calling one."
)


def require(name: str) -> str:
    value = os.environ.get(name, "").strip()
    if not value:
        raise SystemExit(f"Set {name} in your .env file. See .env.example.")
    return value


async def main() -> None:
    load_dotenv(override=False)
    project_endpoint = require("FOUNDRY_PROJECT_ENDPOINT")
    model = require("AZURE_AI_MODEL_DEPLOYMENT_NAME")
    if not os.environ.get("TOOLBOX_ENDPOINT") and not os.environ.get("TOOLBOX_NAME"):
        raise SystemExit("Set TOOLBOX_NAME (or TOOLBOX_ENDPOINT) in your .env file. See .env.example.")

    credential = DefaultAzureCredential()

    # approval_mode is left unset, so tools marked require_approval: always in the
    # toolbox pause the agent and produce an mcp_approval_request for the caller.
    toolbox = FoundryToolbox(credential)

    client = FoundryChatClient(project_endpoint=project_endpoint, model=model, credential=credential)
    agent = Agent(client=client, name="toolbox-agent", instructions=INSTRUCTIONS, tools=toolbox)

    await ResponsesHostServer(agent).run_async()


if __name__ == "__main__":
    asyncio.run(main())
