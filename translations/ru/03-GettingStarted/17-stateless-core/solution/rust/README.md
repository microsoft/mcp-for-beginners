# Ядро на Rust без сохранения состояния

> Этот урок ориентирован на [спецификацию MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Изучите обнаружение, метаданные для каждого вызова, явные дескрипторы и межрепличную
авторизацию с официальным Rust SDK (`rmcp`). Прочитайте
[урок и предупреждение об идентификации только для локального использования](../../README.md) перед запуском в режиме HTTP
. Этот вариант содержит те же инструменты, поведение на уровне протокола и тесты, что и решения на Python,
TypeScript и C# решения.

## Предварительные требования и настройка

Используйте Rust 1.100.1 (редакцию 2024 года, `rust-version = "1.100"`). В крейте зафиксирована версия
`rmcp = "=3.12.1"`; `Cargo.lock` , поэтому всегда передавайте `--locked`. В
этом каталоге:

```powershell
cargo build --locked
```

Соберите проект перед запуском клиента: он запускает соседний `server` бинарный файл из
той же `target` папки. Python 3.13.17 с `mcp==2.3.0` нужен только для
общих тестов протокола в [Проверка](#verify).

## Запустите

```powershell
cargo run --locked --quiet --bin client
```

Ожидаемый вывод:

```text
Selected 2026-07-28 with server/discover
Unsupported version rejected: -32022
Discovered 2026-07-28: complete
Cache hints: ttlMs=0, cacheScope=private
Created on stdio; continued on stdio
Documents: guide
```

Для HTTP оставьте этот сервер запущенным. Он выводит
`{"url":"http://127.0.0.1:8017/mcp"}`; передайте `--port 0` для эфемерного порта.

```powershell
cargo run --locked --quiet --bin server -- --http
```

В другом терминале:

```powershell
cargo run --locked --quiet --bin client -- --url http://127.0.0.1:8017/mcp
```

Ожидайте те же строки, но `Created on A; continued on B` (порядок может быть
обратным). Остановите сервер с помощью Ctrl+C.

## Проверка

Запустите эти команды из этой папки после `cargo build --locked`. В macOS или Linux
используйте `target/debug/server`.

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

Ожидайте `4 passed` (модульных) и `2 passed` (`tests/wire.rs`) от Cargo, пять
успешных тестов протокола, один успешный тест расшифровки сеанса (девять шагов на уровне протокола)и два
перечисленных инструмента. Результат `tools/call` содержит `basket_id` и
`"replica": "stdio"`.

Укажите Python-тестам путь к собранному бинарному файлу, а не к `cargo run`. Каждый тестовый сценарий
ожидает ответ до 15 секунд, и холодная `cargo run` компиляция учитывается в
этом лимите.

## Что rmcp делает здесь, а что нет

rmcp 3.12.1 предоставляет без дополнительного кода в этом примере:

- `server/discover` и проверки `_meta` для каждого запроса. Неподдерживаемая версия
  возвращает `-32022`; при отсутствии метаданных возвращается `-32602`
  (`crates/rmcp/src/handler/server.rs`, `validate_request_meta`).
- `resultType: "complete"`, поля подсказок для кэширования и `Mcp-Method`/`Mcp-Name`
  проверка заголовков (`-32020`).
- жизненный цикл клиента, метаданные для каждого запроса, раунды MRTR в
  `RunningService::call_tool`и стандартные HTTP-заголовки.
- Обратная петля `Host` и `Origin` проверки; принимаются только `localhost` и `127.0.0.1` источники
  с использованием HTTP.

В этом примере реализованы:

- **Порядок инструментов.** `ToolRouter::list_all()` сортирует инструменты по имени
  (`handler/server/router/tool.rs`), поэтому `list_tools` вручную записан, чтобы сохранить
  `create_basket` перед `add_document`. Он задаёт `ttlMs: 0` и
  `cacheScope: "private"`.
- **Преднамеренная `1900-01-01` проверка.** При использовании STDIO клиент переопределяет
  `_meta` для одного запроса на значение `PeerRequestOptions::with_meta`. При использовании HTTP он
  отправляет необработанный POST-запрос: транспорт SDK добавляет `Mcp-Method` только для
  версии 2026-07-28 или новее (`transport/streamable_http_client.rs`,
  `build_request_headers`).
- **Идентификация, реплики и шлюз.** Промежуточное ПО axum обеспечивает соблюдение
  учебных токенов и принимает только источники Origin с адресом loopback. rmcp копирует HTTP-запрос
  `Parts` в контекст запроса, откуда обработчик получает сведения о вызывающей стороне.
  Две реплики и шлюз с циклическим распределением запросов реализованы на axum, а не на rmcp.
- **Дескрипторы.** Хранилище, случайные дескрипторы длиной 24 байта, срок действия пять минут и
  ограничение в 100 корзин находятся в `Store`, используемом совместно через `Arc`.

В этом примере ресурсы не предоставляются, поэтому здесь не проверяется, что `resources/read`
возвращает `-32602` при отсутствии ресурса. Также здесь не проверяются
`input_required` результаты MRTR, `subscriptions/listen`или расширение Tasks. В rmcp
есть типы для всего этого, но в рамках урока они не проверяются.

### Примечания о наборе инструментов Windows GNU

Мы проверяли сборку с помощью `x86_64-pc-windows-gnu`, поскольку для набора инструментов MSVC требуются
Visual Studio Build Tools. При использовании набора инструментов GNU:

- Для зависимости `windows-link` требуется `dlltool`, которому нужен ассемблер
  (`as.exe`) не входящий в состав набора инструментов Rust GNU. Исполняемый файл набора инструментов
  `dlltool` запускается `as` из собственной папки, а не из `PATH`, поэтому скопируйте MinGW-w64
  binutils `as.exe` (и DLL рядом с ним) в
  `<toolchain>\lib\rustlib\x86_64-pc-windows-gnu\bin\self-contained`. Повторная сборка
  с размещением `as.exe` только в `PATH` завершилась ошибкой `CreateProcess`.
- MinGW `dlltool` не работает с путями длиннее 260 символов. Если при сборке появляется сообщение
  об ошибке `Can't open def file`, задайте короткий `CARGO_TARGET_DIR`, например
  `C:\t`. Тогда бинарные файлы будут размещаться там, а не в `target\debug`.

Эти шаги относятся только к набору инструментов Windows GNU. Сборки для Linux, macOS и MSVC
для этого примера не выполнялись.

## Различия при миграции

Ниже перечислены изменения при переходе от сервера и клиента rmcp 2.x эпохи 2025-11-25 к этому
примеру для 2026-07-28. rmcp 3.0.0 — первый выпуск с поддержкой 2026-07-28.

- **Запуск клиента.** В rmcp 2.x `client_config.serve(transport)` выполняется
  `initialize`, затем `notifications/initialized`. Этот клиент вызывает
  `serve_with_lifecycle` с помощью
  `ClientLifecycleMode::Discover { preferred_versions: vec![V_2026_07_28] }`.
  Он отправляет `server/discover` и выбирает первую предпочитаемую версию, которую
  указывает сервер.
- **Согласование параметров.** Сеанс 2025-11-25 согласуется один раз. Для 2026-07-28
  согласование не требуется. Этот сервер указывает только 2026-07-28, поэтому rmcp отклоняет устаревший
  `initialize` вызов с `-32022`.
- **Метаданные запроса.** В версии 2025-11-25 сеанс содержит версию и
  возможности. Теперь каждый запрос передаёт `_meta` версию протокола,
  информацию о клиенте и его возможности. Сервер отклоняет неподдерживаемую
  версию (`-32022`) или отсутствующие поля (`-32602`).
- **HTTP.** Серверы 2025-11-25 используют `Mcp-Session-Id`, поток GET и
  `with_stateful_mode`. Этот сервер не отправляет заголовок сеанса. Он использует
  `with_legacy_session_mode(false)` (переименованный из `with_stateful_mode`) и
  `with_stateless_protocol_metadata_required(true)`.
- **Состояние сервера.** Раньше состояние обработчика сохранялось в течение сеанса. Теперь при работе по HTTP rmcp
  создаёт новый обработчик для каждого запроса, поэтому хранилище корзин находится вне
  него.
- **Результаты инструментов.** `call_tool` раньше возвращали `CallToolResult`. Теперь он
  возвращает результат с поддержкой MRTR `CallToolResponse`; `.into()` преобразует
  `CallToolResult`.
- **Политика версий.** Раньше версия подразумевалась. Теперь
  `supported_protocol_versions()` и `get_info().with_protocol_version(...)`
  указывают версию 2026-07-28. Клиент использует `Discover`, а не `Auto`, поэтому взаимодействие с устаревшим узлом
  считается ошибкой, а не приводит к незаметному переходу на более старую версию.

О том, как `Discover` и `Auto` выбирают протокол, см. в
[карточке миграции Rust](../../../20-migrate-legacy-peer/cards/rust.md). Чтобы
самостоятельно сравнить режимы, запустите `lifecycle` пример с узлом-партнёром:

```powershell
cargo run --locked --quiet --example lifecycle -- discover target\debug\server
```

Ожидайте `CONNECTED after ...: protocol 2026-07-28; tools/list -> Ok(2)`. Режимы
таковы: `initialize`, `discover`, `auto`, а также `auto-pinned`. Для узла-партнёра HTTP
передайте `http <url>` вместо команды.

Источники:

- [примечания к выпуску rmcp-v3.0.0](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0)
  и [руководство по миграции RMCP 3.0](https://github.com/modelcontextprotocol/rust-sdk/discussions/969)
- [выпуск rmcp-v3.12.1](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.12.1)
  и его [журнал изменений](https://github.com/modelcontextprotocol/rust-sdk/blob/rmcp-v3.12.1/crates/rmcp/CHANGELOG.md)
- Журнал изменений спецификации [журнал изменений](https://modelcontextprotocol.io/specification/2026-07-28/changelog),
  [жизненный цикл](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle),
  и [транспорт Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от ответственности**:
Этот документ был переведен с использованием сервиса машинного перевода [Co-op Translator](https://github.com/Azure/co-op-translator). Несмотря на наши усилия по обеспечению точности, имейте в виду, что автоматический перевод может содержать ошибки или неточности. Оригинальный документ на его исходном языке следует считать авторитетным источником. Для получения критически важной информации рекомендуется обратиться к профессиональному человеческому переводу. Мы не несем ответственности за любые недоразумения или неправильные толкования, возникшие в результате использования этого перевода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->