# Ядро без состояния на Rust

> Этот урок посвящён [спецификации MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Изучите обнаружение, метаданные для каждого вызова, явные дескрипторы и авторизацию между репликами
с помощью официального SDK Rust (`rmcp`). Прочитайте
[урок и предупреждение об идентификации только для локальных подключений](../../README.md) перед запуском в режиме HTTP
. Эта версия имеет те же инструменты, поведение протокола и тесты, что и варианты на Python,
TypeScript и C# solutions.

## Предварительные требования и настройка

Используйте Rust 1.100.1 (edition 2024, `rust-version = "1.100"`). Файл манифеста фиксирует
`rmcp = "=3.12.1"`; `Cargo.lock` зафиксирован в репозитории, поэтому всегда указывайте `--locked`. В
этом каталоге:

```powershell
cargo build --locked
```

Перед запуском клиента выполните сборку: он запускает соседний `server` исполняемый файл из
той же `target` папки. Python 3.13.17 с `mcp==2.3.0` нужен только для
общих тестов протокола в [Проверка](#verify).

## Запуск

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
`{"url":"http://127.0.0.1:8017/mcp"}`; укажите `--port 0` для выбора эфемерного порта.

```powershell
cargo run --locked --quiet --bin server -- --http
```

В другом терминале:

```powershell
cargo run --locked --quiet --bin client -- --url http://127.0.0.1:8017/mcp
```

Ожидаются те же строки, но `Created on A; continued on B` (порядок может быть
обратным). Остановите сервер сочетанием Ctrl+C.

## Проверка

Запустите команды из этого каталога после `cargo build --locked`. В macOS или Linux
используйте `target/debug/server`.

```powershell
cargo test --locked
python -W error ..\..\test_protocol.py -- target\debug\server
python -W error ..\..\test_transcript.py -- target\debug\server
npx --yes @modelcontextprotocol/inspector@2.17.0 --cli --protocol-era modern `
  --transport stdio --method tools/list target\debug\server
npx --yes @modelcontextprotocol/inspector@2.17.0 --cli --protocol-era modern `
  --transport stdio --method tools/call --tool-name create_basket `
  target\debug\server
```

Ожидаются `4 passed` (модульных тестов) и `2 passed` (`tests/wire.rs`) из Cargo, пять
успешных тестов протокола, один успешный тест расшифровки сеанса (девять шагов протокола)и два
перечисленных инструмента. В `tools/call` результате содержится `basket_id` и
`"replica": "stdio"`.

Укажите в скриптах Python путь к собранному исполняемому файлу, а не к `cargo run`. Каждый скрипт
ожидает ответ до 15 секунд, и холодная `cargo run` компиляция учитывается в
этом времени ожидания.

## Что rmcp делает и чего не делает в этом примере

rmcp 3.12.1 предоставляет следующие возможности без дополнительного кода в этом примере:

- `server/discover` и проверки `_meta` для каждого запроса. Неподдерживаемая версия
  возвращает `-32022`; при отсутствии метаданных возвращает `-32602`
  (`crates/rmcp/src/handler/server.rs`, `validate_request_meta`).
- `resultType: "complete"`, поля подсказок кэша и `Mcp-Method`/`Mcp-Name`
  проверку заголовков (`-32020`).
- Жизненный цикл клиента, метаданные для каждого запроса, раунды MRTR в
  `RunningService::call_tool`и стандартные заголовки HTTP.
- Петлевой интерфейс `Host` и `Origin` проверки; принимаются только `localhost` и `127.0.0.1` источники
  с использованием HTTP.

В этом примере реализованы:

- **Порядок инструментов.** `ToolRouter::list_all()` сортирует инструменты по имени
  (`handler/server/router/tool.rs`), поэтому `list_tools` записан вручную, чтобы сохранить порядок
  `create_basket` перед `add_document`. Он задаёт `ttlMs: 0` и
  `cacheScope: "private"`.
- **Специальная `1900-01-01` проверка.** При использовании STDIO клиент переопределяет
  `_meta` для одного запроса значением `PeerRequestOptions::with_meta`. При использовании HTTP он
  отправляет необработанный POST-запрос: транспорт SDK добавляет `Mcp-Method` только для
  2026-07-28 и более поздних версий (`transport/streamable_http_client.rs`,
  `build_request_headers`).
- **Идентификация, реплики и шлюз.** Промежуточное ПО axum проверяет
  учебные токены и принимает только источники Origin с адресом loopback. rmcp копирует HTTP-запрос
  `Parts` в контекст запроса — оттуда обработчик получает сведения о вызывающей стороне.
  Две реплики и шлюз с циклическим распределением запросов реализованы на axum, а не на rmcp.
- **Дескрипторы.** Хранилище, случайные дескрипторы длиной 24 байта, срок действия в пять минут и
  ограничение в 100 корзин заданы в `Store`, совместно используемом через `Arc`.

Этот пример не предоставляет ресурсы, поэтому он не проверяет, что `resources/read`
возвращает `-32602` для отсутствующего ресурса. В нём также не проверяются
`input_required` результаты, `subscriptions/listen`или расширение Tasks. В rmcp
есть типы для всего этого, но в этом уроке они не проверяются.

### Примечания о Windows GNU toolchain

Проверка выполнялась с помощью `x86_64-pc-windows-gnu`, поскольку для toolchain MSVC необходимы
Visual Studio Build Tools. При использовании GNU toolchain:

- Для `windows-link` зависимости требуется `dlltool`, для которого нужен ассемблер
  (`as.exe`) отсутствующий в Rust GNU toolchain. Программа из toolchain
  `dlltool` запускается `as` из собственной папки, а не из `PATH`, поэтому скопируйте binutils MinGW-w64
  и DLL-файлы, находящиеся рядом с ним, `as.exe` (в) . Повторный запуск
  `<toolchain>\lib\rustlib\x86_64-pc-windows-gnu\bin\self-contained`с копированием
  только в `as.exe` завершился ошибкой `PATH` MinGW `CreateProcess`.
- не работает с путями длиннее 260 символов. Если при сборке `dlltool` появится сообщение
  , задайте короткий `Can't open def file`, например `CARGO_TARGET_DIR`. Тогда двоичные файлы будут размещены там, а не в
  `C:\t`. `target\debug`.

Эти шаги применимы только к Windows GNU toolchain. Сборки для Linux, macOS и MSVC
для этого примера не запускались.

## Отличия при переходе

Ниже перечислены изменения при переходе от сервера и клиента rmcp 2.x эпохи 2025-11-25 к этому
примеру для 2026-07-28. Поддержка 2026-07-28 впервые появилась в rmcp 3.0.0.

- **Запуск клиента.** В rmcp 2.x `client_config.serve(transport)` вызывается
  `initialize`, а затем `notifications/initialized`. Этот клиент вызывает
  `serve_with_lifecycle` с параметром
  `ClientLifecycleMode::Discover { preferred_versions: vec![V_2026_07_28] }`.
  Он отправляет `server/discover` и выбирает первую предпочтительную версию из тех, что перечислены
  сервером.
- **Рукопожатие.** Сеанс 2025-11-25 согласовывается один раз. В 2026-07-28
  рукопожатия нет. Этот сервер поддерживает только 2026-07-28, поэтому rmcp отклоняет устаревший
  `initialize` с сообщением `-32022`.
- **Метаданные запроса.** В 2025-11-25 версия и
  возможности передавались в сеансе. Теперь каждый запрос содержит `_meta` с версией протокола,
  сведениями о клиенте и возможностями клиента. Сервер отклоняет неподдерживаемую
  версию (`-32022`) или отсутствующие поля (`-32602`).
- **HTTP.** Серверы 2025-11-25 используют `Mcp-Session-Id`, поток GET и
  `with_stateful_mode`. Этот сервер не отправляет заголовок сеанса. Он использует
  `with_legacy_session_mode(false)` (переименованный из `with_stateful_mode`) и
  `with_stateless_protocol_metadata_required(true)`.
- **Состояние сервера.** Раньше состояние обработчика сохранялось на протяжении сеанса. Теперь при работе через HTTP rmcp
  создаёт новый обработчик для каждого запроса, поэтому хранилище корзин находится вне
  него.
- **Результаты инструментов.** `call_tool` раньше возвращал `CallToolResult`. Теперь он
  возвращает учитывающий MRTR `CallToolResponse`; `.into()` преобразует
  `CallToolResult`.
- **Политика версий.** Раньше версия неявно подразумевалась. Теперь
  `supported_protocol_versions()` и `get_info().with_protocol_version(...)`
  указывают 2026-07-28. Клиент использует `Discover`, а не `Auto`, поэтому устаревший узел
  вызывает ошибку, а не незаметный откат на старую версию.

О том, как `Discover` и `Auto` выбирают протокол, см. в
[карточке миграции Rust](../../../20-migrate-legacy-peer/cards/rust.md). Чтобы
самостоятельно сравнить режимы, запустите пример `lifecycle` с узлом:

```powershell
cargo run --locked --quiet --example lifecycle -- discover target\debug\server
```

Ожидается `CONNECTED after ...: protocol 2026-07-28; tools/list -> Ok(2)`.
Режимы: `initialize`, `discover`, `auto` и `auto-pinned`. Для узла HTTP
передайте `http <url>` вместо команды.

Источники:

- [примечания к выпуску rmcp-v3.0.0](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0)
  и [руководство по миграции RMCP 3.0](https://github.com/modelcontextprotocol/rust-sdk/discussions/969)
- [выпуск rmcp-v3.12.1](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.12.1)
  и его [журнал изменений](https://github.com/modelcontextprotocol/rust-sdk/blob/rmcp-v3.12.1/crates/rmcp/CHANGELOG.md)
- [Журнал изменений](https://modelcontextprotocol.io/specification/2026-07-28/changelog) спецификации,
  [жизненный цикл](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle),
  и [транспорт Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)


---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от ответственности**:
Этот документ был переведен с использованием сервиса машинного перевода [Co-op Translator](https://github.com/Azure/co-op-translator). Несмотря на наши усилия по обеспечению точности, имейте в виду, что автоматический перевод может содержать ошибки или неточности. Оригинальный документ на его исходном языке следует считать авторитетным источником. Для получения критически важной информации рекомендуется обратиться к профессиональному человеческому переводу. Мы не несем ответственности за любые недоразумения или неправильные толкования, возникшие в результате использования этого перевода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->