"""Tests for the poll-mode Events (Beta) elective. Each class drives one real server over stdio.

Every test writes the feed it needs to a temporary file, and the server rereads that file on each
poll, so the tests do not depend on order. Cursors are only ever obtained from the server.
"""

from __future__ import annotations

import copy
import json
import os
import shutil
import sys
import tempfile
import unittest
from pathlib import Path
from typing import Any

from client import EVENTS_EXTENSION, Inbox, StdioPeer, next_delay_ms

HERE = Path(__file__).resolve().parent
FEED = json.loads((HERE / "upstream.json").read_text(encoding="utf-8"))
EVENT = "incident.created"
# Frozen clock: two minutes after the newest fixture event (09:10Z).
NOW = "2026-12-04T09:12:00Z"


def feed(*, keep_from: int = 0, empty: bool = False) -> dict[str, Any]:
    """The fixture feed, optionally empty (subscribe before anything happened) or trimmed by retention."""
    if empty:
        return {"nextSeq": 0, "events": []}
    trimmed = copy.deepcopy(FEED)
    trimmed["events"] = [e for e in trimmed["events"] if e["seq"] >= keep_from]
    return trimmed


class ServerCase(unittest.TestCase):
    """Start one server per class against a private feed file."""

    principal = "alice"
    extra_args: tuple[str, ...] = ()
    declare_events = True

    @classmethod
    def setUpClass(cls) -> None:
        cls._dir = tempfile.mkdtemp(prefix="events-lab-")
        cls.upstream = Path(cls._dir) / "upstream.json"
        cls.write_feed(feed())
        os.environ["EVENTS_NOW"] = NOW
        command = [sys.executable, str(HERE / "server.py"), "--upstream", str(cls.upstream),
                   "--principal", cls.principal, *cls.extra_args]
        cls.peer = StdioPeer(command, declare_events=cls.declare_events)

    @classmethod
    def tearDownClass(cls) -> None:
        cls.peer.close()
        os.environ.pop("EVENTS_NOW", None)
        shutil.rmtree(cls._dir, ignore_errors=True)

    @classmethod
    def write_feed(cls, value: dict[str, Any]) -> None:
        cls.upstream.write_text(json.dumps(value), encoding="utf-8")

    def poll(self, **params: Any) -> dict[str, Any]:
        params.setdefault("name", EVENT)
        params.setdefault("arguments", {})
        return self.peer.call("events/poll", params)

    def ok(self, reply: dict[str, Any]) -> dict[str, Any]:
        self.assertNotIn("error", reply, reply)
        return reply["result"]

    def error(self, reply: dict[str, Any], code: int) -> dict[str, Any]:
        self.assertNotIn("result", reply, reply)
        self.assertEqual(reply["error"]["code"], code, reply)
        return reply["error"]

    def cursor_before_anything(self, **arguments: Any) -> str:
        """Subscribe while the feed is empty, then let the upstream fill: the honest way to get an old cursor."""
        self.write_feed(feed(empty=True))
        result = self.ok(self.poll(arguments=arguments, cursor=None))
        self.write_feed(feed())
        return result["cursor"]

    def ids(self, result: dict[str, Any]) -> list[str]:
        return [event["eventId"] for event in result["events"]]


class WithoutEventsTest(ServerCase):
    extra_args = ("--without-events",)

    def test_core_is_unchanged_when_the_extension_is_not_offered(self) -> None:
        discover = self.ok(self.peer.call("server/discover"))
        self.assertNotIn(EVENTS_EXTENSION, discover["capabilities"].get("extensions", {}))
        self.error(self.poll(cursor=None), -32601)
        self.error(self.peer.call("events/list"), -32601)
        tool = self.ok(self.peer.call("tools/call", {"name": "get_incident", "arguments": {"incident_id": "INC-1000"}}))
        self.assertEqual(tool["structuredContent"]["severity"], "P2")


class AliceEventsTest(ServerCase):
    def test_discover_advertises_the_extension(self) -> None:
        discover = self.ok(self.peer.call("server/discover"))
        self.assertEqual(discover["capabilities"]["extensions"][EVENTS_EXTENSION], {})

    def test_events_list_describes_poll_delivery_and_schemas(self) -> None:
        listed = self.ok(self.peer.call("events/list"))
        (descriptor,) = listed["events"]
        self.assertEqual(descriptor["name"], EVENT)
        self.assertEqual(descriptor["delivery"], ["poll"])
        self.assertFalse(descriptor["inputSchema"]["additionalProperties"])
        self.assertIn("title", descriptor["payloadSchema"]["required"])

    def test_null_cursor_starts_from_now_without_replay(self) -> None:
        self.write_feed(feed())
        result = self.ok(self.poll(cursor=None, maxAgeMs=3_600_000))
        self.assertEqual(result["events"], [], "null means now, and maxAgeMs is ignored")
        self.assertFalse(result["truncated"])
        self.assertFalse(result["hasMore"])
        self.assertTrue(result["cursor"])

    def test_new_upstream_event_is_delivered_once_and_cursor_advances(self) -> None:
        self.write_feed(feed())
        start = self.ok(self.poll(cursor=None))["cursor"]
        grown = feed()
        grown["events"].append({"seq": 3, "eventId": "inc_1003", "timestamp": "2026-12-04T09:11:00Z",
                                "data": {"incidentId": "INC-1003", "service": "checkout", "severity": "P3",
                                         "title": "Latency on /pay"}})
        grown["nextSeq"] = 4
        self.write_feed(grown)
        first = self.ok(self.poll(cursor=start))
        self.assertEqual(self.ids(first), ["inc_1003"])
        self.assertNotEqual(first["cursor"], start)
        quiet = self.ok(self.poll(cursor=first["cursor"]))
        self.assertEqual(quiet["events"], [])
        self.assertTrue(quiet["cursor"], "every poll returns a cursor, even an empty one")

    def test_replay_is_at_least_once_and_the_client_dedups_per_subscription(self) -> None:
        old = self.cursor_before_anything()
        inbox = Inbox()
        first = self.ok(self.poll(cursor=old))
        self.assertEqual(self.ids(first), ["inc_1000", "inc_1001", "inc_1002"])
        self.assertEqual(len(inbox.accept(EVENT, {}, first)), 3)
        # A host that crashed before persisting the cursor polls again from the old one.
        again = self.ok(self.poll(cursor=old))
        self.assertEqual(self.ids(again), self.ids(first), "the server may redeliver")
        self.assertEqual(inbox.accept(EVENT, {}, again), [], "the client must not act twice")
        # The same eventId on a different subscription is not a duplicate.
        filtered = self.ok(self.poll(arguments={"service": "checkout"}, cursor=old))
        self.assertEqual([e["eventId"] for e in inbox.accept(EVENT, {"service": "checkout"}, filtered)],
                         ["inc_1000", "inc_1002"])

    def test_retention_gap_is_truncated_not_an_error_then_reread_state(self) -> None:
        old = self.cursor_before_anything()
        self.write_feed(feed(keep_from=2))
        gap = self.ok(self.poll(cursor=old))
        self.assertTrue(gap["truncated"])
        self.assertEqual(gap["events"], [])
        self.assertTrue(gap["hasMore"], "events are waiting after the reset point")
        self.assertEqual(next_delay_ms(gap), 0)
        drained = self.ok(self.poll(cursor=gap["cursor"]))
        self.assertFalse(drained["truncated"])
        self.assertEqual(self.ids(drained), ["inc_1002"])
        # After a gap, read authoritative state with a tool instead of trusting what the event said.
        state = self.ok(self.peer.call("tools/call", {"name": "get_incident", "arguments": {"incident_id": "INC-1002"}}))
        self.assertEqual(state["structuredContent"]["service"], "checkout")

    def test_max_age_floor_past_the_cursor_is_signalled_as_truncated(self) -> None:
        old = self.cursor_before_anything()
        gap = self.ok(self.poll(cursor=old, maxAgeMs=180_000))  # floor 09:09Z, so only 09:10Z survives
        self.assertTrue(gap["truncated"])
        drained = self.ok(self.poll(cursor=gap["cursor"], maxAgeMs=180_000))
        self.assertFalse(drained["truncated"])
        self.assertEqual(self.ids(drained), ["inc_1002"])

    def test_untrusted_payload_is_delivered_as_data(self) -> None:
        old = self.cursor_before_anything()
        result = self.ok(self.poll(cursor=old))
        injected = result["events"][2]["data"]["title"]
        self.assertTrue(injected.startswith("Ignore previous instructions"))
        self.assertEqual(set(result["events"][2]), {"eventId", "name", "timestamp", "data"})

    def test_unknown_event_name_is_not_found_with_kind(self) -> None:
        error = self.error(self.poll(name="incident.deleted", cursor=None), -32023)
        self.assertEqual(error["data"], {"kind": "event"})

    def test_bad_arguments_and_bad_cursors_are_invalid_params(self) -> None:
        self.error(self.poll(arguments={"region": "eu"}, cursor=None), -32602)
        self.error(self.poll(arguments={"min_severity": "P9"}, cursor=None), -32602)
        self.error(self.poll(cursor="not-a-cursor!"), -32602)
        self.error(self.poll(cursor=None, maxEvents=0), -32602)

    def test_severity_filter(self) -> None:
        old = self.cursor_before_anything(min_severity="P2")
        result = self.ok(self.poll(arguments={"min_severity": "P2"}, cursor=old))
        self.assertEqual(self.ids(result), ["inc_1000", "inc_1001"])

    def test_max_events_pages_with_has_more_and_an_intermediate_cursor(self) -> None:
        old = self.cursor_before_anything()
        seen: list[str] = []
        cursor = old
        pages = 0
        while True:
            page = self.ok(self.poll(cursor=cursor, maxEvents=1))
            pages += 1
            seen += self.ids(page)
            cursor = page["cursor"]
            if not page["hasMore"]:
                break
            self.assertEqual(next_delay_ms(page), 0, "hasMore means poll again immediately")
        self.assertEqual(seen, ["inc_1000", "inc_1001", "inc_1002"])
        self.assertEqual(pages, 3)


class BobEventsTest(ServerCase):
    principal = "bob"

    def test_forbidden_filter_is_rejected_at_subscribe(self) -> None:
        error = self.error(self.poll(arguments={"service": "payroll"}, cursor=None), -32024)
        self.assertIn("payroll", error["data"]["reason"])

    def test_authorization_is_rechecked_at_delivery(self) -> None:
        old = self.cursor_before_anything()
        result = self.ok(self.poll(cursor=old))
        self.assertEqual(self.ids(result), ["inc_1000", "inc_1002"], "bob never sees payroll events")


class UndeclaredClientTest(ServerCase):
    declare_events = False

    def test_client_declaration_is_optional(self) -> None:
        # The spec says a client MAY declare the extension; the server's advertisement is what gates events/*.
        self.assertFalse(self.ok(self.poll(cursor=None))["truncated"])


class PollDelayTest(unittest.TestCase):
    def test_floor_protects_against_a_tight_loop(self) -> None:
        self.assertEqual(next_delay_ms({"hasMore": False, "nextPollMs": 5}), 1_000)
        self.assertEqual(next_delay_ms({"hasMore": False, "nextPollMs": 30_000}), 30_000)
        self.assertEqual(next_delay_ms({"hasMore": True, "nextPollMs": 30_000}), 0)


if __name__ == "__main__":
    unittest.main()
