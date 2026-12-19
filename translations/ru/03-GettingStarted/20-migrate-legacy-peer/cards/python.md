# Карточка миграции Python

> Этот урок ориентирован на [спецификацию MCP от 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Используйте эту карточку, чтобы перенести сервер и клиент MCP на Python с SDK 1.x
(от 2025-11-25 и более ранних версий) на MCP Python SDK 2.3.0 (2026-07-28). Python — это
исполняемый трек лабораторной работы. Все приведённые здесь фрагменты и трассировки были выполнены с помощью `mcp==2.3.0`
на Python 3.13. Официальное руководство находится здесь:
[Миграция на v2](https://py.sdk.modelcontextprotocol.io/migration/).

## Сервер: `FastMCP` становится `MCPServer`

В руководстве раздел
[FastMCP переименован в MCPServer](https://py.sdk.modelcontextprotocol.io/migration/#fastmcp-renamed-to-mcpserver)
описывает переименование. Пакета `mcp.server.fastmcp` больше нет в
2.3.0.

```python
# Before: SDK 1.x
from mcp.server.fastmcp import FastMCP

server = FastMCP("modern-weather")
```

```python
# After: SDK 2.3.0 (solution/python/modern_peer.py)
from mcp.server import MCPServer

server = MCPServer("modern-weather", version="2.0.0")
```

Внутри инструмента `ctx.fastmcp` теперь `ctx.mcp_server`. В остальном ваши `@server.tool()`
функции не меняются. При stdio `server.run()` отвечает
`server/discover` и для каждого запроса `_meta` для 2026-07-28, но по-прежнему принимает
рукопожатие `initialize` со старым клиентом. Поэтому один процесс может
выдавать обе трассировки ниже — до и после.

## Клиент: явное разделение на слои сменяется `Client(target)`

В версии 1.x вы сами создавали три слоя: транспорт, сессию и
`initialize` рукопожатие. Такое разделение по-прежнему работает в 2.3.0 и по-прежнему использует
2025-11-25. Так в лабораторной работе снимается трассировка до изменений (`capture_before` в
`probe_client.py`).

```python
# Before: explicit transport, session, and handshake
from mcp import ClientSession, StdioServerParameters, stdio_client

params = StdioServerParameters(command="python", args=["modern_peer.py"])
async with stdio_client(params) as (read, write):
    async with ClientSession(read, write) as session:
        init = await session.initialize()  # always 2025-11-25 here
        result = await session.call_tool("get_forecast", {"city": "Seattle"})
```

В версии 2.3.0 `Client` объединяет все три слоя и выбирает протокол с помощью `mode`
([Клиент по умолчанию использует режим mode='auto'](https://py.sdk.modelcontextprotocol.io/migration/#client-defaults-to-modeauto)):

```python
# After: one object, and you choose how it negotiates
from mcp import Client, StdioServerParameters

params = StdioServerParameters(command="python", args=["modern_peer.py"])
async with Client(params) as client:  # mode="auto"
    result = await client.call_tool("get_forecast", {"city": "Seattle"})
    print(client.protocol_version, result.structured_content)
```

| `mode` | Что сначала передаётся по сети | При подключении к `modern_peer.py` |
| --- | --- | --- |
| `"auto"` (по умолчанию) | `server/discover`. При устаревшем ответе выполняется откат к `initialize`. | `2026-07-28` |
| `"2026-07-28"` | Ничего. Клиент принимает версию без предварительной проверки. | `2026-07-28` |
| `"legacy"` | `initialize`, побайтно, как в 1.x. | `2025-11-25` |

В третьем столбце приведён выведенный `client.protocol_version` при запуске
фрагмента с каждым режимом. Поле `mode` и его docstring находятся в
`mcp/client/client.py` L335-342, а `Client.__aenter__` (L452-475) ветвятся по нему:
для него вызывается `"legacy"` вызывает `initialize`, `"auto"` вызывает `negotiate_auto`, а
с закреплённой версией вызывает `adopt` без предварительной проверки (L467).

### Два значения по умолчанию, которые нужно знать, прежде чем полагаться на них

- **`mode="auto"` выполняет откат почти при любой ошибке.** `negotiate_auto`
  (`mcp/client/_probe.py` L52-114) вызывает `initialize()` для каждой ошибки JSON-RPC
  кроме -32022, когда нет общей версии (L71-81). При работе через HTTP
  транспорт преобразует обычный ответ 401 в ошибку JSON-RPC, поэтому отсутствие токена
  понижает версию соединения. Это фиксирует тест
  `test_sdk_auto_mode_downgrades_on_a_bare_401` . В лабораторной работе
  `negotiate()` строже: ошибка доступа или HTTP 401/403 никогда не выбирают
  версию протокола.
- **Закреплённый режим `mode` не отправляет пробный запрос.** Если старый сервер не проверяет наличие
  версии `initialize`, первым запросом становится настоящий `tools/call`, и старый
  сервер выполняет его. SDK отклоняет ответ уже после выполнения, поскольку в результате отсутствует
  версия протокола `resultType`показывает
  `test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` тест
  что вызов успел выполниться до того, как клиент это заметил. Если важны побочные эффекты, сначала проверьте версию с помощью
  режима `negotiate()` в этой лабораторной работе или используйте `mode="auto"` режим
  с собственной обработкой авторизации.

Тайм-аут пробного запроса в `mode="auto"` равен `DISCOVER_TIMEOUT_SECONDS = 10.0`
(`mcp/client/session.py` L68). Это не `Client` аргумент, поэтому в лабораторной работе
`negotiate()` используется `probe_timeout` вместо него, а тесты задают 0,5 секунды.

## Зафиксированная трассировка

Вот тот же `get_forecast` вызов к тому же `modern_peer.py`, из
зафиксированных трассировок. Строки сокращены с помощью `…`.

**До** (`traces/before-2025-11-25.jsonl`): рукопожатие, затем обычные запросы.

```json
{"seq": 1, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {"protocolVersion": "2025-11-25", "capabilities": {}, "clientInfo": {"name": "migration-lab", "version": "1.0.0"}}}}
{"seq": 2, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 1, "result": {"capabilities": {…}, "protocolVersion": "2025-11-25", "serverInfo": {"name": "modern-weather", "version": "2.0.0"}}}}
{"seq": 3, "dir": "client->server", "message": {"jsonrpc": "2.0", "method": "notifications/initialized"}}
{"seq": 7, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "get_forecast", "arguments": {"city": "Seattle"}}}}
{"seq": 8, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 3, "result": {"content": […], "isError": false, "structuredContent": {"city": "Seattle", "temperature_c": 21.5, "conditions": "sunny"}}}}
```

**После** (`traces/after-2026-07-28.jsonl`): один пробный запрос, затем каждый запрос
содержит собственную `_meta`, а у каждого результата есть `resultType`.

```json
{"seq": 2, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 1, "method": "server/discover", "params": {"_meta": {"io.modelcontextprotocol/protocolVersion": "2026-07-28", "io.modelcontextprotocol/clientInfo": {"name": "migration-lab", "version": "1.0.0"}, "io.modelcontextprotocol/clientCapabilities": {}}}}}
{"seq": 3, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 1, "result": {"cacheScope": "private", "capabilities": {…}, "resultType": "complete", "supportedVersions": ["2026-07-28"], "ttlMs": 0, "_meta": {"io.modelcontextprotocol/serverInfo": {"name": "modern-weather", "version": "2.0.0"}}}}}
{"seq": 7, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "get_forecast", "arguments": {"city": "Seattle"}, "_meta": {"io.modelcontextprotocol/protocolVersion": "2026-07-28", …}}}}
{"seq": 8, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 3, "result": {"content": […], "isError": false, "resultType": "complete", "structuredContent": {"city": "Seattle", "temperature_c": 21.5, "conditions": "sunny"}, "_meta": {…}}}}
```

Переименованные импорты ничего из этого не показывают. Трассировка показывает: нет `initialize`, нет
`notifications/initialized`, а версия передаётся в каждом запросе. `prove_revision()`
в `probe_client.py` считывает трассировку и возвращает `legacy 2025-11-25` для
первого файла и `modern 2026-07-28` для второго.
`test_committed_traces_prove_old_and_new` проверяет это, а
`test_fresh_captures_match_the_committed_traces` завершится ошибкой, если новый захват
отличается от зафиксированных файлов.

## Проверки SDK 2.3 `x-mcp-header` при регистрации инструмента

На странице инструментов от 2026-07-28 указано `x-mcp-header` «ДОЛЖНО применяться только к
параметрам с примитивными типами (integer, string, boolean). Параметры типа
number не допускаются»
([Определения инструментов](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)).
Начиная с 2.3.0 SDK проверяет это при регистрации инструмента, а не когда клиент
вызывает его. В
[примечаниях к выпуску 2.3.0](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)
указано `@mcp.tool()`, `add_tool`, а `Tool.from_function` вызывают ошибку
`InvalidSignature` (в PR #3620). В установленном SDK вызов raise находится в
`mcp/server/mcpserver/tools/base.py` L109, а правила — в
`mcp/shared/inbound.py` L191-232.

```python
from typing import Annotated

from pydantic import Field

@server.tool()  # raises InvalidSignature: ... invalid x-mcp-header annotation ...
def by_number(region: Annotated[float, Field(json_schema_extra={"x-mcp-header": "Region"})]) -> str:
    return str(region)
```

`test_x_mcp_header_is_validated_at_registration` Это доказывает: `float`
параметр вызывает ошибку при декораторе, а такая же аннотация у `str`
параметра регистрируется. Если у сервера 1.x была аннотация заголовка у параметра типа `float`,
`str | None`, списка или перечисления, теперь импорт завершится ошибкой. Для необязательного заголовка в примечаниях к выпуску указано
следующее.
`Annotated[str | None, WithJsonSchema({"type": "string", "x-mcp-header": "Region"})] = None`.

## Другие переименования, с которыми вы столкнётесь

В [руководстве по миграции](https://py.sdk.modelcontextprotocol.io/migration/):

- `McpError` теперь `MCPError`
  ([McpError переименован](https://py.sdk.modelcontextprotocol.io/migration/#mcperror-renamed-to-mcperror)).
- `streamablehttp_client` удалён. Используйте `streamable_http_client`либо передайте
  строку URL в `Client`
  ([streamablehttp_client удалено](https://py.sdk.modelcontextprotocol.io/migration/#streamablehttp_client-removed)).
- `httpx` и `httpx-sse` заменены на `httpx2`
  ([замена httpx2](https://py.sdk.modelcontextprotocol.io/migration/#httpx-and-httpx-sse-replaced-by-httpx2)).
- Если в вашем сценарии работы со stdio используется инициированная сервером выборка, запрос информации или
  корневые ресурсы, руководство рекомендует передать `mode="legacy"`. Соединение от 2026-07-28
  отклоняет их с ошибкой `NoBackChannelError`.

## Запуск общего журнала обмена

В [уроке о stateless core](../../17-stateless-core/README.md) есть один
[сетевой журнал обмена](../../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) который должен воспроизводить сервер каждого
языка. Из
`03-GettingStarted\17-stateless-core\solution\python`:

```powershell
python -m pip install -r requirements.txt
python -W error ..\..\test_transcript.py -- python -W error server.py
```

Ожидайте `Ran 1 test` и `OK`. Этот результат был получен для данной карточки.

Затем запустите набор тестов этой лабораторной работы из
`03-GettingStarted\20-migrate-legacy-peer\solution\python` (см. его
[README](../solution/python/README.md)):

```powershell
python -W error -m unittest -v test_migration
```

Ожидайте `Ran 20 tests` и `OK`.

Вернуться к [обзору урока](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от ответственности**:
Этот документ был переведен с использованием сервиса машинного перевода [Co-op Translator](https://github.com/Azure/co-op-translator). Несмотря на наши усилия по обеспечению точности, имейте в виду, что автоматический перевод может содержать ошибки или неточности. Оригинальный документ на его исходном языке следует считать авторитетным источником. Для получения критически важной информации рекомендуется обратиться к профессиональному человеческому переводу. Мы не несем ответственности за любые недоразумения или неправильные толкования, возникшие в результате использования этого перевода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->