# Карта за миграция на Java

> Този урок е насочен към [спецификацията MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Използвайте тази карта, за да мигрирате Java MCP участник от редакцията от 2025-11-25 към
2026-07-28. Тя обхваща само съответствието на основните функции и няма упражнения за разширения.

## Изберете библиотеката

- **Официален SDK.** Използвайте MCP Java SDK 2.2.0 (`io.modelcontextprotocol.sdk:mcp`).
  API-то за 2026-07-28 е в `io.modelcontextprotocol.modern.server` (входна
  точка `McpServer`) и `io.modelcontextprotocol.modern.client` (точка за вход
  `McpClient`). Наследените `io.modelcontextprotocol.server` и
  `io.modelcontextprotocol.client` пакети са непроменени и все така поддържат
  по-старите редакции. Избирате протокола, като изберете пакета. Вижте
  [бележките към версия 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
  и
  [ръководството за съвременен сървър](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md).
- **Spring AI 2.1.0.** Изберете изрично съвременния протокол. Без настройката
  сървърът или връзката остават на наследения протокол:
  - Сървър: `spring.ai.mcp.server.protocol=MODERN`. Вижте
    [MCP 2026-07-28 („Съвременни“) сървъри](https://github.com/spring-projects/spring-ai/blob/v2.1.0/spring-ai-docs/src/main/antora/modules/ROOT/pages/api/mcp/mcp-modern-server-boot-starter-docs.adoc).
  - Клиент: задайте `protocol: MODERN` за всеки
    `spring.ai.mcp.client.streamable-http.connections.<name>` вход. Вижте
    [MCP 2026-07-28 („Съвременни“) връзки](https://github.com/spring-projects/spring-ai/blob/v2.1.0/spring-ai-docs/src/main/antora/modules/ROOT/pages/api/mcp/mcp-client-boot-starter-docs.adoc).
- **LangChain4j** не е официалният MCP SDK. В
  [списъка със SDK](https://modelcontextprotocol.io/docs/sdk) е посочен
  `modelcontextprotocol/java-sdk` за Java. Пример с LangChain4j не доказва съответствие с
  2026-07-28.

## Наследеният stateless не е юлският stateless

Наследеният stateless сървър на SDK (`McpStatelessSyncServer` с
`HttpServletStatelessServerTransport`) поддържа 2025-11-25 и по-стари
редакции. Стартирането му без сесии не го превръща в сървър за 2026-07-28.
В бележките към версия 2.2.0 се посочва, че новият протокол е в собствен пакет „за да се
разграничи този „съвременен, stateless“ протокол от „наследената, stateless“
реализация“.

## Какво се променя

- Няма `initialize` ръкостискане. Съвременният сървър отхвърля `initialize`
  с грешка за неподдържана версия. Клиентите извикват `server/discover`, или изпращат
  заявка директно.
- Всяка заявка съдържа версията на протокола, възможностите на клиента и
  информацията за клиента в `_meta`. При липсващ плик се връща Invalid Params (`-32602`), а при
  неподдържана версия се връща `-32022`.
- Няма `Mcp-Session-Id` заглавка. Състоянието се съхранява в идентификатори, издавани от сървъра,
  които са обвързани с извикващия.
- HTTP клиентите изпращат `Mcp-Method` и `Mcp-Name`, а сървърът ги проверява
  спрямо тялото (`-32020` при несъответствие).
- Заявките, инициирани от сървъра, се заменят със заявки с няколко обмени:
  сървърът връща резултат с `resultType: "input_required"`. Roots,
  семплирането и регистрирането са
  [отхвърлени](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
  Вижте
  [журнала на промените](https://modelcontextprotocol.io/specification/2026-07-28/changelog).

## Ниво и разширения

Java е от ниво 2 в [списъка със SDK](https://modelcontextprotocol.io/docs/sdk).
На [страницата за нивата на SDK](https://modelcontextprotocol.io/community/sdk-tiers) се посочва, че
SDK-тата от ниво 2 „се поддържат активно и работят за пълна поддръжка на
спецификацията“. Нивото никога не гарантира поддръжка на разширения: на същата страница се посочва, че
разширенията на протокола, като Tasks, „не са задължителни за никое ниво“. В Java SDK
2.2.0 Tasks са посочени като „Все още неподдържани“ за
[сървъра](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md#not-yet-supported)
а за
[клиента](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md#not-yet-supported).
Не твърдете въз основа на тази карта, че Java поддържа разширения.

## Изпълнете проверката за съответствие

Java портът на
[урока за stateless ядрото](../../17-stateless-core/solution/java/README.md) изпълнява
същите езиково независими тестове като решенията на Python, TypeScript и C# .
Използвайте Temurin JDK 25.0.5.1+2, Maven 3.9.x и Python 3.13.17. От
`03-GettingStarted\17-stateless-core\solution\java`:

```powershell
mvn -B -ntp clean verify
python -W error ..\..\test_protocol.py -- java -jar target\server.jar
python -W error ..\..\test_transcript.py -- java -jar target\server.jar
```

Очаква се:

- **Maven:** `Tests run: 3, Failures: 0, Errors: 0, Skipped: 0`.
- **тест за протокола:** `Ran 5 tests` и `OK`.
- **тест на транскрипта:** `Ran 1 test` и `OK`. Тестът възпроизвежда и деветте стъпки
  от общия wire транскрипт.

Тези проверки обхващат откриването, плика на всяка заявка и грешките за версията,
подсказките за кеширане с фиксиран ред на инструментите и идентификатор, обвързан с извикващия, между
две реплики. Те не обхващат заявки с няколко обмени,
`subscriptions/listen`, ресурси или разширения.

## Изпълнете упражнението със стария участник

Упражнението [на Java със стар участник](../solution/java/README.md) свързва съвременните и наследените клиенти на SDK 2.2.0 към същите фиксирани Python участници като в решението на Python и проверява обмена по протокола.
Съвременните и наследените клиенти се свързват към същите фиксирани Python участници като в решението на Python и проверяват обмена по протокола. Използвайте същите JDK и Maven, както и Python 3.10 или
по-нова версия, като
по-нова версия, като `python`От
`03-GettingStarted\20-migrate-legacy-peer\solution\java`:

```powershell
mvn -B -ntp verify
```

Очаква се `Tests run: 19, Failures: 0, Errors: 0, Skipped: 0`. Тестовете
установиха следното за SDK 2.2.0:

- **Няма автоматично превключване към резервен вариант.** Съвременният клиент никога не изпраща
  `initialize`, а наследеният клиент винаги го прави. Изборът на пакет е
  избор на поколение, затова решението преминава към резервен вариант само ако изрично го поискате.
- **Съвременният клиент не проверява самостоятелно.** Първо извикайте `discover()` .
  Без това заявка `tools/call` към участник от 2025-11-25 успява без грешка,
  защото клиентът приема липсващото `resultType` за завършено. Само проследяване
  може да улови това.
- **Съвременният клиент не проверява `structuredContent`** спрямо
  `outputSchema`. Решението извършва проверка с помощта на
  `JsonSchemaValidator`. Наследеният клиент проверява само когато извикате
  `enableCallToolSchemaCaching(true)`.
- **HTTP 401 и 403 пристигат като `McpHttpStatusException`** състояния с код,
  заглавки и тяло, така че предизвикателството `WWW-Authenticate` се запазва. Решението
  никога не изпраща `initialize` след тях.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от отговорност**:
Този документ е преведен с помощта на AI преводачески услуга [Co-op Translator](https://github.com/Azure/co-op-translator). Въпреки че се стремим към точност, моля имайте предвид, че автоматизираните преводи могат да съдържат грешки или неточности. Оригиналният документ на неговия роден език трябва да се счита за авторитетен източник. За критична информация се препоръчва професионален човешки превод. Ние не носим отговорност за каквито и да е недоразумения или неправилни тълкувания, произтичащи от използването на този превод.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->