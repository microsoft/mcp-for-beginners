# Многошаговый обмен запросами и ответами в Python

Этот урок ориентирован на [спецификацию MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Научитесь возвращать `input_required`, защищать состояние, получать решение пользователя и
повторять запрос, точно воспроизводя состояние. Ознакомьтесь с
[идентификацией урока и границами повторного воспроизведения](../../README.md#protect-continuation-state).

## Предварительные требования и настройка

Используйте Python 3.13.17. В этом каталоге:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

В macOS/Linux активируйте с помощью `source .venv/bin/activate` вместо этого.
Зафиксированы версии MCP SDK 2.3.0, Uvicorn 0.54.0 и httpx2 2.17.0.
Минимальная поддерживаемая версия SDK — 2.0.0; в этом примере используется более новая целевая версия репозитория.

## Запустите

```powershell
python -W error client.py
```

Ожидайте `input_required: original request has ended`. Введите `brief` при
появлении запроса, затем ожидайте `complete: brief note about MCP`. Повторите с `decline`
или `cancel`; уведомления не будет. Клиент никогда не предоставляет согласие автоматически.

Для HTTP оставьте этот сервер работающим:

```powershell
python -W error server.py --http
```

В другом терминале с тем же окружением:

```powershell
python -W error client.py --url http://127.0.0.1:8018/mcp
```

Взаимодействие такое же. Остановите сервер с помощью Ctrl+C.

## Выполните лабораторную работу в режиме URL

`url_server.py` предоставляет `demo_forecast`, который собирает вымышленный ключ API на
собственной странице, доступной через loopback. `url_client.py` показывает точный URL и спрашивает разрешение, прежде чем
открыть браузер; сам URL он никогда не запрашивает и повторяет исходный вызов
для получения результата. Сначала прочитайте
[разбор урока](../../README.md#ask-in-the-browser-without-exposing-credentials)
первым делом.

```powershell
python -W error url_client.py
```

Введите `open`, затем войдите на страницу как `local-process`, введите, например, такой ключ:
`demo-key-12345`, затем нажмите Enter в терминале. Ожидайте
`complete: Demo forecast for Seattle: mild and dry (made-up data). Your key stayed on the server.`
Введите `decline` вместо этого, чтобы увидеть
`error: decline: the demo service isn't connected, so no forecast was fetched`.
Добавьте `--no-browser` для вывода URL вместо открытия браузера.

Для HTTP оставьте `python -W error url_server.py --http` работать, затем выполните:

```powershell
python -W error url_client.py --url http://127.0.0.1:8118/mcp
```

Войдите на страницу как `local-alice`, это идентификатор, который отправляет данный клиент.

Оба клиента отклоняют `resultType` , который они не распознают, вместо того чтобы считать его
завершённым; см.
[Проверяйте resultType, прежде чем действовать](../../README.md#check-resulttype-before-you-act).

## Проверьте

```powershell
python -W error ..\..\test_protocol.py -- python -W error server.py
python -W error -m unittest -v test_url_mode test_result_type
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list python server.py
```

Ожидайте пять успешно пройденных тестов протокола, `Ran 27 tests` с `OK` для режима URL
и `resultType` тестов, а также `preview_note` инструмент. Тесты запускают и останавливают
собственные серверы и ждут ответа каждого HTTP-сервера, прежде чем начать.
Inspector проверяет обнаружение, а клиентские тесты SDK проверяют полный обмен запросами и ответами.
См. [исходный код API и подтверждающие материалы](../../README.md#source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от ответственности**:
Этот документ был переведен с использованием сервиса машинного перевода [Co-op Translator](https://github.com/Azure/co-op-translator). Несмотря на наши усилия по обеспечению точности, имейте в виду, что автоматический перевод может содержать ошибки или неточности. Оригинальный документ на его исходном языке следует считать авторитетным источником. Для получения критически важной информации рекомендуется обратиться к профессиональному человеческому переводу. Мы не несем ответственности за любые недоразумения или неправильные толкования, возникшие в результате использования этого перевода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->