"""Verify actual input_required responses and adversarial continuation echoes."""

from pathlib import Path
import sys
import time
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tests"))
from modern_wire import capture_http, check_client_envelopes, response_message, run_client, running, sample_command

COMMAND = sample_command(sys.argv)
CAPABILITIES = {"elicitation": {"form": {}}}
PARAMS = {"name": "preview_note", "arguments": {"topic": "MCP"}}


class MultiRoundTripTests(unittest.TestCase):
    def test_sdk_client_stdio(self):
        for answer, expected in (("brief", "brief note about MCP"),
                                 ("decline", "decline: no note generated"),
                                 ("cancel", "cancel: no note generated"),
                                 ("not-approved", "cancel: no note generated")):
            with self.subTest(answer=answer):
                self.assertIn(expected, run_client(COMMAND, answer=answer + "\n"))

    def test_sdk_client_echo_and_new_id(self):
        with running(COMMAND, http=True) as wire, capture_http(wire.url) as (url, messages):
            self.assertIn("brief note about MCP", run_client(COMMAND, url=url, answer="brief\n"))
            check_client_envelopes(self, messages)
            calls = [(request, response) for request, _, response in messages if request["method"] == "tools/call"]
            self.assertEqual(len(calls), 2)
            for request, _ in calls:
                self.assertIn("form", request["params"]["_meta"]["io.modelcontextprotocol/clientCapabilities"]["elicitation"])
            self.assertNotEqual(calls[0][0]["id"], calls[1][0]["id"])
            pending = response_message(calls[0][1])["result"]
            self.assertEqual(pending["resultType"], "input_required")
            self.assertEqual(calls[1][0]["params"]["requestState"], pending["requestState"])
            self.assertEqual(calls[1][0]["params"]["arguments"], calls[0][0]["params"]["arguments"])
            self.assertEqual(calls[1][0]["params"]["inputResponses"]["style"]["action"], "accept")

    def pending(self, wire):
        response = wire.call("tools/call", PARAMS, capabilities=CAPABILITIES)
        pending = response["result"]
        self.assertEqual(pending["resultType"], "input_required")
        self.assertEqual(pending["inputRequests"]["style"]["method"], "elicitation/create")
        self.assertEqual(pending["inputRequests"]["style"]["params"]["mode"], "form")
        self.assertTrue(pending["requestState"])
        return pending

    def retry(self, wire, pending, action="accept", style="brief", **kwargs):
        return wire.call("tools/call", {
            **PARAMS, "requestState": pending["requestState"],
            "inputResponses": {"style": {
                "action": action, **({"content": {"style": style}} if action == "accept" else {}),
            }},
        }, capabilities=CAPABILITIES, **kwargs)

    def rejected(self, reply):
        # SDKs may represent a tool's validation failure as an error result.
        self.assertTrue("error" in reply or reply.get("result", {}).get("isError"), reply)

    def test_stdio_accept_decline_cancel_and_malformed(self):
        with running(COMMAND) as wire:
            self.assertEqual(wire.call("server/discover")["result"]["resultType"], "complete")
            for action, style in [("accept", "brief"), ("decline", None), ("cancel", None), ("accept", "invalid")]:
                pending = self.pending(wire)
                initial = wire.sent[-1]
                completed = self.retry(wire, pending, action, style)
                self.assertNotEqual(initial["id"], wire.sent[-1]["id"])
                self.assertEqual(wire.sent[-1]["params"]["requestState"], pending["requestState"])
                self.assertEqual(completed["result"]["resultType"], "complete")
                if action == "accept" and style == "brief":
                    self.assertFalse(completed["result"].get("isError", False))
                    self.assertEqual(completed["result"]["content"][0]["text"], "brief note about MCP")
                    # Sealing bounds replay; a read-only preview can safely repeat.
                    self.assertEqual(self.retry(wire, pending)["result"]["content"], completed["result"]["content"])
                else:
                    self.assertTrue(completed["result"]["isError"])

    def test_http_capability_gate_and_state_bindings(self):
        with running(COMMAND, http=True) as wire:
            self.assertEqual(wire.call("server/discover")["result"]["resultType"], "complete")
            gate = wire.call("tools/call", PARAMS)["error"]
            self.assertEqual(gate["code"], -32021)
            self.assertIn("elicitation", gate["data"]["requiredCapabilities"])
            self.assertEqual(wire.call("tools/call", PARAMS,
                                      capabilities={"elicitation": {"url": {}}})["error"]["code"], -32021)
            pending = self.pending(wire)
            self.assertEqual(wire.call("tools/call", {
                **PARAMS, "requestState": pending["requestState"],
            })["error"]["code"], -32021)
            self.rejected(self.retry(wire, {**pending, "requestState": "tampered." + pending["requestState"]}))
            self.rejected(self.retry(wire, pending, owner="bob"))
            self.rejected(wire.call("tools/call", {
                **PARAMS, "arguments": {"topic": "different"}, "requestState": pending["requestState"],
                "inputResponses": {"style": {"action": "accept", "content": {"style": "brief"}}},
            }, capabilities=CAPABILITIES))
            missing = wire.call("tools/call", {**PARAMS, "requestState": pending["requestState"]},
                                capabilities=CAPABILITIES)
            self.assertEqual(missing["result"]["resultType"], "input_required")
            completed = self.retry(wire, pending)
            self.assertEqual(completed["result"]["content"][0]["text"], "brief note about MCP")
            self.assertNotIn("mcp-session-id", wire.headers)
            wire.call("tools/list", owner="unknown")
            self.assertEqual(wire.status, 401)
            wire.call("tools/list", headers={"Origin": "https://example.com"})
            self.assertEqual(wire.status, 403)
            wire.call("tools/list", headers={"Origin": ""})
            self.assertEqual(wire.status, 403)

    def test_expired_state(self):
        with running(COMMAND, http=True, env={"SAMPLE_STATE_TTL_SECONDS": "1"}) as wire:
            self.assertEqual(wire.call("server/discover")["result"]["resultType"], "complete")
            pending = self.pending(wire)
            time.sleep(2.1)
            self.rejected(self.retry(wire, pending))


if __name__ == "__main__":
    unittest.main(argv=[sys.argv[0]], verbosity=2)
