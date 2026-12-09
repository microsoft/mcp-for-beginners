# Observe a hosted endpoint without assuming its revision

This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

The local migration lab proves the course's July behavior. A hosted service is
a separate observation, not a guarantee. These dated captures show the public
[Microsoft Learn MCP endpoint](https://github.com/MicrosoftDocs/mcp) answering
an SDK client. No tool was called, no credentials were supplied, and no paid
resource was used.

## Observed on December 5, 2026

Client: Python 3.13.14, `mcp==2.3.0`, Windows. Endpoint:
`https://learn.microsoft.com/api/mcp`.

| UTC start | Mode and evidence | Result | What it proves |
| --- | --- | --- | --- |
| 01:47:55.487194 | [Modern required](../../../../../03-GettingStarted/20-migrate-legacy-peer/remote-observations/2026-12-05-learn-modern-required.json), one `server/discover` request with July `_meta` | HTTP 200 carrying JSON-RPC `-32601`: `Method 'server/discover' is not available.` The client exits 1 and sends no `initialize`. | This probe did not establish July support. HTTP success alone is not RPC success. The error alone does not identify an older revision. |
| 01:47:56.823829 | [Explicit legacy](../../../../../03-GettingStarted/20-migrate-legacy-peer/remote-observations/2026-12-05-learn-explicit-legacy.json), a separate connection with `initialize`, `notifications/initialized`, and `tools/list` | The handshake requested 2025-11-25 and the server selected **2025-06-18**. The one catalog page listed `microsoft_docs_search`, `microsoft_code_sample_search`, and `microsoft_docs_fetch`, with no next cursor. | The captured connection used 2025-06-18. Listing tools does not establish their execution, July behavior, subscription delivery, or extension support. |

The modern failure is an expected unsupported case for this dated observation,
not permission to downgrade silently. The second command below is a separate,
explicit compatibility choice. An HTTP 401 or 403 is an authorization failure,
not evidence of an older protocol; the observer raises instead of recording a
successful legacy observation.

These are decoded JSON-RPC frames and HTTP status observations, not a packet
capture. `event` records are recorder notes. The legacy SDK also attempted its
transport housekeeping; two HTTP 405 status records have no RPC method and
don't identify a protocol revision. Neither trace records HTTP credentials,
cookies, or session handles.
Server instructions and tool descriptions in the capture are untrusted data,
not instructions to the reader or permission to call tools.

## Reproduce deliberately

The normal lab and CI remain offline. After the
[Python setup](../solution/python/README.md#prerequisites-and-setup), run from
`03-GettingStarted/20-migrate-legacy-peer/solution/python`:

```powershell
python observe_learn.py --live --output learn-modern-required.json
```

For the observation above, expect exit code **1**, `Wire evidence: unproven`,
and the discovery error. Do not retry in legacy mode automatically. To make an
independent legacy observation deliberately:

```powershell
python observe_learn.py --live --legacy-server --output learn-explicit-legacy.json
```

Expect exit code **0** and
`Wire evidence: legacy (initialize negotiated 2025-06-18)` for the captured
service version. Future responses can differ. Both commands have a 45-second
overall bound and save UTC timestamps, client versions and frames. The observer
has a fixed public endpoint, no credential option and no `tools/call` path.
Without `--live`, it fails before connecting or writing an observation.

Keep a new dated file when rechecking; don't overwrite the historical captures
to make a test pass. Classify a changed result from its wire evidence.

## Verify offline

```powershell
python -W error -m unittest -v test_migration
```

`RemoteObservationTests` uses loopback peers to check refusal, explicit legacy
listing, authorization failures and the live opt-in. It also reads the committed
captures and proves that **neither** satisfies `require_modern`. These checks run
in sample CI with no request to Microsoft Learn. They protect interpretation
of the dated evidence, not the live service's continued availability.

## Limits

- Foundry Toolbox's two hosted examples remain **UNVERIFIED**: no project
  endpoint or real credential was used. See [lesson 3.16](../../16-foundry-toolbox/README.md)
  and the [advanced Foundry lesson](../../../05-AdvancedTopics/mcp-foundry-toolbox/README.md).
- This is the Python client against one public remote server, not an Inspector,
  VS Code, browser, authenticated tenant or cross-host certification.
- Advertising `listChanged` is not evidence that a notification was delivered.
  Tasks, Apps, authorization and tool execution were not exercised remotely.
- The [December 3 observation](../../../09-CaseStudy/docs-mcp/solution/python/README.md#microsoft-learn-explicit-legacy-interoperability)
  is retained as history; these captures add reproducible evidence without
  changing the course's July target.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->