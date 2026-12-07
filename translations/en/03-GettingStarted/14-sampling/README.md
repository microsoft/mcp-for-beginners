# Where lesson 3.14 moved: ask a user or a model

This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

The standalone blog-abstract and product-description examples have been
removed. Sampling is deprecated under SEP-2577, even when its payload travels
through a multi-round-trip request (MRTR). New implementations should use
direct model-provider APIs. See the [deprecated features registry](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
and [revision changelog](https://modelcontextprotocol.io/specification/2026-07-28/changelog).

## What replaced this

Pick the row that matches what you're trying to do:

| You want to… | Go to | Why |
| --- | --- | --- |
| **Ask a user** for a missing, non-sensitive value | [3.18 multi round-trip requests](../18-multi-round-trip/README.md) | The server returns an `input_required` result with an elicitation request, and the client retries with the user's answer. Python, TypeScript, and C# examples are runnable. |
| **Ask a model** to generate text from your server | [5.6 Call a model directly](../../05-AdvancedTopics/mcp-sampling/README.md) | The server owns the provider configuration, cost limits, and credentials. This also replaces the deleted direct-LLM comparison. |
| **Ask a model** from your client or host | [3.3 LLM clients](../03-llm-client/README.md) | The client keeps provider credentials, model selection, and tool approval. Examples cover Python, TypeScript, C#, Java, and Rust. |
| **Give the server context**, such as which document to use | [3.17 stateless core](../17-stateless-core/README.md) and [5.4 explicit context](../../05-AdvancedTopics/mcp-root-contexts/README.md) | Use allowlisted arguments, resource URIs, and caller-bound handles instead of a Roots capability. |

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

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->