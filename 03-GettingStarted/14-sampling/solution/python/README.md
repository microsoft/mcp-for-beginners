# Generate product descriptions with client input

This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Use a client-selected model to create a product description.

## What you'll learn

Trace model input through a local stdio client and server.

## Prerequisites

Use CPython **3.13.17**, **mcp==2.3.0**, and **openai==3.44.0**.
You need an OpenAI-compatible provider and a configured model.
Review the [model request lesson](../../README.md) first.

## Set up and run

From this directory:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
if (-not (Test-Path .env)) { Copy-Item .env.example .env }
```

On macOS or Linux, use `source .venv/bin/activate` and
`[ -e .env ] || cp .env.example .env`. The copy step preserves an existing
`.env` file.
Set `OPENAI_BASE_URL`, `OPENAI_API_KEY`, and `OPENAI_MODEL` for your chosen
OpenAI-compatible provider, including Azure OpenAI's `/openai/v1/` endpoint.
Keep `.env` private and don't commit it. Provider requests may incur charges.
The provider receives the product name and keywords in the model prompt. Use
non-sensitive content and review your provider's data-handling policies.

```powershell
python client.py
```

The client starts `server.py` over stdio with the active Python executable,
explicitly discovers MCP 2026-07-28, creates a paprika product, and lists
products. Its callback reuses
[`provider.py`](../../code/python/provider.py); the client uses the provider
credentials. Keep the local `.env` file protected from other processes.
No mock completion or legacy fallback exists in production code.
The output contains the new product's name and generated description followed
by the product list. The description depends on the provider's response.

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

## Troubleshooting

For provider errors, check the endpoint, model name, and key in `.env`; don't
share the key or logs containing it. If the server can't start, check that the
virtual environment has the requirements installed.

## Check your understanding

Which side calls the model provider? The client, not the MCP server.

## Summary

The client supplies a model-generated description before product creation.

## What's next

Continue with [MCP Apps](../../../15-mcp-apps/README.md).
