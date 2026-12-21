# Карта за миграция на Java

> Този урок е насочен към [спецификацията на MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Използвайте тази карта, за да мигрирате Java MCP peer от редакцията 2025-11-25 към
2026-07-28. Обхваща само паритета на основните функции и не включва упражнения за разширения.

## Изберете библиотеката

- **Официален SDK.** Използвайте MCP Java SDK 2.2.0 (`io.modelcontextprotocol.sdk:mcp`).
  API за 2026-07-28 е в `io.modelcontextprotocol.modern.server` (входна
  точка `McpServer`) и `io.modelcontextprotocol.modern.client` (входна точка
  `McpClient`). Наследените `io.modelcontextprotocol.server` и
  `io.modelcontextprotocol.client` пакети са непроменени и продължават да поддържат
  по-старите редакции. Избирате протокола, като изберете пакета. Вижте
  [бележките към версия 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
  и
  [ръководството за съвременни сървъри](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md).
- **Spring AI 2.1.0.** Изберете изрично съвременния протокол. Без настройката
  сървърът или връзката остават на наследения протокол:
  - Сървър: `spring.ai.mcp.server.protocol=MODERN`. Вижте
    [MCP 2026-07-28 („Съвременни“) сървъри](https://github.com/spring-projects/spring-ai/blob/v2.1.0/spring-ai-docs/src/main/antora/modules/ROOT/pages/api/mcp/mcp-modern-server-boot-starter-docs.adoc).
  - Клиент: задайте `protocol: MODERN` за всеки
    `spring.ai.mcp.client.streamable-http.connections.<name>` вход. Вижте
    [MCP 2026-07-28 („Съвременни“) връзки](https://github.com/spring-projects/spring-ai/blob/v2.1.0/spring-ai-docs/src/main/antora/modules/ROOT/pages/api/mcp/mcp-client-boot-starter-docs.adoc).
- **LangChain4j** не е официалният MCP SDK. Списъкът с
  [SDK](https://modelcontextprotocol.io/docs/sdk) посочва
  `modelcontextprotocol/java-sdk` за Java. Пример с LangChain4j не доказва съответствие с
  2026-07-28.

## Наследеният режим без състояние не е юлският режим без състояние

Наследеният сървър без състояние на SDK (`McpStatelessSyncServer` с
`HttpServletStatelessServerTransport`) поддържа редакцията 2025-11-25 и по-старите
редакции. Стартирането му без сесии не го превръща в сървър за 2026-07-28.
В бележките към версия 2.2.0 е посочено, че новият протокол е в отделен пакет, „за да
се разграничи този „съвременен протокол без състояние“ от „наследената реализация без състояние““.
“

## Какво се променя

- Няма `initialize` ръкостискане. Съвременният сървър отхвърля `initialize`
  съобщение с грешка за неподдържана версия. Клиентите извикват `server/discover`или изпращат
  заявка директно.
- Всяка заявка съдържа версията на протокола, възможностите на клиента и информацията за клиента
  в `_meta`. Липсващ плик води до грешка Invalid Params (`-32602`), а
  неподдържана версия води до `-32022`.
- Няма `Mcp-Session-Id` заглавка. Състоянието се съхранява в идентификатори, издадени от сървъра,
  обвързани с извикващия.
- HTTP клиентите изпращат `Mcp-Method` и `Mcp-Name`, а сървърът проверява тези стойности
  спрямо тялото на заявката (`-32020` при несъответствие).
- Заявките, инициирани от сървъра, се заменят със заявки с няколко обмена:
  сървърът връща резултат с `resultType: "input_required"`. Roots,
  sampling и logging са
  [оттеглени](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
  Вижте
  [регистъра на промените](https://modelcontextprotocol.io/specification/2026-07-28/changelog).

## Ниво и разширения

Java е на ниво 2 в [списъка със SDK](https://modelcontextprotocol.io/docs/sdk).
На страницата за [нивата на SDK](https://modelcontextprotocol.io/community/sdk-tiers) се посочва, че
SDK на ниво 2 „се поддържат активно и работят за пълна поддръжка на спецификацията“.
Нивото никога не гарантира поддръжка на разширения: на същата страница се казва, че
разширенията на протокола, като Tasks, „не са задължителни за нито едно ниво“. Java SDK
2.2.0 посочва Tasks в раздела „Все още не се поддържа“ за
[сървъра](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md#not-yet-supported)
и изброява „Разширения, включително Tasks“ за
[клиента](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md#not-yet-supported).
Не твърдете, че Java поддържа разширения въз основа на тази карта.

## Изпълнете проверката за паритет

Java портът на
[урока за ядрото без състояние](../../17-stateless-core/solution/java/README.md) изпълнява
същите независими от езика тестове като решенията на Python, TypeScript и C# .
Използвайте Temurin JDK 25.0.5.1+2, Maven 3.9.x и Python 3.13.17. Изпълнете от
`03-GettingStarted\17-stateless-core\solution\java`:

```powershell
mvn -B -ntp clean verify
python -W error ..\..\test_protocol.py -- java -jar target\server.jar
python -W error ..\..\test_transcript.py -- java -jar target\server.jar
```

Очакван резултат:

- **Maven:** `Tests run: 3, Failures: 0, Errors: 0, Skipped: 0`.
- **Тест на протокола:** `Ran 5 tests` и `OK`.
- **Тест на транскрипта:** `Ran 1 test` и `OK`. Тестът възпроизвежда всичките девет стъпки
  от споделения транскрипт на обмена.

Тези проверки обхващат откриването, плика за всяка заявка и грешките за версията,
подсказките за кеширане при фиксиран ред на инструментите и идентификатор, обвързан с извикващия, при работа между
две реплики. Те не обхващат заявки с няколко обмена,
`subscriptions/listen`, ресурси или разширения.

## Изпълнете упражнението със стария peer

Упражнението със стария peer за [Java](../solution/java/README.md) свързва съвременните и наследените клиенти на SDK 2.2.0
към същите фиксирани Python peer-и като решението на Python и проверява обмена. Използвайте същите JDK и Maven, както и Python 3.10 или
по-нова версия, като
по-нова версия `python`. Изпълнете от
`03-GettingStarted\20-migrate-legacy-peer\solution\java`:

```powershell
mvn -B -ntp verify
```

Очакван резултат `Tests run: 19, Failures: 0, Errors: 0, Skipped: 0`. Тестовете
установиха следното за SDK 2.2.0:

- **Няма автоматично връщане към предишен режим.** Съвременният клиент никога не изпраща
  `initialize`, а наследеният клиент винаги го прави. Изборът на пакет е
  избор на епоха, така че решението преминава към предишния режим само ако изрично го изберете.
- **Съвременният клиент не проверява съвместимостта самостоятелно.** Първо извикайте `discover()` .
  Без това заявка `tools/call` към peer от 2025-11-25 успява без грешка,
  защото клиентът приема липсващ `resultType` за завършен. Само проследяващ
  предпазен механизъм открива това.
- **Съвременният клиент не проверява `structuredContent`** спрямо
  `outputSchema`. Решението извършва проверка с помощта на
  `JsonSchemaValidator`. Наследеният клиент проверява само когато извикате
  `enableCallToolSchemaCaching(true)`.
- **HTTP 401 и 403 се получават като `McpHttpStatusException`** състояние,
  заглавки и тяло, така че `WWW-Authenticate` предизвикателството се запазва. Решението
  никога не изпраща `initialize` след тях.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от отговорност**:
Този документ е преведен с помощта на AI преводачески услуга [Co-op Translator](https://github.com/Azure/co-op-translator). Въпреки че се стремим към точност, моля имайте предвид, че автоматизираните преводи могат да съдържат грешки или неточности. Оригиналният документ на неговия роден език трябва да се счита за авторитетен източник. За критична информация се препоръчва професионален човешки превод. Ние не носим отговорност за каквито и да е недоразумения или неправилни тълкувания, произтичащи от използването на този превод.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->