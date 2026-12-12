# C ഉപയോഗിച്ച് നവംബർ peer-നെ മൈഗ്രേറ്റ് ചെയ്യുക# SDK

> ഈ പാഠം ലക്ഷ്യമിടുന്നത് [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

അതേ മാറ്റമില്ലാത്ത പഴയതും പുതിയതുമായ MCP peer-കളെ പ്രവർത്തിപ്പിച്ച്
[Python പരിഹാരത്തിൽ](../python/README.md) ഔദ്യോഗിക C# SDK-യും
`ModelContextProtocol` 2.4.1-ഉം ഉപയോഗിച്ച്, ഏത് revision ആണ് പ്രവർത്തിച്ചതെന്ന് wire-ൽ നിന്ന് തെളിയിക്കുക. ആദ്യം വായിക്കുക
ഈ [പാഠത്തിന്റെ അവലോകനം](../../README.md) യും [C# കാർഡും](../../cards/csharp.md)
ആദ്യം.

C-യ്ക്കായുള്ള സ്വയം-പരിശോധനയും അതേ ചോദ്യങ്ങൾക്കാണ് ഉത്തരം നൽകുന്നത്# Python ടെസ്റ്റുകൾ ഉത്തരം നൽകുന്നതുപോലെ
Python-നായി:

- client 2026-07-28-ൽ എത്തുന്നുണ്ടോ, `initialize` handshake ഇല്ലാതെ?
- അനുവദിക്കുമ്പോൾ മാത്രമാണോ അത് 2025-11-25-ലേക്ക് fallback ചെയ്യുന്നത്?
- നിശ്ശബ്ദമായ downgrade വ്യക്തമായി പരാജയപ്പെടുന്നുണ്ടോ?
- "unsupported"-ഉം "failed"-ഉം വേർതിരിച്ചുതന്നെ സൂക്ഷിക്കുന്നുണ്ടോ?

## മുൻവ്യവസ്ഥകൾ

- **.NET SDK 10.0.404.** പ്രോജക്റ്റ് ലക്ഷ്യമിടുന്നത് `net10.0`.
- **Python 3.10 അല്ലെങ്കിൽ അതിനുശേഷമുള്ള പതിപ്പ്** നിങ്ങളുടെ `PATH` യിൽ `python`ആണ്. CI-യിൽ 3.13.17 ആണ് ഉപയോഗിക്കുന്നത്. ഈ
  peer-കൾ Python-ന്റെ standard library മാത്രം ഉപയോഗിക്കുന്നതിനാൽ, ഇൻസ്റ്റാൾ ചെയ്യാനൊന്നുമില്ല
  മറ്റൊരു interpreter ഉപയോഗിക്കാൻ, സജ്ജമാക്കുക `PYTHON` environment variable,
  ഉദാഹരണത്തിന് `$env:PYTHON = "py"`.

ഏക NuGet package ആണ് `ModelContextProtocol` 2.4.1. അതിനുശേഷം `dotnet restore`,
സ്വയം-പരിശോധനയ്ക്ക് network ആവശ്യമില്ല: ഓരോ peer-വും നിങ്ങളുടെ കമ്പ്യൂട്ടറിൽ പ്രവർത്തിക്കുന്നു, HTTP
peer കേൾക്കുന്നത് `127.0.0.1`.

## ഈ ഫോൾഡറിലുള്ളത് എന്തൊക്കെ

| ഫയൽ | പങ്ക് |
| --- | --- |
| `MigrationLab.csproj` | Console app. മുന്നറിയിപ്പുകളെ പിശകുകളായി കണക്കാക്കുന്നു. |
| `Program.cs` | Entry point. സ്വയം-പരിശോധന നടത്തുന്നു. `--trace-dir <folder>` ഓരോ സാഹചര്യത്തിനും ഒരു JSON Lines trace-ും എഴുതുന്നു. |
| `SelfTest.cs` | ഏഴ് പരിശോധനകൾ. ഓരോന്നിനും `PASS` അല്ലെങ്കിൽ `FAIL` പ്രദർശിപ്പിക്കുകയും, ഏതെങ്കിലും പരിശോധന പരാജയപ്പെട്ടാൽ code 1-ൽ പുറത്തുകടക്കുകയും ചെയ്യുന്നു. |
| `LabPolicy.cs` | SDK-യ്ക്ക് മുകളിൽ ലാബ് ഏർപ്പെടുത്തുന്ന നിയമങ്ങൾ: `ProveRevision`, `RequireModern` trace guard-ഉം `RefusePermissionDowngrade`, `ConnectAsync`, `TryToolAsync`, `TryResourcesAsync`ഒപ്പം ഒരു ചെറിയ `outputSchema` checker-ഉം. |
| `Wire.cs` | റെക്കോർഡറുകളും peer ആരംഭിക്കുന്ന സംവിധാനങ്ങളും. |

peer-കളുടെ പകർപ്പുകൾ ഇവിടെ ഇല്ല. സ്വയം-പരിശോധന അവ freeze ചെയ്ത peer-കളെ ആരംഭിക്കുന്നത്
[`../python`](../python/README.md) ഉപയോഗിച്ചാണ് `python`അതിനാൽ ഓരോ ഭാഷയും സംസാരിക്കുന്നത്
അതേ bytes-നോടാണ്:

| Peer | ഉപയോഗം |
| --- | --- |
| `auth_error_peer.py` | ആധുനിക peer: കർശനമായ 2026-07-28 server. ഇത് ഉണ്ടെങ്കിൽ `WEATHER_TOKEN=let-me-in`, `get_forecast` പ്രവർത്തിക്കും. ഇത് ഇല്ലെങ്കിൽ, call പരാജയപ്പെടുന്നത് `-32010`. `--guard-discover` probe-ഉം നിരസിക്കുന്നു. |
| `legacy_peer.py` | Freeze ചെയ്ത 2025-11-25 server. `--discover-error` അത് എങ്ങനെ മറുപടി നൽകണമെന്ന് തീരുമാനിക്കുന്നു `server/discover`. |
| `broken_peer.py` | ഒരിക്കലും മറുപടി നൽകാത്ത dead peer (`--mode silent`) അല്ലെങ്കിൽ JSON അല്ലാത്തത് എഴുതുന്ന (`--mode garbage`). |
| `http_peer.py` | 2025-11-25-ൽ freeze ചെയ്ത Streamable HTTP server; ഇത് മറുപടിയായി നൽകുന്നത് `server/discover` 400, 401, അല്ലെങ്കിൽ 403. |

## പ്രവർത്തിപ്പിക്കുക

repository root-ൽ നിന്ന്:

```powershell
cd 03-GettingStarted\20-migrate-legacy-peer\solution\csharp
dotnet restore
dotnet build --no-restore
dotnet run --no-build
```

പ്രതീക്ഷിക്കുന്ന output. ആദ്യ വരിയിൽ നിങ്ങളുടെ കമ്പ്യൂട്ടറിലെ പൂർണ്ണ path കാണിക്കും;
സമയങ്ങൾ മാറാം:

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

പ്രവർത്തനം ഏകദേശം 10 സെക്കൻഡ് എടുക്കും; കൂടുതലും Python process-ുകൾ ആരംഭിക്കാനാണ്. ഓരോ കാത്തിരിപ്പിനും
പരിധിയുണ്ട്: നിശ്ശബ്ദ peer-കൾക്ക് 0.5-സെക്കൻഡ് probe timeout, dead peer-കൾക്ക്
6 സെക്കൻഡിനുള്ളിൽ പരാജയം, ഓരോ സാഹചര്യത്തിനും 30-സെക്കൻഡ് deadline.

wire trace-കൾ സൂക്ഷിക്കാൻ, ഒരു ഫോൾഡർ നൽകുക:

```powershell
dotnet run --no-build -- --trace-dir traces
```

ഓരോ ഫയലിലും ഓരോ സന്ദേശത്തിനും ഒരു JSON object വീതം ഉണ്ടാകും; അതിൽ `seq`, `dir`
(`client->server` അല്ലെങ്കിൽ `server->client`), HTTP സാഹചര്യങ്ങളിൽ HTTP status,
അതോടൊപ്പം JSON-RPC `message`. C# trace-കൾ commit ചെയ്യില്ല, കാരണം ഓരോ run-വും
അതേ കാര്യങ്ങൾ പരിശോധിക്കുന്നു. കഴിഞ്ഞാൽ ഫോൾഡർ ഇല്ലാതാക്കുക.

## wire എങ്ങനെ രേഖപ്പെടുത്തുന്നു

SDK നിങ്ങൾക്കുവേണ്ടി wire log ചെയ്യില്ല; അതിനാൽ client-ന്റെ താഴെ ലാബ് അത് രേഖപ്പെടുത്തുന്നു:

- **stdio.** `RecordingClientTransport` wrap ചെയ്യുന്നു `StdioClientTransport`. അത്
  ഓരോ `JsonRpcMessage` client അയയ്ക്കുന്നതും, SDK
  തിരികെ വായിക്കുന്ന ഓരോ സന്ദേശവും രേഖപ്പെടുത്തുന്നു.
- **HTTP.** `RecordingHandler`, ഒരു `DelegatingHandler` യിൽ `HttpClient` ഉപയോഗിക്കുന്ന
  `HttpClientTransport` ഓരോ request body-യും response
  status-ഉം body-യും രേഖപ്പെടുത്തുന്നു.

`ProveRevision` തുടർന്ന് ആ സന്ദേശങ്ങൾ മാത്രം നോക്കി ഏത് കാലഘട്ടമാണെന്ന് തീരുമാനിക്കുന്നു. വിജയകരമായ
`initialize` legacy ആണെന്ന് തെളിയിക്കുന്നു. വിജയകരമായ `server/discover`, തുടർന്ന്
ഉൾക്കൊള്ളുന്ന request-കൾ മാത്രം `io.modelcontextprotocol/protocolVersion` ഉപയോഗിച്ച് `_meta`,
modern ആണെന്ന് തെളിയിക്കുന്നു. മറ്റെന്തും തെളിയിക്കപ്പെട്ടതല്ല.

ആധുനിക trace-ന്റെ ചുരുക്കം. ഒന്നും `initialize` അയയ്ക്കുന്നില്ല; ഓരോ request-ലും version
ഉൾപ്പെടുന്നു:

```text
client->server {"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":1}
server->client {"result":{"resultType":"complete","supportedVersions":["2026-07-28"],"capabilities":{"tools":{}},...},"id":1}
client->server {"method":"tools/list","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":2}
client->server {"method":"tools/call","params":{"name":"get_forecast",...,"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":3}
server->client {"result":{"resultType":"complete",...,"structuredContent":{"city":"Seattle","temperature_c":21.5,"conditions":"sunny"},"isError":false},"id":3}
```

ഇതിനെതിരായ fallback trace `legacy_peer.py --discover-error method-not-found`:

```text
client->server {"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":1}
server->client {"error":{"code":-32601,"message":"Method not found"},"id":1}
client->server {"method":"initialize","params":{"protocolVersion":"2025-11-25","capabilities":{},"clientInfo":{...}},"id":2}
server->client {"result":{"protocolVersion":"2025-11-25","capabilities":{"tools":{}},"serverInfo":{"name":"legacy-weather","version":"1.4.0"}},"id":2}
```

## ഓരോ പരിശോധനയും തെളിയിക്കുന്നത്

ലെ നിയമങ്ങൾ **ബോൾഡ്** ആയി ഉദ്ധരിച്ചിരിക്കുന്നത് specification-ൽ നിന്നുള്ളതാണ്. ഇങ്ങനെ അടയാളപ്പെടുത്തിയ വരികൾ *പ്രായോഗിക രീതികൾ* ഈ
ലാബിന്റെ എഞ്ചിനീയറിങ് തീരുമാനങ്ങളാണ്; specification-ന്റെ ആവശ്യകതകളല്ല.

| പരിശോധന | ഇത് തെളിയിക്കുന്നത് | നിയമം |
| --- | --- | --- |
| 1. ആധുനിക peer, `initialize` | ഇല്ലാതെ `ProtocolVersion` വെച്ചാൽ `null`, client, `auth_error_peer.py`ഉപയോഗിച്ച് 2026-07-28-നെ negotiate ചെയ്യുന്നു. wire കൃത്യമായി `server/discover`, `tools/list`, `tools/call`ആണ്. ഓരോ request-ലും version `_meta`. `structuredContent` ഉൾപ്പെടുന്നു, കൂടാതെ `outputSchema`യിൽ പൊരുത്തപ്പെടുകയും `RequireModern` വിജയിക്കുകയും ചെയ്യുന്നു. | രണ്ട് കാലഘട്ടങ്ങളെയും പിന്തുണയ്ക്കുന്ന client **ചെയ്യണം** ഉപയോഗിച്ച് probe ചെയ്യാൻ `server/discover` മറ്റേതെങ്കിലും request-നു മുമ്പ് ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| 2. പഴയ peer-ലേക്ക് fallback ചെയ്യുന്നു | `-32601`, `-32602`, ഒപ്പം `-32000` probe-ൽ സംഭവിച്ചാൽ രണ്ടും `initialize`. `NegotiatedProtocolVersion` ആണ് `2025-11-25`, `get_forecast` ഇപ്പോഴും പ്രവർത്തിക്കുന്നത്; `ProveRevision` legacy എന്ന് പറയുന്നു; കൂടാതെ `RequireModern` എറിയുന്നു `SilentDowngradeException`ശൂന്യമായ `{}` discover ഫലം നൽകുന്നതും എറിയുന്നു `JsonException` ഒന്നും അയയ്ക്കുന്നില്ല `initialize`. | Fallback **പാടില്ല** ഒരു പ്രത്യേക error code-നെ മാത്രം ആശ്രയിച്ച് നിർണ്ണയിക്കുന്നത് ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| 3. Pin ചെയ്ത client downgrade നിരസിക്കുന്നു | സജ്ജമാക്കിയാൽ `ProtocolVersion = "2026-07-28"`, client എറിയുന്നത് `McpException` ("അഭ്യർത്ഥിച്ച protocol version '2026-07-28'-നെ പിന്തുണയ്ക്കുന്നില്ല") probe-നുശേഷവും `initialize`ന് മുമ്പും. wire-ൽ ഉള്ളത് `server/discover`മാത്രമാണ്; തെളിവ് അനിശ്ചിതമാണ്. | ആധുനിക പതിപ്പുകൾ മാത്രം പിന്തുണയ്ക്കുന്ന client **ചെയ്യണം** ആദ്യം probe ചെയ്യാൻ; അങ്ങനെ അത് നിർണ്ണായകമായി പരാജയപ്പെടുകയും "ഉപയോക്താവിന് നടപടി സ്വീകരിക്കാവുന്ന പിശക് കാണിക്കുകയും" ചെയ്യും ([versioning](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). |
| 4. നിശ്ശബ്ദവും dead-ുമായ peer-കൾക്ക് സമയപരിധിയുണ്ട് | probe അവഗണിക്കുന്ന peer-ന് ലഭിക്കുന്നത് `notifications/cancelled` 0.5-സെക്കൻഡ് `DiscoverProbeTimeout`കഴിഞ്ഞാൽ, തുടർന്ന് `initialize`; പിന്നെ 2025-11-25-ൽ അവസാനിക്കുന്നു. Pin ചെയ്താൽ, അതേ peer പരാജയപ്പെടുന്നത് `McpException`ആണ്. നിശ്ശബ്ദമായാലും garbage എഴുതിയാലും dead peer പരാജയപ്പെടുന്നത് `TimeoutException` 6 സെക്കൻഡിനുള്ളിൽ; അതിന്റെ trace തെളിയിക്കപ്പെടാത്തതായിത്തന്നെ തുടരും. | പഴയ server-കൾ മറുപടിയായി നൽകുന്നത് "നിർവഹണം നിർവചിക്കുന്ന പിശകുകളാണ്; (സാധാരണയായി `-32601` അല്ലെങ്കിൽ `-32602`) ഒട്ടും മറുപടി നൽകാതിരിക്കലും" ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). 6-സെക്കൻഡ് പരിധി *പ്രായോഗിക രീതിയാണ്*. |
| 5. Auth ഒരിക്കലും കാലഘട്ടം തിരഞ്ഞെടുക്കുന്നില്ല | HTTP-യിൽ probe-ന് ലഭിക്കുന്ന 401-ഉം 403-ഉം എറിയുന്നത് `HttpRequestException`ആണ്; പുറപ്പെടുന്നത് `server/discover` മാത്രമാണ്. ശൂന്യമായ 400, 2025-11-25-ലേക്ക് fallback ചെയ്യുന്നു; pin ചെയ്ത client അത് നിരസിക്കുന്നു. stdio-യിൽ, SDK ഒരു `-32010` probe-ന് മറുപടിയായി അയയ്ക്കുന്നത് `initialize`. `LabPolicy.ConnectAsync` ആണ്; അത് `initialize` wire-ലെത്തുന്നതിന് മുമ്പ് തടയുകയും, എന്നിട്ടും ഒരു `-32601` peer-നെ fallback ചെയ്യാൻ അനുവദിക്കുകയും ചെയ്യുന്നു. | രണ്ട് കാലഘട്ടങ്ങളെയും പിന്തുണയ്ക്കുന്ന client **ചെയ്യാം** ആദ്യം ആധുനിക request പരീക്ഷിക്കുകയും, `400 Bad Request` സംഭവിച്ചാൽ **ചെയ്യണം** body പരിശോധിക്കാൻ ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)). 401-ഉം 403-ഉം വരുന്നത് [അനുമതിയിൽ നിന്നാണ്](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization); versioning-ൽ നിന്നല്ല. fallback ചെയ്യാൻ വിസമ്മതിക്കുന്നത് `-32010` ആണ് *പ്രായോഗിക രീതി*: specification-ന്റെ അക്ഷരാർഥത്തിൽ നിന്ന് ലാബ് മനഃപൂർവം മാറിയതിന്റെ ഉദാഹരണം. |
| 6. Unsupported എന്നത് failed എന്നല്ല | പഴയ peer-നെതിരെ, `resources` unsupported ആണ്, കാരണം `ServerCapabilities.Resources` ആണ് `null`; ഒന്നും `resources/list` പുറപ്പെടുന്നില്ല. `get_alerts` unsupported ആണ്, കാരണം `tools/list` അതിൽ അത് ഉൾപ്പെടുന്നില്ല; ഒന്നും `tools/call` പുറപ്പെടുന്നില്ല. ഒരു `get_forecast` token ഇല്ലാത്ത call പരാജയപ്പെടുന്നത് `-32010`ആണ്; client 2026-07-28-ൽത്തന്നെ തുടരുകയും `initialize`. | *ഒന്നും അയയ്ക്കാതിരിക്കുകയും ചെയ്യുന്നു. പ്രായോഗിക രീതി.* Unsupported എന്നാൽ മറ്റൊരു വഴി തിരഞ്ഞെടുക്കുക. Failed എന്നാൽ അന്വേഷിക്കുക. |
| 7. Output schema-യുടെ negative case | സജ്ജമാക്കിയാൽ `--bad-output`, രണ്ട് peer-കളും തിരികെ നൽകുന്നത് `"temperature_c": "warm"` ആണ്; ഒന്നും `conditions`. `CallToolAsync` രണ്ട് കാലഘട്ടങ്ങളിലും ആ ഫലം പിശകില്ലാതെ തിരികെ നൽകുന്നു. `TryToolAsync` അത് പരിശോധിക്കുന്നത് `outputSchema` എന്നതിനെതിരെ; തുടർന്ന് റിപ്പോർട്ട് ചെയ്യുന്നത് `failed`. | Server-കൾ **നിർബന്ധമായും** output schema-യോട് പൊരുത്തപ്പെടുന്ന structured result-കൾ തിരികെ നൽകണം; client-കൾ **ചെയ്യണം** അവ validate ചെയ്യാൻ ([tools](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)). |

ഓരോ പരിശോധനയും ശരിയായ കാരണത്താലാണ് പരാജയപ്പെടുന്നത്. ഇവിടെ permission പരിശോധന
`RefusePermissionDowngrade` യും schema പരിശോധനയും പ്രവർത്തനരഹിതമാക്കിയപ്പോൾ, 5-ഉം 7-ഉം പരിശോധനകൾ
പരാജയപ്പെടുകയും run code 1-ൽ അവസാനിക്കുകയും ചെയ്തു:

```text
FAIL 5 auth never selects an era: InvalidOperationException: 401: not classified as permission
FAIL 7 output schema negative case: InvalidOperationException: legacy_peer.py: Outcome { Status = ok, ... }
FAIL Migration lab self-test: 5 auth never selects an era, 7 output schema negative case
```

## SDK 2.4.1 ചെയ്യുന്നത്

ഈ പെരുമാറ്റങ്ങൾ മുകളിലെ run-കളിൽ നിന്നും
[`McpClientImpl.cs` v2.4.1-ലെ](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs).
നിന്നും ലഭിക്കുന്നതാണ്. അവയിൽ മാറ്റം വരുത്തുന്ന SDK മാറ്റം സ്വയം-പരിശോധനയിൽ പരാജയപ്പെടും;
അതോടെ run പരാജയപ്പെടും.

- **probe-ലെ ഏതൊരു JSON-RPC പിശകും fallback ചെയ്യാൻ ഇടയാക്കും,** ഇവ ഒഴികെ `-32020`, `-32021`,
  കൂടാതെ `-32022`
  ([L380-L392](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L380-L392)).
  അതിൽ ഉൾപ്പെടുന്നത് `-32010`ഉം ആണ്. SDK permission പിശകിനെ പ്രത്യേകമായി പരിഗണിക്കുന്നില്ല;
  അതുകൊണ്ടാണ് ലാബ് wrap ചെയ്യുന്നത് `ConnectAsync`.
- **HTTP 400-ഉം 404-ഉം fallback ചെയ്യുന്നു. മറ്റു status-കൾ അങ്ങനെ ചെയ്യുന്നില്ല**
  ([L393-L408](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L393-L408)).
  401 അല്ലെങ്കിൽ 403, `HttpRequestException`ആയി പുറത്തുവരുന്നു; അതിനാൽ HTTP-യിൽ SDK
  permission പിശകിനെ ഒരു കാലഘട്ടമായി വായിക്കാൻ ഇതിനകം വിസമ്മതിക്കുന്നു.
- **probe timeout fallback ചെയ്യുന്നു**
  ([L409-L414](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L409-L414)).
  client കൂടി അയയ്ക്കുന്നത് `notifications/cancelled` ആണ്, probe-നായി.
- **Pin ചെയ്ത client ഇപ്പോഴും probe ചെയ്യുന്നു,** ശേഷം എറിയുന്നു `McpException` ഇതിന് മുമ്പ്
  `initialize`
  ([L437-L449](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L437-L449)).
  probe നിരസിക്കപ്പെട്ടത്
  കൊണ്ടായിരുന്നാലും, സന്ദേശം server "initialize handshake ആവശ്യപ്പെടുന്നതായി തോന്നുന്നു" എന്ന് പറയുന്നു `-32010`. കണ്ടെത്താൻ trace വായിക്കുക
  യഥാർഥ കാരണം.
- **ശൂന്യമായ discover ഫലം fallback സൂചനയല്ല.** `{}` എറിയുന്നു
  `JsonException` ആവശ്യമായതിനാൽ `DiscoverResult` അംഗങ്ങൾ ഇല്ലാതാകുന്നു. ഈ
  പാഠത്തിലെ stdio പട്ടിക, "ഒരു `DiscoverResult`അല്ലാത്ത ഫലത്തെ"
  legacy ആയി കണക്കാക്കുന്നു; Python ലാബ് fallback ചെയ്യുന്നു. C# client പിശക് വ്യക്തമായി കാണിക്കുന്നു.
- **ക്ലയന്റ് സാധുത പരിശോധിക്കുന്നില്ല `structuredContent`.** `CallToolAsync`
  സ്കീമയെ തകർക്കുന്ന ഉള്ളടക്കം തിരികെ നൽകുന്നു `outputSchema` പിശകില്ലാതെ. അത് സാധുത പരിശോധിക്കുക
  നിങ്ങൾ തന്നെ, `TryToolAsync` ചെയ്യുന്നതുപോലെ.
- **JSON അല്ലാത്ത വരികൾ stdio റീഡർ ഒഴിവാക്കുന്നു**
  ([`StreamClientSessionTransport.cs` L166](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/StreamClientSessionTransport.cs#L166)).
  അസംബന്ധമായ ഉള്ളടക്കം എഴുതുന്ന ഒരു പിയർ പ്രതികരിക്കാത്ത പിയറിനെപ്പോലെയാണ് തോന്നുക, കൂടാതെ റെക്കോർഡറിന്
  പാർസറിന് മുകളിലായതിനാൽ ആ വരികൾ കാണാനാകില്ല.

`SchemaCheck` ൽ `LabPolicy.cs` ലാബിന്റെ സ്കീമകൾ ഉപയോഗിക്കുന്ന കീവേഡുകൾ മാത്രമാണ് ഉൾക്കൊള്ളുന്നത്:
`type`, `enum`, `required`, `properties`, `items`, കൂടാതെ `false` സ്കീമയും.
പ്രൊഡക്ഷനിൽ, പൂർണ്ണമായ JSON Schema 2020-12 വാലിഡേറ്റർ ഉപയോഗിക്കുക.

## സ്ഥിരീകരിക്കാത്തത്

ഈ സാഹചര്യങ്ങൾ പരീക്ഷിച്ചിട്ടില്ല; അതിനാൽ അവയെക്കുറിച്ച് ഈ README അവകാശവാദമൊന്നും ഉന്നയിക്കുന്നില്ല, ഇതിലപ്പുറം
SDK സോഴ്‌സ് പറയുന്നതെന്താണോ അതൊഴികെ:

- **`-32022` പൊരുത്തപ്പെടുന്ന പതിപ്പുള്ളപ്പോൾ, അല്ലെങ്കിൽ പൊതുവായ പതിപ്പൊന്നുമില്ലാത്തപ്പോൾ.** സ്ഥിരപ്പെടുത്തിയ
  പിയറുകൾ ഒരു ആധുനിക പതിപ്പിനെ മാത്രമാണ് പിന്തുണയ്ക്കുന്നത്; അതിനാൽ SDK-യുടെ
  വീണ്ടും ശ്രമിക്കുന്ന പാത പ്രവർത്തനക്ഷമമാക്കാൻ അവയ്ക്ക് കഴിയില്ല
  ([L335-L365](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L335-L365)).
- **`-32020` കൂടാതെ `-32021` പ്രോബ് ചെയ്യുമ്പോൾ.** സ്ഥിരപ്പെടുത്തിയ പിയറുകളൊന്നും അവ അയയ്ക്കുന്നില്ല. സോഴ്‌സ്
  ഫാൾബാക്ക് ഇല്ലാതെ ഇവ രണ്ടും വീണ്ടും ത്രോ ചെയ്യുന്നു
  ([L366-L379](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L366-L379)).
- **HTTP 404, 405, 5xx, റീഡയറക്ടുകൾ, HTTP സമയപരിധി തീരലുകൾ.** `http_peer.py` മാത്രമാണ്
  400, 401, 403 എന്നിവയ്ക്ക് മറുപടി നൽകുന്നത്.
- **Linux, macOS എന്നിവ.** സ്വയംപരിശോധന Windows-ൽ മാത്രമാണ് വിജയിച്ചത്. CI ഇത് പ്രവർത്തിപ്പിക്കുന്നത്
  `ubuntu-24.04`ൽ, ഈ പ്രോജക്റ്റിൽ ഇതുവരെ അത് നിരീക്ഷിച്ചിട്ടില്ല.
- **തണുത്ത തുടക്കങ്ങൾ.** മറുപടി നൽകുന്ന പിയറുകൾക്ക് 10 സെക്കൻഡ്
  `DiscoverProbeTimeout`എന്ന് [C# കാർഡ്](../../cards/csharp.md) സൂചിപ്പിക്കുന്നു.
  ലോഡുള്ള ബിൽഡ് ഏജന്റിൽ സ്വയംപരിശോധനയുടെ പ്രകടനം ഇതുവരെ അളന്നിട്ടില്ല.
- **OAuth-ഉം `subscriptions/listen`.** ഇവയിൽ ഒന്നും ലാബ് ഉൾക്കൊള്ളുന്നില്ല.

തിരികെ പോകുക: [പാഠത്തിന്റെ അവലോകനം](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**അറിയിപ്പ്**:
ഈ രേഖ AI പരിഭാഷാ സേവനം [Co-op Translator](https://github.com/Azure/co-op-translator) ഉപയോഗിച്ച് പരിഭാഷപ്പെടുത്തിയതാണ്. ഞങ്ങൾ കൃത്യതയ്ക്കായി ശ്രമിക്കുന്നുവെങ്കിലും, ഓട്ടോമേറ്റഡ് പരിഭാഷകളിൽ പിഴവുകൾ അല്ലെങ്കിൽ തെറ്റായ വിവരങ്ങൾ ഉണ്ടാകാൻ സാധ്യതയുണ്ട്. അതിന്റെ സ്വാഭാവിക ഭാഷയിലുള്ള അസൽ രേഖയാണ് പ്രാമാണികമായ ഉറവിടമായി പരിഗണിക്കേണ്ടത്. നിർണായകമായ വിവരങ്ങൾക്ക്, പ്രൊഫഷണൽ മനുഷ്യ പരിഭാഷ ശുപാർശ ചെയ്യുന്നു. ഈ പരിഭാഷ ഉപയോഗിച്ച് ഉണ്ടാകുന്ന തെറ്റിദ്ധാരണകൾ അല്ലെങ്കിൽ തെറ്റായ വ്യാഖ്യാനങ്ങൾക്കായി ഞങ്ങൾ ഉത്തരവാദികളല്ല.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->