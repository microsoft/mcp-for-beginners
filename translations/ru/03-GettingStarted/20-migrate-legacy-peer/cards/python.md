# Карточка миграции Python

> Это занятие посвящено [спецификации MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Используйте эту карточку, чтобы перенести сервер и клиент MCP на Python с SDK 1.x
(от 2025-11-25 и более ранних версий) на MCP Python SDK 2.3.0 (2026-07-28). Python —
исполняемая часть лабораторной работы. Каждый фрагмент кода и трассировка здесь запускались с `mcp==2.3.0`
на Python 3.13. Официальное руководство:
[Переход на v2](https://py.sdk.modelcontextprotocol.io/migration/).

## Сервер: `FastMCP` становится `MCPServer`

В руководстве в разделе
[FastMCP переименован в MCPServer](https://py.sdk.modelcontextprotocol.io/migration/#fastmcp-renamed-to-mcpserver)
описано это переименование. В версии 2.3.0 пакета `mcp.server.fastmcp`
больше нет.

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

Внутри инструмента `ctx.fastmcp` теперь называется `ctx.mcp_server`. Ваши функции `@server.tool()`
в остальном не меняются. При работе через stdio `server.run()` отвечает
за `server/discover` и `_meta` для каждого запроса от 2026-07-28, при этом принимает
рукопожатие `initialize` от старого клиента. Поэтому один процесс может
сформировать обе трассировки — до и после, приведённые ниже.

## Клиент: явное объединение слоёв заменено на `Client(target)`

В версии 1.x вы самостоятельно создавали три слоя: транспорт, сессию и
рукопожатие `initialize`. Эта схема по-прежнему работает в версии 2.3.0 и по-прежнему использует
версию 2025-11-25. Именно так лабораторная работа записывает трассировку до изменений (`capture_before` в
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

В версии 2.3.0 за все три слоя отвечает `Client`, выбирая протокол с помощью `mode`
([для Client режим по умолчанию — 'auto'](https://py.sdk.modelcontextprotocol.io/migration/#client-defaults-to-modeauto)):

```python
# After: one object, and you choose how it negotiates
from mcp import Client, StdioServerParameters

params = StdioServerParameters(command="python", args=["modern_peer.py"])
async with Client(params) as client:  # mode="auto"
    result = await client.call_tool("get_forecast", {"city": "Seattle"})
    print(client.protocol_version, result.structured_content)
```

| `mode` | Что первым передаётся по сети | При работе с `modern_peer.py` |
| --- | --- | --- |
| `"auto"` (по умолчанию) | `server/discover`. При ответе старого формата переключается на `initialize`. | `2026-07-28` |
| `"2026-07-28"` | Ничего. Клиент принимает версию без пробного запроса. | `2026-07-28` |
| `"legacy"` | `initialize`, побайтно так же, как в версии 1.x. | `2025-11-25` |

В третьем столбце указано выведенное значение `client.protocol_version` при запуске
фрагмента кода с каждым режимом. Поле `mode` и его строка документации находятся в
`mcp/client/client.py` L335-342, а `Client.__aenter__` (L452-475) выбирает ветку
в зависимости от него: `"legacy"` вызывает `initialize`, `"auto"` вызывает `negotiate_auto`, а
при закреплённой версии вызывает `adopt` без пробного запроса (L467).

### Два параметра по умолчанию, которые стоит учитывать

- **`mode="auto"` выполняет откат при почти любой ошибке.** `negotiate_auto`
  (`mcp/client/_probe.py` L52-114) вызывает `initialize()` при каждой ошибке JSON-RPC,
  кроме ошибки -32022, когда нет общей версии (L71-81). При работе через HTTP
  транспорт преобразует обычный ответ 401 в ошибку JSON-RPC, поэтому отсутствие токена
  приводит к понижению версии соединения. Это зафиксировано тестом
  `test_sdk_auto_mode_downgrades_on_a_bare_401`. В лабораторной работе используется более строгая проверка
  `negotiate()`: ошибка доступа или HTTP 401/403 никогда не приводит к выбору
  версии протокола.
- **Для закреплённой версии `mode` пробный запрос не отправляется.** Если старый сервер не проверяет
  `initialize`, первым запросом становится ваш настоящий `tools/call`, и старый
  сервер выполняет его. После этого SDK отклоняет ответ, поскольку в результате нет
  `resultType`. Тест
  `test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` показывает,
  что вызов успел выполниться до того, как клиент обнаружил проблему. Если важны побочные эффекты,
  сначала отправьте пробный запрос с помощью `negotiate()`, как в этой лабораторной работе, или используйте `mode="auto"` со своей
  обработкой авторизации.

Тайм-аут пробного запроса в `mode="auto"` равен `DISCOVER_TIMEOUT_SECONDS = 10.0`
(`mcp/client/session.py` L68). Это не аргумент `Client`, поэтому в лабораторной работе
`negotiate()` принимает `probe_timeout`, а тесты задают значение 0.5 секунды.

## Записанная трассировка

Вот вызов того же `get_forecast` для того же `modern_peer.py` из
сохранённых трассировок. Строки обрезаны с помощью `…`.

**До** (`traces/before-2025-11-25.jsonl`): рукопожатие, затем запросы без оболочки.

```json
{"seq": 1, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {"protocolVersion": "2025-11-25", "capabilities": {}, "clientInfo": {"name": "migration-lab", "version": "1.0.0"}}}}
{"seq": 2, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 1, "result": {"capabilities": {…}, "protocolVersion": "2025-11-25", "serverInfo": {"name": "modern-weather", "version": "2.0.0"}}}}
{"seq": 3, "dir": "client->server", "message": {"jsonrpc": "2.0", "method": "notifications/initialized"}}
{"seq": 7, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "get_forecast", "arguments": {"city": "Seattle"}}}}
{"seq": 8, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 3, "result": {"content": […], "isError": false, "structuredContent": {"city": "Seattle", "temperature_c": 21.5, "conditions": "sunny"}}}}
```

**После** (`traces/after-2026-07-28.jsonl`): один пробный запрос, затем в каждом запросе
передаётся собственный `_meta`, а в каждом результате есть `resultType`.

```json
{"seq": 2, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 1, "method": "server/discover", "params": {"_meta": {"io.modelcontextprotocol/protocolVersion": "2026-07-28", "io.modelcontextprotocol/clientInfo": {"name": "migration-lab", "version": "1.0.0"}, "io.modelcontextprotocol/clientCapabilities": {}}}}}
{"seq": 3, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 1, "result": {"cacheScope": "private", "capabilities": {…}, "resultType": "complete", "supportedVersions": ["2026-07-28"], "ttlMs": 0, "_meta": {"io.modelcontextprotocol/serverInfo": {"name": "modern-weather", "version": "2.0.0"}}}}}
{"seq": 7, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "get_forecast", "arguments": {"city": "Seattle"}, "_meta": {"io.modelcontextprotocol/protocolVersion": "2026-07-28", …}}}}
{"seq": 8, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 3, "result": {"content": […], "isError": false, "resultType": "complete", "structuredContent": {"city": "Seattle", "temperature_c": 21.5, "conditions": "sunny"}, "_meta": {…}}}}
```

По переименованным импортам ничего из этого не видно. Трассировка показывает: нет `initialize`, нет
`notifications/initialized`, и в каждом запросе указана версия. `prove_revision()`
в `probe_client.py` читает трассировку и возвращает `legacy 2025-11-25` для
первого файла и `modern 2026-07-28` для второго.
`test_committed_traces_prove_old_and_new` проверяет это, а
`test_fresh_captures_match_the_committed_traces` завершится с ошибкой, если новая запись
будет отличаться от сохранённых файлов.

## SDK 2.3 проверяет `x-mcp-header` при регистрации инструмента

На странице инструментов за 2026-07-28 указано, что `x-mcp-header` «ДОЛЖЕН применяться только к
параметрам с примитивными типами (integer, string, boolean). Параметры
типа number не допускаются»
([Определения инструментов](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)).
Начиная с версии 2.3.0, SDK проверяет это при регистрации инструмента, а не при вызове его клиентом.
В
[примечаниях к выпуску 2.3.0](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)
сказано, что `@mcp.tool()`, `add_tool` и `Tool.from_function` вызывают
`InvalidSignature` (PR #3620). В установленном SDK эта ошибка вызывается в
`mcp/server/mcpserver/tools/base.py` L109, а правила описаны в
`mcp/shared/inbound.py` L191-232.

```python
from typing import Annotated

from pydantic import Field

@server.tool()  # raises InvalidSignature: ... invalid x-mcp-header annotation ...
def by_number(region: Annotated[float, Field(json_schema_extra={"x-mcp-header": "Region"})]) -> str:
    return str(region)
```

`test_x_mcp_header_is_validated_at_registration` подтверждает это: параметр `float`
вызывает ошибку при применении декоратора, а та же аннотация для параметра `str`
позволяет зарегистрировать инструмент. Если сервер версии 1.x использовал аннотацию заголовка для параметра `float`,
`str | None`, типа list или enum, теперь при импорте возникнет ошибка. Для необязательного заголовка
в примечаниях к выпуску указано
`Annotated[str | None, WithJsonSchema({"type": "string", "x-mcp-header": "Region"})] = None`.

## Другие переименования, с которыми вы столкнётесь

Из [руководства по миграции](https://py.sdk.modelcontextprotocol.io/migration/):

- `McpError` теперь называется `MCPError`
  ([McpError переименован](https://py.sdk.modelcontextprotocol.io/migration/#mcperror-renamed-to-mcperror)).
- `streamablehttp_client` удалён. Используйте `streamable_http_client` или передайте
  строку URL в `Client`
  ([streamablehttp_client удалён](https://py.sdk.modelcontextprotocol.io/migration/#streamablehttp_client-removed)).
- `httpx` и `httpx-sse` заменены на `httpx2`
  ([переход на httpx2](https://py.sdk.modelcontextprotocol.io/migration/#httpx-and-httpx-sse-replaced-by-httpx2)).
- Если ваш сценарий работы через stdio использует инициируемые сервером выборку, запрос дополнительных данных или
  корневые ресурсы, руководство советует передать `mode="legacy"`. Соединение версии 2026-07-28
  отклоняет их с ошибкой `NoBackChannelError`.

## Запустите общий протокол обмена

В [уроке об архитектурном ядре без состояния](../../17-stateless-core/README.md) есть один
[протокол обмена](../../../../../03-GettingStarted/17-stateless-core/wire-transcript.json), который должен воспроизводить сервер на
любом языке. Из
`03-GettingStarted\17-stateless-core\solution\python`:

```powershell
python -m pip install -r requirements.txt
python -W error ..\..\test_transcript.py -- python -W error server.py
```

Ожидаются `Ran 1 test` и `OK`. Именно такой результат наблюдался для этой карточки.

Затем запустите набор тестов этой лабораторной работы из
`03-GettingStarted\20-migrate-legacy-peer\solution\python` (см.
[README](../solution/python/README.md)):

```powershell
python -W error -m unittest -v test_migration
```

Ожидаются `Ran 20 tests` и `OK`.

Вернитесь к [обзору урока](../README.md).


---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от ответственности**:
Этот документ был переведен с использованием сервиса машинного перевода [Co-op Translator](https://github.com/Azure/co-op-translator). Несмотря на наши усилия по обеспечению точности, имейте в виду, что автоматический перевод может содержать ошибки или неточности. Оригинальный документ на его исходном языке следует считать авторитетным источником. Для получения критически важной информации рекомендуется обратиться к профессиональному человеческому переводу. Мы не несем ответственности за любые недоразумения или неправильные толкования, возникшие в результате использования этого перевода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->