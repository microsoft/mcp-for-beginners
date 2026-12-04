# What replaced the Sampling examples

This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

The standalone blog-abstract and product-description examples have been
removed. Sampling is deprecated under SEP-2577, even when its payload travels
through a multi-round-trip request (MRTR). New implementations should use
direct model-provider APIs. See the [deprecated features registry](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
and [revision changelog](https://modelcontextprotocol.io/specification/2026-07-28/changelog).

## What replaced this

- **Client-owned models:** Use the [LLM clients](../03-llm-client/README.md)
  to keep provider credentials, model selection, and tool approval in the
  client. Examples cover Python, TypeScript, C#, Java, and Rust.
- **Server-owned generation:** Use [direct provider generation](../../05-AdvancedTopics/mcp-sampling/README.md)
  when the server owns the provider configuration. This also replaces the
  deleted direct-LLM comparison, without another copy of that workflow.
- **User input:** Use [MRTR elicitation](../18-multi-round-trip/README.md)
  in Python, TypeScript, or C# for non-sensitive user input, not a deprecated
  Sampling payload. The runnable clients obtain the user's decision before retrying.
- **Explicit context:** Use [allowlisted document arguments](../17-stateless-core/README.md)
  and caller-bound handles instead of a Roots capability.

Keep continuation state opaque and echo it unchanged. State integrity and
expiry don't replace caller authorization or prevent duplicate writes:
authorize each retry and use durable, caller-bound idempotency for mutations.
The [shared Python checks](../tests/python/README.md#protocol-and-security-checks)
retain tampering, expiry, request/caller binding, and replay coverage with an
elicitation-only test fixture.

This route remains as a replacement note for existing bookmarks. No Sampling
assignment or runnable Sampling example remains here.

## What's next

Continue with [MCP Apps](../15-mcp-apps/README.md) or return to
[the learning path](../README.md#your-learning-path).
