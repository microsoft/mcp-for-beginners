# Картка міграції Python

> Цей урок орієнтований на [специфікацію MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Скористайтеся цією карткою, щоб перенести MCP-сервер і клієнт Python із SDK 1.x
(до 2025-11-25 включно) на MCP Python SDK 2.3.0 (2026-07-28). Python — це
практична частина лабораторної роботи, яку можна запустити. Усі наведені тут фрагменти коду й трасування виконано з `mcp==2.3.0`
на Python 3.13. Офіційний посібник — це
[Міграція на v2](https://py.sdk.modelcontextprotocol.io/migration/).

## Сервер: `FastMCP` стає `MCPServer`

У розділі посібника
[FastMCP перейменовано на MCPServer](https://py.sdk.modelcontextprotocol.io/migration/#fastmcp-renamed-to-mcpserver)
наведено перейменування. Пакета `mcp.server.fastmcp` більше не існує в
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

Усередині інструмента `ctx.fastmcp` тепер `ctx.mcp_server`. Ваші `@server.tool()`
функції інакше не змінюються. У stdio `server.run()` відповідає
`server/discover` і для кожного запиту `_meta` для 2026-07-28, і він усе ще приймає
рукостискання `initialize` від старого клієнта. Саме тому один процес може
створити наведені нижче трасування до і після змін.

## Клієнт: явне пошарове компонування замінено на `Client(target)`

У версії 1.x ви самостійно створювали три рівні: транспорт, сеанс і
`initialize` рукостискання. Таке пошарове компонування і далі працює у 2.3.0 та підтримує
2025-11-25. Так лабораторна робота фіксує трасування до змін (`capture_before` у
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

У версії 2.3.0 `Client` відповідає за всі три рівні й вибирає протокол за допомогою `mode`
([Клієнт за замовчуванням використовує режим mode='auto'](https://py.sdk.modelcontextprotocol.io/migration/#client-defaults-to-modeauto)):

```python
# After: one object, and you choose how it negotiates
from mcp import Client, StdioServerParameters

params = StdioServerParameters(command="python", args=["modern_peer.py"])
async with Client(params) as client:  # mode="auto"
    result = await client.call_tool("get_forecast", {"city": "Seattle"})
    print(client.protocol_version, result.structured_content)
```

| `mode` | Що першим передається мережею | Для `modern_peer.py` |
| --- | --- | --- |
| `"auto"` (режиму за замовчуванням) | `server/discover`. Якщо отримано застарілу відповідь, відбувається перехід на `initialize`. | `2026-07-28` |
| `"2026-07-28"` | Нічого. Клієнт приймає версію без пробного запиту. | `2026-07-28` |
| `"legacy"` | `initialize`, байт у байт, як у 1.x. | `2025-11-25` |

У третьому стовпці наведено виведене значення `client.protocol_version` під час запуску
фрагмента коду в кожному режимі. Поле `mode` і його docstring містяться в
`mcp/client/client.py` L335-342, а `Client.__aenter__` (L452-475) гілки
залежать від нього: `"legacy"` викликає `initialize`, `"auto"` викликає `negotiate_auto`, а
закріплення версії викликає `adopt` без пробного запиту (L467).

### Два параметри за замовчуванням, про які варто знати, перш ніж покладатися на них

- **`mode="auto"` переходить на запасний варіант майже за будь-якої помилки.** `negotiate_auto`
  (`mcp/client/_probe.py` L52-114) викликає `initialize()` для кожної помилки JSON-RPC
  крім -32022, коли немає спільної версії (L71-81). Через HTTP
  транспорт перетворює звичайну відповідь 401 на помилку JSON-RPC, тож відсутній токен
  призводить до пониження версії з’єднання. Тест
  `test_sdk_auto_mode_downgrades_on_a_bare_401` фіксує це. У лабораторній роботі
  `negotiate()` суворіше: помилка доступу або HTTP 401/403 ніколи не вибирає
  епоху.
- **Закріплений режим `mode` не надсилає пробного запиту.** Якщо старий сервер не перевіряє
  наявність `initialize`, перший запит — це справжній `tools/call`, і старий
  сервер виконує його. Після цього SDK відхиляє відповідь, оскільки результат не містить
  жодного `resultType`. Тест
  `test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` показує, що
  виклик виконався, перш ніж клієнт це помітив. Якщо важливі побічні ефекти, спочатку виконайте пробний запит
  за допомогою `negotiate()` у цій лабораторній роботі або використовуйте `mode="auto"` з власною обробкою автентифікації
  .

Час очікування пробного запиту в `mode="auto"` становить `DISCOVER_TIMEOUT_SECONDS = 10.0`
(`mcp/client/session.py` L68). Це не `Client` аргумент, тож у лабораторній роботі
`negotiate()` використовується `probe_timeout` натомість, а в тестах передається 0,5 секунди.

## Зафіксоване трасування

Ось той самий `get_forecast` виклик до того самого `modern_peer.py`, із
зафіксованих трасувань. Рядки обрізано за допомогою `…`.

**До** (`traces/before-2025-11-25.jsonl`): рукостискання, а потім звичайні запити.

```json
{"seq": 1, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {"protocolVersion": "2025-11-25", "capabilities": {}, "clientInfo": {"name": "migration-lab", "version": "1.0.0"}}}}
{"seq": 2, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 1, "result": {"capabilities": {…}, "protocolVersion": "2025-11-25", "serverInfo": {"name": "modern-weather", "version": "2.0.0"}}}}
{"seq": 3, "dir": "client->server", "message": {"jsonrpc": "2.0", "method": "notifications/initialized"}}
{"seq": 7, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "get_forecast", "arguments": {"city": "Seattle"}}}}
{"seq": 8, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 3, "result": {"content": […], "isError": false, "structuredContent": {"city": "Seattle", "temperature_c": 21.5, "conditions": "sunny"}}}}
```

**Після** (`traces/after-2026-07-28.jsonl`): один пробний запит, а потім кожен запит
містить власний `_meta`, і кожен результат має `resultType`.

```json
{"seq": 2, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 1, "method": "server/discover", "params": {"_meta": {"io.modelcontextprotocol/protocolVersion": "2026-07-28", "io.modelcontextprotocol/clientInfo": {"name": "migration-lab", "version": "1.0.0"}, "io.modelcontextprotocol/clientCapabilities": {}}}}}
{"seq": 3, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 1, "result": {"cacheScope": "private", "capabilities": {…}, "resultType": "complete", "supportedVersions": ["2026-07-28"], "ttlMs": 0, "_meta": {"io.modelcontextprotocol/serverInfo": {"name": "modern-weather", "version": "2.0.0"}}}}}
{"seq": 7, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "get_forecast", "arguments": {"city": "Seattle"}, "_meta": {"io.modelcontextprotocol/protocolVersion": "2026-07-28", …}}}}
{"seq": 8, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 3, "result": {"content": […], "isError": false, "resultType": "complete", "structuredContent": {"city": "Seattle", "temperature_c": 21.5, "conditions": "sunny"}, "_meta": {…}}}}
```

Перейменовані імпорти цього не показують. Трасування показує: немає `initialize`, немає
`notifications/initialized`, а версія є в кожному запиті. `prove_revision()`
у `probe_client.py` читає трасування та повертає `legacy 2025-11-25` для
першого файла і `modern 2026-07-28` для другого.
`test_committed_traces_prove_old_and_new` перевіряє це, а
`test_fresh_captures_match_the_committed_traces` завершується помилкою, якщо новий знімок
відрізняється від зафіксованих файлів.

## Перевірки SDK 2.3 `x-mcp-header` під час реєстрації інструмента

На сторінці інструментів 2026-07-28 зазначено `x-mcp-header` «МОЖНА застосовувати лише до
параметрів із примітивними типами (integer, string, boolean). Параметри з
типом number не дозволені»
([Визначення інструментів](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)).
Починаючи з 2.3.0 SDK перевіряє це під час реєстрації інструмента, а не коли клієнт
його викликає. У
[примітках до випуску 2.3.0](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)
зазначено `@mcp.tool()`, `add_tool`, і `Tool.from_function` спричиняють помилку
`InvalidSignature` (PR #3620). В установленому SDK помилка виникає в
`mcp/server/mcpserver/tools/base.py` L109, а правила наведено в
`mcp/shared/inbound.py` L191-232.

```python
from typing import Annotated

from pydantic import Field

@server.tool()  # raises InvalidSignature: ... invalid x-mcp-header annotation ...
def by_number(region: Annotated[float, Field(json_schema_extra={"x-mcp-header": "Region"})]) -> str:
    return str(region)
```

`test_x_mcp_header_is_validated_at_registration` Це доводить: `float`
параметр спричиняє помилку під час застосування декоратора, а така сама анотація для параметра `str`
реєструється. Якщо сервер 1.x мав анотацію заголовка для параметра `float`,
`str | None`, списку або enum, тепер імпорт завершується помилкою. Для
необов’язкового заголовка в примітках до випуску наведено
`Annotated[str | None, WithJsonSchema({"type": "string", "x-mcp-header": "Region"})] = None`.

## Інші перейменування, з якими ви зіткнетеся

У [посібнику з міграції](https://py.sdk.modelcontextprotocol.io/migration/):

- `McpError` тепер є `MCPError`
  ([McpError перейменовано](https://py.sdk.modelcontextprotocol.io/migration/#mcperror-renamed-to-mcperror)).
- `streamablehttp_client` вилучено. Використовуйте `streamable_http_client`, або передайте рядок URL-адреси до
  посібника `Client`
  ([streamablehttp_client вилучено](https://py.sdk.modelcontextprotocol.io/migration/#streamablehttp_client-removed)).
- `httpx` і `httpx-sse` замінено на `httpx2`
  ([перехід на httpx2](https://py.sdk.modelcontextprotocol.io/migration/#httpx-and-httpx-sse-replaced-by-httpx2)).
- Якщо ваш робочий процес stdio залежить від ініційованих сервером sampling, elicitation або
  roots, у посібнику сказано передати `mode="legacy"`. З’єднання 2026-07-28
  відхиляє їх із `NoBackChannelError`.

## Запустіть спільне трасування

У [уроці про stateless core](../../17-stateless-core/README.md) є одне
[протокольне трасування](../../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) яке має відтворити сервер кожної
мови. З
`03-GettingStarted\17-stateless-core\solution\python`:

```powershell
python -m pip install -r requirements.txt
python -W error ..\..\test_transcript.py -- python -W error server.py
```

Очікується `Ran 1 test` і `OK`. Цей результат зафіксовано для цієї картки.

Далі запустіть набір тестів цієї лабораторної роботи з
`03-GettingStarted\20-migrate-legacy-peer\solution\python` (див. її
[README](../solution/python/README.md)):

```powershell
python -W error -m unittest -v test_migration
```

Очікується `Ran 20 tests` і `OK`.

Повернутися до [огляду уроку](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Відмова від відповідальності**:
Цей документ було перекладено за допомогою сервісу штучного інтелекту для перекладу [Co-op Translator](https://github.com/Azure/co-op-translator). Хоча ми прагнемо до точності, будь ласка, майте на увазі, що автоматичні переклади можуть містити помилки або неточності. Оригінальний документ рідною мовою слід вважати авторитетним джерелом. Для критично важливої інформації рекомендується професійний людський переклад. Ми не несемо відповідальності за будь-які непорозуміння або неправильні тлумачення, що виникли внаслідок використання цього перекладу.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->