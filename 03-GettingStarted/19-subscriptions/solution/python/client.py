"""Listen for board changes, survive a graceful close, then re-listen.

Pass ``--record trace.jsonl`` to run the server behind ``wire_recorder.py`` and
keep a language-neutral JSONL trace of every message.
"""

import argparse
import asyncio
import json
import sys
from pathlib import Path

from mcp import Client, StdioServerParameters, types
from mcp.client.subscriptions import SubscriptionLost

SPEC = "2026-07-28"
BOARD_URI = "board://tasks"
EVENT_TIMEOUT_SECONDS = 5
HERE = Path(__file__).resolve().parent


async def board(client: Client, **options: str) -> dict:
    """Read the board and decode its JSON snapshot."""
    result = await client.read_resource(BOARD_URI, **options)
    return json.loads(result.contents[0].text)


async def main(record: Path | None = None) -> None:
    """Walk through one subscription lifecycle and print what happened."""
    server = [str(HERE / "server.py")]
    if record is None:
        parameters = StdioServerParameters(command=sys.executable, args=server)
    else:
        parameters = StdioServerParameters(
            command=sys.executable,
            args=[str(HERE / "wire_recorder.py"), "--out", str(record), "--", sys.executable, *server],
        )
    async with Client(parameters, mode=SPEC, raise_exceptions=True) as client:
        discovery = types.DiscoverResult.model_validate(
            await client.session.send_discover(SPEC)
        )
        if SPEC not in discovery.supported_versions:
            raise RuntimeError(f"The server does not offer {SPEC}")
        client.session.adopt(discovery)
        report: dict = {"initial_board": await board(client)}

        async with client.listen(resource_subscriptions=[BOARD_URI]) as stream:
            report["first_listen"] = {
                "subscription_id": stream.subscription_id,
                "honored": stream.honored.model_dump(by_alias=True, exclude_none=True),
            }
            await client.call_tool("add_task", {"title": "Draft the lesson"})
            event = await asyncio.wait_for(anext(stream), EVENT_TIMEOUT_SECONDS)
            report["event"] = {"type": type(event).__name__, "uri": event.uri}
            # The SDK evicted the cached board before handing over the event.
            report["board_after_event"] = await board(client)

            # A second, separate request reports progress on its own stream.
            progress: list[list[float | None]] = []

            async def on_progress(done: float, total: float | None, _message: str | None) -> None:
                progress.append([done, total])

            await client.call_tool(
                "import_tasks", {"titles": ["Edit", "Publish"]}, progress_callback=on_progress,
            )
            report["import_progress"] = progress
            batch = await asyncio.wait_for(anext(stream), EVENT_TIMEOUT_SECONDS)
            report["import_event"] = {"type": type(batch).__name__, "uri": batch.uri}
            report["board_after_import"] = (await board(client))["revision"]
            await client.call_tool("drain_subscriptions", {})
            try:
                report["events_after_close"] = [type(late).__name__ async for late in stream]
                report["first_stream_end"] = "graceful"
            except SubscriptionLost:
                report["first_stream_end"] = "lost"

        # Nobody is listening, so this change produces no event and is never replayed.
        await client.call_tool("add_task", {"title": "Review the lesson"})

        async with client.listen(resource_subscriptions=[BOARD_URI]) as stream:
            report["second_listen"] = {"subscription_id": stream.subscription_id}
            report["cached_board_revision"] = (await board(client))["revision"]
            report["refetched_board"] = await board(client, cache_mode="refresh")

        print(json.dumps(report, indent=2))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Walk through the subscription lifecycle.")
    parser.add_argument("--record", type=Path, help="write a JSONL wire trace to this file")
    asyncio.run(main(parser.parse_args().record))
