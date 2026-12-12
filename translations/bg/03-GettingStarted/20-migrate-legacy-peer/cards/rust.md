# Карта за миграция към Rust

> Този урок е насочен към [спецификацията на MCP от 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Използвайте тази карта, за да мигрирате Rust MCP партньор от редакцията от 2025-11-25 към
2026-07-28 с официалния SDK, `rmcp` . В нея се разглежда как клиент
избира редакция, типовете отговори, съобразени с MRTR, и къде се намира състоянието на сървъра
. Няма упражнения за разширения.

Връзките към изходния код сочат към
[`rmcp-v3.12.1` тага](https://github.com/modelcontextprotocol/rust-sdk/tree/rmcp-v3.12.1/crates/rmcp/src).
Пътищата са относителни спрямо `crates/rmcp/src`.

## Изберете началната точка

- **Клиентът.** `ServiceExt::serve` все още използва старото `initialize`
  ръкостискане (`service/client.rs`, ред 746). За да комуникирате чрез 2026-07-28, извикайте
  `ClientServiceExt::serve_with_lifecycle` (ред 768) с
  `ClientLifecycleMode` (редове 749–762). В
  [бележките за изданието rmcp-v3.0.0](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0)
  се казва, че клиентите „избират това управление на жизнения цикъл чрез `serve_with_lifecycle` и
  `ClientLifecycleMode::Discover` или `Auto`".
- **Сървър.** Върнете поддържаните от вас версии от
  `ServerHandler::supported_protocol_versions`. Ако списъкът не съдържа версия
  при ръкостискането, rmcp отхвърля `initialize` съобщението с `-32022`
  (`service/server.rs`, `negotiate_protocol_version`, редове 478–505). При
  HTTP използвайте `StreamableHttpServerConfig::with_legacy_session_mode(false)`
  (преименувано от `with_stateful_mode` в
  [#999](https://github.com/modelcontextprotocol/rust-sdk/pull/999)).

## Как Discover и Auto избират редакция

И двата режима първо изпращат `server/discover` чрез `discover_startup`
(`service/client.rs`, редове 1070–1190):

- Полето `_meta` на заявката съдържа имената на всеки елемент от `preferred_versions` по ред.
  Версията в `ClientConfig::with_protocol_version` тук не се използва.
- При `DiscoverResult`rmcp избира първата предпочитана версия, която
  сървърът посочва (`select_protocol_version`, ред 326). Ако няма съвпадение, той
  връща `NoCompatibleProtocolVersion` (ред 1126). Празен
  `preferred_versions` връща `NoPreferredProtocolVersion` (ред 1083).
- При `-32022`rmcp опитва отново със следващата предпочитана версия, посочена в грешката, или връща
  `data.supported` версиите, или връща `NoCompatibleProtocolVersion`
  (ред 1169).
- Успех, който не е `DiscoverResult`като например `{}`, връща
  `ExpectedInitResult` (ред 1143). Нито един от двата режима не преминава към резервен вариант.
- Всяка друга свързана грешка JSON-RPC означава, че партньорът използва стария протокол (ред 1187),
  освен `-32021` и `-32020`, които са откази на съвременния протокол
  (`is_modern_rejection_code`, ред 973). Грешките на транспорта се връщат, а не се
  третират като стар протокол.
- При Streamable HTTP отговор 4xx на `server/discover` се превръща в свързана грешка
  JSON-RPC. rmcp запазва собствената грешка на сървъра или създава `-32600`
  при празно тяло или тяло с обикновен текст. Отговорите 401 и 403 остават транспортни грешки
  (`transport/streamable_http_client.rs`, `legacy_discover_response`,
  редове 412–454).

Режимите се различават само по следващите си действия (`service/client.rs`,
редове 886–964):

- **`Initialize`** никога не изпраща `server/discover`. Той изпълнява `initialize`
  ръкостискането с `ClientConfig` версията.
- **`Discover { preferred_versions }`** връща грешката на партньор с остарял протокол:
  „Режимът Discover не преминава към резервен вариант“ (ред 902). Няма вградено изчакване
  и затова продължава да чака партньор, който не отговаря.
- **`Auto { preferred_versions, legacy_version }`** изпълнява `initialize` след отговор от стар партньор. Ако това не успее, връща
  заедно с двете `LegacyFallbackFailed` грешки
  редове 924–937 (. Освен това преминава към резервен вариант, ако партньорът не отговори в рамките на)10 секунди
  , ред 764 (`DEFAULT_AUTO_DISCOVER_TIMEOUT`, след което игнорира)закъснял отговор на Discover
  редове 939–951 (. Резервният вариант)използва `initialize` ако е
  `legacy_version` , в противен случай използва `Some`версията `ClientConfig` редове 926–928 и 941–943
  (Версията).

по подразбиране е `ClientConfig` , което е `ProtocolVersion::LATEST`, редове 156–159 и 176
2026-07-28 (`model.rs`. В тази редакция няма)ръкостискане, затова неприкрепен към версия
резервен вариант изпраща `Auto` със `initialize` . Закрепете я с
`"protocolVersion": "2026-07-28"`, ред 201
`legacy_version: Some(ProtocolVersion::LATEST_WITH_INITIALIZE)` (2025-11-25,
`model.rs`. Изчакването от 10 секунди не може да се конфигурира чрез)ред 862
`serve_with_lifecycle` (Измерен избор).

### Пуснахме всеки режим срещу фиксираните партньори на урока с

примера от `lifecycle`
решението на Rust за ядро без състояние
[Първите пет реда използват](../../17-stateless-core/solution/rust/README.md).
. Редовете за HTTP `legacy_peer.py --discover-error <reply>`използват
. Датата е редакцията, която `http_peer.py --discover-status <status>`е върнала отговор; всичко друго е грешка при стартиране.
даде същия резултат със закреплена версия и без нея `peer_info().protocol_version` Отговор от партньора
Няма резултат след 20 s `Auto` 2025-11-25 след 10 s
`legacy_version`.

| HTTP 400, празно тяло | `Initialize` | `Discover` | `Auto` |
| --- | --- | --- | --- |
| `method-not-found` | 2025-11-25 | `-32601` | 2025-11-25 |
| `invalid-params` | 2025-11-25 | `-32602` | 2025-11-25 |
| `implementation-defined` | 2025-11-25 | `-32000` | 2025-11-25 |
| `empty-result` | 2025-11-25 | `ExpectedInitResult` | `ExpectedInitResult` |
| `silent` | 2025-11-25 | HTTP 401 | HTTP 403 |
| Rust сървър 17 | 2025-11-25 | `-32600` | 2025-11-25 |
| Закрепването има значение при обмена по мрежата, не в тази таблица. При преминаване към резервен вариант, неприкрепен към версия | 2025-11-25 | `AuthRequired` | `AuthRequired` |
| изпраща | 2025-11-25 | `InsufficientScope` | `InsufficientScope` |
| `modern_peer.py` | 2025-11-25 | 2026-07-28 | 2026-07-28 |
| със | `-32022` | 2026-07-28 | 2026-07-28 |

, а закрепеният `Auto`
изпраща 2025-11-25. `initialize` Какво означава това за вашия клиент: `"protocolVersion": "2026-07-28"`преминава към по-стара версия при всяка грешка, наподобяваща грешка от стар протокол, включително `Auto`
и

, както и при бавен партньор. След стартиране проверете

- `Auto` и записвайте в журнала или отказвайте понижаване на версията. `-32602` не понижава версията при HTTP 401 или 403, така че междинен слой за удостоверяване не може да го принуди
  `-32000`да използва старото ръкостискане.
  `peer_info().protocol_version` никога не понижава версията, но не изтича времето за изчакване при мълчалив партньор.
- `Auto` Обвийте
  в
- `Discover` Клиент
  не може да достигне сървър, който поддържа само 2026-07-28. `serve_with_lifecycle` Съществуващият Rust HTTP клиент използва Discover `tokio::time::timeout`.
- в урок 06 извиква `Initialize` със

## чрез

[`calculator-httpclient`](../../../../../03-GettingStarted/06-http-streaming/solution/rust/calculator-httpclient/src/main.rs)
редове 20–27 `serve_with_lifecycle` . Той отпечатва избраната
`ClientLifecycleMode::Discover { preferred_versions: vec![V_2026_07_28] }`
редакция от `StreamableHttpClientTransport` (редове 32 и 40). Неговото
извикване `peer_info()` (редове 14–18)не влияе на избора на Discover.
`with_protocol_version(V_2026_07_28)` Тъй като в нито един случай няма резервен вариант, клиентът се проваля при всички партньори със стар протокол. При (той завършва с) за празен 400,
за

401 и
`http_peer.py`за 403. Тестът му за бърза проверка потвърждава, че заявките `-32600` са `AuthRequired` , след това
, със `InsufficientScope` , за всяка заявка
, и без `server/discover`, `tools/list`Типове отговори, съобразени с MRTR `tools/call`Сървърът
`Mcp-Method`, `Mcp-Protocol-Version: 2026-07-28`връща `_meta`, а не
`Mcp-Session-Id`.

## , ред 639

- **и.** `ServerHandler::call_tool` връщат `CallToolResponse`и
  `CallToolResult` (`handler/server.rs`редове 511 и 553). `get_prompt` е
  `read_resource` , или `GetPromptResponse` , редове 105–113 `ReadResourceResponse`
  (, и преобразува с). `CallToolResponse` ред 115 `Complete`, `InputRequired`. rmcp изпраща
  `Task` (`model/mrtr.rs`само към партньори с 2026-07-28), редове 86–113 `CallToolResult` Клиентът
  `.into()` (отговаря)на рундовете `input_required` чрез вашия
  (`handler/server.rs`, до).
- **, и.** `RunningService::call_tool` връща окончателен `input_required` , ред 2417;
  , ред 53 `ClientHandler`изпраща един рунд и третира отговор MRTR или Task като неочакван `DEFAULT_MRTR_MAX_ROUNDS` (10)ред 1832
  . За да прегледате необработения отговор, използвайте `CallToolResult` (`service/client.rs`ред 1583
  `model/mrtr.rs`Сървърът от урок 17 връща). `Peer::call_tool` само резултати. Той не упражнява
  или (Дръжте състоянието извън обработчика на отделната заявка)В бележките за изданието rmcp-v3.0.0 се казва: „RMCP създава нов обработчик за всяка
  `call_tool_once` (заявка, затова постоянното състояние трябва да се намира извън обработчика.“ В).

документацията се добавя, че заявките от 2026-07-28 „винаги се `Complete` обслужват без състояние“, независимо от настройката на сесията за стария протокол
`InputRequired` , редове 227–230 `Task`.

## Сървърът от урок 17 държи кошниците си в

а
и клонира тази стойност във всеки обработчик във фабриката за услуги
`StreamableHttpServerConfig` в
Всеки манипулатор е свързан с клиента, който го е създал, така че клиент, който преминава
(`transport/streamable_http_server/tower.rs`между реплики, запазва кошницата си, а другите клиенти не могат да я използват.).

Ниво и разширения `Store` (Rust е на ниво 1 в
`Arc<Mutex<HashMap>>`) списъка на SDK
(`replica_app` На
[`src/lib.rs`](../../../../../03-GettingStarted/17-stateless-core/solution/rust/src/lib.rs)):

```rust
let service = StreamableHttpService::new(
    move || Ok(BasketServer::new(store.clone(), replica)),
    LocalSessionManager::default().into(),
    config,
);
```

страницата за нивата на SDK
се казва, че SDK от ниво 1 „внедряват всяка функция, която не е експериментална“ и че

## „разширенията на протокола

като Tasks и MCP Apps [не са задължителни за нито едно](https://modelcontextprotocol.io/docs/sdk).
ниво“. rmcp 3.12.1 включва типове за [разширението, но този урок не ги тества. Не твърдете, че Rust поддържа разширения](https://modelcontextprotocol.io/community/sdk-tiers)
въз основа на тази карта.
Изпълнете упражнението със стар партньор (Упражнението за стар партньор в Rust) изпълнява тестовете на урока за
стар партньор `io.modelcontextprotocol/tasks`
и модерен партньор спрямо фиксираните Python партньори. От
изпълнете

## и очаквайте 13 успешни теста в четири двоични файла.

Тестовете потвърждават измерванията в таблицата за избора и добавят: [връща грешката на стария партньор след изпращане само на](../solution/rust/README.md) , затова никога не преминава незабелязано към по-стара версия.
не понижава версията при HTTP 401 или 403, така че междинен слой за удостоверяване не може да го принуди/да използва старото ръкостискане.
`03-GettingStarted\20-migrate-legacy-peer\solution\rust`никога не понижава версията, но не изтича времето за изчакване при мълчалив партньор.
`cargo test --locked` Обвийте

в

- **`Discover`** Клиентът
  `server/discover`не може да достигне сървър, който поддържа само 2026-07-28.
- **`Auto`** изпраща `initialize` и избира 2025-11-25 за `-32601`,
  `-32602`, `-32000`, празен HTTP 400 и 10 секунди мълчание. Освен това
  преминава към `-32010` от пробата. Срещу строг съвременен възел това
  завършва с `LegacyFallbackFailed` и двете грешки.
- След `Auto` преминава към резервния вариант, `initialize` няма изчакване по време, затова обвийте стартирането в
  `tokio::time::timeout` и в двата режима.
- rmcp не валидира `structuredContent` спрямо `outputSchema` на
  клиента, затова `try_tool` го прави.

## Изпълнете проверката за съответствие

Използвайте Rust 1.100.1 и Python 3.13.17 с `mcp==2.3.0`. От
`03-GettingStarted\17-stateless-core\solution\rust`:

```powershell
cargo build --locked
cargo test --locked
python -W error ..\..\test_protocol.py -- target\debug\server
python -W error ..\..\test_transcript.py -- target\debug\server
```

Очакван резултат:

- **Cargo:** `4 passed` (юнит тестове) и `2 passed` (`tests/wire.rs`).
- **Протоколен тест:** `Ran 5 tests` и `OK`.
- **Тест на транскрипта:** `Ran 1 test` и `OK`. Тестът възпроизвежда всичките девет стъпки
  от общата транскрипция на протоколния обмен.

За да възпроизведете ред от таблицата за избор, изпълнете `lifecycle` примера с режим
режим (`initialize`, `discover`, `auto`, или `auto-pinned`) и възел:

```powershell
cargo run --locked --quiet --example lifecycle -- auto `
  python ..\..\..\20-migrate-legacy-peer\solution\python\legacy_peer.py `
  --discover-error invalid-params
```

Очаквайте `CONNECTED after 0.2s: protocol 2025-11-25; tools/list -> Ok(1)`. При
`discover`, очаквайте `ERROR after 0.1s: JSON-RPC error: -32602: Invalid request
parameters` и код за изход 1. Времената варират.

За HTTP възел стартирайте `http_peer.py` в един терминал. Той извежда
`Serving http://127.0.0.1:<port>/mcp`. Във втори терминал подайте този URL:

```powershell
python ..\..\..\20-migrate-legacy-peer\solution\python\http_peer.py `
  --discover-status 400
```

```powershell
cargo run --locked --quiet --example lifecycle -- auto `
  http http://127.0.0.1:<port>/mcp
```

За да изпълните smoke теста на клиента от урок 06, от
`03-GettingStarted\06-http-streaming\solution\rust\calculator-httpclient`:

```powershell
cargo test --locked
```

Очаквайте `1 passed` от `tests/smoke.rs`.

Тези проверки обхващат откриването, обвивката на всяка заявка и грешките във версията,
подсказките за кеширане с фиксиран ред на инструментите, дескриптор, обвързан с извикващия между две
реплики, както и избора на жизнения цикъл спрямо замразени възли. Те не обхващат
MRTR `input_required` рундове, `subscriptions/listen`, ресурси или каквото и да е
разширение.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от отговорност**:
Този документ е преведен с помощта на AI преводачески услуга [Co-op Translator](https://github.com/Azure/co-op-translator). Въпреки че се стремим към точност, моля имайте предвид, че автоматизираните преводи могат да съдържат грешки или неточности. Оригиналният документ на неговия роден език трябва да се счита за авторитетен източник. За критична информация се препоръчва професионален човешки превод. Ние не носим отговорност за каквито и да е недоразумения или неправилни тълкувания, произтичащи от използването на този превод.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->