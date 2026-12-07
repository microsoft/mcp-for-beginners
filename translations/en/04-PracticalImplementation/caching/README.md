# Cache a catalog without sharing a tenant's data

This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Level:** Intermediate. **Estimated time:** 45–60 minutes, excluding setup
and downloads. Use CPython `3.13.17` and the official `mcp` SDK `2.3.0`.

Before starting, complete the [pagination lesson](../pagination/README.md).
It uses the same catalog idea and the same commands.

Learn how a server tells clients how long a result stays fresh and who may
reuse it. Then watch the SDK client serve repeat reads from its cache. The
runnable [server](../../../../04-PracticalImplementation/caching/server.py) and [client](../../../../04-PracticalImplementation/caching/client.py) use the official SDK.
A [TypeScript port](typescript/README.md) runs the same scenarios with the
TypeScript SDK.

## Learning objectives

- Set `ttlMs` and `cacheScope` on a result, or fill them from a server-wide hint.
- Predict which client calls reach the server and which are served from cache,
  and prove it by counting requests.
- Choose `cache_mode` values for a single call: `use`, `refresh`, or `bypass`.
- Keep private results inside one authorization context when a cache store is
  shared.
- Invalidate a fresh entry when a change notification arrives, and never cache
  a multi-round-trip (MRTR) retry.
- Measure prompt-prefix stability separately from the catalog-cache hit rate.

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

Servers **must** include these hints on complete results from
`server/discover`, the four list methods, and `resources/read`. An
`input_required` result from a
[multi-round-trip exchange](../../03-GettingStarted/18-multi-round-trip/README.md)
isn't cacheable.

### A TTL is not a polling interval

Think of `ttlMs` as a best-before date, not an alarm clock. The client checks
freshness when it needs the data and fetches again only if the copy is stale.
The specification says clients **SHOULD NOT** treat TTL as a polling interval
that triggers automatic background refetches. Implementations that do choose
to poll **MUST** apply jitter and backoff.

The cold, warm and expired test checks this: when an entry expires, the
request count doesn't change until your code reads the entry again.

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

[server.py](../../../../04-PracticalImplementation/caching/server.py) uses the low-level SDK `Server` and sets hints in two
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
| `report://export` | `30000` | `private` | Asks for a format through a multi-round-trip exchange first. The client never caches it, whatever the hints say. |

`resources/list` returns these six resources three at a time, so the second
page has the cursor `catalog-v1:3`. The profile and report text name the
caller that `build_server(caller=...)` receives. That argument stands in for
the identity your authentication middleware resolves; it defaults to "the
signed-in user".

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
  the server. An empty-string cursor counts as a cursor, not as the first
  page.
- `resources/read` results, keyed by URI.

A call that passes `meta` always reaches the server and then replaces the
cached entry.

### Never cache an MRTR retry

A [multi-round-trip exchange](../../03-GettingStarted/18-multi-round-trip/README.md)
answers a request with `resultType: "input_required"`, then the client retries
with `inputResponses` and `requestState`. The specification says interim
results with `resultType: "input_required"` are not cacheable and carry no
caching hints. It also says results produced by retrying a request through
the multi round-trip requests mechanism—that is, requests carrying
`inputResponses` or `requestState`—**MUST NOT** be cached, as they depend on
inputs that are not part of the cache key.

`report://export` shows why. Its final result carries `ttlMs: 30000` and
`cacheScope: "private"`, but the text depends on the format the user chose.
If the client cached it under the URI alone, the next read would reuse the
previous answer without asking again.

The Python SDK client follows the rule for you. It never caches a result
reached through `input_required`, and a call that you seed with
`input_responses` or `request_state` always reaches the server without
reading or writing the cache. Every round counts as a real request: two
reads of `report://export` reach the server four times.

### Choose a cache mode

Each cacheable call accepts a `cache_mode`:

| `cache_mode` | Reads the cache? | Writes the cache? | Use it when |
| --- | --- | --- | --- |
| `"use"` (default) | Yes | Yes | Normal reads. |
| `"refresh"` | No | Yes | You know the data changed, for example after your own write. |
| `"bypass"` | No | No | You need a one-off fresh answer without disturbing the cache. |

### When entries are evicted

A TTL isn't the only way an entry goes stale. The client also evicts:

- A list's first page when a continuation cursor returns `-32602`
  (`Invalid Params`). The specification says that if a cursor becomes
  invalid, the client **SHOULD** discard all cached pages and re-fetch from
  the beginning.
- A list or resource when a matching change event arrives on a
  `subscriptions/listen` stream. The
  [subscriptions lesson](../../03-GettingStarted/19-subscriptions/README.md)
  shows the stream itself.

### Invalidate on a change notification

The specification says that when a relevant notification is received while a
cached response is still fresh, the notification **invalidates** the cached
response and it should be considered immediately stale. In `2026-07-28`, change
notifications arrive on a `subscriptions/listen` stream, so you only get them
while a `client.listen(...)` block is open.

In the Python SDK this invalidation is **automatic**. You don't write any
eviction code. While a listen stream is open, the client evicts the matching
entries before your loop receives the event:

| Event | Entries the SDK evicts |
| --- | --- |
| Tools list changed | The cached `tools/list` first page. |
| Prompts list changed | The cached `prompts/list` first page. |
| Resources list changed | The cached `resources/list` and `resources/templates/list` first pages. A list change doesn't evict `resources/read` entries. |
| Resource updated | The cached `resources/read` entry for that URI only. |

So the next read after the event reaches the server exactly once, and the
read after that is warm again. If you learn about a change some other way,
such as a webhook, pass `cache_mode="refresh"` on the next read yourself.

`build_server(bus=...)` wires a `subscriptions/listen` handler to an
in-memory event bus, so the tests can publish a change while an entry is
still fresh.

## Share a cache store safely

A gateway or multi-user host that shares a store must separate **authorization
contexts**, not just users. The same subject can have different scopes,
tenants, credentials or effective permissions. The specification says private
caches **must not** be shared across authorization contexts, including
different access tokens.

The `AuthorizationContext` helper in [client.py](../../../../04-PracticalImplementation/caching/client.py) creates a partition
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

## Count the requests that reach the server

A cache test that only inspects client state can pass while the client still
calls the server, or while it serves one caller's data to another. The lab's
server records every request its handlers receive, as `(method, cursor or
URI)` pairs in `Counters.requests`. The TypeScript port keeps the same record
in `RequestLog`. Each test asserts on that record, and uses a test clock
instead of waiting for a TTL to run out.

| Scenario | Requests that reach the server | Python test | TypeScript test |
| --- | --- | --- | --- |
| Cold read | 1 | `test_cold_warm_and_expired_reads_count_server_requests` | `cold, warm and expired reads count server requests` |
| Warm read within the TTL | 0 more | Same test | Same test |
| Expired read | 1 more on the next read. Expiry by itself sends nothing. | Same test | Same test |
| Distinct cursors | 1 for the first page, then 1 for every continuation call, even a repeated cursor | `test_each_distinct_cursor_reaches_the_server` | `the first-page walk is cached and each explicit cursor reaches the server` |
| Empty cursor `""` | 1, sent as a cursor. It isn't served the cached first page. | Same Python test, and [test_pagination.py](../../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) | `an empty cursor reaches the server and a refresh restarts from the first page` |
| Caller switch on a shared store | 1 per authorization context for the private profile, so 2 for two callers. Neither caller ever sees the other's entry. | `test_caller_switch_never_serves_another_contexts_private_entry` | `a caller switch never serves another context's private entry` |
| Resources list changed while the list is fresh | 1 more, once. Later reads are warm again, and read entries stay cached. | `test_list_changed_invalidates_a_fresh_entry_once` | `a list change invalidates a fresh list entry once` |
| Resource updated | 1 more for that URI only | `test_resource_updated_invalidates_only_that_uri` | `a resource update invalidates only that URI` |
| MRTR exchange or seeded retry | Every round, every time: 2 per completed read, 1 per seeded retry | `test_mrtr_results_and_seeded_retries_are_never_cached` | `MRTR rounds and seeded retries are never cached` |

The [TypeScript port](typescript/README.md) has a few differences you can
see in the counts. Its client walks every page on a cursor-less
`listResources()` call and caches the combined list, so a cold list sends two
requests here. It doesn't evict cached pages on `-32602`, so the lab refreshes
them itself. Its `readResource()` also caches a result reached through
`input_required`, so the TypeScript lab drives MRTR rounds outside the cache.

### Measure prompt-prefix stability separately

A catalog-cache hit saves an MCP request. A model provider's prompt cache
saves something else: it reuses work only when the start of the prompt is
byte-for-byte the same as last time. These are two different numbers, so
measure them separately.

[client.py](../../../../04-PracticalImplementation/caching/client.py) renders the catalog for a model prompt with
`catalog_prompt_prefix()`. It keeps the server's order and leaves out
anything that changes per fetch. Over five model turns (cold, warm, expired,
after a list change, then warm again),
`test_prompt_prefix_stability_is_measured_separately_from_cache_hits`
records both numbers:

| Measure | Result over five turns | Why |
| --- | --- | --- |
| Catalog-cache hit rate | 2 of 5 first-page reads | Expiry and the list change both force a refetch. |
| Stable prompt prefix | 1 distinct prefix | The catalog content didn't change, so a refetch renders the same bytes. |
| Prefix with a fetch timestamp | 5 distinct prefixes | One volatile value breaks prompt-cache reuse, even on a cache hit. |

A low catalog hit rate doesn't have to cost you prompt-cache reuse, and a
high hit rate doesn't guarantee it. Practice: render model-facing text from
the catalog content only, in a stable order, and keep timestamps and request
IDs out of the prompt prefix. Prompt caching belongs to the model provider,
not to MCP, and this lab doesn't call a model or measure a provider's cache.

### Prove the isolation test can fail

Practice: after you write an isolation test, break the code it protects and
check that the test fails for the reason you expect. In
[client.py](../../../../04-PracticalImplementation/caching/client.py), make `cache_partition()` return the same string for
every context, then run:

```powershell
python -m pytest -q -p no:cacheprovider `
  ..\samples\python\tests\test_caching.py -k caller_switch
```

Bob now receives Alice's cached profile, and the test fails. The output
includes:

```text
AssertionError: assert 'Profile for ... (response 1)' == 'Profile for bob (response 2)'
  - Profile for bob (response 2)
  + Profile for alice (response 1)
```

Undo the change and run the test again before you continue. A test that still
passes with a constant partition doesn't prove that callers are kept apart.

## Validate behavior

The [caching tests](../../../../04-PracticalImplementation/samples/python/tests/test_caching.py) run real SDK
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
- Cold, warm and expired reads, distinct cursors, a caller switch, a list
  change, a resource update and MRTR rounds send exactly the requests in the
  [request count table](#count-the-requests-that-reach-the-server).
- Prompt-prefix stability is measured separately from the catalog-cache hit
  rate: one prefix across five turns, while only two of them hit the cache.
- The documented client prints the output shown earlier.

The [pagination tests](../../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) check that
an empty cursor and an omitted cursor are handled separately.

From this directory, run the Python suite:

```powershell
python -m pytest -q -p no:cacheprovider ..\samples\python\tests
```

To run the same scenarios in TypeScript, follow the
[TypeScript port](typescript/README.md).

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
- `@modelcontextprotocol/client@2.4.0` and `@modelcontextprotocol/server@2.4.0`
  for the [TypeScript port](typescript/README.md).
- [Caching specification](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
  and the [2026-07-28 changelog](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
- [Pagination specification](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/pagination).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->