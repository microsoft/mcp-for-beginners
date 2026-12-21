# Best practice dem optimization

Dis lesson dey target [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Use CPython **3.13.17**, **mcp 2.3.0**, and optional Inspector **2.18.0**.
Complete di [shared solution](../solution/README.md) before di capstone.
Allow 45–90 minutes, no count setup and provisioning. Review di previous
labs first. Di live retrieval, database, packaging, and cloud tasks need
dia own optional dependencies.

## Wetin you go learn

- Use measured performance improvements.
- Make application, identity, network, and database boundaries more secure.
- Design deployment patterns wey fit scale.
- Set up monitoring, maintenance, and recovery procedures.
- Control costs without hiding failures.
- Contribute improvements wey MCP community fit reproduce.

## Optimize based on evidence

Keep di named-query and tenant boundaries as dem be while you tune. Start with
query plans, pool wait, and provider latency on known dataset. Make sure say
results remain exact and tenant isolation no change when you compare index, cache, or ranking change.

No disable sequential scans everywhere, set privileged server settings on
ordinary pool checkouts, or increase pool limits just because of CPU count. Count
every replica, ingestion process, maintenance task, and downstream quota.
Timeouts and cancellation must roll back and free connections.

Caching add new data boundary. Key results by tenant, authorization-relevant
identity/policy version, query arguments, and model/corpus version as e fit apply.
Set limit for cache size and lifetime. Revocation and data updates need invalidation.
Di teaching app purposely no get process-global result/embedding cache,
so hidden cache no fit leak one store results give another.

## Keep di security model intact

Review di [security lab](../02-Security/README.md) before you expose any network
endpoint. Production checklist go include current OAuth metadata/PKCE/resource
indicators, exact issuer response validation, audience checks, no token
passthrough, Host/Origin/DNS protection, least privilege, parameterized SQL,
tenant-safe keys, and real RLS negative tests.

No model/tool argument fit give store access. Any continuation handle must dey
explicit, tied to caller, scoped, get expiry, and fit revoke, with authorization
checked again every time dem use am. No ever turn requestState, discovery, database setting,
or persistent connection to identity credential.

Keep runtime, ingestion, migration, backup, and deployment identities separate.
Rotate credentials using approved operator workflow and confirm say old
credentials/handles no work again. No rotate real credentials or weaken
security settings as part of tutorial default test command.

## Plan reliable operations

Promote immutable artifacts with dia source revision, dependency resolution,
test evidence wey dem run, and known gaps. Check protocol behavior again after SDK
upgrades: discovery, required result types, version errors, MRTR, and request
metadata na observable behavior, e no be just package-version checkbox.

Maintain tested backup/restore runbook, failover plan, rollback artifact,
on-call owner, retention policy, and retry policy wey get limit. Budget for logs,
database storage/indexes, embeddings, networking, and idle capacity. Provider
error no mean say you fit return invented embeddings or claim say empty result na
successful result.

Cloud deployment, host interoperability, and service-level objectives need
checks for di matching environment.

## Capstone assessment

| Task | Evidence wey go show say e pass |
| --- | --- |
| Launch di official client | Current discovery plus structured report wey show expected seed totals |
| Show MRTR | Question round wey no do DB work; accept and cancel outcomes |
| Reject store wey no get authorization | No repository/provider call and clear error |
| Check SQL binding/context | Offline contract tests plus real RLS test with one-connection pool |
| Compare retrieval | Authorized semantic/hybrid results and measured relevance set using real embeddings |
| Tune query | Before/and after plans, same correctness, realistic latency data |
| Package di app | Reviewed image contents, non-root runtime, no credentials inside |
| Design remote deployment | Tested token/Origin/tenant boundary before ingress exposure |
| Practice operations | Restore result, rollback criteria, alert owner and redacted telemetry |

Complete every check wey apply before you call di capstone complete.
Passing offline suite by itself no prove live database/cloud behavior
or say e ready for production.

## Contribute responsibly

Open changes with small reproduction, current SDK/spec revision, clear
test commands, and where each sample come from. Use di repository
[contribution guide](../../CONTRIBUTING.md) and
[security policy](../../SECURITY.md) to choose di correct reporting channel.

For more work, add one business report wey get clear limits or evaluate different
retrieval strategy. No expand di server to accept any SQL just to make
di demo more flexible.

## Wetin you don learn

Di full path combine current MCP mechanics, clear authority, coherent
database model, real retrieval adapters, and operations based on evidence.
[Previous: monitoring](../11-Monitoring/README.md) |
[Next: module 12](../../12-tooling/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->