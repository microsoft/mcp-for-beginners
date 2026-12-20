# Језгро без стања са Java

> Ова лекција се односи на [спецификацију MCP-а од 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Научите откривање, метаподатке за сваки захтев, експлицитне ручке и ауторизацију између реплика
помоћу званичног MCP Java SDK-а. Прочитајте
[лекцију и упозорење о идентитету само за локалну употребу](../../README.md) пре покретања HTTP
режима.

Овај порт користи само савремени API SDK-а, `io.modelcontextprotocol.modern`. Он
не користи застареле `io.modelcontextprotocol.server` нити
`io.modelcontextprotocol.client` пакете нити Spring. Понаша се као Python,
TypeScript и C# решења и пролази исте језички независне тестове.

## Предуслови и подешавање

Користите Eclipse Temurin JDK 25.0.5.1+2, Apache Maven 3.9.x и Python 3.13.17 за
стандардне тестне покретаче из стандардне библиотеке. У овом директоријуму:

```powershell
mvn -B -ntp clean verify
```

Ово се компајлира помоћу `--release 25`, покреће три JUnit теста и прави два
извршива JAR-а: `target\server.jar` и `target\client.jar`. Упозорења при компилацији третирају се као
грешке.

Фиксиране верзије су:

- `io.modelcontextprotocol.sdk:mcp` 2.2.0 (`mcp-core` плус Jackson 3 JSON
  мапирач).
- `tomcat-embed-core` 11.0.29, servlet контејнер који покреће SDK-ов
  `HttpServletMcpTransport`.
- `slf4j-simple` 2.0.20, који бележи поруке у stderr да би STDIO остао чист.
- JUnit 6.1.3.

Сам SDK повлачи зависност `reactor-core` 3.9.0-RC1, што је верзија коју
`mcp-core` наводи 2.2.0. Овај пример је не замењује.

Изворне датотеке су у `src\main\java\com\microsoft\mcp\sample\stateless\`:

- `BasketTools.java` има два алата и заједничко складиште корпи:
  ручке које издаје сервер и које су везане за позиваоца, рок важења од 300 секунди и
  ограничење од 100 корпи.
- `StatelessServer.java` покреће један SDK `McpServer` у STDIO режиму или, уз `--http`
  покреће две Tomcat реплике иза мрежног пролаза.
- `LocalBoundary.java` је servlet филтер са проверама Origin, Host и
  токена за подучавање. Прослеђује позиваоца SDK-у преко контекста
  транспорта.
- `Gateway.java` је HTTP мрежни пролаз са кружном расподелом захтева који сваком одговору додаје `X-Replica` заглавље
  .
- `StatelessClient.java` је SDK клијент: откривање, проба неподржане
  верзије, наговештаји кеша и ручка која наставља рад на другој реплици.

## Покретање

```powershell
java -jar target\client.jar
```

Клијент покреће `target\server.jar` преко STDIO-а и исписује:

```text
Discovered 2026-07-28: complete
Unsupported version rejected: -32022
Cache hints: ttlMs=0, cacheScope=private
Created on stdio; continued on stdio
Documents: guide
```

Клијент фиксира ревизију и обавља стварно откривање, без резервног преласка на застарелу верзију.
преласка.

За HTTP оставите овај сервер покренут:

```powershell
java -jar target\server.jar --http
```

Исписује `{"url":"http://127.0.0.1:8017/mcp"}`. Користите `--port 0` да бисте изабрали
слободан порт. У другом терминалу:

```powershell
java -jar target\client.jar --url http://127.0.0.1:8017/mcp
```

Очекујте `Created on A; continued on B` (или `B` затим `A`) и
`Documents: guide`. Зауставите сервер помоћу Ctrl+C.

## Провера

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

Очекује се:

- **Maven:** `Tests run: 3, Failures: 0, Errors: 0, Skipped: 0`.
- **Тест протокола:** пет успешних тестова.
- **Тест транскрипта:** један успешан тест који поново извршава свих девет корака
  заједничког транскрипта протокола.
- **Инспектор:** два наведена алата, овим редоследом: `create_basket` затим
  `add_document`.

Тестови сами покрећу и заустављају сервере. Подаци о пореклу API-ја и ограничењима доказа
налазе се у [лекцији](../../README.md#inspector-and-source-provenance).

## Шта Java SDK овде ради, а шта не ради

SDK обрађује језгро протокола. Овај пример се ослања на њега за:

- `server/discover` и омотач за сваки захтев. `_meta` Захтев без
  `_meta` добија грешку Invalid Params (`-32602`). Неподржана верзија доводи до грешке
  `-32022`, при чему су подржане верзије наведене у `data.supported`.
- Најаве кеша. `ToolsFeature.ofSync` подразумевано `tools/list` на `ttlMs=0` и
  `cacheScope=private`. Репозиторијум враћа алате увек истим редоследом.
- Проверу да се заглавља `Mcp-Method` и `Mcp-Name` подударају са телом, уз
  `-32020` у случају неподударности.
- Проверу аргумената алата и структурираних резултата у односу на улазне
  и излазне шеме сваког алата.
- Провере заглавља Host преко `DefaultServerTransportSecurityValidator`.
- Преко HTTP-а нема заглавља сесије. Сваки захтев се обрађује засебно, тако да
  мрежни пролаз може да га пошаље било којој реплици.

Сам пример додаје неке ствари, а неки делови нису имплементирани:

- **Провера Origin-а.** Лекција прихвата само `http` Origin порекла за
  `localhost` или `127.0.0.1`; празни Origin-и и Origin-и који нису loopback добијају одговор 403.
- **Идентитет позиваоца.** Мапирање bearer токена на позиваоца је део кода примера и
  прихвата само два документована локална токена за подучавање. SDK обезбеђује
  `contextExtractor` куку која прослеђује позиваоца алатима. У STDIO режиму нема
  заглавља, па је позивалац `local-process`.
- **Проба неподржане верзије.** SDK клијент увек шаље сопствену верзију протокола
  Клијент ручно прави омотач `1900-01-01` захтева и
  шаље га методом `exchange` транспорта SDK-а.
- **Реплике и мрежни пролаз.** Обе реплике раде у једном JVM-у и деле складиште корпи
  и кључ који запечаћује стање захтева за више повратних путовања. За групу
  засебних процеса била би потребна база података и подешен заједнички кључ. Мрежни
  пролаз је код примера, није део SDK-а.
- **Није тестирано.** Захтеви за више повратних путовања (`input_required`),
  `subscriptions/listen`, а SDK подржава и ресурсе, али се они не користе
  у овој лекцији, па их тестови не проверавају.
- **Није подржано.** Java SDK 2.2.0 не подржава проширење Tasks
  ([сервер](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md#not-yet-supported),
  [клијент](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md#not-yet-supported)).
  Овај пример не тврди да подржава проширење.
- **Стабилност API-ја.** Савремени API може да се мења у мањим издањима све до верзије 3.0.
- **Привремени директоријуми.** Tomcat прави празне привремене директоријуме у
  `%TEMP%\mcp-for-beginners-17-java`. Можете да их избришете након покретања.

## Разлике при миграцији

Ово су промене у односу на Java сервер написан за ревизију од 2025-11-25.
Извори:
[напомене о издању Java SDK-а 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0),
[ДНЕВНИК ПРОМЕНА](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/CHANGELOG.md),
[MCP сервер (2026-07-28)](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md),
[MCP клијент (2026-07-28)](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md),
и [дневник промена спецификације](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
За промене API-ја унутар линије 2.x погледајте
[MIGRATION-2.0.md](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/MIGRATION-2.0.md).

- **Избор API-ја.** Сервер из периода ревизије од 2025-11-25 користи застарели
  `io.modelcontextprotocol.server.McpServer`. Овај сервер користи
  `io.modelcontextprotocol.modern.server.McpServer`. Протокол бирате тако што
  изаберете пакет; ништа се не пребацује аутоматски.
- **Руковање успостављањем везе.** Тхе `initialize` и `notifications/initialized` размена је
  уклоњена. Савремени сервер одбија `initialize` грешком неподржане верзије. Клијенти позивају
  , или шаљу захтев директно. `server/discover`Могућности и верзија
- **О њима се преговарало једном по вези. Сада.** се преговарало једном по вези. Сада
  их сваки захтев садржи у `_meta`
  (`io.modelcontextprotocol/protocolVersion`, `clientCapabilities`, и
  `clientInfo`).
- **Сесије.** Нема `Mcp-Session-Id` заглавља нити стања по сесији.
  Сервер не шаље заглавље сесије. Стање се чува у ручкама које издаје сервер,
  везаним за позиваоца.
- **HTTP заглавља.** Клијенти шаљу `Mcp-Method` и `Mcp-Name`, а сервер
  их проверава у односу на тело.
- **Каталози.** Спецификације регистроване на серверу замењују
  репозиторијуми које имплементирате, као што је `McpSyncToolRepository`, са наговештајима
  кеша.
- **Захтеви од сервера ка клијенту.** Sampling, elicitation, roots и ping су
  замењени `input_required` резултатима. Roots, sampling и logging су
  застарели.

Застарела опција без стања (`McpStatelessSyncServer` са
`HttpServletStatelessServerTransport`) није протокол од 2026-07-28. И даље говори
ревизијом од 2025-11-25 и старијим ревизијама. У напоменама о издању 2.2.0 пише да савремени
пакет постоји „да би се овај ’савремени протокол без стања’ разликовао од
имплементације ’застарелог протокола без стања’“. Ако користите Spring AI 2.1.0, изаберите
`MODERN` режим експлицитно; подразумевани застарели режим не чини сервер усаглашеним са
2026-07-28.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Изјава о одрицању одговорности**:
Овај документ је преведен коришћењем услуге за аутоматски превод [Co-op Translator](https://github.com/Azure/co-op-translator). Иако тежимо тачности, имајте у виду да аутоматски преводи могу садржати грешке или нетачности. Оригинални документ на његовом изворном језику треба сматрати ауторитативним извором. За критичне информације препоручује се професионални људски превод. Нисмо одговорни за било каква неспоразума или погрешна тумачења која произилазе из коришћења овог превода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->