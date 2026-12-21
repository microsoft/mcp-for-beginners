# Картка міграції Java

> Це заняття орієнтоване на [специфікацію MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Використовуйте цю картку, щоб перенести Java-пір MCP з редакції 2025-11-25 на
2026-07-28. Вона охоплює лише відповідність основним функціям і не містить вправ із розширень.

## Вибір бібліотеки

- **Офіційний SDK.** Використовуйте MCP Java SDK 2.2.0 (`io.modelcontextprotocol.sdk:mcp`).
  API 2026-07-28 міститься в `io.modelcontextprotocol.modern.server` (точці
  входу `McpServer`) і `io.modelcontextprotocol.modern.client` (точці входу
  `McpClient`). Застарілі `io.modelcontextprotocol.server` і
  `io.modelcontextprotocol.client` пакети не змінилися й досі підтримують
  старіші редакції. Протокол обирається разом із пакетом. Дивіться
  [примітки до випуску 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
  та
  [посібник із сучасного сервера](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md).
- **Spring AI 2.1.0.** Явно виберіть сучасний протокол. Без
  цього параметра сервер або з’єднання залишаються на застарілому протоколі:
  - Сервер: `spring.ai.mcp.server.protocol=MODERN`. Дивіться
    [MCP 2026-07-28 («Сучасні») сервери](https://github.com/spring-projects/spring-ai/blob/v2.1.0/spring-ai-docs/src/main/antora/modules/ROOT/pages/api/mcp/mcp-modern-server-boot-starter-docs.adoc).
  - Клієнт: задайте `protocol: MODERN` для кожної
    `spring.ai.mcp.client.streamable-http.connections.<name>` точки входу. Дивіться
    [MCP 2026-07-28 («Сучасні») з’єднання](https://github.com/spring-projects/spring-ai/blob/v2.1.0/spring-ai-docs/src/main/antora/modules/ROOT/pages/api/mcp/mcp-client-boot-starter-docs.adoc).
- **LangChain4j** не є офіційним MCP SDK. У
  [списку SDK](https://modelcontextprotocol.io/docs/sdk) згадується
  `modelcontextprotocol/java-sdk` для Java. Приклад LangChain4j не демонструє відповідність
  вимогам 2026-07-28.

## Застарілий режим без стану — це не липневий режим без стану

Застарілий сервер SDK без стану (`McpStatelessSyncServer` з
`HttpServletStatelessServerTransport`) підтримує 2025-11-25 і старіші
редакції. Запуск без сеансів не робить його сервером 2026-07-28.
У примітках до випуску 2.2.0 сказано, що новий протокол винесено в окремий пакет, «щоб
відрізняти цей “сучасний протокол без стану” від “застарілої реалізації без стану”
».

## Що змінилося

- Немає `initialize` рукостискання. Сучасний сервер відхиляє `initialize`
  з помилкою непідтримуваної версії. Клієнти викликають `server/discover`, або надсилають
  запит безпосередньо.
- Кожен запит містить версію протоколу, можливості клієнта й інформацію про
  клієнта у `_meta`. Якщо конверт відсутній, виникає помилка Invalid Params (`-32602`), а
  непідтримувана версія спричиняє помилку `-32022`.
- Немає `Mcp-Session-Id` заголовка. Стан зберігається в дескрипторах, виданих сервером,
  які прив’язані до викликувача.
- HTTP-клієнти надсилають `Mcp-Method` і `Mcp-Name`, а сервер перевіряє їх
  відповідно до тіла запиту (`-32020` у разі невідповідності).
- Запити, ініційовані сервером, замінено запитами з кількома обмінами:
  сервер повертає результат із `resultType: "input_required"`. Корені,
  вибірка та журналювання є
  [застарілими](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
  Дивіться
  [журнал змін](https://modelcontextprotocol.io/specification/2026-07-28/changelog).

## Рівні та розширення

Java має рівень 2 у [списку SDK](https://modelcontextprotocol.io/docs/sdk).
На [сторінці рівнів SDK](https://modelcontextprotocol.io/community/sdk-tiers) сказано, що
SDK рівня 2 «активно підтримуються, а їхні розробники працюють над повною підтримкою специфікації». Жоден рівень не гарантує підтримку розширень: на тій самій сторінці сказано, що
розширення протоколу, як-от Tasks, «не є обов’язковими для жодного рівня». Java SDK
2.2.0 зазначає Tasks у розділі «Ще не підтримується» для
серверної
[частини](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md#not-yet-supported)
та зазначає «Розширення, зокрема Tasks» для
[клієнтської](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md#not-yet-supported).
частини. Не робіть на підставі цієї картки висновків про підтримку розширень у Java.

## Виконайте перевірку відповідності

Порт Java
[основного заняття про режим без стану](../../17-stateless-core/solution/java/README.md) запускає
ті самі незалежні від мови тести, що й рішення для Python, TypeScript і C# .
Використовуйте Temurin JDK 25.0.5.1+2, Maven 3.9.x і Python 3.13.17. Виконайте команду з
`03-GettingStarted\17-stateless-core\solution\java`:

```powershell
mvn -B -ntp clean verify
python -W error ..\..\test_protocol.py -- java -jar target\server.jar
python -W error ..\..\test_transcript.py -- java -jar target\server.jar
```

Очікуваний результат:

- **Maven:** `Tests run: 3, Failures: 0, Errors: 0, Skipped: 0`.
- **Тест протоколу:** `Ran 5 tests` і `OK`.
- **тест транскрипту:** `Ran 1 test` і `OK`. Тест відтворює всі дев’ять кроків
  спільного транскрипту обміну.

Ці перевірки охоплюють виявлення, конверт кожного запиту й помилки версій,
підказки кешу за фіксованого порядку інструментів, а також дескриптор, прив’язаний до викликувача під час роботи
двох реплік. Вони не охоплюють запити з кількома обмінами,
`subscriptions/listen`, ресурси чи будь-які розширення.

## Виконайте вправу зі старим вузлом

Вправа [Java зі старим вузлом](../solution/java/README.md) під’єднує сучасний і застарілий клієнти SDK 2.2.0 до тих самих незмінних вузлів Python, що й рішення для Python, і перевіряє обмін даними. Використовуйте ті самі JDK і Maven, а також Python 3.10 або
новішу версію
. Як
у `python`. Виконайте команду з
`03-GettingStarted\20-migrate-legacy-peer\solution\java`:

```powershell
mvn -B -ntp verify
```

Очікуваний результат `Tests run: 19, Failures: 0, Errors: 0, Skipped: 0`. Тести
виявили таку поведінку SDK 2.2.0:

- **Автоматичного переходу на запасний варіант немає.** Сучасний клієнт ніколи не надсилає
  `initialize`, а застарілий клієнт надсилає завжди. Вибір пакета — це
  вибір епохи, тож рішення переходить на запасний варіант лише за вашою явною вказівкою.
- **Сучасний клієнт не виконує перевірку самостійно.** Спочатку викличте `discover()` .
  Без цього `tools/call` запит до вузла 2025-11-25 завершується успішно, без помилки,
  оскільки клієнт вважає відсутній `resultType` повністю прийнятним. Це виявляє лише
  захисна перевірка трасування.
- **Сучасний клієнт не перевіряє `structuredContent`** відповідність
  `outputSchema`. Рішення виконує перевірку за допомогою SDK
  `JsonSchemaValidator`. Застарілий клієнт виконує перевірку лише за викликом
  `enableCallToolSchemaCaching(true)`.
- **HTTP 401 і 403 надходять як `McpHttpStatusException`** разом зі статусом,
  заголовками й тілом запиту, тому `WWW-Authenticate` виклик-запит зберігається. Рішення
  ніколи не надсилає `initialize` після них.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Відмова від відповідальності**:
Цей документ було перекладено за допомогою сервісу штучного інтелекту для перекладу [Co-op Translator](https://github.com/Azure/co-op-translator). Хоча ми прагнемо до точності, будь ласка, майте на увазі, що автоматичні переклади можуть містити помилки або неточності. Оригінальний документ рідною мовою слід вважати авторитетним джерелом. Для критично важливої інформації рекомендується професійний людський переклад. Ми не несемо відповідальності за будь-які непорозуміння або неправильні тлумачення, що виникли внаслідок використання цього перекладу.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->