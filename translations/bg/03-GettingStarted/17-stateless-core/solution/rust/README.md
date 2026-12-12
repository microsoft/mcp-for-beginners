# Безсъстоячно ядро на Rust

> Този урок е насочен към [спецификацията на MCP от 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Научете откриването, метаданните за всяко извикване, явните дескриптори и удостоверяването между реплики с
официалния Rust SDK (`rmcp`). Прочетете
[урока и предупреждението за идентичност, валидна само локално](../../README.md) преди да стартирате HTTP
режим. Този порт има същите инструменти, поведение по протокола и тестове като версиите на Python,
TypeScript и C# решенията.

## Предварителни изисквания и настройка

Използвайте Rust 1.100.1 (edition 2024, `rust-version = "1.100"`). Пакетът фиксира
`rmcp = "=3.12.1"`; `Cargo.lock` е комитиран, затова винаги подавайте `--locked`. В
тази директория:

```powershell
cargo build --locked
```

Компилирайте преди да стартирате клиента: той стартира съседния `server` двоичен файл от
същата `target` папка. Python 3.13.17 с `mcp==2.3.0` е необходим само за
споделените тестове на протокола в [Проверка](#verify).

## Стартирайте

```powershell
cargo run --locked --quiet --bin client
```

Очакван изход:

```text
Selected 2026-07-28 with server/discover
Unsupported version rejected: -32022
Discovered 2026-07-28: complete
Cache hints: ttlMs=0, cacheScope=private
Created on stdio; continued on stdio
Documents: guide
```

За HTTP оставете този сървър да работи. Той извежда
`{"url":"http://127.0.0.1:8017/mcp"}`; подайте `--port 0` за ефемерен порт.

```powershell
cargo run --locked --quiet --bin server -- --http
```

В друг терминал:

```powershell
cargo run --locked --quiet --bin client -- --url http://127.0.0.1:8017/mcp
```

Очаквайте същите редове, но `Created on A; continued on B` (редът може да бъде
обърнат). Спрете сървъра с Ctrl+C.

## Проверка

Стартирайте ги от тази папка след `cargo build --locked`. В macOS или Linux
използвайте `target/debug/server`.

```powershell
cargo test --locked
python -W error ..\..\test_protocol.py -- target\debug\server
python -W error ..\..\test_transcript.py -- target\debug\server
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern `
  --transport stdio --method tools/list target\debug\server
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern `
  --transport stdio --method tools/call --tool-name create_basket `
  target\debug\server
```

Очаквайте `4 passed` (модулните тестове) и `2 passed` (`tests/wire.rs`) от Cargo, пет
успешни теста на протокола, един успешен тест на транскрипта (девет стъпки по протокола)и два
изброени инструмента. Резултатът `tools/call` съдържа `basket_id` и
`"replica": "stdio"`.

Насочете Python тестовите скриптове към компилирания двоичен файл, а не към `cargo run`. Всеки тестов скрипт
изчаква по 15 секунди за всеки отговор, а студено `cargo run` компилиране се брои в рамките на
това време за изчакване.

## Какво rmcp прави и не прави тук

rmcp 3.12.1 предоставя следното без допълнителен код в този пример:

- `server/discover` и проверки `_meta` за всяка заявка. Неподдържана версия
  връща `-32022`; липсващите метаданни връщат `-32602`
  (`crates/rmcp/src/handler/server.rs`, `validate_request_meta`).
- `resultType: "complete"`, полета за подсказки към кеша и `Mcp-Method`/`Mcp-Name`
  проверка на заглавките (`-32020`).
- Жизненият цикъл на клиента, метаданните за всяка заявка, рундовете MRTR в
  `RunningService::call_tool`и стандартните HTTP заглавки.
- Проверки за loopback `Host` и `Origin` ; приемат се само `localhost` и `127.0.0.1` източници
  с HTTP.

Този пример реализира:

- **Подредба на инструментите.** `ToolRouter::list_all()` сортира инструментите по име
  (`handler/server/router/tool.rs`), затова `list_tools` е написан на ръка, за да запази
  `create_basket` преди `add_document`. Задава `ttlMs: 0` и
  `cacheScope: "private"`.
- **Умишлената `1900-01-01` проба.** При STDIO клиентът замества
  `_meta` за една заявка с `PeerRequestOptions::with_meta`. При HTTP той
  изпраща необработен POST: транспортът на SDK добавя `Mcp-Method` само за
  2026-07-28 или по-нова версия (`transport/streamable_http_client.rs`,
  `build_request_headers`).
- **Идентичност, реплики и шлюзът.** Междинният софтуер axum налага
  учебните токени и приема само loopback Origins. rmcp копира HTTP заявката
  `Parts` в контекста на заявката — така обработчикът чете кой е извикващият.
  Двете реплики и шлюзът с циклично разпределение са реализирани с axum, а не с rmcp.
- **Дескриптори.** Хранилището, случайните дескриптори с дължина 24 байта, срокът на валидност от пет минути и
  ограничението от 100 кошници се намират в `Store`, споделено чрез `Arc`.

Този пример не предоставя ресурси, затова не проверява, че `resources/read`
връща `-32602` при липсващ ресурс. Той също не упражнява резултатите от MRTR
`input_required` , `subscriptions/listen`или разширението Tasks. rmcp
има типове за всички тях, но този урок не ги проверява.

### Бележки за инструменталната верига Windows GNU

Валидирахме с `x86_64-pc-windows-gnu`, тъй като инструменталната верига MSVC изисква
Visual Studio Build Tools. С инструменталната верига GNU:

- Зависимостта `windows-link` изисква `dlltool`, която изисква асемблер
  (`as.exe`) който не се доставя с инструменталната верига Rust GNU. Инструментът на веригата
  `dlltool` се стартира `as` от собствената си папка, а не от `PATH`, затова копирайте MinGW-w64
  binutils `as.exe` (и DLL файловете до него) в
  `<toolchain>\lib\rustlib\x86_64-pc-windows-gnu\bin\self-contained`. Повторен опит
  при който беше поставен `as.exe` само в `PATH` се провали с `CreateProcess`.
- MinGW `dlltool` се проваля при пътища, по-дълги от 260 знака. Ако компилацията
  съобщи `Can't open def file`, задайте кратък `CARGO_TARGET_DIR`, например
  `C:\t`. Тогава двоичните файлове ще се намират там, а не в `target\debug`.

Тези стъпки важат само за инструменталната верига Windows GNU. Компилациите за Linux, macOS и MSVC
не бяха изпълнени за този пример.

## Разлики при миграцията

Това са промените при преминаването от сървър и клиент rmcp 2.x от периода около 2025-11-25 към този
пример от 2026-07-28. rmcp 3.0.0 беше първата версия с поддръжка за 2026-07-28.

- **Стартиране на клиента.** В rmcp 2.x `client_config.serve(transport)` се изпълнява
  `initialize`, след което `notifications/initialized`. Този клиент извиква
  `serve_with_lifecycle` с
  `ClientLifecycleMode::Discover { preferred_versions: vec![V_2026_07_28] }`.
  Изпраща `server/discover` и избира първата предпочитана версия, която
  сървърът посочва.
- **Ръкостискане.** Сесията от 2025-11-25 се договаря еднократно. При 2026-07-28 няма
  ръкостискане. Този сървър посочва само 2026-07-28, затова rmcp отхвърля наследен
  `initialize` със `-32022`.
- **Метаданни на заявката.** При 2025-11-25 сесията носи версията и
  възможностите. Сега всяка заявка носи `_meta` с версията на протокола,
  информацията за клиента и възможностите на клиента. Сървърът отхвърля неподдържана
  версия (`-32022`) или липсващи полета (`-32602`).
- **HTTP.** Сървърите от 2025-11-25 използват `Mcp-Session-Id`, поток GET и
  `with_stateful_mode`. Този сървър не изпраща заглавка за сесия. Той използва
  `with_legacy_session_mode(false)` (преименувано от `with_stateful_mode`) и
  `with_stateless_protocol_metadata_required(true)`.
- **Състояние на сървъра.** Състоянието на обработчика преди съществуваше само за една сесия. При HTTP rmcp
  сега създава нов обработчик за всяка заявка, затова хранилището на кошниците се намира извън
  него.
- **Резултати от инструментите.** `call_tool` преди връщаше `CallToolResult`. Сега
  връща резултата, съобразен с MRTR `CallToolResponse`; `.into()` преобразува
  `CallToolResult`.
- **Политика за версиите.** Преди версията се подразбираше. Сега
  `supported_protocol_versions()` и `get_info().with_protocol_version(...)`
  посочват 2026-07-28. Клиентът използва `Discover`, а не `Auto`, затова наследен партньор
  е грешка, а не неуспешен опит за връщане към по-стара версия.

За информация как `Discover` и `Auto` избират протокол, вижте
[картата за миграция на Rust](../../../20-migrate-legacy-peer/cards/rust.md). За да
сравните режимите сами, стартирайте `lifecycle` примера спрямо партньор:

```powershell
cargo run --locked --quiet --example lifecycle -- discover target\debug\server
```

Очаквайте `CONNECTED after ...: protocol 2026-07-28; tools/list -> Ok(2)`. Режимите
са `initialize`, `discover`, `auto`и `auto-pinned`. За HTTP
партньор подайте `http <url>` вместо команда.

Източници:

- [Бележки към версията rmcp-v3.0.0](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0)
  и [Ръководството за миграция към RMCP 3.0](https://github.com/modelcontextprotocol/rust-sdk/discussions/969)
- [Версия rmcp-v3.12.1](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.12.1)
  и нейния [списък с промени](https://github.com/modelcontextprotocol/rust-sdk/blob/rmcp-v3.12.1/crates/rmcp/CHANGELOG.md)
- Спецификацията [списък с промени](https://modelcontextprotocol.io/specification/2026-07-28/changelog),
  [жизнен цикъл](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle),
  и [транспортът Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от отговорност**:
Този документ е преведен с помощта на AI преводачески услуга [Co-op Translator](https://github.com/Azure/co-op-translator). Въпреки че се стремим към точност, моля имайте предвид, че автоматизираните преводи могат да съдържат грешки или неточности. Оригиналният документ на неговия роден език трябва да се счита за авторитетен източник. За критична информация се препоръчва професионален човешки превод. Ние не носим отговорност за каквито и да е недоразумения или неправилни тълкувания, произтичащи от използването на този превод.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->