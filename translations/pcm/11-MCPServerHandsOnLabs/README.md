# MCP database and retrieval labs

Dis lesson dey target [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Dis optional, advanced path dey follow module 10 and use MCP concepts wey we don learn before
for retail situation. Build read-only retail analytics server wit PostgreSQL,
row-level security (RLS), and product retrieval wey dey use Azure OpenAI for Microsoft
Foundry. Use **CPython 3.13.17**, **mcp 2.3.0**, and, if you like,
**MCP Inspector 2.18.0**.
Di [pinned dependencies](../../../11-MCPServerHandsOnLabs/solution/requirements.txt) and
[runnable solution](./solution/README.md) na part of dis curriculum.
Retrieval-augmented generation (RAG) dey use retrieved data to ground wetin model
talk. Request wey make several round trips (MRTR) dey allow server ask client for
input wey no dey before e fit finish operation.

## Choose your next lab

Dis 13 labs dey use one shared application; dem no be separate servers. Plan
45–90 minutes for each lab, no count setup, downloads, and cloud provisioning.
Di early labs explain the design; later labs build on the setup and database
work. Di cloud and host exercises dey optional and need extra services.
Dis teaching sample no be production certification.

| Lesson | Focus | Source or exercise |
| --- | --- | --- |
| [00 Introduction](./00-Introduction/README.md) | MCP benefits, retail requirements, architecture, enterprise patterns, technologies | Business case and trust boundaries |
| [01 Architecture](./01-Architecture/README.md) | Layers, multi-tenancy, pooling, resource lifetime, errors and trade-offs | `server.py`, `retail.py`, `schema.sql` |
| [02 Security](./02-Security/README.md) | RLS, Azure identity, authorization, audit, testing and threat response | Principal checks, transaction-local context, current HTTP authorization design |
| [03 Setup](./03-Setup/README.md) | Tools, Azure provisioning, containers, connectivity, troubleshooting, workflow | Offline setup first; optional services wey operator dey control |
| [04 Database](./04-Database/README.md) | Retail schema, pgvector, RLS, synthetic data, performance, backup and recovery | `schema.sql`, `seed.sql`, real database verification |
| [05 Server](./05-MCP-Server/README.md) | SDK server, pooling, introspection, query execution, context, health, local testing | Official `MCPServer`, discovery, stdio composition |
| [06 Tools](./06-Tools/README.md) | Validation, safe queries, introspection, analytics, errors, optimization | Five routed tools and MRTR store selection |
| [07 Search](./07-Semantic-Search/README.md) | Embeddings, pgvector, semantic/hybrid search, optimization, recommendations | Provider adapter, ingestion, ranking and recommendation tools |
| [08 Testing](./08-Testing/README.md) | Unit/integration tests, debugging, realistic load, monitoring, CI | Offline SDK/wire tests plus live RLS test wey you fit choose to run |
| [09 VS Code](./09-VS-Code/README.md) | Host settings, chat, debugging, prompts, workspace and multiple servers | Current stdio configuration and explicit request arguments |
| [10 Deployment](./10-Deployment/README.md) | Multi-stage container, Container Apps, networking, PostgreSQL HA, CI/CD, scaling, monitoring | Stdio container and remote-deployment exercise wey dey gated; optional [two-replica lab](./10-Deployment/two-replicas/README.md) |
| [11 Monitoring](./11-Monitoring/README.md) | Application Insights, logs, metrics, alerts, dashboards, runbooks | Local telemetry and optional cloud-observability exercises |
| [12 Best practices](./12-Best-Practices/README.md) | Performance, hardening, scaling, operations, cost, community | Capstone wey fit measure and production acceptance gates |

## Start here

**Previous journey:** [module 10](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md).
If you don already get similar experience running MCP server and client,
continue with dis optional stage. E go help if you sabi Python, terminal, basic
SQL, and environment variables.
Read [the introduction](./00-Introduction/README.md), then follow the labs
in order. Start wit [offline tests](./solution/README.md#run-without-external-services)
before you provision anything. You need Python and dependency downloads;
Azure, PostgreSQL, Docker, and VS Code no dey necessary for offline tests.

Di app dey expose named, parameterized read operations instead of unrestricted
SQL wey model write. Di lesson on safe querying still cover introspection and
analytics, but e no dey suggest say SQL keyword filter na security boundary.
Store selection dey explicit for every call; if selection no dey, e go use
request wey make several round trips (MRTR), no be connection state.

## Choose the right checks

Offline tests dey check di **actual official SDK**, discovery, JSON-RPC stdio,
wey dey compulsory `resultType`, version rejection, all five tools, MRTR, argument
validation, stderr operator logging, and injected database/provider boundaries.
Dem **no** prove PostgreSQL RLS, pgvector ranking quality, Azure identity,
Foundry deployment availability, VS Code interoperability, container builds,
or Azure infrastructure.

Di live database test go run only when `TEST_DATABASE_URL` dey show say e don already
provision and seed disposable lab database. If setting no dey, pytest
go skip di live test; use real database to check RLS. Di default test command
no dey deploy cloud resources, start Docker, or cause cloud charges.

## Official references

- [Revision changelog](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
- [Python SDK 2.3.0](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)
- [Authorization](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [Security best practices](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices)
- [MCP community](https://modelcontextprotocol.io/community/communication)

After di capstone, continue go [module 12](../12-tooling/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->