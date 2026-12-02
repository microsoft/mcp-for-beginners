# Run sample

This sample starts an MCP Server with a middleware that checks for a valid Authorization header.

## Install dependencies

This sample uses MCP Python SDK 1.x and its legacy streamable HTTP session API.
Use a separate virtual environment from SDK 2.x lessons.

```bash
pip install "mcp[cli]>=1.30.0,<2" requests
```

## Start server

```bash
python server.py
```

Before starting the client, set the Authorization header in `client.py` to
`Bearer` followed by a space and the toy token `secret-token` from `server.py`.
This fixed credential is for local demonstration only; use real authentication
and secure credential storage in production.

Start the client in another terminal:

```bash
python client.py
```

You should see a result similar to:

```text
2025-09-30 13:25:54 - mcp_client - INFO - Tool result: meta=None content=[TextContent(type='text', text='{\n  "current_time": "2025-09-30T13:25:54.311900",\n  "timezone": "UTC",\n  "timestamp": 1759238754.3119,\n  "formatted": "2025-09-30 13:25:54"\n}', annotations=None, meta=None)] structuredContent={'current_time': '2025-09-30T13:25:54.311900', 'timezone': 'UTC', 'timestamp': 1759238754.3119, 'formatted': '2025-09-30 13:25:54'} isError=False
```

this means the credential being sent through is being allowed.

Try changing the credential in `client.py` to "secret-token2", then you should see this text as part of the response:

```text
2025-09-30 13:27:44 - httpx - INFO - HTTP Request: POST http://localhost:8000/mcp "HTTP/1.1 403 Forbidden"
```

this means you were authenticated (you had a credential), but it was invalid.