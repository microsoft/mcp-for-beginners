# Watch one hosted endpoint without assuming say e get the same revision

Dis lesson target [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

The local migration lab dey prove the course July behavior. One hosted service na
another thing we dey observe, no be guarantee. These dated captures show the public
[Microsoft Learn MCP endpoint](https://github.com/MicrosoftDocs/mcp) wey dey answer
one SDK client. Nobody call any tool, nobody supply credentials, and dem no use any paid
resource.

## Wey dem observe on December 5, 2026

Client: Python 3.13.14, `mcp==2.3.0`, Windows. Endpoint:
`https://learn.microsoft.com/api/mcp`.

| UTC start | Mode and evidence | Result | Wetin e prove |
| --- | --- | --- | --- |
| 01:47:55.487194 | [Modern required](../../../../../03-GettingStarted/20-migrate-legacy-peer/remote-observations/2026-12-05-learn-modern-required.json), one `server/discover` request with July `_meta` | HTTP 200 wey carry JSON-RPC `-32601`: `Method 'server/discover' is not available.` The client dey exit 1 and no dey send `initialize`. | This probe no prove say e support July. HTTP success by itself no mean say RPC succeed. The error by itself no show say na older revision. |
| 01:47:56.823829 | [Explicit legacy](../../../../../03-GettingStarted/20-migrate-legacy-peer/remote-observations/2026-12-05-learn-explicit-legacy.json), one separate connection wey use `initialize`, `notifications/initialized`, and `tools/list` | The handshake request 2025-11-25 and the server select **2025-06-18**. The one catalog page list `microsoft_docs_search`, `microsoft_code_sample_search`, and `microsoft_docs_fetch`, with no next cursor. | The connection we capture use 2025-06-18. Listing tools no prove say dem run, say e get July behavior, subscription delivery, or extension support. |

The modern failure na expected unsupported case for this dated observation,
e no mean say make you downgrade quietly. The second command wey dey below na separate,
clear compatibility choice. HTTP 401 or 403 mean authorization failure,
e no be evidence of older protocol; the observer dey raise error instead of recording one
successful legacy observation.

These na decoded JSON-RPC frames and HTTP status observations, no be packet
capture. `event` records na recorder notes. The legacy SDK still try do its
transport housekeeping; two HTTP 405 status records no get RPC method and
no identify protocol revision. Neither trace record HTTP credentials,
cookies, or session handles.
Server instructions and tool descriptions wey dey inside the capture na untrusted data,
dem no be instructions to the reader or permission to call tools.

## Reproduce am deliberately

The normal lab and CI still dey offline. After the
[Python setup](../solution/python/README.md#prerequisites-and-setup), run am from
`03-GettingStarted/20-migrate-legacy-peer/solution/python`:

```powershell
python observe_learn.py --live --output learn-modern-required.json
```

For the observation wey dey above, expect exit code **1**, `Wire evidence: unproven`,
and the discovery error. No retry automatically for legacy mode. To deliberately make one
independent legacy observation:

```powershell
python observe_learn.py --live --legacy-server --output learn-explicit-legacy.json
```

Expect exit code **0** and
`Wire evidence: legacy (initialize negotiated 2025-06-18)` for the captured
service version. Future responses fit differ. Both commands get 45-second overall limit and save UTC timestamps, client versions and frames. The observer
get one fixed public endpoint, no credential option and no
path. `tools/call` Without
, e go fail before e connect or write any observation. `--live`Keep one new dated file when you check again; no overwrite the old captures just to make one test pass. Classify any changed result using the wire evidence.

Keep one new dated file when you check again; no overwrite the old captures
to make one test pass. Classify any changed result from its wire evidence.

## Verify offline

```powershell
python -W error -m unittest -v test_migration
```

`RemoteObservationTests` dey use loopback peers to check refusal, explicit legacy
listing, authorization failures and the live opt-in. E also read the captures wey dem commit and prove say
the captures wey dem commit prove say **neither** satisfy `require_modern`. These checks dey run
for sample CI without any request to Microsoft Learn. Dem protect how person interpret
the dated evidence, no be whether the live service go continue to dey available.

## Limits

- Foundry Toolbox two hosted examples still dey **UNVERIFIED**: no project
  endpoint or real credential dem use. See [lesson 3.16](../../16-foundry-toolbox/README.md)
  and the [advanced Foundry lesson](../../../05-AdvancedTopics/mcp-foundry-toolbox/README.md).
- Na the Python client against one public remote server, no be Inspector,
  VS Code, browser, authenticated tenant or cross-host certification.
- Advertising `listChanged` no be evidence say dem deliver notification.
  Dem no test Tasks, Apps, authorization or tool execution remotely.
- The [December 3 observation](../../../09-CaseStudy/docs-mcp/solution/python/README.md#microsoft-learn-explicit-legacy-interoperability)
  dem keep as history; these captures add evidence wey person fit reproduce without
  changing the course July target.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->