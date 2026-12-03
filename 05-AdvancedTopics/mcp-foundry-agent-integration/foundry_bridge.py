"""Bridge Foundry function calls to a version-pinned official MCP client."""

import asyncio
import json
import os
import sys
from pathlib import Path
from typing import Callable
from urllib.parse import urlparse

from azure.ai.projects import AIProjectClient
from azure.ai.projects.models import AgentReference, FunctionTool, PromptAgentDefinition
from azure.identity import DefaultAzureCredential
from mcp import Client, StdioServerParameters, types

ALLOWED_TOOLS = {"route_query"}


async def run_agent(
    project: AIProjectClient,
    client: Client,
    deployment: str,
    approve: Callable[[str], str] = input,
) -> str:
    """Create one agent version, require human approval, and clean up owned resources."""
    discovery = types.DiscoverResult.model_validate(await client.session.send_discover("2026-07-28"))
    client.session.adopt(discovery)
    if client.protocol_version != "2026-07-28":
        raise RuntimeError("The MCP server didn't select the required protocol revision")
    discovered = (await client.list_tools()).tools
    tools = [
        FunctionTool(
            name=tool.name,
            description=tool.description or tool.name,
            parameters=tool.input_schema,
            strict=False,
        )
        for tool in discovered
        if tool.name in ALLOWED_TOOLS
    ]
    if len(tools) != len(ALLOWED_TOOLS):
        raise RuntimeError("The expected read-only MCP tool isn't available")
    agent = project.agents.create_version(
        agent_name="module05-mcp-bridge",
        definition=PromptAgentDefinition(
            model=deployment,
            instructions="Use route_query for weather or security evidence. Cite the source field; report uncertainty.",
            tools=tools,
        ),
    )
    try:
        with project.get_openai_client() as responses:
            reference = AgentReference(name=agent.name, version=agent.version).as_dict()
            conversation = responses.conversations.create()
            try:
                pending = "What should a beginner know about weather observations?"
                for _ in range(6):
                    response = responses.responses.create(
                        conversation=conversation.id,
                        input=pending,
                        extra_body={"agent_reference": reference},
                    )
                    if response.status != "completed":
                        raise RuntimeError(f"Foundry response is not complete: {response.status}")
                    pending = []
                    for item in response.output:
                        if item.type != "function_call":
                            continue
                        if item.name not in ALLOWED_TOOLS:
                            raise ValueError("Agent requested a tool outside the allowlist")
                        arguments = json.loads(item.arguments)
                        if not isinstance(arguments, dict):
                            raise ValueError("Tool arguments must be a JSON object")
                        if approve(f"Allow {item.name}({arguments!r})? Type yes: ").strip().lower() != "yes":
                            output = "Denied by user; no tool executed"
                        else:
                            result = await client.call_tool(item.name, arguments)
                            if result.is_error:
                                raise RuntimeError(f"MCP tool failed: {result.content}")
                            output = json.dumps(result.structured_content)
                        pending.append(
                            {"type": "function_call_output", "call_id": item.call_id, "output": output}
                        )
                    if not pending:
                        if not response.output_text:
                            raise RuntimeError("Foundry returned no answer")
                        return response.output_text
                raise RuntimeError("Agent exceeded the six-response budget")
            finally:
                responses.conversations.delete(conversation_id=conversation.id)
    finally:
        project.agents.delete_version(agent_name=agent.name, agent_version=agent.version)


async def main() -> None:
    """Run only when the user explicitly supplies a project and model deployment."""
    endpoint = os.environ["FOUNDRY_PROJECT_ENDPOINT"]
    if urlparse(endpoint).scheme != "https":
        raise ValueError("FOUNDRY_PROJECT_ENDPOINT must use HTTPS")
    deployment = os.environ["FOUNDRY_MODEL_DEPLOYMENT"]
    parameters = StdioServerParameters(
        command=sys.executable,
        args=[str(Path(__file__).parents[1] / "samples" / "advanced_server.py")],
    )
    with DefaultAzureCredential() as credential:
        with AIProjectClient(endpoint=endpoint, credential=credential) as project:
            async with Client(parameters, mode="2026-07-28") as client:
                print(await run_agent(project, client, deployment))


if __name__ == "__main__":
    asyncio.run(main())
