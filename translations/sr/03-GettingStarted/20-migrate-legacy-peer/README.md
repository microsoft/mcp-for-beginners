# Мигрирајте новембарски чвор и докажите који је протокол коришћен

> Ова лекција обрађује [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Надоградња SDK-а не говори вам који протокол користи ваша веза. Клијент
направљен за 2026-07-28 и даље може да комуницира са старим сервером преко
ревизије 2025-11-25, а да ништа не откаже. У овој лабораторијској вежби испитујете старе и нове чворове, прелазите
на ревизију из новембра само када сте то дозволили и бележите траг комуникације
који доказује која је ревизија коришћена.

Замислите то као телефонски разговор у коме почињете питањем: „Говорите ли новим
дијалектом?“ Ако одговоре потврдно, настављате. Ако кажу: „Да, али само
овим верзијама“, изаберете једну од њих и наставите да користите нови дијалект. Ако су
збуњени или не одговоре, прелазите на стари дијалект, али само ако вам је то
дозвољено. А ако кажу: „Није вам дозвољено да зовете овај број“, не
мењате дијалект. Одете и затражите дозволу.

## Циљеви учења

- Упоредите комуникацију преко ревизија 2025-11-25 и 2026-07-28 на нивоу преноса.
- Испитајте помоћу `server/discover` и обрадите све исходе дефинисане спецификацијом.
- Направите клијента који захтева 2026-07-28 и који гласно отказује уместо да пређе на старију верзију.
- Грешке у дозволама држите ван логике за прелазак на старију верзију.
- Неподржану функцију пријавите другачије од оне која није успела.
- Пронађите разлике при миграцији за Python, TypeScript, C#, Java и Rust и
  проверите сваку у односу на један заједнички транскрипт комуникације.

## Предуслови

Прво завршите лекцију [без стања и са експлицитним ручкама](../17-stateless-core/README.md)
Она уводи `server/discover`, по захтеву `_meta`и заједнички
транскрипт комуникације који ова вежба поново користи.

| Језик | Извршно окружење | Фиксна верзија SDK-а | Упутства |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Решење за Python](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | `@modelcontextprotocol/client` 2.4.0 | [Решење за TypeScript](solution/typescript/README.md) |
| C# | .NET SDK 10.0.404 | `ModelContextProtocol` 2.4.1 | [C# решење](solution/csharp/README.md) |
| Rust | Rust 1.100.1 | `rmcp` 3.12.1 | [Решење за Rust](solution/rust/README.md) |
| Java | Temurin JDK 25.0.5.1+2, Maven 3.9.11 | `io.modelcontextprotocol.sdk:mcp` 2.2.0 | [Решење за Java](solution/java/README.md) |

Вежба се изводи без мреже. Сви чворови су локални процеси и нису потребни
ресурси у облаку нити акредитиви. Главни ток прати Python, а замрзнути Python чворови
у [`solution/python`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python) опслужују све језике. Решења за TypeScript,
C#, Rust и Java управљају истим чворовима користећи сопствене SDK-ове и
бележе сопствени траг. Java SDK 2.2.0 нема аутоматски прелазак на старију верзију, па Java
решење прелазак на старију верзију обавља као експлицитан избор. Сваки језик добија и
[картицу за миграцију](#language-deltas). Go је само референтна напомена.

## Шта се променило између ревизија

У [дневнику промена 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
уклањају се `initialize` руковање успостављањем везе и сесије (SEP-2575, SEP-2567). Ово су
промене које можете да уочите у комуникацији:

| | 2025-11-25 (пре) | 2026-07-28 (после) |
| --- | --- | --- |
| Почетак | `initialize`, а затим `notifications/initialized` | Опционална `server/discover` провера |
| Где се налази верзија | У руковању успостављањем везе, једном по вези | У `_meta` за сваком захтеву |
| Идентитет сервера | `serverInfo` у `initialize` резултату | `io.modelcontextprotocol/serverInfo` у резултату `_meta` |
| Стање | Сесија по вези (`Mcp-Session-Id` у HTTP-у) | Нема га; сваки захтев је самосталан ([животни циклус](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle)) |
| Резултати | Обични објекти резултата | Садрже `resultType`, на пример `"complete"` (SEP-2322); резултати листе садрже и `ttlMs` и `cacheScope` (SEP-2549) |
| Неподударање верзија | Сервер бира верзију у свом одговору | `-32022` `UnsupportedProtocolVersionError` са `data.supported` ([управљањем верзијама](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)) |

У Python-у је промена на серверу мала. `MCPServer` замењује `FastMCP`, а
исти процес и даље прихвата руковање везом старог клијента. Зато један сервер
[`modern_peer.py`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/modern_peer.py), даје и траг пре
и траг после приказан у наставку:

```python
from mcp.server import MCPServer

server = MCPServer("modern-weather", version="2.0.0")
```

Промена на клијенту је место где се крије прелазак на старију верзију. Слојеви направљени ручно и даље говоре
преко 2025-11-25 на SDK-у 2.3.0. `Client` подразумевано врши пробу:

```python
# Before: always 2025-11-25, even on SDK 2.3.0
async with stdio_client(params) as (read, write):
    async with ClientSession(read, write) as session:
        await session.initialize()

# After: probes server/discover first (mode="auto")
async with Client(params) as client:
    print(client.protocol_version)  # 2026-07-28 against modern_peer.py
```

У [Python картици](cards/python.md) приказан је комплетан приказ пре и после, са табелом
режима и забележеним траговима.

## Прочитајте комуникацију: пре, после и прелазак на старију верзију

Ово је анотирани транскрипт ове вежбе. Направљен је на основу три сачувана
трагова у [`solution/python/traces`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/traces). Сваки `→` или `←`
ред представља једну JSON-RPC поруку, сажету, са `…` изостављеним пољима.
`→` означава смер од клијента ка серверу, а `←` од сервера ка клијенту.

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

Датотеке трагова садрже и `event` записе као што су `probe` и `negotiated`.
То су белешке клијента, а не поруке пренете преко мреже. `prove_revision()` их занемарује
и одређује период само на основу порука.

> [!TIP]
> Овај транскрипт служи за читање. Машински проверени транскрипт налази се
> [`wire-transcript.json`](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) у
> лекцији о језгру без стања. [`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py)
> поново га извршава у односу на сервер било ког језика, као што је приказано у лекцији
> [Проверите све језике у односу на један транскрипт](#check-every-language-against-one-transcript).

## Одлучите када да пређете на старију верзију

Правила [за компатибилност уназад преко stdio-а](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)
наводе да клијент који подржава оба периода **ТРЕБА** да испита помоћу `server/discover`
пре било ког другог захтева. Исход одређује период:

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

Прелазак на старију верзију **НЕ СМЕ** да зависи од једног одређеног кода грешке, јер старији
сервери на непознат захтев пре`initialize` одговарају грешкама „чије је понашање дефинисано имплементацијом
грешке (често `-32601` или `-32602`) уопште не одговоре“
([stdio-а](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)).

### Исходи преко stdio-а

| Исход пробе | Правило спецификације | Ова вежба: `negotiate()` | SDK 2.3.0 `mode="auto"` | Провера |
| --- | --- | --- | --- | --- |
| (а) `DiscoverResult` | Савремени. Изаберите верзију из `supportedVersions`. | Савремени | Савремени | `test_discover_success_runs_modern` |
| (б) `-32022` са верзијом коју обе стране подржавају | Савремени. Користите наведену верзију; не прелазите на старију. | Поново покушава једном са том верзијом | Покушава поново једном | `test_unsupported_version_error_retries_without_fallback` |
| `-32022`, без заједничке верзије | Савремени. Не прелазите на старију верзију. | `NoMutualVersionError` | Изазива грешку ако `supported` наводи само савремене верзије; у супротном прелази на старију | `test_no_mutual_version_never_falls_back` |
| `-32020` или `-32021` | Препознате савремене грешке указују на савремени сервер | `ModernPeerError` | Прелази на старију верзију | `test_other_modern_errors_never_fall_back` |
| (в) `-32601`, `-32602`, друга грешка или резултат који није `DiscoverResult` | Старији. Пређите на старију верзију. | Прелази на старију верзију само ако је то дозвољено | Прелази на старију верзију | `test_unrecognized_legacy_replies_fall_back_when_allowed` |
| (г) Нема одговора унутар временског ограничења | Старији. Пређите на старију верзију. | Прелази на старију верзију само ако је то дозвољено; временско ограничење може да се зада | Прелази на старију верзију после 10 секунди | `test_silent_peer_times_out_then_falls_back_when_allowed` |
| Грешка у дозволи (`-32010`, код чије је понашање дефинисано имплементацијом, а који се користи у овој вежби) | Буквално тумачено, „свака друга грешка“, дакле старији | `PermissionDeniedError`; никада не прелази на старију верзију | Прелази на старију верзију | `test_permission_error_on_the_probe_never_falls_back` |

Колона SDK-а заснована је на `negotiate_auto` у
`mcp/client/_probe.py` (L52-114). SDK поново покушава са заједничком `-32022` (L72-77)
и шаље `initialize` за сваку другу JSON-RPC грешку (L80-81). Временско ограничење пробе
износи `DISCOVER_TIMEOUT_SECONDS = 10.0` (`mcp/client/session.py` L68).

Ред о дозволама представља једно намерно одступање ове вежбе од дословног тумачења
спецификације. Страница о
[управљању верзијама](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)
наводи да све осим препознате савремене грешке „указује на старији
сервер“. Вежба третира грешку у дозволи као податак који не доказује ни једно ни друго и
зауставља се. Клијент то увек може да уради: клијент који подржава само савремену верзију овде
свеједно отказује, а захтев `initialize` послат без дозволе не решава
проблем са дозволом.

### Исходи преко Streamable HTTP-а

Преко HTTP-а, клијент који подржава оба периода **МОЖЕ** прво да покуша са савременим захтевом. На
`400 Bad Request`, он **ТРЕБА** да прегледа тело: препозната савремена грешка
значи да треба поновити покушај или исправити захтев, а празно или непрепознато тело значи
прелазак на старију верзију
([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)).

| Одговор | Ова вежба | Провера |
| --- | --- | --- |
| 400 са празним телом | Могуће је да је сервер старији. Прелази на старију верзију само ако је то дозвољено. | `test_http_empty_400_falls_back_only_when_allowed` |
| 401 или 403 | `PermissionDeniedError`, чак и када је прелазак на старију верзију дозвољен | `test_http_401_and_403_never_trigger_downgrade` |
| 5xx, 405, 3xx или истек временског ограничења | `PeerUnavailableError`. Прекид рада не доказује о ком је периоду реч. | Покривено кодом правила; нема замрзнутог чвора |

Правило за HTTP односи се на `400` тела. Одговор `401` или `403` долази од
[ауторизације](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization),
а не од управљања верзијама, па га ова вежба никада не тумачи као показатељ периода. SDK-ова пробна политика за TypeScript
доноси исту одлуку. SDK 2.3.0 `mode="auto"` то не чини: преко HTTP-а,
обичан 401 постаје JSON-RPC грешка и клијент прелази на старију верзију.
`test_sdk_auto_mode_downgrades_on_a_bare_401` бележи такво понашање како бисте
видели зашто га ова вежба обавија додатном логиком.

> [!IMPORTANT]
> Прелазак на старију верзију изазван недостајућим токеном прикрива стварни проблем. Клијент
> се повезује преко 2025-11-25, а затим касније отказује или ради са мање функција, док
> нико не проверава акредитиве. Пријавите грешке у дозволама пре него што размотрите
> период.

## Нека тихи прелазак на старију верзију изазове грешку

Матрица компатибилности у спецификацији наводи да клијент који подржава само савремену верзију не успева у раду са старијим
сервером, а клијент **ТРЕБА** прво да испита како би отказао
детерминистички и „приказао кориснику употребљиву поруку о грешци“
([управљање верзијама](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)).
Ова вежба то обезбеђује на два начина:

1. **У тренутку повезивања.** `negotiate(allow_legacy=False)` изазива грешку
   `DowngradeRefusedError` када проба укаже на старији сервер.
2. **На основу трага.** `require_modern(records)` изазива грешку `SilentDowngradeError`
   осим ако се у преносу не види успешан `server/discover` и сваки каснији
   захтев не садржи `2026-07-28` у `_meta`. Користите ово као проверу у CI-ју.

`test_client_requiring_modern_fails_loudly_on_old_peer` покрива оба случаја.
`test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` приказује
зашто је друга провера важна: `Client(mode="2026-07-28")` не шаље пробу, па
стари чвор извршава захтев пре него што SDK одбије одговор. Траг `tools/call` показује да је позив извршен, а
то означава. `require_modern` Неподржано није исто што и неуспешно

## Неподржано није исто што и неуспешно

Када чвор не оглашава могућност или не наводи алатку, вежба
пријављује `unsupported` и не шаље ништа. Исход `failed` значи да је захтев
послат, али је нешто пошло наопако: JSON-RPC грешка, `isError`, или резултат који
нарушава уговор алата `outputSchema`. За ова два случаја потребне су различите исправке. Неподржано
значи да бирате други пут. Неуспех значи да истражујете проблем.

Спецификација [алата](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
наводи да сервери **MUST** враћају структуриране резултате који су у складу са излазном
шемом, а клијенти **SHOULD** да их проверавају. SDK 2.3.0 врши проверу на
`call_tool` (`ClientSession.validate_tool_result`, `mcp/client/session.py`
L1118) и избацује грешку „Invalid structured content returned by tool“ (L1154). Лабораторијски тестови то бележе као
у оба периода. `failed`у оба периода.

| Случај | Исход | Тест |
| --- | --- | --- |
| `structuredContent` одговара `outputSchema` | `ok` | `test_structured_content_matches_the_output_schema` |
| `structuredContent` не одговара `outputSchema` | `failed` | `test_structured_content_that_breaks_the_schema_is_rejected` |
| Старији партнер без могућности resources | `unsupported` | `test_unsupported_feature_is_reported_not_failed` |

## Разлике међу језицима

Сваки SDK негде и даље подразумевано користи 2025-11-25, па сама надоградња може да
вас остави на старој ревизији. Ова табела показује шта треба променити. Свака картица садржи
детаље и изворне редове.

| Језик | Пре (стил 2025-11-25) | После (2026-07-28) | Замка при враћању на старију верзију | Извор | Картица |
| --- | --- | --- | --- | --- | --- |
| Python | `FastMCP`; `stdio_client` + `ClientSession` + `initialize()` | `MCPServer`; `Client(target)` са `mode="auto"` или `mode="2026-07-28"` | Преко HTTP-а, `mode="auto"` враћа се на старију верзију при голом одговору 401; фиксирана верзија не шаље пробни захтев | [Прелазак на v2](https://py.sdk.modelcontextprotocol.io/migration/) | [Python](cards/python.md) |
| TypeScript | `@modelcontextprotocol/sdk` 1.x; `server.connect(new StdioServerTransport())`; `client.connect(transport)` | Клијент, сервер и језгро 2.4.0 плус `@modelcontextprotocol/node` 2.1.2; `serveStdio()` или `createMcpHandler()` са `toNodeHandler()`; `versionNegotiation: { mode: 'auto' }` | Подразумевано `connect()` и даље користи руковање из 2025. године | [Подршка за 2026-07-28](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/support-2026-07-28.md) | [TypeScript](cards/typescript.md) |
| C# | HTTP са стањем; `ProtocolVersion` остао на старијој ревизији | `ProtocolVersion = "2026-07-28"` у опцијама сервера и клијента; `WithHttpTransport(o => o.Stateless = true)` | Клијент без фиксиране верзије враћа се на старију након 5 секунди `DiscoverProbeTimeout`, што може да промакне при хладном покретању | [издање v2.0.0](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.0.0) | [C#](cards/csharp.md) |
| Java | `io.modelcontextprotocol.server` и `.client`, укључујући стари сервер без стања | `io.modelcontextprotocol.modern.server.McpServer` и `.modern.client.McpClient`; Spring AI `protocol=MODERN` | Стари сервер без стања не подржава 2026-07-28; Spring AI остаје на старој верзији ако се не подеси | [издање v2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0) | [Java](cards/java.md) |
| Rust | `ServiceExt::serve`; `with_stateful_mode` | `serve_with_lifecycle` са `ClientLifecycleMode::Discover` или `Auto`; `with_legacy_session_mode(false)` | `serve()` и даље користи `initialize` | [издање rmcp-v3.0.0](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0) | [Rust](cards/rust.md) |

Go и Ruby нису део овог курса. Референтне белешке за
[Go и Ruby](cards/reference-go-ruby.md) обрађују Go 1.9.0
`StreamableHTTPOptions.Stateless` и систем претплате у Ruby 1.13.0.

> [!NOTE]
> Редови са разликама преузети су из означених белешки о издањима и изворног кода сваког SDK-а. Заједнички
> транскрипт у наставку покренут је на свим језицима 2026-12-04. На свакој картици
> наведено је које је друге исечке њен аутор покренуо.

### Проверите сваки језик помоћу истог транскрипта

Језгро сервера без стања у сваком језику поново извршава исти транскрипт у девет корака
[`wire-transcript.json`](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) са
[`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py). Покрените сваки из
`03-GettingStarted/17-stateless-core/solution/<language>`:

| Језик | Фасцикла | Изградња | Тест транскрипта | Покрените овде |
| --- | --- | --- | --- | --- |
| Python | `python` | `python -m pip install -r requirements.txt` | `python -W error ..\..\test_transcript.py -- python -W error server.py` | Да: `Ran 1 test`, `OK` |
| TypeScript | `typescript` | `npm ci` затим `npm run build` | `python -W error ..\..\test_transcript.py -- node build\server.js` | Да, уз заобилазно решење за stdio (погледајте у наставку) |
| C# | `dotnet` | `dotnet restore` затим `dotnet build --no-restore` | `python -W error ..\..\test_transcript.py -- dotnet bin\Debug\net10.0\Stateless.dll` | Да: `Ran 1 test`, `OK` |
| Java | `java` | `mvn -B -ntp clean verify` | `python -W error ..\..\test_transcript.py -- java -jar target\server.jar` | Да: `Ran 1 test`, `OK` |
| Rust | `rust` | `cargo build --locked` | `python -W error ..\..\test_transcript.py -- target\debug\server` | Да: `Ran 1 test`, `OK` |

Команде користе путање за Windows. На macOS-у или Linux-у користите косе црте унапред.
Пример покретања CI-ја користи исти транскрипт за свих пет језика.

Транскрипт је открио једно одступање SDK-а. SDK 2.4.0 за TypeScript `serveStdio`
престаје да проверава верзију протокола након првог савременог захтева, па је
неподржана верзија стигла до сервера уместо да буде враћена грешка `-32022`. Решење за
TypeScript додаје означену проверу за сваки захтев. Картица за
[TypeScript](cards/typescript.md#known-issue-sdk-240-stdio-checks-the-version-only-while-opening)
објашњава то.

Матрица [могућности](capability-matrix.md) наводи, за сваку функцију и
језик, тест који је доказује, случајеве који би требало да буду
неподржани и разлог због ког је ћелија означена као UNVERIFIED.

Опционо [даљинско посматрање са датумом](remote-observations/README.md) показује
зашто је ова разлика важна: 5. децембра Microsoft Learn није прихватио савремено
откривање, док је засебно изабрана стара веза успешно уговорила 2025-06-18.
Снимци не мењају јулски циљ курса. Уобичајена лабораторијска вежба и даље ради без мреже.

## Нивои и алати одговарају на различита питања

- **Нивои SDK-а.** На [списку SDK-ова](https://modelcontextprotocol.io/docs/sdk),
  Rust и Ruby су на нивоу 1, а Java на нивоу 2. Ниво не гарантује подршку за
  проширења: страница о [нивоима SDK-а](https://modelcontextprotocol.io/community/sdk-tiers)
  наводи да проширења као што је Tasks „нису обавезна ни за један ниво“.
- **Три провере, три питања.** Враћање пакета одговара на питање „Да ли се фиксиране
  верзије успешно разрешавају?“ Успешан резултат програма [Inspector 2.18.0](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0)
  одговара на питање „Да ли је овај сервер одговорио овом клијенту?“ Успешан
  [сценарио провере усаглашености](https://github.com/modelcontextprotocol/conformance)
  одговара на питање „Да ли се сервер понаша онако како тај сценарио очекује?“
  Conformance v0.1.16 објављен је 2026-03-27, пре ревизије 2026-07-28,
  па проверите да ли сценарио обухвата ревизију коју циљате. Ниједна од
  ове три провере не говори вам коју је ревизију користила одређена веза. То показује
  траг.

## Покрените лабораторијску вежбу

Из [`solution/python`](solution/python/README.md), инсталирајте фиксирани SDK
и испробајте савременог партнера, а затим старог:

```powershell
python -m pip install -r requirements.txt
python -W error probe_client.py --peer modern
python -W error probe_client.py --peer legacy
python -W error probe_client.py --peer legacy --allow-legacy
```

Очекивани излаз:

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

Друга команда се намерно завршава кодом 1. Решење за
[Python](solution/python/README.md) наводи остале партнере: оног који ћути, оног који шаље бесмислице и оног који одбија везу уз грешку дозволе.
један

## Проверите

Из `solution/python`, покрените:

```powershell
python -W error -m unittest -v test_migration
```

Очекујте `Ran 25 tests` и `OK`. Пакету тестова није потребна мрежа, а тестови
који чекају партнера који ћути успешно истекну после 0,5 секунди, уместо да чекају дуже. Такође
проверава се да ли:

- Сачувани трагови пре, после и при резервном преласку потврђују 2025-11-25,
  2026-07-28 и намерно враћање на старију верзију, а нови снимак се поклапа са њима
  (`test_committed_traces_prove_old_and_new`,
  `test_fresh_captures_match_the_committed_traces`).
- SDK 2.3.0 одбија `x-mcp-header` анотацију `float` параметра
  при регистрацији алата (`test_x_mcp_header_is_validated_at_registration`).
  Спецификација [алата](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
  дозвољава анотацију само за целобројне, текстуалне и логичке параметре.

README за [решење у Python-у](solution/python/README.md#verify) повезује свих 25
тестова са оним што доказују.

## Порекло извора

- Спецификација 2026-07-28:
  [компатибилност stdio уназад](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility),
  [компатибилност Streamable HTTP уназад](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility),
  [верзионисање](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning),
  [животни циклус](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle),
  [`server/discover`](https://modelcontextprotocol.io/specification/2026-07-28/server/discover),
  [алати](https://modelcontextprotocol.io/specification/2026-07-28/server/tools),
  и [евиденција измена](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
- `modelcontextprotocol/python-sdk@v2.3.0`: `src/mcp/client/client.py`,
  `src/mcp/client/_probe.py`, `src/mcp/client/session.py`, као и
  `src/mcp/server/mcpserver/tools/base.py`. У
  [белешкама о издању v2.3.0](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)
  описана је провера приликом регистрације `x-mcp-header` и (#3620).
- TypeScript, C#, Java, Rust, Go и Ruby изворни кодови наведени су на свакој
  [картици](#language-deltas).
- Замрзнути партнери у `solution/python` користе само стандардну библиотеку за
  бајтове на жици, па надоградња SDK-а не може да промени оно што шаљу.

Вратите се на [путању учења модула](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Изјава о одрицању одговорности**:
Овај документ је преведен коришћењем услуге за аутоматски превод [Co-op Translator](https://github.com/Azure/co-op-translator). Иако тежимо тачности, имајте у виду да аутоматски преводи могу садржати грешке или нетачности. Оригинални документ на његовом изворном језику треба сматрати ауторитативним извором. За критичне информације препоручује се професионални људски превод. Нисмо одговорни за било каква неспоразума или погрешна тумачења која произилазе из коришћења овог превода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->