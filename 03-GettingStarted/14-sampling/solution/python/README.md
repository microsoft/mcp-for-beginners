# Generate product descriptions with client input

This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Use CPython **3.13.17**, **mcp==2.3.0**, and **openai==3.44.0**.

## Set up and run

From this directory:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
Copy-Item .env.example .env
```

On macOS or Linux, use `source .venv/bin/activate` and `cp .env.example .env`.
Set `OPENAI_BASE_URL`, `OPENAI_API_KEY`, and `OPENAI_MODEL` for your chosen
OpenAI-compatible provider, including Azure OpenAI's `/openai/v1/` endpoint.
Never commit `.env`.

```powershell
python client.py
```

The client starts `server.py` over stdio with the active Python executable,
explicitly discovers MCP 2026-07-28, creates a paprika product, and lists
products. Its callback reuses
[`provider.py`](../../code/python/provider.py); only the client holds provider
credentials. No mock completion or legacy fallback exists in production code.

## What you learn and verify

`create_product` declares `Annotated[CreateMessageResult, Resolve(...)]`.
Its deterministic `Sample` question travels in an MRTR `InputRequiredResult`.
The SDK client invokes the callback and retries with `inputResponses` and a
sealed `requestState`. It doesn't send `initialize` or require a back-channel.
The server validates text, then assigns an ID and appends the product;
`get_products` returns the process-local catalog.

The SDK protects state integrity, request binding, and expiry. Stdio has no
authenticated principal. State isn't single-use: identical completed-call
replay can create another product. This educational in-memory catalog isn't
a persistent store or production idempotency mechanism.

Run the [shared Python tests](../../../tests/python/README.md) from the
repository root. They verify MRTR success, raw intermediate results,
tamper/cross-request replay rejection, expiry, missing callbacks, and the real
provider callback with only its cloud boundary mocked.
Live provider execution requires credentials and a configured provider.

Source pattern: [official SDK dependencies](https://py.sdk.modelcontextprotocol.io/handlers/dependencies/).

## Check your understanding

Which side holds the model provider credentials? The client, not the MCP server.

## What's next

Continue with [MCP Apps](../../../15-mcp-apps/README.md).
