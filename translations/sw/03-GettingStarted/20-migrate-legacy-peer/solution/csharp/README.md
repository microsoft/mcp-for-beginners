# Hamisha peer ya Novemba yenye# SDK

> Somo hili linalenga [vipimo vya MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Endesha peers zilezile za MCP zilizogandishwa za zamani na mpya kama
[suluhisho la Python](../python/README.md) kwa kutumia SDK rasmi ya C# SDK,
`ModelContextProtocol` 2.4.1, na uthibitishe kupitia waya ni toleo gani lililotumika. Soma
muhtasari wa [somo](../../README.md) na [kadi ya# C](../../cards/csharp.md)
kwanza.

Jaribio la kujipima linajibu maswali hayohayo kwa C# ambayo majaribio ya Python yanajibu
kwa Python:

- Je, mteja anaweza kufikia 2026-07-28 bila `initialize` salamu ya kuanzisha muunganisho?
- Je, anarudi kwenye 2025-11-25 tu unapomruhusu?
- Je, kushushwa kwa toleo kimyakimya kunaripotiwa kwa hitilafu wazi?
- Je, “haitumiki” na “imeshindwa” vinatofautishwa?

## Mahitaji ya awali

- **.NET SDK 10.0.404.** Mradi unalenga `net10.0`.
- **Python 3.10 au toleo jipya zaidi** kwenye mfumo wako wa `PATH` uendeshaji `python`. CI hutumia 3.13.17. Peers
  hutumia maktaba ya kawaida ya Python pekee, kwa hiyo hakuna cha kusakinisha
  kwa kutumia pip. Ili kutumia mkalimani mwingine, weka `PYTHON` kigezo cha mazingira,
  kwa mfano `$env:PYTHON = "py"`.

Kifurushi pekee cha NuGet ni `ModelContextProtocol` 2.4.1. Baada ya hapo, `dotnet restore`,
jaribio la kujipima halihitaji mtandao: kila peer huendeshwa kwenye mashine yako, na peer ya HTTP
husikiliza kwenye `127.0.0.1`.

## Vilivyomo kwenye folda hii

| Faili | Jukumu |
| --- | --- |
| `MigrationLab.csproj` | Programu ya console. Huchukulia maonyo kama hitilafu. |
| `Program.cs` | Sehemu ya kuingilia. Huendesha jaribio la kujipima. `--trace-dir <folder>` pia huandika ufuatiliaji mmoja wa JSON Lines kwa kila hali. |
| `SelfTest.cs` | Ukaguzi saba. Huchapisha `PASS` au `FAIL` kwa kila mmoja na kutoka kwa msimbo 1 ikiwa ukaguzi wowote utashindwa. |
| `LabPolicy.cs` | Kanuni za maabara juu ya SDK: `ProveRevision`, kinga ya ufuatiliaji, `RequireModern` na `RefusePermissionDowngrade`, `ConnectAsync`, `TryToolAsync`, `TryResourcesAsync`kikagua kidogo. `outputSchema` Virekodi na vizindua peer. |
| `Wire.cs` | Virekodi na vizindua peer. |

Peers hazinakiliwi. Jaribio la kujipima huwasha peers zilizogandishwa kwenye
[`../python`](../python/README.md) pamoja na `python`, kwa hiyo kila lugha huwasiliana na
baiti zilezile:

| Peer | Inatumika kama |
| --- | --- |
| `auth_error_peer.py` | Peer ya kisasa: seva madhubuti ya 2026-07-28. Ikiwa na `WEATHER_TOKEN=let-me-in`, `get_forecast` hufanya kazi. Bila hiyo, mwito hushindwa kwa `-32010`. `--guard-discover` hupinga uchunguzi pia. |
| `legacy_peer.py` | Seva iliyogandishwa ya 2025-11-25. `--discover-error` huchagua jinsi ya kujibu `server/discover`. |
| `broken_peer.py` | Peer iliyokufa ambayo haijibu kamwe (`--mode silent`) au kuandika isiyo ya JSON (`--mode garbage`). |
| `http_peer.py` | Seva iliyogandishwa ya Streamable HTTP ya 2025-11-25 inayojibu `server/discover` kwa 400, 401, au 403. |

## Endesha

Kutoka kwenye mzizi wa hazina:

```powershell
cd 03-GettingStarted\20-migrate-legacy-peer\solution\csharp
dotnet restore
dotnet build --no-restore
dotnet run --no-build
```

Matokeo yanayotarajiwa. Mstari wa kwanza unaonyesha njia kamili kwenye mashine yako, na
nyakati hutofautiana:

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

Uendeshaji huchukua takriban sekunde 10, hasa kuwasha michakato ya Python. Kila muda wa kusubiri
una kikomo: peers zisizojibu kimyakimya hupata muda wa uchunguzi wa sekunde 0.5, peers zilizokufa hushindwa
ndani ya sekunde 6, na kila hali ina kikomo cha sekunde 30.

Ili kuhifadhi ufuatiliaji wa waya, toa folda:

```powershell
dotnet run --no-build -- --trace-dir traces
```

Kila faili ina kipengee kimoja cha JSON kwa kila ujumbe, chenye `seq`, `dir`
(`client->server` au `server->client`), hali ya HTTP kwa hali za HTTP,
na JSON-RPC `message`. Ufuatiliaji wa C# hauwekwa kwenye hazina, kwa sababu kila uendeshaji
hukagua mambo yaleyale. Futa folda ukimaliza.

## Jinsi waya unavyorekodiwa

SDK haikuandikii kumbukumbu za waya, kwa hiyo maabara huyarekodi chini ya mteja:

- **stdio.** `RecordingClientTransport` hufunga `StdioClientTransport`. Hurekodi
  kila `JsonRpcMessage` ujumbe ambao mteja hutuma na kila ujumbe ambao SDK
  husoma.
- **HTTP.** `RecordingHandler`, `DelegatingHandler` kwenye `HttpClient` ambayo
  `HttpClientTransport` hutumia, hurekodi mwili wa kila ombi na hali ya
  jibu na mwili wake.

`ProveRevision` kisha huamua enzi kwa kutumia ujumbe huo pekee. Jibu lenye mafanikio la
`initialize` huthibitisha urithi. Jibu lenye mafanikio la `server/discover`, likifuatiwa tu na
maombi yenye `io.modelcontextprotocol/protocolVersion` katika `_meta`,
huthibitisha kuwa ni la kisasa. Mengine yote hayajathibitishwa.

Ufuatiliaji wa kisasa, uliofupishwa. Hakuna `initialize` inayotumwa, na kila ombi
hubeba toleo:

```text
client->server {"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":1}
server->client {"result":{"resultType":"complete","supportedVersions":["2026-07-28"],"capabilities":{"tools":{}},...},"id":1}
client->server {"method":"tools/list","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":2}
client->server {"method":"tools/call","params":{"name":"get_forecast",...,"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":3}
server->client {"result":{"resultType":"complete",...,"structuredContent":{"city":"Seattle","temperature_c":21.5,"conditions":"sunny"},"isError":false},"id":3}
```

Ufuatiliaji wa kurudi kwenye toleo la zamani dhidi ya `legacy_peer.py --discover-error method-not-found`:

```text
client->server {"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":1}
server->client {"error":{"code":-32601,"message":"Method not found"},"id":1}
client->server {"method":"initialize","params":{"protocolVersion":"2025-11-25","capabilities":{},"clientInfo":{...}},"id":2}
server->client {"result":{"protocolVersion":"2025-11-25","capabilities":{"tools":{}},"serverInfo":{"name":"legacy-weather","version":"1.4.0"}},"id":2}
```

## Kila ukaguzi unathibitisha nini

Kanuni zilizo kwenye **herufi nzito** zimenukuliwa kutoka kwenye vipimo. Mistari iliyoainishwa kama *vitendo* ni chaguo za kiuhandisi za
maabara hii, si mahitaji ya vipimo.

| Ukaguzi | Unachothibitisha | Kanuni |
| --- | --- | --- |
| 1. Peer ya kisasa, bila `initialize` | Ikiwa `ProtocolVersion` imeachwa `null`, mteja hujadiliana kuhusu 2026-07-28 na `auth_error_peer.py`. Waya una `server/discover`, `tools/list`, `tools/call`halisi. Kila ombi hubeba toleo ndani ya `_meta`. `structuredContent` inalingana na `outputSchema`, na `RequireModern` hufaulu. | Mteja anayeunga mkono enzi zote mbili **ANAPASWA** kuchunguza kwa kutumia `server/discover` kabla ya ombi jingine lolote ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| 2. Peer ya zamani hurudi kwenye toleo la zamani | `-32601`, `-32602`, na `-32000` kwenye uchunguzi kila moja husababisha `initialize`. `NegotiatedProtocolVersion` bado hufanya kazi, `2025-11-25`, `get_forecast` huashiria kuwa ni ya zamani, na `ProveRevision` hutupa `RequireModern` . Matokeo tupu ya `SilentDowngradeException`ugunduzi hutupa `{}` na haitumi `JsonException` yoyote `initialize`. | Kurudi kwenye toleo la zamani **LAZIMA KUSIFUNGAMANISHWE** na msimbo mahususi mmoja wa hitilafu ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| 3. Mteja aliyobandikwa toleo hukataa kushushwa kwa toleo | Ikiwa `ProtocolVersion = "2026-07-28"`, mteja hutupa `McpException` (“haitumii toleo la itifaki lililoombwa '2026-07-28'”) baada ya uchunguzi na kabla ya `initialize`. Waya una `server/discover`pekee, na ushahidi haujathibitishwa. | Mteja wa kisasa pekee **ANAPASWA** kuchunguza kwanza ili ashindwe kwa namna inayotabirika na “kumwonyesha mtumiaji hitilafu inayoweza kuchukuliwa hatua” ([toleo](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). |
| 4. Peers zisizojibu na zilizokufa zina mipaka ya muda | Peer inayopuuza uchunguzi hupata `notifications/cancelled` baada ya muda wa `DiscoverProbeTimeout`sekunde 0.5, kisha `initialize`, na huishia kwenye 2025-11-25. Ikiwa toleo limebandikwa, peer hiyohiyo hushindwa kwa `McpException`. Peer iliyokufa, iwe kimya au inaandika takataka, hushindwa kwa `TimeoutException` ndani ya sekunde 6, na ufuatiliaji wake hubaki bila kuthibitishwa. | Seva za zamani hujibu kwa “hitilafu zinazobainishwa na utekelezaji, (kwa kawaida `-32601` au `-32602`) au hazijibu kabisa” ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). Kikomo cha sekunde 6 ni *utaratibu wa kiutendaji*. |
| 5. Uthibitishaji hauchagui enzi | Kwa HTTP, 401 na 403 kwenye uchunguzi hutupa `HttpRequestException`, na `server/discover` pekee hutumwa. 400 tupu hurudi kwenye 2025-11-25, na mteja aliyobandikwa toleo hukataa. Kwa stdio, SDK hujibu `-32010` uchunguzi kwa kutuma `initialize`. `LabPolicy.ConnectAsync` huzuia ujumbe huo `initialize` kabla haujafika kwenye waya, na bado huruhusu peer ya `-32601` zamani kurudi kwenye toleo la zamani. | Mteja wa enzi mbili **ANAWEZA** kujaribu ombi la kisasa kwanza, na ikitokea `400 Bad Request` hilo **ANAPASWA** kukagua mwili ([wa Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)). 401 na 403 hutokana na [uidhinishaji](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization), si toleo. Kukataa kurudi kwenye toleo la zamani baada ya `-32010` ni *utaratibu wa kiutendaji*: kuondoka kwa makusudi kwa maabara hii kutoka kwenye maana halisi ya vipimo. |
| 6. “Haitumiki” si “imeshindwa” | Dhidi ya peer ya zamani, `resources` haitumiki kwa sababu `ServerCapabilities.Resources` ni `null`, na hakuna `resources/list` inayotumwa. `get_alerts` haitumiki kwa sababu `tools/list` haijumuishi hicho, na hakuna `tools/call` kinachotumwa. A `get_forecast` mwito bila tokeni hushindwa kwa `-32010`, na mteja hubaki kwenye 2026-07-28 bila `initialize`. | *Vitendo.* “Haitumiki” humaanisha chagua njia nyingine. “Imeshindwa” humaanisha chunguza. |
| 7. Hali hasi ya schema ya matokeo | Ikiwa `--bad-output`, peers zote mbili hurejesha `"temperature_c": "warm"` na hakuna `conditions`. `CallToolAsync` hurudisha matokeo hayo bila hitilafu katika enzi zote mbili. `TryToolAsync` hukagua dhidi ya `outputSchema` na kuripoti `failed`. | Seva **LAZIMA** zirejeshe matokeo yaliyopangwa yanayolingana na schema ya matokeo, na wateja **WANAPASWA** kuyathibitisha ([zana](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)). |

Kila ukaguzi hushindwa kwa sababu sahihi. Ukaguzi wa ruhusa katika
`RefusePermissionDowngrade` na ukaguzi wa schema ulipozimwa, ukaguzi wa 5 na 7
ulishindwa na uendeshaji ulitoka kwa msimbo 1:

```text
FAIL 5 auth never selects an era: InvalidOperationException: 401: not classified as permission
FAIL 7 output schema negative case: InvalidOperationException: legacy_peer.py: Outcome { Status = ok, ... }
FAIL Migration lab self-test: 5 auth never selects an era, 7 output schema negative case
```

## SDK 2.4.1 hufanya nini

Tabia hizi zinatokana na uendeshaji ulio hapo juu na kutoka
[`McpClientImpl.cs` kwenye v2.4.1](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs).
Jaribio la kujipima hudai kila moja, kwa hiyo mabadiliko ya SDK yanayobadilisha tabia hizi husababisha
uendeshaji kushindwa.

- **Hitilafu yoyote ya JSON-RPC kwenye uchunguzi husababisha kurudi kwenye toleo la zamani,** isipokuwa `-32020`, `-32021`,
  na `-32022`
  ([L380-L392](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L380-L392)).
  Hiyo inajumuisha `-32010`. SDK haichukulii hitilafu ya ruhusa kuwa maalum,
  ndiyo maana maabara hufunga `ConnectAsync`.
- **HTTP 400 na 404 husababisha kurudi kwenye toleo la zamani. Hali nyingine hazifanyi hivyo**
  ([L393-L408](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L393-L408)).
  401 au 403 hujitokeza kama `HttpRequestException`, kwa hiyo kupitia HTTP SDK
  tayari hukataa kutafsiri hitilafu ya ruhusa kama enzi.
- **Muda wa uchunguzi ukiisha husababisha kurudi kwenye toleo la zamani**
  ([L409-L414](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L409-L414)).
  Mteja pia hutuma `notifications/cancelled` kwa ajili ya uchunguzi.
- **Mteja aliyobandikwa toleo bado huchunguza,** kisha hutupa `McpException` kabla ya
  `initialize`
  ([L437-L449](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L437-L449)).
  Ujumbe unasema seva “inaonekana kuhitaji salamu ya kuanzisha muunganisho”,
  hata wakati uchunguzi ulipokataliwa kwa `-32010`. Soma ufuatiliaji ili kupata
  sababu halisi.
- **Matokeo tupu ya ugunduzi si ishara ya kurudi kwenye toleo la zamani.** `{}` hutupa
  `JsonException` kwa sababu vipengele vinavyohitajika `DiscoverResult` havipo. Jedwali la stdio la
  somo linachukulia “matokeo ambayo si `DiscoverResult`” kuwa
  ya zamani, na maabara ya Python hurudi kwenye toleo la zamani. Mteja wa C# hushindwa waziwazi badala yake.
- **Mteja hauthibitishi `structuredContent`.** `CallToolAsync`
  hurudisha maudhui yanayovunja `outputSchema` bila hitilafu. Yathibitishe
  mwenyewe, kama `TryToolAsync` inavyofanya.
- **Msomaji wa stdio huacha mistari ambayo si JSON**
  ([`StreamClientSessionTransport.cs` L166](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/StreamClientSessionTransport.cs#L166)).
  Rika linaloandika data zisizo na maana huonekana sawa na lisilojibu, na kinasa
  hakiwezi kuona mistari hiyo kwa sababu kiko juu ya kichanganuzi.

`SchemaCheck` katika `LabPolicy.cs` hujumuisha tu maneno muhimu yanayotumiwa na skima za maabara:
`type`, `enum`, `required`, `properties`, `items`, na `false` skima. Katika
uzalishaji, tumia kihalalishaji kamili cha JSON Schema 2020-12.

## HAIJATHIBITISHWA

Hali hizi hazijaribiwi, kwa hiyo README hii haitoi madai kuzihusu zaidi ya
kile kinachosemwa na msimbo chanzo wa SDK:

- **`-32022` pamoja na toleo linalokubaliwa na wote, au bila toleo la pamoja.** Rika zilizogandishwa
  zinaunga mkono toleo moja tu la kisasa, kwa hiyo haziwezi kuanzisha njia ya SDK
  ya kujaribu tena
  ([L335-L365](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L335-L365)).
- **`-32020` na `-32021` kwenye uchunguzi.** Hakuna rika lililogandishwa linalotuma hizo. Msimbo wa
  chanzo huzitupa tena zote mbili bila kutumia njia mbadala
  ([L366-L379](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L366-L379)).
- **HTTP 404, 405, 5xx, uelekezaji upya na muda wa kusubiri wa HTTP.** `http_peer.py` hujibu tu
  hujibu 400, 401, na 403.
- **Linux na macOS.** Jaribio la kujipima lilifaulu kwenye Windows pekee. CI hulitekeleza kwenye
  `ubuntu-24.04`, jambo ambalo bado halijazingatiwa kwa mradi huu.
- **Mianzo baridi.** Rika zinazojibu hupewa muda wa sekunde 10 wa
  `DiscoverProbeTimeout`, kulingana na [C# kadi](../../cards/csharp.md) inavyopendekeza.
  Jaribio la kujipima halijapimwa kwenye wakala wa ujenzi aliye na mzigo.
- **OAuth na `subscriptions/listen`.** Maabara haishughulikii mojawapo.

Rudi kwenye [muhtasari wa somo](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->