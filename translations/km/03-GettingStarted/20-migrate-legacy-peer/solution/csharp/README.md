# ផ្ទេរ peer ចាស់ខែវិច្ឆិកា ដោយប្រើ C# SDK

> មេរៀននេះផ្អែកលើ [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ដំណើរការ MCP peer ចាស់ និងថ្មីដែលបានបង្កកដូចគ្នា ដោយប្រើ
[ដំណោះស្រាយ Python](../python/README.md) ជាមួយ C# SDK,
`ModelContextProtocol` 2.4.1 ហើយបញ្ជាក់ពី wire ថាតើកំណែណាមួយត្រូវបានដំណើរការ។ អាន
ទិដ្ឋភាពទូទៅនៃមេរៀន [ជាមុនសិន](../../README.md) និង [កាត# C](../../cards/csharp.md)
ជាមុនសិន។

ការធ្វើតេស្តដោយខ្លួនឯងឆ្លើយសំណួរដូចគ្នាសម្រាប់ C# ដែលតេស្ត Python ឆ្លើយ
សម្រាប់ Python៖

- តើ client ភ្ជាប់ទៅ 2026-07-28 ដោយគ្មាន `initialize` ការចរចា handshake ដែរឬទេ?
- តើវាប្តូរទៅ 2025-11-25 តែនៅពេលអ្នកអនុញ្ញាតដែរឬទេ?
- តើការបន្ទាបកំណែដោយស្ងាត់ស្ងៀមបរាជ័យយ៉ាងច្បាស់ដែរឬទេ?
- តើ «មិនគាំទ្រ» និង «បរាជ័យ» ត្រូវបានបែងចែកដាច់ពីគ្នាដែរឬទេ?

## តម្រូវការជាមុន

- **.NET SDK 10.0.404.** គម្រោងនេះកំណត់គោលដៅ `net10.0`.
- **Python 3.10 ឬថ្មីជាងនេះ** លើ `PATH` ជា `python`។ CI ប្រើ 3.13.17។
  peer ប្រើតែបណ្ណាល័យស្តង់ដារ Python ប៉ុណ្ណោះ ដូច្នេះមិនចាំបាច់ដំឡើងអ្វីទេ
  ដោយប្រើ pip។ ដើម្បីប្រើ interpreter ផ្សេងទៀត សូមកំណត់អថេរ `PYTHON` បរិស្ថាន
  ឧទាហរណ៍ `$env:PYTHON = "py"`.

កញ្ចប់ NuGet តែមួយគត់គឺ `ModelContextProtocol` 2.4.1។ បន្ទាប់ពីនោះ `dotnet restore`,
ការធ្វើតេស្តដោយខ្លួនឯងមិនត្រូវការបណ្តាញទេ៖ peer នីមួយៗដំណើរការលើម៉ាស៊ីនរបស់អ្នក ហើយ HTTP
peer ស្តាប់នៅលើ `127.0.0.1`.

## តើមានអ្វីខ្លះនៅក្នុងថតនេះ

| ឯកសារ | តួនាទី |
| --- | --- |
| `MigrationLab.csproj` | កម្មវិធីកុងសូល។ ចាត់ទុកការព្រមានជាកំហុស។ |
| `Program.cs` | ចំណុចចូលកម្មវិធី។ ដំណើរការការធ្វើតេស្តដោយខ្លួនឯង។ `--trace-dir <folder>` ក៏សរសេរ trace JSON Lines មួយសម្រាប់សេណារីយ៉ូនីមួយៗផងដែរ។ |
| `SelfTest.cs` | ការត្រួតពិនិត្យទាំងប្រាំពីរ។ បង្ហាញ `PASS` ឬ `FAIL` សម្រាប់ការត្រួតពិនិត្យនីមួយៗ ហើយចេញដោយកូដ 1 ប្រសិនបើការត្រួតពិនិត្យណាមួយបរាជ័យ។ |
| `LabPolicy.cs` | ច្បាប់របស់ lab ដែលបន្ថែមលើ SDK៖ `ProveRevision`, `RequireModern` ឧបករណ៍ការពារ trace, `RefusePermissionDowngrade`, `ConnectAsync`, `TryToolAsync`, `TryResourcesAsync`និង `outputSchema` កម្មវិធីត្រួតពិនិត្យតូចមួយ។ |
| `Wire.cs` | ឧបករណ៍កត់ត្រា និងកម្មវិធីបើកដំណើរការ peer។ |

peer មិនត្រូវបានចម្លងមកទេ។ ការធ្វើតេស្តដោយខ្លួនឯងចាប់ផ្តើម peer ដែលបានបង្កកនៅក្នុង
[`../python`](../python/README.md) ជាមួយ `python`, ដូច្នេះគ្រប់ភាសាទាំងអស់ទាក់ទងគ្នាតាមរយៈ
បៃដូចគ្នា៖

| Peer | ប្រើជា |
| --- | --- |
| `auth_error_peer.py` | peer ទំនើប៖ server តឹងរ៉ឹងតាម 2026-07-28។ ប្រសិនបើមាន `WEATHER_TOKEN=let-me-in`, `get_forecast` វាដំណើរការ។ បើគ្មានវា ការហៅនឹងបរាជ័យដោយ `-32010`. `--guard-discover` ក៏បដិសេធការសាកល្បងដែរ។ |
| `legacy_peer.py` | server 2025-11-25 ដែលបានបង្កក។ `--discover-error` កំណត់ថាវាឆ្លើយតបយ៉ាងដូចម្តេច `server/discover`. |
| `broken_peer.py` | peer ដែលស្លាប់ ហើយមិនឆ្លើយតប (`--mode silent`) ឬសរសេរទិន្នន័យមិនមែន JSON (`--mode garbage`). |
| `http_peer.py` | server Streamable HTTP 2025-11-25 ដែលបានបង្កក ហើយឆ្លើយតប `server/discover` ដោយ 400, 401 ឬ 403។ |

## ដំណើរការ

ពី root របស់ repository៖

```powershell
cd 03-GettingStarted\20-migrate-legacy-peer\solution\csharp
dotnet restore
dotnet build --no-restore
dotnet run --no-build
```

លទ្ធផលដែលរំពឹងទុក។ បន្ទាត់ទីមួយបង្ហាញផ្លូវពេញលេញនៅលើម៉ាស៊ីនរបស់អ្នក ហើយ
រយៈពេលខុសគ្នា៖

```text
Peers: ...\03-GettingStarted\20-migrate-legacy-peer\solution\python (Python: python)
PASS 1 modern peer, no initialize: modern 2026-07-28; sent server/discover, tools/list, tools/call; structuredContent matches outputSchema
PASS 2 old peer falls back: method-not-found (-32601), invalid-params (-32602), implementation-defined (-32000) -> 2025-11-25, call works, trace guard flags it; empty-result fails loudly (JsonException, no initialize)
PASS 3 pinned client refuses downgrade: McpException before initialize; sent server/discover; proof unproven
PASS 4 silent and dead peers are bounded: silent discover -> cancelled, 2025-11-25 in 0.5s; pinned refuses in 0.5s (McpException); dead silent fails in 1.5s (TimeoutException, unproven); dead garbage fails in 1.5s (TimeoutException, unproven)
PASS 5 auth never selects an era: HTTP 401 -> HttpRequestException, no initialize; HTTP 403 -> HttpRequestException, no initialize; HTTP 400 -> 2025-11-25 (pinned refuses); stdio -32010 -> SDK sends initialize, peer answers -32022 (UnsupportedProtocolVersionException); lab wrapper stops it before initialize (PermissionDeniedException) but lets -32601 fall back; pinned SDK sends no initialize but reports a version mismatch, so the trace classifies -32010
PASS 6 unsupported is not failed: resources unsupported, get_alerts unsupported (no request sent); get_forecast without token failed (-32010), still 2026-07-28
PASS 7 output schema negative case: legacy_peer.py (2025-11-25): SDK accepted it, helper failed it; auth_error_peer.py (2026-07-28): SDK accepted it, helper failed it -> $.temperature_c: expected number; 'conditions' is missing
PASS Migration lab self-test: 7 checks in 9.6s, protocol 2026-07-28, ModelContextProtocol 2.4.1.
```

ការដំណើរការចំណាយពេលប្រហែល 10 វិនាទី ដែលភាគច្រើនគឺសម្រាប់ចាប់ផ្តើមដំណើរការ Python។ ពេលរង់ចាំទាំងអស់
មានកំណត់៖ peer ស្ងាត់ទទួលបានពេលអស់កំណត់សម្រាប់ការសាកល្បង 0.5 វិនាទី, peer ស្លាប់បរាជ័យ
ក្នុងរយៈពេល 6 វិនាទី ហើយសេណារីយ៉ូនីមួយៗមានកំណត់ពេល 30 វិនាទី។

ដើម្បីរក្សាទុក wire trace សូមបញ្ជូនថតមួយ៖

```powershell
dotnet run --no-build -- --trace-dir traces
```

ឯកសារនីមួយៗផ្ទុកវត្ថុ JSON មួយក្នុងមួយសារ ដោយមាន `seq`, `dir`
(`client->server` ឬ `server->client`), ស្ថានភាព HTTP សម្រាប់សេណារីយ៉ូ HTTP,
និង JSON-RPC `message`។ trace C# មិនត្រូវបានដាក់បញ្ចូលក្នុង repository ទេ ព្រោះរាល់ការដំណើរការ
ត្រួតពិនិត្យការពិតដូចគ្នា។ លុបថតនោះចោលនៅពេលអ្នករួចរាល់។

## របៀបកត់ត្រា wire

SDK មិនកត់ត្រា wire ឱ្យអ្នកទេ ដូច្នេះ lab កត់ត្រាវានៅខាងក្រោម client៖

- **stdio.** `RecordingClientTransport` រុំ `StdioClientTransport`។ វា
  កត់ត្រារាល់ `JsonRpcMessage` សារដែល client ផ្ញើ និងសារទាំងអស់ដែល SDK
  អានត្រឡប់មកវិញ។
- **HTTP.** `RecordingHandler`, ក `DelegatingHandler` នៅលើ `HttpClient` ដែលប្រើ វាកត់ត្រាតួសំណើនីមួយៗ និងចម្លើយ
  `HttpClientTransport` ស្ថានភាព និងតួ។
  បន្ទាប់មកសម្រេចសម័យកាលដោយផ្អែកតែលើសារទាំងនោះ។

`ProveRevision` ដែលជោគជ័យ
`initialize` បញ្ជាក់ថាជា legacy។ `server/discover`, បន្ទាប់មកមានតែ
សំណើដែលមាន `io.modelcontextprotocol/protocolVersion` នៅក្នុង `_meta`,
ទើបបញ្ជាក់ថាជា modern។ ករណីផ្សេងទៀតទាំងអស់មិនអាចបញ្ជាក់បានទេ។

trace សម័យទំនើបដែលបានកាត់ឱ្យខ្លី។ គ្មាន `initialize` ត្រូវបានផ្ញើចេញទេ ហើយសំណើនីមួយៗ
មានកំណែ៖

```text
client->server {"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":1}
server->client {"result":{"resultType":"complete","supportedVersions":["2026-07-28"],"capabilities":{"tools":{}},...},"id":1}
client->server {"method":"tools/list","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":2}
client->server {"method":"tools/call","params":{"name":"get_forecast",...,"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":3}
server->client {"result":{"resultType":"complete",...,"structuredContent":{"city":"Seattle","temperature_c":21.5,"conditions":"sunny"},"isError":false},"id":3}
```

trace ប្តូរកំណែទៅក្រោយដែលទាក់ទងនឹង `legacy_peer.py --discover-error method-not-found`:

```text
client->server {"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":1}
server->client {"error":{"code":-32601,"message":"Method not found"},"id":1}
client->server {"method":"initialize","params":{"protocolVersion":"2025-11-25","capabilities":{},"clientInfo":{...}},"id":2}
server->client {"result":{"protocolVersion":"2025-11-25","capabilities":{"tools":{}},"serverInfo":{"name":"legacy-weather","version":"1.4.0"}},"id":2}
```

## អ្វីដែលការត្រួតពិនិត្យនីមួយៗបញ្ជាក់

ច្បាប់នៅក្នុង **អក្សរដិត** ដកស្រង់ពីលក្ខណៈបច្ចេកទេស។ ជួរដែលសម្គាល់ថា *ការអនុវត្តជាក់ស្តែង* គឺជាជម្រើសវិស្វកម្មរបស់
lab នេះ មិនមែនជាតម្រូវការនៃលក្ខណៈបច្ចេកទេសទេ។

| ការត្រួតពិនិត្យ | អ្វីដែលវាបញ្ជាក់ | ច្បាប់ |
| --- | --- | --- |
| 1. Peer ទំនើប ដោយគ្មាន `initialize` | នៅពេល `ProtocolVersion` នៅដដែល `null`, client ចរចាបាន 2026-07-28 ជាមួយ `auth_error_peer.py`។ លើ wire មានតែ `server/discover`, `tools/list`, `tools/call`ប៉ុណ្ណោះ។ សំណើនីមួយៗមានកំណែនៅក្នុង `_meta`. `structuredContent` ផ្គូផ្គងនឹង `outputSchema`, ហើយ `RequireModern` ជោគជ័យ។ | Client ដែលគាំទ្រសម័យទាំងពីរ **គួរតែ** សាកល្បងជាមួយ `server/discover` មុនពេលសំណើផ្សេងទៀត ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| 2. Peer ចាស់ប្តូរទៅកំណែចាស់ | `-32601`, `-32602`, និង `-32000` នៅពេលសាកល្បង មួយណាក៏នាំឱ្យ `initialize`. `NegotiatedProtocolVersion` នៅតែ `2025-11-25`, `get_forecast` ដំណើរការ `ProveRevision` បង្ហាញថាជា legacy ហើយ `RequireModern` បោះ `SilentDowngradeException`លទ្ធផល discover ទទេ បោះ `{}` ហើយមិនផ្ញើ `JsonException` ណាមួយចេញទេ។ `initialize`. | ការប្តូរទៅកំណែចាស់ **មិនត្រូវ** ពឹងផ្អែកលើកូដកំហុសជាក់លាក់តែមួយទេ ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| 3. Client ដែលបានកំណត់កំណែបដិសេធការបន្ទាបកំណែ | នៅពេល `ProtocolVersion = "2026-07-28"`, client បោះ `McpException` («មិនគាំទ្រកំណែពិធីការដែលបានស្នើ '2026-07-28'») បន្ទាប់ពីការសាកល្បង និងមុនពេល `initialize`។ នៅលើ wire មានតែ `server/discover`ប៉ុណ្ណោះ ហើយមិនអាចបញ្ជាក់បានទេ។ | Client ដែលគាំទ្រតែកំណែទំនើប **គួរតែ** សាកល្បងជាមុន ដើម្បីឱ្យវាបរាជ័យដោយកំណត់ច្បាស់ និង «បង្ហាញកំហុសដែលអាចឱ្យអ្នកប្រើចាត់វិធានការបាន» ([ការកំណែកំណែ](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). |
| 4. ការឆ្លើយតបស្ងាត់ និង peer ស្លាប់មានពេលកំណត់ | Peer ដែលមិនអើពើនឹងការសាកល្បង ទទួលបាន `notifications/cancelled` បន្ទាប់ពី `DiscoverProbeTimeout`រយៈពេល 0.5 វិនាទី បន្ទាប់មក `initialize`, ហើយបញ្ចប់នៅ 2025-11-25។ ប្រសិនបើបានកំណត់កំណែ peer ដដែលនេះបរាជ័យដោយ `McpException`។ Peer ស្លាប់ មិនថាស្ងាត់ ឬសរសេរទិន្នន័យខូចក៏ដោយ បរាជ័យដោយ `TimeoutException` ក្នុងរយៈពេល 6 វិនាទី ហើយ trace របស់វានៅតែមិនអាចបញ្ជាក់បាន។ | Server legacy ឆ្លើយតបដោយ «កំហុសដែលកំណត់តាមការអនុវត្ត (ជាទូទៅ `-32601` ឬ `-32602`) ឬមិនឆ្លើយតបទាល់តែសោះ» ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility))។ ការកំណត់ពេល 6 វិនាទីគឺជា *ការអនុវត្តជាក់ស្តែង*. |
| 5. ការផ្ទៀងផ្ទាត់សិទ្ធិមិនកំណត់សម័យកាល | តាម HTTP ការទទួល 401 និង 403 ពេលសាកល្បង បោះ `HttpRequestException`, ហើយមានតែ `server/discover` ប៉ុណ្ណោះដែលត្រូវបានផ្ញើចេញ។ ការឆ្លើយតប 400 ទទេប្តូរទៅ 2025-11-25 ហើយ client ដែលបានកំណត់កំណែបដិសេធវា។ តាម stdio SDK ឆ្លើយតបទៅនឹងការសាកល្បងដោយផ្ញើ `-32010` ដែលរារាំង `initialize`. `LabPolicy.ConnectAsync` មិនឱ្យទៅដល់ wire ហើយនៅតែអនុញ្ញាតឱ្យ `initialize` peer ប្តូរទៅកំណែចាស់។ `-32601` Client ដែលគាំទ្រសម័យកាលពីរ | អាច **សាកល្បងសំណើទំនើបជាមុន ហើយនៅពេល** វា `400 Bad Request` គួរតែ **ពិនិត្យតួសារ** Streamable HTTP ([។ 401 និង 403 មកពី](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility))ការអនុញ្ញាតសិទ្ធិ [, មិនមែនពីការកំណែកំណែទេ។ ការបដិសេធមិនប្តូរទៅកំណែចាស់បន្ទាប់ពី](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)គឺជា `-32010` ការអនុវត្តជាក់ស្តែង *ដែល lab បានជ្រើសរើសដោយចេតនា ឱ្យខុសពីអក្សរតាមន័យត្រង់នៃលក្ខណៈបច្ចេកទេស។*: 6. មិនគាំទ្រ មិនមែនបរាជ័យ |
| នៅពេលប្រើ peer ចាស់ | មិនគាំទ្រ ពីព្រោះ `resources` គឺ `ServerCapabilities.Resources` ហើយគ្មាន `null`ត្រូវបានផ្ញើចេញទេ។ `resources/list` មិនគាំទ្រ ពីព្រោះ `get_alerts` មិនមានវាទេ ហើយគ្មាន `tools/list` ត្រូវបានផ្ញើចេញ។ ការហៅ `tools/call` ដោយគ្មាន token បរាជ័យដោយ `get_forecast` , ហើយ client នៅតែប្រើ 2026-07-28 ដោយគ្មាន `-32010`ណាមួយ `initialize`. | *ការអនុវត្តជាក់ស្តែង.* មិនគាំទ្រ មានន័យថាជ្រើសរើសផ្លូវផ្សេង។ បរាជ័យ មានន័យថាត្រូវស៊ើបអង្កេត។ |
| 7. ករណីអវិជ្ជមាននៃគ្រោងលទ្ធផល | នៅពេល `--bad-output`, peer ទាំងពីរត្រឡប់មកវិញនូវ `"temperature_c": "warm"` ហើយគ្មាន `conditions`. `CallToolAsync` ត្រឡប់លទ្ធផលនោះដោយគ្មានកំហុស ក្នុងសម័យកាលទាំងពីរ។ `TryToolAsync` ពិនិត្យវាធៀបនឹង `outputSchema` ហើយរាយការណ៍ `failed`. | Server **ត្រូវតែ** ត្រឡប់លទ្ធផលមានរចនាសម្ព័ន្ធដែលអនុលោមតាមគ្រោងលទ្ធផល ហើយ client **គួរតែ** ផ្ទៀងផ្ទាត់វា ([tools](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)). |

ការត្រួតពិនិត្យនីមួយៗបរាជ័យដោយមូលហេតុត្រឹមត្រូវ។ នៅពេលបិទការត្រួតពិនិត្យសិទ្ធិនៅក្នុង
`RefusePermissionDowngrade` និងការត្រួតពិនិត្យគ្រោងទិន្នន័យ ការត្រួតពិនិត្យលេខ 5 និង 7
បានបរាជ័យ ហើយការដំណើរការបានចេញដោយកូដ 1៖

```text
FAIL 5 auth never selects an era: InvalidOperationException: 401: not classified as permission
FAIL 7 output schema negative case: InvalidOperationException: legacy_peer.py: Outcome { Status = ok, ... }
FAIL Migration lab self-test: 5 auth never selects an era, 7 output schema negative case
```

## អ្វីដែល SDK 2.4.1 ធ្វើ

ឥរិយាបថទាំងនេះបានមកពីការដំណើរការខាងលើ និងពី
[`McpClientImpl.cs` នៅ v2.4.1](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs).
ការធ្វើតេស្តដោយខ្លួនឯងផ្ទៀងផ្ទាត់រាល់ចំណុច ដូច្នេះការផ្លាស់ប្តូរ SDK ដែលប្តូរឥរិយាបថទាំងនេះនឹងធ្វើឱ្យ
ការដំណើរការបរាជ័យ។

- **កំហុស JSON-RPC ណាមួយពេលសាកល្បង នាំឱ្យប្តូរទៅកំណែចាស់,** លើកលែង `-32020`, `-32021`,
  និង `-32022`
  ([L380-L392](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L380-L392)).
  វារួមមាន `-32010`។ SDK មិនចាត់ទុកកំហុសសិទ្ធិជាករណីពិសេសទេ
  ដែលជាមូលហេតុដែល lab រុំ `ConnectAsync`.
- **HTTP 400 និង 404 នាំឱ្យប្តូរទៅកំណែចាស់។ ស្ថានភាពផ្សេងទៀតមិនប្តូរទេ**
  ([L393-L408](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L393-L408)).
  401 ឬ 403 បង្ហាញជា `HttpRequestException`, ដូច្នេះតាម HTTP SDK
  បដិសេធការបកស្រាយកំហុសសិទ្ធិថាជាសម័យកាលរួចហើយ។
- **ពេលអស់កំណត់នៃការសាកល្បង នាំឱ្យប្តូរទៅកំណែចាស់**
  ([L409-L414](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L409-L414)).
  Client ក៏ផ្ញើ `notifications/cancelled` សម្រាប់ការសាកល្បងផងដែរ។
- **Client ដែលបានកំណត់កំណែនៅតែធ្វើការសាកល្បង,** បន្ទាប់មកបោះ `McpException` មុនពេល
  `initialize`
  ([L437-L449](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L437-L449)).
  សារនេះនិយាយថា server «ហាក់ដូចជាត្រូវការ handshake initialize»
  ទោះបីការសាកល្បងត្រូវបានបដិសេធដោយ `-32010`ក៏ដោយ។ អាន trace ដើម្បីស្វែងរក
  មូលហេតុពិត។
- **លទ្ធផល discover ទទេមិនមែនជាសញ្ញាសម្រាប់ប្តូរទៅកំណែចាស់ទេ.** `{}` បោះ
  `JsonException` ព្រោះខ្វះសមាជិក `DiscoverResult` ដែលត្រូវការ។ តារាង stdio របស់
  មេរៀននេះចាត់ទុក «លទ្ធផលដែលមិនមែនជា `DiscoverResult`» ថាជា
  legacy ហើយ lab Python ប្តូរទៅកំណែចាស់។ Client C# វិញបរាជ័យយ៉ាងច្បាស់។
- **កម្មវិធីអតិថិជនមិនធ្វើសុពលកម្ម `structuredContent`.** `CallToolAsync`
  ត្រឡប់មកវិញនូវមាតិកាដែលបំពានលើ `outputSchema` ដោយគ្មានកំហុស។ សូមផ្ទៀងផ្ទាត់វា
  ដោយខ្លួនឯង ព្រោះ `TryToolAsync` ធ្វើដូច្នោះ។
- **កម្មវិធីអាន stdio បោះចោលបន្ទាត់ដែលមិនមែនជា JSON**
  ([`StreamClientSessionTransport.cs` L166](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/StreamClientSessionTransport.cs#L166)).
  សមភាគីដែលសរសេរទិន្នន័យឥតន័យ មើលទៅដូចគ្នានឹងសមភាគីដែលស្ងាត់ ហើយកម្មវិធីកត់ត្រា
  មិនអាចមើលឃើញបន្ទាត់ទាំងនោះទេ ព្រោះវាស្ថិតនៅខាងលើកម្មវិធីញែក។

`SchemaCheck` នៅក្នុង `LabPolicy.cs` គ្របដណ្តប់តែពាក្យគន្លឹះដែលគ្រោងការណ៍របស់មន្ទីរពិសោធន៍ប្រើប៉ុណ្ណោះ៖
`type`, `enum`, `required`, `properties`, `items`, និង `false` គ្រោងការណ៍។ ក្នុង
បរិស្ថានផលិតកម្ម សូមប្រើកម្មវិធីផ្ទៀងផ្ទាត់ JSON Schema 2020-12 ពេញលេញ។

## មិនបានផ្ទៀងផ្ទាត់

ករណីទាំងនេះមិនត្រូវបានសាកល្បងទេ ដូច្នេះ README នេះមិនអះអាងអ្វីអំពីវាលើសពី
អ្វីដែលកូដប្រភព SDK បញ្ជាក់៖

- **`-32022` នៅពេលមានកំណែដែលត្រូវគ្នាទៅវិញទៅមក ឬគ្មានកំណែដែលត្រូវគ្នាទៅវិញទៅមក.** សមភាគីដែលបានកំណត់ជាមុន
  គាំទ្រតែកំណែទំនើបមួយប៉ុណ្ណោះ ដូច្នេះពួកវាមិនអាចបង្កឱ្យ
  ផ្លូវសាកល្បងម្តងទៀត
  ([L335-L365](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L335-L365)).
- **`-32020` និង `-32021` នៅលើការសាកល្បង.** គ្មានសមភាគីដែលបានកំណត់ជាមុនណាមួយផ្ញើវាទេ។ កូដ
  ប្រភពបោះកំហុសទាំងពីរឡើងវិញដោយគ្មានយន្តការជំនួស
  ([L366-L379](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L366-L379)).
- **HTTP 404, 405, 5xx, ការបញ្ជូនបន្ត និងការអស់ពេល HTTP.** `http_peer.py` តែប៉ុណ្ណោះ
  ឆ្លើយតបចំពោះ 400, 401 និង 403។
- **Linux និង macOS.** ការធ្វើតេស្តដោយខ្លួនឯងបានជោគជ័យតែលើ Windows ប៉ុណ្ណោះ។ CI ដំណើរការវានៅលើ
  `ubuntu-24.04`ដែលមិនទាន់ត្រូវបានសង្កេតឃើញសម្រាប់គម្រោងនេះទេ។
- **ការចាប់ផ្តើមត្រជាក់.** សមភាគីដែលឆ្លើយតបមានពេល 10 វិនាទី
  `DiscoverProbeTimeout`ដូចដែល [C# កាត](../../cards/csharp.md) បានណែនាំ។
  ការធ្វើតេស្តដោយខ្លួនឯងមិនទាន់ត្រូវបានវាស់វែងលើម៉ាស៊ីនភ្នាក់ងារបង្កើតដែលមានបន្ទុកខ្ពស់នៅឡើយទេ។
- **OAuth និង `subscriptions/listen`.** មន្ទីរពិសោធន៍មិនគ្របដណ្តប់លើទាំងពីរនេះទេ។

ត្រឡប់ទៅកាន់ [ទិដ្ឋភាពទូទៅនៃមេរៀន](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ការបដិសេធ**:
ឯកសារនេះត្រូវបានបម្លែងភាសា ដោយប្រើសេវាបម្លែងភាសា AI [Co-op Translator](https://github.com/Azure/co-op-translator)។ ទោះយើងខ្ញុំមានក្តីប្រាថ្នាឱ្យបានច្បាស់លាស់ តែសូមយល់ដឹងថាការបម្លែងដោយស្វ័យប្រវត្តិក៏អាចមានកំហុសឬភាពមិនត្រឹមត្រូវ។ ឯកសារដើមជាភាសាទីតាំងគួរត្រូវបានគេប្រើជាប្រភពច្បាស់លាស់។ សម្រាប់ព័ត៌មានសំខាន់ៗ សូមណែនាំឱ្យប្រើប្រាស់ការប្រែដោយមនុស្សជំនាញ។ យើងខ្ញុំមិនទទួលខុសត្រូវចំពោះការយល់ច្រឡំ ឬការបកស្រាយខុសបន្ទាប់ពីការប្រើប្រាស់ការបម្លែងនេះនោះទេ។
<!-- CO-OP TRANSLATOR DISCLAIMER END -->