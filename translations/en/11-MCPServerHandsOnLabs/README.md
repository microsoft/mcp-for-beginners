# MCP database and retrieval labs

This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

This optional, advanced path follows module 10 and applies earlier MCP concepts
to a retail scenario. Build a read-only retail analytics server with PostgreSQL,
row-level security (RLS), and product retrieval using Azure OpenAI in Microsoft
Foundry. Use **CPython 3.13.17**, **mcp 2.3.0**, and, optionally,
**MCP Inspector 2.17.0**.
The [pinned dependencies](../../../11-MCPServerHandsOnLabs/solution/requirements.txt) and
[runnable solution](./solution/README.md) belong to this curriculum.
Retrieval-augmented generation (RAG) uses retrieved data to ground a model's
response. A multi-round-trip request (MRTR) lets a server ask a client for
missing input before completing an operation.

## Choose your next lab

These 13 labs use one shared application; they aren't separate servers. Plan
45–90 minutes per lab, excluding setup, downloads, and cloud provisioning.
The early labs explain the design; later labs build on the setup and database
work. The cloud and host exercises are optional and require additional services.
This teaching sample isn't a production certification.

| Lesson | Focus | Source or exercise |
| --- | --- | --- |
| [00 Introduction](./00-Introduction/README.md) | MCP benefits, retail requirements, architecture, enterprise patterns, technologies | Business case and trust boundaries |
| [01 Architecture](./01-Architecture/README.md) | Layers, multi-tenancy, pooling, resource lifetime, errors and trade-offs | `server.py`, `retail.py`, `schema.sql` |
| [02 Security](./02-Security/README.md) | RLS, Azure identity, authorization, audit, testing and threat response | Principal checks, transaction-local context, current HTTP authorization design |
| [03 Setup](./03-Setup/README.md) | Tools, Azure provisioning, containers, connectivity, troubleshooting, workflow | Offline setup first; optional operator-controlled services |
| [04 Database](./04-Database/README.md) | Retail schema, pgvector, RLS, synthetic data, performance, backup and recovery | `schema.sql`, `seed.sql`, real database verification |
| [05 Server](./05-MCP-Server/README.md) | SDK server, pooling, introspection, query execution, context, health, local testing | Official `MCPServer`, discovery, stdio composition |
| [06 Tools](./06-Tools/README.md) | Validation, safe queries, introspection, analytics, errors, optimization | Five routed tools and MRTR store selection |
| [07 Search](./07-Semantic-Search/README.md) | Embeddings, pgvector, semantic/hybrid search, optimization, recommendations | Provider adapter, ingestion, ranking and recommendation tools |
| [08 Testing](./08-Testing/README.md) | Unit/integration tests, debugging, realistic load, monitoring, CI | Offline SDK/wire tests plus opt-in live RLS test |
| [09 VS Code](./09-VS-Code/README.md) | Host settings, chat, debugging, prompts, workspace and multiple servers | Current stdio configuration and explicit request arguments |
| [10 Deployment](./10-Deployment/README.md) | Multi-stage container, Container Apps, networking, PostgreSQL HA, CI/CD, scaling, monitoring | Stdio container and gated remote-deployment exercise; elective [two-replica lab](./10-Deployment/two-replicas/README.md) |
| [11 Monitoring](./11-Monitoring/README.md) | Application Insights, logs, metrics, alerts, dashboards, runbooks | Local telemetry and optional cloud-observability exercises |
| [12 Best practices](./12-Best-Practices/README.md) | Performance, hardening, scaling, operations, cost, community | Measurable capstone and production acceptance gates |

## Start here

**Previous journey:** [module 10](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md).
If you already have equivalent experience running an MCP server and client,
continue with this optional stage. Familiarity with Python, a terminal, basic
SQL, and environment variables is useful.
Read [the introduction](./00-Introduction/README.md), then follow the labs
in order. Start with [offline tests](./solution/README.md#run-without-external-services)
before provisioning anything. Python and dependency downloads are required;
Azure, PostgreSQL, Docker, and VS Code are not required for offline tests.

The app exposes named, parameterized read operations rather than unrestricted
model-written SQL. The lesson on safe querying still covers introspection and
analytics without suggesting that a SQL keyword filter is a security boundary.
Store selection is explicit on each call; a missing selection uses a
multi-round-trip request (MRTR), not connection state.

## Choose the right checks

Offline tests exercise the **actual official SDK**, discovery, JSON-RPC stdio,
required `resultType`, version rejection, all five tools, MRTR, argument
validation, stderr operator logging, and injected database/provider boundaries.
They do **not** prove PostgreSQL RLS, pgvector ranking quality, Azure identity,
Foundry deployment availability, VS Code interoperability, container builds,
or Azure infrastructure.

The live database test runs only when `TEST_DATABASE_URL` identifies an already
provisioned, seeded, disposable lab database. Without that setting, pytest
skips the live test; use a real database to check RLS. The default test command
doesn't deploy cloud resources, start Docker, or incur cloud charges.

## Official references

- [Revision changelog](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
- [Python SDK 2.3.0](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)
- [Authorization](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [Security best practices](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices)
- [MCP community](https://modelcontextprotocol.io/community/communication)

After the capstone, continue to [module 12](../12-tooling/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->