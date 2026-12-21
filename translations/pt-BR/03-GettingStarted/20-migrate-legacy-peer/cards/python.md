# Cartão de migração do Python

> Esta lição tem como alvo [Especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Use este cartão para migrar um servidor e um cliente MCP em Python do SDK 1.x
(e anteriores a 2025-11-25) para o MCP Python SDK 2.3.0 (2026-07-28). O Python é a
trilha executável do laboratório. Cada snippet e rastreamento aqui foi executado com `mcp==2.3.0`
no Python 3.13. O guia oficial é
[Migrando para v2](https://py.sdk.modelcontextprotocol.io/migration/).

## Servidor: `FastMCP` torna-se `MCPServer`

O
[FastMCP renomeado para MCPServer](https://py.sdk.modelcontextprotocol.io/migration/#fastmcp-renamed-to-mcpserver)
seção apresenta a renomeação. O `mcp.server.fastmcp` pacote não existe mais na versão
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

Dentro de uma ferramenta, `ctx.fastmcp` agora é `ctx.mcp_server`. Suas `@server.tool()`
funções não mudam de outra forma. Em stdio, `server.run()` responde
`server/discover` e por solicitação `_meta` para 2026-07-28, e ainda aceita
um `initialize` handshake de um cliente mais antigo. É por isso que um processo pode
produzir os rastreamentos antes e depois abaixo.

## Cliente: as camadas explícitas dão lugar a `Client(target)`

No 1.x, você mesmo criava três camadas: um transporte, uma sessão e um
`initialize` handshake. Essa estrutura ainda funciona no 2.3.0 e ainda fala
2025-11-25. É assim que o laboratório captura o rastreamento anterior (`capture_before` em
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

No 2.3.0, `Client` gerencia as três camadas e escolhe o protocolo com `mode`
([O cliente usa mode='auto' por padrão](https://py.sdk.modelcontextprotocol.io/migration/#client-defaults-to-modeauto)):

```python
# After: one object, and you choose how it negotiates
from mcp import Client, StdioServerParameters

params = StdioServerParameters(command="python", args=["modern_peer.py"])
async with Client(params) as client:  # mode="auto"
    result = await client.call_tool("get_forecast", {"city": "Seattle"})
    print(client.protocol_version, result.structured_content)
```

| `mode` | O que vai primeiro pela conexão | Com `modern_peer.py` |
| --- | --- | --- |
| `"auto"` (padrão) | `server/discover`. Para uma resposta legada, recua para `initialize`. | `2026-07-28` |
| `"2026-07-28"` | Nada. O cliente adota a versão sem sondagem. | `2026-07-28` |
| `"legacy"` | `initialize`, byte a byte como no 1.x. | `2025-11-25` |

A terceira coluna é o valor impresso `client.protocol_version` ao executar o
snippet com cada modo. O `mode` campo e sua docstring estão em
`mcp/client/client.py` L335-342, e `Client.__aenter__` (L452-475) ramificações
com base nele: `"legacy"` chama `initialize`, `"auto"` chama `negotiate_auto`, e um
fixado chama `adopt` sem sondagem (L467).

### Dois padrões que você deve conhecer antes de confiar neles

- **`mode="auto"` recua diante de quase qualquer erro.** `negotiate_auto`
  (`mcp/client/_probe.py` L52-114) chama `initialize()` para cada erro JSON-RPC
  erro, exceto um -32022 sem uma versão mutuamente compatível (L71-81). Em HTTP, o
  transporte transforma um 401 simples em um erro JSON-RPC, então a ausência de um token
  rebaixa a conexão. O teste
  `test_sdk_auto_mode_downgrades_on_a_bare_401` registra isso. O
  `negotiate()` é mais estrito: um erro de permissão ou HTTP 401/403 nunca seleciona
  uma versão.
- **Um valor `mode` fixado não envia sondagem.** Com um servidor antigo que não verifica
  se há `initialize`, a primeira solicitação é a sua solicitação real `tools/call`, e o servidor antigo
  a executa. O SDK rejeita a resposta depois, porque o resultado não tem
  nenhum `resultType`. O teste
  `test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` mostra
  que a chamada foi executada antes de o cliente perceber. Se efeitos colaterais forem importantes, faça uma sondagem antes
  com `negotiate()` neste laboratório, ou use `mode="auto"` com seu próprio tratamento de autenticação
  .

O tempo limite da sondagem em `mode="auto"` é `DISCOVER_TIMEOUT_SECONDS = 10.0`
(`mcp/client/session.py` L68). Não é um `Client` argumento, então o
`negotiate()` usa `probe_timeout` em vez disso, e os testes passam em 0,5 segundo.

## O rastreamento capturado

Aqui está a mesma `get_forecast` chamada contra o mesmo `modern_peer.py`, a partir de
os rastreamentos confirmados. As linhas são truncadas com `…`.

**Antes** (`traces/before-2025-11-25.jsonl`): um handshake, depois solicitações simples.

```json
{"seq": 1, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {"protocolVersion": "2025-11-25", "capabilities": {}, "clientInfo": {"name": "migration-lab", "version": "1.0.0"}}}}
{"seq": 2, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 1, "result": {"capabilities": {…}, "protocolVersion": "2025-11-25", "serverInfo": {"name": "modern-weather", "version": "2.0.0"}}}}
{"seq": 3, "dir": "client->server", "message": {"jsonrpc": "2.0", "method": "notifications/initialized"}}
{"seq": 7, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "get_forecast", "arguments": {"city": "Seattle"}}}}
{"seq": 8, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 3, "result": {"content": […], "isError": false, "structuredContent": {"city": "Seattle", "temperature_c": 21.5, "conditions": "sunny"}}}}
```

**Depois** (`traces/after-2026-07-28.jsonl`): uma sondagem, depois cada solicitação
carrega seu próprio `_meta`, e cada resultado tem um `resultType`.

```json
{"seq": 2, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 1, "method": "server/discover", "params": {"_meta": {"io.modelcontextprotocol/protocolVersion": "2026-07-28", "io.modelcontextprotocol/clientInfo": {"name": "migration-lab", "version": "1.0.0"}, "io.modelcontextprotocol/clientCapabilities": {}}}}}
{"seq": 3, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 1, "result": {"cacheScope": "private", "capabilities": {…}, "resultType": "complete", "supportedVersions": ["2026-07-28"], "ttlMs": 0, "_meta": {"io.modelcontextprotocol/serverInfo": {"name": "modern-weather", "version": "2.0.0"}}}}}
{"seq": 7, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "get_forecast", "arguments": {"city": "Seattle"}, "_meta": {"io.modelcontextprotocol/protocolVersion": "2026-07-28", …}}}}
{"seq": 8, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 3, "result": {"content": […], "isError": false, "resultType": "complete", "structuredContent": {"city": "Seattle", "temperature_c": 21.5, "conditions": "sunny"}, "_meta": {…}}}}
```

Importações renomeadas não mostram nada disso. O rastreamento mostra: nenhum `initialize`, nenhum
`notifications/initialized`, e uma versão em cada solicitação. `prove_revision()`
em `probe_client.py` lê um rastreamento e retorna `legacy 2025-11-25` para o
primeiro arquivo e `modern 2026-07-28` para o segundo.
`test_committed_traces_prove_old_and_new` verifica isso, e
`test_fresh_captures_match_the_committed_traces` falha se uma nova captura
diferir dos arquivos confirmados.

## Verificações do SDK 2.3 `x-mcp-header` ao registrar uma ferramenta

A página de ferramentas 2026-07-28 diz `x-mcp-header` “DEVE ser aplicado apenas a
parâmetros com tipos primitivos (integer, string, boolean). Parâmetros com
tipo number não são permitidos”
([Definições de ferramentas](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)).
A partir da versão 2.3.0, o SDK aplica isso ao registrar a ferramenta, não quando um cliente
a chama. As
[notas de versão 2.3.0](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)
dizem `@mcp.tool()`, `add_tool`, e `Tool.from_function` levantam o
`InvalidSignature` (PR #3620). No SDK instalado, o raise está em
`mcp/server/mcpserver/tools/base.py` L109, e as regras estão em
`mcp/shared/inbound.py` L191-232.

```python
from typing import Annotated

from pydantic import Field

@server.tool()  # raises InvalidSignature: ... invalid x-mcp-header annotation ...
def by_number(region: Annotated[float, Field(json_schema_extra={"x-mcp-header": "Region"})]) -> str:
    return str(region)
```

`test_x_mcp_header_is_validated_at_registration` comprova isso: o `float`
parâmetro gera um erro no decorator, e a mesma anotação em um `str`
parâmetro é registrada. Se um servidor 1.x tivesse uma anotação de cabeçalho em um parâmetro `float`,
`str | None`list, enum ou de lista, agora ocorre uma falha no momento da importação. Para um
cabeçalho opcional, as notas de versão indicam
`Annotated[str | None, WithJsonSchema({"type": "string", "x-mcp-header": "Region"})] = None`.

## Outras renomeações que você encontrará

No [guia de migração](https://py.sdk.modelcontextprotocol.io/migration/):

- `McpError` agora é `MCPError`
  ([McpError renomeado](https://py.sdk.modelcontextprotocol.io/migration/#mcperror-renamed-to-mcperror)).
- `streamablehttp_client` foi removido. Use `streamable_http_client`, ou passe uma
  string de URL para `Client`
  ([streamablehttp_client removido](https://py.sdk.modelcontextprotocol.io/migration/#streamablehttp_client-removed)).
- `httpx` e `httpx-sse` são substituídos por `httpx2`
  ([substituição por httpx2](https://py.sdk.modelcontextprotocol.io/migration/#httpx-and-httpx-sse-replaced-by-httpx2)).
- Se seu fluxo de trabalho stdio depende de amostragem iniciada pelo servidor, elicitação ou
  roots, o guia diz para passar `mode="legacy"`. Uma conexão de 2026-07-28
  as recusa com `NoBackChannelError`.

## Executar a transcrição compartilhada

A [lição do núcleo sem estado](../../17-stateless-core/README.md) tem uma
[transcrição do protocolo](../../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) que todo
servidor de linguagem deve reproduzir. A partir de
`03-GettingStarted\17-stateless-core\solution\python`:

```powershell
python -m pip install -r requirements.txt
python -W error ..\..\test_transcript.py -- python -W error server.py
```

Espere `Ran 1 test` e `OK`. Esse resultado foi observado para este cartão.

Em seguida, execute o conjunto de testes deste laboratório a partir de
`03-GettingStarted\20-migrate-legacy-peer\solution\python` (consulte seu
[README](../solution/python/README.md)):

```powershell
python -W error -m unittest -v test_migration
```

Espere `Ran 20 tests` e `OK`.

Volte para a [visão geral da lição](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->