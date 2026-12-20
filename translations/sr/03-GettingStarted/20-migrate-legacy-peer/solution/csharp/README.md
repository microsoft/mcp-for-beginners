# Мигрирајте новембарског вршњака помоћу C# SDK-а

> Ова лекција је намењена [MCP спецификацији 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Покрените исте замрзнуте старе и нове MCP вршњаке као у
[Python решењу](../python/README.md) помоћу званичног C# SDK-а,
`ModelContextProtocol` 2.4.1, и на основу преноса докажите која је ревизија покренута. Прво прочитајте
преглед [лекције](../../README.md) и [C# картицу](../../cards/csharp.md)
.

Самопровера даје одговоре на иста питања за C# на која Python тестови дају одговоре
за Python:

- Да ли клијент достиже 2026-07-28 без `initialize` руковања успостављањем везе?
- Да ли се враћа на 2025-11-25 само ако то дозволите?
- Да ли се тихо враћање на старију верзију гласно пријављује као грешка?
- Да ли су „неподржано“ и „неуспешно“ раздвојени?

## Предуслови

- **..NET SDK 10.0.404.** Пројекат циља `net10.0`.
- **Python 3.10 или новији** на вашем `PATH` као `python`. CI користи верзију 3.13.17. Вршњаци користе само стандардну библиотеку за Python, тако да нема потребе за инсталирањем
  помоћу pip-а. Да бисте користили други интерпретер, поставите
  променљиву окружења, `PYTHON` на пример
  Једини NuGet пакет је `$env:PYTHON = "py"`.

2.4.1. Након тога `ModelContextProtocol` самопровера не захтева мрежу: сваки вршњак ради на вашем рачунару, а HTTP `dotnet restore`,
вршњак ослушкује на порту
Садржај ове фасцикле `127.0.0.1`.

## Датотека

| Улога | Конзолна апликација. Третира упозорења као грешке. |
| --- | --- |
| `MigrationLab.csproj` | Улазна тачка. Покреће самопроверу. |
| `Program.cs` | такође уписује по један JSON Lines траг за сваки сценарио. `--trace-dir <folder>` Седам провера. Исписује |
| `SelfTest.cs` | или `PASS` за сваку проверу и излази са кодом 1 ако нека провера не успе. `FAIL` Правила лабораторије поврх SDK-а: |
| `LabPolicy.cs` | , заштита трага, `ProveRevision`и мали `RequireModern` проверавач. `RefusePermissionDowngrade`, `ConnectAsync`, `TryToolAsync`, `TryResourcesAsync`Снимачи и покретачи вршњака. `outputSchema` Вршњаци се не копирају. Самопровера покреће замрзнуте вршњаке у |
| `Wire.cs` | помоћу |

, тако да сви језици размењују
[`../python`](../python/README.md) исте бајтове: `python`Вршњак
Користи се као

| Савремени вршњак: строг сервер за 2026-07-28. Са | ради. Без тога позив не успева са |
| --- | --- |
| `auth_error_peer.py` | такође одбија пробу. `WEATHER_TOKEN=let-me-in`, `get_forecast` Замрзнути сервер за 2025-11-25. `-32010`. `--guard-discover` одређује како одговара |
| `legacy_peer.py` | Мртав вршњак који никада не одговара `--discover-error` нити уписује JSON `server/discover`. |
| `broken_peer.py` | Замрзнути Streamable HTTP сервер за 2025-11-25 који одговара са (`--mode silent`) кодом 400, 401 или 403. (`--mode garbage`). |
| `http_peer.py` | Покретање `server/discover` Из корена спремишта: |

## Очекивани излаз. Први ред приказује пуну путању на вашем рачунару, а

времена се разликују:

```powershell
cd 03-GettingStarted\20-migrate-legacy-peer\solution\csharp
dotnet restore
dotnet build --no-restore
dotnet run --no-build
```

Покретање траје око 10 секунди, углавном због покретања Python процеса. Сва чекања
имају временско ограничење: проба тихих вршњака истиче након 0,5 секунди, мртви вршњаци не успевају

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

у року од 6 секунди, а сваки сценарио има рок од 30 секунди.
Да бисте сачували трагове преноса, наведите фасциклу:
Свака датотека садржи по један JSON објекат за сваку поруку, са

или

```powershell
dotnet run --no-build -- --trace-dir traces
```

, HTTP статусом за HTTP сценарије, `seq`, `dir`
(`client->server` и JSON-RPC `server->client`). C
трагови се не чувају у спремишту, јер свако покретање `message`проверава исте чињенице. Обришите фасциклу када завршите.# Како се бележи пренос
SDK не бележи пренос уместо вас, па га лабораторија бележи испод клијента:

## stdio

обмотава

- **. Бележи.** `RecordingClientTransport` сваку `StdioClientTransport`поруку коју клијент шаље и сваку поруку коју SDK
  прочита. `JsonRpcMessage` HTTP
  , а
- **на.** `RecordingHandler`који користи, бележи свако тело захтева и тело `DelegatingHandler` одговора. `HttpClient` затим одлучује о периоду само на основу тих порука. Успешан
  `HttpClientTransport` доказује да је у питању стари протокол. Успешан
  , након којег следе само

`ProveRevision` захтеви који садрже
`initialize` у `server/discover`доказује да је у питању савремени протокол. Све остало није доказано.
Скраћени савремени траг. Не шаље се `io.modelcontextprotocol/protocolVersion` , а сваки захтев `_meta`,
садржи верзију:

Траг враћања на старију верзију у комуникацији са `initialize` Шта доказује свака провера
Правила у

```text
client->server {"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":1}
server->client {"result":{"resultType":"complete","supportedVersions":["2026-07-28"],"capabilities":{"tools":{}},...},"id":1}
client->server {"method":"tools/list","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":2}
client->server {"method":"tools/call","params":{"name":"get_forecast",...,"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":3}
server->client {"result":{"resultType":"complete",...,"structuredContent":{"city":"Seattle","temperature_c":21.5,"conditions":"sunny"},"isError":false},"id":3}
```

подебљаном тексту `legacy_peer.py --discover-error method-not-found`:

```text
client->server {"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":1}
server->client {"error":{"code":-32601,"message":"Method not found"},"id":1}
client->server {"method":"initialize","params":{"protocolVersion":"2025-11-25","capabilities":{},"clientInfo":{...}},"id":2}
server->client {"result":{"protocolVersion":"2025-11-25","capabilities":{"tools":{}},"serverInfo":{"name":"legacy-weather","version":"1.4.0"}},"id":2}
```

## цитирају спецификацију. Редови означени као

пракса **представљају инжењерске изборе ове** лабораторије, а не захтеве спецификације. *Провера* Шта доказује
Правило

| 1. Савремени вршњак, без | Када је укључено | , клијент преговара о верзији 2026-07-28 помоћу |
| --- | --- | --- |
| . Пренос је тачно `initialize` | . Сваки захтев садржи верзију у `ProtocolVersion` се подудара са `null`, и `auth_error_peer.py`успева. `server/discover`, `tools/list`, `tools/call`Клијент који подржава оба периода `_meta`. `structuredContent` ТРЕБА ДА `outputSchema`проба са `RequireModern` пре било ког другог захтева | stdio **2. Стари вршњак враћа се на старију верзију** , а `server/discover` и ([приликом пробе доводе до тога да](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| и даље ради, | `-32601`, `-32602`означава стари протокол и `-32000` избацује `initialize`. `NegotiatedProtocolVersion` . Празан резултат функције `2025-11-25`, `get_forecast` доводи до грешке и не шаље се `ProveRevision` Повратак на старију верзију `RequireModern` НЕ СМЕ `SilentDowngradeException`да зависи од једне конкретне шифре грешке `{}` stdio `JsonException` 3. Закачени клијент одбија прелазак на старију верзију `initialize`. | Када је укључено **, клијент избацује** „не подржава тражену верзију протокола '2026-07-28'“ ([након пробе и пре](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| . Траг садржи само | , а доказ није потврђен. `ProtocolVersion = "2026-07-28"`Клијент који подржава само савремену верзију `McpException` (ТРЕБА ДА) прво изврши пробу како би отказао на предвидљив начин и „кориснику приказао грешку на основу које може да предузме одговарајућу радњу“ `initialize`верзионисање `server/discover`4. Време чекања тихих и мртвих вршњака је ограничено | Вршњак који игнорише пробу добија **након пробе од 0,5 секунди** , затим ([, и завршава на верзији 2025-11-25. Када је верзија закачена, исти вршњак отказује са](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). |
| . Мртав вршњак, било да ћути или шаље неисправне податке, отказује са | у року од 6 секунди, а његов траг остаје непотврђен. `notifications/cancelled` Стари сервери враћају „грешке чија је дефиниција препуштена имплементацији, `DiscoverProbeTimeout`најчешће `initialize`или `McpException`или уопште не одговарају“ `TimeoutException` stdio | . Ограничење од 6 секунди је (пракса `-32601` 5. Аутентификација не одређује период `-32602`) Преко HTTP-а, проба која врати 401 или 403 избацује ([, и шаље се само](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). Празан одговор 400 доводи до повратка на верзију 2025-11-25, а закачени клијент га одбија. Преко stdio-а, SDK на пробу одговара слањем *препречава захтев*. |
| пре него што стигне до преноса, а ипак омогућава | вршњаку да се врати на старију верзију. `HttpRequestException`Клијент који подржава обе верзије `server/discover` МОЖЕ `-32010` прво да покуша са савременим захтевом, а ако `initialize`. `LabPolicy.ConnectAsync` до тога дође, `initialize` ТРЕБА ДА `-32601` прегледа тело | Streamable HTTP **. 401 и 403 потичу од** ауторизације `400 Bad Request` , а не од верзионисања. Одбијање повратка на старију верзију након **јесте** пракса ([намерно одступање ове лабораторије од дословног тумачења спецификације.](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility))6. Неподржано није исто што и неуспешно [У односу на старог вршњака,](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)је неподржано зато што `-32010` јесте *, а не шаље се*: . |
| је неподржано зато што | га не садржи, а не шаље се `resources` . Позив `ServerCapabilities.Resources` без токена не успева са `null`, а клијент остаје на верзији 2026-07-28 без `resources/list` Пракса `get_alerts` Неподржано значи да треба изабрати други пут. Неуспешно значи да треба истражити проблем. `tools/list` 7. Негативни случај излазне шеме `tools/call` Када је укључено `get_forecast` , оба вршњака враћају `-32010`и не `initialize`. | *враћа тај резултат без грешке у оба периода..* проверава га према |
| и пријављује | Сервери `--bad-output`МОРАЈУ `"temperature_c": "warm"` да врате структуриране резултате који су у складу са излазном шемом, а клијенти `conditions`. `CallToolAsync` ТРЕБА ДА `TryToolAsync` их провере `outputSchema` tools `failed`. | Свака провера отказује из исправног разлога. Када су провера дозвола у **и провера шеме биле онемогућене, провере 5 и 7** нису успеле, а покретање је завршено са кодом 1: **Шта ради SDK 2.4.1** Ова понашања произлазе из претходних покретања и из ([у верзији v2.4.1](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)). |

Самопровера потврђује свако од њих, па ће промена SDK-а која их измени довести до неуспеха
`RefusePermissionDowngrade` покретања.
Свака JSON-RPC грешка при проби доводи до повратка на старију верзију

```text
FAIL 5 auth never selects an era: InvalidOperationException: 401: not classified as permission
FAIL 7 output schema negative case: InvalidOperationException: legacy_peer.py: Outcome { Status = ok, ... }
FAIL Migration lab self-test: 5 auth never selects an era, 7 output schema negative case
```

## осим

и
[`McpClientImpl.cs` L380-L392](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs).
То обухвата и
. SDK не третира грешку дозвола као посебан случај,

- **зато лабораторија обмотава,** грешке HTTP 400 и 404 доводе до повратка на старију верзију. Остали статуси не `-32020`, `-32021`,
  L393-L408 `-32022`
  ([Грешка 401 или 403 се приказује као](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L380-L392)).
  , па SDK преко HTTP-а `-32010`већ одбија да дозволу сматра верзијом.
  Истек времена чекања на пробу доводи до повратка на старију верзију `ConnectAsync`.
- **L409-L414**
  ([Клијент такође шаље](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L393-L408)).
  за пробу. `HttpRequestException`Закачени клијент ипак врши пробу
  а затим избацује
- **пре**
  ([L437-L449](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L409-L414)).
  У поруци пише да сервер „изгледа захтева руковање успостављањем везе за initialize“, `notifications/cancelled` чак и када је проба одбијена са
- **. Прочитајте траг да бисте пронашли,** прави узрок. `McpException` Празан резултат функције discover није сигнал за повратак на старију верзију
  `initialize`
  ([избацује](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L437-L449)).
  јер недостају обавезни
  чланови. Табела stdio протокола у `-32010`лекцији третира „резултат који није
  “ као
- **стари протокол, а лабораторија за Python се враћа на старију верзију. C.** `{}` клијент уместо тога гласно отказује.
  `JsonException` Чланак `DiscoverResult` C
  SDK `DiscoverResult`пружа
  доказе о верзији протокола# .
- **Клијент не проверава `structuredContent`.** `CallToolAsync`
  враћа садржај који нарушава `outputSchema` без грешке. Проверите га
  сами, као што `TryToolAsync` ради.
- **Читач за stdio одбацује редове који нису JSON**
  ([`StreamClientSessionTransport.cs` L166](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/StreamClientSessionTransport.cs#L166)).
  Равноправни чвор који шаље бесмислице изгледа исто као онај који ћути, а снимач
  не може да види те редове јер се налази изнад парсера.

`SchemaCheck` у `LabPolicy.cs` обухвата само кључне речи које користе шеме лабораторије:
`type`, `enum`, `required`, `properties`, `items`, и `false` шему. У
продукцији користите потпун валидатор за JSON Schema 2020-12.

## НЕПРОВЕРЕНО

Ови случајеви нису тестирани, па овај README не износи никакве тврдње о њима осим
онога што каже изворни код SDK-а:

- **`-32022` са заједничком верзијом или без заједничке верзије.** Замрзнути
  чворови подржавају само једну савремену верзију, па не могу да покрену
  путању поновног покушаја
  ([L335-L365](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L335-L365)).
- **`-32020` и `-32021` на проби.** Ниједан замрзнути чвор их не шаље. Изворни код
  поново избацује оба изузетка без резервне опције
  ([L366-L379](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L366-L379)).
- **HTTP 404, 405, 5xx, преусмеравања и истек времена HTTP захтева.** `http_peer.py` само
  одговара са 400, 401 и 403.
- **Linux и macOS.** Самотестирање је прошло само у оперативном систему Windows. CI га покреће на
  `ubuntu-24.04`, што још није забележено за овај пројекат.
- **Хладна покретања.** Чворови који одговарају добијају временско ограничење од 10 секунди
  `DiscoverProbeTimeout`, као што [C# картица](../../cards/csharp.md) наговештава.
  Самотестирање није мерено на оптерећеном агенту за израду.
- **OAuth и `subscriptions/listen`.** Лабораторија не покрива ни једно ни друго.

Вратите се на [преглед лекције](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Изјава о одрицању одговорности**:
Овај документ је преведен коришћењем услуге за аутоматски превод [Co-op Translator](https://github.com/Azure/co-op-translator). Иако тежимо тачности, имајте у виду да аутоматски преводи могу садржати грешке или нетачности. Оригинални документ на његовом изворном језику треба сматрати ауторитативним извором. За критичне информације препоручује се професионални људски превод. Нисмо одговорни за било каква неспоразума или погрешна тумачења која произилазе из коришћења овог превода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->