# Python practical server and client

Dis lesson target [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Use CPython `3.13.17`, di official `mcp` SDK `2.3.0`, and pytest `9.2.0`.
Dis na wan option for di [practical implementation lesson](../../README.md):
give di lesson 60–120 minutes, no count setup and downloads. You
suppose sabi how to run Python and understand tools and resources.
You go run di client, trace one tool call, and know di difference between prompt and
model response.
SDK na library wey dem dey use build MCP application. Resource template
dey describe one group of resource addresses, like `greeting://{name}`.

[server.py](../../../../../04-PracticalImplementation/samples/python/server.py) dey provide dese features:

| Kind | Name or URI | Wetin e do |
| --- | --- | --- |
| Tool | `completion` | Return one simulated response from `demo-model` |
| Tool | `add` | Add two integers |
| Resource | `models://` | Describe di local demo model |
| Resource template | `greeting://{name}` | Return one greeting wey get person name |
| Prompt | `review_code` | Construct one code-review prompt |

No model provider dey get contact. Temperature and token parameters na
examples of inputs, dem no prove say model generation or usage really happen.
Tokens na pieces of text wey model dey use; temperature normally dey affect
how much variety dey inside model responses. Neither setting dey change dis simulation.

## Install and run

From dis directory, use di Python interpreter wey you target:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements-test.txt
$env:PYTHONUNBUFFERED = "1"
python client.py
```

[client.py](../../../../../04-PracticalImplementation/samples/python/client.py) dey start and close its own server subprocess using di
same Python interpreter. No start another server for separate terminal.
E dey print JSON wey get discovered version, tool names, sum `12`,
simulated completion, model description, greeting, and review prompt.
For example, find `"sum": "12"` and `"greeting": "Hello, MCP Explorer!"`.

If activation dey blocked, run
`.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt`,
then `.\.venv\Scripts\python.exe client.py` without activating. Use dat
same interpreter for di tests wey dey below. If import fail, check say di
installation succeed for di interpreter wey dey run di client.

**Windows limitation:** Discovery time out during testing wit Python
`3.13.14` and `mcp` `2.3.0`. Di setting wey dey above make di client no buffer output, but di
SDK no dey pass `PYTHONUNBUFFERED` go di server subprocess. To make
dat process no buffer output, configure `env={"PYTHONUNBUFFERED": "1"}` for
`StdioServerParameters` or add `-u` before di server script inside its Python
arguments. Neither change don get confirmation say e fix di pagination timeouts.

To let another stdio client start di server, configure `python server.py`.
Starting dat command direct dey wait for MCP messages over standard
input/output (stdio). Server logs dey go standard error (stderr), never
standard output (stdout), wey dey carry protocol messages. Dis sample no get remote
listener or OAuth. OAuth na framework wey dey give access to
services.

## Understand current-protocol discovery

Discovery dey help client learn wetin server fit do. Di client dey select
`mode="2026-07-28"` so e no fit use old version without telling you
version. For SDK `2.3.0`, choosing one version dey also pre-fill local discovery
result. Calling `session.discover()` by itself fit return dat saved result
without asking di server. To check di real server, di client dey send
`session.send_discover`, validate di response, check di version wey dem offer,
and den use dat response.

Later requests dey carry their protocol version and client metadata,
information wey identify di client. No `initialize` /
`notifications/initialized` exchange dey happen for dis modern flow.

## Run di tests

```powershell
python -m pytest -q tests
```

Di five checks dey start real SDK servers, test every feature, reject
models wey no get support and arguments wey no correct, run both clients wey dem document,
and verify raw stdio result metadata and errors for versions wey no get support.
Di test suite still cover di
[pagination server and client](../../pagination/README.md), including all di
pages, old and invalid cursors, and resources wey no dey.

## Inspect di server

Follow di [Inspector CLI setup](../../README.md#inspector-cli-setup):

```powershell
node $env:INSPECTOR_CLI python server.py `
  --method tools/list --protocol-era modern --connect-timeout 15000
node $env:INSPECTOR_CLI python server.py `
  --method tools/call --tool-name completion --protocol-era modern `
  --tool-arg model=demo-model prompt=Hello
```

Keep di virtual environment active so Inspector go start di same interpreter
and SDK wey dem install.

## Check and continue

Find `add` inside [server.py](../../../../../04-PracticalImplementation/samples/python/server.py) and di call wey dey inside [client.py](../../../../../04-PracticalImplementation/samples/python/client.py).
Why no be `review_code` code review by itself? E dey return prompt; e no dey
call any model.

Di client dey discover di server and use its tools, resources, and prompt.
Di completion response na simulation, model no generate am. Go back to
di [lesson exercise](../../README.md#exercise) or try
[pagination](../../pagination/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->