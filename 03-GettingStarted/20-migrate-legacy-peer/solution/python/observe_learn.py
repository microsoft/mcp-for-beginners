"""Opt-in, read-only wire observation of the public Microsoft Learn MCP endpoint."""

from __future__ import annotations

import argparse
import asyncio
import json
import platform
from dataclasses import asdict
from datetime import datetime, timezone
from importlib.metadata import version
from pathlib import Path
from typing import Any

import anyio

import probe_client as pc

ENDPOINT = "https://learn.microsoft.com/api/mcp"


async def observe(*, legacy_server: bool = False) -> dict[str, Any]:
    """Record discovery or explicit legacy initialization, then one catalog page.

    No tool is called, no credentials are loaded, and a failed modern probe
    never starts a legacy connection. Network and authentication failures raise.
    """
    recorder = pc.TraceRecorder()
    observation: dict[str, Any] = {
        "observed_at_utc": datetime.now(timezone.utc).isoformat(),
        "endpoint": ENDPOINT,
        "client": {
            "python": platform.python_version(),
            "mcp": version("mcp"),
            "platform": platform.system(),
        },
        "mode": "explicit-legacy" if legacy_server else "modern-required",
        "result": "observed",
    }
    with anyio.fail_after(45):
        try:
            async with pc.open_session(pc.http_transport(ENDPOINT, recorder, timeout=15)) as session:
                if legacy_server:
                    initialized = await session.initialize()
                    recorder.event("explicit-legacy", version=initialized.protocol_version)
                else:
                    await pc.negotiate(
                        session, recorder, transport="http", allow_legacy=False, probe_timeout=15
                    )
                listing = await session.list_tools()
                observation["catalog_page"] = {
                    "tool_names": [tool.name for tool in listing.tools],
                    "has_more_pages": listing.next_cursor is not None,
                }
        except pc.DowngradeRefusedError as error:
            observation["result"] = "modern-required-refused"
            observation["reason"] = str(error)
    observation["completed_at_utc"] = datetime.now(timezone.utc).isoformat()
    observation["proof"] = asdict(pc.prove_revision(recorder.records))
    observation["records"] = recorder.records
    return observation


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--live", action="store_true", help="Allow a read-only network observation.")
    parser.add_argument(
        "--legacy-server", action="store_true", help="Explicitly observe the older handshake protocol."
    )
    parser.add_argument("--output", type=Path, required=True, help="Save the dated JSON wire observation.")
    options = parser.parse_args()
    if not options.live:
        parser.error("--live is required; offline tests never contact Microsoft Learn")
    observation = asyncio.run(observe(legacy_server=options.legacy_server))
    options.output.parent.mkdir(parents=True, exist_ok=True)
    options.output.write_text(json.dumps(observation, indent=2) + "\n", encoding="utf-8")
    print(f"Saved {observation['mode']} observation to {options.output}")
    proof = observation["proof"]
    print(f"Wire evidence: {proof['era']} ({proof['detail']})")
    if observation["result"] == "modern-required-refused":
        print(observation["reason"])
        raise SystemExit(1)


if __name__ == "__main__":
    main()
