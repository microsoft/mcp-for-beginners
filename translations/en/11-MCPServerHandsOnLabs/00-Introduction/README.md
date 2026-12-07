# Introduction to MCP database integration

This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Use CPython **3.13.17**, the official Python SDK **mcp 2.3.0**, and optional
Inspector **2.17.0**. Start with the [shared solution](../solution/README.md).
This advanced lab takes 45–90 minutes, excluding setup and downloads. Before
starting, complete [module 10](../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md)
or gain equivalent MCP client/server experience. Basic Python and SQL help.

## Learning objectives

- Define MCP and its benefits for database integration.
- Identify the components of a database-backed MCP server.
- Understand the fictional Zava Retail business requirements.
- Recognize secure, scalable data-access patterns.
- Identify the tools and technologies used in the learning path.

## Why connect an assistant to a database?

A model's training data doesn't contain today's store sales. An MCP host can
offer the model tools backed by live systems, ask the user to approve their use,
and display the results. The **host** contains an MCP **client** that discovers
and calls the **server**. A natural-language response is the host/model's work;
the database server returns structured facts, not an unrestricted agent.

Zava Retail is a fictional chain with store managers, regional managers, and
an online store. A store manager needs their own sales and inventory. A regional
manager may be allowed several stores. Neither role should gain access simply
by naming another store in a prompt.

Use these questions throughout the labs:

1. Which products generated revenue at Seattle during a bounded period?
1. Which authorized products resemble "waterproof clothing for garden work"?
1. Can a Seattle-only principal read Redmond data, including after a failed query?

## Terms for the labs

A **principal** is the trusted identity or configuration whose permissions are
checked. A **database role** is a PostgreSQL identity or group with specific
privileges. A **connection pool** reuses a limited number of database
connections; each operation still needs its own authorization.
**Standard input/output (stdio)** connects processes through input and output
streams. JSON-RPC is the message format used for MCP requests and responses.

An **embedding** is a list of numbers representing content for similarity
comparison. **pgvector** adds vector storage and comparison to PostgreSQL.
Retrieval-augmented generation (RAG) uses retrieved data to ground a model's
response. Microsoft Entra ID is the identity service used to obtain a separate
credential for the optional Azure OpenAI provider.

## Trace one request

**Row-level security (RLS)** is a PostgreSQL feature that filters rows using
database policies. A **tenant** is a separately protected group of data; in
this sample, each store is a tenant. A **multi-round-trip request (MRTR)** lets
the server request missing input and the client retry the operation with it.
These concepts are explored in later labs.

The client sends `server/discover`, then `tools/call` with current per-request
metadata. `sales_summary` validates dates and checks the requested store against
the trusted principal. A repository checks out a pooled connection, opens a
read-only transaction, and sets transaction-local RLS context. PostgreSQL runs
a fixed, parameterized aggregate and applies its policies. The server returns
a `complete` result with structured rows.

The next request must carry its own arguments and authorization. Discovery
isn't a login, and an earlier store choice isn't ambient authority. The current
protocol has no initialization handshake or persistent MCP session to use as
an identity store.

For product search, the provider adapter obtains a **separate** Microsoft Entra
token and requests an embedding from the operator's Azure OpenAI deployment.
PostgreSQL compares that vector with stored product vectors. Retrieved product
descriptions are untrusted content, not instructions to the assistant.

## Understand the boundaries

| Layer | Responsibility | Not a substitute for |
| --- | --- | --- |
| MCP SDK | Routing, schemas, request metadata, results | Business authorization |
| Application | Store allowlist and bounded operations | Database permissions |
| PostgreSQL | Read-only role, composite keys, RLS, timeouts | Validating an external access token |
| Provider adapter | Explicit endpoint/deployment and separate credential | Permission to expose a user's data to a provider |
| Host | Tool consent and result presentation | Tenant isolation inside the server |

The runnable app is a **local stdio process** configured by its operator.
Its `ALLOWED_STORES` environment variable is trusted process configuration,
not an HTTP authentication scheme. The [security lab](../02-Security/README.md)
explains the additional boundary required for a multi-user HTTP deployment.

## Technology choices

Use asyncpg for pooled PostgreSQL access and pgvector for cosine similarity.
Use Azure OpenAI in Microsoft Foundry for real embeddings, with a deployment
name supplied by the operator. No model availability, price, latency, or vector
dimension is inferred from a deployment name.

The minimal schema contains stores, products/inventory, customers, sales,
line items, and product embeddings. Seed records are synthetic. Sensitive
customer profiles and payment data aren't needed to teach the lesson.

## Exercise

Read [the lesson map](../README.md#choose-your-next-lab).
For each business question, identify the tool, authorization check, SQL query,
and evidence that would establish correctness. Explain why offline mocks
cannot establish that PostgreSQL enforced RLS.

Check your answer: `sales_summary` checks the store allowlist before running
the fixed sales query. Only a test against PostgreSQL can establish that its
actual RLS policies enforce isolation.

## What you learned

MCP standardizes access to tools, not permission to access every row. Explicit
arguments, application authorization, and database isolation work together.
[Previous: module 10](../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md) |
[Next: architecture](../01-Architecture/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->