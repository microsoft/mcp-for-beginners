"""Check that the saved failure traces show what the lessons claim they show.

These tests read the JSON fixtures only. They don't import the MCP SDK or open a
network connection. To prove the fixtures still match the labs, run
`python -W error capture_traces.py --check`.

    python -W error -m unittest -v test_traces
"""

from __future__ import annotations

import json
import re
import unittest
from pathlib import Path
from typing import Any

HERE = Path(__file__).resolve().parent
SPEC = "2026-07-28"
PROTOCOL_VERSION = "io.modelcontextprotocol/protocolVersion"
SUBSCRIPTION_ID = "io.modelcontextprotocol/subscriptionId"
TASKS_EXTENSION = "io.modelcontextprotocol/tasks"

Event = dict[str, Any]


def load(name: str) -> dict[str, Any]:
    return json.loads((HERE / name).read_text(encoding="utf-8"))


def wire(events: list[Event], conn: str | None = None) -> list[Event]:
    return [e for e in events if "message" in e and (conn is None or e["conn"] == conn)]


def requests(events: list[Event], method: str | None = None, conn: str | None = None) -> list[Event]:
    return [
        e for e in wire(events, conn)
        if e["from"] == "client" and "id" in e["message"] and (method is None or e["message"]["method"] == method)
    ]


def notifications(events: list[Event], method: str, side: str = "server") -> list[Event]:
    return [e for e in wire(events) if e["from"] == side and e["message"].get("method") == method and "id" not in e["message"]]


def response_to(events: list[Event], request: Event) -> Event:
    """Find the response with the request's ID on the same connection. IDs repeat across connections."""
    for event in wire(events, request["conn"]):
        message = event["message"]
        if event["from"] == "server" and "method" not in message and message.get("id") == request["message"]["id"]:
            return event
    raise AssertionError(f"no response to request seq {request['seq']}")


def observations(events: list[Event], what: str, conn: str | None = None) -> list[Event]:
    return [e for e in events if e.get("observed") == what and (conn is None or e["conn"] == conn)]


FIXTURES = ("tasks-ask-again-later.json", "subscriptions-catalog-changes.json", "progress-request-status.json")
LESSONS = (HERE.parent / "README.md", HERE.parents[2] / "08-BestPractices" / "reliability-sidecars" / "README.md")
EXCERPT_LINE = re.compile(r"^(\S+)\s+(->|<-|XX) (\{.*\})$")
OMITTED_RESULT_FIELDS = ("cacheScope", "ttlMs", "createdAt", "lastUpdatedAt", "isError")


def condense(message: dict[str, Any]) -> dict[str, Any]:
    """Drop the fields that the lessons' excerpts leave out, as their legend describes."""
    message = json.loads(json.dumps(message))
    message.pop("jsonrpc", None)
    for part in ("params", "result"):
        body = message.get(part)
        if not isinstance(body, dict):
            continue
        kept = {k: v for k, v in body.pop("_meta", {}).items() if k in ("progressToken", SUBSCRIPTION_ID)}
        if kept:
            body["_meta"] = kept
        if part == "result":
            for field in OMITTED_RESULT_FIELDS:
                if field == "isError" and body.get(field) is not False:
                    continue
                body.pop(field, None)
            for item in body.get("content", []):
                item.pop("type", None)
            for item in body.get("contents", []):
                item.pop("uri", None)
                item.pop("mimeType", None)
    return message


def excerpt_blocks(lesson: Path) -> list[list[tuple[str, str, dict[str, Any]]]]:
    """Return each fenced text block's message lines as (connection, arrow, message)."""
    blocks: list[list[tuple[str, str, dict[str, Any]]]] = []
    current: list[tuple[str, str, dict[str, Any]]] | None = None
    for line in lesson.read_text(encoding="utf-8").splitlines():
        if line.strip() == "```text":
            current = []
        elif line.strip() == "```" and current is not None:
            if current:
                blocks.append(current)
            current = None
        elif current is not None and (match := EXCERPT_LINE.match(line)):
            current.append((match[1], match[2], json.loads(match[3])))
    return blocks


class EveryTrace(unittest.TestCase):
    def test_readme_excerpts_come_from_the_fixtures(self) -> None:
        events_by_conn: dict[str, list[Event]] = {}
        for name in FIXTURES:
            for event in wire(load(name)["events"]):
                events_by_conn.setdefault(event["conn"], []).append(event)
        for lesson in LESSONS:
            blocks = excerpt_blocks(lesson)
            with self.subTest(lesson=lesson.parent.name):
                self.assertGreaterEqual(len(blocks), 3)
            for number, block in enumerate(blocks, 1):
                last_seq = -1
                for conn, arrow, message in block:
                    with self.subTest(lesson=lesson.parent.name, block=number, line=json.dumps(message)[:60]):
                        matches = [
                            e for e in events_by_conn.get(conn, [])
                            if e["seq"] > last_seq
                            and condense(e["message"]) == message
                            and arrow == ("->" if e["from"] == "client" else "XX" if e.get("dropped") else "<-")
                        ]
                        self.assertTrue(matches, "no fixture message matches this excerpt line, in this order")
                        last_seq = matches[0]["seq"]

    def test_every_request_declares_the_target_revision(self) -> None:
        for name in ("tasks-ask-again-later.json", "subscriptions-catalog-changes.json", "progress-request-status.json"):
            trace = load(name)
            with self.subTest(fixture=name):
                self.assertEqual(trace["protocolVersion"], SPEC)
                sent = requests(trace["events"])
                self.assertTrue(sent)
                for request in sent:
                    self.assertEqual(request["message"]["params"]["_meta"][PROTOCOL_VERSION], SPEC)


class AskAgainLater(unittest.TestCase):
    """Tasks extension: a handle, a stranger's poll, and a cancel that isn't completion."""

    def setUp(self) -> None:
        self.trace = load("tasks-ask-again-later.json")
        self.events = self.trace["events"]

    def test_tasks_is_an_opt_in_extension(self) -> None:
        self.assertIn("Beta, opt-in", self.trace["mechanism"])
        for request in requests(self.events):
            capabilities = request["message"]["params"]["_meta"]["io.modelcontextprotocol/clientCapabilities"]
            self.assertIn(TASKS_EXTENSION, capabilities["extensions"])
        for discover in requests(self.events, "server/discover"):
            result = response_to(self.events, discover)["message"]["result"]
            self.assertIn(TASKS_EXTENSION, result["capabilities"]["extensions"])

    def test_call_returns_a_handle_not_a_result(self) -> None:
        (call,) = requests(self.events, "tools/call")
        result = response_to(self.events, call)["message"]["result"]
        self.assertEqual(result["resultType"], "task")
        self.assertEqual(result["status"], "working")
        self.assertEqual(result["taskId"], "<taskId>")
        self.assertGreater(result["pollIntervalMs"], 0)

    def test_another_caller_gets_invalid_params(self) -> None:
        (stranger,) = requests(self.events, "tasks/get", conn="bob")
        error = response_to(self.events, stranger)["message"]["error"]
        self.assertEqual(error["code"], -32602)
        self.assertEqual(error["message"], "Failed to retrieve task: Task not found")
        self.assertEqual(observations(self.events, "MCPError", "bob")[0]["code"], -32602)

    def test_cancel_acknowledgement_is_not_completion(self) -> None:
        (cancel,) = requests(self.events, "tasks/cancel", conn="alice")
        ack = response_to(self.events, cancel)["message"]["result"]
        self.assertEqual(set(ack) - {"resultType", "_meta"}, set(), "the cancel ack is an empty result")

        polls = requests(self.events, "tasks/get", conn="alice")
        statuses = [response_to(self.events, poll)["message"]["result"]["status"] for poll in polls]
        self.assertEqual(statuses, ["working", "cancelled"])
        (clock,) = [e for e in self.events if e["from"] == "harness"]
        self.assertTrue(cancel["seq"] < polls[0]["seq"] < clock["seq"] < polls[1]["seq"])

    def test_task_requests_name_the_task_in_mcp_name(self) -> None:
        task_requests = [r for r in requests(self.events) if r["message"]["method"].startswith("tasks/")]
        self.assertEqual(len(task_requests), 4)
        for request in task_requests:
            self.assertEqual(request["headers"]["mcp-name"], request["message"]["params"]["taskId"])

    def test_no_credentials_are_recorded(self) -> None:
        text = json.dumps(self.trace).lower()
        self.assertNotIn("authorization", json.dumps([r["headers"] for r in requests(self.events)]).lower())
        self.assertNotIn("alice-token", text)
        self.assertNotIn("bob-token", text)


class TellMeWhenTheCatalogChanges(unittest.TestCase):
    """subscriptions/listen: a stream lost, a write missed, a new stream with no replay."""

    def setUp(self) -> None:
        self.events = load("subscriptions-catalog-changes.json")["events"]
        self.first, self.second = requests(self.events, "subscriptions/listen")

    def ack_for(self, listen: Event) -> Event:
        after = [e for e in wire(self.events, listen["conn"]) if e["from"] == "server" and e["seq"] > listen["seq"]]
        return after[0]

    def test_relisten_uses_a_new_id_and_gets_a_new_acknowledgement(self) -> None:
        self.assertEqual((self.first["conn"], self.second["conn"]), ("A", "B"))
        self.assertNotEqual(self.first["message"]["id"], self.second["message"]["id"])
        for listen in (self.first, self.second):
            ack = self.ack_for(listen)["message"]
            self.assertEqual(ack["method"], "notifications/subscriptions/acknowledged")
            self.assertEqual(ack["params"]["_meta"][SUBSCRIPTION_ID], listen["message"]["id"])
            self.assertEqual(ack["params"]["notifications"], listen["message"]["params"]["notifications"])

    def test_lost_stream_ends_without_a_result(self) -> None:
        listen_id = self.first["message"]["id"]
        self.assertFalse([e for e in wire(self.events, "A") if e["message"].get("id") == listen_id and e["from"] == "server"])
        self.assertEqual(len([e for e in self.events if e["from"] == "transport" and e["conn"] == "A"]), 1)
        self.assertEqual(len(observations(self.events, "SubscriptionLost", "A")), 1)

    def test_write_lands_while_no_stream_is_open(self) -> None:
        (lost,) = [e for e in self.events if e["from"] == "transport"]
        (write,) = requests(self.events, "tools/call", conn="writer")
        self.assertEqual(write["message"]["params"]["name"], "add_task")
        self.assertTrue(lost["seq"] < write["seq"] < self.second["seq"])

    def test_new_stream_does_not_replay_the_missed_change(self) -> None:
        self.assertEqual(notifications(self.events, "notifications/resources/updated"), [])
        (seen,) = observations(self.events, "events before the graceful close", "B")
        self.assertEqual(seen["events"], [])

    def test_client_reconciles_by_reading(self) -> None:
        reads = [o["revision"] for o in observations(self.events, "board read")]
        self.assertEqual(reads, [0, 1])
        (read,) = requests(self.events, "resources/read", conn="B")
        self.assertGreater(read["seq"], self.ack_for(self.second)["seq"], "read after the acknowledgement")

    def test_second_stream_closes_gracefully(self) -> None:
        close = response_to(self.events, self.second)["message"]["result"]
        self.assertEqual(close["resultType"], "complete")
        self.assertEqual(close["_meta"][SUBSCRIPTION_ID], self.second["message"]["id"])


class TellMeHowThisRequestIsGoing(unittest.TestCase):
    """Progress on the call's own stream, a lost reply, and a keyed retry with a new ID."""

    def setUp(self) -> None:
        self.events = load("progress-request-status.json")["events"]
        self.calls = requests(self.events, "tools/call")
        self.imported = next(c for c in self.calls if c["message"]["params"]["name"] == "import_tasks")
        self.writes = [c for c in self.calls if c["message"]["params"]["name"] == "add_task"]

    def test_progress_belongs_to_the_request_not_the_listen_stream(self) -> None:
        token = self.imported["message"]["params"]["_meta"]["progressToken"]
        progress = notifications(self.events, "notifications/progress")
        self.assertEqual([p["message"]["params"]["progress"] for p in progress], [1, 2])
        for event in progress:
            self.assertEqual(event["message"]["params"]["progressToken"], token)
            self.assertNotIn("_meta", event["message"]["params"])
        for event in notifications(self.events, "notifications/resources/updated"):
            self.assertIn(SUBSCRIPTION_ID, event["message"]["params"]["_meta"])

    def test_progress_stops_before_the_lost_reply(self) -> None:
        reply = response_to(self.events, self.imported)
        self.assertTrue(reply["dropped"])
        self.assertTrue(all(p["seq"] < reply["seq"] for p in notifications(self.events, "notifications/progress")))

    def test_lost_reply_times_out_and_the_client_cancels(self) -> None:
        errors = observations(self.events, "MCPError")
        self.assertEqual([e["code"] for e in errors], [-32001, -32001])
        cancelled = notifications(self.events, "notifications/cancelled", side="client")
        self.assertEqual(
            [c["message"]["params"]["requestId"] for c in cancelled],
            [self.imported["message"]["id"], self.writes[0]["message"]["id"]],
        )

    def test_request_ids_are_never_reused(self) -> None:
        ids = [r["message"]["id"] for r in requests(self.events)]
        self.assertEqual(len(ids), len(set(ids)))

    def test_client_reconciles_the_unkeyed_import_by_reading(self) -> None:
        (read,) = requests(self.events, "resources/read")
        self.assertGreater(read["seq"], response_to(self.events, self.imported)["seq"])
        self.assertEqual([o["revision"] for o in observations(self.events, "board read")], [2])

    def test_keyed_retry_is_a_new_request_and_is_deduplicated(self) -> None:
        first, retry = self.writes
        self.assertNotEqual(first["message"]["id"], retry["message"]["id"])
        self.assertEqual(first["message"]["params"]["arguments"], retry["message"]["params"]["arguments"])
        self.assertIn("operation_key", retry["message"]["params"]["arguments"])

        self.assertTrue(response_to(self.events, first)["dropped"])
        retried = response_to(self.events, retry)["message"]["result"]
        self.assertTrue(retried["content"][0]["text"].startswith("Already applied: "))

        updates = notifications(self.events, "notifications/resources/updated")
        self.assertFalse([u for u in updates if u["seq"] > retry["seq"]], "the retry changed nothing")
        (board,) = observations(self.events, "board state")
        self.assertEqual(board["tasks"], ["Plan", "Build", "Ship"])


if __name__ == "__main__":
    unittest.main()
