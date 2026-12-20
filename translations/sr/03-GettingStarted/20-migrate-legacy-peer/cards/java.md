# Java картица за миграцију

> Ова лекција је намењена спецификацији [MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Користите ову картицу да пребаците Java MCP равноправни чвор са ревизије од 2025-11-25 на
2026-07-28. Обухвата само паритет основних функција и нема вежби за проширења.

## Избор библиотеке

- **Званични SDK.** Користите MCP Java SDK 2.2.0 (`io.modelcontextprotocol.sdk:mcp`).
  API за 2026-07-28 налази се у `io.modelcontextprotocol.modern.server` (тачки
  уласка `McpServer`) и `io.modelcontextprotocol.modern.client` (тачка уласка
  `McpClient`). Застарели `io.modelcontextprotocol.server` и
  `io.modelcontextprotocol.client` пакети су непромењени и и даље користе
  старије ревизије. Протокол бирате избором пакета. Погледајте
  [напомене о издању 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
  и
  [водич за савремене сервере](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md).
- **Spring AI 2.1.0.** Изричито изаберите савремени протокол. Без
  ове поставке, сервер или веза остају на застарелом протоколу:
  - Сервер: `spring.ai.mcp.server.protocol=MODERN`Погледајте
    [MCP 2026-07-28 („савремени“) сервери](https://github.com/spring-projects/spring-ai/blob/v2.1.0/spring-ai-docs/src/main/antora/modules/ROOT/pages/api/mcp/mcp-modern-server-boot-starter-docs.adoc).
  - Клијент: подесите `protocol: MODERN` за сваки
    `spring.ai.mcp.client.streamable-http.connections.<name>` улазак. Погледајте
    [MCP 2026-07-28 („савремене“) везе](https://github.com/spring-projects/spring-ai/blob/v2.1.0/spring-ai-docs/src/main/antora/modules/ROOT/pages/api/mcp/mcp-client-boot-starter-docs.adoc).
- **LangChain4j** није званични MCP SDK. На
  [списку SDK-ова](https://modelcontextprotocol.io/docs/sdk) наведени су
  `modelcontextprotocol/java-sdk` за Java. Пример за LangChain4j не доказује усаглашеност са
  2026-07-28.

## Застарело без стања није исто што и јулско без стања

Застарели сервер SDK-а без стања (`McpStatelessSyncServer` са
`HttpServletStatelessServerTransport`) користи 2025-11-25 и старије
ревизије. То што га покрећете без сесија не чини га сервером за 2026-07-28.
У напоменама о издању 2.2.0 наводи се да је нови протокол смештен у засебан пакет „како би се
разликовао овај ’савремени протокол без стања’ од ’застареле имплементације без стања’
“.

## Шта се мења

- Нема `initialize` руковања протоколом. Савремени сервер одбија `initialize`
  захтев уз грешку неподржане верзије. Клијенти позивају `server/discover`, или директно шаљу
  захтев.
- Сваки захтев садржи верзију протокола, могућности клијента и информације о клијенту
  у `_meta`. Ако омотач недостаје, добија се Invalid Params (`-32602`), а
  неподржана верзија доводи до грешке `-32022`.
- Нема `Mcp-Session-Id` заглавља. Стање се чува у ручкама које издаје сервер
  и које су везане за позиваоца.
- HTTP клијенти шаљу `Mcp-Method` и `Mcp-Name`, а сервер их проверава
  у односу на тело захтева (`-32020` када се не поклапају).
- Захтеве које покреће сервер замењују захтеви са више повратних размена:
  сервер враћа резултат са `resultType: "input_required"`Корени,
  узорковање и евидентирање су
  [застарели](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
  Погледајте
  [дневник промена](https://modelcontextprotocol.io/specification/2026-07-28/changelog).

## Нивои и проширења

Java је на нивоу 2 на [списку SDK-ова](https://modelcontextprotocol.io/docs/sdk).
На [страници о нивоима SDK-ова](https://modelcontextprotocol.io/community/sdk-tiers) пише
да се SDK-ови нивоа 2 „активно одржавају и раде на пуној подршци спецификације“.
Ниједан ниво не обећава подршку за проширења: на истој страници пише
да „проширења протокола, као што су Tasks, нису обавезна ни за један ниво“. Java SDK
2.2.0 наводи Tasks као „Још није подржано“ за
[сервер](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md#not-yet-supported)
и наводи „Проширења, укључујући Tasks“ за
[клијента](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md#not-yet-supported).
Не тврдите да Java подржава проширења на основу ове картице.

## Покрените проверу паритета

Java порт
[лекције о основном протоколу без стања](../../17-stateless-core/solution/java/README.md) покреће
исте језички независне тестове као решења у Python-у, TypeScript-у и C-у# .
Користите Temurin JDK 25.0.5.1+2, Maven 3.9.x и Python 3.13.17. Из
`03-GettingStarted\17-stateless-core\solution\java`:

```powershell
mvn -B -ntp clean verify
python -W error ..\..\test_protocol.py -- java -jar target\server.jar
python -W error ..\..\test_transcript.py -- java -jar target\server.jar
```

Очекује се:

- **Maven:** `Tests run: 3, Failures: 0, Errors: 0, Skipped: 0`.
- **тест протокола:** `Ran 5 tests` и `OK`.
- **тест транскрипта:** `Ran 1 test` и `OK`. Тест репродукује свих девет корака
  заједничког транскрипта комуникације.

Ове провере обухватају откривање, омотач за сваки захтев и грешке верзије,
наговештаје кеширања са фиксним редоследом алата и ручку везану за позиваоца кроз
две реплике. Не обухватају захтеве са више повратних размена,
`subscriptions/listen`, ресурсе нити било које проширење.

## Покрените вежбу са старим равноправним чвором

Вежба [за Java клијента и стари равноправни чвор](../solution/java/README.md) повезује савремене и застареле клијенте SDK-а 2.2.0
са истим замрзнутим Python равноправним чворовима као Python решење и проверава комуникацију. Користите исти JDK и Maven, као и Python 3.10 или
новији, као
што је `python`. Из
`03-GettingStarted\20-migrate-legacy-peer\solution\java`:

```powershell
mvn -B -ntp verify
```

Очекује се `Tests run: 19, Failures: 0, Errors: 0, Skipped: 0`. Тестови
су утврдили следеће о SDK-у 2.2.0:

- **Нема аутоматског резервног пребацивања.** Савремени клијент никада не шаље
  `initialize`, а застарели клијент то увек ради. Избор пакета значи
  избор епохе, па решење прелази на резервну опцију само ако то изричито затражите.
- **Савремени клијент не испитује подршку самостално.** Прво позовите `discover()` .
  Без тога, `tools/call` захтев ка равноправном чвору са верзијом 2025-11-25 успева без грешке,
  јер клијент одсуство `resultType` третира као потпуно. То открива само заштита
  транскрипта.
- **Савремени клијент не проверава `structuredContent`** у односу на
  `outputSchema`. Решење врши проверу помоћу SDK-овог
  `JsonSchemaValidator`. Застарели клијент проверава само када позовете
  `enableCallToolSchemaCaching(true)`.
- **HTTP 401 и 403 стижу као `McpHttpStatusException`** са статусом,
  заглављима и телом, па изазов остаје сачуван. Решење `WWW-Authenticate` никада не шаље
  после њих. `initialize` после њих.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Изјава о одрицању одговорности**:
Овај документ је преведен коришћењем услуге за аутоматски превод [Co-op Translator](https://github.com/Azure/co-op-translator). Иако тежимо тачности, имајте у виду да аутоматски преводи могу садржати грешке или нетачности. Оригинални документ на његовом изворном језику треба сматрати ауторитативним извором. За критичне информације препоручује се професионални људски превод. Нисмо одговорни за било каква неспоразума или погрешна тумачења која произилазе из коришћења овог превода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->