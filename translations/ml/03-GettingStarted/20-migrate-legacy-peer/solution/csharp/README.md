# C ഉപയോഗിച്ച് നവംബർ പിയറിനെ മൈഗ്രേറ്റ് ചെയ്യുക# SDK

> ഈ പാഠം ലക്ഷ്യമിടുന്നത് [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

പഴയതും പുതിയതുമായ ഒരേ ഫ്രോസൺ MCP പിയറുകളെ പ്രവർത്തിപ്പിച്ച്
[Python പരിഹാരത്തിൽ](../python/README.md) ഔദ്യോഗിക C# SDK ഉപയോഗിച്ച്,
`ModelContextProtocol` 2.4.1-ൽ, ഏത് പതിപ്പാണ് പ്രവർത്തിച്ചതെന്ന് വയറിൽ നിന്ന് തെളിയിക്കുക. വായിക്കുക
ആദ്യം [പാഠത്തിന്റെ അവലോകനം](../../README.md) കൂടാതെ [C# കാർഡും](../../cards/csharp.md)
.

C-യ്ക്കായുള്ള സ്വയംപരിശോധനയും അതേ ചോദ്യങ്ങൾക്കാണ് ഉത്തരം നൽകുന്നത്# Python പരിശോധനകൾ ഉത്തരം നൽകുന്നതുപോലെ
Python-നായി:

- കൈമാറ്റമില്ലാതെ ക്ലയന്റിന് 2026-07-28-ലേക്ക് എത്താനാകുമോ `initialize` ?
- അനുവദിക്കുമ്പോൾ മാത്രമാണോ അത് 2025-11-25-ലേക്ക് തിരികെ പോകുന്നത്?
- നിശ്ശബ്ദമായ പതിപ്പ് തരംതാഴ്ത്തൽ വ്യക്തമായി പരാജയപ്പെടുന്നുണ്ടോ?
- "പിന്തുണയില്ല" എന്നതും "പരാജയപ്പെട്ടു" എന്നതും വേർതിരിച്ചിട്ടുണ്ടോ?

## മുൻവ്യവസ്ഥകൾ

- **.NET SDK 10.0.404.** പദ്ധതി ലക്ഷ്യമിടുന്നത് `net10.0`.
- **Python 3.10 അല്ലെങ്കിൽ അതിന് ശേഷമുള്ള പതിപ്പ്** നിങ്ങളുടെ `PATH` പോലെ `python`ൽ. CI 3.13.17 ഉപയോഗിക്കുന്നു. ഈ
  പിയറുകൾ Python-ന്റെ സ്റ്റാൻഡേർഡ് ലൈബ്രറി മാത്രം ഉപയോഗിക്കുന്നതിനാൽ ഇൻസ്റ്റാൾ ചെയ്യാനൊന്നുമില്ല
  pip ഉപയോഗിച്ച്. മറ്റൊരു ഇന്റർപ്രിറ്റർ ഉപയോഗിക്കാൻ, സജ്ജമാക്കുക `PYTHON` പരിസ്ഥിതി വേരിയബിൾ,
  ഉദാഹരണത്തിന് `$env:PYTHON = "py"`.

NuGet പാക്കേജ് ഒന്ന് മാത്രമാണ് `ModelContextProtocol` 2.4.1. അതിനുശേഷം `dotnet restore`,
സ്വയംപരിശോധനയ്ക്ക് നെറ്റ്‌വർക്ക് ആവശ്യമില്ല: ഓരോ പിയറും നിങ്ങളുടെ മെഷീനിൽ പ്രവർത്തിക്കുന്നു, HTTP
പിയർ കേൾക്കുന്നത് `127.0.0.1`.

## ഈ ഫോൾഡറിൽ എന്തൊക്കെയുണ്ട്

| ഫയൽ | പങ്ക് |
| --- | --- |
| `MigrationLab.csproj` | കൺസോൾ ആപ്പ്. മുന്നറിയിപ്പുകളെ പിശകുകളായി കണക്കാക്കുന്നു. |
| `Program.cs` | എൻട്രി പോയിന്റ്. സ്വയംപരിശോധന പ്രവർത്തിപ്പിക്കുന്നു. `--trace-dir <folder>` ഓരോ സാഹചര്യത്തിനും ഒരു JSON Lines ട്രേസും എഴുതുന്നു. |
| `SelfTest.cs` | ഏഴ് പരിശോധനകൾ. ഓരോന്നിനും `PASS` അല്ലെങ്കിൽ `FAIL` പ്രിന്റ് ചെയ്യുന്നു; ഏതെങ്കിലും പരിശോധന പരാജയപ്പെട്ടാൽ എക്സിറ്റ് കോഡ് 1 നൽകുന്നു. |
| `LabPolicy.cs` | SDK-യുടെ മുകളിൽ ലാബിന്റെ നിയമങ്ങൾ: `ProveRevision`, ട്രേസ് ഗാർഡ്, `RequireModern` കൂടാതെ `RefusePermissionDowngrade`, `ConnectAsync`, `TryToolAsync`, `TryResourcesAsync`, ഒരു ചെറിയ `outputSchema` ചെക്കറും. |
| `Wire.cs` | റെക്കോർഡറുകളും പിയർ ലോഞ്ചറുകളും. |

പിയറുകൾ പകർത്തിയവയല്ല. സ്വയംപരിശോധന ഫ്രോസൺ പിയറുകളെ ഇവിടെ ആരംഭിക്കുന്നു
[`../python`](../python/README.md) ൽ `python`ഉപയോഗിച്ച്, അതിനാൽ എല്ലാ ഭാഷകളും സംസാരിക്കുന്നത്
ഒരേ ബൈറ്റുകളാണ്:

| പിയർ | ഇങ്ങനെ ഉപയോഗിക്കുന്നു |
| --- | --- |
| `auth_error_peer.py` | ആധുനിക പിയർ: കർശനമായ 2026-07-28 സെർവർ. ഇതോടെ `WEATHER_TOKEN=let-me-in`, `get_forecast` പ്രവർത്തിക്കുന്നു. ഇതില്ലാതെ, കോൾ പരാജയപ്പെടുന്നത് `-32010`. `--guard-discover` പ്രോബും നിരസിക്കുന്നു. |
| `legacy_peer.py` | ഫ്രോസൺ 2025-11-25 സെർവർ. `--discover-error` എങ്ങനെ മറുപടി നൽകണമെന്ന് തിരഞ്ഞെടുക്കുന്നു `server/discover`. |
| `broken_peer.py` | ഒരിക്കലും മറുപടി നൽകാത്ത നിർജ്ജീവ പിയർ (`--mode silent`) അല്ലെങ്കിൽ JSON അല്ലാത്തത് എഴുതുന്നു (`--mode garbage`). |
| `http_peer.py` | 400, 401, അല്ലെങ്കിൽ 403 നൽകി മറുപടി നൽകുന്ന ഫ്രോസൺ 2025-11-25 Streamable HTTP സെർവർ. `server/discover` മറുപടിയായി |

## പ്രവർത്തിപ്പിക്കുക

റിപ്പോസിറ്ററി റൂട്ടിൽ നിന്ന്:

```powershell
cd 03-GettingStarted\20-migrate-legacy-peer\solution\csharp
dotnet restore
dotnet build --no-restore
dotnet run --no-build
```

പ്രതീക്ഷിക്കുന്ന ഔട്ട്പുട്ട്. ആദ്യ വരി നിങ്ങളുടെ മെഷീനിലെ പൂർണ്ണ പാത കാണിക്കുന്നു;
സമയങ്ങൾ വ്യത്യാസപ്പെടാം:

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

പ്രവർത്തനം ഏകദേശം 10 സെക്കൻഡ് എടുക്കും; ഭൂരിഭാഗവും Python പ്രോസസ്സുകൾ ആരംഭിക്കാനാണ്. ഓരോ കാത്തിരിപ്പിനും
പരിധിയുണ്ട്: നിശ്ശബ്ദ പിയറുകൾക്ക് 0.5-സെക്കൻഡ് പ്രോബ് ടൈംഔട്ട് ലഭിക്കും, നിർജ്ജീവ പിയറുകൾ
6 സെക്കൻഡിനുള്ളിൽ പരാജയപ്പെടും, ഓരോ സാഹചര്യത്തിനും 30-സെക്കൻഡ് സമയപരിധിയുണ്ട്.

വയർ ട്രേസുകൾ നിലനിർത്താൻ, ഒരു ഫോൾഡർ നൽകുക:

```powershell
dotnet run --no-build -- --trace-dir traces
```

ഓരോ ഫയലിലും സന്ദേശത്തിന് ഒരു JSON ഒബ്ജക്റ്റ് വീതം ഉണ്ടായിരിക്കും; അതിൽ `seq`, `dir`
(`client->server` അല്ലെങ്കിൽ `server->client`), HTTP സാഹചര്യങ്ങളിലെ HTTP സ്റ്റാറ്റസ്,
കൂടാതെ JSON-RPC `message`. C# ട്രേസുകൾ കമ്മിറ്റ് ചെയ്യുന്നില്ല, കാരണം ഓരോ റണ്ണും
അതേ വസ്തുതകൾ പരിശോധിക്കുന്നു. കഴിഞ്ഞാൽ ഫോൾഡർ ഇല്ലാതാക്കുക.

## വയർ എങ്ങനെ രേഖപ്പെടുത്തുന്നു

SDK വയർ ലോഗ് ചെയ്യുന്നില്ല; അതിനാൽ ലാബ് ക്ലയന്റിന് താഴെ രേഖപ്പെടുത്തുന്നു:

- **stdio.** `RecordingClientTransport` നെ പൊതിയുന്നു `StdioClientTransport`. അത്
  ഓരോന്നും രേഖപ്പെടുത്തുന്നു `JsonRpcMessage` ക്ലയന്റ് അയയ്ക്കുന്നതും SDK
  തിരികെ വായിക്കുന്ന ഓരോ സന്ദേശവും.
- **HTTP.** `RecordingHandler`, ഒരു `DelegatingHandler` യുടെ `HttpClient` ഉപയോഗിക്കുന്ന, ഓരോ അഭ്യർത്ഥന ബോഡിയും പ്രതികരണവും രേഖപ്പെടുത്തുന്ന
  `HttpClientTransport` അഭ്യർത്ഥന ബോഡിയും പ്രതികരണ
  സ്റ്റാറ്റസും ബോഡിയും രേഖപ്പെടുത്തുന്നു.

`ProveRevision` തുടർന്ന് ആ സന്ദേശങ്ങൾ മാത്രം നോക്കി കാലഘട്ടം തീരുമാനിക്കുന്നു. വിജയകരമായ
`initialize` ലെഗസി ആണെന്ന് തെളിയിക്കുന്നു. വിജയകരമായ `server/discover`, തുടർന്ന്
ഉൾക്കൊള്ളുന്ന അഭ്യർത്ഥനകൾ മാത്രം `io.modelcontextprotocol/protocolVersion` ൽ `_meta`,
ആധുനികമാണെന്ന് തെളിയിക്കുന്നു. മറ്റെന്തും തെളിയിക്കപ്പെട്ടതല്ല.

ചുരുക്കിയ ആധുനിക ട്രേസ്. ഒന്നും `initialize` പുറത്തേക്ക് പോകുന്നില്ല; ഓരോ അഭ്യർത്ഥനയും
പതിപ്പ് ഉൾക്കൊള്ളുന്നു:

```text
client->server {"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":1}
server->client {"result":{"resultType":"complete","supportedVersions":["2026-07-28"],"capabilities":{"tools":{}},...},"id":1}
client->server {"method":"tools/list","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":2}
client->server {"method":"tools/call","params":{"name":"get_forecast",...,"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":3}
server->client {"result":{"resultType":"complete",...,"structuredContent":{"city":"Seattle","temperature_c":21.5,"conditions":"sunny"},"isError":false},"id":3}
```

ഇതിനെതിരായ ഫാൾബാക്ക് ട്രേസ് `legacy_peer.py --discover-error method-not-found`:

```text
client->server {"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":1}
server->client {"error":{"code":-32601,"message":"Method not found"},"id":1}
client->server {"method":"initialize","params":{"protocolVersion":"2025-11-25","capabilities":{},"clientInfo":{...}},"id":2}
server->client {"result":{"protocolVersion":"2025-11-25","capabilities":{"tools":{}},"serverInfo":{"name":"legacy-weather","version":"1.4.0"}},"id":2}
```

## ഓരോ പരിശോധനയും തെളിയിക്കുന്നത്

ലെ നിയമങ്ങൾ **ബോൾഡ്** ആയി ഉദ്ധരിക്കുന്നത് സ്പെസിഫിക്കേഷനാണ്. ഇങ്ങനെ അടയാളപ്പെടുത്തിയ വരികൾ *പ്രായോഗികത* ഈ
ലാബിന്റെ എഞ്ചിനീയറിങ് തിരഞ്ഞെടുപ്പുകളാണ്, സ്പെസിഫിക്കേഷൻ ആവശ്യകതകളല്ല.

| പരിശോധന | തെളിയിക്കുന്നത് | നിയമം |
| --- | --- | --- |
| 1. ആധുനിക പിയർ, `initialize` | ഉപയോഗിക്കാതെ `ProtocolVersion` വച്ചാൽ `null`, ക്ലയന്റ് 2026-07-28-നെ ഇതുപയോഗിച്ച് ചർച്ചചെയ്ത് ഉറപ്പിക്കുന്നു `auth_error_peer.py`. വയർ കൃത്യമായി `server/discover`, `tools/list`, `tools/call`ആണ്. ഓരോ അഭ്യർത്ഥനയും പതിപ്പ് ഇതിൽ വഹിക്കുന്നു `_meta`. `structuredContent` യോജിക്കുന്നത് `outputSchema`നോട്, കൂടാതെ `RequireModern` വിജയിക്കുന്നു. | രണ്ട് കാലഘട്ടങ്ങളെയും പിന്തുണയ്ക്കുന്ന ക്ലയന്റ് **വേണം** ഉപയോഗിച്ച് പ്രോബ് ചെയ്യാൻ `server/discover` മറ്റേതെങ്കിലും അഭ്യർത്ഥനയ്ക്ക് മുമ്പ് ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| 2. പഴയ പിയർ ഫാൾബാക്ക് ചെയ്യുന്നു | `-32601`, `-32602`, കൂടാതെ `-32000` പ്രോബിൽ ഇവ ഓരോന്നും `initialize`. `NegotiatedProtocolVersion` ആയിരിക്കാൻ ഇടയാക്കുന്നു `2025-11-25`, `get_forecast` ഇപ്പോഴും പ്രവർത്തിക്കുന്നു, `ProveRevision` ലെഗസിയാണെന്ന് പറയുന്നു, കൂടാതെ `RequireModern` എറിയുന്നു `SilentDowngradeException`ശൂന്യമായ `{}` ഡിസ്കവർ ഫലം എറിയുന്നു `JsonException` ഒന്നും അയയ്ക്കുന്നില്ല `initialize`. | ഫാൾബാക്ക് **പാടില്ല** ഒരു പ്രത്യേക പിശക് കോഡിനെ ആശ്രയിച്ചിരിക്കാൻ ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| 3. പിൻ ചെയ്ത ക്ലയന്റ് തരംതാഴ്ത്തൽ നിരസിക്കുന്നു | ഉപയോഗിക്കുമ്പോൾ `ProtocolVersion = "2026-07-28"`, ക്ലയന്റ് എറിയുന്നത് `McpException` ("ആവശ്യപ്പെട്ട പ്രോട്ടോക്കോൾ പതിപ്പ് '2026-07-28' പിന്തുണയ്ക്കുന്നില്ല") പ്രോബിന് ശേഷവും ഇതിന് മുമ്പും `initialize`. വയറിൽ ഉള്ളത് `server/discover`മാത്രമാണ്; തെളിവ് സ്ഥിരീകരിക്കപ്പെട്ടതല്ല. | ആധുനിക പതിപ്പ് മാത്രം പിന്തുണയ്ക്കുന്ന ക്ലയന്റ് **വേണം** ആദ്യം പ്രോബ് ചെയ്യാൻ, അങ്ങനെ അത് നിർണായകമായി പരാജയപ്പെടുകയും "ഉപയോക്താവിന് പ്രവർത്തനക്ഷമമായ പിശക് കാണിക്കുകയും" ചെയ്യുന്നു ([പതിപ്പ് നിർണ്ണയം](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). |
| 4. നിശ്ശബ്ദവും നിർജ്ജീവവുമായ പിയറുകൾക്ക് സമയപരിധിയുണ്ട് | പ്രോബിനെ അവഗണിക്കുന്ന പിയറിന് ലഭിക്കുന്നത് `notifications/cancelled` 0.5-സെക്കൻഡ് `DiscoverProbeTimeout`ന് ശേഷം, തുടർന്ന് `initialize`; പിന്നെ 2025-11-25-ലേക്ക് അവസാനിക്കുന്നു. പിൻ ചെയ്തിരിക്കുമ്പോൾ, അതേ പിയർ പരാജയപ്പെടുന്നത് `McpException`ആണ്. നിശ്ശബ്ദമായാലും മാലിന്യ ഡാറ്റ എഴുതിയാലും നിർജ്ജീവ പിയർ പരാജയപ്പെടുന്നത് `TimeoutException` 6 സെക്കൻഡിനുള്ളിലാണ്; അതിന്റെ ട്രേസ് സ്ഥിരീകരിക്കപ്പെടാതെ തുടരും. | ലെഗസി സെർവറുകൾ "നിർവഹണം നിർവചിക്കുന്ന പിശകുകൾ നൽകുന്നു (സാധാരണയായി `-32601` അല്ലെങ്കിൽ `-32602`) ഒന്നും നൽകാതെയും" ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). 6-സെക്കൻഡ് പരിധി *പ്രായോഗികതയാണ്*. |
| 5. പ്രാമാണീകരണം ഒരു കാലഘട്ടവും തിരഞ്ഞെടുക്കുന്നില്ല | HTTP-യിൽ, പ്രോബിലെ 401, 403 എന്നിവ എറിയുന്നത് `HttpRequestException`ആണ്; പുറത്തേക്ക് പോകുന്നത് `server/discover` മാത്രം. ശൂന്യമായ 400, 2025-11-25-ലേക്ക് ഫാൾബാക്ക് ചെയ്യുന്നു; പിൻ ചെയ്ത ക്ലയന്റ് അത് നിരസിക്കുന്നു. stdio-യിൽ, SDK ഒരു `-32010` പ്രോബിന് മറുപടിയായി അയയ്ക്കുന്നത് `initialize`. `LabPolicy.ConnectAsync` ആണ്; അത് വയറിലെത്തുന്നതിന് മുമ്പ് `initialize` നെ തടയുന്നു, എന്നിട്ടും ഒരു `-32601` പിയറിനെ ഫാൾബാക്ക് ചെയ്യാൻ അനുവദിക്കുന്നു. | രണ്ട് കാലഘട്ടങ്ങളെയും പിന്തുണയ്ക്കുന്ന ക്ലയന്റിന് **കഴിയും** ആദ്യം ഒരു ആധുനിക അഭ്യർത്ഥന പരീക്ഷിക്കാൻ; തുടർന്ന് `400 Bad Request` അത് **വേണം** ബോഡി പരിശോധിക്കാൻ ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)). 401, 403 എന്നിവ വരുന്നത് [അംഗീകാരത്തിൽ നിന്നാണ്](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization), പതിപ്പ് നിർണ്ണയത്തിൽ നിന്നല്ല. ഫാൾബാക്ക് ചെയ്യാൻ വിസമ്മതിക്കുന്നത് `-32010` ആണ് *പ്രായോഗികത*: സ്പെസിഫിക്കേഷന്റെ അക്ഷരാർത്ഥത്തിൽ നിന്ന് ലാബ് ഉദ്ദേശ്യപൂർവ്വം വ്യതിചലിക്കുന്നതിന്റെ കാര്യം. |
| 6. പിന്തുണയില്ലാത്തത് പരാജയപ്പെട്ടതല്ല | പഴയ പിയറിനെതിരെ, `resources` പിന്തുണയില്ലാത്തതാണ്, കാരണം `ServerCapabilities.Resources` ആണ് `null`, കൂടാതെ `resources/list` ഒന്നും പുറത്തേക്ക് പോകുന്നില്ല. `get_alerts` പിന്തുണയില്ലാത്തതാണ്, കാരണം `tools/list` അതിൽ ഉൾപ്പെട്ടിട്ടില്ല; കൂടാതെ `tools/call` ഒന്നും പുറത്തേക്ക് പോകുന്നില്ല. ഒരു `get_forecast` ടോക്കണില്ലാത്ത കോൾ പരാജയപ്പെടുന്നത് `-32010`ആണ്; ക്ലയന്റ് 2026-07-28-ൽ തുടരുന്നു, ഒന്നുമില്ലാതെ `initialize`. | *പ്രായോഗികത.* പിന്തുണയില്ലാത്തത് മറ്റൊരു വഴി തിരഞ്ഞെടുക്കണമെന്നാണ് അർത്ഥം. പരാജയപ്പെട്ടത് അന്വേഷിക്കണമെന്നാണ് അർത്ഥം. |
| 7. ഔട്ട്പുട്ട് സ്കീമയിലെ നെഗറ്റീവ് കേസ് | ഉപയോഗിക്കുമ്പോൾ `--bad-output`, രണ്ട് പിയറുകളും നൽകുന്നത് `"temperature_c": "warm"` ആണ്; ഒന്നും `conditions`. `CallToolAsync` ഇരു കാലഘട്ടങ്ങളിലും പിശകില്ലാതെ ആ ഫലം നൽകുന്നു. `TryToolAsync` അതിനെ ഇതുമായി പരിശോധിക്കുന്നു `outputSchema` കൂടാതെ റിപ്പോർട്ട് ചെയ്യുന്നു `failed`. | സെർവറുകൾ **നിർബന്ധമായും** ഔട്ട്പുട്ട് സ്കീമയ്ക്ക് അനുസൃതമായ ഘടനാപരമായ ഫലങ്ങൾ നൽകണം; ക്ലയന്റുകൾ **വേണം** അവ സാധൂകരിക്കാൻ ([ടൂളുകൾ](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)). |

ഓരോ പരിശോധനയും ശരിയായ കാരണത്താൽ പരാജയപ്പെടുന്നു. ഇതിലെ അനുമതി പരിശോധന
`RefusePermissionDowngrade` യും സ്കീമ പരിശോധനയും പ്രവർത്തനരഹിതമാക്കിയപ്പോൾ, 5-ഉം 7-ഉം പരിശോധനകൾ
പരാജയപ്പെട്ടു; റൺ എക്സിറ്റ് കോഡ് 1 നൽകി അവസാനിച്ചു:

```text
FAIL 5 auth never selects an era: InvalidOperationException: 401: not classified as permission
FAIL 7 output schema negative case: InvalidOperationException: legacy_peer.py: Outcome { Status = ok, ... }
FAIL Migration lab self-test: 5 auth never selects an era, 7 output schema negative case
```

## SDK 2.4.1 ചെയ്യുന്നത്

ഈ പെരുമാറ്റങ്ങൾ മുകളിലെ റണ്ണുകളിൽ നിന്നും
[`McpClientImpl.cs` v2.4.1-ലുള്ളതിൽ നിന്നും](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs).
ഉണ്ടാകുന്നു. ഓരോന്നും സ്വയംപരിശോധന ഉറപ്പാക്കുന്നു; അതിനാൽ SDK-യിലെ മാറ്റം അവയെ മാറ്റിയാൽ
റൺ പരാജയപ്പെടും.

- **പ്രോബിലെ ഏത് JSON-RPC പിശകും ഫാൾബാക്ക് ചെയ്യുന്നു,** ഒഴികെ `-32020`, `-32021`,
  കൂടാതെ `-32022`
  ([L380-L392](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L380-L392)).
  അതിൽ ഉൾപ്പെടുന്നു `-32010`. SDK അനുമതി പിശകിനെ പ്രത്യേകമായി കണക്കാക്കുന്നില്ല,
  അതുകൊണ്ടാണ് ലാബ് പൊതിയുന്നത് `ConnectAsync`.
- **HTTP 400, 404 എന്നിവ ഫാൾബാക്ക് ചെയ്യുന്നു. മറ്റ് സ്റ്റാറ്റസുകൾ അങ്ങനെ ചെയ്യുന്നില്ല**
  ([L393-L408](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L393-L408)).
  401 അല്ലെങ്കിൽ 403 ആയി പുറത്തുവരുന്നത് `HttpRequestException`ആണ്; അതിനാൽ HTTP-യിൽ SDK
  അനുമതി പിശകിനെ ഒരു കാലഘട്ടമായി വായിക്കുന്നത് ഇതിനകം നിരസിക്കുന്നു.
- **പ്രോബ് ടൈംഔട്ട് ഫാൾബാക്ക് ചെയ്യുന്നു**
  ([L409-L414](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L409-L414)).
  പ്രോബിനായി ക്ലയന്റും അയയ്ക്കുന്നു `notifications/cancelled` .
- **പിൻ ചെയ്ത ക്ലയന്റും പ്രോബ് ചെയ്യുന്നു,** തുടർന്ന് എറിയുന്നു `McpException` മുമ്പ്
  `initialize`
  ([L437-L449](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L437-L449)).
  പ്രോബ് നിരസിക്കപ്പെട്ടിരിക്കുമ്പോഴും, സെർവർ "initialize കൈമാറ്റം ആവശ്യപ്പെടുന്നതായി തോന്നുന്നു" എന്നാണ് സന്ദേശം പറയുന്നത്
  . `-32010`കണ്ടെത്താൻ ട്രേസ് വായിക്കുക
  യഥാർത്ഥ കാരണം.
- **ശൂന്യമായ ഡിസ്കവർ ഫലം ഫാൾബാക്ക് സൂചനയല്ല.** `{}` എറിയുന്നു
  `JsonException` ആവശ്യമായതിനാൽ `DiscoverResult` അംഗങ്ങൾ ഇല്ല. പാഠത്തിലെ
  stdio പട്ടിക, "ഒരു `DiscoverResult`അല്ലാത്ത ഫലം" എന്നതിനെ
  ലെഗസിയായി കണക്കാക്കുന്നു; Python ലാബ് ഫാൾബാക്ക് ചെയ്യുന്നു. C# ക്ലയന്റ് പിശക് വ്യക്തമായി കാണിക്കുന്നു.
- **ക്ലയന്റ് സാധൂകരിക്കുന്നില്ല `structuredContent`.** `CallToolAsync`
  ലംഘിക്കുന്ന ഉള്ളടക്കം തിരികെ നൽകുന്നു `outputSchema` പിശകില്ലാതെ. ഇത് സാധൂകരിക്കുക
  സ്വയം, `TryToolAsync` ചെയ്യുന്നതുപോലെ.
- **JSON അല്ലാത്ത വരികൾ stdio റീഡർ ഒഴിവാക്കുന്നു**
  ([`StreamClientSessionTransport.cs` L166](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/StreamClientSessionTransport.cs#L166)).
  അസംബന്ധ ഡാറ്റ എഴുതുന്ന ഒരു പിയർ പ്രതികരിക്കാത്ത പിയറിനെപ്പോലെ തന്നെയാണ് കാണപ്പെടുന്നത്, കൂടാതെ റെക്കോർഡറിന്
  ആ വരികൾ കാണാനാകില്ല, കാരണം അത് പാർസറിന് മുകളിലാണ് പ്രവർത്തിക്കുന്നത്.

`SchemaCheck` ഇൽ `LabPolicy.cs` ലാബിന്റെ സ്കീമകൾ ഉപയോഗിക്കുന്ന കീവേഡുകൾ മാത്രമാണ് ഉൾപ്പെടുത്തിയിരിക്കുന്നത്:
`type`, `enum`, `required`, `properties`, `items`, കൂടാതെ `false` സ്കീമയും.
പ്രൊഡക്ഷനിൽ, പൂർണ്ണമായ JSON Schema 2020-12 സാധൂകരണം ഉപയോഗിക്കുക.

## പരിശോധിച്ചിട്ടില്ലാത്തത്

ഈ സാഹചര്യങ്ങൾ പരീക്ഷിച്ചിട്ടില്ല; അതിനാൽ ഇതിൽ കൂടുതലായി ഈ README അവയെക്കുറിച്ച് അവകാശപ്പെടുന്നില്ല, പകരം
SDK സോഴ്‌സ് പറയുന്നതാണ്:

- **`-32022` പരസ്പരം പൊരുത്തപ്പെടുന്ന പതിപ്പോടെയോ, പൊരുത്തപ്പെടുന്ന പതിപ്പൊന്നുമില്ലാതെയോ.** ഫ്രീസ് ചെയ്ത
  പിയറുകൾ ഒരു ആധുനിക പതിപ്പിനെ മാത്രമേ പിന്തുണയ്ക്കുന്നുള്ളൂ; അതിനാൽ SDK-യുടെ
  വീണ്ടും ശ്രമിക്കുന്ന പാത പ്രവർത്തനക്ഷമമാക്കാൻ അവയ്ക്ക് കഴിയില്ല
  ([L335-L365](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L335-L365)).
- **`-32020` കൂടാതെ `-32021` പ്രോബിൽ.** ഫ്രീസ് ചെയ്ത പിയറുകളൊന്നും ഇവ അയയ്ക്കുന്നില്ല. സോഴ്‌സ്
  ഫാൾബാക്ക് ഇല്ലാതെ ഇവ രണ്ടും വീണ്ടും എറിയുന്നു
  ([L366-L379](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L366-L379)).
- **HTTP 404, 405, 5xx, റീഡയറക്ടുകൾ, HTTP സമയപരിധി കഴിഞ്ഞ പിശകുകൾ.** `http_peer.py` മാത്രം
  400, 401, 403 എന്നിവയ്ക്ക് മറുപടി നൽകുന്നു.
- **Linux, macOS.** സ്വയംപരിശോധന Windows-ൽ മാത്രമാണ് വിജയിച്ചത്. CI ഇത് പ്രവർത്തിപ്പിക്കുന്നത്
  `ubuntu-24.04`ലാണ്; ഈ പ്രോജക്റ്റിൽ ഇതുവരെ ഇത് നിരീക്ഷിച്ചിട്ടില്ല.
- **തണുത്ത തുടക്കങ്ങൾ.** മറുപടി നൽകുന്ന പിയറുകൾക്ക് 10 സെക്കൻഡ്
  `DiscoverProbeTimeout`നൽകുന്നു; ഇത് [C# കാർഡ്](../../cards/csharp.md) സൂചിപ്പിക്കുന്നതുപോലെ.
  ലോഡ് ഉള്ള ബിൽഡ് ഏജന്റിൽ സ്വയംപരിശോധന ഇതുവരെ അളന്നിട്ടില്ല.
- **OAuth, `subscriptions/listen`.** ഇവയിൽ ഒന്നും ലാബ് പരിശോധിക്കുന്നില്ല.

തിരികെ പോകുക [പാഠത്തിന്റെ അവലോകനത്തിലേക്ക്](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**അറിയിപ്പ്**:
ഈ രേഖ AI പരിഭാഷാ സേവനം [Co-op Translator](https://github.com/Azure/co-op-translator) ഉപയോഗിച്ച് പരിഭാഷപ്പെടുത്തിയതാണ്. ഞങ്ങൾ കൃത്യതയ്ക്കായി ശ്രമിക്കുന്നുവെങ്കിലും, ഓട്ടോമേറ്റഡ് പരിഭാഷകളിൽ പിഴവുകൾ അല്ലെങ്കിൽ തെറ്റായ വിവരങ്ങൾ ഉണ്ടാകാൻ സാധ്യതയുണ്ട്. അതിന്റെ സ്വാഭാവിക ഭാഷയിലുള്ള അസൽ രേഖയാണ് പ്രാമാണികമായ ഉറവിടമായി പരിഗണിക്കേണ്ടത്. നിർണായകമായ വിവരങ്ങൾക്ക്, പ്രൊഫഷണൽ മനുഷ്യ പരിഭാഷ ശുപാർശ ചെയ്യുന്നു. ഈ പരിഭാഷ ഉപയോഗിച്ച് ഉണ്ടാകുന്ന തെറ്റിദ്ധാരണകൾ അല്ലെങ്കിൽ തെറ്റായ വ്യാഖ്യാനങ്ങൾക്കായി ഞങ്ങൾ ഉത്തരവാദികളല്ല.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->