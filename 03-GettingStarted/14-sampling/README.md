# Client-owned model requests with MRTR

This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Level:** Advanced; optional. **Planning estimate:** 60–120 minutes, excluding
setup and service provisioning. **Prerequisite:** Build and test a server and
client in the [core learning path](../README.md#your-learning-path).

**Optional path:** From [the learning path](../README.md#your-learning-path);
then explore [MCP Apps](../15-mcp-apps/README.md) or return to the path.

Keep model selection, credentials, and approval in the client while a server
asks for generated text. The original lesson used server-initiated Sampling
requests over a persistent connection. This replacement teaches the same
blog-abstract and product-description workflows using **multi-round-trip
requests (MRTR)**, without `initialize`, protocol sessions, or a backchannel.

Use CPython 3.13.17 and the official `mcp==2.3.0` SDK. Its compatibility
resolver is still named `Sample`, and its client option is still named
`sampling_callback`. Those SDK names don't imply that this example opens
a legacy Sampling connection. The old Sampling feature is deprecated;
don't build new code around `ctx.session.create_message`.

## Learning objectives

- Ask the client for model-generated input without giving the server a model key.
- Recognize an `InputRequiredResult` and its continuation state.
- Complete a tool through an SDK-managed retry.
- Distinguish state integrity from authorization, persistence, and idempotency.

## Request flow

1. The client explicitly discovers `2026-07-28` and calls `create_blog`.
1. The server's deterministic resolver constructs an abstract request.
1. The server returns an `InputRequiredResult` containing input requests and
   sealed `requestState`. It hasn't created the blog post yet.
1. The client invokes its model callback using client-owned provider settings.
1. The SDK retries the original call with `inputResponses` and `requestState`.
1. The server validates the continuation and the returned text, then appends
   the completed post and returns a complete result.

Each round is a self-contained request. MRTR isn't a protocol session or a
server-initiated RPC connection. Don't hand-edit continuation state or retry
with changed tool arguments.

## Blog abstract example

The complete [HTTP blog server and client](./code/python/README.md) expose
`create_blog` and `get_blogs`. The server binds to
`http://127.0.0.1:8000/mcp` and checks Host and Origin.

The resolver and injected parameter follow the checked-in server:

```python
from typing import Annotated

from mcp.server.mcpserver import Resolve, Sample
from mcp.types import CreateMessageResult, SamplingMessage, TextContent


def request_abstract(title: str, content: str) -> Sample:
    return Sample(
        [SamplingMessage(
            role="user",
            content=TextContent(
                type="text",
                text=f"Write a short abstract. Title: {title}. Draft: {content}",
            ),
        )],
        max_tokens=100,
    )


# Inside create_server(), where server and the process-local posts list exist:
@server.tool()
def create_blog(
    title: str,
    content: str,
    abstract: Annotated[CreateMessageResult, Resolve(request_abstract)],
) -> BlogPost:
    if not isinstance(abstract.content, TextContent) or not abstract.content.text.strip():
        raise ToolError("A nonempty text abstract is required")
    post = BlogPost(
        id=len(posts) + 1,
        title=title,
        content=content,
        abstract=abstract.content.text,
    )
    posts.append(post)
    return post
```

`BlogPost`, `ToolError`, the factory, and the HTTP policy are defined in
[`server.py`](./code/python/server.py). The resolver must be deterministic
and free of catalog mutations: it can run again during continuation.
The tool body mutates the catalog only after valid client input arrives.

### Configure the client

From `code/python`, create a virtual environment and install
`requirements.txt`. If `.env` doesn't exist, copy `.env.example` to `.env`,
then set:

- `OPENAI_BASE_URL`: your OpenAI-compatible provider endpoint.
- `OPENAI_API_KEY`: a client-owned credential.
- `OPENAI_MODEL`: your selected model or deployment.

Azure OpenAI can use its `/openai/v1/` endpoint. Keep `.env` out of Git.
The provider receives the example title and draft; use non-sensitive content
when adapting the example.
Run `python server.py` in one terminal and `python client.py` in another.
The provider callback in [`provider.py`](./code/python/provider.py) uses
`AsyncOpenAI`; production code doesn't manufacture a mock completion.

The client uses explicit wire discovery:

```python
from mcp import Client
from mcp.types import DiscoverResult

from provider import handle_sampling


async def create_post():
    async with Client(
        "http://127.0.0.1:8000/mcp",
        mode="2026-07-28",
        sampling_callback=handle_sampling,
    ) as client:
        discovery = DiscoverResult.model_validate(
            await client.session.send_discover("2026-07-28")
        )
        client.session.adopt(discovery)
        result = await client.call_tool(
            "create_blog",
            {"title": "Python", "content": "Python was named after Monty Python."},
        )
        if result.is_error:
            raise RuntimeError(str(result.content))
        return result.structured_content
```

Pinned Python mode seeds a synthetic discovery result. Calling the cached
`discover()` method alone isn't wire evidence. `send_discover` obtains
the server's real capabilities; `adopt` installs them before later calls.
The SDK manages intermediate MRTR results and invokes the callback before
returning the completed tool result.

## Product-description assignment

Implement `create_product(product_name, keywords)` using the same dependency
pattern, then add `get_products`. Keep the model callback in the client.
Validate nonempty text before inserting a product.

The [complete product solution](./solution/README.md) uses stdio.
`python client.py` starts the server with the active Python executable,
discovers its capabilities, creates a paprika product, and lists products.
The client reuses the blog example's provider callback.

The optional `server_direct_llm.py` comparison calls a provider from the
server instead. That changes credential ownership and isn't a replacement
for this lesson's client-owned model workflow.

## Continuation security and limitations

The SDK seals continuation state with authenticated encryption and checks
expiry and request binding. When the HTTP server is configured with an
authenticated token verifier, state is also bound to the caller's subject.
The local unauthenticated blog example and stdio transport don't establish
an authenticated principal.

Reject tampered, expired, wrong-caller, and changed-request continuations.
State sealing alone **doesn't make a continuation single-use**: replaying
the identical completed call can create another item. A production write
workflow needs caller-bound idempotency keys and durable replay handling.

Catalogs and default keys are process-local teaching state. Production
replicas need durable storage, controlled shared keys, expiry management,
per-operation authorization, and restart/replay semantics. Don't treat
protocol version selection or application state as identity.

## Verify the replacement

Run the [shared Python suite](../tests/python/README.md) from the repository root:

```sh
python -m pip install -r 03-GettingStarted/tests/python/requirements.txt
python -m pytest -q 03-GettingStarted/tests/python 03-GettingStarted/samples/python --tb=short
```

The suite exercises real stdio and HTTP servers, actual wire discovery,
intermediate and complete MRTR results, model callback execution with the
provider boundary mocked, tampering, caller/request binding, expiry,
missing callbacks, and identical replay behavior. No cloud credentials
or billable resources are required.

Live provider completions require credentials. A mocked provider test doesn't
establish cloud authorization or model availability.

## Check your understanding

Does sealed continuation state prevent duplicate writes on replay? No. A
production write workflow also needs idempotency and replay handling.

## Summary

The client owns the model request while the server validates continuation
input. Secure state sealing doesn't replace authorization or replay handling.

## References

- [Official Python SDK dependency resolvers](https://py.sdk.modelcontextprotocol.io/handlers/dependencies/)
- [Current MCP lifecycle](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle)
- [Deprecated features](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)

## What's next

[MCP Apps](../15-mcp-apps/README.md)
