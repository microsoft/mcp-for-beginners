# Discover no be the same thing as trust for Python

> Dis lesson dey target [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Validate one local registry listing, pin the tool definitions wey person approve,
and keep tool output as quoted data. Read di [lab overview](../../README.md)
first.

## Wetin you need before start and setup

Use Python 3.13.17. For dis directory:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

For macOS/Linux, activate am with `source .venv/bin/activate` instead. Na only
pin na MCP SDK 2.3.0. Di schema check dey use `jsonschema`, wey di SDK
don already install.

## Run

```powershell
python -W error client.py
```

Di client dey validate di three listings inside `fixtures`, start `server.py` ova
stdio three times, and print one JSON report. Compare am with di
[expected output](../../README.md#run-the-lab).

Di elective na Beta and e no dey compulsory. Each run dey start di fixture for one free
`127.0.0.1` port, then stop am:

```powershell
python -W error server_card_elective.py --card accurate
python -W error server_card_elective.py --card drifted
python -W error server_card_elective.py --card invalid
```

## Files

| File | Wetin e dey do |
| --- | --- |
| `trust_gate.py` | Listing validation, package reconciliation, di origin-keyed allow-list, definition hashing, di tool gate, and quoted output |
| `server.py` | Di `MCPServer` fixture. Run am with `--variant trusted` or `--variant changed` ova stdio. For di elective, `loopback_http` serve am on `127.0.0.1` with one AI Catalog and one Server Card. |
| `client.py` | Di walkthrough wey use am three times |
| `server_card.py` | Di Beta elective card retrieval, validation, and comparison with `server/discover` |
| `server_card_elective.py` | Dey run di elective for one card variant |
| `skill_gate.py` | Di Skills elective host-side gate: manifest checks, origin-bound approvals, lazy verified reads, and `allowed-tools` grants |
| `fixtures/skills.json` | Three recorded `skills/list` snapshots: trusted, one added file, and one changed description |
| `test_discover_vs_trust.py` | Di 37 offline tests |
| `fixtures/` | One valid listing, one invalid one, one wrong-namespace one, and local package metadata with im `mcp-name` marker |
| `schema/` | Di pinned registry and Server Card schemas, their licenses, and [`SOURCE.txt`](../../../../../../06-CommunityContributions/discover-vs-trust/solution/python/schema/SOURCE.txt) with URLs, commits, and SHA-256 hashes |

## Verify

```powershell
python -W error -m unittest -v test_discover_vs_trust
```

Expect 37 tests to pass. You fit run dem too with
`python -m pytest -q -p no:cacheprovider test_discover_vs_trust.py`.

Di tests no dey use network beyond `127.0.0.1` and no credentials, and di fixture
no dey ever write anything anywhere. Most dey connect to one in-process server. Di elective
tests dey start di HTTP fixture for one free loopback port, and di documented-script
tests dey run `client.py` and `server_card_elective.py` as subprocesses with
warnings wey dem treat as errors.

| Test class | Wetin e dey prove |
| --- | --- |
| `ListingTests` | Di valid listing pass. Di invalid listing fail di pinned schema, and di wrong-namespace listing fail because of namespace and ownership. Dem dey reject lookalike namespaces, package mismatches, wrong npm or OCI markers, version ranges, and changed schema bytes. |
| `DiscoveryIsNotPermissionTests` | Person no fit call one discovered tool until e dey for di allow-list. `readOnlyHint` no dey grant approval. Approval dey follow di configured origin, no be `serverInfo`. |
| `ToolPoisoningTests` | One unchanged definition pass. If description change, new tool show, or annotation change only, dem go block am until person approve am. Changed output and injected text remain quoted data with their origin. |
| `ServerCardElectiveTests` | Beta elective: one accurate card match `server/discover` and no dey grant anything, one drifted card lose to `server/discover`, one invalid card fail di schema, dem dey reject plain HTTP off loopback, and one catalog entry need exactly one of `url` or `data`. |
| `DocumentedScriptsTests` | Both scripts dey run with `-W error`, no dey write anything to stderr, and dey print di key results. |

Go back to di [lab overview](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->