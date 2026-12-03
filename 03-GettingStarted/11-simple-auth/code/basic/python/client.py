"""Run the shared authenticated client against the basic mcp:read server."""

import asyncio
from pathlib import Path
import runpy

if __name__ == "__main__":
    client = Path(__file__).resolve().parents[3] / "solution" / "python" / "client.py"
    asyncio.run(runpy.run_path(str(client))["main"](Path(__file__).with_name(".env")))
