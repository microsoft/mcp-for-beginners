# Migrar um interlocutor de novembro e comprovar que protocolo foi usado

> Esta lição tem como alvo [a especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Atualizar um SDK não indica que protocolo a sua ligação utiliza. Um
cliente criado para 2026-07-28 pode continuar a comunicar com um
servidor antigo através de 2025-11-25, sem que nada falhe. Neste laboratório, testa interlocutores antigos e novos, recua
para a revisão de novembro apenas quando o tiveres permitido e regista um rastreio da comunicação
que comprova que revisão foi usada.

Imagina uma chamada telefónica em que começas por perguntar: «Falas o novo
dialeto?» Se responderem nesse dialeto, continuas. Se disserem «Sim, mas apenas
estas versões», escolhes uma delas e continuas a usar o novo dialeto. Se estiverem
confusos ou não responderem, mudas para o dialeto antigo, mas apenas se tiveres
permissão para o fazer. E se disserem «Não tens autorização para ligar para este número»,
não mudas de dialeto. Vais obter autorização.

## Objetivos de aprendizagem

- Compara no protocolo uma ligação 2025-11-25 com uma ligação 2026-07-28.
- Testa com `server/discover` e trata todos os resultados definidos pela especificação.
- Cria um cliente que exija 2026-07-28 e falhe explicitamente em vez de recuar para uma versão anterior.
- Mantém os erros de permissão fora da lógica de recurso à versão anterior.
- Distingue uma funcionalidade não suportada de uma falha.
- Encontra as diferenças da migração para Python, TypeScript, C#, Java e Rust, e
  compara cada uma com uma transcrição comum do protocolo.

## Pré-requisitos

Conclui primeiro [os pedidos sem estado e os identificadores explícitos](../17-stateless-core/README.md)
. Apresenta `server/discover`, por pedido, `_meta`e a transcrição comum do protocolo que este laboratório reutiliza.
transcrição do protocolo que este laboratório reutiliza.

| Linguagem | Ambiente de execução | SDK fixado | Instruções |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Solução em Python](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | `@modelcontextprotocol/client` 2.4.0 | [Solução em TypeScript](solution/typescript/README.md) |
| C# | .NET SDK 10.0.404 | `ModelContextProtocol` 2.4.1 | [Solução em C# solução](solution/csharp/README.md) |
| Rust | Rust 1.100.1 | `rmcp` 3.12.1 | [Solução em Rust](solution/rust/README.md) |
| Java | Temurin JDK 25.0.5.1+2, Maven 3.9.11 | `io.modelcontextprotocol.sdk:mcp` 2.2.0 | [Solução em Java](solution/java/README.md) |

O laboratório funciona sem ligação à Internet. Todos os interlocutores são processos locais e não são necessários recursos na nuvem nem
credenciais. Python é a via principal, e os interlocutores Python congelados
em [`solution/python`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python) servem todas as linguagens. As soluções em TypeScript,
C#, Rust e Java usam esses mesmos interlocutores com os respetivos SDK e
registam o seu próprio rastreio. O Java SDK 2.2.0 não recua automaticamente para uma versão anterior, por isso a solução em Java
torna explícita a opção de recuo. Cada linguagem também inclui um
[guia de migração](#language-deltas). Go é apenas uma nota de referência.

## O que mudou entre as revisões

O [registo de alterações de 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
remove o `initialize` protocolo de handshake e as sessões (SEP-2575, SEP-2567). Estas
linhas mostram as alterações visíveis no protocolo:

| | 2025-11-25 (antes) | 2026-07-28 (depois) |
| --- | --- | --- |
| Abertura | `initialize`, depois `notifications/initialized` | Sonda opcional `server/discover` sonda |
| Onde fica a versão | No handshake, uma vez por ligação | Em `_meta` em cada pedido |
| Identidade do servidor | `serverInfo` em `initialize` resultado | `io.modelcontextprotocol/serverInfo` no resultado `_meta` |
| Estado | Uma sessão por ligação (`Mcp-Session-Id` em HTTP) | Nenhum; cada pedido é independente ([ciclo de vida](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle)) |
| Resultados | Objetos de resultado simples | Inclui `resultType`, como `"complete"` (SEP-2322); os resultados de listas também incluem `ttlMs` e `cacheScope` (SEP-2549) |
| Incompatibilidade de versões | O servidor escolhe uma versão na resposta | `-32022` `UnsupportedProtocolVersionError` com `data.supported` ([controlo de versões](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)) |

Em Python, a alteração no servidor é pequena. `MCPServer` substitui `FastMCP`, e o
mesmo processo continua a aceitar o handshake de um cliente antigo. Por isso, um único servidor
[`modern_peer.py`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/modern_peer.py), gerou os rastreios de antes
e de depois apresentados abaixo:

```python
from mcp.server import MCPServer

server = MCPServer("modern-weather", version="2.0.0")
```

É na alteração do cliente que se escondem os recuos para versões anteriores. As camadas criadas manualmente ainda falam
2025-11-25 no SDK 2.3.0. `Client` sonda por predefinição:

```python
# Before: always 2025-11-25, even on SDK 2.3.0
async with stdio_client(params) as (read, write):
    async with ClientSession(read, write) as session:
        await session.initialize()

# After: probes server/discover first (mode="auto")
async with Client(params) as client:
    print(client.protocol_version)  # 2026-07-28 against modern_peer.py
```

O [guia de Python](cards/python.md) inclui o antes e o depois completos, com a tabela de
modos e os rastreios capturados.

## Ler o protocolo: antes, depois e recuo

Esta é a transcrição anotada do laboratório. Foi criada a partir dos três
rastreios confirmados em [`solution/python/traces`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/traces). Cada `→` ou `←`
linha é uma mensagem JSON-RPC, compacta, com `…` os campos abreviados.
`→` indica cliente para servidor e `←` indica servidor para cliente.

```text
# BEFORE: 2025-11-25 (before-2025-11-25.jsonl)
# [1] A handshake opens the connection. The version appears once, in params.
→ {"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2025-11-25","capabilities":{},"clientInfo":{"name":"migration-lab","version":"1.0.0"}}}
# [2] The server fixes the version for the whole connection.
← {"jsonrpc":"2.0","id":1,"result":{"capabilities":{…},"protocolVersion":"2025-11-25","serverInfo":{"name":"modern-weather","version":"2.0.0"}}}
# [3] The client confirms. The connection is now the session.
→ {"jsonrpc":"2.0","method":"notifications/initialized"}
# [4] Later requests carry no version, so this line alone can't prove the era.
→ {"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"get_forecast","arguments":{"city":"Seattle"}}}
# [5] No resultType.
← {"jsonrpc":"2.0","id":3,"result":{"content":[…],"isError":false,"structuredContent":{"city":"Seattle","temperature_c":21.5,"conditions":"sunny"}}}

# AFTER: 2026-07-28 (after-2026-07-28.jsonl), same server, Client(mode="auto")
# [6] No handshake. The probe carries its own _meta.
→ {"jsonrpc":"2.0","id":1,"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28","io.modelcontextprotocol/clientInfo":{…},"io.modelcontextprotocol/clientCapabilities":{}}}}
# [7] A DiscoverResult: supportedVersions, cache hints, and serverInfo in _meta.
← {"jsonrpc":"2.0","id":1,"result":{"cacheScope":"private","capabilities":{…},"resultType":"complete","supportedVersions":["2026-07-28"],"ttlMs":0,"_meta":{"io.modelcontextprotocol/serverInfo":{…}}}}
# [8] Every request repeats the version, so every line is evidence.
→ {"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"get_forecast","arguments":{"city":"Seattle"},"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",…}}}
# [9] The same structuredContent, now with resultType.
← {"jsonrpc":"2.0","id":3,"result":{"content":[…],"isError":false,"resultType":"complete","structuredContent":{"city":"Seattle","temperature_c":21.5,"conditions":"sunny"},"_meta":{…}}}

# FALLBACK: a frozen 2025-11-25 peer, legacy allowed (fallback-legacy-peer.jsonl)
# [10] The same probe goes out.
→ {"jsonrpc":"2.0","id":1,"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",…}}}
# [11] The old server doesn't know the method.
← {"jsonrpc":"2.0","id":1,"error":{"code":-32601,"message":"Method not found"}}
# [12] The recorder writes why it fell back, then the handshake runs.
{"event":"fallback","reason":"server/discover failed with -32601 (Method not found)"}
→ {"jsonrpc":"2.0","id":2,"method":"initialize","params":{"protocolVersion":"2025-11-25",…}}
```

Os ficheiros de rastreio também contêm `event` registos como `probe` e `negotiated`.
Estas são notas do cliente, não mensagens do protocolo. `prove_revision()` ignora
essas notas e determina a época apenas pelas mensagens.

> [!TIP]
> Esta transcrição serve para leitura. A versão verificada por máquina está
> [`wire-transcript.json`](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) na
> lição principal sobre pedidos sem estado. [`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py)
> reproduz a transcrição com o servidor de qualquer linguagem, como se mostra em
> [Verifica cada linguagem com uma transcrição comum](#check-every-language-against-one-transcript).

## Decidir quando recuar para uma versão anterior

As [regras de compatibilidade retroativa para stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)
determinam que um cliente que suporte ambas as épocas **DEVE** fazer uma sonda com `server/discover`
antes de qualquer outro pedido. O resultado determina a época:

```mermaid
flowchart TD
    P["Send server/discover with _meta version 2026-07-28"] --> Q{"What came back?"}
    Q -->|DiscoverResult with a mutual version| M["Modern: use 2026-07-28"]
    Q -->|"-32022 with a supported list"| R{"Mutual modern version?"}
    R -->|Yes, first attempt| P
    R -->|No| N["Fail: no mutual version"]
    Q -->|"-32020 or -32021"| E["Fail: the modern peer refused"]
    Q -->|Permission error, HTTP 401 or 403| A["Fail: fix credentials, never downgrade"]
    Q -->|Any other error, a non-discover result, or stdio silence| L{"Legacy allowed?"}
    L -->|Yes| I["initialize at 2025-11-25"]
    L -->|No| D["Fail loudly: DowngradeRefusedError"]
    M --> T["Trace proves the revision"]
    I --> T
```

O recuo **NÃO DEVE** depender de um código de erro específico, porque os
servidores antigos respondem a um pedido pré-`initialize` desconhecido com erros «definidos pela implementação,
comummente (ou `-32601` ou não respondem de todo» `-32602`) stdio
([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)).

### Resultados de stdio

| Resultado da sonda | Decisão da especificação | Este laboratório `negotiate()` | SDK 2.3.0 `mode="auto"` | Teste |
| --- | --- | --- | --- | --- |
| (a) `DiscoverResult` | Moderno. Seleciona uma versão de `supportedVersions`. | Moderno | Moderno | `test_discover_success_runs_modern` |
| (b) `-32022` com uma versão comum | Moderno. Usa uma versão indicada; não recues. | Tenta novamente uma vez com essa versão | Tenta novamente uma vez | `test_unsupported_version_error_retries_without_fallback` |
| `-32022`, sem versão comum | Moderno. Não recues. | `NoMutualVersionError` | Gera uma exceção se `supported` indicar apenas versões modernas; caso contrário, recua | `test_no_mutual_version_never_falls_back` |
| `-32020` ou `-32021` | Os erros modernos reconhecidos identificam um servidor moderno | `ModernPeerError` | Recua | `test_other_modern_errors_never_fall_back` |
| (c) `-32601`, `-32602`, outro erro ou um resultado que não seja um `DiscoverResult` | Antigo. Recua. | Só recua se for permitido | Recua | `test_unrecognized_legacy_replies_fall_back_when_allowed` |
| (d) Sem resposta dentro do tempo limite | Antigo. Recua. | Só recua se for permitido; o tempo limite pode ser injetado | Recua após 10 segundos | `test_silent_peer_times_out_then_falls_back_when_allowed` |
| Erro de permissão (`-32010`, um código definido pela implementação usado neste laboratório) | Pela letra da especificação, «qualquer outro erro» significa antigo | `PermissionDeniedError`; nunca recua | Recua | `test_permission_error_on_the_probe_never_falls_back` |

A coluna do SDK baseia-se em `negotiate_auto` em
`mcp/client/_probe.py` (L52-114). O SDK tenta novamente com uma versão `-32022` (L72-77)
comum e envia `initialize` para todos os outros erros JSON-RPC (L80-81). O tempo limite da sonda
é `DISCOVER_TIMEOUT_SECONDS = 10.0` (`mcp/client/session.py` L68).

A linha da permissão é o único desvio deliberado do laboratório em relação à letra da
especificação. A página de
[controlo de versões](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)
diz que tudo o que não seja um erro moderno reconhecido «identifica um servidor
antigo». O laboratório considera que um erro de permissão não constitui prova em nenhum dos sentidos e
interrompe o processo. O cliente pode sempre fazer isto: um cliente exclusivamente moderno falha aqui
de qualquer forma, e um pedido `initialize` enviado sem permissão não resolve o
problema de permissão.

### Resultados de Streamable HTTP

Em HTTP, um cliente compatível com ambas as épocas **PODE** começar por tentar um pedido moderno. Em
`400 Bad Request`, **DEVE** inspecionar o corpo: um erro moderno reconhecido
significa que se deve repetir o pedido ou corrigi-lo, e um corpo vazio ou não reconhecido significa
recuar
([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)).

| Resposta | Este laboratório | Teste |
| --- | --- | --- |
| 400 com corpo vazio | Possível servidor antigo. Só recua se for permitido. | `test_http_empty_400_falls_back_only_when_allowed` |
| 401 ou 403 | `PermissionDeniedError`, mesmo quando é permitido recuar para uma versão antiga | `test_http_401_and_403_never_trigger_downgrade` |
| 5xx, 405, 3xx ou tempo limite | `PeerUnavailableError`. Uma indisponibilidade não é prova da época. | Abrangido pelo código de políticas; sem interlocutor congelado |

A regra HTTP diz respeito aos `400` corpos. Um `401` ou `403` resulta de
[autorização](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization),
, não do controlo de versões, por isso o laboratório nunca o interpreta como indicação da época. A
política de sondagem do SDK de TypeScript toma a mesma decisão. O `mode="auto"` não faz o mesmo: por HTTP,
um 401 isolado transforma-se num erro JSON-RPC e o cliente recua para uma versão anterior.
`test_sdk_auto_mode_downgrades_on_a_bare_401` regista esse comportamento para que
possas ver por que motivo o laboratório o envolve.

> [!IMPORTANT]
> Um recuo causado pela ausência de um token esconde o problema real. O cliente
> liga-se usando 2025-11-25 e, mais tarde, falha ou funciona com menos funcionalidades, sem que
> ninguém verifique as credenciais. Gera os erros de permissão antes de considerar
> a época.

## Fazer com que um recuo silencioso falhe

A matriz de compatibilidade da especificação diz que um cliente exclusivamente moderno falha perante um servidor antigo, e que o cliente
DEVE **fazer primeiro uma sonda para que falhe** de forma determinística e «apresente ao utilizador um erro que permita tomar medidas»
controlo de versões
([controlo de versões](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)).
O laboratório impõe isto de duas formas:

1. **No momento da ligação.** `negotiate(allow_legacy=False)` gera uma exceção
   `DowngradeRefusedError` quando a sonda indica um servidor antigo.
2. **A partir do rastreio.** `require_modern(records)` gera uma exceção `SilentDowngradeError`
   a menos que o protocolo mostre um `server/discover` com sucesso e que todos os pedidos
   posteriores incluam `2026-07-28` em `_meta`. Usa-o como controlo de CI.

`test_client_requiring_modern_fails_loudly_on_old_peer` abrange ambas as situações.
`test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` mostra
por que motivo a segunda verificação é importante: `Client(mode="2026-07-28")` não envia nenhuma sonda, por isso
o interlocutor antigo executa o pedido `tools/call` antes de o SDK rejeitar a resposta. O rastreio
mostra que o pedido foi executado e `require_modern` assinala-o.

## Não suportado não é o mesmo que falhado

Quando um interlocutor não anuncia uma capacidade ou não indica uma ferramenta, o laboratório
comunica `unsupported` e não envia nada. Um `failed` resultado significa que o pedido
foi enviado e algo falhou: um erro JSON-RPC, `isError`, ou um resultado que
infringe o `outputSchema`. Os dois exigem correções diferentes. Não suportado
significa que deve escolher outro caminho. Falha significa que deve investigar.

A [especificação de ferramentas](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
diz que os servidores **MUST** devolvam resultados estruturados que estejam em conformidade com o
esquema de saída, e os clientes **SHOULD** validá-los. O SDK 2.3.0 valida em
`call_tool` (`ClientSession.validate_tool_result`, `mcp/client/session.py`
L1118) e gera «Invalid structured content returned by tool» (L1154). O
laboratório regista isso como `failed`structuredContent

| Caso | Resultado | Teste |
| --- | --- | --- |
| `structuredContent` corresponde `outputSchema` | `ok` | `test_structured_content_matches_the_output_schema` |
| `structuredContent` infringe `outputSchema` | `failed` | `test_structured_content_that_breaks_the_schema_is_rejected` |
| Peer legado sem a capacidade resources | `unsupported` | `test_unsupported_feature_is_reported_not_failed` |

## Diferenças entre linguagens

Cada SDK mantém algures 2025-11-25 como predefinição, pelo que uma atualização, por si só, pode
deixá-lo na revisão antiga. Esta tabela mostra o que deve alterar. Cada cartão contém
os detalhes e as linhas de origem.

| Linguagem | Antes (estilo 2025-11-25) | Depois (2026-07-28) | Armadilha de downgrade | Origem | Cartão |
| --- | --- | --- | --- | --- | --- |
| Python | `FastMCP`; `stdio_client` + `ClientSession` + `initialize()` | `MCPServer`; `Client(target)` com `mode="auto"` ou `mode="2026-07-28"` | Por HTTP, `mode="auto"` faz downgrade perante um 401 simples; uma versão fixada não envia uma sondagem | [Migração para v2](https://py.sdk.modelcontextprotocol.io/migration/) | [Python](cards/python.md) |
| TypeScript | `@modelcontextprotocol/sdk` 1.x; `server.connect(new StdioServerTransport())`; `client.connect(transport)` | Cliente, servidor e core 2.4.0, além de `@modelcontextprotocol/node` 2.1.2; `serveStdio()` ou `createMcpHandler()` com `toNodeHandler()`; `versionNegotiation: { mode: 'auto' }` | Uma predefinição `connect()` continua a ser o handshake de 2025 | [Suporte para 2026-07-28](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/support-2026-07-28.md) | [TypeScript](cards/typescript.md) |
| C# | HTTP com estado; `ProtocolVersion` mantido numa revisão anterior | `ProtocolVersion = "2026-07-28"` nas opções do servidor e do cliente; `WithHttpTransport(o => o.Stateless = true)` | Um cliente sem versão fixada recorre à anterior após um tempo limite de 5 segundos `DiscoverProbeTimeout`, que pode não ser detetado num arranque a frio | [Versão v2.0.0](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.0.0) | [C#](cards/csharp.md) |
| Java | `io.modelcontextprotocol.server` e `.client`, incluindo o servidor legado sem estado | `io.modelcontextprotocol.modern.server.McpServer` e `.modern.client.McpClient`; o Spring AI `protocol=MODERN` | O modo legado sem estado não é 2026-07-28; o Spring AI mantém-se no modo legado sem esta definição | [Versão v2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0) | [Java](cards/java.md) |
| Rust | `ServiceExt::serve`; `with_stateful_mode` | `serve_with_lifecycle` com `ClientLifecycleMode::Discover` ou `Auto`; `with_legacy_session_mode(false)` | `serve()` continua a usar `initialize` | [Versão rmcp-v3.0.0](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0) | [Rust](cards/rust.md) |

Go e Ruby não fazem parte dos percursos deste curso. As
[notas de referência de Go e Ruby](cards/reference-go-ruby.md) abrangem a
`StreamableHTTPOptions.Stateless` e o barramento de subscrições do Ruby 1.13.0.

> [!NOTE]
> As linhas das diferenças provêm das notas de versão identificadas de cada SDK e do respetivo código-fonte. O
> transcript partilhado abaixo foi executado em todas as linguagens em 2026-12-04. Cada cartão
> indica quais dos outros excertos foram executados pelo respetivo autor.

### Verifique cada linguagem com o mesmo transcript

O servidor principal sem estado de cada linguagem reproduz a mesma sequência de nove passos
[`wire-transcript.json`](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) com
[`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py). Execute cada um a partir de
`03-GettingStarted/17-stateless-core/solution/<language>`:

| Linguagem | Pasta | Compilação | Teste do transcript | Executar aqui |
| --- | --- | --- | --- | --- |
| Python | `python` | `python -m pip install -r requirements.txt` | `python -W error ..\..\test_transcript.py -- python -W error server.py` | Sim: `Ran 1 test`, `OK` |
| TypeScript | `typescript` | `npm ci` depois `npm run build` | `python -W error ..\..\test_transcript.py -- node build\server.js` | Sim, com uma solução alternativa para stdio (consulte abaixo) |
| C# | `dotnet` | `dotnet restore` depois `dotnet build --no-restore` | `python -W error ..\..\test_transcript.py -- dotnet bin\Debug\net10.0\Stateless.dll` | Sim: `Ran 1 test`, `OK` |
| Java | `java` | `mvn -B -ntp clean verify` | `python -W error ..\..\test_transcript.py -- java -jar target\server.jar` | Sim: `Ran 1 test`, `OK` |
| Rust | `rust` | `cargo build --locked` | `python -W error ..\..\test_transcript.py -- target\debug\server` | Sim: `Ran 1 test`, `OK` |

Os comandos usam caminhos do Windows. No macOS ou Linux, use barras normais.
A CI de exemplo executa o mesmo transcript para as cinco linguagens.

O transcript detetou uma divergência do SDK. O `serveStdio`
deixa de verificar a versão do protocolo após o primeiro pedido moderno, pelo que uma
versão não suportada chegou ao servidor, em vez de devolver `-32022`unsupported
A solução de TypeScript acrescenta uma verificação identificada por pedido. O
[cartão de TypeScript](cards/typescript.md#known-issue-sdk-240-stdio-checks-the-version-only-while-opening)
explica-a.

A [matriz de capacidades](capability-matrix.md) indica, para cada funcionalidade e
linguagem, o teste que a comprova, os casos que se espera serem
não suportados e o motivo pelo qual uma célula está como UNVERIFIED.

A [observação remota datada](remote-observations/README.md) mostra
por que motivo esta distinção é importante: a 5 de dezembro, o Microsoft Learn recusou a
descoberta moderna, enquanto uma ligação legada selecionada separadamente negociou 2025-06-18.
As capturas não alteram o objetivo de julho do curso. O laboratório normal continua offline.

## Os níveis e as ferramentas respondem a perguntas diferentes

- **Níveis dos SDKs.** Na [lista de SDKs](https://modelcontextprotocol.io/docs/sdk),
  Rust e Ruby são Tier 1 e Java é Tier 2. Um nível não garante
  suporte para extensões: a [página dos níveis dos SDKs](https://modelcontextprotocol.io/community/sdk-tiers)
  indica que extensões como Tasks «não são obrigatórias para nenhum nível».
- **Três verificações, três perguntas.** A restauração de um pacote responde a «As
  versões fixadas são resolvidas?» Um [Inspector 2.18.0](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0)
  bem-sucedido responde a «Este servidor respondeu a este cliente específico?» Um
  [cenário de conformidade upstream](https://github.com/modelcontextprotocol/conformance)
  bem-sucedido responde a «O servidor comporta-se como esperado por esse cenário?»
  O Conformance v0.1.16 foi publicado em 2026-03-27, antes da revisão
  2026-07-28, por isso confirme que um cenário abrange a revisão que pretende utilizar. Nenhuma
  das três verificações indica que revisão foi usada numa determinada ligação. O registo
  é que o faz.

## Execute o laboratório

A partir de [`solution/python`](solution/python/README.md), instale o SDK fixado
e experimente primeiro um peer moderno e, depois, um legado:

```powershell
python -m pip install -r requirements.txt
python -W error probe_client.py --peer modern
python -W error probe_client.py --peer legacy
python -W error probe_client.py --peer legacy --allow-legacy
```

Resultado esperado:

```text
Negotiated: modern 2026-07-28 (server/discover returned a DiscoverResult)
get_forecast: ok - structured content matched the output schema {'city': 'Seattle', 'temperature_c': 21.5, 'conditions': 'sunny'}
resources/list: ok - 0 resources
Trace proves: modern 2026-07-28 (server/discover succeeded and every later request carried 2026-07-28)

DowngradeRefusedError: server/discover failed with -32601 (Method not found). The peer may be a 2025-11-25 server, but this client requires 2026-07-28 and won't fall back to initialize.
Trace proves: unproven (requests were answered, but no handshake or discovery succeeded)

Negotiated: legacy 2025-11-25 (server/discover failed with -32601 (Method not found))
get_forecast: ok - structured content matched the output schema {'city': 'Seattle', 'temperature_c': 21.5, 'conditions': 'sunny'}
resources/list: unsupported - the peer doesn't advertise the resources capability
Trace proves: legacy 2025-11-25 (initialize negotiated 2025-11-25)
```

O segundo comando termina intencionalmente com o código 1. A
[solução de Python](solution/python/README.md) apresenta os outros peers: um silencioso,
um que envia dados inválidos e outro que recusa o pedido com um erro de permissão.

## Verificar

A partir de `solution/python`, execute:

```powershell
python -W error -m unittest -v test_migration
```

Espere `Ran 25 tests` e `OK`. O conjunto de testes não precisa de rede, e os testes
que aguardam por um peer silencioso passam após um tempo limite de 0,5 segundos, em vez de ficarem à espera. Também
verifica que:

- Os registos de antes, depois e fallback incluídos no repositório comprovam 2025-11-25,
  2026-07-28 e um fallback intencional, e uma captura nova corresponde-lhes
  (`test_committed_traces_prove_old_and_new`,
  `test_fresh_captures_match_the_committed_traces`).
- O SDK 2.3.0 rejeita uma `x-mcp-header` anotação num `float` parâmetro quando
  regista a ferramenta (`test_x_mcp_header_is_validated_at_registration`).
  A [especificação de ferramentas](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
  permite a anotação apenas em parâmetros do tipo inteiro, cadeia de caracteres e booleano.

O [README da solução de Python](solution/python/README.md#verify) associa os 25
testes ao que comprovam.

## Proveniência das fontes

- Especificação 2026-07-28:
  [compatibilidade retroativa de stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility),
  [compatibilidade retroativa de Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility),
  [versionamento](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning),
  [ciclo de vida](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle),
  [`server/discover`](https://modelcontextprotocol.io/specification/2026-07-28/server/discover),
  [ferramentas](https://modelcontextprotocol.io/specification/2026-07-28/server/tools),
  e o [registo de alterações](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
- `modelcontextprotocol/python-sdk@v2.3.0`: `src/mcp/client/client.py`,
  `src/mcp/client/_probe.py`, `src/mcp/client/session.py`, e
  `src/mcp/server/mcpserver/tools/base.py`. As
  [notas de versão v2.3.0](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)
  descrevem a validação `x-mcp-header` durante o registo (#3620).
- As fontes de TypeScript, C#, Java, Rust, Go e Ruby estão listadas em cada
  [cartão](#language-deltas).
- Os peers congelados em `solution/python` usam apenas a biblioteca padrão para
  os bytes transmitidos, pelo que uma atualização do SDK não pode alterar o que enviam.

Voltar ao [percurso de aprendizagem do módulo](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->