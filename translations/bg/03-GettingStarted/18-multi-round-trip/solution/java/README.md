# Клиент за URL-mode elicitation на Java

> Този урок е насочен към [спецификацията на MCP от 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Това е Java порт на `url_client.py`, клиента от урока
[за URL-mode](../../README.md#run-the-url-mode-lab). Той използва само съвременния
API (`io.modelcontextprotocol.modern`) на официалния
[MCP Java SDK 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
и комуникира с Python `url_server.py`. За тази лабораторна работа няма Java сървър.

Клиентът показва името на сървъра, пълния URL адрес и целевия хост, след което
пита, преди да отвори каквото и да било. Никога не изпраща заявка към самия URL адрес, а
разбира резултата само като повтори първоначалното `tools/call`.

## Предварителни изисквания

- Temurin JDK 25 (проверено с 25.0.5.1+2) и Maven 3.9.x.
- Средата на [решението на Python](../python/README.md) изпълнява
  `url_server.py` и проверката за съответствие.

## Компилиране и тестване

В `solution/java`:

```powershell
mvn -B -ntp verify
```

Очаквайте `Tests run: 4, Failures: 0, Errors: 0, Skipped: 0` и
`BUILD SUCCESS`. Компилацията записва `target/url-client.jar`.

## Изпълнение

Чрез STDIO клиентът стартира `../python/url_server.py` с `python` от
вашата `PATH`. Активирайте средата на Python, а след това в `solution/java`:

```powershell
java -jar target/url-client.jar
```

Добавете `--python <path>` за да използвате друг интерпретатор, `--no-browser` за да отпечатате
URL адреса вместо да отворите браузър, или `--city` за да смените града.

Въведете `open`. Страницата ще се отвори в браузъра ви по подразбиране. Влезте с `local-process`,
въведете измислен ключ, например `demo-key-12345`, и изберете **Свързване**. Върнете се в
терминала и натиснете Enter.

За HTTP стартирайте сървъра в `solution/python` с активна среда:

```powershell
python -W error url_server.py --http
```

След това, в друг терминал в `solution/java`:

```powershell
java -jar target/url-client.jar --url http://127.0.0.1:8118/mcp
```

Клиентът изпраща `Bearer local-alice`, затова влезте в страницата като `local-alice`.
Това изпълнение използва `--no-browser`, а Enter беше натиснат веднъж, преди браузърът да
завърши стъпката. Портът и идентификаторът на връзката са различни при всяко изпълнение:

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

Рестартирайте сървъра, изпълнете клиента отново и въведете `decline` за да видите ясен
неуспешен резултат:

```text
open / decline / cancel: decline
error: decline: the demo service isn't connected, so no forecast was fetched
```

## Проверка за съответствие с клиента на Python

При активна среда на Python, в `solution/java`, след компилацията:

```powershell
python -W error parity_check.py
```

Очаквайте `Ran 6 tests` и `OK`. Всеки сценарий стартира нов `url_server.py`,
защото сървърът запомня свързан ключ. Скриптът въвежда
отговорите на човека и действа като браузър: зарежда страницата, след което изпраща формуляра с
собствения на страницата `Origin`. Не се отваря истински браузър. Тестовете доказват:

- `test_http_open_connect_and_retry`: след маскиране на портовете и идентификаторите на връзките,
  транскрипциите на Java и Python са идентични. И в двете се показват съгласието, ранното
  повторение, стъпката в браузъра и след това `complete:`.
- `test_http_decline`: идентични транскрипции, завършващи с `error: decline:`.
- `test_http_unrecognized_answer_cancels`: идентични транскрипции;
  непознат отговор отменя операцията и браузърът никога не се отваря.
- `test_stdio_open_connect_and_retry`: идентични транскрипции през STDIO, със
  с `local-process` влизането.
- `test_unknown_result_type_is_invalid_not_complete`: прокси сървър променя
  последния `resultType` на `mystery`, а клиентът на Java се проваля, вместо да
  отпечата резултат.
- `test_known_gap_absent_result_type_is_accepted_as_complete`: прокси сървър премахва
  последния `resultType`, а клиентът на Java приема резултата за завършен.
  Вижте [Какво прави и какво не прави Java SDK тук](#what-the-java-sdk-does-and-doesnt-do-here).

Тестовете на JUnit в `UrlClientTest` проверяват огледа на URL адреса, екранирането на контролни
и визуално сходни знаци, съгласието и това, че връзката не се отваря два пъти.

## Стъпки на упражнението и доказателства

Това са шестте стъпки на упражнението за съответствие на Java с урока.

1. **Обявете `elicitation.url` при всяка заявка.** Клиентът регистрира само
   обработчик за URL, използвайки `ToolSpec.urlElicitation`, а SDK изгражда възможностите на клиента за всяка
   заявка въз основа на регистрираните обработчици. `url_server.py`
   отхвърля заявка без `elicitation.url` с `-32021` преди да създаде
   връзка, така че и първото извикване, и ранното повторение го доказват.
2. **Покажете сървъра, пълния URL адрес и хоста, а след това поискайте съгласие.** Вижте
   `UrlModeUser.consent`; транскрипциите съвпадат с тези на клиента на Python.
3. **Отваряйте само след `open`.** Само `open` извиква `java.awt.Desktop.browse` (или
   отпечатва URL адреса с `--no-browser`). В клиента няма код, който да изпраща
   заявка към URL адреса. `onlyOpenStartsTheBrowser` проверява правилото за съгласие.
4. **Повторете първоначалното извикване.** Всяко `callOnce()` изпраща нова заявка JSON-RPC
   с нов идентификатор. При повторното извикване се запазват същите аргументи, точните `requestState`,
   и `inputResponses.connect`. Сървърът приема запечатаното състояние, което
   свързва с извикващия и аргументите, и завършва операцията.
5. **Отхвърлете непознат `resultType`.** SDK прави това, както
   `test_unknown_result_type_is_invalid_not_complete` показва. Липсващ
   `resultType` е известна празнина, описана по-нататък.
6. **Отпечатайте същите редове като клиента на Python.** Четирите теста на транскрипциите
   сравняват целия изход, включително редовете `complete:` и `error: decline:` .

## Какво прави и какво не прави Java SDK тук

- **Прави ли това:** `ToolSpec.callOnce()` връща или `CallToolResult` или
  `InputRequiredResult`, така че клиентът сам изпълнява рундовете и отпечатва всеки
  `input_required` ред, както прави клиентът на Python. `call()` би изпълнил рундовете
  вместо вас чрез регистрирания обработчик; вижте
  [Самостоятелно изпълнение на рундовете](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md#running-the-rounds-yourself).
- **Прави ли това:** Всяка заявка посочва само режимите на elicitation, за които има
  обработчик. Този клиент посочва само URL mode. Клиентът на Python посочва и формуляр,
  и URL, защото неговият SDK обявява и двата режима за една обратна функция.
- **Не прави това:** Отхвърля ли липсващ `resultType`. От 2026-07-28 резултат
  включва `resultType`, а клиентът третира липсваща стойност като `complete` само
  за сървъри с по-стари версии. Java SDK 2.2.0 декодира липсваща стойност като
  `complete` за всеки сървър, а декодираните записи не показват дали тя
  е липсвала, така че този клиент не може да добави проверката. `url_client.py` я отхвърля.
- **Различно по замисъл:** Край на входа в терминала се приема за `cancel`.
  Клиентът на Python спира с `EOFError`.
- **Различно по замисъл:** Клиентът анализира URL адресите с `java.net.URI`, което
  е по-строго от анализирането в Python с `urlsplit`. Отменя URL адрес, който `URI` не може да бъде анализиран.
  Хостът се извлича от необработената част authority, така че за хостове с не-ASCII знаци пак се показва
  предупреждението за Punycode.
- **НЕПРОВЕРЕНО:** Отваряне на истински браузър с `Desktop.browse`. Автоматизираните
  проверки използват `--no-browser`, така че браузър не се стартира.
- **Не е обхванато:** Java сървър за URL mode, режимът с формуляр, Tasks и други
  разширения.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от отговорност**:
Този документ е преведен с помощта на AI преводачески услуга [Co-op Translator](https://github.com/Azure/co-op-translator). Въпреки че се стремим към точност, моля имайте предвид, че автоматизираните преводи могат да съдържат грешки или неточности. Оригиналният документ на неговия роден език трябва да се счита за авторитетен източник. За критична информация се препоръчва професионален човешки превод. Ние не носим отговорност за каквито и да е недоразумения или неправилни тълкувания, произтичащи от използването на този превод.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->