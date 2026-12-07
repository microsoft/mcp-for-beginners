# Discover is not the same as trust in Python

> This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Validate a local registry listing, pin the tool definitions a person approved,
and keep tool output as quoted data. Read the [lab overview](../../README.md)
first.

## Prerequisites and setup

Use Python 3.13.17. In this directory:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

On macOS/Linux, activate with `source .venv/bin/activate` instead. The only
pin is MCP SDK 2.3.0. The schema check uses `jsonschema`, which the SDK
already installs.

## Run

```powershell
python -W error client.py
```

The client validates the three listings in `fixtures`, starts `server.py` over
stdio three times, and prints a JSON report. Compare it with the
[expected output](../../README.md#run-the-lab).

The elective is Beta and optional. Each run starts the fixture on a free
`127.0.0.1` port, then stops it:

```powershell
python -W error server_card_elective.py --card accurate
python -W error server_card_elective.py --card drifted
python -W error server_card_elective.py --card invalid
```

## Files

| File | Purpose |
| --- | --- |
| `trust_gate.py` | Listing validation, package reconciliation, the origin-keyed allow-list, definition hashing, the tool gate, and quoted output |
| `server.py` | The `MCPServer` fixture. Run it with `--variant trusted` or `--variant changed` over stdio. For the elective, `loopback_http` serves it on `127.0.0.1` with an AI Catalog and a Server Card. |
| `client.py` | The three-run walkthrough |
| `server_card.py` | The Beta elective's card retrieval, validation, and comparison with `server/discover` |
| `server_card_elective.py` | Runs the elective for one card variant |
| `skill_gate.py` | The Skills elective's host-side gate: manifest checks, origin-bound approvals, lazy verified reads, and `allowed-tools` grants |
| `fixtures/skills.json` | Three recorded `skills/list` snapshots: trusted, an added file, and a changed description |
| `test_discover_vs_trust.py` | The 37 offline tests |
| `fixtures/` | A valid listing, an invalid one, a wrong-namespace one, and local package metadata with its `mcp-name` marker |
| `schema/` | The pinned registry and Server Card schemas, their licenses, and [`SOURCE.txt`](../../../../../../06-CommunityContributions/discover-vs-trust/solution/python/schema/SOURCE.txt) with URLs, commits, and SHA-256 hashes |

## Verify

```powershell
python -W error -m unittest -v test_discover_vs_trust
```

Expect 37 passing tests. You can also run them with
`python -m pytest -q -p no:cacheprovider test_discover_vs_trust.py`.

The tests use no network beyond `127.0.0.1` and no credentials, and the fixture
never writes anywhere. Most connect to an in-process server. The elective
tests start the HTTP fixture on a free loopback port, and the documented-script
tests run `client.py` and `server_card_elective.py` as subprocesses with
warnings treated as errors.

| Test class | What it proves |
| --- | --- |
| `ListingTests` | The valid listing passes. The invalid listing fails the pinned schema, and the wrong-namespace listing fails on namespace and ownership. Lookalike namespaces, package mismatches, wrong npm or OCI markers, version ranges, and changed schema bytes are refused. |
| `DiscoveryIsNotPermissionTests` | A discovered tool isn't callable until it's on the allow-list. `readOnlyHint` doesn't grant approval. Approval follows the configured origin, not `serverInfo`. |
| `ToolPoisoningTests` | An unchanged definition passes. A changed description, a new tool, or an annotation-only change is blocked until a person approves it. Changed output and injected text stay quoted data with their origin. |
| `ServerCardElectiveTests` | Beta elective: an accurate card matches `server/discover` and grants nothing, a drifted card loses to `server/discover`, an invalid card fails the schema, plain HTTP off loopback is refused, and a catalog entry needs exactly one of `url` or `data`. |
| `DocumentedScriptsTests` | Both scripts run with `-W error`, write nothing to stderr, and print the key results. |

Return to the [lab overview](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->