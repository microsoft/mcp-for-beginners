# C# kadi ya uhamishaji

> Somo hili linalenga [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Tumia kadi hii kuhamisha C# peer wa MCP kutoka toleo la 2025-11-25 hadi
2026-07-28 kwa kutumia C rasmi# SDK 2.4.1. Inashughulikia kiraka cha 2.4.0 hadi 2.4.1
HTTP isiyo na hali, wateja wanaoanza kwa ugunduzi, API zilizopitwa na wakati, na mahali palipo
na kiendelezi cha Tasks.

## Chagua maktaba

- **SDK rasmi.** Tumia C# SDK 2.4.1 kwenye .NET SDK 10.0.404 (mazingira ya runtime 10.0.15),
  inayolenga `net10.0`. C# iko katika Tier 1 kwenye
  [orodha ya SDK](https://modelcontextprotocol.io/docs/sdk).
  - `ModelContextProtocol` 2.4.1: upangishaji, uwekaji wa utegemezi, na stdio.
  - `ModelContextProtocol.AspNetCore` 2.4.1: seva za Streamable HTTP
    (`WithHttpTransport` na `MapMcp`).
  - `ModelContextProtocol.Core` 2.4.1 inapatikana kupitia vifurushi vyote viwili.
- **Kifurushi kimoja, matoleo yote mawili.** Tofauti na Java, hakuna kifurushi tofauti cha "kisasa"
  kifurushi. Unachagua toleo kwa kutumia `ProtocolVersion` kwenye seva na
  chaguo za mteja.

## Kutoka 2.4.0 hadi 2.4.1

[Toleo la 2.4.1](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.1)
ilitolewa tarehe 2026-12-04. Ni kiraka cha usanifishaji wa mfululizo, si mabadiliko ya itifaki. Mwonekano wa
[ulinganisho](https://github.com/modelcontextprotocol/csharp-sdk/compare/v2.4.0...v2.4.1)
hauathiri msimbo wa ugunduzi au mazungumzo ya mteja. Mabadiliko hayo matatu ni:

- **Maudhui yenye maelezo
  ([#2039](https://github.com/modelcontextprotocol/csharp-sdk/pull/2039)).**
  Katika 2.4.0, maudhui yenye `annotations` na viungo vya rasilimali vyenye `icons`
  vilishindwa kusanifishwa. Mteja alipokea ujumbe `-32603` "Hitilafu imetokea." Toleo la 2.4.1
  linarekebisha hilo.
- **Sifa zenye thamani batili
  ([#2067](https://github.com/modelcontextprotocol/csharp-sdk/pull/2067)).**
  Chaguo-msingi za kisanishi sasa huandika `null` sifa zilizofafanuliwa na mtumiaji,
  katika `structuredContent` na katika hoja za zana ambazo wateja hutuma. Aina
  za itifaki bado huacha washiriki wenye thamani batili. Sasa seva ya Tasks huandika kila wakati `ttlMs`
  (`null` humaanisha hakuna kikomo), na mteja wa Tasks wa 2.4.0 hawezi kusoma
  `"ttlMs": null`. Sasisha kwanza wateja wa Tasks, au weka kikomo cha juu cha hifadhi
  `DefaultTimeToLive`.
- **Midia ya Sampling
  ([#2034](https://github.com/modelcontextprotocol/csharp-sdk/pull/2034)).**
  Data ya picha na sauti ya Sampling haisimbwi tena kwa base64 mara mbili.

Hakuna kati ya mabadiliko haya yanayoathiri miito inayoonyeshwa na mifano ya somo. Kila sampuli ya C# sampuli
iliyoundwa kwa kutumia `0 Warning(s)` na `0 Error(s)` na ilifaulu majaribio yake kwenye matoleo yote mawili. Ukaguzi wa mkataba katika
huthibitisha marekebisho hayo mawili.
[`SdkContractSmoke.cs`](../../../../../03-GettingStarted/tests/dotnet/SdkContractSmoke.cs) marekebisho
Kwenye 2.4.0, hushindwa kwa sababu inayofaa:

```text
FAIL contract nullable structured output: ...$.note: required property missing in {"id":"a1"}
FAIL contract annotated content: McpProtocolException: Request failed (remote): An error occurred.
```

## Seva: HTTP isiyo na hali ndiyo chaguo-msingi

`HttpServerTransportOptions.SessionMode` chaguo-msingi ni
`HttpServerSessionMode.Stateless` tangu 2026-07-28 (SEP-2567). `Stateless` ni
sifa rahisi inayotumika juu ya `SessionMode`: `Stateless = true` huchagua
`HttpServerSessionMode.Stateless`. Mifano ya somo huiweka wazi ili
nia ionekane:

```csharp
builder.Services.AddMcpServer(o => o.ProtocolVersion = "2026-07-28")
    .WithHttpTransport(o => o.Stateless = true)
    .WithTools<BasketTools>();
// ...
app.MapMcp("/mcp");
```

| `SessionMode` | maombi ya 2026-07-28 | `initialize` wateja |
| --- | --- | --- |
| `Stateless` (chaguo-msingi) | Huhudumiwa kwa kila ombi. Hakuna `Mcp-Session-Id`; GET, DELETE, na `/sse` hazitumiki. | Hakuna kipindi; kila ombi hujisimamia. |
| `Stateful` | Hukataliwa kwa kutumia `-32022`, kwa hivyo mteja anayetumia njia mbili hushusha toleo. | Pata kipindi. |
| `StatefulForInitializeClients` | Huhudumiwa kwa kila ombi kwenye sehemu ileile ya mwisho. | Pata kipindi. Tumia hili kuhamisha wateja hatua kwa hatua. |

Hali isiyo na hali haiwezi kutuma maombi kutoka seva kwenda kwa mteja. Tumia maombi ya
mizunguko mingi (`input_required`) badala yake; tazama
[somo la 18](../../18-multi-round-trip/README.md). Chaguo zinazokuwa na
maana tu katika vipindi, kama vile `IdleTimeout`, `MaxIdleSessionCount`, na
`EventStreamStore`, zimepitwa na wakati chini ya `MCP9006`.

`McpServerOptions.ProtocolVersion` huamua kile ambacho seva inakubali:

- `null`: matoleo yote matano. `initialize` wateja hupata toleo waliloomba
  au `2025-11-25`. Wateja wa ugunduzi hupata `2026-07-28`.
- `"2026-07-28"`: seva hukataa `initialize`.
- Toleo la awali: seva hukataa metadata ya kila ombi ya 2026-07-28.

## Mteja: ugunduzi kwanza, kisha kushusha toleo

`McpClientOptions.ProtocolVersion` hudhibiti mazungumzo ya toleo:

- **`null` (chaguo-msingi).** Mteja hupendelea 2026-07-28 na hujaribu kwa
  `server/discover`. Ikiwa jaribio hilo litaleta hitilafu au muda wake utaisha, hurudi kwenye
  `initialize` mawasiliano ya awali na kushusha toleo hadi linalotolewa na seva.
- **`"2026-07-28"`.** Hili ndilo toleo lililoombwa na pia toleo la chini kabisa.
  Mteja hashushi toleo kamwe; badala yake hutupa `McpException` . Kila
  ombi hubeba `io.modelcontextprotocol/protocolVersion` katika `_meta`.
- **Toleo la awali, kama vile `"2025-11-25"`.** Mteja huruka jaribio
  na kutumia `initialize`.

Jaribio husubiri `DiscoverProbeTimeout`, sekunde 5 kwa chaguo-msingi. Mchakato wa stdio unaoanza kwa baridi
kama vile `dotnet` kupakia DLL kwenye wakala wa ujenzi mwenye shughuli nyingi, huenda ukakosa
hilo. Kisha mteja aliyobana toleo hutupa "Seva haitumii toleo la itifaki lililoombwa
'2026-07-28'", na mteja ambaye hajabana toleo hushusha toleo kimyakimya hadi
`initialize`. Ongeza muda wa kusubiri kwa peer zinazoanza kwa baridi:

```csharp
await using var client = await McpClient.CreateAsync(transport, new()
{
    ProtocolVersion = "2026-07-28",
    DiscoverProbeTimeout = TimeSpan.FromSeconds(30),
});
```

Hili lilitokea wakati wa kuthibitisha 2.4.1. Wakati makundi kadhaa ya majaribio yalipokuwa yakiendeshwa kwa wakati mmoja,
majaribio ya mteja wa SDK ya stdio katika masomo ya 17 na 18 yalishindwa kwa hitilafu hiyo. Yakimbizwe
peke yake, makundi yote mawili yalifaulu mara mbili.

## API zilizopitwa na wakati hutoa maonyo wakati wa ukusanyaji

Roots, Sampling, na Logging hutumia `MCP9005`moja ya uchunguzi. Kila ujumbe husema
"Kipengele cha *hiki* kimepitwa na wakati tangu toleo la specification 2026-07-28
na huenda kikaondolewa katika toleo lijalo. Tazama SEP-2577 kwa maelezo zaidi."
Washiriki walioathiriwa:

- Roots: `McpClientHandlers.RootsHandler` na `McpServer.RequestRootsAsync`.
- Sampling: `McpClientHandlers.SamplingHandler`, zote mbili `McpServer.SampleAsync`
  overload, `McpServer.AsSamplingChatClient`na
  `McpServerOptions.MaxSamplingOutputTokens`.
- Logging: `McpServer.AsClientLoggerProvider`.

Chukulia kila onyo kama kazi ya kuhamia njia nyingine. Hamishia maombi ya seva kwenda kwa mteja kwenye
maombi ya mizunguko mingi badala ya kuficha onyo. Iwapo ni lazima
uendelee na mwito kwa peer za zamani, ficha `MCP9005` karibu na mwito huo pekee. API nyingine
zilizopitwa na wakati za kutafuta: `MCP9004` (SSE ya zamani), `MCP9006` (za vipindi pekee
chaguo za HTTP), na `MCP9007` (`AuthorizationRedirectDelegate`; tumia
`AuthorizationCallbackHandler`). Tazama
[orodha ya uchunguzi](https://github.com/modelcontextprotocol/csharp-sdk/blob/main/docs/list-of-diagnostics.md#obsolete-apis).
Sampuli za C# katika hazina hii hujengwa bila maonyo, kwa hiyo hakuna inayotumia
API hizi.

## Tasks ni kifurushi tofauti

Kiendelezi cha Tasks hutolewa kama
[`ModelContextProtocol.Extensions.Tasks` 2.4.1](https://www.nuget.org/packages/ModelContextProtocol.Extensions.Tasks/2.4.1).
Kifurushi chake hutegemea hasa `ModelContextProtocol [2.4.1]`, kwa hiyo sasisha vyote viwili
pamoja. Hakijawekewa alama ya majaribio.

- Seva: `WithTasks(store)` hutangaza `io.modelcontextprotocol/tasks` na
  hutoa huduma kwa `tasks/get`, `tasks/update`, na `tasks/cancel`.
- Mteja: `CallToolAsTaskAsync`, `GetTaskAsync`, `CancelTaskAsync`, na
  `CallToolWithPollingAsync`.

Mapengo mawili unayopaswa kuziba mwenyewe:

- `InMemoryMcpTaskStore` haihusishi kazi na mpigaji wake.
- Kidhibiti cha `tasks/cancel` huikubali ombi hata wakati hifadhi
  inapolikataa. Ili kukataa kughairi, hifadhi lazima itupe hitilafu.

Sampuli ya [C# ya Tasks](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/README.md)
huonyesha kujijumuisha kwa hiari, upigaji kura wa hali, kughairi, na hifadhi inayohusisha kila kazi na mpigaji wake.

## Iendeshe

Tumia .NET SDK 10.0.404 na Python 3.13.17. Majaribio ya Python hutumia maktaba ya
kawaida pekee. Kila kizuizi cha msimbo huanza kutoka kwenye mzizi wa hazina.

Kiini kisicho na hali
([somo la 17](../../17-stateless-core/solution/dotnet/README.md)):

```powershell
cd 03-GettingStarted\17-stateless-core\solution\dotnet
dotnet restore
dotnet build --no-restore
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\Stateless.dll
python -W error ..\..\test_transcript.py -- dotnet bin\Debug\net10.0\Stateless.dll
```

Mizunguko mingi
([somo la 18](../../18-multi-round-trip/solution/dotnet/README.md)):

```powershell
cd 03-GettingStarted\18-multi-round-trip\solution\dotnet
dotnet restore
dotnet build --no-restore
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\MultiRoundTrip.dll
```

Majaribio ya moshi ya Module 03 na ukaguzi wa mkataba wa SDK: jenga miradi saba iliyoorodheshwa
katika [mwongozo wa majaribio wa .NET](../../tests/dotnet/README.md), kisha endesha:

```powershell
dotnet run --project 03-GettingStarted/tests/dotnet/SmokeTests.csproj
```

Tasks:

```powershell
cd 05-AdvancedTopics\mcp-tasks\solution\csharp
dotnet run -- --self-test
```

Tarajia matokeo haya kwenye 2.4.1:

- **Hujengwa:** `0 Warning(s)` na `0 Error(s)` kwa kila mradi.
- **Jaribio la itifaki la Somo la 17:** `Ran 5 tests` na `OK`.
- **jaribio la nakala ya mazungumzo la Somo la 17:** `Ran 1 test` na `OK`. Jaribio hucheza upya hatua zote
  tisa za nakala ya mawasiliano ya pamoja, kuanzia
  `first-request-without-discovery` hadi `missing-envelope`.
- **Jaribio la itifaki la Somo la 18:** `Ran 5 tests` na `OK`.
- **Majaribio ya moshi:** mistari mitatu `PASS contract` ya (ubainishaji wa itifaki, matokeo yaliyopangwa yenye thamani batili
  na maudhui yenye maelezo), kisha
  `PASS Module 03: calculator units and five MCP servers, protocol 2026-07-28.`
- **Tasks:** ukaguzi mitano `PASS` , kisha
  `PASS Tasks self-test: 5 checks, protocol 2026-07-28, ModelContextProtocol.Extensions.Tasks 2.4.1.`

Ukaguzi huu hushughulikia ugunduzi, bahasha ya kila ombi na hitilafu za toleo,
vidokezo vya akiba, vidhibiti vinavyohusishwa na mpigaji, maombi ya mizunguko mingi, na kiendelezi cha Tasks.
Hauhusu `subscriptions/listen` au uidhinishaji.

## Endesha jaribio la peer ya zamani

Jaribio la [C# la kujipima kuhusu uhamishaji](../solution/csharp/README.md) huendesha peer za Python zilizogandishwa katika
kwa kutumia SDK [`solution/python`](../solution/python/README.md) 2.4.1. Hurekodi mawasiliano na kuthibitisha toleo lililotumika. Unahitaji Python
3.10 au toleo la baadaye kwenye
kompyuta yako. `PATH`.

```powershell
cd 03-GettingStarted\20-migrate-legacy-peer\solution\csharp
dotnet restore
dotnet build --no-restore
dotnet run --no-build
```

Tarajia ukaguzi saba `PASS` , kisha
`PASS Migration lab self-test: 7 checks in ...s, protocol 2026-07-28, ModelContextProtocol 2.4.1.`

Jaribio hili huthibitisha tabia ya mteja iliyoelezwa hapo juu, na huonyesha maelezo ambayo kadi hii haikueleza kwingineko:
maelezo zaidi:

- **Kila hitilafu ya JSON-RPC wakati wa jaribio husababisha kushusha toleo,** ikiwemo `-32601`,
  `-32602`, `-32000`, na hitilafu ya ruhusa `-32010`. Kupitia stdio,
  mteja ambaye hajabana toleo hutuma `initialize` baada ya `-32010`. Kifungashio cha maabara
  `ConnectAsync` huzuia hilo `initialize` kabla halijafika kwenye mawasiliano.
- **HTTP 401 na 403 hazisababishi kushusha toleo.** Huonyeshwa kama hitilafu
  `HttpRequestException`, na ni `server/discover` pekee inayotumwa. HTTP 400 tupu husababisha kushusha toleo.
  Jaribio likiisha muda, hutuma
- **kisha `notifications/cancelled`,** Mteja aliyebana toleo bado hufanya jaribio `initialize`.
- **kisha hutupa hitilafu,** kabla ya `McpException` . Baada ya
  `initialize`, ujumbe bado husema seva "inaonekana `-32010`kuhitaji mawasiliano ya awali ya initialize", kwa hiyo soma ufuatiliaji ili kujua chanzo halisi.
  Tokeo tupu la
- **ugunduzi hutupa hitilafu `{}` badala ya kushusha toleo `JsonException`** kurudi nyuma.
  Mteja hauthibitishi
- **dhidi ya `structuredContent` . Thibitisha hilo mwenyewe. `outputSchema`.**
  Thibitisha hilo mwenyewe.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->