# Карта за миграция на Python

> Този урок е насочен към [спецификацията MCP от 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Използвайте тази карта, за да мигрирате MCP сървър и клиент на Python от SDK 1.x
(от 2025-11-25 и по-стари версии) към MCP Python SDK 2.3.0 (2026-07-28). Python е
изпълнимият вариант на лабораторното упражнение. Всеки откъс от код и всяко проследяване тук са изпълнени с `mcp==2.3.0`
с Python 3.13. Официалното ръководство е
[Мигриране към v2](https://py.sdk.modelcontextprotocol.io/migration/).

## Сървър: `FastMCP` става `MCPServer`

В раздела на ръководството
[FastMCP е преименуван на MCPServer](https://py.sdk.modelcontextprotocol.io/migration/#fastmcp-renamed-to-mcpserver)
се описва преименуването. Пакетът `mcp.server.fastmcp` вече не съществува във версия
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

Вътре в инструмент `ctx.fastmcp` сега е `ctx.mcp_server`. В останалото функциите ви не се променят. При stdio `@server.tool()`
отговаря `server.run()` и за всяка заявка
`server/discover` за 2026-07-28, като все още приема `_meta` сесия за връзка
съобщение за установяване на връзка `initialize` от по-стар клиент. Затова един процес може да
генерира както проследяванията отпреди, така и тези след миграцията.

## Клиент: изричното наслояване става `Client(target)`

В 1.x вие сами изграждахте три слоя: транспорт, сесия и
`initialize` установяване на връзка. Това наслояване продължава да работи във версия 2.3.0 и все още използва протокола
от 2025-11-25. Така лабораторното упражнение записва проследяването отпреди миграцията (`capture_before` във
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

Във версия 2.3.0 `Client` обединява трите слоя и избира протокола чрез `mode`
([Клиентът използва по подразбиране режим='auto'](https://py.sdk.modelcontextprotocol.io/migration/#client-defaults-to-modeauto)):

```python
# After: one object, and you choose how it negotiates
from mcp import Client, StdioServerParameters

params = StdioServerParameters(command="python", args=["modern_peer.py"])
async with Client(params) as client:  # mode="auto"
    result = await client.call_tool("get_forecast", {"city": "Seattle"})
    print(client.protocol_version, result.structured_content)
```

| `mode` | Какво първо се изпраща по мрежата | При връзка с `modern_peer.py` |
| --- | --- | --- |
| `"auto"` (по подразбиране) | `server/discover`. При отговор от стара версия преминава към `initialize`. | `2026-07-28` |
| `"2026-07-28"` | Нищо. Клиентът приема версията без предварителна заявка. | `2026-07-28` |
| `"legacy"` | `initialize`, байт по байт като в 1.x. | `2025-11-25` |

Третата колона показва отпечатаното `client.protocol_version` при изпълнение на
откъса с всеки режим. Полето `mode` и неговият docstring са на
`mcp/client/client.py` L335-342, а `Client.__aenter__` (L452-475) проверява това поле:
извиква `"legacy"` извиква `initialize`, `"auto"` извиква `negotiate_auto`, а фиксираната версия
извиква `adopt` без предварителна заявка (L467).

### Две настройки по подразбиране, които е добре да знаете предварително

- **`mode="auto"` преминава към друга версия при почти всяка грешка.** `negotiate_auto`
  (`mcp/client/_probe.py` L52-114) извиква `initialize()` за всяка JSON-RPC
  грешка с изключение на -32022, когато няма съвместима версия (L71-81). При HTTP транспортът
  преобразува обикновен отговор 401 в JSON-RPC грешка, така че липсващ токен
  понижава версията на връзката. Тестът
  `test_sdk_auto_mode_downgrades_on_a_bare_401` регистрира това. Лабораторното упражнение използва по-строг подход: грешка за разрешения или HTTP 401
  `negotiate()` 403 никога не избира/епоха.
  фиксирана версия
- **не изпраща предварителна заявка `mode` При стар сървър, който не проверява.** за
  , първата заявка е реалната ви `initialize`, а старият `tools/call`сървър я изпълнява. След това SDK отхвърля отговора, защото резултатът няма
  поле
  . Тестът `resultType`показва, че извикването е изпълнено, преди клиентът да разбере за проблема. Ако страничните ефекти имат значение, първо проверете
  `test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` с
  в това лабораторно упражнение или използвайте
  със собствена логика за удостоверяване `negotiate()` . `mode="auto"` Времето за изчакване на предварителната заявка в
  е

L68 `mode="auto"` . То не е `DISCOVER_TIMEOUT_SECONDS = 10.0`
(`mcp/client/session.py` аргумент, затова лабораторното упражнение вместо това)използва `Client` , а тестовете задават 0,5 секунди.
`negotiate()` Записаното проследяване `probe_timeout` Ето същото

## извикване към същия

, от `get_forecast` записаните проследявания. Редовете са съкратени с `modern_peer.py`Преди
: установяване на връзка, после обикновени заявки. `…`.

**След** (`traces/before-2025-11-25.jsonl`): една предварителна заявка, после всяка заявка

```json
{"seq": 1, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {"protocolVersion": "2025-11-25", "capabilities": {}, "clientInfo": {"name": "migration-lab", "version": "1.0.0"}}}}
{"seq": 2, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 1, "result": {"capabilities": {…}, "protocolVersion": "2025-11-25", "serverInfo": {"name": "modern-weather", "version": "2.0.0"}}}}
{"seq": 3, "dir": "client->server", "message": {"jsonrpc": "2.0", "method": "notifications/initialized"}}
{"seq": 7, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "get_forecast", "arguments": {"city": "Seattle"}}}}
{"seq": 8, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 3, "result": {"content": […], "isError": false, "structuredContent": {"city": "Seattle", "temperature_c": 21.5, "conditions": "sunny"}}}}
```

**съдържа собствена** (`traces/after-2026-07-28.jsonl`), а всеки резултат има
Преименуваните импорти не разкриват нищо от това. Проследяването го прави: няма `_meta`, няма `resultType`.

```json
{"seq": 2, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 1, "method": "server/discover", "params": {"_meta": {"io.modelcontextprotocol/protocolVersion": "2026-07-28", "io.modelcontextprotocol/clientInfo": {"name": "migration-lab", "version": "1.0.0"}, "io.modelcontextprotocol/clientCapabilities": {}}}}}
{"seq": 3, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 1, "result": {"cacheScope": "private", "capabilities": {…}, "resultType": "complete", "supportedVersions": ["2026-07-28"], "ttlMs": 0, "_meta": {"io.modelcontextprotocol/serverInfo": {"name": "modern-weather", "version": "2.0.0"}}}}}
{"seq": 7, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "get_forecast", "arguments": {"city": "Seattle"}, "_meta": {"io.modelcontextprotocol/protocolVersion": "2026-07-28", …}}}}
{"seq": 8, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 3, "result": {"content": […], "isError": false, "resultType": "complete", "structuredContent": {"city": "Seattle", "temperature_c": 21.5, "conditions": "sunny"}, "_meta": {…}}}}
```

и има версия във всяка заявка. `initialize`в
`notifications/initialized`чете проследяване и връща `prove_revision()`
за `probe_client.py` първия файл и `legacy 2025-11-25` за втория.
проверява това и `modern 2026-07-28` се проваля, ако новият запис
`test_committed_traces_prove_old_and_new` се различава от записаните файлове.
`test_fresh_captures_match_the_committed_traces` Проверки в SDK 2.3
при регистриране на инструмент

## Страницата за инструментите от 2026-07-28 гласи `x-mcp-header` „ТРЯБВА да се прилага само към

параметри с примитивни типове `x-mcp-header` integer, string, boolean
“. Параметри с (тип number не са разрешени“)Дефиниции на инструментите
От версия 2.3.0 SDK проверява това при регистрирането на инструмента, а не когато клиентът
([го извика. В](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)).
бележките към версия 2.3.0
се казва
[, а също така](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)
се отваря `@mcp.tool()`, `add_tool`заявка за изтегляне `Tool.from_function` #3620
`InvalidSignature` (. В инсталирания SDK изключението се намира на #3620)L109, а правилата са в
`mcp/server/mcpserver/tools/base.py` L191-232.
`mcp/shared/inbound.py` го доказва: параметърът

```python
from typing import Annotated

from pydantic import Field

@server.tool()  # raises InvalidSignature: ... invalid x-mcp-header annotation ...
def by_number(region: Annotated[float, Field(json_schema_extra={"x-mcp-header": "Region"})]) -> str:
    return str(region)
```

`test_x_mcp_header_is_validated_at_registration` предизвиква грешка при декоратора, а същата анотация върху параметър от тип `float`
се регистрира. Ако сървър във версия 1.x е имал анотация за заглавка върху параметър от тип `str`
, list или enum, сега импортирането завършва с грешка. За незадължителна заглавка бележките към версията посочват `float`,
`str | None`Други преименувания, с които ще се сблъскате
Според
`Annotated[str | None, WithJsonSchema({"type": "string", "x-mcp-header": "Region"})] = None`.

## ръководството за миграция

вече е [Преименуван на McpError](https://py.sdk.modelcontextprotocol.io/migration/):

- `McpError` е премахнат. Използвайте `MCPError`
  ([или подайте](https://py.sdk.modelcontextprotocol.io/migration/#mcperror-renamed-to-mcperror)).
- `streamablehttp_client` низ с URL адрес на `streamable_http_client`(премахнат)
  и `Client`
  ([streamablehttp_client са заменени с](https://py.sdk.modelcontextprotocol.io/migration/#streamablehttp_client-removed)).
- `httpx` смяната към httpx2 `httpx-sse` Ако работният ви процес със stdio разчита на sampling, elicitation или `httpx2`
  ([roots, ръководството указва да подадете](https://py.sdk.modelcontextprotocol.io/migration/#httpx-and-httpx-sse-replaced-by-httpx2)).
- . При връзка от 2026-07-28
  не ги допуска и връща `mode="legacy"`Изпълнете общия транскрипт
  Урокът `NoBackChannelError`.

## за stateless core

съдържа един [транскрипт по мрежата](../../17-stateless-core/README.md) който сървърът на всеки
[език трябва да възпроизведе. От](../../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) Очаквайте
и
`03-GettingStarted\17-stateless-core\solution\python`:

```powershell
python -m pip install -r requirements.txt
python -W error ..\..\test_transcript.py -- python -W error server.py
```

. Този резултат беше получен за тази карта. `Ran 1 test` След това изпълнете набора от тестове на това лабораторно упражнение от `OK`вижте неговия

README
`03-GettingStarted\20-migrate-legacy-peer\solution\python` (Очаквайте
[и](../solution/python/README.md)):

```powershell
python -W error -m unittest -v test_migration
```

Върнете се към `Ran 20 tests` общия преглед на урока. `OK`.

Върнете се към [общия преглед на урока.](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от отговорност**:
Този документ е преведен с помощта на AI преводачески услуга [Co-op Translator](https://github.com/Azure/co-op-translator). Въпреки че се стремим към точност, моля имайте предвид, че автоматизираните преводи могат да съдържат грешки или неточности. Оригиналният документ на неговия роден език трябва да се счита за авторитетен източник. За критична информация се препоръчва професионален човешки превод. Ние не носим отговорност за каквито и да е недоразумения или неправилни тълкувания, произтичащи от използването на този превод.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->