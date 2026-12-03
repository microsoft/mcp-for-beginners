# Run sample

This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

## Create environment

```sh
python -m venv venv
source ./venv/bin/activate
```

## Install dependencies

This sample uses MCP Python SDK 1.x and its legacy streamable HTTP session API.
Use a separate virtual environment from SDK 2.x lessons.

```sh
pip install "mcp[cli]>=2.3.0,<3" "python-dotenv>=1.2.4,<2" "PyJWT>=2.15.1,<3" "requests>=2.34.2,<3"
```

## Generate token

You will need to generate a token that the client will use to talk to the server.

Call:

```sh
python util.py
```

## Run code

Run the code with:

```sh
python server.py
```

In a separate terminal, type:

```sh
python client.py
```

In the server terminal, you should see something like:

```text
Valid token, proceeding...
User exists, proceeding...
User has required scope, proceeding...
```

In the client window, you should text similar to:

```text
Tool result: meta=None content=[TextContent(type='text', text='{\n  "current_time": "2025-10-06T17:37:39.847457",\n  "timezone": "UTC",\n  "timestamp": 1759772259.847457,\n  "formatted": "2025-10-06 17:37:39"\n}', annotations=None, meta=None)] structured_content={'current_time': '2025-10-06T17:37:39.847457', 'timezone': 'UTC', 'timestamp': 1759772259.847457, 'formatted': '2025-10-06 17:37:39'} is_error=False result_type='complete'
```

This means it's all working

### Change the info, to see it failing

Locate this code in *server.py*:

```python
 if not has_scope(has_header, "Admin.Write"):
```

Change it to so it says "User.Write". Your current token doesn't have that permission level, so if you restart the server and try to run the client once more you should see an error similar to the following in the server terminal:

```text
Valid token, proceeding...
User exists, proceeding...
-> Missing required scope!
```

You can either change back your server code or generate a new token that contains this additional scope, up to you.
