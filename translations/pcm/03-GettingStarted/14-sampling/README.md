# Where lesson 3.14 don move go: ask user or model

Dis lesson dey target [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Dem don
remove the standalone blog-abstract and product-description examples. Dem don deprecate Sampling under SEP-2577, even when e payload dey travel
through request wey make many round trips (MRTR). New implementations suppose use
direct model-provider APIs. See the [deprecated features registry](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
and [revision changelog](https://modelcontextprotocol.io/specification/2026-07-28/changelog).

## Wetin replace am

Choose the row wey match wetin you wan do:

| You wan… | Go to | Why |
| --- | --- | --- |
| **Ask user** for value wey dey miss and no sensitive | [3.18 multi round-trip requests](../18-multi-round-trip/README.md) | The server dey return one `input_required` result with elicitation request, then the client dey try again with the user's answer. The Python, TypeScript, and C# examples dey ready to run. |
| **Ask model** make e generate text from your server | [5.6 Call a model directly](../../05-AdvancedTopics/mcp-sampling/README.md) | The server dey manage provider configuration, cost limits, and credentials. Dis one also replace the deleted direct-LLM comparison. |
| **Ask model** from your client or host | [3.3 LLM clients](../03-llm-client/README.md) | The client dey keep provider credentials, model selection, and tool approval. Examples cover Python, TypeScript, C#, Java, and Rust. |
| **Give the server context**, like which document to use | [3.17 stateless core](../17-stateless-core/README.md) and [5.4 explicit context](../../05-AdvancedTopics/mcp-root-contexts/README.md) | Use allowlisted arguments, resource URIs, and caller-bound handles instead of Roots capability. |

Keep continuation state opaque and echo am back unchanged. State integrity and
expiry no replace caller authorization or stop duplicate writes:
authorize every retry and use durable, caller-bound idempotency for mutations.
The [shared Python checks](../tests/python/README.md#protocol-and-security-checks)
still check tampering, expiry, request/caller binding, and replay coverage with an
elicitation-only test fixture.

Dis route still dey here as replacement note for existing bookmarks. No Sampling
assignment or Sampling example wey ready to run dey here again.

## Wetin come next

Continue with [MCP Apps](../15-mcp-apps/README.md) or go back to
[the learning path](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->