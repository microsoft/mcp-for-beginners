# Безстанова основа на Rust

> Цей урок орієнтований на [специфікацію MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Дізнайтеся про виявлення, метадані для кожного виклику, явні дескриптори та міжреплікову
авторизацію за допомогою офіційного Rust SDK (`rmcp`). Прочитайте
[урок і попередження про ідентифікацію лише для локального доступу](../../README.md) перед запуском режиму HTTP
. Цей порт має ті самі інструменти, поведінку на рівні протоколу та тести, що й версії на Python,
TypeScript і C# .

## Передумови та налаштування

Використовуйте Rust 1.100.1 (редакції 2024 року, `rust-version = "1.100"`). У crate закріплено
`rmcp = "=3.12.1"`; `Cargo.lock` зафіксовано в репозиторії, тому завжди передавайте `--locked`. У
цьому каталозі:

```powershell
cargo build --locked
```

Перш ніж запустити клієнт, зберіть його: він запускає сусідній `server` двійковий файл із
тієї самої `target` теки. Python 3.13.17 із `mcp==2.3.0` потрібен лише для
спільних тестів протоколу в [Перевірка](#verify).

## Запустіть

```powershell
cargo run --locked --quiet --bin client
```

Очікуваний вивід:

```text
Selected 2026-07-28 with server/discover
Unsupported version rejected: -32022
Discovered 2026-07-28: complete
Cache hints: ttlMs=0, cacheScope=private
Created on stdio; continued on stdio
Documents: guide
```

Для HTTP залиште цей сервер запущеним. Він виводить
`{"url":"http://127.0.0.1:8017/mcp"}`; передайте `--port 0` для вибору ефемерного порту.

```powershell
cargo run --locked --quiet --bin server -- --http
```

В іншому терміналі:

```powershell
cargo run --locked --quiet --bin client -- --url http://127.0.0.1:8017/mcp
```

Очікуйте ті самі рядки, але `Created on A; continued on B` (порядок може бути
зворотним). Зупиніть сервер за допомогою Ctrl+C.

## Перевірка

Виконайте ці команди з цієї теки після `cargo build --locked`. У macOS або Linux
використовуйте `target/debug/server`.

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

Очікуйте `4 passed` (модульних тестів) і `2 passed` (`tests/wire.rs`) від Cargo, п’ять
успішних тестів протоколу, один успішний тест стенограми (дев’ять кроків обміну даними), а також два
перелічені інструменти. Результат `tools/call` містить `basket_id` і
`"replica": "stdio"`.

Спрямуйте Python-стенди на зібраний двійковий файл, а не на `cargo run`. Кожен стенд
чекає на кожну відповідь 15 секунд, а холодна `cargo run` компіляція враховується в межах
цього часу очікування.

## Що rmcp тут робить і чого не робить

rmcp 3.12.1 надає такі можливості без додаткового коду в цьому прикладі:

- `server/discover` і перевірки для кожного запиту `_meta` . Непідтримувана версія
  повертає `-32022`; відсутні метадані повертають `-32602`
  (`crates/rmcp/src/handler/server.rs`, `validate_request_meta`).
- `resultType: "complete"`, поля підказки кешу та `Mcp-Method`/`Mcp-Name`
  перевірку заголовків (`-32020`).
- Життєвий цикл клієнта, метадані для кожного запиту, цикли MRTR у
  `RunningService::call_tool`і стандартні заголовки HTTP.
- З’єднання з loopback-адресами `Host` та `Origin` перевірки; приймаються лише `localhost` і `127.0.0.1` джерела
  що використовують HTTP.

Цей приклад реалізує:

- **Порядок інструментів.** `ToolRouter::list_all()` сортує інструменти за назвою
  (`handler/server/router/tool.rs`), тому `list_tools` написано вручну, щоб зберегти
  `create_basket` перед `add_document`. Він задає `ttlMs: 0` і
  `cacheScope: "private"`.
- **Навмисна `1900-01-01` перевірка.** У режимі STDIO клієнт перевизначає
  `_meta` для одного запиту значенням `PeerRequestOptions::with_meta`. У режимі HTTP він
  надсилає звичайний POST-запит: транспорт SDK додає `Mcp-Method` лише для
  2026-07-28 або новішої версії (`transport/streamable_http_client.rs`,
  `build_request_headers`).
- **Ідентифікація, репліки та шлюз.** Проміжне ПЗ axum забезпечує дотримання
  навчальних токенів і приймає лише loopback-джерела. rmcp копіює HTTP-запит
  `Parts` у контекст запиту, звідки обробник отримує дані про викликувача.
  Дві репліки та шлюз із циклічним розподілом запитів реалізовано на axum, а не на rmcp.
- **Дескриптори.** Сховище, 24-байтові випадкові дескриптори, п’ятихвилинний термін дії та
  обмеження у 100 кошиків містяться в `Store`, спільному через `Arc`.

Цей приклад не надає ресурсів, тому він не перевіряє, чи `resources/read`
повертає `-32602` для відсутнього ресурсу. Також тут не перевіряються результати MRTR
`input_required` , `subscriptions/listen`або розширення Tasks. У rmcp
є типи для всього цього, але в цьому уроці їх не перевіряють.

### Примітки щодо набору інструментів Windows GNU

Ми перевірили збірку за допомогою `x86_64-pc-windows-gnu`, оскільки для набору інструментів MSVC потрібні
Visual Studio Build Tools. Для набору інструментів GNU:

- Залежність `windows-link` потребує `dlltool`, для якої потрібен асемблер
  (`as.exe`) який не постачається з набором інструментів Rust GNU. Команда набору інструментів
  `dlltool` запускається `as` з власної теки, а не з `PATH`, тому скопіюйте MinGW-w64
  binutils `as.exe` (і DLL-файли поруч із ним) у
  `<toolchain>\lib\rustlib\x86_64-pc-windows-gnu\bin\self-contained`. Повторний запуск
  під час якого помістили `as.exe` лише в `PATH` завершився помилкою `CreateProcess`.
- MinGW `dlltool` не працює зі шляхами довшими за 260 символів. Якщо збірка
  повідомляє про `Can't open def file`, задайте короткий `CARGO_TARGET_DIR`, наприклад
  `C:\t`. Тоді двійкові файли зберігатимуться там, а не в `target\debug`.

Ці кроки стосуються лише набору інструментів Windows GNU. Збірки для Linux, macOS і MSVC
у цьому прикладі не запускалися.

## Відмінності під час міграції

Нижче наведено зміни від сервера та клієнта rmcp 2.x часів 2025-11-25 до цього прикладу
2026-07-28. rmcp 3.0.0 — перший випуск із підтримкою 2026-07-28.

- **Запуск клієнта.** У rmcp 2.x `client_config.serve(transport)` виконується
  `initialize`, а потім `notifications/initialized`. Цей клієнт викликає
  `serve_with_lifecycle` з
  `ClientLifecycleMode::Discover { preferred_versions: vec![V_2026_07_28] }`.
  Він надсилає `server/discover` і вибирає першу бажану версію, яку
  перелічує сервер.
- **Узгодження.** Сеанс 2025-11-25 узгоджується один раз. У 2026-07-28 немає
  узгодження. Цей сервер перелічує лише 2026-07-28, тому rmcp відхиляє застарілий
  `initialize` за допомогою `-32022`.
- **Метадані запиту.** У 2025-11-25 сеанс містить версію та
  можливості. Тепер кожен запит містить `_meta` разом із версією протоколу,
  інформацією про клієнта та його можливостями. Сервер відхиляє непідтримувану
  версію (`-32022`) або відсутні поля (`-32602`).
- **HTTP.** У серверах 2025-11-25 використовується `Mcp-Session-Id`, потік GET і
  `with_stateful_mode`. Цей сервер не надсилає заголовок сеансу. Він використовує
  `with_legacy_session_mode(false)` (, перейменований із `with_stateful_mode`) і
  `with_stateless_protocol_metadata_required(true)`.
- **Стан сервера.** Раніше стан обробника зберігався протягом сеансу. Тепер у режимі HTTP rmcp
  створює новий обробник для кожного запиту, тож сховище кошиків розташоване поза
  ним.
- **Результати інструментів.** `call_tool` раніше повертали `CallToolResult`. Тепер він
  повертає результат із підтримкою MRTR `CallToolResponse`; `.into()` перетворює
  `CallToolResult`.
- **Політика версій.** Раніше версія визначалася неявно. Тепер
  `supported_protocol_versions()` і `get_info().with_protocol_version(...)`
  вказують на 2026-07-28. Клієнт використовує `Discover`, а не `Auto`, тому застарілий вузол
  спричиняє помилку, а не непомітне зниження версії.

Щоб дізнатися, як `Discover` і `Auto` вибирають протокол, дивіться
[картку міграції Rust](../../../20-migrate-legacy-peer/cards/rust.md). Щоб
самостійно порівняти режими, запустіть `lifecycle` приклад із вузлом:

```powershell
cargo run --locked --quiet --example lifecycle -- discover target\debug\server
```

Очікуйте `CONNECTED after ...: protocol 2026-07-28; tools/list -> Ok(2)`. Режими
такі: `initialize`, `discover`, `auto`, а також `auto-pinned`. Для вузла HTTP
передайте `http <url>` замість команди.

Джерела:

- [примітки до випуску rmcp-v3.0.0](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0)
  та [посібник із міграції RMCP 3.0](https://github.com/modelcontextprotocol/rust-sdk/discussions/969)
- [випуск rmcp-v3.12.1](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.12.1)
  та його [журнал змін](https://github.com/modelcontextprotocol/rust-sdk/blob/rmcp-v3.12.1/crates/rmcp/CHANGELOG.md)
- Журнал змін [специфікації](https://modelcontextprotocol.io/specification/2026-07-28/changelog),
  [життєвий цикл](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle),
  і [транспорт Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Відмова від відповідальності**:
Цей документ було перекладено за допомогою сервісу штучного інтелекту для перекладу [Co-op Translator](https://github.com/Azure/co-op-translator). Хоча ми прагнемо до точності, будь ласка, майте на увазі, що автоматичні переклади можуть містити помилки або неточності. Оригінальний документ рідною мовою слід вважати авторитетним джерелом. Для критично важливої інформації рекомендується професійний людський переклад. Ми не несемо відповідальності за будь-які непорозуміння або неправильні тлумачення, що виникли внаслідок використання цього перекладу.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->