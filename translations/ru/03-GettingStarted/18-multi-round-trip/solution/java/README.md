# Клиент Java для elicitation в режиме URL

> Этот урок посвящён [спецификации MCP от 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Это порт на Java `url_client.py`, клиента из урока
[лабораторной работы с режимом URL](../../README.md#run-the-url-mode-lab). Он использует только современный
API (`io.modelcontextprotocol.modern`) официального
[MCP Java SDK 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
и взаимодействует с сервером на Python `url_server.py`. Для этой лабораторной работы нет сервера на Java.

Клиент показывает имя сервера, полный URL и целевой хост, а затем
спрашивает разрешение, прежде чем что-либо открыть. Он никогда не отправляет запрос непосредственно на URL и
узнаёт результат только при повторной отправке исходного `tools/call`.

## Предварительные требования

- Temurin JDK 25 (проверено с версией 25.0.5.1+2) и Maven 3.9.x.
- Среда [решения на Python](../python/README.md) для которой запускает
  `url_server.py` и проверку соответствия.

## Сборка и тестирование

В `solution/java`:

```powershell
mvn -B -ntp verify
```

Ожидается `Tests run: 4, Failures: 0, Errors: 0, Skipped: 0` и
`BUILD SUCCESS`. Сборка записывает файлы в `target/url-client.jar`.

## Запуск

При работе через STDIO клиент запускает `../python/url_server.py` с помощью `python` из
вашего `PATH`. Активируйте среду Python, затем в `solution/java`:

```powershell
java -jar target/url-client.jar
```

Добавьте `--python <path>` чтобы использовать другой интерпретатор, `--no-browser` чтобы вывести
URL вместо открытия браузера или `--city` чтобы изменить город.

Введите `open`. В браузере по умолчанию откроется страница. Войдите как `local-process`,
введите вымышленный ключ, например `demo-key-12345`, и выберите **Подключиться**. Вернитесь в
терминал и нажмите Enter.

Для HTTP запустите сервер из `solution/python` с активированной средой:

```powershell
python -W error url_server.py --http
```

Затем в другом терминале, в `solution/java`:

```powershell
java -jar target/url-client.jar --url http://127.0.0.1:8118/mcp
```

Клиент отправляет `Bearer local-alice`, поэтому войдите на странице как `local-alice`.
В этом запуске использовался ключ `--no-browser`, а перед тем, как завершился шаг с браузером, Enter нажали один раз
. Порт и идентификатор ссылки меняются при каждом запуске:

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

Перезапустите сервер, снова запустите клиент и введите `decline` чтобы увидеть явный
неуспешный результат:

```text
open / decline / cancel: decline
error: decline: the demo service isn't connected, so no forecast was fetched
```

## Сравнение с клиентом на Python

При активной среде Python, в `solution/java`, после сборки:

```powershell
python -W error parity_check.py
```

Ожидается `Ran 6 tests` и `OK`. Для каждого сценария запускается новый экземпляр `url_server.py`,
поскольку сервер запоминает подключённый ключ. Скрипт вводит
ответы пользователя и выполняет роль браузера: загружает страницу, затем отправляет форму с
собственным значением `Origin`. Настоящий браузер не открывается. Тесты подтверждают следующее:

- `test_http_open_connect_and_retry`: если замаскировать порты и идентификаторы ссылок,
  транскрипты Java и Python совпадают. В обоих есть запрос согласия, ранняя
  повторная попытка, шаг с браузером, а затем `complete:`.
- `test_http_decline`: совпадающие транскрипты, завершающиеся `error: decline:`.
- `test_http_unrecognized_answer_cancels`: совпадающие транскрипты;
  неизвестный ответ отменяет операцию, и браузер не открывается.
- `test_stdio_open_connect_and_retry`: совпадающие транскрипты через STDIO с
  выполненным `local-process` входом.
- `test_unknown_result_type_is_invalid_not_complete`: прокси изменяет
  итоговое значение `resultType` на `mystery`, и клиент Java завершается с ошибкой, а не
  выводит результат.
- `test_known_gap_absent_result_type_is_accepted_as_complete`: прокси удаляет
  итоговое значение `resultType`, и клиент Java принимает результат как завершённый.
  См. [Что умеет и чего не умеет Java SDK в данном случае](#what-the-java-sdk-does-and-doesnt-do-here).

Тесты JUnit в `UrlClientTest` проверяют анализ URL, экранирование управляющих
и похожих символов, запрос согласия и отсутствие повторного открытия ссылки.

## Этапы упражнения и подтверждения

Это шесть этапов упражнения на соответствие клиента Java из урока.

1. **Объявлять `elicitation.url` при каждом запросе.** Клиент регистрирует только
   обработчик URL с помощью `ToolSpec.urlElicitation`, а SDK формирует возможности клиента для каждого
   запроса на основе зарегистрированных обработчиков. `url_server.py`
   отклоняет запрос без `elicitation.url` с помощью `-32021` до создания
   ссылки, поэтому и первый вызов, и ранняя повторная попытка подтверждают это.
2. **Показать сервер, полный URL и хост, а затем запросить разрешение.** См.
   `UrlModeUser.consent`; транскрипты совпадают с транскриптом клиента на Python.
3. **Открывать только после `open`.** Только `open` вызывает `java.awt.Desktop.browse` (или
   выводит URL с помощью `--no-browser`). В клиенте нет кода, который отправлял бы
   запрос на этот URL. `onlyOpenStartsTheBrowser` проверяет правило согласия.
4. **Повторить исходный вызов.** Каждая `callOnce()` отправляет новый запрос JSON-RPC
   с новым идентификатором. При повторном запросе используются те же аргументы, точное значение `requestState`,
   и `inputResponses.connect`. Сервер принимает запечатанное состояние, которое он
   связывает с вызывающим объектом и аргументами, и завершает операцию.
5. **Отклонять неизвестный `resultType`.** Это делает SDK, как
   `test_unknown_result_type_is_invalid_not_complete` показывает. Отсутствующий
   `resultType` — известный пробел, который описан далее.
6. **Выводить те же строки, что и клиент на Python.** Четыре теста транскриптов
   сравнивают полный вывод, включая строки `complete:` и `error: decline:` .

## Что умеет и чего не умеет Java SDK в данном случае

- **Умеет:** `ToolSpec.callOnce()` возвращает либо `CallToolResult` , либо
  `InputRequiredResult`, поэтому клиент самостоятельно выполняет раунды и выводит каждую
  `input_required` строку, как клиент на Python. `call()` выполнял бы раунды
  за вас через зарегистрированный обработчик; см.
  [Самостоятельное выполнение раундов](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md#running-the-rounds-yourself).
- **Умеет:** Каждый запрос объявляет только те режимы elicitation, для которых есть
  обработчик. Этот клиент объявляет только режим URL. Клиент на Python объявляет режимы формы
  и URL одновременно, поскольку его SDK поддерживает оба режима для одного callback.
- **Не умеет:** Отклонять запрос без `resultType`. Начиная с версии от 2026-07-28, результат
  содержит `resultType`, и клиент считает отсутствие этого значения `complete` допустимым только
  для серверов на более ранних версиях. Java SDK 2.2.0 декодирует отсутствующее значение как
  `complete` для любого сервера, а в декодированных записях не указано, было ли оно
  отсутствующим, поэтому клиент не может добавить такую проверку. `url_client.py` отклоняет его.
- **Отличается по замыслу:** Конец ввода в терминале считается `cancel`.
  Клиент на Python завершается с `EOFError`.
- **Отличается по замыслу:** Клиент разбирает URL с помощью `java.net.URI`, который
  строже, чем `urlsplit`в Python. Он отменяет URL, который `URI` не удаётся разобрать.
  Хост извлекается из исходной части authority, поэтому для хостов с символами не ASCII также выводится предупреждение о
  Punycode.
- **НЕ ПРОВЕРЕНО:** Открытие настоящего браузера с помощью `Desktop.browse`. В автоматизированных
  проверках используется `--no-browser`, поэтому браузер не запускается.
- **Не рассматривается:** Сервер Java в режиме URL, режим формы, Tasks и другие
  расширения.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от ответственности**:
Этот документ был переведен с использованием сервиса машинного перевода [Co-op Translator](https://github.com/Azure/co-op-translator). Несмотря на наши усилия по обеспечению точности, имейте в виду, что автоматический перевод может содержать ошибки или неточности. Оригинальный документ на его исходном языке следует считать авторитетным источником. Для получения критически важной информации рекомендуется обратиться к профессиональному человеческому переводу. Мы не несем ответственности за любые недоразумения или неправильные толкования, возникшие в результате использования этого перевода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->