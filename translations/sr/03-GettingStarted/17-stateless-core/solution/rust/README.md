# Бездржавно језгро у Rust-у

> Ова лекција прати [MCP спецификацију 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Научите откривање, метаподатке по позиву, експлицитне ручке и ауторизацију
између реплика уз званични Rust SDK (`rmcp`). Прочитајте
[лекцију и упозорење о идентитету само на локалној машини](../../README.md) пре покретања HTTP
режима. Ова верзија има исте алате, понашање на жици и тестове као Python,
TypeScript и C# решења.

## Предуслови и подешавање

Користите Rust 1.100.1 (издање 2024, `rust-version = "1.100"`). У crate-у је фиксирана верзија
`rmcp = "=3.12.1"`; `Cargo.lock` је предата у репозиторијум, зато увек проследите `--locked`. У
овом директоријуму:

```powershell
cargo build --locked
```

Изградите програм пре покретања клијента: он покреће суседни `server` бинарни фајл из
истог `target` директоријума. Python 3.13.17 са `mcp==2.3.0` потребан је само за
заједничке тестове протокола у [Провера](#verify).

## Покрените

```powershell
cargo run --locked --quiet --bin client
```

Очекивани излаз:

```text
Selected 2026-07-28 with server/discover
Unsupported version rejected: -32022
Discovered 2026-07-28: complete
Cache hints: ttlMs=0, cacheScope=private
Created on stdio; continued on stdio
Documents: guide
```

За HTTP, оставите овај сервер покренут. Исписује
`{"url":"http://127.0.0.1:8017/mcp"}`; проследите `--port 0` за привремени порт.

```powershell
cargo run --locked --quiet --bin server -- --http
```

У другом терминалу:

```powershell
cargo run --locked --quiet --bin client -- --url http://127.0.0.1:8017/mcp
```

Очекујте исте редове, осим што редослед може бити `Created on A; continued on B` (обрнут
обрнут). Зауставите сервер помоћу Ctrl+C.

## Провера

Покрените ово из овог директоријума након `cargo build --locked`. На macOS-у или Linux-у,
користите `target/debug/server`.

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

Очекујте `4 passed` (јединичне тестове) и `2 passed` (`tests/wire.rs`) из Cargo-а, пет
успешних тестова протокола, један успешан тест транскрипта (девет корака на жици), и два
наведена алата. Резултат `tools/call` садржи `basket_id` и
`"replica": "stdio"`.

Усмерите Python тестне скрипте на изграђени бинарни фајл, а не на `cargo run`. Свака тестна скрипта
чека 15 секунди на сваки одговор, а хладно `cargo run` компајлирање се урачунава у
то време чекања.

## Шта rmcp овде ради, а шта не ради

rmcp 3.12.1 пружа следеће, без додатног кода у овом примеру:

- `server/discover` и провере `_meta` по сваком захтеву. Неподржана верзија
  враћа `-32022`; недостајући метаподаци враћају `-32602`
  (`crates/rmcp/src/handler/server.rs`, `validate_request_meta`).
- `resultType: "complete"`, поља са наговештајима за кеш и `Mcp-Method`/`Mcp-Name`
  проверу заглавља (`-32020`).
- Животни циклус клијента, метаподатке по сваком захтеву, MRTR рунде у
  `RunningService::call_tool`и стандардна HTTP заглавља.
- Локални loopback `Host` и `Origin` провере; прихватају се само `localhost` и `127.0.0.1` порекла
  која користе HTTP.

Овај пример имплементира:

- **Редослед алата.** `ToolRouter::list_all()` сортира алате по имену
  (`handler/server/router/tool.rs`), па је `list_tools` написан ручно да би се задржао редослед
  `create_basket` испред `add_document`. Поставља `ttlMs: 0` и
  `cacheScope: "private"`.
- **Намерна `1900-01-01` проба.** Преко STDIO-а, клијент за један захтев поставља
  `_meta` уместо `PeerRequestOptions::with_meta`. Преко HTTP-а, он
  шаље сирови POST: транспорт SDK-а додаје `Mcp-Method` само за
  2026-07-28 или новију верзију (`transport/streamable_http_client.rs`,
  `build_request_headers`).
- **Идентитет, реплике и мрежни пролаз.** axum међупрограмски слој примењује
  токене за обуку и прихвата само loopback Origin-е. rmcp копира HTTP захтев
  `Parts` у контекст захтева, одакле руковалац чита податке о позиваоцу.
  Две реплике и мрежни пролаз са кружним распоређивањем користе axum, а не rmcp.
- **Ручке.** Складиште, насумичне ручке од 24 бајта, рок важења од пет минута и
  ограничење од 100 корпи налазе се у `Store`, које деле путем `Arc`.

Овај пример не излаже ресурсе, па не проверава да ли `resources/read`
враћа `-32602` за ресурс који недостаје. Такође не тестира MRTR
`input_required` резултате, `subscriptions/listen`, нити проширење Tasks. rmcp
има типове за све њих, али их ова лекција не проверава.

### Напомене о Windows GNU ланцу алата

Валидирали смо помоћу `x86_64-pc-windows-gnu`, јер је за MSVC ланац алата потребан
Visual Studio Build Tools. Са GNU ланцем алата:

- Зависност `windows-link` захтева `dlltool`, за који је потребан асемблер
  (`as.exe`) који Rust GNU ланац алата не испоручује. Ланац алата
  `dlltool` покреће `as` из сопственог директоријума, а не из `PATH`, зато копирајте MinGW-w64
  binutils `as.exe` (и DLL-ове поред њега) у
  `<toolchain>\lib\rustlib\x86_64-pc-windows-gnu\bin\self-contained`. Поновни покушај
  при ком је смештен `as.exe` само у `PATH` није успео са `CreateProcess`.
- MinGW-ом `dlltool` не ради са путањама дужим од 260 знакова. Ако изградња
  пријави `Can't open def file`, поставите кратак `CARGO_TARGET_DIR`, као што је
  `C:\t`. Бинарни фајлови ће тада бити смештени тамо, уместо у `target\debug`.

Ови кораци важе само за Windows GNU ланац алата. Изградње за Linux, macOS и MSVC
нису покренуте за овај пример.

## Разлике при миграцији

Ово су промене од rmcp 2.x сервера и клијента из периода око 2025-11-25 до овог
примера за 2026-07-28. rmcp 3.0.0 је било прво издање са подршком за 2026-07-28.

- **Покретање клијента.** У rmcp 2.x, `client_config.serve(transport)` покреће
  `initialize`, па затим `notifications/initialized`. Овај клијент позива
  `serve_with_lifecycle` са
  `ClientLifecycleMode::Discover { preferred_versions: vec![V_2026_07_28] }`.
  Шаље `server/discover` и бира прву преферирану верзију коју
  сервер наведе.
- **Руковање у почетној размени.** Сесија од 2025-11-25 преговара се једном. У верзији 2026-07-28 нема
  почетне размене. Овај сервер наводи само 2026-07-28, зато rmcp одбија застарели
  `initialize` са `-32022`.
- **Метаподаци захтева.** У верзији 2025-11-25 сесија садржи верзију и
  могућности. Сада сваки захтев садржи `_meta` са верзијом протокола,
  подацима о клијенту и могућностима клијента. Сервер одбија неподржану
  верзију (`-32022`) или недостајућа поља (`-32602`).
- **HTTP.** Сервери за 2025-11-25 користе `Mcp-Session-Id`, ток GET-а и
  `with_stateful_mode`. Овај сервер не шаље заглавље сесије. Користи
  `with_legacy_session_mode(false)` (преименовано из `with_stateful_mode`) и
  `with_stateless_protocol_metadata_required(true)`.
- **Стање сервера.** Стање руковаоца је раније трајало током сесије. Преко HTTP-а rmcp
  сада прави новог руковаоца за сваки захтев, па се складиште корпи налази ван
  њега.
- **Резултати алата.** `call_tool` раније су враћали `CallToolResult`. Сада враћа
  резултат који узима у обзир MRTR `CallToolResponse`; `.into()` претвара
  `CallToolResult`.
- **Политика верзија.** Верзија је раније била имплицитна. Сада
  `supported_protocol_versions()` и `get_info().with_protocol_version(...)`
  наводе 2026-07-28. Клијент користи `Discover`, а не `Auto`, па је застарели партнер
  грешка, а не непримећено враћање на старију верзију.

О томе како `Discover` и `Auto` бирају протокол, погледајте
[Rust картицу за миграцију](../../../20-migrate-legacy-peer/cards/rust.md). Да бисте
сами упоредили режиме, покрените `lifecycle` пример са партнером:

```powershell
cargo run --locked --quiet --example lifecycle -- discover target\debug\server
```

Очекујте `CONNECTED after ...: protocol 2026-07-28; tools/list -> Ok(2)`. Режими
су `initialize`, `discover`, `auto`, и `auto-pinned`. За HTTP
партнера проследите `http <url>` уместо команде.

Извори:

- [напомене о издању rmcp-v3.0.0](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0)
  и [водич за миграцију RMCP 3.0](https://github.com/modelcontextprotocol/rust-sdk/discussions/969)
- [издање rmcp-v3.12.1](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.12.1)
  и његов [дневник промена](https://github.com/modelcontextprotocol/rust-sdk/blob/rmcp-v3.12.1/crates/rmcp/CHANGELOG.md)
- дневник промена спецификације [дневник промена](https://modelcontextprotocol.io/specification/2026-07-28/changelog),
  [животни циклус](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle),
  и [транспорт Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Изјава о одрицању одговорности**:
Овај документ је преведен коришћењем услуге за аутоматски превод [Co-op Translator](https://github.com/Azure/co-op-translator). Иако тежимо тачности, имајте у виду да аутоматски преводи могу садржати грешке или нетачности. Оригинални документ на његовом изворном језику треба сматрати ауторитативним извором. За критичне информације препоручује се професионални људски превод. Нисмо одговорни за било каква неспоразума или погрешна тумачења која произилазе из коришћења овог превода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->