# Ядро без състояние на Rust

> Този урок е насочен към [спецификацията на MCP от 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Научете за откриването, метаданните за всяко извикване, явните дескриптори и оторизацията, независима от репликите
с официалния Rust SDK (`rmcp`). Прочетете
[урока и предупреждението за идентичност, валидна само локално](../../README.md) преди да стартирате HTTP
режим. Този порт има същите инструменти, поведение по протокола и тестове като решенията на Python,
TypeScript и C# решения.

## Предварителни изисквания и настройка

Използвайте Rust 1.100.1 (edition 2024, `rust-version = "1.100"`). Crate файлът фиксира версиите на зависимостите
`rmcp = "=3.12.1"`; `Cargo.lock` е включен в хранилището, затова винаги подавайте `--locked`. В
тази директория:

```powershell
cargo build --locked
```

Компилирайте, преди да стартирате клиента: той стартира съседния `server` двоичен файл от
същата `target` папка. Python 3.13.17 с `mcp==2.3.0` е необходим само за
споделените протоколни тестове в [Проверка](#verify).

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
`{"url":"http://127.0.0.1:8017/mcp"}`; подайте `--port 0` за временен порт.

```powershell
cargo run --locked --quiet --bin server -- --http
```

В друг терминал:

```powershell
cargo run --locked --quiet --bin client -- --url http://127.0.0.1:8017/mcp
```

Очаквайте същите редове, с изключение на това, че `Created on A; continued on B` (редът може да бъде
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

Очаквайте `4 passed` (unit) и `2 passed` (`tests/wire.rs`) от Cargo, пет
преминали протоколни теста, един преминал тест на transcript (девет стъпки по протокола)и два
изброени инструмента. Резултатът `tools/call` съдържа `basket_id` и
`"replica": "stdio"`.

Насочете Python тестовите скриптове към компилирания двоичен файл, а не към `cargo run`. Всеки тестов скрипт
изчаква 15 секунди за всеки отговор, а студеното `cargo run` компилиране се брои към
това време за изчакване.

## Какво прави и какво не прави rmcp тук

rmcp 3.12.1 предоставя следното, без допълнителен код в този пример:

- `server/discover` и проверки за всяка заявка. Неподдържана версия `_meta` връща
  ; липсващи метаданни връщат `-32022`, полета за подсказки за кеширане и `-32602`
  (`crates/rmcp/src/handler/server.rs`, `validate_request_meta`).
- `resultType: "complete"`проверка на заглавките `Mcp-Method`/`Mcp-Name`
  Жизненият цикъл на клиента, метаданните за всяка заявка, рундовете MRTR в (`-32020`).
- и стандартните HTTP заглавки.
  `RunningService::call_tool`Loopback
- и `Host` проверки; приемат се само `Origin` и `localhost` източници `127.0.0.1` използващи HTTP.
  Този пример реализира:

Редът на инструментите

- **подрежда инструментите по име.** `ToolRouter::list_all()` , затова
  (`handler/server/router/tool.rs`)е написано ръчно, за да остане `list_tools` преди
  `create_basket` . То задава `add_document`и `ttlMs: 0` Умишлената
  `cacheScope: "private"`.
- **проверка `1900-01-01` При STDIO клиентът заменя.** за една заявка с
  `_meta` . При HTTP той `PeerRequestOptions::with_meta`изпраща POST заявка без обработка: транспортът на SDK добавя
  само за `Mcp-Method` 2026-07-28 или по-нова версия
  Идентичност, реплики и gateway (`transport/streamable_http_client.rs`,
  `build_request_headers`).
- **Междинният софтуер axum налага.** учебните токени и приема само loopback Origins. rmcp копира HTTP заявката
  в контекста на заявката, откъдето обработчикът чете повикващия.
  `Parts` Двете реплики и gateway с циклично разпределение са реализирани с axum, а не с rmcp.
  Дескриптори
- **Хранилището, случайните 24-байтови дескриптори, изтичането след пет минути и.** ограничението от 100 кошници се намират в
  , споделено чрез `Store`Този пример не предоставя ресурси, затова не проверява дали `Arc`.

връща `resources/read`
при липсващ ресурс. Той също не тества резултатите от MRTR, `-32602` ,
`input_required` нито разширението Tasks. rmcp `subscriptions/listen`има типове за всички тях, но този урок не ги проверява.
Бележки за Windows GNU toolchain

### Проверихме с

, защото MSVC toolchain изисква `x86_64-pc-windows-gnu`Visual Studio Build Tools. С GNU toolchain:
Зависимостта

- изисква `windows-link` , за което е необходим асемблер `dlltool`който Rust GNU toolchain не включва. Инструментът
  (`as.exe`) се стартира
  `dlltool` от собствената си папка, а не от `as` , затова копирайте MinGW-w64 `PATH`binutils
  и DLL файловете до него `as.exe` (в) . Повторно изпълнение
  `<toolchain>\lib\rustlib\x86_64-pc-windows-gnu\bin\self-contained`което постави
  само в `as.exe` се провали с `PATH` MinGW `CreateProcess`.
- се проваля при пътища, по-дълги от 260 знака. Ако компилацията `dlltool` съобщава
  , задайте кратък `Can't open def file`, например `CARGO_TARGET_DIR`. Тогава двоичните файлове ще бъдат там, вместо в
  `C:\t`Тези стъпки важат само за Windows GNU toolchain. Компилациите за Linux, macOS и MSVC `target\debug`.

не бяха изпълнени за този пример.
Разлики при миграцията

## Това са промените от сървър и клиент с rmcp 2.x от периода около 2025-11-25 към този

пример от 2026-07-28. rmcp 3.0.0 беше първата версия с поддръжка на 2026-07-28.
Стартиране на клиента

- **В rmcp 2.x,.** изпълнява `client_config.serve(transport)` , а след това
  `initialize`. Този клиент извиква `notifications/initialized`с
  `serve_with_lifecycle` Той изпраща
  `ClientLifecycleMode::Discover { preferred_versions: vec![V_2026_07_28] }`.
  и избира първата предпочитана версия, която `server/discover` сървърът посочва.
  Handshake
- **Сесията от 2025-11-25 се договаря веднъж. Във версията 2026-07-28 няма.** handshake. Този сървър посочва само 2026-07-28, затова rmcp отхвърля остарял
  с
  `initialize` Метаданни на заявката `-32022`.
- **Във версията 2025-11-25 сесията съдържа версията и.** възможностите. Сега всяка заявка носи
  версията на протокола, `_meta` информацията за клиента и възможностите на клиента. Сървърът отхвърля неподдържана
  версия
  или липсващи полета (`-32022`) HTTP (`-32602`).
- **Сървърите от 2025-11-25 използват.** , GET поток и `Mcp-Session-Id`. Този сървър не изпраща заглавка за сесия. Използва
  `with_stateful_mode`преименувано от
  `with_legacy_session_mode(false)` (и `with_stateful_mode`) Състояние на сървъра
  `with_stateless_protocol_metadata_required(true)`.
- **Преди състоянието на обработчика се запазваше за времето на сесията. При HTTP rmcp.** вече създава нов обработчик за всяка заявка, затова хранилището на кошниците се намира извън
  него.
  Резултати от инструментите
- **преди връщаше.** `call_tool` . Сега `CallToolResult`връща резултата, съвместим с MRTR, и
  преобразува `CallToolResponse`; `.into()` Политика за версията
  `CallToolResult`.
- **Преди версията беше неявна. Сега.** и
  `supported_protocol_versions()` посочват 2026-07-28. Клиентът използва `get_info().with_protocol_version(...)`
  , а не `Discover`, така че остарял peer `Auto`е грешка, а не тихо понижаване на версията.
  За това как

и `Discover` избират протокол, вижте `Auto` картата за миграция на Rust
[. За да](../../../20-migrate-legacy-peer/cards/rust.md)сравните режимите сами, стартирайте
примера срещу peer: `lifecycle` Очаквайте

```powershell
cargo run --locked --quiet --example lifecycle -- discover target\debug\server
```

. Режимите `CONNECTED after ...: protocol 2026-07-28; tools/list -> Ok(2)`са
и `initialize`, `discover`, `auto`. За HTTP `auto-pinned`peer подайте
вместо команда. `http <url>` Източници:

Бележки към изданието rmcp-v3.0.0

- [и](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0)
  Ръководството за миграция на RMCP 3.0 [Изданието rmcp-v3.12.1](https://github.com/modelcontextprotocol/rust-sdk/discussions/969)
- [и неговия](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.12.1)
  changelog [Спецификацията](https://github.com/modelcontextprotocol/rust-sdk/blob/rmcp-v3.12.1/crates/rmcp/CHANGELOG.md)
- changelog [жизнения цикъл](https://modelcontextprotocol.io/specification/2026-07-28/changelog),
  [и](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle),
  транспорта Streamable HTTP [HTTP транспортът](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от отговорност**:
Този документ е преведен с помощта на AI преводачески услуга [Co-op Translator](https://github.com/Azure/co-op-translator). Въпреки че се стремим към точност, моля имайте предвид, че автоматизираните преводи могат да съдържат грешки или неточности. Оригиналният документ на неговия роден език трябва да се счита за авторитетен източник. За критична информация се препоръчва професионален човешки превод. Ние не носим отговорност за каквито и да е недоразумения или неправилни тълкувания, произтичащи от използването на този превод.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->