# Карта за миграция на Python

> Този урок е насочен към [спецификацията на MCP от 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Използвайте тази карта, за да мигрирате Python MCP сървър и клиент от SDK 1.x
(и по-стари версии) към MCP Python SDK 2.3.0 (2026-07-28). Python е
изпълнимата пътека в лабораторията. Всички фрагменти и записи тук са изпълнени с `mcp==2.3.0`
на Python 3.13. Официалното ръководство е
[Мигриране към v2](https://py.sdk.modelcontextprotocol.io/migration/).

## Сървър: `FastMCP` става `MCPServer`

В
[FastMCP е преименуван на MCPServer](https://py.sdk.modelcontextprotocol.io/migration/#fastmcp-renamed-to-mcpserver)
раздела на ръководството е описана тази промяна. Пакетът `mcp.server.fastmcp` вече не съществува във версия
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

Вътре в инструмент `ctx.fastmcp` вече е `ctx.mcp_server`. В останалото функциите ви `@server.tool()`
не се променят. При stdio, `server.run()` отговаря
`server/discover` и за всяка заявка `_meta` за 2026-07-28 и продължава да приема
ръкостискане `initialize` от по-стар клиент. Затова един процес може да
покаже и предишния, и последващия запис по-долу.

## Клиент: изричното наслояване става `Client(target)`

Във версия 1.x сами изграждахте три слоя: транспорт, сесия и
`initialize` ръкостискане. Това наслояване продължава да работи във версия 2.3.0 и все още поддържа
2025-11-25. Така лабораторията заснема предишния запис (`capture_before` в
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

Във версия 2.3.0, `Client` управлява и трите слоя и избира протокола с помощта на `mode`
([Клиентът по подразбиране използва режим='auto'](https://py.sdk.modelcontextprotocol.io/migration/#client-defaults-to-modeauto)):

```python
# After: one object, and you choose how it negotiates
from mcp import Client, StdioServerParameters

params = StdioServerParameters(command="python", args=["modern_peer.py"])
async with Client(params) as client:  # mode="auto"
    result = await client.call_tool("get_forecast", {"city": "Seattle"})
    print(client.protocol_version, result.structured_content)
```

| `mode` | Какво първо се предава по мрежата | При връзка с `modern_peer.py` |
| --- | --- | --- |
| `"auto"` (стойност по подразбиране) | `server/discover`. При отговор от стара версия се връща към `initialize`. | `2026-07-28` |
| `"2026-07-28"` | Нищо. Клиентът приема версията без предварителна проверка. | `2026-07-28` |
| `"legacy"` | `initialize`, побитово идентично с 1.x. | `2025-11-25` |

В третата колона е отпечатан `client.protocol_version` при изпълнение на
фрагмент във всеки режим. Полето `mode` и неговият docstring са на
`mcp/client/client.py` L335-342, а `Client.__aenter__` (L452-475) разклоненията
го използват: `"legacy"` извиква `initialize`, `"auto"` извиква `negotiate_auto`, а
фиксираният режим извиква `adopt` без предварителна проверка (L467).

### Две стойности по подразбиране, които трябва да знаете, преди да разчитате на тях

- **`mode="auto"` се връща към предишния режим при почти всяка грешка.** `negotiate_auto`
  (`mcp/client/_probe.py` L52-114) извиква `initialize()` за всяка грешка JSON-RPC
  освен -32022, когато няма обща версия (L71-81). При HTTP
  транспортът превръща обикновена грешка 401 в грешка JSON-RPC, така че липсващ токен
  понижава версията на връзката. Тестът
  `test_sdk_auto_mode_downgrades_on_a_bare_401` записва това. В лабораторията
  `negotiate()` правилото е по-строго: грешка за липса на разрешение или HTTP 401/403 никога не избира
  версия.
- **Фиксираната версия `mode` не изпраща предварителна проверка.** При връзка със стар сървър, който не проверява
  за `initialize`, първата заявка е истинската ви `tools/call`, а старият
  сървър я изпълнява. След това SDK отхвърля отговора, защото резултатът няма
  поле `resultType`. Тестът
  `test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` показва, че
  извикването е изпълнено, преди клиентът да го забележи. Ако са важни страничните ефекти, първо направете проверка
  с помощта на `negotiate()` в тази лаборатория или използвайте `mode="auto"` със собствената си обработка на удостоверяването
  .

Времето за изчакване на проверката в `mode="auto"` е `DISCOVER_TIMEOUT_SECONDS = 10.0`
(`mcp/client/session.py` L68). То не е `Client` аргумент, затова лабораторията
`negotiate()` използва `probe_timeout` вместо това, а тестовете задават 0,5 секунди.

## Заснетият запис

Ето същото `get_forecast` извикване към същия `modern_peer.py`, от
записите в хранилището. Редовете са съкратени с `…`.

**Преди** (`traces/before-2025-11-25.jsonl`): ръкостискане, последвано от обикновени заявки.

```json
{"seq": 1, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {"protocolVersion": "2025-11-25", "capabilities": {}, "clientInfo": {"name": "migration-lab", "version": "1.0.0"}}}}
{"seq": 2, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 1, "result": {"capabilities": {…}, "protocolVersion": "2025-11-25", "serverInfo": {"name": "modern-weather", "version": "2.0.0"}}}}
{"seq": 3, "dir": "client->server", "message": {"jsonrpc": "2.0", "method": "notifications/initialized"}}
{"seq": 7, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "get_forecast", "arguments": {"city": "Seattle"}}}}
{"seq": 8, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 3, "result": {"content": […], "isError": false, "structuredContent": {"city": "Seattle", "temperature_c": 21.5, "conditions": "sunny"}}}}
```

**След** (`traces/after-2026-07-28.jsonl`): една проверка, следвана от всяка заявка
носи собствена `_meta`, а всеки резултат има `resultType`.

```json
{"seq": 2, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 1, "method": "server/discover", "params": {"_meta": {"io.modelcontextprotocol/protocolVersion": "2026-07-28", "io.modelcontextprotocol/clientInfo": {"name": "migration-lab", "version": "1.0.0"}, "io.modelcontextprotocol/clientCapabilities": {}}}}}
{"seq": 3, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 1, "result": {"cacheScope": "private", "capabilities": {…}, "resultType": "complete", "supportedVersions": ["2026-07-28"], "ttlMs": 0, "_meta": {"io.modelcontextprotocol/serverInfo": {"name": "modern-weather", "version": "2.0.0"}}}}}
{"seq": 7, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "get_forecast", "arguments": {"city": "Seattle"}, "_meta": {"io.modelcontextprotocol/protocolVersion": "2026-07-28", …}}}}
{"seq": 8, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 3, "result": {"content": […], "isError": false, "resultType": "complete", "structuredContent": {"city": "Seattle", "temperature_c": 21.5, "conditions": "sunny"}, "_meta": {…}}}}
```

Преименуванията при импортиране не показват нищо от това. Записът го показва: няма `initialize`, няма
`notifications/initialized`и има версия във всяка заявка. `prove_revision()`
в `probe_client.py` чете запис и връща `legacy 2025-11-25` за
първия файл и `modern 2026-07-28` за втория.
`test_committed_traces_prove_old_and_new` проверява това и
`test_fresh_captures_match_the_committed_traces` се проваля, ако ново заснемане
се различава от файловете в хранилището.

## Проверки в SDK 2.3 `x-mcp-header` при регистриране на инструмент

Страницата за инструменти от 2026-07-28 гласи `x-mcp-header` „ТРЯБВА да се прилага само към
параметри с примитивни типове (цяло число, низ, булева стойност). Параметри с тип
число не са разрешени“
([Дефиниции на инструменти](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)).
От версия 2.3.0 SDK налага това правило при регистриране на инструмента, а не когато клиент
го извика. В
[бележките за изданието 2.3.0](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)
се посочва `@mcp.tool()`, `add_tool`, а `Tool.from_function` предизвиква грешка в
`InvalidSignature` (PR #3620). В инсталирания SDK грешката се предизвиква на
`mcp/server/mcpserver/tools/base.py` L109, а правилата са на
`mcp/shared/inbound.py` L191-232.

```python
from typing import Annotated

from pydantic import Field

@server.tool()  # raises InvalidSignature: ... invalid x-mcp-header annotation ...
def by_number(region: Annotated[float, Field(json_schema_extra={"x-mcp-header": "Region"})]) -> str:
    return str(region)
```

`test_x_mcp_header_is_validated_at_registration` го доказва: за параметъра `float`
се вдига грешка при декоратора, а същата анотация на параметър `str`
се регистрира. Ако сървър от 1.x имаше анотация за заглавка на параметър `float`,
`str | None`, списък или enum, сега ще възникне грешка при импортиране. За
незадължителна заглавка бележките за изданието дават
`Annotated[str | None, WithJsonSchema({"type": "string", "x-mcp-header": "Region"})] = None`.

## Други преименувания, с които ще се сблъскате

В [ръководството за мигриране](https://py.sdk.modelcontextprotocol.io/migration/):

- `McpError` вече е `MCPError`
  ([McpError е преименуван](https://py.sdk.modelcontextprotocol.io/migration/#mcperror-renamed-to-mcperror)).
- `streamablehttp_client` е премахнат. Използвайте `streamable_http_client`или подайте
  низ с URL към `Client`
  ([streamablehttp_client е премахнат](https://py.sdk.modelcontextprotocol.io/migration/#streamablehttp_client-removed)).
- `httpx` и `httpx-sse` са заменени от `httpx2`
  ([замяната с httpx2](https://py.sdk.modelcontextprotocol.io/migration/#httpx-and-httpx-sse-replaced-by-httpx2)).
- Ако работният ви процес със stdio разчита на инициирани от сървъра семплиране, извличане на данни или
  корени, ръководството казва да подадете `mode="legacy"`. Връзка от 2026-07-28
  ги отхвърля с `NoBackChannelError`.

## Изпълнете общия транскрипт

В [урока за stateless core](../../17-stateless-core/README.md) има един
[транскрипт на обмена по мрежата](../../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) който сървърът на всеки
език трябва да възпроизведе. От
`03-GettingStarted\17-stateless-core\solution\python`:

```powershell
python -m pip install -r requirements.txt
python -W error ..\..\test_transcript.py -- python -W error server.py
```

Очаквайте `Ran 1 test` и `OK`. Този резултат беше наблюдаван за тази карта.

След това изпълнете набора от тестове на тази лаборатория от
`03-GettingStarted\20-migrate-legacy-peer\solution\python` (вижте нейния
[README](../solution/python/README.md)):

```powershell
python -W error -m unittest -v test_migration
```

Очаквайте `Ran 20 tests` и `OK`.

Върнете се към [общия преглед на урока](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от отговорност**:
Този документ е преведен с помощта на AI преводачески услуга [Co-op Translator](https://github.com/Azure/co-op-translator). Въпреки че се стремим към точност, моля имайте предвид, че автоматизираните преводи могат да съдържат грешки или неточности. Оригиналният документ на неговия роден език трябва да се счита за авторитетен източник. За критична информация се препоръчва професионален човешки превод. Ние не носим отговорност за каквито и да е недоразумения или неправилни тълкувания, произтичащи от използването на този превод.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->