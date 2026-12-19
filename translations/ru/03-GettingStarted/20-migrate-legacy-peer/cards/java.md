# Карточка перехода Java

> Этот урок посвящен [спецификации MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Используйте эту карточку, чтобы перевести Java-узел MCP с редакции 2025-11-25 на
2026-07-28. Здесь рассматривается только паритет основных функций, без упражнений по расширениям.

## Выберите библиотеку

- **Официальный SDK.** Используйте MCP Java SDK 2.2.0 (`io.modelcontextprotocol.sdk:mcp`).
  API 2026-07-28 находится в `io.modelcontextprotocol.modern.server` (точке
  входа `McpServer`) и `io.modelcontextprotocol.modern.client` (точке входа
  `McpClient`). Устаревшие `io.modelcontextprotocol.server` и
  `io.modelcontextprotocol.client` пакеты не изменились и по-прежнему поддерживают
  более ранние редакции. Протокол выбирается вместе с пакетом. См.
  [примечания к выпуску 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
  и
  [руководство по современному серверу](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md).
- **Spring AI 2.1.0.** Явно выберите современный протокол. Без
  этой настройки сервер или подключение останется на устаревшем протоколе:
  - Сервер: `spring.ai.mcp.server.protocol=MODERN`. См.
    [MCP 2026-07-28 («Modern») серверы](https://github.com/spring-projects/spring-ai/blob/v2.1.0/spring-ai-docs/src/main/antora/modules/ROOT/pages/api/mcp/mcp-modern-server-boot-starter-docs.adoc).
  - Клиент: укажите `protocol: MODERN` для каждой
    `spring.ai.mcp.client.streamable-http.connections.<name>` точки входа. См.
    [MCP 2026-07-28 («Modern») подключения](https://github.com/spring-projects/spring-ai/blob/v2.1.0/spring-ai-docs/src/main/antora/modules/ROOT/pages/api/mcp/mcp-client-boot-starter-docs.adoc).
- **LangChain4j** не является официальным SDK MCP. В
  [списке SDK](https://modelcontextprotocol.io/docs/sdk) он указан
  `modelcontextprotocol/java-sdk` для Java. Пример LangChain4j не демонстрирует соответствие требованиям
  2026-07-28.

## Устаревший stateless — это не июльский stateless

Устаревший stateless-сервер SDK (`McpStatelessSyncServer` с
`HttpServletStatelessServerTransport`) поддерживает 2025-11-25 и более ранние
редакции. Запуск без сессий не превращает его в сервер 2026-07-28.
В примечаниях к выпуску 2.2.0 указано, что новый протокол вынесен в отдельный пакет, «чтобы
отличать этот протокол „modern, stateless“ от реализации „legacy, stateless“».
«

## Что изменилось

- Нет `initialize` рукопожатия. Современный сервер отклоняет запрос `initialize`
  с ошибкой неподдерживаемой версии. Клиенты вызывают `server/discover`, либо сразу отправляют
  запрос.
- Каждый запрос содержит версию протокола, возможности клиента и сведения о клиенте
  в `_meta`. Отсутствующий конверт приводит к ошибке Invalid Params (`-32602`), а
  неподдерживаемая версия приводит к ошибке `-32022`.
- Нет `Mcp-Session-Id` заголовка. Состояние хранится в выданных сервером дескрипторах
  , привязанных к вызывающему.
- HTTP-клиенты отправляют `Mcp-Method` и `Mcp-Name`, а сервер проверяет их
  по телу запроса (`-32020` на несовпадение).
- Запросы, инициируемые сервером, заменены запросами с несколькими обменами:
  сервер возвращает результат с `resultType: "input_required"`. Корни,
  выборка и ведение журнала
  [устарели](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
  См.
  [журнал изменений](https://modelcontextprotocol.io/specification/2026-07-28/changelog).

## Уровень и расширения

Java относится к Tier 2 в [списке SDK](https://modelcontextprotocol.io/docs/sdk).
На странице [с уровнями SDK](https://modelcontextprotocol.io/community/sdk-tiers) сказано, что
SDK уровня Tier 2 «активно поддерживаются и движутся к полной поддержке спецификации». На той же странице сказано, что
расширения протокола, такие как Tasks, «не обязательны ни для одного уровня». В Java SDK
2.2.0 указано, что Tasks
«Пока не поддерживается» для
[сервера](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md#not-yet-supported)
и «Расширения, включая Tasks» для
[клиента](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md#not-yet-supported).
Не заявляйте о поддержке расширений в Java на основании этой карточки.

## Запустите проверку паритета

Порт Java-версии
[урока по основам stateless](../../17-stateless-core/solution/java/README.md) выполняет
те же независимые от языка тесты, что и решения на Python, TypeScript и C.# решения.
Используйте Temurin JDK 25.0.5.1+2, Maven 3.9.x и Python 3.13.17. Выполните из
`03-GettingStarted\17-stateless-core\solution\java`:

```powershell
mvn -B -ntp clean verify
python -W error ..\..\test_protocol.py -- java -jar target\server.jar
python -W error ..\..\test_transcript.py -- java -jar target\server.jar
```

Ожидаемый результат:

- **Maven:** `Tests run: 3, Failures: 0, Errors: 0, Skipped: 0`.
- **Тест протокола:** `Ran 5 tests` и `OK`.
- **тест транскрипта:** `Ran 1 test` и `OK`. Тест воспроизводит все девять шагов
  общего транскрипта обмена.

Эти проверки охватывают обнаружение, конверт каждого запроса и ошибки версии,
подсказки кэша с фиксированным порядком инструментов, а также дескриптор, привязанный к вызывающему, при работе двух реплик. Они не охватывают запросы с несколькими обменами,
, ресурсы или какие-либо расширения.
`subscriptions/listen`}.

## Выполните упражнение со старым узлом

Упражнение [Java со старым узлом](../solution/java/README.md) подключает современные и устаревшие клиенты SDK 2.2.0
к тем же неизменным узлам Python, что и решение на Python, и проверяет обмен по протоколу. Используйте ту же JDK и Maven, а также Python 3.10 или
более позднюю версию в качестве
поздней версии, используя `python`. Выполните из
`03-GettingStarted\20-migrate-legacy-peer\solution\java`:

```powershell
mvn -B -ntp verify
```

Ожидаемый результат `Tests run: 19, Failures: 0, Errors: 0, Skipped: 0`. Тесты
показали следующее о SDK 2.2.0:

- **Автоматического перехода на резервный вариант нет.** Современный клиент никогда не отправляет
  `initialize`, а устаревший клиент отправляет всегда. Выбор пакета означает
  выбор эпохи, поэтому решение переключается на другой вариант только по вашему выбору.
- **Современный клиент не выполняет пробный запрос самостоятельно.** Сначала вызовите `discover()` .
  Без этого `tools/call` запрос к узлу 2025-11-25 проходит без ошибки,
  поскольку клиент считает отсутствующий `resultType` завершенным. Это выявляет только трассировочный
  предохранитель.
- **Современный клиент не проверяет `structuredContent`** на соответствие
  `outputSchema`. Решение выполняет проверку с помощью
  `JsonSchemaValidator`. Устаревший клиент выполняет проверку только при вызове
  `enableCallToolSchemaCaching(true)`.
- **HTTP 401 и 403 возвращаются как `McpHttpStatusException`** с кодом состояния,
  заголовками и телом, поэтому `WWW-Authenticate` ответ на challenge сохраняется. Решение
  никогда не отправляет `initialize` после них.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от ответственности**:
Этот документ был переведен с использованием сервиса машинного перевода [Co-op Translator](https://github.com/Azure/co-op-translator). Несмотря на наши усилия по обеспечению точности, имейте в виду, что автоматический перевод может содержать ошибки или неточности. Оригинальный документ на его исходном языке следует считать авторитетным источником. Для получения критически важной информации рекомендуется обратиться к профессиональному человеческому переводу. Мы не несем ответственности за любые недоразумения или неправильные толкования, возникшие в результате использования этого перевода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->