# Карта за миграция към Rust

> Този урок е насочен към [спецификацията на MCP от 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Използвайте тази карта, за да мигрирате Rust MCP peer от ревизията от 2025-11-25 към
2026-07-28 с официалния SDK, `rmcp` 3.12.1. В нея се разглежда как клиентът
избира ревизия, типовете отговори, съобразени с MRTR, и къде се намира състоянието
на сървъра. Няма упражнения за разширения.

Връзките към изходния код сочат към
[`rmcp-v3.12.1` тага](https://github.com/modelcontextprotocol/rust-sdk/tree/rmcp-v3.12.1/crates/rmcp/src).
Пътищата са относителни към `crates/rmcp/src`.

## Изберете началната точка

- **Клиентът.** `ServiceExt::serve` все още използва наследения метод `initialize`
  ръкостискане (`service/client.rs`, ред 746). За да използвате 2026-07-28, извикайте
  `ClientServiceExt::serve_with_lifecycle` (ред 768) с
  `ClientLifecycleMode` (редове 749–762). В
  [бележките по изданието rmcp-v3.0.0](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0)
  се посочва, че клиентите „се включват в този жизнен цикъл с `serve_with_lifecycle` и
  `ClientLifecycleMode::Discover` или `Auto`".
- **Сървърът..** Върнете поддържаните от вас версии от
  `ServerHandler::supported_protocol_versions`. Ако списъкът не съдържа версия
  при ръкостискане, rmcp отхвърля `initialize` с `-32022`
  (`service/server.rs`, `negotiate_protocol_version`, редове 478–505). При
  HTTP използвайте `StreamableHttpServerConfig::with_legacy_session_mode(false)`
  (преименувано от `with_stateful_mode` в
  [#999](https://github.com/modelcontextprotocol/rust-sdk/pull/999)).

## Как Discover и Auto избират ревизия

И двата режима първо изпращат `server/discover` чрез `discover_startup`
(`service/client.rs`, редове 1070–1190):

- Полето `_meta` на заявката именува всеки елемент от `preferred_versions` последователно.
  Версията в `ClientConfig::with_protocol_version` не се използва тук.
- При `DiscoverResult`rmcp избира първата предпочитана версия, която
  сървърът посочва (`select_protocol_version`, ред 326). Ако няма съвпадение, той
  връща `NoCompatibleProtocolVersion` (ред 1126). Празен
  `preferred_versions` връща `NoPreferredProtocolVersion` (ред 1083).
- При `-32022`rmcp опитва отново със следващата предпочитана версия, посочена от грешката в
  `data.supported` списъка, или връща `NoCompatibleProtocolVersion`
  (ред 1169).
- Успешен отговор, който не е `DiscoverResult`, например `{}`, връща
  `ExpectedInitResult` (ред 1143). Нито един от двата режима не преминава към резервен вариант.
- Всяка друга съпоставена JSON-RPC грешка означава, че peer е наследен (ред 1187),
  с изключение на `-32021` и `-32020`, които са съвременни откази
  (`is_modern_rejection_code`, ред 973). Транспортните грешки се връщат, а не се
  третират като признак за наследен peer.
- При Streamable HTTP отговор 4xx на `server/discover` се превръща в съпоставена
  JSON-RPC грешка. rmcp запазва собствената грешка на сървъра или генерира `-32600`
  при празно тяло или тяло с обикновен текст. 401 и 403 остават транспортни грешки
  (`transport/streamable_http_client.rs`, `legacy_discover_response`,
  редове 412–454).

Режимите се различават само по следващото действие (`service/client.rs`,
редове 886–964):

- **`Initialize`** никога не изпраща `server/discover`. Той изпълнява `initialize`
  ръкостискане с `ClientConfig` версията.
- **`Discover { preferred_versions }`** връща грешката на наследен peer:
  „Режимът Discover не преминава към резервен вариант“ (ред 902). Вградено изчакване няма,
  затова той продължава да чака, ако peer не отговаря.
- **`Auto { preferred_versions, legacy_version }`** изпълнява `initialize` след
  наследен отговор. Ако това не успее, връща `LegacyFallbackFailed` с двете
  грешки (редове 924–937). Също така преминава към резервен вариант, ако peer не отговори в рамките на
  10 секунди (`DEFAULT_AUTO_DISCOVER_TIMEOUT`, ред 764), след което игнорира
  закъснелия отговор на Discover (редове 939–951). Резервният вариант `initialize` използва
  `legacy_version` ако е `Some`, иначе използва `ClientConfig` версията
  (редове 926–928 и 941–943).

Версията `ClientConfig` по подразбиране е `ProtocolVersion::LATEST`, което е
2026-07-28 (`model.rs`, редове 156–159 и 176). Тази ревизия няма
ръкостискане, затова неприкрепен `Auto` резервен вариант изпраща `initialize` с
`"protocolVersion": "2026-07-28"`. Фиксирайте версията с
`legacy_version: Some(ProtocolVersion::LATEST_WITH_INITIALIZE)` (2025-11-25,
`model.rs`, ред 201). Изчакването от 10 секунди не може да се конфигурира чрез
`serve_with_lifecycle` (ред 862).

### Измерване на избора

Изпълнихме всеки режим спрямо замразените peer-и от урока, като използвахме `lifecycle`
примера в
[решението за безсъстоянието Rust core](../../17-stateless-core/solution/rust/README.md).
Първите пет реда използват `legacy_peer.py --discover-error <reply>`. HTTP
редовете използват `http_peer.py --discover-status <status>`. Датата е ревизията, която
е `peer_info().protocol_version` съобщила; всичко останало е грешката при стартиране.
доведе до същия резултат със или без фиксирана версия `Auto` доведе до същия резултат със или без фиксирана версия
`legacy_version`.

| Отговор на peer | `Initialize` | `Discover` | `Auto` |
| --- | --- | --- | --- |
| `method-not-found` | 2025-11-25 | `-32601` | 2025-11-25 |
| `invalid-params` | 2025-11-25 | `-32602` | 2025-11-25 |
| `implementation-defined` | 2025-11-25 | `-32000` | 2025-11-25 |
| `empty-result` | 2025-11-25 | `ExpectedInitResult` | `ExpectedInitResult` |
| `silent` | 2025-11-25 | Няма резултат след 20 сек. | 2025-11-25 след 10 сек. |
| HTTP 400, празно тяло | 2025-11-25 | `-32600` | 2025-11-25 |
| HTTP 401 | 2025-11-25 | `AuthRequired` | `AuthRequired` |
| HTTP 403 | 2025-11-25 | `InsufficientScope` | `InsufficientScope` |
| `modern_peer.py` | 2025-11-25 | 2026-07-28 | 2026-07-28 |
| Сървър Rust 17 | `-32022` | 2026-07-28 | 2026-07-28 |

Фиксирането на версията има значение за обмена по мрежата, но не и за тази таблица. При преминаване към резервен вариант неприкрепеният `Auto`
изпраща `initialize` с `"protocolVersion": "2026-07-28"`, а фиксираният `Auto`
изпраща 2025-11-25.

Какво означава това за вашия клиент:

- `Auto` преминава към по-стара версия при всяка грешка, наподобяваща наследена, включително `-32602` и
  `-32000`, както и при бавен peer. След стартирането проверявайте
  `peer_info().protocol_version` и записвайте в журнала понижаването на версията или го отказвайте.
- `Auto` не преминава към по-стара версия при HTTP 401 или 403, затова прокси за удостоверяване не може да го принуди
  да използва наследено ръкостискане.
- `Discover` никога не преминава към по-стара версия, но няма и изчакване за peer, който не отговаря.
  Оградете `serve_with_lifecycle` с `tokio::time::timeout`.
- Клиент `Initialize` не може да достигне сървър, поддържащ само 2026-07-28.

## Съществуващият HTTP клиент на Rust използва Discover

[`calculator-httpclient`](../../../../../03-GettingStarted/06-http-streaming/solution/rust/calculator-httpclient/src/main.rs)
в урок 06 извиква `serve_with_lifecycle` с
`ClientLifecycleMode::Discover { preferred_versions: vec![V_2026_07_28] }`
над `StreamableHttpClientTransport` (редове 20–27). Той извежда избраната
ревизия от `peer_info()` (редове 32 и 40). Извикването му
`with_protocol_version(V_2026_07_28)` на (редове 14–18) не влияе на
избора на Discover.

Тъй като няма резервен вариант, той се проваля при всички наследени peer-и. При
`http_peer.py`излиза с код `-32600` за празен отговор 400, `AuthRequired` за
401 и `InsufficientScope` за 403. Тестът за бърза проверка потвърждава, че заявките
са `server/discover`, `tools/list`, после `tools/call`, с
`Mcp-Method`, `Mcp-Protocol-Version: 2026-07-28`, на всяка заявка `_meta`, и без
`Mcp-Session-Id`.

## Типове отговори, съобразени с MRTR

- **Сървърът.** `ServerHandler::call_tool` връща `CallToolResponse`, а не
  `CallToolResult` (`handler/server.rs`, ред 639). `get_prompt` и
  `read_resource` връщат `GetPromptResponse` и `ReadResourceResponse`
  (редове 511 и 553). `CallToolResponse` е `Complete`, `InputRequired`, или
  `Task` (`model/mrtr.rs`, редове 105–113), и `CallToolResult` преобразува с
  `.into()` (ред 115). rmcp изпраща `input_required` само към peer-и с 2026-07-28
  (`handler/server.rs`, редове 86–113).
- **Клиентът.** `RunningService::call_tool` отговаря на `input_required` обиколки
  чрез вашия `ClientHandler`, до `DEFAULT_MRTR_MAX_ROUNDS` (10), и
  връща окончателен `CallToolResult` (`service/client.rs`, ред 2417;
  `model/mrtr.rs`, ред 53). `Peer::call_tool` изпраща една обиколка и третира отговор
  MRTR или задача като неочакван (ред 1832). За да прегледате суровия отговор, използвайте
  `call_tool_once` (ред 1583).

Сървърът от урок 17 връща само `Complete` резултати. Той не упражнява
`InputRequired` или `Task`.

## Съхранявайте състоянието извън обработчика на отделна заявка

В бележките по изданието rmcp-v3.0.0 се казва: „RMCP създава нов обработчик за всяка
заявка, затова постоянното състояние трябва да се намира извън обработчика.“ В
`StreamableHttpServerConfig` документацията се добавя, че заявките от 2026-07-28 „винаги се
обслужват без състояние“, независимо от настройката за наследена сесия
(`transport/streamable_http_server/tower.rs`, редове 227–230).

Сървърът от урок 17 съхранява кошниците си в `Store` (а
`Arc<Mutex<HashMap>>`) и го клонира във всеки обработчик във фабриката на услугата
(`replica_app` в
[`src/lib.rs`](../../../../../03-GettingStarted/17-stateless-core/solution/rust/src/lib.rs)):

```rust
let service = StreamableHttpService::new(
    move || Ok(BasketServer::new(store.clone(), replica)),
    LocalSessionManager::default().into(),
    config,
);
```

Всеки обект за обработка е обвързан с клиента, който го е създал, затова клиент, който се премества
между реплики, запазва кошницата си, а другите клиенти не могат да я използват.

## Нива и разширения

Rust е от ниво 1 в [списъка със SDK](https://modelcontextprotocol.io/docs/sdk).
На [страницата за нивата на SDK](https://modelcontextprotocol.io/community/sdk-tiers)
се посочва, че SDK от ниво 1 „реализират всички неекспериментални функции“ и че
„разширенията на протокола (като Tasks и MCP Apps) не са задължителни за нито едно
ниво“. rmcp 3.12.1 има типове за разширението `io.modelcontextprotocol/tasks`
, но този урок не ги тества. Не твърдете, че Rust поддържа разширението
въз основа на тази карта.

## Изпълнете упражнението с наследен peer

Упражнението за наследени peer-и на [Rust](../solution/rust/README.md) изпълнява тестовете на урока за
наследени peer-и/и съвременни peer-и спрямо замразените Python peer-и. От
`03-GettingStarted\20-migrate-legacy-peer\solution\rust`изпълнете
`cargo test --locked` и очаквайте 13 успешни теста в четири двоични файла.

Тестовете потвърждават измерената таблица за избора и добавят следното:

- **`Discover`** връща грешката на наследения peer, след като изпрати само
  `server/discover`, така че никога не преминава към по-стара версия безшумно.
- **`Auto`** изпраща `initialize` и избира 2025-11-25 за `-32601`,
  `-32602`, `-32000`, празен HTTP 400 и 10 секунди мълчание. Освен това
  използва като резервен вариант `-32010` от пробата. Срещу строг съвременен peer това
  завършва с `LegacyFallbackFailed` и двете грешки.
- След като `Auto` премине към резервен вариант, `initialize` няма зададено време за изчакване, затова обвийте стартирането в
  `tokio::time::timeout` и в двата режима.
- rmcp не валидира `structuredContent` спрямо `outputSchema` на
  клиента, затова упражнението `try_tool` го прави.

## Изпълнете проверката за съответствие

Използвайте Rust 1.100.1 и Python 3.13.17 с `mcp==2.3.0`. От
`03-GettingStarted\17-stateless-core\solution\rust`:

```powershell
cargo build --locked
cargo test --locked
python -W error ..\..\test_protocol.py -- target\debug\server
python -W error ..\..\test_transcript.py -- target\debug\server
```

Очаквайте:

- **Cargo:** `4 passed` (модулни тестове) и `2 passed` (`tests/wire.rs`).
- **Тест на протокола:** `Ran 5 tests` и `OK`.
- **Тест на транскрипта:** `Ran 1 test` и `OK`. Тестът възпроизвежда всичките девет стъпки
  от споделения мрежов транскрипт.

За да възпроизведете ред от таблицата за избор, стартирайте `lifecycle` примера с
режим (`initialize`, `discover`, `auto`, или `auto-pinned`) и peer:

```powershell
cargo run --locked --quiet --example lifecycle -- auto `
  python ..\..\..\20-migrate-legacy-peer\solution\python\legacy_peer.py `
  --discover-error invalid-params
```

Очаквайте `CONNECTED after 0.2s: protocol 2025-11-25; tools/list -> Ok(1)`. При
`discover`, очаквайте `ERROR after 0.1s: JSON-RPC error: -32602: Invalid request
parameters` и код за изход 1. Времетраенето варира.

За HTTP peer стартирайте `http_peer.py` в единия терминал. Той извежда
`Serving http://127.0.0.1:<port>/mcp`. Във втория терминал подайте този URL:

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

Тези проверки обхващат откриването, обвивката на всяка заявка и грешките във версиите,
подсказките за кеширане с фиксиран ред на инструментите, дескриптор, обвързан с извикващия през две
реплики, както и избора на жизнения цикъл спрямо замразени peer-и. Те не обхващат
MRTR `input_required` рунда, `subscriptions/listen`, ресурси или каквото и да е
разширение.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от отговорност**:
Този документ е преведен с помощта на AI преводачески услуга [Co-op Translator](https://github.com/Azure/co-op-translator). Въпреки че се стремим към точност, моля имайте предвид, че автоматизираните преводи могат да съдържат грешки или неточности. Оригиналният документ на неговия роден език трябва да се счита за авторитетен източник. За критична информация се препоръчва професионален човешки превод. Ние не носим отговорност за каквито и да е недоразумения или неправилни тълкувания, произтичащи от използването на този превод.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->