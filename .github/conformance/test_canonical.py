"""Exercise the canonical gateway, not a replacement conformance fixture."""

import asyncio
from pathlib import Path
import sys
import unittest

import httpx2
from mcp import Client
from mcp.client.streamable_http import streamable_http_client

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "03-GettingStarted" / "tests"))
from modern_wire import VERSION, running

SERVER = ROOT / "03-GettingStarted" / "17-stateless-core" / "solution" / "python" / "server.py"


class CanonicalGatewayTests(unittest.IsolatedAsyncioTestCase):
    @classmethod
    def setUpClass(cls):
        cls.server = running([sys.executable, str(SERVER)], http=True)
        cls.wire = cls.server.__enter__()

    @classmethod
    def tearDownClass(cls):
        cls.server.__exit__(None, None, None)

    async def test_listen_ack_arrives_before_stream_ends_and_call_can_run_alongside(self):
        async with httpx2.AsyncClient(
            headers={"Authorization": "Bearer local-alice"}, trust_env=False,
        ) as http:
            transport = streamable_http_client(url=self.wire.url, http_client=http)
            async with Client(transport, mode=VERSION) as client:
                async with asyncio.timeout(3):
                    async with client.listen(tools_list_changed=True) as stream:
                        self.assertTrue(stream.subscription_id)
                        self.assertTrue(stream.honored.tools_list_changed)
                        tools = await client.list_tools()
                        self.assertEqual({tool.name for tool in tools.tools}, {"create_basket", "add_document"})

    async def test_replica_identifies_itself_without_using_identity_as_authorization(self):
        result = self.wire.call("server/discover")["result"]
        info = result["_meta"]["io.modelcontextprotocol/serverInfo"]
        self.assertEqual(info["version"], "1.0.0")
        self.wire.call("server/discover", owner="unknown")
        self.assertEqual(self.wire.status, 401)


if __name__ == "__main__":
    unittest.main()
