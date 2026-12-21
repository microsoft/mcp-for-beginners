# Java клијент за elicitation у URL режиму

> Ова лекција обрађује [спецификацију MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ово је Java порт клијента из `url_client.py`, клијента из лекције за
[лабораторију URL режима](../../README.md#run-the-url-mode-lab). Користи само савремени
API (`io.modelcontextprotocol.modern`) званичног
[MCP Java SDK 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
и комуницира са Python `url_server.py`. За ову лабораторију не постоји Java сервер.

Клијент приказује назив сервера, пун URL и одредишни хост, а затим
тражи потврду пре него што било шта отвори. Никада не шаље захтев самом URL-у и
сазнаје исход само поновним покушајем првобитног `tools/call`.

## Предуслови

- Temurin JDK 25 (проверено са верзијом 25.0.5.1+2) и Maven 3.9.x.
- Окружење [Python решења](../python/README.md) у ком се покрећу
  `url_server.py` и провера паритета.

## Изградња и тестирање

У `solution/java`:

```powershell
mvn -B -ntp verify
```

Очекујте `Tests run: 4, Failures: 0, Errors: 0, Skipped: 0` и
`BUILD SUCCESS`. Изградња уписује `target/url-client.jar`.

## Покретање

Преко STDIO-а, клијент покреће `../python/url_server.py` са `python` из
свог `PATH`. Активирајте Python окружење, а затим у `solution/java`:

```powershell
java -jar target/url-client.jar
```

Додајте `--python <path>` да бисте користили други интерпретатор, `--no-browser` да бисте исписали
URL уместо да отворите прегледач, или `--city` да бисте променили град.

Унесите `open`. Отвара се страница у подразумеваном прегледачу. Пријавите се као `local-process`,
унесите измишљени кључ, на пример `demo-key-12345`, па изаберите **Повежи**. Вратите се у
терминал и притисните Enter.

За HTTP, покрените сервер у `solution/python` са активираним окружењем:

```powershell
python -W error url_server.py --http
```

Затим, у другом терминалу у `solution/java`:

```powershell
java -jar target/url-client.jar --url http://127.0.0.1:8118/mcp
```

Клијент шаље `Bearer local-alice`, па се пријавите на страницу као `local-alice`.
У овом покретању је коришћен `--no-browser`, а Enter је притиснут једном пре него што је корак у прегледачу
довршен. Порт и ID везе разликују се при сваком покретању:

<!-- markdownlint-disable MD013 -->
```text
input_required: original request has ended
Server "Demo forecast" (http://127.0.0.1:8118/mcp) asks you to open a page in your browser.
Reason: Enter your demo forecast API key on this page. It goes only to the server.
Full URL: http://127.0.0.1:51035/connect/upDePQfO-eOTSLVNw0i6l0FduiDzpPrE
Destination: >>> 127.0.0.1:51035 <<<
Warning: Loopback HTTP is for local development only.
open / decline / cancel: open
Copy the full URL above into your browser.
Finish in the browser, then press Enter to retry (or type cancel):
input_required: original request has ended
The server says the browser step isn't finished yet.
Finish in the browser, then press Enter to retry (or type cancel):
complete: Demo forecast for Seattle: mild and dry (made-up data). Your key stayed on the server.
```
<!-- markdownlint-enable MD013 -->

Поново покрените сервер, покрените клијент и унесите `decline` да бисте видели јасан
неуспешан исход:

```text
open / decline / cancel: decline
error: decline: the demo service isn't connected, so no forecast was fetched
```

## Проверите паритет са Python клијентом

Када је Python окружење активно, у `solution/java`, након изградње:

```powershell
python -W error parity_check.py
```

Очекујте `Ran 6 tests` и `OK`. Сваки сценарио покреће нови `url_server.py`,
јер сервер памти повезани кључ. Скрипта уноси одговоре те особе
и опонаша прегледач: учитава страницу, а затим шаље образац са
сопственим `Origin`. Не отвара се прави прегледач. Тестови доказују следеће:

- `test_http_open_connect_and_retry`: када се занемаре портови и ID-ови везе,
  транскрипти за Java и Python су идентични. Оба приказују сагласност, рани
  поновни покушај, корак у прегледачу, а затим `complete:`.
- `test_http_decline`: идентични транскрипти који се завршавају са `error: decline:`.
- `test_http_unrecognized_answer_cancels`: идентични транскрипти;
  непрепознат одговор отказује поступак и никада не отвара прегледач.
- `test_stdio_open_connect_and_retry`: идентични транскрипти преко STDIO-а, са
  пријавом `local-process` .
- `test_unknown_result_type_is_invalid_not_complete`: прокси мења завршни
  исход `resultType` у `mystery`, па Java клијент не успева уместо да испише резултат.
  не успева да испише резултат.
- `test_known_gap_absent_result_type_is_accepted_as_complete`: прокси уклања завршни
  исход `resultType`, а Java клијент прихвата резултат као довршен.
  Погледајте [Шта Java SDK овде ради, а шта не](#what-the-java-sdk-does-and-doesnt-do-here).

JUnit тестови у `UrlClientTest` покривају преглед URL-ова, избегавање контролних
и визуелно сличних знакова, сагласност и спречавање двоструког отварања везе.

## Кораци вежбе и докази

Ово је шест корака вежбе за паритет Java клијента у лекцији.

1. **Огласите `elicitation.url` при сваком захтеву.** Клијент региструје само
   обрађивач URL-ова са `ToolSpec.urlElicitation`, а SDK изграђује могућности клијента за сваки
   захтев на основу регистрованих обрађивача. `url_server.py`
   одбија захтев без `elicitation.url` са `-32021` пре него што направи
   везу, тако да и први позив и рани поновни покушај то доказују.
2. **Прикажите сервер, пун URL и хост, па затражите сагласност.** Погледајте
   `UrlModeUser.consent`; транскрипти се подударају са транскриптом Python клијента.
3. **Отворите тек након `open`.** Само `open` позива `java.awt.Desktop.browse` (или
   исписује URL са `--no-browser`). Клијент нема путању кода која шаље
   захтев на URL. `onlyOpenStartsTheBrowser` проверава правило сагласности.
4. **Поновите првобитни позив.** Сваки `callOnce()` шаље нови JSON-RPC захтев
   са новим ID-ом. Поновни покушај задржава исте аргументе, тачно `requestState`,
   и `inputResponses.connect`. Сервер прихвата запечаћено стање, које
   везује за позиваоца и аргументе, и довршава поступак.
5. **Одбијте непознати `resultType`.** SDK то ради, као што
   `test_unknown_result_type_is_invalid_not_complete` показује. Одсутна вредност
   `resultType` представља познат недостатак, описан у наставку.
6. **Испишите исте редове као Python клијент.** Четири теста транскрипта
   упоређују цео излаз, укључујући `complete:` и `error: decline:` редове.

## Шта Java SDK овде ради, а шта не

- **Да ли:** `ToolSpec.callOnce()` враћа или `CallToolResult` или
  `InputRequiredResult`, па клијент сам обавља кругове и исписује сваки
  `input_required` ред, као Python клијент. `call()` сам би обављао кругове
  уместо вас преко регистрованог обрађивача; погледајте
  [Самостално обављање кругова](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md#running-the-rounds-yourself).
- **Да ли:** Сваки захтев наводи само режиме elicitation-а за које постоји
  обрађивач. Овај клијент наводи само URL режим. Python клијент наводи и режим образаца
  и URL режим, јер његов SDK оглашава оба за један повратни позив.
- **Не:** Одбијање одсутне вредности `resultType`. Од 2026-07-28, резултат
  садржи `resultType`, а клијент одсутну вредност сматра `complete` само
  за сервере са ранијим ревизијама. Java SDK 2.2.0 декодира одсутну вредност као
  `complete` за сваки сервер, а декодирани записи не показују да ли је она
  била одсутна, па овај клијент не може да дода ту проверу. `url_client.py` одбацује је.
- **Разликује се по дизајну:** Крај уноса у терминалу рачуна се као `cancel`.
  Python клијент се зауставља уз `EOFError`.
- **Разликује се по дизајну:** Клијент рашчлањује URL-ове помоћу `java.net.URI`, који
  је строжи од Python-овог `urlsplit`. Отказује URL који `URI` не може да рашчлани.
  Хост чита из сировог ауторитета, па се за хостове са знаковима који нису ASCII и даље приказује упозорење о
  Punycode-у.
- **НЕПРОВЕРЕНО:** Отварање правог прегледача помоћу `Desktop.browse`. Аутоматизоване
  провере користе `--no-browser`, па се прегледач не покреће.
- **Није обухваћено:** Java сервер за URL режим, режим образаца, Tasks и друга
  проширења.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Изјава о одрицању одговорности**:
Овај документ је преведен коришћењем услуге за аутоматски превод [Co-op Translator](https://github.com/Azure/co-op-translator). Иако тежимо тачности, имајте у виду да аутоматски преводи могу садржати грешке или нетачности. Оригинални документ на његовом изворном језику треба сматрати ауторитативним извором. За критичне информације препоручује се професионални људски превод. Нисмо одговорни за било каква неспоразума или погрешна тумачења која произилазе из коришћења овог превода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->