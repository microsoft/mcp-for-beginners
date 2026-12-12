# Безсъстоятелно ядро с Java

> Този урок е насочен към [спецификацията MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Научете за откриването, метаданните за всяка заявка, изричните дескриптори и междурепличното
упълномощаване с официалния MCP Java SDK. Прочетете
[урока и предупреждението за самоличност само за локална употреба](../../README.md) преди да стартирате HTTP
режим.

Този порт използва само съвременния API на SDK, `io.modelcontextprotocol.modern`. Той
не използва остарелите `io.modelcontextprotocol.server` и
`io.modelcontextprotocol.client` пакети или Spring. Работи като решенията на Python,
TypeScript и C# и преминава същите езиково независими тестове.

## Предварителни изисквания и настройка

Използвайте Eclipse Temurin JDK 25.0.5.1+2, Apache Maven 3.9.x и Python 3.13.17 за
тестовите изпълнители от стандартната библиотека. В тази директория:

```powershell
mvn -B -ntp clean verify
```

Това се компилира с `--release 25`, изпълнява три JUnit теста и създава два
изпълними JAR файла: `target\server.jar` и `target\client.jar`. При компилирането предупрежденията се третират като
грешки.

Фиксираните версии са:

- `io.modelcontextprotocol.sdk:mcp` 2.2.0 (`mcp-core` плюс JSON
  мапъра).
- `tomcat-embed-core` 11.0.29 — контейнера за сървлети, в който работи SDK
  `HttpServletMcpTransport`.
- `slf4j-simple` 2.0.20, който записва логове в stderr, така че STDIO да остане чист.
- JUnit 6.1.3.

Самият SDK включва `reactor-core` 3.9.0-RC1, което е версията,
`mcp-core` декларирана от 2.2.0. Този пример не я заменя.

Изходните файлове са в `src\main\java\com\microsoft\mcp\sample\stateless\`:

- `BasketTools.java` съдържа двата инструмента и общото хранилище за кошници:
  дескриптори, издавани от сървъра и обвързани с повикващия, срок на валидност от 300 секунди и
  ограничение от 100 кошници.
- `StatelessServer.java` изпълнява един SDK `McpServer` през STDIO или с `--http`
  изпълнява две реплики на Tomcat зад шлюз.
- `LocalBoundary.java` е филтър за сървлети с проверки на Origin, Host и
  токен за обучение. Той предава повикващия на SDK чрез контекста
  на транспорта.
- `Gateway.java` е HTTP шлюз с циклично разпределяне, който добавя `X-Replica` заглавка
  към всеки отговор.
- `StatelessClient.java` е клиентът на SDK: откриване, проверка на неподдържана версия,
  подсказки за кеша и дескриптор, който продължава работа на друга реплика.

## Изпълнение

```powershell
java -jar target\client.jar
```

Клиентът стартира `target\server.jar` през STDIO и извежда:

```text
Discovered 2026-07-28: complete
Unsupported version rejected: -32022
Cache hints: ttlMs=0, cacheScope=private
Created on stdio; continued on stdio
Documents: guide
```

Клиентът фиксира версията на ревизията и извършва реално откриване без
резервен режим за остарели версии.

За HTTP оставете този сървър да работи:

```powershell
java -jar target\server.jar --http
```

Той извежда `{"url":"http://127.0.0.1:8017/mcp"}`. Използвайте `--port 0` за да изберете
свободен порт. В друг терминал:

```powershell
java -jar target\client.jar --url http://127.0.0.1:8017/mcp
```

Очаквайте `Created on A; continued on B` (или `B` след което `A`) и
`Documents: guide`. Спрете сървъра с Ctrl+C.

## Проверка

```powershell
mvn -B -ntp clean verify
python -W error ..\..\test_protocol.py -- java -jar target\server.jar
python -W error ..\..\test_transcript.py -- java -jar target\server.jar
$inspector = "@modelcontextprotocol/inspector@2.18.0"
npx --yes $inspector --cli --protocol-era modern --transport stdio `
  --method tools/list java -jar target\server.jar
npx --yes $inspector --cli --protocol-era modern --transport stdio `
  --method tools/call --tool-name create_basket java -jar target\server.jar
```

Очаквайте:

- **Maven:** `Tests run: 3, Failures: 0, Errors: 0, Skipped: 0`.
- **Тест на протокола:** пет успешни теста.
- **Тест на стенограмата:** един успешен тест, който възпроизвежда и деветте стъпки от
  общата стенограма на комуникацията.
- **Инспектор:** два изброени инструмента, в този ред: `create_basket` след това
  `add_document`.

Тестовете стартират и спират собствени сървъри. Данните за произхода на API и ограниченията на доказателствата
са в [урока](../../README.md#inspector-and-source-provenance).

## Какво прави и какво не прави Java SDK тук

SDK обработва основната част на протокола. В този пример то се използва за:

- `server/discover` и обвивката за всяка заявка. Заявка без `_meta` обвивката
  `_meta` получава грешка Invalid Params (`-32602`). Неподдържана версия води до грешка
  `-32022`, в която са изброени поддържаните версии в `data.supported`.
- Подсказки за кеша. `ToolsFeature.ofSync` по подразбиране `tools/list` е `ttlMs=0` и
  `cacheScope=private`. Хранилището връща инструментите във фиксиран ред.
- Проверка дали `Mcp-Method` и `Mcp-Name` заглавките съвпадат с тялото, като при несъответствие се извежда
  `-32020` .
- Валидиране на аргументите на инструментите и структурираните резултати спрямо схемите за вход
  и изход на всеки инструмент.
- Проверки на заглавката Host чрез `DefaultServerTransportSecurityValidator`.
- При HTTP няма заглавка за сесия. Всяка заявка се обработва самостоятелно, така че
  шлюзът може да я изпрати към която и да е реплика.

Примерът добавя някои неща сам, а някои части не са реализирани:

- **Проверка на Origin.** Урокът приема само `http` Origins за
  `localhost` или `127.0.0.1`; празните Origin и Origin, които не са от loopback адрес, получават отговор 403.
- **Самоличност на повикващия.** Съпоставянето на bearer токен с повикващия е примерен код и
  приема само двата документирани локални токена за обучение. SDK предоставя
  `contextExtractor` куката, която предава повикващия на инструментите. При STDIO няма
  заглавки, затова повикващият е `local-process`.
- **Проверка на неподдържана версия.** Клиентът на SDK винаги изпраща собствената си версия на протокола.
  Клиентът създава обвивката на заявката `1900-01-01` ръчно и
  я изпраща чрез метода `exchange` на транспорта на SDK.
- **Реплики и шлюз.** И двете реплики работят в една JVM и споделят хранилището за кошници
  и ключа, който запечатва състоянието на заявките с няколко обмени. Флот от
  отделни процеси би изисквал база данни и конфигуриран споделен ключ. Шлюзът е
  примерен код, а не част от SDK.
- **Не е тествано.** Заявки с няколко обмена (`input_required`),
  `subscriptions/listen`, а ресурсите се поддържат от SDK, но не се използват
  в този урок, затова тестовете не ги проверяват.
- **Не се поддържа.** Разширението Tasks не се поддържа от Java SDK 2.2.0
  ([сървър](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md#not-yet-supported),
  [клиент](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md#not-yet-supported)).
  Този пример не претендира за поддръжка на разширението.
- **Стабилност на API.** Съвременният API може да се промени в минорни версии до 3.0.
- **Временни директории.** Tomcat създава празни временни директории в
  `%TEMP%\mcp-for-beginners-17-java`. Можете да ги изтриете след изпълнение.

## Разлики при миграцията

Това са промените спрямо Java сървър, написан за ревизията от 2025-11-25.
Източници:
[бележките към изданието на Java SDK 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0),
[CHANGELOG](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/CHANGELOG.md),
[MCP Server (2026-07-28)](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md),
[MCP Client (2026-07-28)](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md),
и [журналът с промени в спецификацията](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
За промените в API в серията 2.x вижте
[MIGRATION-2.0.md](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/MIGRATION-2.0.md).

- **Избор на API.** Сървър от периода на 2025-11-25 използва остарелия
  `io.modelcontextprotocol.server.McpServer`. Този сървър използва
  `io.modelcontextprotocol.modern.server.McpServer`. Протокола избирате, като
  избирате пакета; нищо не се превключва автоматично.
- **Начално договаряне.** Обменът `initialize` и `notifications/initialized` е
  премахнат. Съвременният сървър отхвърля `initialize` с грешка за неподдържана версия. Клиентите извикват
  , или изпращат заявка директно. `server/discover`Възможности и версия
- **Те се договаряха веднъж за всяка връзка. Сега.** всяка заявка ги съдържа в
  , а `_meta`
  (`io.modelcontextprotocol/protocolVersion`, `clientCapabilities`Сесии
  `clientInfo`).
- **Няма.** заглавка и няма състояние за отделна сесия. `Mcp-Session-Id` Сървърът не изпраща заглавка за сесия. Състоянието се съхранява в дескриптори, издавани от сървъра и
  обвързани с повикващия.
  HTTP заглавки
- **Клиентите изпращат.** и `Mcp-Method` , а сървърът `Mcp-Name`ги проверява спрямо тялото.
  Каталози
- **Спецификациите, регистрирани на сървъра, се заменят с.** хранилища, които реализирате, например
  , с подсказки за `McpSyncToolRepository`кеша.
  Заявки от сървъра към клиента
- **Вземането на образци, заявките за допълнителна информация, корените и ping се.** заменят с
  резултати. Корените, вземането на образци и регистрирането на събития са `input_required` оттеглени.
  Остарялата опция без състояние

с (`McpStatelessSyncServer` не е протоколът от 2026-07-28. Тя все още
`HttpServletStatelessServerTransport`) използва 2025-11-25 и по-ранни ревизии. Бележките към изданието 2.2.0 посочват, че съвременният
пакет съществува „за да се разграничи този „съвременен, без състояние“ протокол от
„остарялата реализация без състояние““. Ако използвате Spring AI 2.1.0, изберете
изрично режима; остарялата настройка по подразбиране не прави сървъра съвместим с
`MODERN` протокола от
2026-07-28.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от отговорност**:
Този документ е преведен с помощта на AI преводачески услуга [Co-op Translator](https://github.com/Azure/co-op-translator). Въпреки че се стремим към точност, моля имайте предвид, че автоматизираните преводи могат да съдържат грешки или неточности. Оригиналният документ на неговия роден език трябва да се счита за авторитетен източник. За критична информация се препоръчва професионален човешки превод. Ние не носим отговорност за каквито и да е недоразумения или неправилни тълкувания, произтичащи от използването на този превод.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->