"""Weather tools, resources, and prompts with deterministic teaching fixtures."""

from typing import Annotated

from mcp import types
from mcp.server.mcpserver import MCPServer
from mcp.server.mcpserver.exceptions import ToolError
from pydantic import BaseModel, Field

server = MCPServer("weather_mcp", version="1.0.0")


class Weather(BaseModel):
    """A synthetic observation; this sample doesn't call a weather service."""

    location: str
    temperature_c: int
    condition: str
    source: str = "teaching fixture, not a live forecast"


@server.tool(annotations=types.ToolAnnotations(
    readOnlyHint=True, destructiveHint=False, idempotentHint=True, openWorldHint=False
))
async def get_weather(location: Annotated[str, Field(min_length=1, max_length=120)]) -> Weather:
    """Get synthetic weather for a nonempty location."""
    location = location.strip()
    if not location:
        raise ToolError("Location must contain non-whitespace characters.")
    return Weather(location=location, temperature_c=21, condition="Sunny")


@server.resource("weather://guide", mime_type="text/plain")
def weather_guide() -> str:
    """Explain how to interpret the sample weather."""
    return "All weather is a deterministic teaching fixture, not a live forecast."


@server.prompt()
def weather_report(location: str) -> str:
    """Ask the model for a weather report with an explicit data-source caveat."""
    return f"Call get_weather for {location!r}. Explain that the result is synthetic, not a live forecast."
