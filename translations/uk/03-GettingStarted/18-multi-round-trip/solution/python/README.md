# Введення в Python із кількома циклами обміну

Цей урок орієнтується на [специфікацію MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Навчіться повертати `input_required`, зберігати стан, отримувати рішення користувача та
повторювати спробу з точним відтворенням стану. Прочитайте про
[ідентифікацію уроку та межі повторного відтворення](../../README.md#protect-continuation-state).

## Попередні вимоги та налаштування

Використовуйте Python 3.13.17. У цьому каталозі:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

У macOS//Linux активуйте за допомогою `source .venv/bin/activate` замість цього.
Зафіксовано версії MCP SDK 2.3.0, Uvicorn 0.54.0 і httpx2 2.17.0.
Мінімальна підтримувана версія SDK — 2.0.0; у цьому прикладі використовується новіша цільова версія репозиторію.

## Запустіть

```powershell
python -W error client.py
```

Очікуйте `input_required: original request has ended`. Введіть `brief` коли з’явиться запит
, а потім очікуйте `complete: brief note about MCP`. Повторіть із `decline`
або `cancel`; нотатка не з’явиться. Клієнт ніколи не надає згоду автоматично.

Для HTTP залиште цей сервер запущеним:

```powershell
python -W error server.py --http
```

В іншому терміналі з тим самим середовищем:

```powershell
python -W error client.py --url http://127.0.0.1:8018/mcp
```

Взаємодія така сама. Зупиніть сервер натисканням Ctrl+C.

## Виконайте лабораторну роботу в режимі URL

`url_server.py` надає `demo_forecast`, що збирає вигаданий ключ API на
окремій сторінці, доступній лише через loopback-інтерфейс. `url_client.py` показує точну URL-адресу, запитує дозвіл перед тим, як
відкрити браузер, ніколи самостійно не переходить за URL-адресою та повторює початковий виклик,
щоб отримати результат. Спершу прочитайте
[покроковий розбір уроку](../../README.md#ask-in-the-browser-without-exposing-credentials)
.

```powershell
python -W error url_client.py
```

Введіть `open`, увійдіть на сторінку як `local-process`, введіть, наприклад, такий ключ:
`demo-key-12345`, а потім натисніть Enter у терміналі. Очікуйте
`complete: Demo forecast for Seattle: mild and dry (made-up data). Your key stayed on the server.`
Введіть `decline` замість цього, щоб побачити
`error: decline: the demo service isn't connected, so no forecast was fetched`.
Додайте `--no-browser` , щоб вивести URL-адресу замість відкриття браузера.

Для HTTP залиште `python -W error url_server.py --http` запущеним, а потім виконайте:

```powershell
python -W error url_client.py --url http://127.0.0.1:8118/mcp
```

Увійдіть на сторінку як `local-alice`, ідентифікатор, який надсилає цей клієнт.

Обидва клієнти відхиляють `resultType` , якого вони не розпізнають, замість того, щоб вважати його
завершеним; див.
[Перевіряйте resultType, перш ніж діяти](../../README.md#check-resulttype-before-you-act).

## Перевірка

```powershell
python -W error ..\..\test_protocol.py -- python -W error server.py
python -W error -m unittest -v test_url_mode test_result_type
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list python server.py
```

Очікуйте, що пройдуть усі п’ять протокольних тестів, `Ran 27 tests` із `OK` для режиму URL
і `resultType` тестів, а також `preview_note` інструмент. Тести запускають і зупиняють
власні сервери та чекають на відповідь кожного HTTP-сервера перед початком.
Inspector перевіряє виявлення, а клієнтські тести SDK охоплюють повний цикл обміну.
Див. [джерела API та підтвердження](../../README.md#source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Відмова від відповідальності**:
Цей документ було перекладено за допомогою сервісу штучного інтелекту для перекладу [Co-op Translator](https://github.com/Azure/co-op-translator). Хоча ми прагнемо до точності, будь ласка, майте на увазі, що автоматичні переклади можуть містити помилки або неточності. Оригінальний документ рідною мовою слід вважати авторитетним джерелом. Для критично важливої інформації рекомендується професійний людський переклад. Ми не несемо відповідальності за будь-які непорозуміння або неправильні тлумачення, що виникли внаслідок використання цього перекладу.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->