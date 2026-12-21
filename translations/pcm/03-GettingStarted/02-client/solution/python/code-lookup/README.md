# Optional exercise: local code lookup over stdio

Dis lesson target [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Use CPython **3.13.17** and **mcp==2.3.0**, just as e dey for
[setup Python client](../README.md). You go still need Git.

Create Git repository wey you fit throw away, select am clearly, and use MCP
client to find and call local lookup tool. You no need cloud account.
After you install the pinned dependency, this exercise no need network access.

## Prepare repository wey you fit throw away

From this directory, choose **new, empty** folder. These examples create
folder wey dem name `lookup-fixture` inside your system temporary directory and copy
only the bundled example enter am. If that path don already dey, choose another one.

PowerShell:

```powershell
$env:LOOKUP_REPO = Join-Path $env:TEMP "lookup-fixture"
New-Item -ItemType Directory -Path $env:LOOKUP_REPO -ErrorAction Stop
git init $env:LOOKUP_REPO
Copy-Item fixture\example.py $env:LOOKUP_REPO
python client.py
```

macOS or Linux:

```bash
export LOOKUP_REPO="$(mktemp -d)"
git init "$LOOKUP_REPO"
cp fixture/example.py "$LOOKUP_REPO/"
python client.py
```

The client start `server.py` with the directory wey you select, send real
`server/discover`, list `find_symbol`, and call am for `parse_config`. The
result show where dem define am on line 1 and one call on line 6 inside
`load_config`. Try edit the disposable `example.py` and run the client again.
When you finish, remove only the disposable folder wey you create.

## Understand the limits

- To select folder no mean say you don sandbox am. The server process get the
  operating system permissions of the person wey start am. Use folder wey you fit throw away,
  check any server before you run am, and use OS-level isolation if e dey necessary.
- This fixture read only `example.py` and e no create index or cache.
  Other local code-lookup servers fit write indexes or caches. `git init`
  imself dey write one `.git` directory.
- This client no connect to model. Client wey connect to model fit send
  source lines wey e return go its provider. Check data and permissions before
  you enable that kind integration; no send secrets.
- The tool parse Python syntax without running the file. E report direct
  name calls, no be complete or verified call graph: aliases, methods,
  dynamic calls, imports, and runtime behavior need separate analysis.
  E attribute calls inside function decorators and defaults to the function around dem,
  or to module scope if no function dey. E read no more than 64 KiB
  and reject symlinked `example.py`.

Run the [Python tests for shared Module 03](../../../../tests/python/README.md)
to test discovery, calls, and error handling. As community example,
[Sem](https://github.com/Ataraxy-Labs/sem) na open-source code-lookup
server wey use related ideas for real repositories. This exercise no require am and no
endorse am.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->