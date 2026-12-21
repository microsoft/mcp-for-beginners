# ផ្លាស់ប្តូរ peer ខែវិច្ឆិកា ហើយបញ្ជាក់ថាបានប្រើ protocol ណា

> មេរៀននេះផ្តោតលើ [លក្ខណៈបច្ចេកទេស MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ការដំឡើង SDK ជំនាន់ថ្មី មិនប្រាប់អ្នកថាការតភ្ជាប់របស់អ្នកប្រើ protocol ណានោះទេ។
client ដែលបង្កើតសម្រាប់ 2026-07-28 នៅតែអាចបញ្ចប់ដោយនិយាយជាមួយ
server ចាស់ដោយប្រើ 2025-11-25 ហើយគ្មានអ្វីបរាជ័យឡើយ។ ក្នុង lab នេះ អ្នកស្ទង់មើល peer ចាស់ និងថ្មី ហើយប្តូរត្រឡប់
ទៅ revision ខែវិច្ឆិកា តែនៅពេលអ្នកបានអនុញ្ញាតប៉ុណ្ណោះ ហើយកត់ត្រា wire trace
ដែលបញ្ជាក់ថាបានដំណើរការ revision ណា។

ស្រមៃថាវាដូចជាការហៅទូរសព្ទ ដោយចាប់ផ្តើមសួរថា «អ្នកចេះនិយាយភាសាគ្រាមភាសាថ្មីទេ?»
បើពួកគេឆ្លើយជាភាសានោះ អ្នកបន្ត។ បើពួកគេនិយាយថា «ចេះ តែមានតែ
កំណែទាំងនេះទេ» អ្នកជ្រើសមួយក្នុងចំណោមនោះ ហើយបន្តប្រើភាសាគ្រាមភាសាថ្មី។ បើពួកគេ
មិនយល់ ឬមិនឆ្លើយ អ្នកប្តូរទៅប្រើភាសាគ្រាមភាសាចាស់ តែបើអ្នកមានសិទ្ធិ
ធ្វើដូច្នោះប៉ុណ្ណោះ។ ហើយបើពួកគេនិយាយថា «អ្នកមិនអាចហៅលេខនេះបានទេ» អ្នក
មិនប្តូរភាសាគ្រាមភាសាឡើយ។ អ្នកទៅសុំការអនុញ្ញាតសិន។

## គោលបំណងសិក្សា

- ប្រៀបធៀបការតភ្ជាប់ 2025-11-25 និង 2026-07-28 តាម wire។
- ស្ទង់មើលដោយប្រើ `server/discover` ហើយដោះស្រាយគ្រប់លទ្ធផលដែលលក្ខណៈបច្ចេកទេសកំណត់។
- បង្កើត client ដែលទាមទារ 2026-07-28 ហើយឱ្យវាបរាជ័យយ៉ាងច្បាស់ ជំនួសឱ្យការបន្ថយកំណែ។
- កុំឱ្យកំហុសសិទ្ធិអនុញ្ញាតចូលក្នុងតក្កវិជ្ជាប្តូរត្រឡប់។
- រាយការណ៍មុខងារដែលមិនគាំទ្រឱ្យខុសពីមុខងារដែលបរាជ័យ។
- ស្វែងរកភាពខុសគ្នាពេលប្តូរជំនាន់សម្រាប់ Python, TypeScript, C#, Java និង Rust ហើយ
  ពិនិត្យមើលករណីនីមួយៗទល់នឹង wire transcript រួមមួយ។

## តម្រូវការជាមុន

បញ្ចប់មេរៀន [សំណើគ្មានស្ថានភាព និង handle ច្បាស់លាស់](../17-stateless-core/README.md)
ជាមុនសិន។ វាណែនាំ `server/discover`, តាមសំណើនីមួយៗ `_meta`, និង
wire transcript រួមដែល lab នេះយកមកប្រើឡើងវិញ។

| ភាសា | Runtime | SDK ដែលបានកំណត់ជំនាន់ | សេចក្តីណែនាំ |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [ដំណោះស្រាយ Python](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | `@modelcontextprotocol/client` 2.4.0 | [ដំណោះស្រាយ TypeScript](solution/typescript/README.md) |
| C# | .NET SDK 10.0.404 | `ModelContextProtocol` 2.4.1 | [ដំណោះស្រាយ# C](solution/csharp/README.md) |
| Rust | Rust 1.100.1 | `rmcp` 3.12.1 | [ដំណោះស្រាយ Rust](solution/rust/README.md) |
| Java | Temurin JDK 25.0.5.1+2, Maven 3.9.11 | `io.modelcontextprotocol.sdk:mcp` 2.2.0 | [ដំណោះស្រាយ Java](solution/java/README.md) |

lab នេះដំណើរការក្រៅបណ្ដាញ។ peer ទាំងអស់ជាដំណើរការក្នុងម៉ាស៊ីនមូលដ្ឋាន ហើយមិនត្រូវការ
ធនធាន cloud ឬព័ត៌មានសម្ងាត់ឡើយ។ Python ជាផ្លូវសិក្សាចម្បង ហើយ peer Python ដែលបានបង្កក
ក្នុង [`solution/python`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python) ផ្តល់សេវាដល់គ្រប់ភាសា។ ដំណោះស្រាយ TypeScript,
C#, Rust និង Java ប្រើ peer ដូចគ្នាទាំងនោះ ជាមួយ SDK រៀងៗខ្លួន ហើយ
កត់ត្រា trace ផ្ទាល់ខ្លួន។ Java SDK 2.2.0 មិនមានការប្តូរត្រឡប់ដោយស្វ័យប្រវត្តិទេ ដូច្នេះដំណោះស្រាយ Java
ធ្វើឱ្យការបន្ថយកំណែក្លាយជាជម្រើសច្បាស់លាស់។ ភាសានីមួយៗក៏ទទួលបាន
[ប័ណ្ណណែនាំការផ្លាស់ប្តូរជំនាន់](#language-deltas)។ Go មានតែជាកំណត់ចំណាំយោងប៉ុណ្ណោះ។

## អ្វីដែលបានផ្លាស់ប្តូររវាង revision ទាំងពីរ

កំណត់ហេតុ [ការផ្លាស់ប្តូរ 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
លុបចេញនូវ `initialize` handshake និង session (SEP-2575, SEP-2567)។ ចំណុចទាំងនេះ
ជាការផ្លាស់ប្តូរដែលអ្នកអាចឃើញតាម wire៖

| | 2025-11-25 (មុន) | 2026-07-28 (ក្រោយ) |
| --- | --- | --- |
| ការចាប់ផ្តើម | `initialize`, បន្ទាប់មក `notifications/initialized` | ការស្ទង់មើលជាជម្រើស `server/discover` ការស្ទង់មើល |
| ទីតាំងផ្ទុកកំណែ | ក្នុង handshake ម្តងក្នុងមួយការតភ្ជាប់ | ក្នុង `_meta` រាល់សំណើ |
| អត្តសញ្ញាណ server | `serverInfo` ក្នុង `initialize` លទ្ធផល | `io.modelcontextprotocol/serverInfo` ក្នុងលទ្ធផល `_meta` |
| ស្ថានភាព | មួយ session ក្នុងមួយការតភ្ជាប់ (`Mcp-Session-Id` តាម HTTP) | គ្មានទេ; សំណើនីមួយៗដំណើរការដោយឡែក ([វដ្តជីវិត](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle)) |
| លទ្ធផល | វត្ថុលទ្ធផលសាមញ្ញ | មាន `resultType`, ឧទាហរណ៍ `"complete"` (SEP-2322); លទ្ធផលបញ្ជីក៏មាន `ttlMs` និង `cacheScope` (SEP-2549) |
| កំណែមិនត្រូវគ្នា | server ជ្រើសកំណែមួយក្នុងចម្លើយរបស់វា | `-32022` `UnsupportedProtocolVersionError` ជាមួយ `data.supported` ([ការគ្រប់គ្រងកំណែ](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)) |

ក្នុង Python ការផ្លាស់ប្តូរផ្នែក server មានតិចតួច។ `MCPServer` ជំនួស `FastMCP`ហើយដំណើរការ
ដដែលនៅតែទទួល handshake របស់ client ចាស់បាន។ នេះជាមូលហេតុដែល server តែមួយ
[`modern_peer.py`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/modern_peer.py)បង្កើតទាំង trace មុន
និងក្រោយដែលបង្ហាញខាងក្រោម៖

```python
from mcp.server import MCPServer

server = MCPServer("modern-weather", version="2.0.0")
```

ការផ្លាស់ប្តូរ client គឺជាកន្លែងដែលការបន្ថយកំណែលាក់ខ្លួន។ Layer ដែលបង្កើតដោយដៃនៅតែនិយាយ
2025-11-25 លើ SDK 2.3.0។ `Client` ធ្វើការស្ទង់មើលតាមលំនាំដើម៖

```python
# Before: always 2025-11-25, even on SDK 2.3.0
async with stdio_client(params) as (read, write):
    async with ClientSession(read, write) as session:
        await session.initialize()

# After: probes server/discover first (mode="auto")
async with Client(params) as client:
    print(client.protocol_version)  # 2026-07-28 against modern_peer.py
```

កាត [Python](cards/python.md) មានទាំងផ្នែកមុន និងក្រោយពេញលេញ ព្រមទាំង
តារាង mode និង trace ដែលបានចាប់យក។

## អាន wire៖ មុន ក្រោយ និងការប្តូរត្រឡប់

នេះជាប្រតិចារឹកដែលមានចំណារពន្យល់របស់ lab។ វាត្រូវបានបង្កើតចេញពី trace ដែលបាន commit ទាំងបី
ក្នុង [`solution/python/traces`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/traces)។ បន្ទាត់នីមួយៗដែលមាន `→` ឬ `←`
គឺជាសារ JSON-RPC មួយ ដែលបានបង្រួមទម្រង់ ដោយមាន `…` នៅកន្លែងដែលវាលត្រូវបានកាត់ចេញ។
`→` គឺពី client ទៅ server ហើយ `←` គឺពី server ទៅ client។

```text
# BEFORE: 2025-11-25 (before-2025-11-25.jsonl)
# [1] A handshake opens the connection. The version appears once, in params.
→ {"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2025-11-25","capabilities":{},"clientInfo":{"name":"migration-lab","version":"1.0.0"}}}
# [2] The server fixes the version for the whole connection.
← {"jsonrpc":"2.0","id":1,"result":{"capabilities":{…},"protocolVersion":"2025-11-25","serverInfo":{"name":"modern-weather","version":"2.0.0"}}}
# [3] The client confirms. The connection is now the session.
→ {"jsonrpc":"2.0","method":"notifications/initialized"}
# [4] Later requests carry no version, so this line alone can't prove the era.
→ {"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"get_forecast","arguments":{"city":"Seattle"}}}
# [5] No resultType.
← {"jsonrpc":"2.0","id":3,"result":{"content":[…],"isError":false,"structuredContent":{"city":"Seattle","temperature_c":21.5,"conditions":"sunny"}}}

# AFTER: 2026-07-28 (after-2026-07-28.jsonl), same server, Client(mode="auto")
# [6] No handshake. The probe carries its own _meta.
→ {"jsonrpc":"2.0","id":1,"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28","io.modelcontextprotocol/clientInfo":{…},"io.modelcontextprotocol/clientCapabilities":{}}}}
# [7] A DiscoverResult: supportedVersions, cache hints, and serverInfo in _meta.
← {"jsonrpc":"2.0","id":1,"result":{"cacheScope":"private","capabilities":{…},"resultType":"complete","supportedVersions":["2026-07-28"],"ttlMs":0,"_meta":{"io.modelcontextprotocol/serverInfo":{…}}}}
# [8] Every request repeats the version, so every line is evidence.
→ {"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"get_forecast","arguments":{"city":"Seattle"},"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",…}}}
# [9] The same structuredContent, now with resultType.
← {"jsonrpc":"2.0","id":3,"result":{"content":[…],"isError":false,"resultType":"complete","structuredContent":{"city":"Seattle","temperature_c":21.5,"conditions":"sunny"},"_meta":{…}}}

# FALLBACK: a frozen 2025-11-25 peer, legacy allowed (fallback-legacy-peer.jsonl)
# [10] The same probe goes out.
→ {"jsonrpc":"2.0","id":1,"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",…}}}
# [11] The old server doesn't know the method.
← {"jsonrpc":"2.0","id":1,"error":{"code":-32601,"message":"Method not found"}}
# [12] The recorder writes why it fell back, then the handshake runs.
{"event":"fallback","reason":"server/discover failed with -32601 (Method not found)"}
→ {"jsonrpc":"2.0","id":2,"method":"initialize","params":{"protocolVersion":"2025-11-25",…}}
```

ឯកសារ trace ក៏មាន `event` កំណត់ត្រាដូចជា `probe` និង `negotiated`.
ទាំងនោះជាកំណត់ចំណាំរបស់ client មិនមែនជាសារតាម wire ទេ។ `prove_revision()` មិនអើពើនឹង
វាទេ ហើយសម្រេចថាជំនាន់ណាតាមសារតែប៉ុណ្ណោះ។

> [!TIP]
> ប្រតិចារឹកនេះសម្រាប់អាន។ កំណែដែលបានពិនិត្យដោយម៉ាស៊ីនគឺ
> [`wire-transcript.json`](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) ក្នុង
> មេរៀនស្នូលគ្មានស្ថានភាព។ [`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py)
> ចាក់វាឡើងវិញទល់នឹង server របស់ភាសាណាមួយ ដូចបានបង្ហាញក្នុង
> [ពិនិត្យគ្រប់ភាសាទល់នឹងប្រតិចារឹកតែមួយ](#check-every-language-against-one-transcript).

## សម្រេចថាពេលណាត្រូវប្តូរត្រឡប់

ច្បាប់ [ភាពឆបគ្នាថយក្រោយរបស់ stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)
ចែងថា client ដែលគាំទ្រជំនាន់ទាំងពីរ **គួរ** ស្ទង់មើលដោយប្រើ `server/discover`
មុនសំណើផ្សេងទៀតណាមួយ។ លទ្ធផលជាអ្នកសម្រេចថាត្រូវប្រើជំនាន់ណា៖

```mermaid
flowchart TD
    P["Send server/discover with _meta version 2026-07-28"] --> Q{"What came back?"}
    Q -->|DiscoverResult with a mutual version| M["Modern: use 2026-07-28"]
    Q -->|"-32022 with a supported list"| R{"Mutual modern version?"}
    R -->|Yes, first attempt| P
    R -->|No| N["Fail: no mutual version"]
    Q -->|"-32020 or -32021"| E["Fail: the modern peer refused"]
    Q -->|Permission error, HTTP 401 or 403| A["Fail: fix credentials, never downgrade"]
    Q -->|Any other error, a non-discover result, or stdio silence| L{"Legacy allowed?"}
    L -->|Yes| I["initialize at 2025-11-25"]
    L -->|No| D["Fail loudly: DowngradeRefusedError"]
    M --> T["Trace proves the revision"]
    I --> T
```

ការប្តូរត្រឡប់ **មិនត្រូវ** ពឹងផ្អែកលើកូដកំហុសជាក់លាក់តែមួយទេ ពីព្រោះ server ចាស់
ឆ្លើយតបចំពោះសំណើមុន`initialize` ដែលមិនស្គាល់ ដោយប្រើ «កំហុសដែលកំណត់ដោយការអនុវត្ត
កំហុស (ដែលជាទូទៅមានដូចជា `-32601` ឬ `-32602`) ឬមិនឆ្លើយតបសោះ»
([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)).

### លទ្ធផល stdio

| លទ្ធផលស្ទង់មើល | សេចក្តីសម្រេចតាមលក្ខណៈបច្ចេកទេស | របស់ lab នេះ `negotiate()` | SDK 2.3.0 `mode="auto"` | ការសាកល្បង |
| --- | --- | --- | --- | --- |
| (a) `DiscoverResult` | ជំនាន់ថ្មី។ ជ្រើសកំណែពី `supportedVersions`. | ជំនាន់ថ្មី | ជំនាន់ថ្មី | `test_discover_success_runs_modern` |
| (b) `-32022` ដែលមានកំណែត្រូវគ្នាទៅវិញទៅមក | ជំនាន់ថ្មី។ ប្រើកំណែដែលមានរាយបញ្ជី; កុំប្តូរត្រឡប់។ | សាកម្តងទៀតនៅកំណែនោះ | សាកម្តងទៀតម្តង | `test_unsupported_version_error_retries_without_fallback` |
| `-32022`, គ្មានកំណែដែលត្រូវគ្នាទៅវិញទៅមក | ជំនាន់ថ្មី។ កុំប្តូរត្រឡប់។ | `NoMutualVersionError` | បោះកំហុស ប្រសិនបើ `supported` រាយតែកំណែជំនាន់ថ្មីប៉ុណ្ណោះ; បើមិនដូច្នោះទេ ប្តូរត្រឡប់ | `test_no_mutual_version_never_falls_back` |
| `-32020` ឬ `-32021` | កំហុសជំនាន់ថ្មីដែលស្គាល់ បញ្ជាក់ថា server ជាជំនាន់ថ្មី | `ModernPeerError` | ប្តូរត្រឡប់ | `test_other_modern_errors_never_fall_back` |
| (c) `-32601`, `-32602`, កំហុសផ្សេងទៀត ឬលទ្ធផលដែលមិនមែនជា `DiscoverResult` | ចាស់។ ប្តូរត្រឡប់។ | ប្តូរត្រឡប់តែនៅពេលបានអនុញ្ញាត | ប្តូរត្រឡប់ | `test_unrecognized_legacy_replies_fall_back_when_allowed` |
| (d) គ្មានការឆ្លើយតបក្នុងរយៈពេលកំណត់ | ចាស់។ ប្តូរត្រឡប់។ | ប្តូរត្រឡប់តែនៅពេលបានអនុញ្ញាត; អាចកំណត់ timeout បាន | ប្តូរត្រឡប់ក្រោយ 10 វិនាទី | `test_silent_peer_times_out_then_falls_back_when_allowed` |
| កំហុសសិទ្ធិអនុញ្ញាត (`-32010`, ជាកូដដែលកំណត់ដោយការអនុវត្ត ដែល lab នេះប្រើ) | តាមន័យពាក្យ «កំហុសផ្សេងទៀតណាមួយ» ដូច្នេះចាត់ទុកថាចាស់ | `PermissionDeniedError`; មិនប្តូរត្រឡប់ទេ | ប្តូរត្រឡប់ | `test_permission_error_on_the_probe_never_falls_back` |

ជួរឈរ SDK យកមកពី `negotiate_auto` ក្នុង
`mcp/client/_probe.py` (L52-114)។ SDK សាកឡើងវិញលើកំណែដែលត្រូវគ្នាទៅវិញទៅមក `-32022` (L72-77)
ហើយផ្ញើ `initialize` ចំពោះកំហុស JSON-RPC ផ្សេងទៀតទាំងអស់ (L80-81)។ ការស្ទង់មើលរបស់វាមាន
timeout `DISCOVER_TIMEOUT_SECONDS = 10.0` (`mcp/client/session.py` L68).

ជួរដេកសិទ្ធិអនុញ្ញាត គឺជាការចាកចេញដោយចេតនាតែមួយរបស់ lab នេះពីពាក្យតាមលក្ខណៈបច្ចេកទេស។
ទំព័រ
[ការគ្រប់គ្រងកំណែ](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)
ចែងថាអ្វីៗក្រៅពីកំហុសជំនាន់ថ្មីដែលស្គាល់ «បញ្ជាក់ថា server ជាជំនាន់ចាស់»។
lab នេះចាត់ទុកកំហុសសិទ្ធិអនុញ្ញាតថាមិនមែនជាភស្តុតាងគាំទ្រជម្រើសណាមួយទេ ហើយ
បញ្ឈប់។ Client អាចធ្វើដូច្នេះបានជានិច្ច៖ client ដែលប្រើតែជំនាន់ថ្មីនឹងបរាជ័យនៅទីនេះ
ទោះជាយ៉ាងណា ហើយ `initialize` ដែលផ្ញើដោយគ្មានការអនុញ្ញាត មិនអាចដោះស្រាយបញ្ហា
សិទ្ធិអនុញ្ញាតបានទេ។

### លទ្ធផល Streamable HTTP

លើ HTTP client ដែលគាំទ្រជំនាន់ទាំងពីរ **អាច** សាកសំណើជំនាន់ថ្មីជាមុន។ លើ
`400 Bad Request`, វា **គួរ** ពិនិត្យ body៖ កំហុសជំនាន់ថ្មីដែលស្គាល់
មានន័យថាត្រូវសាកម្ដងទៀត ឬកែសម្រួលសំណើ ហើយ body ទទេ ឬមិនស្គាល់មានន័យថា
ត្រូវប្តូរត្រឡប់
([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)).

| ការឆ្លើយតប | lab នេះ | ការសាកល្បង |
| --- | --- | --- |
| 400 ដែលមាន body ទទេ | អាចជាជំនាន់ចាស់។ ប្តូរត្រឡប់តែនៅពេលបានអនុញ្ញាត។ | `test_http_empty_400_falls_back_only_when_allowed` |
| 401 ឬ 403 | `PermissionDeniedError`, ទោះបីអនុញ្ញាតឱ្យប្តូរត្រឡប់ក៏ដោយ | `test_http_401_and_403_never_trigger_downgrade` |
| 5xx, 405, 3xx ឬ timeout | `PeerUnavailableError`។ ការដាច់សេវាមិនមែនជាភស្តុតាងអំពីជំនាន់ទេ។ | គ្របដណ្តប់ដោយកូដ policy; គ្មាន peer ដែលបានបង្កក |

ច្បាប់ HTTP និយាយអំពី `400` body។ `401` ឬ `403` កើតចេញពី
[ការផ្ទៀងផ្ទាត់សិទ្ធិ](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization),
មិនមែនពីការគ្រប់គ្រងកំណែទេ ដូច្នេះ lab មិនដែលចាត់ទុកវាថាជាជំនាន់ណាមួយឡើយ។
policy ស្ទង់មើលរបស់ TypeScript SDK សម្រេចដូចគ្នា។ SDK 2.3.0 `mode="auto"` មិនដូច្នោះទេ៖ លើ HTTP
401 ទទេមួយក្លាយជាកំហុស JSON-RPC ហើយ client បន្ថយកំណែ។
`test_sdk_auto_mode_downgrades_on_a_bare_401` កត់ត្រាឥរិយាបថនោះ ដើម្បីឱ្យអ្នក
អាចឃើញមូលហេតុដែល lab រុំវា។

> [!IMPORTANT]
> ការបន្ថយកំណែដោយសារបាត់ token នឹងបិទបាំងបញ្ហាពិត។ Client
> ភ្ជាប់ដោយប្រើ 2025-11-25 ហើយបន្ទាប់មកបរាជ័យ ឬដំណើរការដោយមានមុខងារតិចជាងមុន ហើយ
> គ្មាននរណាពិនិត្យព័ត៌មានសម្ងាត់ទេ។ ត្រូវបង្ហាញកំហុសសិទ្ធិអនុញ្ញាត មុនពេលពិចារណា
> អំពីជំនាន់។

## ធ្វើឱ្យការបន្ថយកំណែដោយស្ងាត់ៗបរាជ័យ

តារាងភាពឆបគ្នាក្នុងលក្ខណៈបច្ចេកទេសចែងថា client ជំនាន់ថ្មីតែប៉ុណ្ណោះ ដែលភ្ជាប់ទៅ server ចាស់
នឹងបរាជ័យ ហើយ client **គួរ** ស្ទង់មើលជាមុន ដើម្បីឱ្យវាបរាជ័យ
យ៉ាងច្បាស់លាស់ និង «បង្ហាញកំហុសដែលអាចចាត់វិធានការបានដល់អ្នកប្រើ»
([ការគ្រប់គ្រងកំណែ](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)).
lab នេះអនុវត្តច្បាប់នោះពីរដង៖

1. **នៅពេលភ្ជាប់.** `negotiate(allow_legacy=False)` បោះកំហុស
   `DowngradeRefusedError` នៅពេលការស្ទង់មើលបង្ហាញថាជាជំនាន់ចាស់។
2. **ពី trace.** `require_modern(records)` បោះកំហុស `SilentDowngradeError`
   លុះត្រាតែ wire បង្ហាញថា `server/discover` សំណើបន្ទាប់ទាំងអស់បានផ្ញើ
   មាន `2026-07-28` នៅក្នុង `_meta`។ ប្រើវាជាការត្រួតពិនិត្យ CI។

`test_client_requiring_modern_fails_loudly_on_old_peer` គ្របដណ្តប់ករណីទាំងពីរ។
`test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` បង្ហាញ
មូលហេតុដែលការត្រួតពិនិត្យទីពីរសំខាន់៖ `Client(mode="2026-07-28")` មិនផ្ញើការស្ទង់មើលទេ ដូច្នេះ
peer ចាស់ដំណើរការ `tools/call` មុនពេល SDK បដិសេធចម្លើយ។ Trace
បង្ហាញថាការហៅបានដំណើរការ ហើយ `require_modern` សម្គាល់វា។

## មិនគាំទ្រ មិនមែនបរាជ័យទេ

នៅពេល peer មិនប្រកាសសមត្ថភាពណាមួយ ឬមិនរាយឧបករណ៍ណាមួយក្នុងបញ្ជី lab
រាយការណ៍ `unsupported` ហើយមិនផ្ញើអ្វីទាំងអស់។ លទ្ធផល `failed` មានន័យថា សំណើត្រូវបានផ្ញើចេញ ហើយមានអ្វីមួយខូច៖ កំហុស JSON-RPC,
បានផ្ញើចេញ ហើយមានអ្វីមួយខូច៖ កំហុស JSON-RPC, `isError`ឬលទ្ធផលដែល
ធ្វើឱ្យខូច `outputSchema`របស់ឧបករណ៍។ ករណីទាំងពីរត្រូវការដំណោះស្រាយខុសគ្នា។ មិនគាំទ្រ
មានន័យថា អ្នកត្រូវជ្រើសរើសវិធីផ្សេង។ បរាជ័យមានន័យថា អ្នកត្រូវស៊ើបអង្កេត។

សេចក្តីបញ្ជាក់ [របស់ឧបករណ៍](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
ចែងថា ម៉ាស៊ីនមេ **ត្រូវតែ** ត្រឡប់លទ្ធផលមានរចនាសម្ព័ន្ធដែលអនុលោមតាម
ហើយម៉ាស៊ីនភ្ញៀវ **គួរតែ** ផ្ទៀងផ្ទាត់វា។ SDK 2.3.0 ផ្ទៀងផ្ទាត់នៅលើ
`call_tool` (`ClientSession.validate_tool_result`, `mcp/client/session.py`
L1118) ហើយបង្កើតកំហុស "Invalid structured content returned by tool" (L1154)។ មន្ទីរពិសោធន៍
រាយការណ៍ករណីនេះជា `failed`នៅក្នុងសម័យទាំងពីរ។

| ករណី | លទ្ធផល | ការធ្វើតេស្ត |
| --- | --- | --- |
| `structuredContent` ត្រូវគ្នា `outputSchema` | `ok` | `test_structured_content_matches_the_output_schema` |
| `structuredContent` មិនត្រូវគ្នា `outputSchema` | `failed` | `test_structured_content_that_breaks_the_schema_is_rejected` |
| មិត្តភក្តិចាស់ដែលគ្មានសមត្ថភាព resources | `unsupported` | `test_unsupported_feature_is_reported_not_failed` |

## ភាពខុសគ្នានៃភាសា

SDK នីមួយៗនៅតែរក្សា 2025-11-25 ជាលំនាំដើមនៅកន្លែងណាមួយ ដូច្នេះការធ្វើបច្ចុប្បន្នភាពតែមួយមុខអាច
ធ្វើឱ្យអ្នកនៅតែប្រើកំណែចាស់។ តារាងនេះបង្ហាញពីអ្វីដែលត្រូវផ្លាស់ប្តូរ។ កាតនីមួយៗមាន
ព័ត៌មានលម្អិត និងបន្ទាត់ប្រភព។

| ភាសា | មុន (រចនាប័ទ្ម 2025-11-25) | ក្រោយ (2026-07-28) | អន្ទាក់នៃការបន្ថយកំណែ | ប្រភព | កាត |
| --- | --- | --- | --- | --- | --- |
| Python | `FastMCP`; `stdio_client` + `ClientSession` + `initialize()` | `MCPServer`; `Client(target)` ជាមួយ `mode="auto"` ឬ `mode="2026-07-28"` | តាម HTTP, `mode="auto"` បន្ថយកំណែដោយស្វ័យប្រវត្តិនៅពេលទទួល 401 ទទេ; ការកំណត់ជាក់លាក់មិនផ្ញើសំណើសាកល្បងទេ | [ការផ្ទេរទៅ v2](https://py.sdk.modelcontextprotocol.io/migration/) | [Python](cards/python.md) |
| TypeScript | `@modelcontextprotocol/sdk` 1.x; `server.connect(new StdioServerTransport())`; `client.connect(transport)` | Client, server, និង core 2.4.0 បូកនឹង `@modelcontextprotocol/node` 2.1.2; `serveStdio()` ឬ `createMcpHandler()` ជាមួយ `toNodeHandler()`; `versionNegotiation: { mode: 'auto' }` | លំនាំដើម `connect()` នៅតែប្រើការចាប់ដៃឆ្នាំ 2025 | [គាំទ្រ 2026-07-28](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/support-2026-07-28.md) | [TypeScript](cards/typescript.md) |
| C# | HTTP មានស្ថានភាព; `ProtocolVersion` ត្រូវបានទុកនៅកំណែមុន | `ProtocolVersion = "2026-07-28"` លើជម្រើសម៉ាស៊ីនមេ និងម៉ាស៊ីនភ្ញៀវ; `WithHttpTransport(o => o.Stateless = true)` | ម៉ាស៊ីនភ្ញៀវដែលមិនបានកំណត់ជាក់លាក់ ត្រឡប់ទៅកំណែមុនក្រោយពី 5 វិនាទី `DiscoverProbeTimeout`ដែលការចាប់ផ្ដើមត្រជាក់អាចខកខាន | [កំណែចេញ v2.0.0](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.0.0) | [C#](cards/csharp.md) |
| Java | `io.modelcontextprotocol.server` និង `.client`, រួមទាំងម៉ាស៊ីនមេ stateless ចាស់ | `io.modelcontextprotocol.modern.server.McpServer` និង `.modern.client.McpClient`; Spring AI `protocol=MODERN` | ម៉ាស៊ីនមេ stateless ចាស់មិនមែនជា 2026-07-28 ទេ; Spring AI នៅតែប្រើកំណែចាស់ បើគ្មានការកំណត់នេះ | [កំណែចេញ v2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0) | [Java](cards/java.md) |
| Rust | `ServiceExt::serve`; `with_stateful_mode` | `serve_with_lifecycle` ជាមួយ `ClientLifecycleMode::Discover` ឬ `Auto`; `with_legacy_session_mode(false)` | `serve()` នៅតែដំណើរការ `initialize` | [កំណែចេញ rmcp-v3.0.0](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0) | [Rust](cards/rust.md) |

Go និង Ruby មិនមែនជាផ្នែកនៃវគ្គសិក្សានេះទេ។
[កំណត់ចំណាំយោង Go និង Ruby](cards/reference-go-ruby.md) គ្របដណ្តប់លើ
`StreamableHTTPOptions.Stateless` របស់ Go 1.9.0 និងបណ្ដាញជាវរបស់ Ruby 1.13.0។

> [!NOTE]
> ជួរភាពខុសគ្នាបានមកពីកំណត់ត្រាកំណែចេញដែលមានស្លាក និងកូដប្រភពរបស់ SDK នីមួយៗ។
> អត្ថបទសន្ទនារួមខាងក្រោមត្រូវបានដំណើរការជាភាសាទាំងអស់នៅថ្ងៃទី 2026-12-04។ កាតនីមួយៗ
> បញ្ជាក់ថា អ្នកនិពន្ធបានដំណើរការអត្ថបទឧទាហរណ៍ណាខ្លះផ្សេងទៀតរបស់វា។

### ពិនិត្យគ្រប់ភាសាដោយប្រើអត្ថបទសន្ទនាតែមួយ

ម៉ាស៊ីនមេ core stateless របស់គ្រប់ភាសា ដំណើរការឡើងវិញនូវលំដាប់ប្រាំបួនជំហានដូចគ្នា
[`wire-transcript.json`](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) ជាមួយ
[`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py)។ ដំណើរការនីមួយៗពី
`03-GettingStarted/17-stateless-core/solution/<language>`:

| ភាសា | ថត | បង្កើត | តេស្តអត្ថបទសន្ទនា | ដំណើរការនៅទីនេះ |
| --- | --- | --- | --- | --- |
| Python | `python` | `python -m pip install -r requirements.txt` | `python -W error ..\..\test_transcript.py -- python -W error server.py` | បាទ៖ `Ran 1 test`, `OK` |
| TypeScript | `typescript` | `npm ci` បន្ទាប់មក `npm run build` | `python -W error ..\..\test_transcript.py -- node build\server.js` | បាទ មានវិធីដោះស្រាយជំនួសសម្រាប់ stdio (មើលខាងក្រោម) |
| C# | `dotnet` | `dotnet restore` បន្ទាប់មក `dotnet build --no-restore` | `python -W error ..\..\test_transcript.py -- dotnet bin\Debug\net10.0\Stateless.dll` | បាទ៖ `Ran 1 test`, `OK` |
| Java | `java` | `mvn -B -ntp clean verify` | `python -W error ..\..\test_transcript.py -- java -jar target\server.jar` | បាទ៖ `Ran 1 test`, `OK` |
| Rust | `rust` | `cargo build --locked` | `python -W error ..\..\test_transcript.py -- target\debug\server` | បាទ៖ `Ran 1 test`, `OK` |

ពាក្យបញ្ជាប្រើផ្លូវឯកសារ Windows។ នៅលើ macOS ឬ Linux សូមប្រើសញ្ញាទ្រេតទៅមុខ។
ការដំណើរការ CI គំរូប្រើអត្ថបទសន្ទនាដូចគ្នាសម្រាប់ភាសាទាំងប្រាំ។

អត្ថបទសន្ទនាបានរកឃើញភាពខុសគ្នាមួយរបស់ SDK។ `serveStdio`
របស់ TypeScript SDK 2.4.0 ឈប់ពិនិត្យកំណែ protocol បន្ទាប់ពីសំណើទំនើបដំបូង ដូច្នេះ
កំណែដែលមិនគាំទ្របានទៅដល់ម៉ាស៊ីនមេ ជំនួសឱ្យការត្រឡប់ `-32022`។ ដំណោះស្រាយ TypeScript
បន្ថែមការពិនិត្យតាមសំណើនីមួយៗដែលមានស្លាក។
[កាត TypeScript](cards/typescript.md#known-issue-sdk-240-stdio-checks-the-version-only-while-opening)
ពន្យល់អំពីវា។

តារាង [សមត្ថភាព](capability-matrix.md) រាយបញ្ជី សម្រាប់មុខងារនីមួយៗ និង
ភាសានីមួយៗ នូវតេស្តដែលបញ្ជាក់វា ករណីដែលរំពឹងថានឹងមិនត្រូវបាន
គាំទ្រ និងមូលហេតុដែលក្រឡាមួយមានស្ថានភាព UNVERIFIED។

ជម្រើស [ការសង្កេតពីចម្ងាយដែលមានកាលបរិច្ឆេទ](remote-observations/README.md) បង្ហាញ
ពីមូលហេតុដែលភាពខុសគ្នានេះសំខាន់៖ នៅថ្ងៃទី 5 ខែធ្នូ Microsoft Learn បានបដិសេធការរកឃើញទំនើប
ខណៈពេលដែលការតភ្ជាប់កំណែចាស់ដែលបានជ្រើសរើសដោយឡែក បានចរចាប្រើ 2025-06-18។
ទិន្នន័យចាប់យកមិនផ្លាស់ប្តូរគោលដៅខែកក្កដារបស់វគ្គសិក្សាទេ។ មន្ទីរពិសោធន៍ធម្មតានៅតែដំណើរការដោយគ្មានអ៊ីនធឺណិត។

## កម្រិត និងឧបករណ៍ឆ្លើយសំណួរខុសគ្នា

- **កម្រិត SDK.** នៅលើ [បញ្ជី SDK](https://modelcontextprotocol.io/docs/sdk),
  Rust និង Ruby ស្ថិតក្នុង Tier 1 ហើយ Java ស្ថិតក្នុង Tier 2។ កម្រិតមិនធានាថា
  មានការគាំទ្រផ្នែកបន្ថែមទេ៖ ទំព័រ [កម្រិត SDK](https://modelcontextprotocol.io/community/sdk-tiers)
  ចែងថា ផ្នែកបន្ថែមដូចជា Tasks «មិនតម្រូវឱ្យមានសម្រាប់កម្រិតណាមួយឡើយ»។
- **ការត្រួតពិនិត្យបីយ៉ាង សំណួរបី.** ការស្ដារកញ្ចប់ឆ្លើយថា «តើកំណែដែលបានកំណត់
  អាចដោះស្រាយបានទេ?» លទ្ធផលជោគជ័យរបស់ [Inspector 2.18.0](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0)
  ឆ្លើយថា «តើម៉ាស៊ីនមេនេះបានឆ្លើយតបចំពោះម៉ាស៊ីនភ្ញៀវមួយនេះទេ?» សេណារីយ៉ូ
  [អនុលោមភាព upstream](https://github.com/modelcontextprotocol/conformance)
  ដែលឆ្លងកាត់ ឆ្លើយថា «តើម៉ាស៊ីនមេមានឥរិយាបថដូចដែលសេណារីយ៉ូនោះរំពឹងទុកដែរឬទេ?»
  Conformance v0.1.16 ត្រូវបានចេញផ្សាយនៅថ្ងៃទី 2026-03-27 មុនកំណែ
  2026-07-28 ដូច្នេះត្រូវពិនិត្យថា សេណារីយ៉ូមួយគ្របដណ្តប់លើកំណែដែលអ្នកកំណត់គោលដៅឬអត់។ គ្មាន
  ចំណុចណាមួយក្នុងចំណោមទាំងបីប្រាប់អ្នកថា ការតភ្ជាប់ជាក់លាក់មួយបានដំណើរការកំណែណាទេ។ កំណត់ត្រាដាន
  ប្រាប់បាន។

## ដំណើរការមន្ទីរពិសោធន៍

ពី [`solution/python`](solution/python/README.md)ដំឡើង SDK ដែលបានកំណត់កំណែ
ហើយសាកល្បងជាមួយមិត្តភក្តិទំនើប បន្ទាប់មកជាមួយមិត្តភក្តិកំណែចាស់៖

```powershell
python -m pip install -r requirements.txt
python -W error probe_client.py --peer modern
python -W error probe_client.py --peer legacy
python -W error probe_client.py --peer legacy --allow-legacy
```

លទ្ធផលដែលរំពឹងទុក៖

```text
Negotiated: modern 2026-07-28 (server/discover returned a DiscoverResult)
get_forecast: ok - structured content matched the output schema {'city': 'Seattle', 'temperature_c': 21.5, 'conditions': 'sunny'}
resources/list: ok - 0 resources
Trace proves: modern 2026-07-28 (server/discover succeeded and every later request carried 2026-07-28)

DowngradeRefusedError: server/discover failed with -32601 (Method not found). The peer may be a 2025-11-25 server, but this client requires 2026-07-28 and won't fall back to initialize.
Trace proves: unproven (requests were answered, but no handshake or discovery succeeded)

Negotiated: legacy 2025-11-25 (server/discover failed with -32601 (Method not found))
get_forecast: ok - structured content matched the output schema {'city': 'Seattle', 'temperature_c': 21.5, 'conditions': 'sunny'}
resources/list: unsupported - the peer doesn't advertise the resources capability
Trace proves: legacy 2025-11-25 (initialize negotiated 2025-11-25)
```

ពាក្យបញ្ជាទីពីរចេញដោយលេខកូដ 1 ដោយចេតនា។
[ដំណោះស្រាយ Python](solution/python/README.md) រាយបញ្ជីមិត្តភក្តិផ្សេងទៀត៖ មួយដែលស្ងាត់
មួយដែលផ្ញើទិន្នន័យខូច និងមួយដែលបដិសេធដោយមានកំហុសសិទ្ធិ។

## ផ្ទៀងផ្ទាត់

ពី `solution/python`ដំណើរការ៖

```powershell
python -W error -m unittest -v test_migration
```

រំពឹងថា `Ran 25 tests` និង `OK`។ ឈុតតេស្តមិនត្រូវការបណ្ដាញទេ ហើយតេស្ត
ដែលរង់ចាំមិត្តភក្តិស្ងាត់ ឆ្លងកាត់ដោយប្រើការអស់ពេល 0.5 វិនាទី ជំនួសឱ្យការរង់ចាំដោយគ្មានមូលហេតុ។ វា
ក៏ពិនិត្យផងដែរថា៖

- ដានដែលបានរក្សាទុកសម្រាប់មុន ក្រោយ និងការត្រឡប់ទៅកំណែមុន បញ្ជាក់ពី 2025-11-25,
  2026-07-28 និងការត្រឡប់ទៅកំណែមុនដោយចេតនា ហើយការចាប់យកថ្មីត្រូវគ្នានឹងដានទាំងនោះ
  (`test_committed_traces_prove_old_and_new`,
  `test_fresh_captures_match_the_committed_traces`).
- SDK 2.3.0 បដិសេធ `x-mcp-header` annotation លើ `float` ប៉ារ៉ាម៉ែត្រ នៅពេល
  អ្នកចុះបញ្ជីឧបករណ៍ (`test_x_mcp_header_is_validated_at_registration`).
  សេចក្តីបញ្ជាក់ [របស់ឧបករណ៍](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
  អនុញ្ញាត annotation តែលើប៉ារ៉ាម៉ែត្រចំនួនគត់ ខ្សែអក្សរ និងប៊ូលីនប៉ុណ្ណោះ។

ឯកសារ [README នៃដំណោះស្រាយ Python](solution/python/README.md#verify) ផ្គូផ្គងតេស្តទាំង 25
ទៅនឹងអ្វីដែលតេស្តទាំងនោះបញ្ជាក់។

## ប្រភពដើមនៃប្រភពព័ត៌មាន

- សេចក្តីបញ្ជាក់ 2026-07-28៖
  [ភាពឆបគ្នាថយក្រោយរបស់ stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility),
  [ភាពឆបគ្នាថយក្រោយរបស់ Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility),
  [ការគ្រប់គ្រងកំណែ](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning),
  [វដ្តជីវិត](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle),
  [`server/discover`](https://modelcontextprotocol.io/specification/2026-07-28/server/discover),
  [ឧបករណ៍](https://modelcontextprotocol.io/specification/2026-07-28/server/tools),
  និង [កំណត់ហេតុផ្លាស់ប្តូរ](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
- `modelcontextprotocol/python-sdk@v2.3.0`: `src/mcp/client/client.py`,
  `src/mcp/client/_probe.py`, `src/mcp/client/session.py`, និង
  `src/mcp/server/mcpserver/tools/base.py`។ កំណត់ត្រាកំណែចេញ
  [v2.3.0](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)
  ពិពណ៌នាអំពីការផ្ទៀងផ្ទាត់ពេលចុះបញ្ជី `x-mcp-header` ការផ្ទៀងផ្ទាត់ (#3620).
- ប្រភព TypeScript, C#, Java, Rust, Go និង Ruby ត្រូវបានរាយក្នុងកាតនីមួយៗ
  [កាត](#language-deltas).
- មិត្តភក្តិដែលបានបង្កកនៅក្នុង `solution/python` ប្រើតែបណ្ណាល័យស្តង់ដារសម្រាប់
  បៃ wire របស់ពួកវាប៉ុណ្ណោះ ដូច្នេះការធ្វើបច្ចុប្បន្នភាព SDK មិនអាចផ្លាស់ប្តូរអ្វីដែលពួកវាផ្ញើបានទេ។

ត្រឡប់ទៅ [ផ្លូវសិក្សាម៉ូឌុល](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ការបដិសេធ**:
ឯកសារនេះត្រូវបានបម្លែងភាសា ដោយប្រើសេវាបម្លែងភាសា AI [Co-op Translator](https://github.com/Azure/co-op-translator)។ ទោះយើងខ្ញុំមានក្តីប្រាថ្នាឱ្យបានច្បាស់លាស់ តែសូមយល់ដឹងថាការបម្លែងដោយស្វ័យប្រវត្តិក៏អាចមានកំហុសឬភាពមិនត្រឹមត្រូវ។ ឯកសារដើមជាភាសាទីតាំងគួរត្រូវបានគេប្រើជាប្រភពច្បាស់លាស់។ សម្រាប់ព័ត៌មានសំខាន់ៗ សូមណែនាំឱ្យប្រើប្រាស់ការប្រែដោយមនុស្សជំនាញ។ យើងខ្ញុំមិនទទួលខុសត្រូវចំពោះការយល់ច្រឡំ ឬការបកស្រាយខុសបន្ទាប់ពីការប្រើប្រាស់ការបម្លែងនេះនោះទេ។
<!-- CO-OP TRANSLATOR DISCLAIMER END -->