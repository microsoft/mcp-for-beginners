# Pagination and big result sets

Dis lesson target [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Level:** Intermediate. **Estimated time:** 45–90 minutes, no count setup
and downloads. Use CPython `3.13.17` and di official `mcp` SDK `2.3.0`.

Before you start, complete [practical implementation](../README.md) or make sure say you
fit run Python client and server through standard input/output
(`stdio`). Cursor na bookmark wey server provide for di next page; an
opaque cursor na one wey client dey treat as value wey e no interpret.

Learn how to return pages wey get limit, carry opaque cursor, keep stable order,
and reject cursor wey no valid. Di runnable
[server](../../../../04-PracticalImplementation/pagination/server.py) and [client](../../../../04-PracticalImplementation/pagination/client.py) use di official SDK.

## Why use pagination?

If you return whole database or directory, e fit finish memory, delay di first
useful response, and pass wetin client fit handle for context or request budget. Fetch and
process one page wey get limit at a time.

MCP support cursor pagination for `tools/list`, `resources/list`,
`prompts/list`, and `resources/templates/list`. One page get entries and,
when another page dey, `nextCursor`. Client send dat exact value as
`cursor` for di next request. If e no dey or na null `nextCursor` e go end di traversal.

```mermaid
sequenceDiagram
    participant Client
    participant Server
    Client->>Server: resources/list, no cursor
    Server-->>Client: Items 001-004, nextCursor
    Client->>Server: resources/list, cursor from previous page
    Server-->>Client: Items 005-008, nextCursor
    Client->>Server: resources/list, cursor from previous page
    Server-->>Client: Items 009-012, no nextCursor
```

## Run di complete example

From dis directory, use Python `3.13.17`:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r ..\samples\python\requirements-test.txt
python client.py
python -m pytest -q ..\samples\python\tests
```

Di client start im own subprocess and print all twelve item names as JSON.
Di test suite cover dis catalog, one empty-cursor fixture, di caching lab
and di practical Python sample.
Look for `"items": ["Item 001", ... "Item 012"]` and
`"supported_versions"` wey get `2026-07-28`. Di exact JSON dey printed for
one line. To stop early, press Ctrl+C.

If PowerShell block activation, use di interpreter direct instead:
`.\.venv\Scripts\python.exe -m pip install -r ..\samples\python\requirements-test.txt`,
then `.\.venv\Scripts\python.exe client.py` and
`.\.venv\Scripts\python.exe -m pytest -q ..\samples\python\tests` after
installation. If import fail, check say di install command work
for di active environment.

**Windows troubleshooting:** Discovery fit time out even when
`PYTHONUNBUFFERED=1`dey. If client or tests time out while dem dey wait for
`server/discover`, check your Python and `mcp` versions, record di error,
and no assume say di catalog don finish traversal.

Di catalog dey public, e no dey change, and e small by design: twelve resources
wey dem serve in pages of four. E no show database performance or
authorization. Both endpoints na local stdio processes, no be remote services.

## Understand di implementation

### Server callbacks

[server.py](../../../../04-PracticalImplementation/pagination/server.py) use di low-level SDK `on_list_resources` callback
because e need control paging directly. Callback na function wey di
SDK call when request reach. Dis callback receive pagination
parameters and return one `ListResourcesResult`. Di SDK add di server
details and cache hints: private mean say di result no be for shared cache,
and zero lifetime mean say make dem no reuse am as fresh result.

Di server sabi only exact bookmarks wey e fit issue for catalog
version `v1`. E no dey change any random input to list offset without checking am.
Empty, malformed, out-of-range, or stale cursor go return `-32602`
(`Invalid Params`), instead of quietly restarting from di first page. Dis
server no dey issue `""`, so for dis case, empty cursor na simply one wey e no
issue. Another server fit issue `""` as real cursor; see
[Know di difference between empty cursor and one wey no dey](#tell-an-empty-cursor-from-an-omitted-one).
`resources/read` only resolve URIs wey dey inside di same catalog; any unknown
item go also return `-32602`.

Di way dem write dese bookmarks no be client API. Clients
no suppose parse am, increase am, or create their own bookmarks.

### Client traversal

[client.py](../../../../04-PracticalImplementation/pagination/client.py) choose di current protocol and send
`server/discover` to ask wetin di server support. Di SDK also hold one
discovery result wey don pre-fill when dem choose one version. Dat local result
no prove by itself say server receive request, so client check and
use di real response.

Di traversal go do dis:

1. Request di first page without cursor.
2. Process di entries wey return and read their resources.
3. Pass `next_cursor` back without changing am.
4. Stop only when no next cursor dey. Di check na `cursor is None`, so
   cursor wey be empty string go continue di traversal.
5. Reject cursor wey repeat instead of looping forever.

Di `iter_pages(client)` helper for [client.py](../../../../04-PracticalImplementation/pagination/client.py) do steps 1,
3, 4 and 5, and yield one page at a time.

Dis small demo gather twelve item names so di output go easy to read.
For big datasets, process or yield each page inside di loop instead of
keeping all entries. Also put limit on total pages, time wey don pass, and downstream
resource reads according to your application's budget.

## Know di difference between empty cursor and one wey no dey

Request wey no get `cursor` dey ask for di first page. Request wey get
`cursor: ""` dey ask for any page wey server name with empty string.
Dese na different requests, so treat dem differently.

Di [pagination specification](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/pagination)
talk say:

- Clients **MUST** treat cursors as opaque tokens.
- Empty string na valid cursor, so dem **MUST NOT** treat am as di
  end of results.
- Clients **SHOULD** treat one wey no get `nextCursor` as end of results.
- Invalid cursors **SHOULD** cause error with code `-32602`.
- Clients **MUST NOT** assume say page size no go change.

Di [caching specification](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
add say servers **MUST** use di same `cacheScope` for all response pages
for one list request.

Practice: for Python, compare cursor with `None`. `if not cursor` and
`if cursor:` both treat `""` as “no more pages”, so traversal go stop early
and quietly drop di rest of di list. For TypeScript, compare with
`undefined` instead of checking whether e get value.

Di [pagination tests](../../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) use one small
fixture server wey first `nextCursor` dey `""`. Dem check each case
separately:

| Test | Request | Wetin e prove |
| --- | --- | --- |
| `test_omitted_cursor_requests_the_first_page` | No cursor | Di server return di first page, and im `nextCursor` na `""`, wey mean say more results dey follow. |
| `test_empty_cursor_requests_the_page_it_names` | `cursor: ""` | Di server return di second page, no be di first one. |
| `test_traversal_continues_past_an_empty_cursor` | `iter_pages` | Di traversal no send cursor, then `""`, then `page-3`, e return all five items, and every page get di same `ttlMs` and `cacheScope`. |
| `test_empty_cursor_is_never_served_the_cached_first_page` | Cached first page, then `cursor: ""` | Di SDK client cache only di page wey no get cursor. Di `""` request still reach di server. |

To check di tests yourself, change `if cursor is None` inside `iter_pages` to
`if not cursor` and run dem. Di traversal test fail because e fetch only di first
page. Change am back afterwards.

## Choose cursor strategy

| Data | Approach wey fit | Important limitation |
| --- | --- | --- |
| Catalog wey no dey change | Exact bookmarks wey get version | Reject versions wey don old |
| Table wey dey change | Stable key plus tie-breaker | Set di way insert/and delete go work |
| Snapshot report, fixed for one point in time | Snapshot ID and last key | Make saved snapshots expire |
| Private query | Protect state and tie am to di caller | Check authorization again for every page |

When rows get same sort value, tie-breaker na extra unique value,
like item ID, wey give dem consistent order.

Opaque no mean say e encrypted or hard to guess. Cursor no be authentication
or permission to read item. Base64 represent data as text and e easy to
decode; e no be encryption. Base64 by itself no provide integrity or
confidentiality. For sensitive data, connect any cursor state to di verified
caller, query, sort order, dataset version, and expiry. Reject state wey dem tamper with or
wey don expire, and avoid putting secrets inside cursors.

For databases, do ordering, filtering, and page limits for di data source.
Loading every row first and slicing am afterwards no solve memory pressure.
No assume say directory iteration order go remain stable between page requests.

## Check di behavior

Di [protocol tests](../../../../04-PracticalImplementation/samples/python/tests/test_protocol.py) use real SDK
clients and subprocesses. Dem verify say:

- All three pages get limits, dey ordered and complete, and no overlap.
- Di last page no get continuation cursor.
- Requesting di first page again give same result.
- Invalid and stale cursors fail instead of returning page wey look like success.
- Dem fit read listed resources; unknown resources fail.
- Current result types and cache fields dey present.

Di [pagination tests](../../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) check
cursor wey no dey and empty-string cursor separately, as dem describe for
[Know di difference between empty cursor and one wey no dey](#tell-an-empty-cursor-from-an-omitted-one).
From dis directory, run both files:

```powershell
python -m pytest -q -p no:cacheprovider `
  ..\samples\python\tests\test_protocol.py ..\samples\python\tests\test_pagination.py
```

With di [Inspector CLI setup](../README.md#inspector-cli-setup), run:

```powershell
node $env:INSPECTOR_CLI python server.py `
  --method resources/list --protocol-era modern --connect-timeout 15000
node $env:INSPECTOR_CLI python server.py `
  --method resources/read --uri catalog://items/012 --protocol-era modern
```

Inspector list command fit follow cursors automatically and show all
twelve entries. Use SDK tests to inspect di individual pages wey get four entries.

## Continue learning

**Check:** Why client suppose pass `nextCursor` back without changing am? Na di server
own di bookmark meaning; if you create or change am, e fit select di
wrong page or cause invalid-cursor error.

You don follow three pages wey get limits and learn say cursor no be
authorization grant. Go back to [practical implementation](../README.md), or
continue to [best practices](../../08-BestPractices/README.md) and
[case studies](../../09-CaseStudy/README.md). For more context management,
see di optional [context engineering](../../05-AdvancedTopics/mcp-contextengineering/README.md) lesson.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->