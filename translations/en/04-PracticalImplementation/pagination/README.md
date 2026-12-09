# Pagination and large result sets

This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Level:** Intermediate. **Estimated time:** 45–90 minutes, excluding setup
and downloads. Use CPython `3.13.17` and the official `mcp` SDK `2.3.0`.

Before starting, complete [practical implementation](../README.md) or be
comfortable running a Python client and server over standard input/output
(`stdio`). A cursor is a server-provided bookmark for the next page; an
opaque cursor is one the client treats as an uninterpreted value.

Learn to return bounded pages, carry an opaque cursor, preserve stable ordering,
and reject invalid cursors. The runnable
[server](../../../../04-PracticalImplementation/pagination/server.py) and [client](../../../../04-PracticalImplementation/pagination/client.py) use the official SDK.

## Why paginate?

Returning an entire database or directory can exhaust memory, delay the first
useful response, and exceed a client's context or request budget. Fetch and
process a bounded page at a time.

MCP supports cursor pagination on `tools/list`, `resources/list`,
`prompts/list`, and `resources/templates/list`. A page contains entries and,
when another page exists, `nextCursor`. The client sends that exact value as
`cursor` in the next request. An absent or null `nextCursor` ends the traversal.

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

## Run the complete example

From this directory, use Python `3.13.17`:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r ..\samples\python\requirements-test.txt
python client.py
python -m pytest -q ..\samples\python\tests
```

The client starts its own subprocess and prints all twelve item names in JSON.
The test suite covers this catalog, an empty-cursor fixture, the caching lab
and the practical Python sample.
Look for `"items": ["Item 001", ... "Item 012"]` and
`"supported_versions"` containing `2026-07-28`. The exact JSON is printed on
one line. To stop early, press Ctrl+C.

If PowerShell blocks activation, use the interpreter directly instead:
`.\.venv\Scripts\python.exe -m pip install -r ..\samples\python\requirements-test.txt`,
then `.\.venv\Scripts\python.exe client.py` and
`.\.venv\Scripts\python.exe -m pytest -q ..\samples\python\tests` after
installation. If an import fails, check that the install command succeeded
in the active environment.

**Windows troubleshooting:** Discovery can time out even with
`PYTHONUNBUFFERED=1`. If the client or tests time out waiting for
`server/discover`, check your Python and `mcp` versions, record the error,
and don't assume the catalog was traversed.

The catalog is public, immutable, and deliberately small: twelve resources
served in pages of four. It doesn't demonstrate database performance or
authorization. Both endpoints are local stdio processes, not remote services.

## Understand the implementation

### Server callbacks

[server.py](../../../../04-PracticalImplementation/pagination/server.py) uses the low-level SDK's `on_list_resources` callback
because it needs to control paging explicitly. A callback is a function the
SDK calls when a request arrives. This callback receives pagination
parameters and returns a `ListResourcesResult`. The SDK adds the server's
details and cache hints: private means the result isn't for a shared cache,
and zero lifetime means it shouldn't be reused as a fresh result.

The server recognizes only the exact bookmarks it can issue for catalog
version `v1`. It never converts arbitrary input into an unchecked list offset.
An empty, malformed, out-of-range, or stale cursor returns `-32602`
(`Invalid Params`), rather than silently restarting the first page. This
server never issues `""`, so here an empty cursor is simply one it didn't
issue. Another server may issue `""` as a real cursor; see
[Tell an empty cursor from an omitted one](#tell-an-empty-cursor-from-an-omitted-one).
`resources/read` resolves only URIs present in the same catalog; an unknown
item also returns `-32602`.

The string representation of these bookmarks isn't a client API. Clients
mustn't parse it, increment it, or manufacture their own bookmarks.

### Client traversal

[client.py](../../../../04-PracticalImplementation/pagination/client.py) selects the current protocol and sends
`server/discover` to ask what the server supports. The SDK also holds a
pre-filled discovery result when a version is selected. That local result
alone doesn't prove the server received a request, so the client checks and
uses the actual response.

The traversal then:

1. Requests the first page without a cursor.
2. Processes the returned entries and reads their resources.
3. Passes `next_cursor` back unchanged.
4. Stops only when no next cursor exists. The check is `cursor is None`, so
   an empty-string cursor continues the traversal.
5. Rejects a repeated cursor instead of looping forever.

The `iter_pages(client)` helper in [client.py](../../../../04-PracticalImplementation/pagination/client.py) implements steps 1,
3, 4 and 5 and yields one page at a time.

This tiny demonstration accumulates twelve item names for readable output.
For large datasets, process or yield each page inside the loop instead of
retaining all entries. Also bound total pages, elapsed time, and downstream
resource reads according to your application's budget.

## Tell an empty cursor from an omitted one

A request without `cursor` asks for the first page. A request with
`cursor: ""` asks for whatever page the server named with the empty string.
These are different requests, so treat them differently.

The [pagination specification](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/pagination)
says:

- Clients **MUST** treat cursors as opaque tokens.
- An empty string is a valid cursor and thus **MUST NOT** be treated as the
  end of results.
- Clients **SHOULD** treat a missing `nextCursor` as the end of results.
- Invalid cursors **SHOULD** result in an error with code `-32602`.
- Clients **MUST NOT** assume a fixed page size.

The [caching specification](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
adds that servers **MUST** apply the same `cacheScope` to all response pages
for a given list request.

Practice: in Python, compare the cursor with `None`. `if not cursor` and
`if cursor:` both treat `""` as "no more pages", so the traversal stops early
and silently drops the rest of the list. In TypeScript, compare with
`undefined` rather than testing truthiness.

The [pagination tests](../../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) use a small
fixture server whose first `nextCursor` is `""`. They check each case
separately:

| Test | Request | What it proves |
| --- | --- | --- |
| `test_omitted_cursor_requests_the_first_page` | No cursor | The server returns the first page, and its `nextCursor` is `""`, which means more results follow. |
| `test_empty_cursor_requests_the_page_it_names` | `cursor: ""` | The server returns the second page, not the first. |
| `test_traversal_continues_past_an_empty_cursor` | `iter_pages` | The traversal sends no cursor, then `""`, then `page-3`, returns all five items, and every page has the same `ttlMs` and `cacheScope`. |
| `test_empty_cursor_is_never_served_the_cached_first_page` | Cached first page, then `cursor: ""` | The SDK client cached only the cursor-less page. The `""` request still reached the server. |

To check the tests yourself, change `if cursor is None` in `iter_pages` to
`if not cursor` and run them. The traversal test fails because only the first
page is fetched. Undo the change afterwards.

## Choose a cursor strategy

| Data | Appropriate approach | Important limitation |
| --- | --- | --- |
| Immutable catalog | Exact versioned bookmarks | Reject stale versions |
| Changing table | Stable key plus tie-breaker | Define insert/delete behavior |
| Snapshot report, fixed at one point in time | Snapshot ID and last key | Expire retained snapshots |
| Private query | State protected and tied to the caller | Reauthorize every page |

When rows share a sort value, a tie-breaker is an additional unique value,
such as an item ID, that gives them a consistent order.

Opaque doesn't mean encrypted or unguessable. A cursor isn't authentication
or permission to read an item. Base64 represents data as text and is easily
decoded; it isn't encryption. Base64 alone provides neither integrity nor
confidentiality. For sensitive data, bind any cursor state to the verified
caller, query, sort order, dataset version, and expiry. Reject tampered or
expired state and avoid putting secrets in cursors.

For databases, apply ordering, filtering, and page limits at the data source.
Loading every row and then slicing it doesn't solve memory pressure.
Don't assume a directory's iteration order is stable across page requests.

## Validate behavior

The [protocol tests](../../../../04-PracticalImplementation/samples/python/tests/test_protocol.py) use actual SDK
clients and subprocesses. They verify:

- All three pages are bounded, ordered, complete, and nonoverlapping.
- The last page has no continuation cursor.
- A repeated first-page request is deterministic.
- Invalid and stale cursors fail instead of returning a success-shaped page.
- Listed resources can be read; unknown resources fail.
- Current result types and cache fields are present.

The [pagination tests](../../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) check
omitted and empty-string cursors separately, as described in
[Tell an empty cursor from an omitted one](#tell-an-empty-cursor-from-an-omitted-one).
From this directory, run both files:

```powershell
python -m pytest -q -p no:cacheprovider `
  ..\samples\python\tests\test_protocol.py ..\samples\python\tests\test_pagination.py
```

With the [Inspector CLI setup](../README.md#inspector-cli-setup), run:

```powershell
node $env:INSPECTOR_CLI python server.py `
  --method resources/list --protocol-era modern --connect-timeout 15000
node $env:INSPECTOR_CLI python server.py `
  --method resources/read --uri catalog://items/012 --protocol-era modern
```

Inspector's list command can follow cursors automatically and display all
twelve entries. Use the SDK tests to inspect the individual four-entry pages.

## Continue learning

**Check:** Why must a client pass `nextCursor` back unchanged? The server
owns the bookmark's meaning; constructing or changing it can select the
wrong page or produce an invalid-cursor error.

You've followed three bounded pages and learned that a cursor isn't an
authorization grant. Return to [practical implementation](../README.md), or
continue to [best practices](../../08-BestPractices/README.md) and
[case studies](../../09-CaseStudy/README.md). For deeper context management,
see the optional [context engineering](../../05-AdvancedTopics/mcp-contextengineering/README.md) lesson.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->