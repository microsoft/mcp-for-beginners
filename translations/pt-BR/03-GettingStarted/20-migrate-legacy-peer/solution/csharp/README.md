# Migre um peer de novembro com o C# SDK

> Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Execute os mesmos peers MCP antigos e novos congelados da
[solução em Python](../python/README.md) com o SDK oficial de C# SDK,
`ModelContextProtocol` 2.4.1, e prove pela comunicação na rede qual revisão foi executada. Leia
a [visão geral da lição](../../README.md) e o [cartão de# C](../../cards/csharp.md)
primeiro.

O autoteste responde às mesmas perguntas para C# que os testes de Python respondem
para Python:

- O cliente consegue chegar a 2026-07-28 sem um `initialize` handshake?
- Ele volta para 2025-11-25 somente quando você permite?
- Um downgrade silencioso falha de forma explícita?
- "Não suportado" e "falhou" são tratados separadamente?

## Pré-requisitos

- **.SDK do .NET 10.0.404.** O projeto tem como destino `net10.0`.
- **Python 3.10 ou posterior** no seu `PATH` como `python`. A CI usa a versão 3.13.17. Os
  peers usam apenas a biblioteca padrão do Python, então não há nada para instalar
  com pip. Para usar outro interpretador, defina a `PYTHON` variável de ambiente,
  por exemplo `$env:PYTHON = "py"`.

O único pacote NuGet é o `ModelContextProtocol` 2.4.1. Depois `dotnet restore`,
do autoteste, não é necessária conexão com a rede: cada peer é executado na sua máquina, e o peer HTTP
fica escutando em `127.0.0.1`.

## O que há nesta pasta

| Arquivo | Função |
| --- | --- |
| `MigrationLab.csproj` | Aplicativo de console. Trata avisos como erros. |
| `Program.cs` | Ponto de entrada. Executa o autoteste. `--trace-dir <folder>` também grava um rastreamento JSON Lines para cada cenário. |
| `SelfTest.cs` | As sete verificações. Exibe `PASS` ou `FAIL` para cada uma e sai com o código 1 se alguma falhar. |
| `LabPolicy.cs` | As regras do laboratório sobre o SDK: `ProveRevision`, a `RequireModern` proteção do rastreamento, `RefusePermissionDowngrade`, `ConnectAsync`, `TryToolAsync`, `TryResourcesAsync`e um pequeno `outputSchema` verificador. |
| `Wire.cs` | Os gravadores e os inicializadores dos peers. |

Os peers não são copiados. O autoteste inicia os peers congelados em
[`../python`](../python/README.md) com `python`, para que todas as linguagens se comuniquem com
os mesmos bytes:

| Peer | Usado como |
| --- | --- |
| `auth_error_peer.py` | O peer moderno: um servidor estrito de 2026-07-28. Com `WEATHER_TOKEN=let-me-in`, `get_forecast` funciona. Sem isso, a chamada falha com `-32010`. `--guard-discover` também recusa a sondagem. |
| `legacy_peer.py` | Um servidor congelado de 2025-11-25. `--discover-error` determina como ele responde `server/discover`. |
| `broken_peer.py` | Um peer inativo que nunca responde (`--mode silent`) ou grava conteúdo que não é JSON (`--mode garbage`). |
| `http_peer.py` | Um servidor congelado de Streamable HTTP de 2025-11-25 que responde `server/discover` com 400, 401 ou 403. |

## Executar

Na raiz do repositório:

```powershell
cd 03-GettingStarted\20-migrate-legacy-peer\solution\csharp
dotnet restore
dotnet build --no-restore
dotnet run --no-build
```

Saída esperada. A primeira linha mostra o caminho completo na sua máquina, e os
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

A execução leva cerca de 10 segundos, principalmente para iniciar processos Python. Cada espera
tem um limite: peers silenciosos recebem um tempo limite de sondagem de 0,5 segundo, peers inativos falham
em até 6 segundos, e cada cenário tem um prazo de 30 segundos.

Para manter os rastreamentos da comunicação, passe uma pasta:

```powershell
dotnet run --no-build -- --trace-dir traces
```

Cada arquivo contém um objeto JSON por mensagem, com `seq`, `dir`
(`client->server` ou `server->client`), o status HTTP nos cenários HTTP,
e o JSON-RPC `message`. Os rastreamentos de C# não são enviados ao repositório, porque cada execução
verifica os mesmos fatos. Exclua a pasta quando terminar.

## Como a comunicação é registrada

O SDK não registra a comunicação para você, então o laboratório a registra abaixo do cliente:

- **stdio.** `RecordingClientTransport` envolve `StdioClientTransport`. Ele
  registra cada `JsonRpcMessage` mensagem enviada pelo cliente e cada mensagem que o SDK
  lê de volta.
- **HTTP.** `RecordingHandler`, um `DelegatingHandler` no `HttpClient` que
  `HttpClientTransport` usa, registra cada corpo de solicitação e o corpo da resposta
  e o status.

`ProveRevision` e então determina a era apenas com base nessas mensagens. Uma
`initialize` bem-sucedida `server/discover`, seguida somente por
solicitações que incluem `io.modelcontextprotocol/protocolVersion` em `_meta`,
comprova que é moderno. Qualquer outra situação não é comprovada.

O rastreamento moderno, resumido. Nenhum `initialize` é enviado, e cada solicitação
inclui a versão:

```text
client->server {"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":1}
server->client {"result":{"resultType":"complete","supportedVersions":["2026-07-28"],"capabilities":{"tools":{}},...},"id":1}
client->server {"method":"tools/list","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":2}
client->server {"method":"tools/call","params":{"name":"get_forecast",...,"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":3}
server->client {"result":{"resultType":"complete",...,"structuredContent":{"city":"Seattle","temperature_c":21.5,"conditions":"sunny"},"isError":false},"id":3}
```

O rastreamento de fallback com `legacy_peer.py --discover-error method-not-found`:

```text
client->server {"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":1}
server->client {"error":{"code":-32601,"message":"Method not found"},"id":1}
client->server {"method":"initialize","params":{"protocolVersion":"2025-11-25","capabilities":{},"clientInfo":{...}},"id":2}
server->client {"result":{"protocolVersion":"2025-11-25","capabilities":{"tools":{}},"serverInfo":{"name":"legacy-weather","version":"1.4.0"}},"id":2}
```

## O que cada verificação comprova

As regras em **negrito** citam a especificação. Linhas marcadas como *prática* são escolhas de engenharia deste
laboratório, não requisitos da especificação.

| Verificação | O que comprova | Regra |
| --- | --- | --- |
| 1. Peer moderno, sem `initialize` | Com `ProtocolVersion` definido, o cliente negocia 2026-07-28 com `null`. Na comunicação aparece exatamente `auth_error_peer.py`. Cada solicitação inclui a versão em `server/discover`, `tools/list`, `tools/call`, corresponde ao `_meta`. `structuredContent` , e `outputSchema`é aprovado. `RequireModern` Um cliente compatível com as duas eras | DEVE **sondar com** antes de qualquer outra solicitação `server/discover` stdio ([2. O peer antigo usa fallback](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| , e | `-32601`, `-32602`na sondagem levam a `-32000` funcionar. O `initialize`. `NegotiatedProtocolVersion` continua funcionando, `2025-11-25`, `get_forecast` indica que é legado e `ProveRevision` lança `RequireModern` . Um resultado vazio de `SilentDowngradeException`lança uma exceção `{}` e não envia nenhum `JsonException` O fallback `initialize`. | NÃO DEVE **depender de um código de erro específico** stdio ([3. O cliente fixado recusa o downgrade](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| Com | definido, o cliente lança `ProtocolVersion = "2026-07-28"`"não oferece suporte à versão de protocolo solicitada '2026-07-28'" `McpException` (após a sondagem e antes de) . A comunicação contém apenas `initialize`, e a comprovação não é conclusiva. `server/discover`Um cliente compatível apenas com a versão moderna | DEVE **sondar primeiro para falhar de forma determinística e "apresentar ao usuário um erro que permita tomar providências"** versionamento ([4. O tempo limite de peers silenciosos e inativos é controlado](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). |
| Um peer que ignora a sondagem recebe | após a sondagem de 0,5 segundo `notifications/cancelled` , depois `DiscoverProbeTimeout`, e termina em 2025-11-25. Com a versão fixada, o mesmo peer falha com `initialize`. Um peer inativo, silencioso ou que grava conteúdo inválido, falha com `McpException`em até 6 segundos, e seu rastreamento continua sem comprovação. `TimeoutException` Os servidores legados respondem com "erros definidos pela implementação | comumente (ou `-32601` ou não respondem" `-32602`) stdio ([. O limite de 6 segundos é uma](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility))prática *5. A autenticação nunca seleciona uma era*. |
| Por HTTP, 401 e 403 na sondagem lançam | , e somente `HttpRequestException`é enviado. Um 400 vazio usa fallback para 2025-11-25, e um cliente com versão fixada o recusa. Por stdio, o SDK responde a uma `server/discover` sondagem enviando `-32010` bloqueia isso `initialize`. `LabPolicy.ConnectAsync` antes de chegar à comunicação e ainda permite que um `initialize` peer use o fallback. `-32601` Um cliente compatível com duas eras | PODE **tentar primeiro uma solicitação moderna e, em caso de** , ele `400 Bad Request` DEVE **inspecionar o corpo** Streamable HTTP ([. 401 e 403 indicam](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility))autorização [, não versionamento. Recusar o fallback depois de](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)é uma `-32010` prática *decisão deliberada do laboratório que se afasta do sentido literal da especificação.*: 6. Não suportado não significa falha |
| Com o peer antigo, | é considerado não suportado porque `resources` é `ServerCapabilities.Resources` , e nenhum `null`é enviado. `resources/list` é considerado não suportado porque `get_alerts` não o inclui, e nenhum `tools/list` é enviado. Uma `tools/call` chamada sem o token falha com `get_forecast` , e o cliente permanece em 2026-07-28 sem `-32010`Prática `initialize`. | *Não suportado significa escolher outro caminho. Falha significa investigar..* 7. Caso negativo do esquema de saída |
| Com | definido, os dois peers retornam `--bad-output`e nenhum `"temperature_c": "warm"` retorna esse resultado sem erro em ambas as eras. `conditions`. `CallToolAsync` verifica isso em relação ao `TryToolAsync` e informa `outputSchema` Os servidores `failed`. | DEVEM **retornar resultados estruturados que estejam em conformidade com o esquema de saída, e os clientes** DEVEM **validá-los** tools ([Cada verificação falha pelo motivo correto. Quando as verificações de permissão em](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)). |

e de esquema foram desativadas, as verificações 5 e 7
`RefusePermissionDowngrade` falharam e a execução terminou com o código 1:
O que o SDK 2.4.1 faz

```text
FAIL 5 auth never selects an era: InvalidOperationException: 401: not classified as permission
FAIL 7 output schema negative case: InvalidOperationException: legacy_peer.py: Outcome { Status = ok, ... }
FAIL Migration lab self-test: 5 auth never selects an era, 7 output schema negative case
```

## Esses comportamentos vêm das execuções acima e de

na v2.4.1
[`McpClientImpl.cs` O autoteste verifica cada um deles, então uma alteração no SDK que mude esses comportamentos faz a](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs).
execução falhar.
Qualquer erro JSON-RPC na sondagem aciona o fallback

- **exceto,** e `-32020`, `-32021`,
  L380-L392 `-32022`
  ([Isso inclui](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L380-L392)).
  . O SDK não trata um erro de permissão como algo especial, `-32010`por isso o laboratório envolve
  HTTP 400 e 404 acionam o fallback. Outros status não `ConnectAsync`.
- **L393-L408**
  ([Um 401 ou 403 é apresentado como](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L393-L408)).
  , então, por HTTP, o SDK `HttpRequestException`já se recusa a interpretar um erro de permissão como indicação da era.
  O tempo limite da sondagem aciona o fallback
- **L409-L414**
  ([O cliente também envia](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L409-L414)).
  para a sondagem. `notifications/cancelled` Um cliente com versão fixada ainda faz a sondagem
- **e então lança,** antes de `McpException` L437-L449
  `initialize`
  ([A mensagem diz que o servidor "parece exigir o handshake de inicialização",](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L437-L449)).
  mesmo quando a sondagem foi recusada com
  . Consulte o rastreamento para encontrar a `-32010`causa real.
  Um resultado vazio de discover não é um sinal de fallback
- **lança.** `{}` uma exceção porque os membros obrigatórios
  `JsonException` estão ausentes. A `DiscoverResult` tabela stdio da lição trata "um resultado que não é um
  " como `DiscoverResult`legado, e o laboratório de Python usa fallback. O
  cliente C# falha de forma explícita.
- **O cliente não valida `structuredContent`.** `CallToolAsync`
  retorna conteúdo que viola o `outputSchema` sem gerar um erro. Valide-o
  por conta própria, como `TryToolAsync` faz.
- **O leitor stdio descarta linhas que não são JSON**
  ([`StreamClientSessionTransport.cs` L166](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/StreamClientSessionTransport.cs#L166)).
  Um peer que escreve lixo parece igual a um que fica em silêncio, e o gravador
  não consegue ver essas linhas porque fica acima do analisador.

`SchemaCheck` em `LabPolicy.cs` abrange apenas as palavras-chave usadas pelos esquemas do laboratório:
`type`, `enum`, `required`, `properties`, `items`, e o `false` esquema. Em
produção, use um validador completo de JSON Schema 2020-12.

## NÃO VERIFICADO

Esses casos não são exercitados, então este README não afirma nada sobre eles além
do que diz o código-fonte do SDK:

- **`-32022` com uma versão em comum ou sem uma versão em comum.** Os peers congelados
  oferecem suporte a apenas uma versão moderna, então não conseguem acionar o caminho de
  nova tentativa do SDK
  ([L335-L365](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L335-L365)).
- **`-32020` e `-32021` na sonda.** Nenhum peer congelado os envia. O
  código-fonte relança ambos sem uma alternativa
  ([L366-L379](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L366-L379)).
- **HTTP 404, 405, 5xx, redirecionamentos e tempos limite de HTTP.** `http_peer.py` somente
  responde com 400, 401 e 403.
- **Linux e macOS.** O autoteste passou apenas no Windows. A CI o executa em
  `ubuntu-24.04`, algo que ainda não foi observado neste projeto.
- **Inicializações a frio.** Os peers que respondem recebem um tempo limite de 10 segundos
  `DiscoverProbeTimeout`, como o [C# cartão](../../cards/csharp.md) sugere.
  O autoteste não foi medido em um agente de build sobrecarregado.
- **OAuth e `subscriptions/listen`.** O laboratório não aborda nenhum dos dois.

Voltar para a [visão geral da lição](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->