# Ask the client's model through MRTR

This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Use the client's model to generate an abstract before creating a blog post.

## What you'll learn

Trace the model request through a multi-round-trip flow and identify its limits.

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
Configure the client's `OPENAI_BASE_URL`, `OPENAI_API_KEY`, and `OPENAI_MODEL`
for your chosen OpenAI-compatible provider. Azure OpenAI endpoints use the
`https://<resource>.openai.azure.com/openai/v1/` form.
Keep `.env` private and don't commit it. Provider requests may incur charges.
The provider receives the post title and draft in the model prompt. Use
non-sensitive content and review your provider's data-handling policies.

```powershell
python server.py
```

Run `python client.py` in a second terminal using the same environment.
The loopback-only stateless MCP endpoint is `http://127.0.0.1:8000/mcp`.
The client creates a blog post and lists posts. Host and Origin checks are
enabled. This local server has no authentication; don't expose it publicly.
The output contains the post's title, content, and generated abstract followed
by the list of posts. The abstract depends on the provider's response.

## What you learn

The server's `Sample` resolver asks for an abstract inside an
`InputRequiredResult`, not through a legacy server-to-client back-channel.
This multi-round-trip (MRTR) flow lets the client supply input and retry the
request.
The client's callback chooses the provider, generates the text, and lets the
SDK retry with `inputResponses` and opaque `requestState`. A completed post
is appended only after a nonempty text answer has been validated.

The SDK encrypts and authenticates state and binds it to the originating
request and expiry. It binds to authenticated identity when configured with
an SDK token verifier; this local unauthenticated example has no identity
binding. Don't put timestamps or other changing values in resolver questions.
The catalog is per process and resets on restart.

State isn't a single-use token: replaying a completed, identical call may
repeat its side effect. Production systems also need authenticated access,
persistent idempotency, and shared state keys across workers. See the
[SDK MRTR security guide](https://py.sdk.modelcontextprotocol.io/handlers/multi-round-trip/).

## Compare provider ownership

`server_direct_llm.py` is an optional comparison: the server owns provider
credentials and doesn't ask the client for model input. Stop the MRTR server
before running it on the same port. This comparison doesn't replace the MRTR
client-model learning objective.

Run the [shared Python tests](../../../tests/python/README.md) from the
repository root. They cover successful MRTR, tampering, cross-request replay,
expiry, and authenticated caller binding. Cloud execution requires credentials;
provider mocks exist only in tests.

## Troubleshooting

If the client can't connect, check that the server is running on port 8000.
For provider errors, check the endpoint, model name, and key in `.env`; don't
share the key or logs containing it.

## Check your understanding

Does protected continuation state prevent identical replay? No. A production
write workflow also needs idempotency and replay handling.

## Summary

The client supplies model-generated input before the server creates the post.

## What's next

Try the [product assignment solution](../../solution/README.md).
