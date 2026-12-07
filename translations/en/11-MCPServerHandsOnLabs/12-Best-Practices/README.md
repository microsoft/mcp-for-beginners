# Best practices and optimization

This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Use CPython **3.13.17**, **mcp 2.3.0**, and optional Inspector **2.17.0**.
Complete the [shared solution](../solution/README.md) before the capstone.
Allow 45–90 minutes, excluding setup and provisioning. Review the preceding
labs first. The live retrieval, database, packaging, and cloud tasks require
their respective optional dependencies.

## Learning objectives

- Apply measured performance optimizations.
- Harden application, identity, network, and database boundaries.
- Design scalable deployment patterns.
- Establish monitoring, maintenance, and recovery procedures.
- Control costs without concealing failures.
- Contribute reproducible improvements to the MCP community.

## Optimize based on evidence

Keep the named-query and tenant boundaries intact while tuning. Start with
query plans, pool wait, and provider latency on a known dataset. Preserve exact
results and tenant isolation when comparing an index, cache, or ranking change.

Don't disable sequential scans globally, set privileged server settings on
ordinary pool checkouts, or expand pool limits from CPU count alone. Account
for every replica, ingestion process, maintenance task, and downstream quota.
Timeouts and cancellation must roll back and release connections.

Caching adds a new data boundary. Key results by tenant, authorization-relevant
identity/policy version, query arguments, and model/corpus version as applicable.
Bound cache size and lifetime. Revocation and data updates need invalidation.
The teaching app intentionally avoids a process-global result/embedding cache,
so no hidden cache can leak one store's results to another.

## Keep the security model intact

Review the [security lab](../02-Security/README.md) before exposing any network
endpoint. A production checklist includes current OAuth metadata/PKCE/resource
indicators, exact issuer response validation, audience checks, no token
passthrough, Host/Origin/DNS protection, least privilege, parameterized SQL,
tenant-safe keys, and real RLS negative tests.

No model/tool argument grants store access. A continuation handle must be
explicit, caller-bound, scoped, expiring, and revocable, with authorization
rechecked on each use. Never turn requestState, discovery, a database setting,
or a persistent connection into an identity credential.

Keep runtime, ingestion, migration, backup, and deployment identities separate.
Rotate credentials using the approved operator workflow and verify that old
credentials/handles no longer work. Don't rotate real credentials or weaken
security settings as part of a tutorial's default test command.

## Plan reliable operations

Promote immutable artifacts with their source revision, dependency resolution,
executed test evidence, and known gaps. Recheck protocol behavior after SDK
upgrades: discovery, required result types, version errors, MRTR, and request
metadata are observable behavior, not a package-version checkbox.

Maintain a tested backup/restore runbook, failover plan, rollback artifact,
on-call owner, retention policy, and bounded retry policy. Budget for logs,
database storage/indexes, embeddings, networking, and idle capacity. A provider
error isn't permission to return invented embeddings or claim an empty
successful result.

Cloud deployment, host interoperability, and service-level objectives require
checks in the corresponding environment.

## Capstone assessment

| Task | Acceptance evidence |
| --- | --- |
| Launch the official client | Current discovery plus a structured report with expected seed totals |
| Demonstrate MRTR | Question round without DB work; accept and cancel outcomes |
| Reject an unauthorized store | No repository/provider call and an explicit error |
| Verify SQL binding/context | Offline contract tests plus real one-connection-pool RLS test |
| Compare retrieval | Authorized semantic/hybrid results and a measured relevance set using real embeddings |
| Tune a query | Before/after plans, same correctness, realistic latency data |
| Package the app | Reviewed image contents, non-root runtime, no embedded credentials |
| Design remote deployment | Tested token/Origin/tenant boundary before ingress exposure |
| Practice operations | Restore result, rollback criteria, alert owner and redacted telemetry |

Complete every applicable check before considering the capstone complete.
Passing the offline suite alone doesn't establish live database/cloud behavior
or production readiness.

## Contribute responsibly

Open changes with a minimal reproduction, current SDK/spec revision, explicit
test commands, and the source of each sample. Use the repository's
[contribution guide](../../CONTRIBUTING.md) and
[security policy](../../SECURITY.md) for the appropriate reporting channel.

For further work, add one bounded business report or evaluate a different
retrieval strategy. Don't broaden the server to arbitrary SQL just to make
the demo more flexible.

## What you learned

The full path combines current MCP mechanics, explicit authority, a coherent
database model, real retrieval adapters, and evidence-based operations.
[Previous: monitoring](../11-Monitoring/README.md) |
[Next: module 12](../../12-tooling/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->