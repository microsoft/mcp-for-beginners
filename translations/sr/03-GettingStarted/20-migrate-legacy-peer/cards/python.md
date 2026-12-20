# Картица за миграцију Python-а

> Ова лекција је усклађена са [MCP спецификацијом 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Користите ову картицу да пребаците Python MCP сервер и клијент са SDK-а 1.x
(од 2025-11-25. и раније) на MCP Python SDK 2.3.0 (2026-07-28). Python је
покретљива путања у лабораторијској вежби. Сваки исечак и траг овде су покренути са `mcp==2.3.0`
на Python-у 3.13. Званични водич је
[Миграција на v2](https://py.sdk.modelcontextprotocol.io/migration/).

## Сервер: `FastMCP` постаје `MCPServer`

У водичу је
[FastMCP преименован у MCPServer](https://py.sdk.modelcontextprotocol.io/migration/#fastmcp-renamed-to-mcpserver)
одељак описује преименовање. Пакет `mcp.server.fastmcp` више не постоји у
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

Унутар алатке, `ctx.fastmcp` сада је `ctx.mcp_server`. Иначе, ваше `@server.tool()`
функције се не мењају. Када се користи stdio, `server.run()` одговара
`server/discover` и за сваки захтев `_meta` за 2026-07-28, а и даље прихвата
руковање `initialize` од старијег клијента. Зато један процес може да
произведе и претходне и нове трагове приказане у наставку.

## Клијент: експлицитно слојевито организовање постаје `Client(target)`

У верзији 1.x, сами сте правили три слоја: транспорт, сесију и
`initialize` руковање. Та слојевита организација и даље функционише у верзији 2.3.0 и и даље користи протокол
од 2025-11-25. Тако лабораторијска вежба бележи претходни траг (`capture_before` у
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

У верзији 2.3.0, `Client` управља сва три слоја и бира протокол помоћу `mode`
([Клијент подразумевано користи режим mode='auto'](https://py.sdk.modelcontextprotocol.io/migration/#client-defaults-to-modeauto)):

```python
# After: one object, and you choose how it negotiates
from mcp import Client, StdioServerParameters

params = StdioServerParameters(command="python", args=["modern_peer.py"])
async with Client(params) as client:  # mode="auto"
    result = await client.call_tool("get_forecast", {"city": "Seattle"})
    print(client.protocol_version, result.structured_content)
```

| `mode` | Шта се прво шаље преко мреже | У комуникацији са `modern_peer.py` |
| --- | --- | --- |
| `"auto"` (подразумевано) | `server/discover`. Ако добије стари одговор, враћа се на `initialize`. | `2026-07-28` |
| `"2026-07-28"` | Ништа. Клијент прихвата верзију без пробне провере. | `2026-07-28` |
| `"legacy"` | `initialize`, бајт по бајт као у верзији 1.x. | `2025-11-25` |

У трећој колони је исписани `client.protocol_version` добијен покретањем
исечка у сваком режиму. Поље `mode` и његов docstring налазе се у
`mcp/client/client.py` L335-342, а гране у `Client.__aenter__` (L452-475) проверавају га
на следећи начин: `"legacy"` позива `initialize`, `"auto"` позива `negotiate_auto`, а
за фиксну верзију позива `adopt` без пробне провере (L467).

### Два подразумевана понашања која треба да знате пре него што се ослоните на њих

- **`mode="auto"` враћа се на претходно понашање при готово свакој грешци.** `negotiate_auto`
  (`mcp/client/_probe.py` L52-114) позива `initialize()` за сваку JSON-RPC
  грешку, осим -32022 када нема заједничке верзије (L71-81). Преко HTTP-а,
  транспорт претвара обичан 401 у JSON-RPC грешку, тако да недостајући токен
  доводи до преласка на старији протокол. Тест
  `test_sdk_auto_mode_downgrades_on_a_bare_401` то бележи. Лабораторијска вежба има строжи услов:
  `negotiate()` грешка у дозволама или HTTP 401/403 никада не бира
  период протокола.
- **Фиксна верзија `mode` не шаље пробну проверу.** Када се повезујете са старим сервером који не проверава
  за `initialize`, први захтев је ваш стварни `tools/call`, а стари
  сервер га обрађује. SDK одбацује одговор након тога, јер резултат нема
  поље `resultType`. Тест
  `test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` показује
  да је позив обрађен пре него што је клијент то приметио. Ако су важни споредни ефекти, прво обавите пробну проверу
  помоћу `negotiate()` у овој лабораторијској вежби или користите `mode="auto"` сопствену обраду аутентификације
  .

Временско ограничење пробне провере у `mode="auto"` износи `DISCOVER_TIMEOUT_SECONDS = 10.0`
(`mcp/client/session.py` L68). То није `Client` аргумент, па лабораторијска вежба
`negotiate()` уместо тога користи `probe_timeout` ову вредност, а тестови прослеђују 0,5 секунди.

## Забележени траг

Ево истог `get_forecast` позива према истом `modern_peer.py`, из
сачуваних трагова. Редови су скраћени помоћу `…`.

**Пре** (`traces/before-2025-11-25.jsonl`): руковање, па затим голи захтеви.

```json
{"seq": 1, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {"protocolVersion": "2025-11-25", "capabilities": {}, "clientInfo": {"name": "migration-lab", "version": "1.0.0"}}}}
{"seq": 2, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 1, "result": {"capabilities": {…}, "protocolVersion": "2025-11-25", "serverInfo": {"name": "modern-weather", "version": "2.0.0"}}}}
{"seq": 3, "dir": "client->server", "message": {"jsonrpc": "2.0", "method": "notifications/initialized"}}
{"seq": 7, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "get_forecast", "arguments": {"city": "Seattle"}}}}
{"seq": 8, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 3, "result": {"content": […], "isError": false, "structuredContent": {"city": "Seattle", "temperature_c": 21.5, "conditions": "sunny"}}}}
```

**После** (`traces/after-2026-07-28.jsonl`): једна пробна провера, а затим сваки захтев
садржи сопствену `_meta`, а сваки резултат има `resultType`.

```json
{"seq": 2, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 1, "method": "server/discover", "params": {"_meta": {"io.modelcontextprotocol/protocolVersion": "2026-07-28", "io.modelcontextprotocol/clientInfo": {"name": "migration-lab", "version": "1.0.0"}, "io.modelcontextprotocol/clientCapabilities": {}}}}}
{"seq": 3, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 1, "result": {"cacheScope": "private", "capabilities": {…}, "resultType": "complete", "supportedVersions": ["2026-07-28"], "ttlMs": 0, "_meta": {"io.modelcontextprotocol/serverInfo": {"name": "modern-weather", "version": "2.0.0"}}}}}
{"seq": 7, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "get_forecast", "arguments": {"city": "Seattle"}, "_meta": {"io.modelcontextprotocol/protocolVersion": "2026-07-28", …}}}}
{"seq": 8, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 3, "result": {"content": […], "isError": false, "resultType": "complete", "structuredContent": {"city": "Seattle", "temperature_c": 21.5, "conditions": "sunny"}, "_meta": {…}}}}
```

Преименовани увози не откривају ништа од овога. Траг открива: нема `initialize`, нема
`notifications/initialized`и верзија се наводи у сваком захтеву. `prove_revision()`
у `probe_client.py` чита траг и враћа `legacy 2025-11-25` за
прву датотеку, а `modern 2026-07-28` за другу.
`test_committed_traces_prove_old_and_new` то проверава, а
`test_fresh_captures_match_the_committed_traces` не успева ако се ново снимање
разликује од сачуваних датотека.

## Провере у SDK-у 2.3 `x-mcp-header` при регистровању алатке

На страници за алатке за 2026-07-28 пише `x-mcp-header` „СМЕЈУ да се примењују само на
параметре примитивних типова (целобројни тип, ниска, логичка вредност). Параметри типа
број нису дозвољени“
([Дефиниције алатки](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)).
Од верзије 2.3.0, SDK то проверава приликом регистровања алатке, а не када је клијент
позове. У
[напоменама о издању 2.3.0](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)
пише `@mcp.tool()`, `add_tool`, а `Tool.from_function` изазива грешку
`InvalidSignature` (PR-а #3620). У инсталираном SDK-у, грешка се изазива у
`mcp/server/mcpserver/tools/base.py` L109, а правила су у
`mcp/shared/inbound.py` L191-232.

```python
from typing import Annotated

from pydantic import Field

@server.tool()  # raises InvalidSignature: ... invalid x-mcp-header annotation ...
def by_number(region: Annotated[float, Field(json_schema_extra={"x-mcp-header": "Region"})]) -> str:
    return str(region)
```

`test_x_mcp_header_is_validated_at_registration` то доказује: `float`
параметар изазива грешку при декоратору, а иста анотација на `str`
параметру се региструје. Ако је сервер 1.x имао анотацију заглавља на параметру `float`,
`str | None`типа листе или enum-а, сада долази до грешке приликом увоза. За
опционално заглавље, напомене о издању наводе
`Annotated[str | None, WithJsonSchema({"type": "string", "x-mcp-header": "Region"})] = None`.

## Остала преименовања на која ћете наићи

Према [водичу за миграцију](https://py.sdk.modelcontextprotocol.io/migration/):

- `McpError` сада је `MCPError`
  ([McpError преименован](https://py.sdk.modelcontextprotocol.io/migration/#mcperror-renamed-to-mcperror)).
- `streamablehttp_client` је уклоњен. Користите `streamable_http_client`или проследите
  ниску URL-а функцији `Client`
  ([streamablehttp_client је уклоњен](https://py.sdk.modelcontextprotocol.io/migration/#streamablehttp_client-removed)).
- `httpx` и `httpx-sse` замењују их `httpx2`
  ([httpx2](https://py.sdk.modelcontextprotocol.io/migration/#httpx-and-httpx-sse-replaced-by-httpx2)).
- Ако се ваш stdio поступак ослања на семплирање, елаборацију или
  корене које иницира сервер, водич каже да проследите `mode="legacy"`. Веза од 2026-07-28
  одбија их са грешком `NoBackChannelError`.

## Покрените заједнички транскрипт

У [лекцији о бездржавном језгру](../../17-stateless-core/README.md) постоји један
[транскрипт комуникације](../../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) који сервер сваког
језика мора поново да изведе. Почните од
`03-GettingStarted\17-stateless-core\solution\python`:

```powershell
python -m pip install -r requirements.txt
python -W error ..\..\test_transcript.py -- python -W error server.py
```

Очекујте `Ran 1 test` и `OK`. Тај резултат је забележен за ову картицу.

Затим покрените скуп тестова ове лабораторијске вежбе из
`03-GettingStarted\20-migrate-legacy-peer\solution\python` (погледајте њен
[README](../solution/python/README.md)):

```powershell
python -W error -m unittest -v test_migration
```

Очекујте `Ran 20 tests` и `OK`.

Вратите се на [преглед лекције](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Изјава о одрицању одговорности**:
Овај документ је преведен коришћењем услуге за аутоматски превод [Co-op Translator](https://github.com/Azure/co-op-translator). Иако тежимо тачности, имајте у виду да аутоматски преводи могу садржати грешке или нетачности. Оригинални документ на његовом изворном језику треба сматрати ауторитативним извором. За критичне информације препоручује се професионални људски превод. Нисмо одговорни за било каква неспоразума или погрешна тумачења која произилазе из коришћења овог превода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->