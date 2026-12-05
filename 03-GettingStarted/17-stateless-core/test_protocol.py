"""Run from a language solution folder; no test-only protocol server."""

from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tests"))
from modern_wire import VERSION, capture_http, check_client_envelopes, content, run_client, running, sample_command

COMMAND = sample_command(sys.argv)


class StatelessTests(unittest.TestCase):
    def test_sdk_client_stdio(self):
        self.assertIn("guide", run_client(COMMAND))

    def test_sdk_client_http_metadata_and_routing(self):
        with running(COMMAND, http=True) as wire, capture_http(wire.url) as (url, messages):
            self.assertIn("guide", run_client(COMMAND, url=url))
            check_client_envelopes(self, messages)
            self.assertIn("server/discover", [request["method"] for request, _, _ in messages])

    def check_discovery(self, wire):
        discovery = wire.call("server/discover")["result"]
        self.assertIn(VERSION, discovery["supportedVersions"])
        self.assertEqual(discovery["resultType"], "complete")
        self.assertGreaterEqual(discovery["ttlMs"], 0)
        self.assertEqual(discovery["cacheScope"], "private")
        listing = wire.call("tools/list")["result"]
        self.assertEqual(listing["resultType"], "complete")
        self.assertEqual(listing["ttlMs"], 0)
        self.assertEqual(listing["cacheScope"], "private")
        names = [tool["name"] for tool in listing["tools"]]
        self.assertEqual(set(names), {"create_basket", "add_document"})
        self.assertEqual(names, [t["name"] for t in wire.call("tools/list")["result"]["tools"]])

    def test_stdio_probe_and_handle(self):
        with running(COMMAND) as wire:
            self.check_discovery(wire)
            basket = content(wire.call("tools/call", {"name": "create_basket", "arguments": {}}))
            result = content(wire.call("tools/call", {"name": "add_document", "arguments": {
                "basket_id": basket["basket_id"], "document": "guide",
            }}))
            self.assertEqual(result["documents"], ["guide"])

    def test_stdio_unsupported_opening(self):
        with running(COMMAND) as wire:
            result = wire.call("server/discover", version="1900-01-01")
            self.assertEqual(result["error"]["code"], -32022)
            self.assertIn(VERSION, result["error"]["data"]["supported"])

    def test_http_two_replicas_and_boundaries(self):
        with running(COMMAND, http=True) as wire:
            self.check_discovery(wire)
            reply = wire.call("tools/call", {"name": "create_basket", "arguments": {}}, chunked=True)
            self.assertEqual(wire.status, 200, reply)
            basket = content(reply)
            first = wire.headers["x-replica"]
            args = {"basket_id": basket["basket_id"], "document": "guide"}
            result = content(wire.call("tools/call", {"name": "add_document", "arguments": args},
                                       chunked=True))
            self.assertNotEqual(first, wire.headers["x-replica"])
            self.assertNotEqual(basket["replica"], result["replica"])
            self.assertNotIn("mcp-session-id", wire.headers)
            self.assertEqual(result["documents"], ["guide"])
            self.assertTrue(wire.call("tools/call", {"name": "add_document", "arguments": args},
                                      owner="bob")["result"]["isError"])
            args["document"] = "../private.txt"
            self.assertTrue(wire.call("tools/call", {"name": "add_document", "arguments": args})["result"]["isError"])
            args["document"] = "guide"
            self.assertEqual(content(wire.call("tools/call", {"name": "add_document", "arguments": args}))["documents"], ["guide"])
            mismatch = wire.call("tools/call", {"name": "create_basket", "arguments": {}},
                                 headers={"Mcp-Name": "add_document"})
            self.assertEqual(mismatch["error"]["code"], -32020)
            self.assertEqual(wire.call("tools/list", version="1900-01-01")["error"]["code"], -32022)
            self.assertEqual(wire.call("tools/list", meta=False)["error"]["code"], -32602)
            wire.call("tools/list", owner="unknown")
            self.assertEqual(wire.status, 401)
            for origin in ("http://localhost", "http://127.0.0.1"):
                wire.call("tools/list", headers={"Origin": origin})
                self.assertEqual(wire.status, 200, origin)
            for origin in ("https://example.com", "", "http://localhost.example", "http://localhost/"):
                wire.call("tools/list", headers={"Origin": origin})
                self.assertEqual(wire.status, 403, origin)


if __name__ == "__main__":
    unittest.main(argv=[sys.argv[0]], verbosity=2)
