# Cache catalog wey no go share one tenant data

Dis lesson target [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Level:** Intermediate. **Time wey e go take:** 45–60 minutes, no count setup
and downloads. Use CPython `3.13.17` and di official `mcp` SDK `2.3.0`.

Before you start, finish di [pagination lesson](../pagination/README.md).
E dey use di same catalog idea and di same commands.

Learn how server dey tell clients how long result go still fresh and who fit
use am again. Then see how di SDK client dey serve repeated reads from im cache. Di
runnable [server](../../../../04-PracticalImplementation/caching/server.py) and [client](../../../../04-PracticalImplementation/caching/client.py) dey use di official SDK.
One [TypeScript port](typescript/README.md) dey run di same scenarios with di
TypeScript SDK.

## Wetins you go learn

- Set `ttlMs` and `cacheScope` for result, or make dem come from one server-wide hint.
- Predict which client calls go reach server and which ones go come from cache,
  and prove am by counting requests.
- Choose `cache_mode` values for one call: `use`, `refresh`, or `bypass`.
- Keep private results inside one authorization context when dem dey use one
  shared store.
- Invalidate fresh entry when change notification land, and no ever cache
  multi-round-trip (MRTR) retry.
- Measure prompt-prefix stability separately from catalog-cache hit rate.

## Why cache?

Client dey often ask for same list or resource many times: before each
model turn, after reconnect, or when user open panel. If answer
no change, each request dey waste time and server capacity. Di
[caching specification](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
(SEP-2549) dey allow server attach two hints to complete result:

| Field | Meaning | Example for dis lesson |
| --- | --- | --- |
| `ttlMs` | How many milliseconds client fit consider result fresh. `0` mean say e don stale immediately. | Catalog list: `60000`. Live status: `0`. |
| `cacheScope` | `"public"` if result no get user-specific data, `"private"` if e get. | Catalog items: `public`. Profile: `private`. |

Servers **MUST** include dis hints for complete results from
`server/discover`, di four list methods, and `resources/read`. An
`input_required` result wey come from
[multi-round-trip exchange](../../03-GettingStarted/18-multi-round-trip/README.md)
no fit enter cache.

### TTL no be polling interval

Think of `ttlMs` as best-before date, no be alarm clock. Client dey check
freshness when e need di data, and e go fetch again only if di copy don stale.
Di specification talk say clients **SHOULD NOT** treat TTL as polling interval
wey dey trigger automatic background refetch. Implementations wey choose
to poll **MUST** use jitter and backoff.

Dis cold, warm and expired test dey check am: when entry expire, di
request count no change until your code read di entry again.

## Run di complete example

From dis directory, use Python `3.13.17`:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r ..\samples\python\requirements-test.txt
python client.py
python -m pytest -q ..\samples\python\tests
```

Di client dey start di server as subprocess, read some resources more than
once, and print wetin come back. Every server response carry number wey
dey increase each time read reach di server. If number repeat, e mean say di
client serve dat read from im cache:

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

Di real output spread across more lines. Read am like dis:

- Di second item read na cache hit, so e repeat response 1.
- Live status get `ttlMs: 0`, so both reads go reach di server.
- Di third profile read use `cache_mode="refresh"`. E fetch response 5
  and store am, so di fourth read use response 5 again.

If PowerShell block activation, run `.\.venv\Scripts\python.exe` instead
of `python` for each command.

## Understand di server

[server.py](../../../../04-PracticalImplementation/caching/server.py) dey use di low-level SDK `Server` and set hints in two
ways:

- **Server-wide hint.** `cache_hints={"resources/list": CacheHint(ttl_ms=60000, scope="public")}`
  dey fill both fields for every `resources/list` page. Di specification require
  every page for one list to use di same `cacheScope`, and server-wide hint
  dey make sure say na so e be.
- **Per-result values.** Di `resources/read` handler dey return `ttl_ms` and
  `cache_scope` for each `ReadResourceResult`, because each URI need
  different values. Any field wey handler set go always win over server-wide
  hint.

| Resource | `ttlMs` | `cacheScope` | Why |
| --- | --- | --- | --- |
| `catalog://items/001`–`003` | `300000` | `public` | E dey same for everybody and e hardly dey change. |
| `account://profile` | `30000` | `private` | Di content depend on who dey ask. |
| `status://live` | `0` | `private` | E dey change every read. |
| `report://export` | `30000` | `private` | E ask for format through multi-round-trip exchange first. Client no ever cache am, no matter wetin di hints talk. |

`resources/list` dey return dese six resources three at a time, so di second
page get di cursor `catalog-v1:3`. Di profile and report text dey name di
caller wey `build_server(caller=...)` dey receive am. Dat argument stand for
di identity wey your authentication middleware resolve; e default to "di
user wey don sign in".

Choose `public` only when result no get anything wey concern di caller specially.
Shared gateway or proxy fit serve public result to any user, even if di
original request get authentication.

## Understand di client

Di SDK `Client` dey cache by default. `Client(server, mode="2026-07-28")` dey use one
private in-memory store for dat client and dey follow server hints. Keep
im authorization context fixed for di whole time wey client dey live, even if
no shared store dey. Pass `cache=None` to switch caching off.

Di client dey cache only:

- Di **first page** of `tools/list`, `prompts/list`, `resources/list`, and
  `resources/templates/list`. Continuation pages wey get cursor always reach
  di server. Empty-string cursor count as cursor, e no count as first
  page.
- `resources/read` results, keyed by URI.

Any call wey pass `meta` go always reach server, then e replace di
cached entry.

### No ever cache MRTR retry

A [multi-round-trip exchange](../../03-GettingStarted/18-multi-round-trip/README.md)
dey answer request with `resultType: "input_required"`, then client retry
with `inputResponses` and `requestState`. Di specification talk say interim
results wey get `resultType: "input_required"` no fit enter cache and no dey carry
caching hints. E still talk say results wey come from retrying request through
di multi-round-trip requests mechanism—that is, requests wey carry
`inputResponses` or `requestState`—**MUST NOT** enter cache, because dem depend on
inputs wey no dey part of di cache key.

`report://export` dey show why. Im final result get `ttlMs: 30000` and
`cacheScope: "private"`, but di text depend on di format wey user choose.
If client cache am under URI alone, di next read go use di
previous answer again without asking another time.

Di Python SDK client dey follow di rule for you. E no ever cache result
wey pass through `input_required`, and any call wey you seed with
`input_responses` or `request_state` go always reach server without
reading or writing cache. Every round count as real request: two
reads of `report://export` go reach server four times.

### Choose cache mode

Each call wey fit enter cache accept one `cache_mode`:

| `cache_mode` | E dey read cache? | E dey write cache? | Use am when |
| --- | --- | --- | --- |
| `"use"` (default) | Yes | Yes | Normal reads. |
| `"refresh"` | No | Yes | You know say di data don change, for example after your own write. |
| `"bypass"` | No | No | You need one fresh answer just one time, without disturbing cache. |

### When entries dey evict

TTL no be di only way entry fit go stale. Client dey also evict:

- List first page when continuation cursor return `-32602`
  (`Invalid Params`). Di specification talk say if cursor become
  invalid, client **SHOULD** throw away all cached pages and fetch again from
  di beginning.
- List or resource when matching change event land on
  `subscriptions/listen` stream. Di
  [subscriptions lesson](../../03-GettingStarted/19-subscriptions/README.md)
  dey show di stream itself.

### Invalidate when change notification land

Di specification talk say when relevant notification come in while one
cached response still fresh, di notification **invalidate** di cached
response, and e suppose count as stale immediately. For `2026-07-28`, change
notifications dey come through `subscriptions/listen` stream, so you go only get dem
while one `client.listen(...)` block dey open.

For Python SDK, dis invalidation dey happen **automatically**. You no need write any
eviction code. While listen stream dey open, client dey evict matching
entries before your loop receive di event:

| Event | Entries wey SDK dey evict |
| --- | --- |
| Tools list change | Di cached `tools/list` first page. |
| Prompts list change | Di cached `prompts/list` first page. |
| Resources list change | Di cached `resources/list` and `resources/templates/list` first pages. List change no dey evict `resources/read` entries. |
| Resource update | Di cached `resources/read` entry for only dat URI. |

So di next read after event go reach server exactly one time, and di
read after dat go warm again. If you learn about change for another way,
like webhook, pass `cache_mode="refresh"` yourself for di next read.

`build_server(bus=...)` dey connect one `subscriptions/listen` handler to an
in-memory event bus, so di tests fit publish change while entry still
fresh.

## Share cache store safely

Gateway or multi-user host wey dey share store must separate **authorization
contexts**, no be only users. Same subject fit get different scopes,
tenants, credentials or effective permissions. Di specification talk say private
caches **MUST NOT** share across authorization contexts, including
different access tokens.

Di `AuthorizationContext` helper inside [client.py](../../../../04-PracticalImplementation/caching/client.py) dey create partition
from issuer, subject, tenant, audience, effective scopes, credential
identity and authorization-policy revision. E dey sort scopes before hashing
di fields, so scope order no dey change di partition.

Dis runnable configuration example dey use **test fixtures**, no be real
authentication. For application, fill every field from trusted
authentication and authorization middleware after e validate di credential
and resolve di effective permissions:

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

- `partition` na requirement with custom store. No ever use principal
  ID alone, or trust `clientInfo`, one tool argument or token claims wey never pass validation to
  choose am. Hashing fields no dey validate credentials or give permission.
- `credential_id` na opaque identifier wey trusted middleware assign to
  one validated credential. Change am when token rotate, even if subject
  and scopes no change. No put bearer tokens for cache keys or logs.
- `policy_revision` dey change when effective authorization change, like when
  permission revoke without new token. Dis example dey use scope-based
  policy; include any extra roles or claims wey your policy depend on, or
  switch off cache reuse if you no fit identify equivalent contexts reliably.
- Create new `Client` with new partition anytime **any** of dese
  context fields change, including smaller scopes for same subject.
  No reuse di old client after authorization change.
- `target_id` dey identify server. E required wit custom store wen
  server no be URL, for example stdio subprocess.

Authenticate and authorize before you look up cached private data. TTL
no dey extend when credential go expire, and `cacheScope` e no dey replace
access control for each resource. Profile text and context values for dis lab na
test fixtures; dis lab no dey implement token validator or permission service.

> [!WARNING]
> `share_public=True` dey serve entries wey server mark `"public"` to every
> partition wey enable am too. Enable am only for servers wey you trust to
> label dia results correctly. Private result wey get wrong label fit leak
> between users. Dem no dey share private entries at all, no matter dis setting.

## Count di requests wey reach server

Cache test wey only check client state fit pass even wen client still dey
call server, or e dey serve one caller data give another. Server for dis lab
dey record every request wey im handlers receive, as `(method, cursor or
URI)` pairs for `Counters.requests`. Di TypeScript port dey keep di same record
for `RequestLog`. Each test dey check dat record, and e dey use test clock
instead of waiting for TTL to finish.

| Scenario | Requests wey reach server | Python test | TypeScript test |
| --- | --- | --- | --- |
| Cold read | 1 | `test_cold_warm_and_expired_reads_count_server_requests` | `cold, warm and expired reads count server requests` |
| Warm read inside TTL | 0 more | Same test | Same test |
| Expired read | 1 more for di next read. Expiry by itself no dey send anything. | Same test | Same test |
| Different cursors | 1 for di first page, then 1 for every continuation call, even if cursor repeat | `test_each_distinct_cursor_reaches_the_server` | `the first-page walk is cached and each explicit cursor reaches the server` |
| Empty cursor `""` | 1, dem send am as cursor. E no dey serve di cached first page. | Same Python test, and [test_pagination.py](../../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) | `an empty cursor reaches the server and a refresh restarts from the first page` |
| Caller change for shared store | 1 for each authorization context for di private profile, so 2 for two callers. No caller go ever see di other caller entry. | `test_caller_switch_never_serves_another_contexts_private_entry` | `a caller switch never serves another context's private entry` |
| Resources list change while di list still fresh | 1 more, just once. Later reads go warm again, and read entries go stay cached. | `test_list_changed_invalidates_a_fresh_entry_once` | `a list change invalidates a fresh list entry once` |
| Resource update | 1 more for dat URI only | `test_resource_updated_invalidates_only_that_uri` | `a resource update invalidates only that URI` |
| MRTR exchange or seeded retry | Every round, every time: 2 for each completed read, 1 for each seeded retry | `test_mrtr_results_and_seeded_retries_are_never_cached` | `MRTR rounds and seeded retries are never cached` |

Di [TypeScript port](typescript/README.md) get small differences wey you fit
see for di counts. Im client dey go through every page for cursor-less
`listResources()` call and cache di combined list, so cold list dey send two
requests for here. E no dey evict cached pages for `-32602`, so di lab dey refresh
dem by itself. Im `readResource()` dey also cache result wey e get through
`input_required`, so di TypeScript lab dey run MRTR rounds outside di cache.

### Measure prompt-prefix stability separately

Catalog-cache hit dey save MCP request. Prompt cache wey model provider get
dey save another thing: e dey reuse work only wen di beginning of prompt
match byte-for-byte wit di last time. Dis na two different numbers, so
measure dem separately.

[client.py](../../../../04-PracticalImplementation/caching/client.py) dey render di catalog for model prompt wit
`catalog_prompt_prefix()`. E dey keep server order and e dey leave out
anything wey dey change for each fetch. Ova five model turns (cold, warm, expired,
after list change, then warm again),
`test_prompt_prefix_stability_is_measured_separately_from_cache_hits`
e dey record both numbers:

| Wetin to measure | Result for five turns | Why |
| --- | --- | --- |
| Catalog-cache hit rate | 2 out of 5 first-page reads | Expiry and di list change both force another fetch. |
| Stable prompt prefix | 1 different prefix | Di catalog content no change, so another fetch dey render di same bytes. |
| Prefix wey get fetch timestamp | 5 different prefixes | One value wey dey change dey break prompt-cache reuse, even wen cache hit. |

Low catalog hit rate no mean say you go lose prompt-cache reuse, and
high hit rate no guarantee am. Practice: render text wey model go see from
catalog content only, for stable order, and keep timestamps and request
IDs out of prompt prefix. Prompt caching belong to model provider,
no be MCP, and dis lab no dey call model or measure provider cache.

### Prove say isolation test fit fail

Practice: after you write isolation test, break di code wey e protect and
check say di test fail for di reason wey you expect. For
[client.py](../../../../04-PracticalImplementation/caching/client.py), make `cache_partition()` return di same string for
every context, then run:

```powershell
python -m pytest -q -p no:cacheprovider `
  ..\samples\python\tests\test_caching.py -k caller_switch
```

Bob now dey receive Alice cached profile, and di test dey fail. Di output
get:

```text
AssertionError: assert 'Profile for ... (response 1)' == 'Profile for bob (response 2)'
  - Profile for bob (response 2)
  + Profile for alice (response 1)
```

Undo di change and run di test again before you continue. Test wey still dey
pass wit constant partition no prove say callers dey stay separate.

## Check di behavior

Di [caching tests](../../../../04-PracticalImplementation/samples/python/tests/test_caching.py) dey run real SDK
clients against dis server. Dem dey use test clock instead of waiting. Dem
dey confirm say:

- Dem dey follow di list hint until exactly `ttlMs` don pass, then dem fetch am again.
- Continuation pages always reach server, and stale cursor dey evict di
  cached first page.
- `ttlMs: 0`, `refresh`, and `bypass` dey work as di table above describe.
- For shared store, second principal dey fetch private results again. Wen
  `share_public` dey enabled for both clients, dem dey reuse public results but
  dem no dey reuse private ones.
- Same subject dey reuse private entry only wit same authorization
  context. Smaller scopes, rotated credential, changed policy revision
  or different tenant each force fresh read, even wit `share_public=True`.
- Cold, warm and expired reads, different cursors, caller change, list
  change, resource update and MRTR rounds dey send exactly di requests wey dey inside di
  [request count table](#count-the-requests-that-reach-the-server).
- Dem dey measure prompt-prefix stability separately from catalog-cache hit
  rate: one prefix for five turns, while na only two of dem hit di cache.
- Di documented client dey print di output wey show earlier.

Di [pagination tests](../../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) dey check say
dem dey handle empty cursor and cursor wey dem leave out separately.

From dis directory, run di Python suite:

```powershell
python -m pytest -q -p no:cacheprovider ..\samples\python\tests
```

To run di same scenarios for TypeScript, follow di
[TypeScript port](typescript/README.md).

## Continue to learn

**Check am:** Server dey return `ttlMs: 300000` for `tools/list`. You think say your
client suppose call `tools/list` every five minutes? No. TTL dey tell client how
long e fit trust say im copy still fresh. Fetch again wen you next need di list and di
copy don stale.

Next, learn how change events dey replace polling for di
[subscriptions lesson](../../03-GettingStarted/19-subscriptions/README.md), or
go back to [practical implementation](../README.md).

## Source provenance

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/client/caching.py`,
  `src/mcp/client/client.py`, and `src/mcp/server/caching.py`.
- `@modelcontextprotocol/client@2.4.0` and `@modelcontextprotocol/server@2.4.0`
  for di [TypeScript port](typescript/README.md).
- [Caching specification](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
  and di [2026-07-28 changelog](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
- [Pagination specification](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/pagination).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->