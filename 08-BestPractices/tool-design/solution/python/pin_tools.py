"""Pin or check the order desk's tool definitions. Runs offline.

    python pin_tools.py           # review the tools, then write tool_pins.json
    python pin_tools.py --check   # exit 1 if any definition differs from its pin
"""

import argparse
import asyncio
import json
import logging
import sys
from pathlib import Path

from mcp import Client

from client_checks import pin_tools
from server import DEMO_CALLER, build_server

PINS_PATH = Path(__file__).with_name("tool_pins.json")


async def current_pins() -> dict[str, str]:
    async with Client(build_server(DEMO_CALLER), mode="2026-07-28") as client:
        return pin_tools((await client.list_tools()).tools)


def load_pins(path: Path = PINS_PATH) -> dict[str, str]:
    return json.loads(path.read_text(encoding="utf-8"))["tools"]


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--check", action="store_true", help="compare against tool_pins.json instead of writing it")
    args = parser.parse_args(argv)
    logging.getLogger("mcp").setLevel(logging.WARNING)
    pins = asyncio.run(current_pins())

    if not args.check:
        PINS_PATH.write_text(json.dumps({"tools": pins}, indent=2) + "\n", encoding="utf-8")
        print(f"Pinned {len(pins)} tools in {PINS_PATH.name}.")
        return 0

    pinned = load_pins()
    drift = sorted(name for name in pins.keys() | pinned.keys() if pins.get(name) != pinned.get(name))
    for name in drift:
        print(f"Changed, added or removed since review: {name}")
    if drift or list(pins) != list(pinned):
        if not drift:
            print("Tool order changed since review.")
        return 1
    print(f"All {len(pins)} tool definitions match their pins.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
