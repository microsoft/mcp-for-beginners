# Cache results with `ttlMs` and `cacheScope`

This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Level:** Intermediate. **Estimated time:** 45–60 minutes, excluding setup
and downloads. Use CPython `3.13.17` and the official `mcp` SDK `2.3.0`.

Before starting, complete the [pagination lesson](../pagination/README.md).
It uses the same catalog idea and the same commands.

Learn how a server tells clients how long a result stays fresh and who may
reuse it. Then watch the SDK client serve repeat reads from its cache. The
runnable [server](server.py) and [client](client.py) use the official SDK.

## Learning objectives

- Set `ttlMs` and `cacheScope` on a result, or fill them from a server-wide hint.
- Predict which client calls reach the server and which are served from cache.
- Choose `cache_mode` values for a single call: `use`, `refresh`, or `bypass`.
- Keep private results inside one authorization context when a cache store is
  shared.

## Why cache?

A client often asks for the same list or resource many times: before each
model turn, after a reconnect, or when a user opens a panel. If the answer
hasn't changed, each request wastes time and server capacity. The
[caching specification](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
(SEP-2549) lets the server attach two hints to a complete result:

| Field | Meaning | Example in this lesson |
| --- | --- | --- |
| `ttlMs` | How many milliseconds the client may consider the result fresh. `0` means immediately stale. | Catalog list: `60000`. Live status: `0`. |
| `cacheScope` | `"public"` if the result has no user-specific data, `"private"` if it does. | Catalog items: `public`. Profile: `private`. |

Think of `ttlMs` as a best-before date, not an alarm clock. The client checks
freshness when it needs the data and fetches again only if the copy is stale.
Clients shouldn't treat a TTL as a polling interval. If you do poll, the
specification requires jitter and backoff.

Servers **must** include these hints on complete results from
`server/discover`, the four list methods, and `resources/read`. An
`input_required` result from a
[multi-round-trip exchange](../../03-GettingStarted/18-multi-round-trip/README.md)
isn't cacheable.

## Run the complete example

From this directory, use Python `3.13.17`:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r ..\samples\python\requirements-test.txt
python client.py
python -m pytest -q ..\samples\python\tests
```

The client starts the server as a subprocess, reads some resources more than
once, and prints what came back. Every server response carries a number that
increases with each read that reaches the server. A repeated number means the
client served that read from its cache:

```json
{
  "supported_versions": ["2026-07-28"],
  "catalog": {"ttl_ms": 60000, "cache_scope": "public"},
  "item_reads": ["Item 001 (response 1)", "Item 001 (response 1)"],
  "live_reads": ["Live status (response 2)", "Live status (response 3)"],
  "profile_reads": [
    "Profile for the signed-in user (response 4)",
    "Profile for the signed-in user (response 4)",
    "Profile for the signed-in user (response 5)",
    "Profile for the signed-in user (response 5)"
  ]
}
```

The real output is indented across more lines. Read it like this:

- The second item read is a cache hit, so it repeats response 1.
- Live status has `ttlMs: 0`, so both reads reach the server.
- The third profile read uses `cache_mode="refresh"`. It fetches response 5
  and stores it, so the fourth read reuses response 5.

If PowerShell blocks activation, run `.\.venv\Scripts\python.exe` in place
of `python` for each command.

## Understand the server

[server.py](server.py) uses the low-level SDK `Server` and sets hints in two
ways:

- **Server-wide hint.** `cache_hints={"resources/list": CacheHint(ttl_ms=60000, scope="public")}`
  fills both fields on every `resources/list` page. The specification requires
  every page of one list to use the same `cacheScope`, and a server-wide hint
  keeps that true.
- **Per-result values.** The `resources/read` handler returns `ttl_ms` and
  `cache_scope` on each `ReadResourceResult`, because each URI needs
  different values. A field the handler sets always wins over a server-wide
  hint.

| Resource | `ttlMs` | `cacheScope` | Why |
| --- | --- | --- | --- |
| `catalog://items/001`–`003` | `300000` | `public` | The same for everyone and rarely changes. |
| `account://profile` | `30000` | `private` | The content depends on who's asking. |
| `status://live` | `0` | `private` | Changes on every read. |

Choose `public` only when the result contains nothing specific to the caller.
A shared gateway or proxy may serve a public result to any user, even if the
original request was authenticated.

## Understand the client

The SDK `Client` caches by default. `Client(server, mode="2026-07-28")` uses a
private in-memory store for that client and honors the server's hints. Keep
its authorization context fixed for the client's lifetime, even without a
shared store. Pass `cache=None` to turn caching off.

The client caches only:

- The **first page** of `tools/list`, `prompts/list`, `resources/list`, and
  `resources/templates/list`. Continuation pages with a cursor always reach
  the server.
- `resources/read` results, keyed by URI.

It never caches a result reached through `input_required`, or a retry that
carries `inputResponses` or `requestState`. The specification forbids
caching those, because the answer depends on inputs that aren't in the cache
key. A call that passes `meta` always reaches the server and then replaces
the cached entry.

Each cacheable call accepts a `cache_mode`:

| `cache_mode` | Reads the cache? | Writes the cache? | Use it when |
| --- | --- | --- | --- |
| `"use"` (default) | Yes | Yes | Normal reads. |
| `"refresh"` | No | Yes | You know the data changed, for example after your own write. |
| `"bypass"` | No | No | You need a one-off fresh answer without disturbing the cache. |

### When entries are evicted

A TTL isn't the only way an entry goes stale. The client also evicts:

- A list's first page when a continuation cursor returns `-32602`
  (`Invalid Params`). The specification says a client should discard cached
  pages and start again when a cursor becomes invalid.
- A list or resource when a matching change event arrives on a
  `subscriptions/listen` stream. The
  [subscriptions lesson](../../03-GettingStarted/19-subscriptions/README.md)
  shows this.

## Share a cache store safely

A gateway or multi-user host that shares a store must separate **authorization
contexts**, not just users. The same subject can have different scopes,
tenants, credentials or effective permissions. The specification says private
caches **must not** be shared across authorization contexts, including
different access tokens.

The `AuthorizationContext` helper in [client.py](client.py) creates a partition
from the issuer, subject, tenant, audience, effective scopes, credential
identity and authorization-policy revision. It sorts scopes before hashing
the fields, so scope order doesn't change the partition.

This runnable configuration example uses **test fixtures**, not real
authentication. In an application, populate every field from trusted
authentication and authorization middleware after it validates the credential
and resolves the effective permissions:

```python
from mcp.client.caching import CacheConfig, InMemoryResponseCacheStore
from client import AuthorizationContext

context = AuthorizationContext(
    issuer="https://issuer.example",
    subject="alice",
    tenant="team-a",
    audience="https://contoso.example/mcp",
    scopes=frozenset({"profile:read"}),
    credential_id="fixture-credential-1",
    policy_revision="fixture-policy-1",
)
store = InMemoryResponseCacheStore()
cache = CacheConfig(
    store=store,
    partition=context.cache_partition(),
    target_id="https://contoso.example/mcp",
)
```

- `partition` is required with a custom store. Never use only the principal
  ID, or trust `clientInfo`, a tool argument or unvalidated token claims to
  choose it. Hashing fields doesn't validate credentials or grant permission.
- `credential_id` is an opaque identifier assigned by trusted middleware to
  one validated credential. Change it on token rotation, even when subject
  and scopes are unchanged. Don't put bearer tokens in cache keys or logs.
- `policy_revision` changes when effective authorization changes, such as a
  permission revocation without a new token. This example uses a scope-based
  policy; include any additional roles or claims your policy depends on, or
  disable cache reuse if you cannot reliably identify equivalent contexts.
- Construct a new `Client` with the new partition whenever **any** of these
  context fields changes, including reduced scopes for the same subject.
  Don't reuse the old client after an authorization change.
- `target_id` identifies the server. It's required with a custom store when
  the server isn't a URL, for example a stdio subprocess.

Authenticate and authorize before looking up cached private data. A TTL
doesn't extend a credential's validity, and `cacheScope` doesn't replace
per-resource access controls. This lab's profile text and context values are
fixtures; the lab doesn't implement a token validator or a permission service.

> [!WARNING]
> `share_public=True` serves entries the server marked `"public"` to every
> partition that also enables it. Enable it only for servers you trust to
> label their results correctly. A mislabeled private result would leak
> between users. Private entries are never shared, whatever this setting is.

## Validate behavior

The [caching tests](../samples/python/tests/test_caching.py) run real SDK
clients against this server. They use a test clock instead of waiting. They
verify that:

- The list hint is honored until exactly `ttlMs` has passed, then refetched.
- Continuation pages always reach the server, and a stale cursor evicts the
  cached first page.
- `ttlMs: 0`, `refresh`, and `bypass` behave as the table above describes.
- In a shared store, a second principal refetches private results. With
  `share_public` enabled on both clients, public results are reused but
  private ones aren't.
- The same subject reuses a private entry only with the same authorization
  context. Reduced scopes, a rotated credential, a changed policy revision
  or a different tenant each force a fresh read, even with `share_public=True`.
- The documented client prints the output shown earlier.

## Continue learning

**Check:** A server returns `ttlMs: 300000` for `tools/list`. Should your
client call `tools/list` every five minutes? No. The TTL tells the client how
long its copy stays fresh. Fetch again when you next need the list and the
copy is stale.

Next, learn how change events replace polling in the
[subscriptions lesson](../../03-GettingStarted/19-subscriptions/README.md), or
return to [practical implementation](../README.md).

## Source provenance

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/client/caching.py`,
  `src/mcp/client/client.py`, and `src/mcp/server/caching.py`.
- [Caching specification](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
  and the [2026-07-28 changelog](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
