# Клиент за извличане в режим URL на Java

> Този урок е предназначен за [спецификацията на MCP от 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Това е порт за Java на `url_client.py`, клиента от урока за
[лабораторното упражнение за режим URL](../../README.md#run-the-url-mode-lab). Той използва само модерния
API (`io.modelcontextprotocol.modern`) на официалния
[MCP Java SDK 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
и комуникира със сървъра на Python `url_server.py`. За това упражнение няма Java сървър.

Клиентът показва името на сървъра, пълния URL адрес и хоста на местоназначението, след което
иска потвърждение, преди да отвори каквото и да било. Никога не изпраща заявка към самия URL адрес и
разбира резултата само като повтори първоначалното `tools/call`.

## Предварителни изисквания

- Temurin JDK 25 (проверено с 25.0.5.1+2) и Maven 3.9.x.
- За [решението на Python](../python/README.md) е необходима среда, в която се изпълняват
  `url_server.py` и проверката за съответствие.

## Компилиране и тестване

В `solution/java`:

```powershell
mvn -B -ntp verify
```

Очаква `Tests run: 4, Failures: 0, Errors: 0, Skipped: 0` и
`BUILD SUCCESS`. Компилацията записва `target/url-client.jar`.

## Стартиране

При STDIO клиентът стартира `../python/url_server.py` с `python` от
своя `PATH`. Активирайте средата на Python, след което в `solution/java`:

```powershell
java -jar target/url-client.jar
```

Добавете `--python <path>` за да използвате друг интерпретатор, `--no-browser` за да изведете
URL адреса вместо да отваряте браузър, или `--city` за да смените града.

Въведете `open`. Страницата се отваря в браузъра по подразбиране. Влезте като `local-process`,
въведете измислен ключ, например `demo-key-12345`, и изберете **Свързване**. Върнете се към
терминала и натиснете Enter.

За HTTP стартирайте сървъра в `solution/python` с активирана среда:

```powershell
python -W error url_server.py --http
```

След това, в друг терминал в `solution/java`:

```powershell
java -jar target/url-client.jar --url http://127.0.0.1:8118/mcp
```

Клиентът изпраща `Bearer local-alice`, затова влезте в страницата като `local-alice`.
При това изпълнение беше използвано `--no-browser`, а Enter беше натиснат веднъж, преди браузърът
да завърши стъпката. Портът и идентификаторът на връзката са различни при всяко изпълнение:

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

Рестартирайте сървъра, стартирайте клиента отново и въведете `decline` , за да видите ясен
неуспешен резултат:

```text
open / decline / cancel: decline
error: decline: the demo service isn't connected, so no forecast was fetched
```

## Проверка на съответствието с клиента на Python

При активирана среда на Python, в `solution/java`, след компилацията:

```powershell
python -W error parity_check.py
```

Очаква `Ran 6 tests` и `OK`. Всеки сценарий стартира нов `url_server.py`,
защото сървърът запомня свързан ключ. Скриптът въвежда
отговорите на потребителя и действа като браузър: зарежда страницата, след което изпраща формуляра с
собствения `Origin`на страницата. Истински браузър не се отваря. Тестовете доказват:

- `test_http_open_connect_and_retry`: след маскиране на портовете и идентификаторите на връзките,
  транскриптите на Java и Python са идентични. И двата показват съгласие, ранно
  повторение, стъпката в браузъра и след това `complete:`.
- `test_http_decline`: идентични транскрипти, завършващи с `error: decline:`.
- `test_http_unrecognized_answer_cancels`: идентични транскрипти; един
  неразпознат отговор отменя операцията и никога не отваря браузъра.
- `test_stdio_open_connect_and_retry`: идентични транскрипти през STDIO, със
  стъпката за `local-process` влизане.
- `test_unknown_result_type_is_invalid_not_complete`: прокси променя
  крайния `resultType` на `mystery`, а клиентът на Java се проваля, вместо да
  изведе резултат.
- `test_known_gap_absent_result_type_is_accepted_as_complete`: прокси премахва
  крайния `resultType`, а клиентът на Java приема резултата за завършен.
  Вижте [Какво прави и какво не прави Java SDK тук](#what-the-java-sdk-does-and-doesnt-do-here).

Тестовете на JUnit в `UrlClientTest` обхващат проверка на URL адреси, екраниране на контролни
и подобни на тях символи, съгласие и недопускане на повторно отваряне на връзка.

## Стъпки на упражнението и доказателства

Това са шестте стъпки от упражнението за съответствие на Java в урока.

1. **Обявете поддръжка на `elicitation.url` при всяка заявка.** Клиентът регистрира само
   обработчик на URL адреси с `ToolSpec.urlElicitation`, а SDK изгражда възможностите на клиента за всяка
   заявка въз основа на регистрираните обработчици. `url_server.py`
   отказва заявка без `elicitation.url` с `-32021` преди да създаде
   връзка, така че и първото извикване, и ранното повторение доказват това.
2. **Покажете сървъра, пълния URL адрес и хоста, а след това поискайте потвърждение.** Вижте
   `UrlModeUser.consent`; транскриптите съвпадат с тези на клиента на Python.
3. **Отваряйте само след `open`.** Само `open` извиква `java.awt.Desktop.browse` (или
   извежда URL адреса с `--no-browser`). В кода на клиента няма път, по който да се изпрати
   заявка към URL адреса. `onlyOpenStartsTheBrowser` проверява правилото за съгласие.
4. **Повторете първоначалното извикване.** Всяко `callOnce()` изпраща нова заявка JSON-RPC
   с нов идентификатор. При повторението се запазват същите аргументи, точните `requestState`,
   и `inputResponses.connect`. Сървърът приема запечатаното състояние, което
   обвързва с извикващия и аргументите, и завършва операцията.
5. **Отхвърлете неизвестен `resultType`.** SDK прави това, както
   `test_unknown_result_type_is_invalid_not_complete` показва. Липсващ
   `resultType` е известна празнина, описана по-нататък.
6. **Отпечатайте същите редове като клиента на Python.** Четирите теста на транскрипта
   сравняват целия изход, включително редовете `complete:` и `error: decline:` .

## Какво прави и какво не прави Java SDK тук

- **Прави:** `ToolSpec.callOnce()` връща или `CallToolResult` или
  `InputRequiredResult`, затова клиентът сам изпълнява рундовете и отпечатва всеки
  `input_required` ред, както клиента на Python. `call()` би изпълнил рундовете
  вместо вас чрез регистрирания обработчик; вижте
  [Самостоятелно изпълнение на рундовете](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md#running-the-rounds-yourself).
- **Прави:** Всяка заявка декларира само режимите за извличане, за които има
  обработчик. Този клиент декларира само режим URL. Клиентът на Python декларира едновременно режим за формуляр и режим URL, защото неговият SDK обявява поддръжка и за двата чрез една обратна функция.
  и URL заедно, защото неговият SDK обявява поддръжка и за двата чрез една обратна функция.
- **Не прави:** Отхвърля липсващ `resultType`. От 2026-07-28 резултатът
  включва `resultType`, а клиентът третира липсващата стойност като `complete` само
  за сървъри с по-стари ревизии. Java SDK 2.2.0 декодира липсващата стойност като
  `complete` за всеки сървър, а декодираните записи не показват дали тя
  е липсвала, така че този клиент не може да добави проверката. `url_client.py` я отхвърля.
- **Различно по замисъл:** Краят на входа в терминала се счита за `cancel`.
  Клиентът на Python спира с `EOFError`.
- **Различно по замисъл:** Клиентът анализира URL адреси с `java.net.URI`, което
  е по-строго от анализатора на URL адреси на Python `urlsplit`. Той отменя URL адрес, който `URI` не може да бъде анализиран.
  Той чете хоста от необработеното поле authority, така че хостовете с не-ASCII символи все пак получават предупреждението за
  Punycode.
- **НЕ Е ПРОВЕРЕНО:** Отваряне на истински браузър с `Desktop.browse`. Автоматизираните
  проверки използват `--no-browser`, така че браузър не се стартира.
- **Не е обхванато:** Java сървър в режим URL, режим за формуляри, Tasks и други
  разширения.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от отговорност**:
Този документ е преведен с помощта на AI преводачески услуга [Co-op Translator](https://github.com/Azure/co-op-translator). Въпреки че се стремим към точност, моля имайте предвид, че автоматизираните преводи могат да съдържат грешки или неточности. Оригиналният документ на неговия роден език трябва да се счита за авторитетен източник. За критична информация се препоръчва професионален човешки превод. Ние не носим отговорност за каквито и да е недоразумения или неправилни тълкувания, произтичащи от използването на този превод.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->