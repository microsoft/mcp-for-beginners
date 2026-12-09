# Python practical server and client

This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Use CPython `3.13.17`, the official `mcp` SDK `2.3.0`, and pytest `9.2.0`.
This is one option in the [practical implementation lesson](../../README.md):
allow 60–120 minutes for the lesson, excluding setup and downloads. You
should be comfortable running Python and understand tools and resources.
You'll run the client, trace a tool call, and distinguish a prompt from a
model response.
An SDK is a library for building an MCP application. A resource template
describes a family of resource addresses, such as `greeting://{name}`.

[server.py](../../../../../04-PracticalImplementation/samples/python/server.py) exposes these features:

| Kind | Name or URI | Purpose |
| --- | --- | --- |
| Tool | `completion` | Return a simulated response from `demo-model` |
| Tool | `add` | Add two integers |
| Resource | `models://` | Describe the local demonstration model |
| Resource template | `greeting://{name}` | Return a personalized greeting |
| Prompt | `review_code` | Construct a code-review prompt |

No model provider is contacted. Temperature and token parameters are
illustrative inputs, not evidence of actual model generation or usage.
Tokens are pieces of text used by a model; temperature normally influences
how varied a model's responses are. Neither setting changes this simulation.

## Install and run

From this directory, using the target Python interpreter:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements-test.txt
$env:PYTHONUNBUFFERED = "1"
python client.py
```

[client.py](../../../../../04-PracticalImplementation/samples/python/client.py) launches and closes its own server subprocess using the
same Python interpreter. Don't start another server in a separate terminal.
It prints JSON containing the discovered version, tool names, sum `12`,
simulated completion, model description, greeting, and review prompt.
For example, find `"sum": "12"` and `"greeting": "Hello, MCP Explorer!"`.

If activation is blocked, run
`.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt`,
then `.\.venv\Scripts\python.exe client.py` without activating. Use that
same interpreter for the tests below. If an import fails, check that the
install succeeded for the interpreter running the client.

**Windows limitation:** Discovery timed out during testing with Python
`3.13.14` and `mcp` `2.3.0`. The setting above unbuffers the client, but the
SDK doesn't forward `PYTHONUNBUFFERED` to the server subprocess. To unbuffer
that process, explicitly configure `env={"PYTHONUNBUFFERED": "1"}` in
`StdioServerParameters` or add `-u` before the server script in its Python
arguments. Neither change is a verified fix for the pagination timeouts.

To let another stdio client launch the server, configure `python server.py`.
Starting that command directly waits for MCP messages over standard
input/output (stdio). Server logs go to standard error (stderr), never
standard output (stdout), which carries protocol messages. There is no remote
listener or OAuth in this sample. OAuth is a framework for granting access to
services.

## Understand current-protocol discovery

Discovery lets a client learn what the server supports. The client selects
`mode="2026-07-28"` so it cannot silently use an older
version. In SDK `2.3.0`, selecting a version also pre-fills a local discovery
result. Calling `session.discover()` alone can return that saved result
without asking the server. To check the actual server, the client sends
`session.send_discover`, validates the response, checks the offered version,
and then uses that response.

Subsequent requests carry their protocol version and client metadata,
information identifying the client. There is no `initialize` /
`notifications/initialized` exchange in this modern flow.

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

## Check and continue

Find `add` in [server.py](../../../../../04-PracticalImplementation/samples/python/server.py) and its call in [client.py](../../../../../04-PracticalImplementation/samples/python/client.py).
Why isn't `review_code` itself a code review? It returns a prompt; it doesn't
call a model.

The client discovers the server and uses its tools, resources, and prompt.
The completion response is simulated, not generated by a model. Return to
the [lesson exercise](../../README.md#exercise) or try
[pagination](../../pagination/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->