# Optional exercise: local code lookup over stdio

This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Use CPython **3.13.17** and **mcp==2.3.0**, as in the
[Python client setup](../README.md). You'll also need Git.

Create a disposable Git repository, explicitly select it, and use an MCP
client to discover and call a local lookup tool. No cloud account is needed.
After installing the pinned dependency, the exercise needs no network access.

## Prepare a disposable repository

From this directory, choose a **new, empty** folder. These examples create a
folder named `lookup-fixture` inside your system temporary directory and copy
only the bundled example into it. If that path already exists, choose another.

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

The client launches `server.py` with the selected directory, sends a real
`server/discover`, lists `find_symbol`, and calls it for `parse_config`. The
result identifies its definition on line 1 and a call on line 6 inside
`load_config`. Try editing the disposable `example.py` and rerun the client.
When finished, remove only the disposable folder you created.

## Understand the boundaries

- Selecting a folder isn't sandboxing. The server process has the operating
  system permissions of the user who launched it. Use a disposable folder,
  inspect any server before running it, and apply OS-level isolation if needed.
- This fixture reads only `example.py` and doesn't create an index or cache.
  Other local code-lookup servers may write indexes or caches. `git init`
  itself writes a `.git` directory.
- This client doesn't connect to a model. A model-connected client may send
  returned source lines to its provider. Review data and permissions before
  enabling such an integration; don't send secrets.
- The tool parses Python syntax without executing the file. It reports direct
  name calls, not a complete or verified call graph: aliases, methods,
  dynamic calls, imports, and runtime behavior require separate analysis.
  Calls in function decorators and defaults are attributed to the enclosing
  function, or to module scope if there isn't one. It reads at most 64 KiB
  and rejects a symlinked `example.py`.

Run the [shared Module 03 Python tests](../../../../tests/python/README.md)
to exercise discovery, calls, and error handling. As a community example,
[Sem](https://github.com/Ataraxy-Labs/sem) is an open-source code-lookup
server that applies related ideas to real repositories. It isn't required or
endorsed by this exercise.
