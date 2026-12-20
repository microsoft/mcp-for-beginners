# Картица за миграцију на Rust

> Ова лекција је намењена спецификацији [MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Користите ову картицу да бисте Rust MCP равноправни чвор мигрирали са ревизије 2025-11-25 на
2026-07-28 помоћу званичног SDK-а, `rmcp` 3.12.1. Обрађује начин на који клијент
бира ревизију, типове одговора који подржавају MRTR и место где се налази стање сервера
Нема вежби о проширењима.

Изворне везе воде до
[`rmcp-v3.12.1` ознаке](https://github.com/modelcontextprotocol/rust-sdk/tree/rmcp-v3.12.1/crates/rmcp/src).
Путање су релативне у односу на `crates/rmcp/src`.

## Изаберите улазну тачку

- **Клијент.** `ServiceExt::serve` и даље користи старо `initialize`
  руковање (`service/client.rs`, ред 746). Да би користио 2026-07-28, позовите
  `ClientServiceExt::serve_with_lifecycle` (ред 768) са
  `ClientLifecycleMode` (редовима 749–762).
  [напомене о издању rmcp-v3.0.0](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0)
  наводе да клијенти „бирају овај животни циклус помоћу `serve_with_lifecycle` и
  `ClientLifecycleMode::Discover` или `Auto`".
- **Сервер.** Вратите подржане верзије из
  `ServerHandler::supported_protocol_versions`. Ако листа не садржи ниједну верзију
  током руковања, rmcp одбија захтев `initialize` са `-32022`
  (`service/server.rs`, `negotiate_protocol_version`, редови 478–505). Преко
  HTTP-а користите `StreamableHttpServerConfig::with_legacy_session_mode(false)`
  (преименовано из `with_stateful_mode` у
  [#999](https://github.com/modelcontextprotocol/rust-sdk/pull/999)).

## Како Discover и Auto бирају ревизију

Оба режима најпре шаљу `server/discover` преко `discover_startup`
(`service/client.rs`, редови 1070–1190):

- Поље `_meta` захтева садржи назив сваког уноса у `preferred_versions` редом.
  Верзија у `ClientConfig::with_protocol_version` се овде не користи.
- Код захтева `DiscoverResult`, rmcp бира прву жељену верзију коју
  сервер наводи (`select_protocol_version`, ред 326). Ако се ниједна не подудара, он
  враћа `NoCompatibleProtocolVersion` (ред 1126). Празан одговор
  `preferred_versions` враћа `NoPreferredProtocolVersion` (ред 1083).
- Код захтева `-32022`, rmcp поново покушава са следећом жељеном верзијом коју
  `data.supported` наводи грешка или враћа `NoCompatibleProtocolVersion`
  (ред 1169).
- Успешан одговор који није `DiscoverResult`на пример `{}`враћа
  `ExpectedInitResult` (ред 1143). Ниједан режим не прелази на резервну опцију.
- Било која друга повезана JSON-RPC грешка означава да је равноправни чвор стари (ред 1187),
  осим `-32021` и `-32020`, који представљају модерна одбијања
  (`is_modern_rejection_code`, ред 973). Грешке транспорта се враћају, а не
  третирају као знак застарелог равноправног чвора.
- Преко Streamable HTTP-а, одговор 4xx на `server/discover` постаје повезана
  JSON-RPC грешка. rmcp задржава саму грешку сервера или генерише `-32600`
  за празно тело или тело са обичним текстом. Одговори 401 и 403 остају грешке транспорта
  (`transport/streamable_http_client.rs`, `legacy_discover_response`,
  редови 412–454).

Режими се разликују само по томе шта се даље дешава (`service/client.rs`,
редови 886–964):

- **`Initialize`** никада не шаље `server/discover`. Обавља `initialize`
  руковање са `ClientConfig` верзијом.
- **`Discover { preferred_versions }`** враћа грешку застарелог равноправног чвора:
  „Discover режим не прелази на резервну опцију“ (ред 902). Нема уграђено временско ограничење,
  па наставља да чека ако равноправни чвор не одговара.
- **`Auto { preferred_versions, legacy_version }`** извршава `initialize` након
  одговора застарелог равноправног чвора. Ако то не успе, враћа `LegacyFallbackFailed` обе
  грешке (редови 924–937). Такође прелази на резервну опцију ако равноправни чвор не одговори у року од
  10 секунди (`DEFAULT_AUTO_DISCOVER_TIMEOUT`, ред 764), а затим занемарује
  закаснели Discover одговор (редови 939–951). Резервна опција `initialize` користи
  `legacy_version` ако је `Some`, у супротном `ClientConfig` верзију
  (редови 926–928 и 941–943).

Подразумевана `ClientConfig` верзија је `ProtocolVersion::LATEST`, односно
2026-07-28 (`model.rs`, редови 156–159 и 176). Та ревизија нема
руковање, па неповезана `Auto` резервна опција шаље `initialize` са
`"protocolVersion": "2026-07-28"`. Задајте је помоћу
`legacy_version: Some(ProtocolVersion::LATEST_WITH_INITIALIZE)` (2025-11-25,
`model.rs`, ред 201). Временско ограничење од 10 секунди није могуће подесити преко
`serve_with_lifecycle` (ред 862).

### Измерени избор

Покренули смо сваки режим према замрзнутим равноправним чворовима из лекције, користећи `lifecycle`
пример из
[Rust решења са језгром без стања](../../17-stateless-core/solution/rust/README.md).
Првих пет редова користи `legacy_peer.py --discover-error <reply>`. HTTP
редови користе `http_peer.py --discover-status <status>`. Датум означава ревизију коју је
пријавио; било шта друго је `peer_info().protocol_version` грешка при покретању.
вратио исти резултат са и без задате `Auto` ревизије
`legacy_version`.

| Одговор равноправног чвора | `Initialize` | `Discover` | `Auto` |
| --- | --- | --- | --- |
| `method-not-found` | 2025-11-25 | `-32601` | 2025-11-25 |
| `invalid-params` | 2025-11-25 | `-32602` | 2025-11-25 |
| `implementation-defined` | 2025-11-25 | `-32000` | 2025-11-25 |
| `empty-result` | 2025-11-25 | `ExpectedInitResult` | `ExpectedInitResult` |
| `silent` | 2025-11-25 | Нема резултата након 20 с | 2025-11-25 након 10 с |
| HTTP 400, празно тело | 2025-11-25 | `-32600` | 2025-11-25 |
| HTTP 401 | 2025-11-25 | `AuthRequired` | `AuthRequired` |
| HTTP 403 | 2025-11-25 | `InsufficientScope` | `InsufficientScope` |
| `modern_peer.py` | 2025-11-25 | 2026-07-28 | 2026-07-28 |
| Rust сервер 17 | `-32022` | 2026-07-28 | 2026-07-28 |

Задавање верзије је важно за комуникацију, али не и за ову табелу. При резервном преласку, ако верзија није задата, `Auto`
шаље `initialize` са `"protocolVersion": "2026-07-28"`, а ако је задата, `Auto`
шаље 2025-11-25.

Шта ово значи за ваш клијент:

- `Auto` прелази на старију верзију код сваке грешке која указује на застарели равноправни чвор, укључујући `-32602` и
  `-32000`, као и код спорог равноправног чвора. Након покретања проверите
  `peer_info().protocol_version` и забележите или одбијте прелазак на старију верзију.
- `Auto` не прелази на старију верзију код HTTP 401 или 403, па га посредник за аутентификацију не може приморати
  на старо руковање.
- `Discover` никада не прелази на старију верзију, али не истиче време чекања на равноправном чвору који не одговара.
  Омотач `serve_with_lifecycle` у `tokio::time::timeout`.
- Клијент `Initialize` не може да досегне сервер који подржава само 2026-07-28.

## Постојећи Rust HTTP клијент користи Discover

[`calculator-httpclient`](../../../../../03-GettingStarted/06-http-streaming/solution/rust/calculator-httpclient/src/main.rs)
у лекцији 06 позива `serve_with_lifecycle` са
`ClientLifecycleMode::Discover { preferred_versions: vec![V_2026_07_28] }`
преко `StreamableHttpClientTransport` (редови 20–27). Исписује изабрану
ревизију из `peer_info()` (редови 32 и 40). Његов
`with_protocol_version(V_2026_07_28)` позив (редови 14–18) не утиче на
Discover избор.

Пошто нема резервни прелазак, не успева са сваким застарелим равноправним чвором. Са
`http_peer.py`, завршава рад уз `-32600` за празан одговор 400, `AuthRequired` за
401 и `InsufficientScope` за 403. Тест исправности проверава да ли су
захтеви `server/discover`, `tools/list`, а затим `tools/call`, са
`Mcp-Method`, `Mcp-Protocol-Version: 2026-07-28`, за сваки захтев `_meta`, и без
`Mcp-Session-Id`.

## Типови одговора који подржавају MRTR

- **Сервер.** `ServerHandler::call_tool` враћа `CallToolResponse`, а не
  `CallToolResult` (`handler/server.rs`, ред 639). `get_prompt` и
  `read_resource` враћају `GetPromptResponse` и `ReadResourceResponse`
  (редови 511 и 553). `CallToolResponse` је `Complete`, `InputRequired`, или
  `Task` (`model/mrtr.rs`, редови 105–113), и `CallToolResult` конвертује помоћу
  `.into()` (ред 115). rmcp шаље `input_required` само равноправним чворовима који користе 2026-07-28
  (`handler/server.rs`, редови 86–113).
- **Клијент.** `RunningService::call_tool` одговара у `input_required` круговима
  преко вашег `ClientHandler`, до `DEFAULT_MRTR_MAX_ROUNDS` (10), и
  враћа коначни `CallToolResult` (`service/client.rs`, ред 2417;
  `model/mrtr.rs`, ред 53). `Peer::call_tool` шаље један круг и третира
  MRTR или одговор задатка као неочекиван (ред 1832). Да бисте прегледали сирови одговор, користите
  `call_tool_once` (ред 1583).

Сервер из лекције 17 враћа само `Complete` резултате. Не тестира
`InputRequired` нити `Task`.

## Чувајте стање изван обрађивача појединачног захтева

У напоменама о издању rmcp-v3.0.0 пише: „RMCP креира нови обрађивач за сваки
захтев, па трајно стање мора да се налази изван обрађивача.“
`StreamableHttpServerConfig` документација додаје да се захтеви из верзије 2026-07-28 „увек
обрађују без стања“, без обзира на подешавање застареле сесије
(`transport/streamable_http_server/tower.rs`, редови 227–230).

Сервер из лекције 17 чува своје корпе у `Store` (објекту
`Arc<Mutex<HashMap>>`) и клонира га у сваки обрађивач у фабрици услуга
(`replica_app` у
[`src/lib.rs`](../../../../../03-GettingStarted/17-stateless-core/solution/rust/src/lib.rs)):

```rust
let service = StreamableHttpService::new(
    move || Ok(BasketServer::new(store.clone(), replica)),
    LocalSessionManager::default().into(),
    config,
);
```

Свака ручка је везана за клијента који ју је креирао, па клијент који се премешта
између реплика задржава своју корпу, а други клијенти не могу да је користе.

## Ниво и проширења

Rust је на нивоу 1 на [списку SDK-ова](https://modelcontextprotocol.io/docs/sdk).
Страница о [нивоима SDK-ова](https://modelcontextprotocol.io/community/sdk-tiers)
наводи да SDK-ови нивоа 1 „имплементирају сваку неексперименталну функцију“ и да
„проширења протокола (као што су Tasks и MCP Apps) нису обавезна ни за један
ниво“. rmcp 3.12.1 има типове за `io.modelcontextprotocol/tasks`
проширење, али ова лекција их не тестира. На основу ове картице немојте тврдити да Rust подржава проширења
.

## Покрените вежбу са застарелим равноправним чвором

Вежба за [застареле равноправне чворове у Rust-у](../solution/rust/README.md) покреће тестове за застарели равноправни чвор и модерни равноправни чвор из лекције над замрзнутим Python равноправним чворовима. Из
тестове за застарели равноправни чвор/покрените
`03-GettingStarted\20-migrate-legacy-peer\solution\rust`, покрените
`cargo test --locked` и очекујте 13 успешних тестова у четири бинарне датотеке.

Тестови потврђују табелу измереног избора и додају следеће:

- **`Discover`** враћа грешку застарелог равноправног чвора након што пошаље само
  `server/discover`, па никада не прелази неприметно на старију верзију.
- **`Auto`** шаље `initialize` и бира 2025-11-25 за `-32601`,
  `-32602`, `-32000`, празан HTTP 400 и 10 секунди тишине. Такође
  прелази на `-32010` из пробе. У интеракцији са строгим савременим равноправним чвором, то
  завршава се `LegacyFallbackFailed` са обе грешке.
- Након што `Auto` пређе на резервну опцију, `initialize` нема временско ограничење, па покретање обавијте у
  `tokio::time::timeout` у оба режима.
- rmcp не проверава `structuredContent` у односу на `outputSchema` на
  клијенту `try_tool` то ради.

## Покрените проверу паритета

Користите Rust 1.100.1 и Python 3.13.17 са `mcp==2.3.0`. Из
`03-GettingStarted\17-stateless-core\solution\rust`:

```powershell
cargo build --locked
cargo test --locked
python -W error ..\..\test_protocol.py -- target\debug\server
python -W error ..\..\test_transcript.py -- target\debug\server
```

Очекујте:

- **Cargo:** `4 passed` (unit тестови) и `2 passed` (`tests/wire.rs`).
- **Тест протокола:** `Ran 5 tests` и `OK`.
- **Тест транскрипта:** `Ran 1 test` и `OK`. Тест поново извршава свих девет корака
  заједничког транскрипта комуникације.

Да бисте поновили ред у табели избора, покрените `lifecycle` пример са
режимом (`initialize`, `discover`, `auto`, или `auto-pinned`) и равноправним чвором:

```powershell
cargo run --locked --quiet --example lifecycle -- auto `
  python ..\..\..\20-migrate-legacy-peer\solution\python\legacy_peer.py `
  --discover-error invalid-params
```

Очекујте `CONNECTED after 0.2s: protocol 2025-11-25; tools/list -> Ok(1)`. Уз
`discover`, очекујте `ERROR after 0.1s: JSON-RPC error: -32602: Invalid request
parameters` и излазни код 1. Трајања варирају.

За HTTP равноправни чвор покрените `http_peer.py` у једном терминалу. Он исписује
`Serving http://127.0.0.1:<port>/mcp`. У другом терминалу проследите ту URL адресу:

```powershell
python ..\..\..\20-migrate-legacy-peer\solution\python\http_peer.py `
  --discover-status 400
```

```powershell
cargo run --locked --quiet --example lifecycle -- auto `
  http http://127.0.0.1:<port>/mcp
```

Да бисте покренули smoke тест клијента лекције 06, из
`03-GettingStarted\06-http-streaming\solution\rust\calculator-httpclient`:

```powershell
cargo test --locked
```

Очекујте `1 passed` из `tests/smoke.rs`.

Ове провере обухватају откривање, омотницу за сваки захтев и грешке верзија,
наговештаје кеша са фиксним редоследом алата, ручку повезану са позиваоцем кроз две
реплике и избор животног циклуса у односу на замрзнуте равноправне чворове. Оне не обухватају
MRTR `input_required` кругове, `subscriptions/listen`, ресурсе или било које
проширење.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Изјава о одрицању одговорности**:
Овај документ је преведен коришћењем услуге за аутоматски превод [Co-op Translator](https://github.com/Azure/co-op-translator). Иако тежимо тачности, имајте у виду да аутоматски преводи могу садржати грешке или нетачности. Оригинални документ на његовом изворном језику треба сматрати ауторитативним извором. За критичне информације препоручује се професионални људски превод. Нисмо одговорни за било каква неспоразума или погрешна тумачења која произилазе из коришћења овог превода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->