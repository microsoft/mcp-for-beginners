# Клієнт ініціювання в режимі URL на Java

> У цьому уроці розглядається [специфікація MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Це порт на Java `url_client.py`, клієнта з уроку
[лабораторної роботи з режимом URL](../../README.md#run-the-url-mode-lab). Він використовує лише сучасний
API (`io.modelcontextprotocol.modern`) офіційного
[MCP Java SDK 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
і взаємодіє з рішенням Python `url_server.py`. Для цієї лабораторної роботи немає сервера Java.

Клієнт показує назву сервера, повну URL-адресу та вузол призначення, а потім
запитує дозвіл, перш ніж щось відкривати. Він ніколи не надсилає запит до самої URL-адреси, а
дізнається результат лише повторною спробою початкового `tools/call`.

## Передумови

- Temurin JDK 25 (перевірено з версією 25.0.5.1+2) та Maven 3.9.x.
- Рішення [Python](../python/README.md) середовище, у якому працюють
  `url_server.py` і перевірка відповідності.

## Збирання та тестування

У `solution/java`:

```powershell
mvn -B -ntp verify
```

Очікується `Tests run: 4, Failures: 0, Errors: 0, Skipped: 0` та
`BUILD SUCCESS`. Збирання записує `target/url-client.jar`.

## Запуск

Через STDIO клієнт запускає `../python/url_server.py` з `python` з
вашого `PATH`. Активуйте середовище Python, а потім у `solution/java`:

```powershell
java -jar target/url-client.jar
```

Додайте `--python <path>` щоб використовувати інший інтерпретатор, `--no-browser` щоб вивести
URL-адресу замість відкриття браузера або `--city` щоб змінити місто.

Введіть `open`. Сторінка відкриється у браузері за замовчуванням. Увійдіть як `local-process`,
введіть вигаданий ключ, наприклад `demo-key-12345`, і виберіть **Підключитися**. Поверніться до
термінала й натисніть Enter.

Для HTTP запустіть сервер у `solution/python` з активованим середовищем:

```powershell
python -W error url_server.py --http
```

Потім в іншому терміналі в `solution/java`:

```powershell
java -jar target/url-client.jar --url http://127.0.0.1:8118/mcp
```

Клієнт надсилає `Bearer local-alice`, тож увійдіть на сторінці як `local-alice`.
У цьому запуску використовувалося `--no-browser`, і Enter натиснули один раз, перш ніж завершився крок браузера
. Порт і ідентифікатор посилання різняться під час кожного запуску:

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

Перезапустіть сервер, запустіть клієнт знову й введіть `decline` щоб побачити чітку
невдачу:

```text
open / decline / cancel: decline
error: decline: the demo service isn't connected, so no forecast was fetched
```

## Перевірка відповідності клієнту Python

Коли середовище Python активне, у `solution/java`, після збирання:

```powershell
python -W error parity_check.py
```

Очікується `Ran 6 tests` та `OK`. Кожен сценарій запускає новий `url_server.py`,
оскільки сервер пам’ятає ключ, з яким установлено з’єднання. Скрипт вводить
відповіді користувача та виконує роль браузера: завантажує сторінку, а потім надсилає форму з
власним значенням `Origin`. Реальний браузер не відкривається. Тести доводять:

- `test_http_open_connect_and_retry`: після маскування портів та ідентифікаторів посилань
  транскрипти Java і Python ідентичні. В обох показано згоду, ранню
  повторну спробу, крок у браузері, а потім `complete:`.
- `test_http_decline`: ідентичні транскрипти, що закінчуються на `error: decline:`.
- `test_http_unrecognized_answer_cancels`: ідентичні транскрипти;
  нерозпізнана відповідь скасовує операцію, і браузер ніколи не відкривається.
- `test_stdio_open_connect_and_retry`: ідентичні транскрипти через STDIO, із
  входом `local-process` у систему.
- `test_unknown_result_type_is_invalid_not_complete`: проксі змінює
  кінцевий `resultType` на `mystery`, і клієнт Java завершує роботу з помилкою замість
  виведення результату.
- `test_known_gap_absent_result_type_is_accepted_as_complete`: проксі видаляє
  кінцевий `resultType`, і клієнт Java приймає результат як завершений.
  Див. [Що робить і чого не робить тут Java SDK](#what-the-java-sdk-does-and-doesnt-do-here).

Тести JUnit у `UrlClientTest` охоплюють перевірку URL-адрес, екранування керівних
символів і схожих на них символів, згоду та недопущення повторного відкриття посилання.

## Кроки вправи та підтвердження

Це шість кроків вправи на відповідність клієнта Java з цього уроку.

1. **Оголошуйте `elicitation.url` у кожному запиті.** Клієнт реєструє лише
   обробник URL з `ToolSpec.urlElicitation`, а SDK формує можливості клієнта для кожного
   запиту на основі зареєстрованих обробників. `url_server.py`
   відхиляє запит без `elicitation.url` із `-32021` перед створенням
   посилання, тож і перший виклик, і рання повторна спроба це підтверджують.
2. **Показуйте сервер, повну URL-адресу та вузол, а потім запитуйте згоду.** Див.
   `UrlModeUser.consent`; транскрипти збігаються з транскриптом клієнта Python.
3. **Відкривайте лише після `open`.** Лише `open` викликає `java.awt.Desktop.browse` (або
   виводить URL-адресу з `--no-browser`). У клієнта немає шляху виконання, який надсилає
   запит до URL-адреси. `onlyOpenStartsTheBrowser` перевіряє правило згоди.
4. **Повторіть початковий виклик.** Кожен `callOnce()` надсилає новий запит JSON-RPC
   з новим ID. Повторна спроба зберігає ті самі аргументи, точний `requestState`,
   та `inputResponses.connect`. Сервер приймає запечатаний стан, який він
   прив’язує до викликувача й аргументів, і завершує виконання.
5. **Відхиляйте невідомий `resultType`.** SDK робить це, як
   `test_unknown_result_type_is_invalid_not_complete` показує. Відсутній
   `resultType` є відомою прогалиною, описаною далі.
6. **Виводьте ті самі рядки, що й клієнт Python.** Чотири тести транскриптів
   порівнюють повний вивід, включно з рядками `complete:` та `error: decline:` .

## Що робить і чого не робить тут Java SDK

- **Так:** `ToolSpec.callOnce()` повертає або `CallToolResult` або
  `InputRequiredResult`, тож клієнт сам виконує цикли та виводить кожен рядок
  `input_required` , як клієнт Python. `call()` виконував би цикли
  за вас через зареєстрований обробник; див.
  [Самостійне виконання циклів](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md#running-the-rounds-yourself).
- **Так:** Кожен запит оголошує лише ті режими ініціювання, для яких є
  обробник. Цей клієнт оголошує лише режим URL. Клієнт Python оголошує режими форми
  та URL разом, оскільки його SDK оголошує обидва для одного зворотного виклику.
- **Ні:** Відхиляйте відсутній `resultType`. Починаючи з 2026-07-28, результат
  містить `resultType`, і клієнт трактує відсутнє значення як `complete` лише
  для серверів попередніх версій. Java SDK 2.2.0 декодує відсутнє значення як
  `complete` для кожного сервера, а декодовані записи не вказують, чи воно
  було відсутнє, тож цей клієнт не може додати перевірку. `url_client.py` відхиляє його.
- **Відрізняється за задумом:** Кінець введення в терміналі вважається `cancel`.
  Клієнт Python завершує роботу з `EOFError`.
- **Відрізняється за задумом:** Клієнт розбирає URL-адреси за допомогою `java.net.URI`, яка
  суворіша за реалізацію Python `urlsplit`. Він скасовує URL-адресу, яку `URI` не вдається розібрати.
  Він зчитує вузол із необробленої частини authority, тому для вузлів із не-ASCII символами також виводиться попередження про
  Punycode.
- **НЕ ПЕРЕВІРЕНО:** Відкриття справжнього браузера за допомогою `Desktop.browse`. Автоматизовані
  перевірки використовують `--no-browser`, тож браузер не запускається.
- **Не охоплено:** Сервер Java в режимі URL, режим форми, Tasks та інші
  розширення.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Відмова від відповідальності**:
Цей документ було перекладено за допомогою сервісу штучного інтелекту для перекладу [Co-op Translator](https://github.com/Azure/co-op-translator). Хоча ми прагнемо до точності, будь ласка, майте на увазі, що автоматичні переклади можуть містити помилки або неточності. Оригінальний документ рідною мовою слід вважати авторитетним джерелом. Для критично важливої інформації рекомендується професійний людський переклад. Ми не несемо відповідальності за будь-які непорозуміння або неправильні тлумачення, що виникли внаслідок використання цього перекладу.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->