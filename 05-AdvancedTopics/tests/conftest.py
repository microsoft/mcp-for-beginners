"""Import the standalone lesson samples without installing them as a package."""

import sys
from pathlib import Path

MODULE = Path(__file__).resolve().parents[1]
sys.path[:0] = [
    str(MODULE / "samples"),
    str(MODULE / "web-search-mcp"),
    str(MODULE / "mcp-foundry-agent-integration"),
]
