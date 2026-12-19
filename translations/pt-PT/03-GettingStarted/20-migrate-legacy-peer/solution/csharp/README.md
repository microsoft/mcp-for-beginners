# Migrar um peer de novembro com o C# SDK

> Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Execute os mesmos peers MCP antigos e novos, congelados, que a
[solução Python](../python/README.md) com o SDK oficial de C,# SDK,
`ModelContextProtocol` e prove, a partir dos dados transmitidos, que revisão foi executada. Leia
a [visão geral da lição](../../README.md) e o [C# cartão](../../cards/csharp.md)
primeiro.

O autoteste responde às mesmas perguntas para C# que os testes de Python respondem
para Python:

- O cliente chega a 2026-07-28 sem uma `initialize` negociação inicial?
- Recua para 2025-11-25 apenas quando o permite?
- Uma descida de versão silenciosa falha de forma explícita?
- «não suportado» e «falhou» são mantidos separados?

## Pré-requisitos

- **.NET SDK 10.0.404.** O projeto tem como destino `net10.0`.
- **Python 3.10 ou posterior** no seu `PATH` PATH `python`. A CI usa 3.13.17. Os
  peers usam apenas a biblioteca padrão do Python, por isso não há nada para instalar
  a variável de ambiente `PYTHON` por exemplo
  A única dependência NuGet é `$env:PYTHON = "py"`.

A única dependência NuGet é `ModelContextProtocol` 2.4.1. Depois `dotnet restore`,
o autoteste não precisa de rede: cada peer é executado na sua máquina, e o peer HTTP
fica à escuta em `127.0.0.1`.

## O que existe nesta pasta

| Ficheiro | Função |
| --- | --- |
| `MigrationLab.csproj` | Aplicação de consola. Trata os avisos como erros. |
| `Program.cs` | Ponto de entrada. Executa o autoteste. `--trace-dir <folder>` também escreve um registo JSON Lines por cenário. |
| `SelfTest.cs` | As sete verificações. Apresenta `PASS` ou `FAIL` para cada uma e termina com o código 1 se alguma verificação falhar. |
| `LabPolicy.cs` | As regras do laboratório sobre o SDK: `ProveRevision`, o `RequireModern` controlo do registo, `RefusePermissionDowngrade`, `ConnectAsync`, `TryToolAsync`, `TryResourcesAsync`e um pequeno `outputSchema` verificador. |
| `Wire.cs` | Os gravadores e os iniciadores dos peers. |

Os peers não são copiados. O autoteste inicia os peers congelados em
[`../python`](../python/README.md) com `python`, por isso todas as linguagens comunicam através dos
mesmos bytes:

| Peer | Utilizado como |
| --- | --- |
| `auth_error_peer.py` | O peer moderno: um servidor estrito 2026-07-28. Com `WEATHER_TOKEN=let-me-in`, `get_forecast` funciona. Sem ele, a chamada falha com `-32010`. `--guard-discover` também recusa a sondagem. |
| `legacy_peer.py` | Um servidor 2025-11-25 congelado. `--discover-error` determina como responde `server/discover`. |
| `broken_peer.py` | Um peer inativo que nunca responde (`--mode silent`) ou escreve dados que não são JSON (`--mode garbage`). |
| `http_peer.py` | Um servidor Streamable HTTP 2025-11-25 congelado que responde `server/discover` com 400, 401 ou 403. |

## Executar

A partir da raiz do repositório:

```powershell
cd 03-GettingStarted\20-migrate-legacy-peer\solution\csharp
dotnet restore
dotnet build --no-restore
dotnet run --no-build
```

Resultado esperado. A primeira linha apresenta o caminho completo na sua máquina, e os
tempos variam:

```text
Peers: ...\03-GettingStarted\20-migrate-legacy-peer\solution\python (Python: python)
PASS 1 modern peer, no initialize: modern 2026-07-28; sent server/discover, tools/list, tools/call; structuredContent matches outputSchema
PASS 2 old peer falls back: method-not-found (-32601), invalid-params (-32602), implementation-defined (-32000) -> 2025-11-25, call works, trace guard flags it; empty-result fails loudly (JsonException, no initialize)
PASS 3 pinned client refuses downgrade: McpException before initialize; sent server/discover; proof unproven
PASS 4 silent and dead peers are bounded: silent discover -> cancelled, 2025-11-25 in 0.5s; pinned refuses in 0.5s (McpException); dead silent fails in 1.5s (TimeoutException, unproven); dead garbage fails in 1.5s (TimeoutException, unproven)
PASS 5 auth never selects an era: HTTP 401 -> HttpRequestException, no initialize; HTTP 403 -> HttpRequestException, no initialize; HTTP 400 -> 2025-11-25 (pinned refuses); stdio -32010 -> SDK sends initialize, peer answers -32022 (UnsupportedProtocolVersionException); lab wrapper stops it before initialize (PermissionDeniedException) but lets -32601 fall back; pinned SDK sends no initialize but reports a version mismatch, so the trace classifies -32010
PASS 6 unsupported is not failed: resources unsupported, get_alerts unsupported (no request sent); get_forecast without token failed (-32010), still 2026-07-28
PASS 7 output schema negative case: legacy_peer.py (2025-11-25): SDK accepted it, helper failed it; auth_error_peer.py (2026-07-28): SDK accepted it, helper failed it -> $.temperature_c: expected number; 'conditions' is missing
PASS Migration lab self-test: 7 checks in 9.6s, protocol 2026-07-28, ModelContextProtocol 2.4.1.
```

A execução demora cerca de 10 segundos, sobretudo a iniciar processos Python. Todos os tempos de espera
são limitados: os peers silenciosos têm um tempo-limite de sondagem de 0,5 segundos, os peers inativos falham
em menos de 6 segundos e cada cenário tem um prazo de 30 segundos.

Para guardar os registos de comunicação, indique uma pasta:

```powershell
dotnet run --no-build -- --trace-dir traces
```

Cada ficheiro contém um objeto JSON por mensagem, com `seq`, `dir`
(`client->server` ou `server->client`), o estado HTTP nos cenários HTTP,
e o JSON-RPC `message`. Os registos C# não são incluídos no repositório, porque cada execução
verifica os mesmos factos. Elimine a pasta quando terminar.

## Como são registados os dados transmitidos

O SDK não regista os dados transmitidos por si, por isso o laboratório regista-os abaixo do cliente:

- **stdio.** `RecordingClientTransport` envolve `StdioClientTransport`. Regista
  cada `JsonRpcMessage` que o cliente envia e cada mensagem que o SDK
  recebe.
- **HTTP.** `RecordingHandler`, um `DelegatingHandler` que utiliza, regista cada corpo de pedido e o estado `HttpClient` e o corpo da resposta.
  `HttpClientTransport` e o corpo da resposta.
  decide então a era apenas com base nessas mensagens. Um

`ProveRevision` bem-sucedido
`initialize` prova que é legado. Um `server/discover`bem-sucedido, seguido apenas de
pedidos que incluem `io.modelcontextprotocol/protocolVersion` em `_meta`,
prova que é moderno. Qualquer outro resultado não fica comprovado.

O registo moderno, abreviado. Não é enviado nenhum `initialize` e cada pedido
inclui a versão:

```text
client->server {"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":1}
server->client {"result":{"resultType":"complete","supportedVersions":["2026-07-28"],"capabilities":{"tools":{}},...},"id":1}
client->server {"method":"tools/list","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":2}
client->server {"method":"tools/call","params":{"name":"get_forecast",...,"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":3}
server->client {"result":{"resultType":"complete",...,"structuredContent":{"city":"Seattle","temperature_c":21.5,"conditions":"sunny"},"isError":false},"id":3}
```

O registo de fallback perante `legacy_peer.py --discover-error method-not-found`:

```text
client->server {"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":1}
server->client {"error":{"code":-32601,"message":"Method not found"},"id":1}
client->server {"method":"initialize","params":{"protocolVersion":"2025-11-25","capabilities":{},"clientInfo":{...}},"id":2}
server->client {"result":{"protocolVersion":"2025-11-25","capabilities":{"tools":{}},"serverInfo":{"name":"legacy-weather","version":"1.4.0"}},"id":2}
```

## O que cada verificação comprova

As regras em **negrito** citam a especificação. As linhas assinaladas como *prática* são escolhas de engenharia deste
laboratório, não requisitos da especificação.

| Verificação | O que comprova | Regra |
| --- | --- | --- |
| 1. Peer moderno, sem `initialize` | Com `ProtocolVersion` deixado `null`, o cliente negoceia 2026-07-28 com `auth_error_peer.py`. Os dados transmitidos são exatamente `server/discover`, `tools/list`, `tools/call`. Cada pedido inclui a versão em `_meta`. `structuredContent` corresponde ao `outputSchema`e `RequireModern` é aceite. | Um cliente que suporte ambas as eras **DEVE** sondar com `server/discover` antes de qualquer outro pedido ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| 2. O peer antigo recua | `-32601`, `-32602`, e `-32000` na sondagem, ambos levam a `initialize`. `NegotiatedProtocolVersion` continua a funcionar, `2025-11-25`, `get_forecast` indica que é legado e `ProveRevision` lança `RequireModern` . Um resultado de descoberta vazio lança `SilentDowngradeException`e não envia nenhum `{}` O fallback `JsonException` NÃO DEVE `initialize`. | depender de um código de erro específico **stdio** 3. O cliente fixado recusa a descida de versão ([Com](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| , o cliente lança | «não suporta a versão de protocolo pedida '2026-07-28'» `ProtocolVersion = "2026-07-28"`após a sondagem e antes de `McpException` (. Os dados transmitidos contêm apenas) , e a prova não fica comprovada. `initialize`Um cliente apenas moderno `server/discover`DEVE | sondar primeiro para falhar de forma determinística e «apresentar ao utilizador um erro que permita agir» **versionamento** 4. Os peers silenciosos e inativos têm limites de tempo ([Um peer que ignora a sondagem obtém](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). |
| após a | de 0,5 segundos, depois `notifications/cancelled` e termina em 2025-11-25. Com a versão fixada, o mesmo peer falha com `DiscoverProbeTimeout`. Um peer inativo, silencioso ou que escreva dados inválidos, falha com `initialize`em menos de 6 segundos, e o respetivo registo não fica comprovado. `McpException`Os servidores antigos respondem com «erros definidos pela implementação, `TimeoutException` normalmente | ou (ou não respondem» `-32601` stdio `-32602`) . O limite de 6 segundos é ([prática](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility))5. A autenticação nunca seleciona uma era *Por HTTP, os estados 401 e 403 na sondagem lançam*. |
| , e só | é enviado. Um 400 vazio recua para 2025-11-25, e um cliente com versão fixada recusa-o. Por stdio, o SDK responde a uma `HttpRequestException`sondagem enviando `server/discover` bloqueia isso `-32010` antes de chegar à rede, e ainda permite que um peer `initialize`. `LabPolicy.ConnectAsync` recue. `initialize` Um cliente que suporte ambas as eras `-32601` PODE | tentar primeiro um pedido moderno e, em caso de **deve** inspecionar o corpo `400 Bad Request` Streamable HTTP **. Os estados 401 e 403 resultam de** autorização ([, não de versionamento. Recusar o fallback após](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility))é [prática](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)o afastamento deliberado do laboratório em relação ao texto literal da especificação. `-32010` 6. Não suportado não significa falha *Perante o peer antigo,*: não é suportado porque |
| é | , e não é enviado nenhum `resources` não é suportado porque `ServerCapabilities.Resources` não o inclui, e não é enviado nenhum `null`Uma `resources/list` chamada sem o token falha com `get_alerts` , e o cliente permanece em 2026-07-28 sem nenhum `tools/list` Prática `tools/call` «Não suportado» significa escolher outro caminho. «Falhou» significa investigar. `get_forecast` 7. Caso negativo do esquema de saída `-32010`Com `initialize`. | *, ambos os peers devolvem.* e nenhum |
| devolve esse resultado sem erro em ambas as eras. | verifica-o em relação ao `--bad-output`e apresenta `"temperature_c": "warm"` Os servidores `conditions`. `CallToolAsync` DEVEM `TryToolAsync` devolver resultados estruturados que estejam em conformidade com o esquema de saída, e os clientes `outputSchema` DEVEM `failed`. | validá-los **tools** Cada verificação falha pela razão certa. Quando a verificação de permissões em **e a verificação do esquema foram desativadas, as verificações 5 e 7** falharam e a execução terminou com o código 1: ([O que faz o SDK 2.4.1](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)). |

Estes comportamentos resultam das execuções acima e de
`RefusePermissionDowngrade` na versão v2.4.1
O autoteste confirma cada um deles, por isso uma alteração do SDK que os modifique faz com que a

```text
FAIL 5 auth never selects an era: InvalidOperationException: 401: not classified as permission
FAIL 7 output schema negative case: InvalidOperationException: legacy_peer.py: Outcome { Status = ok, ... }
FAIL Migration lab self-test: 5 auth never selects an era, 7 output schema negative case
```

## execução falhe.

Qualquer erro JSON-RPC na sondagem ativa o fallback
[`McpClientImpl.cs` exceto](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs).
e
L380-L392

- **Isso inclui,** . O SDK não trata um erro de permissão como especial, `-32020`, `-32021`,
  razão pela qual o laboratório envolve `-32022`
  ([Os estados HTTP 400 e 404 ativam o fallback. Outros estados não](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L380-L392)).
  L393-L408 `-32010`Um 401 ou 403 é apresentado como
  , por isso, por HTTP, o SDK `ConnectAsync`.
- **já se recusa a interpretar um erro de permissão como uma era.**
  ([O tempo-limite da sondagem ativa o fallback](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L393-L408)).
  L409-L414 `HttpRequestException`O cliente também envia
  para a sondagem.
- **Um cliente com versão fixada continua a sondar**
  ([e depois lança](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L409-L414)).
  antes de `notifications/cancelled` L437-L449
- **A mensagem diz que o servidor «parece exigir o handshake de inicialização»,,** mesmo quando a sondagem foi recusada com `McpException` . Consulte o registo para encontrar a
  `initialize`
  ([causa real.](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L437-L449)).
  Um resultado de descoberta vazio não é um sinal de fallback
  lança `-32010`porque faltam os membros obrigatórios. A
  tabela stdio da lição trata «um resultado que não é um
- **» como.** `{}` legado, e o laboratório Python ativa o fallback. O
  `JsonException` cliente C `DiscoverResult` falha de forma explícita.
  Falha de forma explícita. `DiscoverResult`«» como
  legado, e o laboratório Python ativa o fallback. O cliente C# falha de forma explícita.
- **O cliente não valida `structuredContent`.** `CallToolAsync`
  devolve conteúdo que viola o `outputSchema` sem erro. Valide-o
  por si, tal como `TryToolAsync` faz.
- **O leitor de stdio descarta linhas que não são JSON**
  ([`StreamClientSessionTransport.cs` L166](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/StreamClientSessionTransport.cs#L166)).
  Um par que escreve dados sem sentido parece igual a um que permanece silencioso, e o gravador
  não consegue ver essas linhas porque está acima do analisador.

`SchemaCheck` em `LabPolicy.cs` abrange apenas as palavras-chave usadas pelos esquemas do laboratório:
`type`, `enum`, `required`, `properties`, `items`, e o `false` esquema. Em
produção, utilize um validador completo de JSON Schema 2020-12.

## NÃO VERIFICADO

Estes casos não são exercitados, pelo que este README não faz qualquer afirmação sobre eles para além de
do que indica o código-fonte do SDK:

- **`-32022` com uma versão mútua, ou sem uma versão mútua.** Os pares fixos
  suportam apenas uma versão moderna, pelo que não conseguem acionar o
  caminho de repetição
  ([L335-L365](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L335-L365)).
- **`-32020` e `-32021` na sonda.** Nenhum par fixo os envia. O
  código-fonte volta a lançar ambos sem uma alternativa
  ([L366-L379](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L366-L379)).
- **HTTP 404, 405, 5xx, redirecionamentos e tempos limite de HTTP.** `http_peer.py` apenas
  responde com 400, 401 e 403.
- **Linux e macOS.** O autoteste só passou no Windows. A CI executa-o em
  `ubuntu-24.04`, o que ainda não foi observado neste projeto.
- **Arranques a frio.** Os pares que respondem recebem um prazo de 10 segundos
  `DiscoverProbeTimeout`, como sugere o [C# cartão](../../cards/csharp.md) sugere.
  O autoteste ainda não foi medido num agente de compilação sob carga.
- **OAuth e `subscriptions/listen`.** O laboratório não abrange nenhum dos dois.

Regressar à [visão geral da lição](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->