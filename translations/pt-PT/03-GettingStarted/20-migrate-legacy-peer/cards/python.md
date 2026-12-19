# Ficha de migração para Python

> Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Utilize esta ficha para migrar um servidor e cliente MCP em Python do SDK 1.x
(2025-11-25 e anteriores) para MCP Python SDK 2.3.0 (2026-07-28). Python é a
vertente executável do laboratório. Todos os excertos e rastos aqui foram executados com `mcp==2.3.0`
em Python 3.13. O guia oficial é
[Migrar para a v2](https://py.sdk.modelcontextprotocol.io/migration/).

## Servidor: `FastMCP` passa a `MCPServer`

O
[FastMCP passa a chamar-se MCPServer](https://py.sdk.modelcontextprotocol.io/migration/#fastmcp-renamed-to-mcpserver)
secção indica a alteração do nome. O `mcp.server.fastmcp` pacote já não existe na versão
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

Dentro de uma ferramenta, `ctx.fastmcp` passa agora a ser `ctx.mcp_server`. De resto, as suas `@server.tool()`
funções não mudam. Em stdio, `server.run()` responde
`server/discover` e, em cada pedido, `_meta` para 2026-07-28, e continua a aceitar
uma `initialize` negociação inicial de um cliente antigo. É por isso que um processo pode
produzir os rastos anteriores e posteriores abaixo.

## Cliente: a composição explícita em camadas passa a `Client(target)`

No 1.x, criava manualmente três camadas: um transporte, uma sessão e uma
`initialize` negociação inicial. Essa composição em camadas continua a funcionar no 2.3.0 e continua a falar
com 2025-11-25. É assim que o laboratório captura o rasto anterior (`capture_before` em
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

No 2.3.0, `Client` gere as três camadas e escolhe o protocolo com `mode`
([O cliente usa por predefinição o modo='auto'](https://py.sdk.modelcontextprotocol.io/migration/#client-defaults-to-modeauto)):

```python
# After: one object, and you choose how it negotiates
from mcp import Client, StdioServerParameters

params = StdioServerParameters(command="python", args=["modern_peer.py"])
async with Client(params) as client:  # mode="auto"
    result = await client.call_tool("get_forecast", {"city": "Seattle"})
    print(client.protocol_version, result.structured_content)
```

| `mode` | O que é enviado primeiro | Com `modern_peer.py` |
| --- | --- | --- |
| `"auto"` (predefinição) | `server/discover`. Perante uma resposta legada, recorre a `initialize`. | `2026-07-28` |
| `"2026-07-28"` | Nada. O cliente adota a versão sem sondagem. | `2026-07-28` |
| `"legacy"` | `initialize`, byte a byte, tal como no 1.x. | `2025-11-25` |

A terceira coluna é o resultado apresentado `client.protocol_version` da execução do
excerto com cada modo. O `mode` campo e a respetiva docstring encontram-se em
`mcp/client/client.py` L335-342, e `Client.__aenter__` (L452-475) ramificações
com base nele: `"legacy"` chama `initialize`, `"auto"` chama `negotiate_auto`, e a
fixação chama `adopt` sem sondagem (L467).

### Dois valores predefinidos a conhecer antes de confiar neles

- **`mode="auto"` recorre à alternativa perante quase qualquer erro.** `negotiate_auto`
  (`mcp/client/_probe.py` L52-114) chama `initialize()` para cada erro JSON-RPC
  exceto um -32022 sem versão comum (L71-81). Por HTTP, o
  transporte converte um 401 simples num erro JSON-RPC, pelo que a falta de um token
  rebaixa a ligação. O teste
  `test_sdk_auto_mode_downgrades_on_a_bare_401` regista isso. A
  `negotiate()` é mais rigorosa: um erro de permissão ou HTTP 401//403 nunca seleciona
  uma versão.
- **Uma versão fixada `mode` não envia sondagem.** Perante um servidor antigo que não verifica
  se existe `initialize`, o primeiro pedido é o seu verdadeiro `tools/call`, e o servidor antigo
  executa-o. O SDK rejeita a resposta depois, porque o resultado não tem
  um `resultType`. O teste
  `test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` demonstra que
  a chamada foi executada antes de o cliente se aperceber. Se os efeitos secundários forem importantes, faça primeiro a sondagem
  com `negotiate()` neste laboratório, ou use `mode="auto"` com o seu próprio tratamento da
  autenticação.

O tempo limite da sondagem em `mode="auto"` é `DISCOVER_TIMEOUT_SECONDS = 10.0`
(`mcp/client/session.py` L68). Não é um `Client` argumento, por isso o
`negotiate()` usa `probe_timeout` em vez disso, e os testes aguardam 0,5 segundos.

## O rasto capturado

Eis a mesma `get_forecast` chamada contra o mesmo `modern_peer.py`, a partir dos
rastos submetidos. As linhas são truncadas com `…`.

**Antes** (`traces/before-2025-11-25.jsonl`): uma negociação inicial, seguida de pedidos simples.

```json
{"seq": 1, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {"protocolVersion": "2025-11-25", "capabilities": {}, "clientInfo": {"name": "migration-lab", "version": "1.0.0"}}}}
{"seq": 2, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 1, "result": {"capabilities": {…}, "protocolVersion": "2025-11-25", "serverInfo": {"name": "modern-weather", "version": "2.0.0"}}}}
{"seq": 3, "dir": "client->server", "message": {"jsonrpc": "2.0", "method": "notifications/initialized"}}
{"seq": 7, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "get_forecast", "arguments": {"city": "Seattle"}}}}
{"seq": 8, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 3, "result": {"content": […], "isError": false, "structuredContent": {"city": "Seattle", "temperature_c": 21.5, "conditions": "sunny"}}}}
```

**Depois** (`traces/after-2026-07-28.jsonl`): uma sondagem, seguida de um pedido por cada
pedido inclui a sua própria `_meta`e cada resultado tem uma `resultType`.

```json
{"seq": 2, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 1, "method": "server/discover", "params": {"_meta": {"io.modelcontextprotocol/protocolVersion": "2026-07-28", "io.modelcontextprotocol/clientInfo": {"name": "migration-lab", "version": "1.0.0"}, "io.modelcontextprotocol/clientCapabilities": {}}}}}
{"seq": 3, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 1, "result": {"cacheScope": "private", "capabilities": {…}, "resultType": "complete", "supportedVersions": ["2026-07-28"], "ttlMs": 0, "_meta": {"io.modelcontextprotocol/serverInfo": {"name": "modern-weather", "version": "2.0.0"}}}}}
{"seq": 7, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "get_forecast", "arguments": {"city": "Seattle"}, "_meta": {"io.modelcontextprotocol/protocolVersion": "2026-07-28", …}}}}
{"seq": 8, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 3, "result": {"content": […], "isError": false, "resultType": "complete", "structuredContent": {"city": "Seattle", "temperature_c": 21.5, "conditions": "sunny"}, "_meta": {…}}}}
```

As importações renomeadas não mostram nada disto. O rasto mostra: sem `initialize`, sem
`notifications/initialized`e uma versão em cada pedido. `prove_revision()`
em `probe_client.py` lê um rasto e devolve `legacy 2025-11-25` para o
primeiro ficheiro e `modern 2026-07-28` para o segundo.
`test_committed_traces_prove_old_and_new` verifica isso e
`test_fresh_captures_match_the_committed_traces` falha se uma nova captura
diferir dos ficheiros submetidos.

## Verificações do SDK 2.3 `x-mcp-header` ao registar uma ferramenta

A página de ferramentas de 2026-07-28 diz `x-mcp-header` «SÓ DEVE ser aplicado a
parâmetros com tipos primitivos (inteiro, cadeia de caracteres, booleano). Os parâmetros do
tipo number não são permitidos»
([Definições das ferramentas](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)).
A partir da versão 2.3.0, o SDK aplica essa regra ao registar a ferramenta, não quando um cliente
a chama. As
[notas de lançamento da versão 2.3.0](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)
indicam-no `@mcp.tool()`, `add_tool`, e `Tool.from_function` abriram o
`InvalidSignature` (PR #3620). No SDK instalado, o raise encontra-se em
`mcp/server/mcpserver/tools/base.py` L109, e as regras estão em
`mcp/shared/inbound.py` L191-232.

```python
from typing import Annotated

from pydantic import Field

@server.tool()  # raises InvalidSignature: ... invalid x-mcp-header annotation ...
def by_number(region: Annotated[float, Field(json_schema_extra={"x-mcp-header": "Region"})]) -> str:
    return str(region)
```

`test_x_mcp_header_is_validated_at_registration` comprova-o: o `float`
parâmetro provoca um erro no decorator, enquanto a mesma anotação num parâmetro `str`
é aceite no registo. Se um servidor 1.x tivesse uma anotação de cabeçalho num parâmetro `float`,
`str | None`, de lista ou enum, agora falha no momento da importação. Para um cabeçalho
opcional, as notas de lançamento indicam
`Annotated[str | None, WithJsonSchema({"type": "string", "x-mcp-header": "Region"})] = None`.

## Outras renomeações com que se vai deparar

No [guia de migração](https://py.sdk.modelcontextprotocol.io/migration/):

- `McpError` passa a ser `MCPError`
  ([McpError passa a chamar-se](https://py.sdk.modelcontextprotocol.io/migration/#mcperror-renamed-to-mcperror)).
- `streamablehttp_client` foi removido. Utilize `streamable_http_client`, ou passe uma
  cadeia URL a `Client`
  ([streamablehttp_client removido](https://py.sdk.modelcontextprotocol.io/migration/#streamablehttp_client-removed)).
- `httpx` e `httpx-sse` são substituídos por `httpx2`
  ([substituição por httpx2](https://py.sdk.modelcontextprotocol.io/migration/#httpx-and-httpx-sse-replaced-by-httpx2)).
- Se o seu fluxo de trabalho stdio depender de amostragem, elicitação ou
  raízes iniciadas pelo servidor, o guia diz para passar `mode="legacy"`. Uma ligação de 2026-07-28
  recusa-as com `NoBackChannelError`.

## Executar a transcrição partilhada

A [lição do núcleo sem estado](../../17-stateless-core/README.md) tem uma
[transcrição no protocolo](../../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) que todos os servidores de
cada linguagem têm de reproduzir. A partir de
`03-GettingStarted\17-stateless-core\solution\python`:

```powershell
python -m pip install -r requirements.txt
python -W error ..\..\test_transcript.py -- python -W error server.py
```

Espere `Ran 1 test` e `OK`. Esse resultado foi observado nesta ficha.

Em seguida, execute a suite deste laboratório a partir de
`03-GettingStarted\20-migrate-legacy-peer\solution\python` (consulte o respetivo
[README](../solution/python/README.md)):

```powershell
python -W error -m unittest -v test_migration
```

Espere `Ran 20 tests` e `OK`.

Regresse à [visão geral da lição](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->