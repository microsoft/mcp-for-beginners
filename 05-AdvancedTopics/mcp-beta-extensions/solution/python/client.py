"""Poll-mode Events client: one poll loop per subscription, dedup by eventId, a delay floor.

Run `python client.py` to start the server over stdio and poll once from "now".
"""

from __future__ import annotations

import argparse
import json
import queue
import subprocess
import sys
import threading
from pathlib import Path
from typing import Any

SPEC = "2026-07-28"
EVENTS_EXTENSION = "io.modelcontextprotocol/events"
HERE = Path(__file__).resolve().parent

# Spec: clients SHOULD apply a configurable floor (default 1000 ms) to nextPollMs.
POLL_FLOOR_MS = 1_000


def next_delay_ms(result: dict[str, Any], floor_ms: int = POLL_FLOOR_MS) -> int:
    """Drain immediately while hasMore is true; otherwise wait nextPollMs, never below the floor."""
    if result["hasMore"]:
        return 0
    return max(int(result["nextPollMs"]), floor_ms)


class Inbox:
    """Client-owned subscription state: the cursor to persist and the eventIds already handled."""

    def __init__(self) -> None:
        self.cursors: dict[str, str | None] = {}
        self._seen: dict[str, set[str]] = {}

    @staticmethod
    def key(name: str, arguments: dict[str, Any]) -> str:
        """Dedup is scoped to a subscription: its name and arguments."""
        return json.dumps([name, arguments], sort_keys=True)

    def accept(self, name: str, arguments: dict[str, Any], result: dict[str, Any]) -> list[dict[str, Any]]:
        """Record the poll result and return only events this subscription has not handled yet."""
        key = self.key(name, arguments)
        seen = self._seen.setdefault(key, set())
        fresh = [event for event in result["events"] if event["eventId"] not in seen]
        seen.update(event["eventId"] for event in fresh)
        self.cursors[key] = result.get("cursor")
        return fresh


class StdioPeer:
    """A minimal JSON-RPC driver over a server's stdin and stdout, so every byte is visible."""

    def __init__(self, command: list[str], *, declare_events: bool = True) -> None:
        self.declare_events = declare_events
        self.sent: list[dict[str, Any]] = []
        self._next_id = 0
        self._process = subprocess.Popen(
            command, stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL,
            text=True, encoding="utf-8",
        )
        self._lines: queue.Queue[str | None] = queue.Queue()
        threading.Thread(target=self._drain, daemon=True).start()

    def _drain(self) -> None:
        assert self._process.stdout is not None
        for line in self._process.stdout:
            self._lines.put(line)
        self._lines.put(None)

    def envelope(self) -> dict[str, Any]:
        extensions = {EVENTS_EXTENSION: {}} if self.declare_events else {}
        return {
            "io.modelcontextprotocol/protocolVersion": SPEC,
            "io.modelcontextprotocol/clientCapabilities": {"extensions": extensions},
            "io.modelcontextprotocol/clientInfo": {"name": "events-learner", "version": "1.0.0"},
        }

    def call(self, method: str, params: dict[str, Any] | None = None) -> dict[str, Any]:
        """Send one request with a fresh id and return the matching reply."""
        self._next_id += 1
        message = {
            "jsonrpc": "2.0", "id": self._next_id, "method": method,
            "params": {**(params or {}), "_meta": self.envelope()},
        }
        self.sent.append(message)
        assert self._process.stdin is not None
        self._process.stdin.write(json.dumps(message) + "\n")
        self._process.stdin.flush()
        while True:
            line = self._lines.get(timeout=15)
            if line is None:
                raise RuntimeError("Server closed stdout without answering")
            reply = json.loads(line)
            if reply.get("id") == self._next_id:
                return reply

    def close(self) -> None:
        assert self._process.stdin is not None
        self._process.stdin.close()
        try:
            self._process.wait(timeout=10)
        except subprocess.TimeoutExpired:
            self._process.kill()
            self._process.wait(timeout=10)
        if self._process.stdout is not None:
            self._process.stdout.close()

    def __enter__(self) -> StdioPeer:
        return self

    def __exit__(self, *exc: object) -> None:
        self.close()


def main() -> None:
    parser = argparse.ArgumentParser(description="Poll the incident feed once from now.")
    parser.add_argument("--principal", default="alice")
    args = parser.parse_args()
    command = [sys.executable, str(HERE / "server.py"), "--principal", args.principal]
    with StdioPeer(command) as peer:
        discover = peer.call("server/discover")["result"]
        if EVENTS_EXTENSION not in discover["capabilities"].get("extensions", {}):
            print("Server does not offer Events; use tools only.")
            return
        print("events/list ->", json.dumps(peer.call("events/list")["result"]["events"][0]["name"]))
        first = peer.call("events/poll", {"name": "incident.created", "arguments": {}, "cursor": None})["result"]
        print("first poll (start from now) ->", json.dumps({k: first[k] for k in ("events", "truncated", "hasMore")}))
        print(f"persist the cursor and wait {next_delay_ms(first)} ms before the next poll")


if __name__ == "__main__":
    main()
