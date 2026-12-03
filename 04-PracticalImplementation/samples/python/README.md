# Python practical server and client

**Targets, checked 2026-12-03:** MCP `2026-07-28`, CPython `3.13.17`,
official `mcp` SDK `2.3.0`, pytest `9.2.0`.

[server.py](server.py) exposes these features:

| Kind | Name or URI | Purpose |
| --- | --- | --- |
| Tool | `completion` | Return a simulated response from `demo-model` |
| Tool | `add` | Add two integers |
| Resource | `models://` | Describe the local demonstration model |
| Resource template | `greeting://{name}` | Return a personalized greeting |
| Prompt | `review_code` | Construct a code-review prompt |

No model provider is contacted. Temperature and token parameters are
illustrative inputs, not evidence of actual model generation or usage.

## Install and run

From this directory, using the target Python interpreter:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements-test.txt
python client.py
```

[client.py](client.py) launches and closes its own server subprocess using the
same Python interpreter. Don't start another server in a separate terminal.
It prints JSON containing the discovered version, tool names, sum `12`,
simulated completion, model description, greeting, and review prompt.

To let another stdio client launch the server, configure `python server.py`.
Starting that command directly waits for MCP messages. Server logs go to
stderr, never stdout. There is no remote listener or OAuth in this sample.

## Understand current-protocol discovery

The client pins `mode="2026-07-28"` so it cannot silently downgrade. In SDK
`2.3.0`, pinning seeds a synthetic discovery cache; calling
`session.discover()` alone doesn't prove a request reached the server.
The client therefore explicitly calls `session.send_discover`, validates the
`DiscoverResult`, checks the offered version, and adopts that real result.

Subsequent requests carry their protocol version and client metadata. There
is no `initialize` / `notifications/initialized` exchange in this modern flow.

## Run the tests

```powershell
python -m pytest -q tests
```

The five checks launch real SDK servers, exercise every feature, reject
unsupported models and malformed arguments, execute both documented clients,
and verify raw stdio result metadata and unsupported-version errors.
The suite also covers the
[pagination server and client](../../pagination/README.md), including all
pages, stale and invalid cursors, and missing resources.

## Inspect the server

Follow the [Inspector CLI setup](../../README.md#inspector-cli-setup):

```powershell
node $env:INSPECTOR_CLI python server.py `
  --method tools/list --protocol-era modern --connect-timeout 15000
node $env:INSPECTOR_CLI python server.py `
  --method tools/call --tool-name completion --protocol-era modern `
  --tool-arg model=demo-model prompt=Hello
```

Keep the virtual environment active so Inspector launches the same interpreter
and installed SDK.
