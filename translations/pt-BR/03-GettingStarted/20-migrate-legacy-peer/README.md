# Migre um peer de novembro e comprove qual protocolo foi usado

> Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Atualizar um SDK não informa qual protocolo sua conexão usa. Um
cliente criado para 2026-07-28 ainda pode acabar se comunicando com 2025-11-25 em um
servidor antigo, e nada falha. Neste laboratório, você testa peers antigos e novos, recorre
à revisão de novembro somente quando isso é permitido e registra um rastreamento de comunicação
que comprova qual revisão foi usada.

Imagine uma ligação telefônica em que você começa perguntando: "Você fala o novo
dialeto?" Se a resposta for sim, vocês continuam. Se disserem: "Sim, mas somente
estas versões", você escolhe uma delas e mantém o novo dialeto. Se a pessoa ficar
confusa ou não responder, você muda para o dialeto antigo, mas somente se tiver
permissão. E se disserem: "Você não tem permissão para ligar para este número", você
não muda de dialeto. Você vai pedir permissão.

## Objetivos de aprendizagem

- Compare no tráfego uma conexão 2025-11-25 com uma conexão 2026-07-28.
- Teste com `server/discover` e trate todos os resultados definidos pela especificação.
- Faça um cliente que exige 2026-07-28 falhar explicitamente em vez de fazer downgrade.
- Mantenha os erros de permissão fora da lógica de fallback.
- Relate um recurso não compatível de forma diferente de um recurso que falhou.
- Encontre as diferenças de migração para Python, TypeScript, C#, Java e Rust e
  verifique cada uma usando um único registro de comunicação compartilhado.

## Pré-requisitos

Conclua primeiro [solicitações sem estado e identificadores explícitos](../17-stateless-core/README.md)
. Ela apresenta `server/discover`por solicitação `_meta`e o registro de comunicação compartilhado que este laboratório reutiliza.
registro de comunicação compartilhado que este laboratório reutiliza.

| Linguagem | Ambiente de execução | SDK fixado | Instruções |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Solução em Python](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | `@modelcontextprotocol/client` 2.4.0 | [Solução em TypeScript](solution/typescript/README.md) |
| C# | .NET SDK 10.0.404 | `ModelContextProtocol` 2.4.1 | [Solução em C# solução](solution/csharp/README.md) |
| Rust | Rust 1.100.1 | `rmcp` 3.12.1 | [Solução em Rust](solution/rust/README.md) |
| Java | Temurin JDK 25.0.5.1+2, Maven 3.9.11 | `io.modelcontextprotocol.sdk:mcp` 2.2.0 | [Solução em Java](solution/java/README.md) |

O laboratório funciona offline. Cada peer é um processo local, e não são necessários recursos de nuvem nem
credenciais. Python é a trilha principal, e os peers Python congelados
em [`solution/python`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python) atendem a todas as linguagens. As soluções em TypeScript,
C#, Rust e Java usam esses mesmos peers com seus próprios SDKs e
registram seus próprios rastreamentos. O SDK Java 2.2.0 não tem fallback automático, então a solução em Java
faz o downgrade por escolha explícita. Cada linguagem também tem um
[cartão de migração](#language-deltas). Go é apenas uma nota de referência.

## O que mudou entre as revisões

O [changelog 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
remove o `initialize` handshake e as sessões (SEP-2575, SEP-2567). Estas
são as mudanças que você pode observar no tráfego:

| | 2025-11-25 (antes) | 2026-07-28 (depois) |
| --- | --- | --- |
| Abertura | `initialize`, depois `notifications/initialized` | Sonda opcional `server/discover` sonda |
| Onde fica a versão | No handshake, uma vez por conexão | Em `_meta` em cada solicitação |
| Identidade do servidor | `serverInfo` no `initialize` resultado | `io.modelcontextprotocol/serverInfo` no resultado `_meta` |
| Estado | Uma sessão por conexão (`Mcp-Session-Id` em HTTP) | Nenhum; cada solicitação é independente ([ciclo de vida](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle)) |
| Resultados | Objetos de resultado simples | Incluem `resultType`, como `"complete"` (SEP-2322); os resultados de lista também incluem `ttlMs` e `cacheScope` (SEP-2549) |
| Incompatibilidade de versão | O servidor escolhe uma versão na resposta | `-32022` `UnsupportedProtocolVersionError` com `data.supported` ([controle de versão](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)) |

Em Python, a mudança no servidor é pequena. `MCPServer` substitui `FastMCP`, e o
mesmo processo ainda aceita o handshake de um cliente antigo. Por isso, um servidor,
[`modern_peer.py`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/modern_peer.py), produziu os rastreamentos de antes
e depois mostrados abaixo:

```python
from mcp.server import MCPServer

server = MCPServer("modern-weather", version="2.0.0")
```

É na mudança do cliente que os downgrades se escondem. Camadas construídas manualmente ainda falam
2025-11-25 no SDK 2.3.0. `Client` faz sondagem por padrão:

```python
# Before: always 2025-11-25, even on SDK 2.3.0
async with stdio_client(params) as (read, write):
    async with ClientSession(read, write) as session:
        await session.initialize()

# After: probes server/discover first (mode="auto")
async with Client(params) as client:
    print(client.protocol_version)  # 2026-07-28 against modern_peer.py
```

O [cartão de Python](cards/python.md) contém os estados antes e depois completos, com a
tabela de modos e os rastreamentos capturados.

## Leia o tráfego: antes, depois e fallback

Esta é a transcrição anotada do laboratório. Ela foi montada a partir dos três
rastreamentos registrados em [`solution/python/traces`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/traces). Cada `→` ou `←`
linha é uma mensagem JSON-RPC compactada, com `…` indicando os campos que foram removidos.
`→` é do cliente para o servidor e `←` é do servidor para o cliente.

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

Os arquivos de rastreamento também contêm `event` registros como `probe` e `negotiated`.
Essas são anotações do cliente, não mensagens de tráfego. `prove_revision()` ignora
essas anotações e determina a época somente pelas mensagens.

> [!TIP]
> Esta transcrição é para leitura. A versão verificada por máquina está
> [`wire-transcript.json`](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) na
> lição principal sem estado. [`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py)
> a reproduz em relação ao servidor de qualquer linguagem, como mostrado em
> [Verifique todas as linguagens usando uma única transcrição](#check-every-language-against-one-transcript).

## Decida quando fazer fallback

As [regras de compatibilidade retroativa de stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)
dizem que um cliente compatível com as duas épocas **DEVE** fazer uma sondagem com `server/discover`
antes de qualquer outra solicitação. O resultado determina a época:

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

O fallback **NÃO DEVE** depender de um código de erro específico, porque servidores legados respondem a uma
solicitação pré- desconhecida com erros "definidos pela implementação`initialize` ou com erros
comumente (como `-32601` ou `-32602`) ou não respondem"
([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)).

### Resultados de stdio

| Resultado da sondagem | Regra da especificação | Este laboratório `negotiate()` | SDK 2.3.0 `mode="auto"` | Teste |
| --- | --- | --- | --- | --- |
| (a) `DiscoverResult` | Moderno. Selecione uma versão de `supportedVersions`. | Moderno | Moderno | `test_discover_success_runs_modern` |
| (b) `-32022` com uma versão em comum | Moderno. Use uma versão listada; não faça fallback. | Tenta novamente uma vez nessa versão | Tenta novamente uma vez | `test_unsupported_version_error_retries_without_fallback` |
| `-32022`, sem versão em comum | Moderno. Não faça fallback. | `NoMutualVersionError` | Gera uma exceção se `supported` listar somente versões modernas; caso contrário, faz fallback | `test_no_mutual_version_never_falls_back` |
| `-32020` ou `-32021` | Erros modernos reconhecidos identificam um servidor moderno | `ModernPeerError` | Faz fallback | `test_other_modern_errors_never_fall_back` |
| (c) `-32601`, `-32602`, outro erro ou um resultado que não seja um `DiscoverResult` | Legado. Faça fallback. | Faz fallback somente se permitido | Faz fallback | `test_unrecognized_legacy_replies_fall_back_when_allowed` |
| (d) Nenhuma resposta dentro do tempo limite | Legado. Faça fallback. | Faz fallback somente se permitido; o tempo limite pode ser injetado | Faz fallback após 10 segundos | `test_silent_peer_times_out_then_falls_back_when_allowed` |
| Erro de permissão (`-32010`, um código definido pela implementação que este laboratório usa) | Pela letra da regra, "qualquer outro erro", portanto legado | `PermissionDeniedError`; nunca faz fallback | Faz fallback | `test_permission_error_on_the_probe_never_falls_back` |

A coluna do SDK vem de `negotiate_auto` em
`mcp/client/_probe.py` (L52-114). O SDK tenta novamente quando há uma versão `-32022` (L72-77)
em comum e envia `initialize` para todos os outros erros JSON-RPC (L80-81). O tempo limite da sondagem
é `DISCOVER_TIMEOUT_SECONDS = 10.0` (`mcp/client/session.py` L68).

A linha sobre permissão é o único afastamento deliberado deste laboratório em relação à letra da
especificação. A página de
[controle de versão](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)
diz que qualquer coisa que não seja um erro moderno reconhecido "identifica um servidor
legado". O laboratório trata um erro de permissão como ausência de evidências em qualquer sentido e
interrompe. O cliente sempre pode fazer isso: um cliente somente moderno falha aqui
de qualquer forma, e uma `initialize` enviada sem permissão não resolve o problema de
permissão.

### Resultados de Streamable HTTP

No HTTP, um cliente compatível com as duas épocas **PODE** tentar primeiro uma solicitação moderna. Em
`400 Bad Request`, ele **DEVE** inspecionar o corpo: um erro moderno reconhecido
significa tentar novamente ou corrigir a solicitação; um corpo vazio ou não reconhecido significa
fazer fallback
([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)).

| Resposta | Este laboratório | Teste |
| --- | --- | --- |
| 400 com corpo vazio | Candidato a legado. Faz fallback somente se permitido. | `test_http_empty_400_falls_back_only_when_allowed` |
| 401 ou 403 | `PermissionDeniedError`, mesmo quando o legado é permitido | `test_http_401_and_403_never_trigger_downgrade` |
| 5xx, 405, 3xx ou tempo limite | `PeerUnavailableError`. Uma indisponibilidade não é evidência da época. | Abrangido pelo código da política; nenhum peer congelado |

A regra de HTTP diz respeito a `400` corpos. Um `401` ou `403` vem da
[autorização](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization),
, não do controle de versão; por isso, o laboratório nunca o interpreta como indicação da época. A
política de sondagem do SDK TypeScript faz a mesma escolha. O SDK 2.3.0 `mode="auto"` não faz: por HTTP,
um 401 simples se torna um erro JSON-RPC e o cliente faz downgrade.
`test_sdk_auto_mode_downgrades_on_a_bare_401` registra esse comportamento para que você
possa ver por que o laboratório o encapsula.

> [!IMPORTANT]
> Um downgrade causado pela ausência de um token oculta o problema real. O cliente
> se conecta usando 2025-11-25 e depois falha, ou funciona com menos recursos, e
> ninguém verifica as credenciais. Gere erros de permissão antes de considerar
> a época.

## Faça um downgrade silencioso falhar

A matriz de compatibilidade da especificação diz que um cliente somente moderno, ao se conectar a um servidor legado, falha, e o cliente
DEVE **fazer uma sondagem primeiro para falhar** de forma determinística e "apresentar ao usuário um erro que permita tomar uma medida"
controle de versão
([A lição aplica essa regra duas vezes:](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)).
O laboratório aplica isso duas vezes:

1. **No momento da conexão.** `negotiate(allow_legacy=False)` gera uma exceção
   `DowngradeRefusedError` quando a sondagem indica um servidor legado.
2. **No rastreamento.** `require_modern(records)` gera uma exceção `SilentDowngradeError`
   a menos que o tráfego mostre um `server/discover` bem-sucedido e que cada solicitação
   posterior tenha enviado `2026-07-28` em `_meta`. Use-o como proteção de CI.

`test_client_requiring_modern_fails_loudly_on_old_peer` abrange os dois casos.
`test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` mostra
por que a segunda proteção é importante: `Client(mode="2026-07-28")` não envia sondagem, então
o peer antigo executa a `tools/call` antes de o SDK rejeitar a resposta. O rastreamento
mostra que a chamada foi executada, e `require_modern` sinaliza isso.

## Não compatível não significa falha

Quando um peer não anuncia um recurso ou não lista uma ferramenta, o laboratório
relata `unsupported` e não envia nada. Um `failed` resultado significa que a solicitação
foi enviada e algo deu errado: um erro JSON-RPC, `isError`, ou um resultado que
viola o `outputSchema`contrato da ferramenta
significa que você escolhe outro caminho. Falhou significa que você investiga.

A [especificação de ferramentas](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
afirma que os servidores **MUST** retornar resultados estruturados em conformidade com o
e os clientes **SHOULD** validá-los. O SDK 2.3.0 valida em
`call_tool` (`ClientSession.validate_tool_result`, `mcp/client/session.py`
L1118) e gera o erro "Invalid structured content returned by tool" (L1154). O
laboratório relata isso como `failed`, nas duas épocas.

| Caso | Resultado | Teste |
| --- | --- | --- |
| `structuredContent` corresponde `outputSchema` | `ok` | `test_structured_content_matches_the_output_schema` |
| `structuredContent` não corresponde `outputSchema` | `failed` | `test_structured_content_that_breaks_the_schema_is_rejected` |
| Par legado sem o recurso de resources | `unsupported` | `test_unsupported_feature_is_reported_not_failed` |

## Diferenças entre linguagens

Cada SDK mantém 2025-11-25 como padrão em algum lugar, então apenas fazer o upgrade pode
deixar você na revisão antiga. Esta tabela mostra o que alterar. Cada cartão contém
os detalhes e as linhas de origem.

| Linguagem | Antes (estilo 2025-11-25) | Depois (2026-07-28) | Armadilha de downgrade | Origem | Cartão |
| --- | --- | --- | --- | --- | --- |
| Python | `FastMCP`; `stdio_client` + `ClientSession` + `initialize()` | `MCPServer`; `Client(target)` com `mode="auto"` ou `mode="2026-07-28"` | Por HTTP, `mode="auto"` faz downgrade diante de um 401 simples; um pin não envia sondagem | [Migração para v2](https://py.sdk.modelcontextprotocol.io/migration/) | [Python](cards/python.md) |
| TypeScript | `@modelcontextprotocol/sdk` 1.x; `server.connect(new StdioServerTransport())`; `client.connect(transport)` | Cliente, servidor e core 2.4.0 mais `@modelcontextprotocol/node` 2.1.2; `serveStdio()` ou `createMcpHandler()` com `toNodeHandler()`; `versionNegotiation: { mode: 'auto' }` | Um padrão `connect()` ainda é o handshake de 2025 | [Suporte a 2026-07-28](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/support-2026-07-28.md) | [TypeScript](cards/typescript.md) |
| C# | HTTP com estado; `ProtocolVersion` mantida em uma revisão anterior | `ProtocolVersion = "2026-07-28"` nas opções do servidor e do cliente; `WithHttpTransport(o => o.Stateless = true)` | Um cliente sem pin recua após um tempo limite de 5 segundos `DiscoverProbeTimeout`, que uma inicialização a frio pode não detectar | [Versão v2.0.0](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.0.0) | [C#](cards/csharp.md) |
| Java | `io.modelcontextprotocol.server` e `.client`, incluindo o servidor legado sem estado | `io.modelcontextprotocol.modern.server.McpServer` e `.modern.client.McpClient`; o Spring AI `protocol=MODERN` | O modo legado sem estado não é 2026-07-28; o Spring AI permanece no modo legado sem essa configuração | [Versão v2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0) | [Java](cards/java.md) |
| Rust | `ServiceExt::serve`; `with_stateful_mode` | `serve_with_lifecycle` com `ClientLifecycleMode::Discover` ou `Auto`; `with_legacy_session_mode(false)` | `serve()` ainda executa `initialize` | [Versão rmcp-v3.0.0](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0) | [Rust](cards/rust.md) |

Go e Ruby não são abordados neste curso. As
[notas de referência para Go e Ruby](cards/reference-go-ruby.md) cobrem a
`StreamableHTTPOptions.Stateless` e o barramento de assinatura do Ruby 1.13.0.

> [!NOTE]
> As linhas de diferenças vêm das notas de versão identificadas de cada SDK e do código-fonte. A
> transcrição compartilhada abaixo foi executada em todas as linguagens em 2026-12-04. Cada cartão
> informa quais dos outros trechos seu autor executou.

### Verifique cada linguagem usando uma única transcrição

O servidor core sem estado de cada linguagem reproduz os mesmos nove passos
[`wire-transcript.json`](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) com
[`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py). Execute cada um a partir de
`03-GettingStarted/17-stateless-core/solution/<language>`:

| Linguagem | Pasta | Compilação | Teste de transcrição | Execute aqui |
| --- | --- | --- | --- | --- |
| Python | `python` | `python -m pip install -r requirements.txt` | `python -W error ..\..\test_transcript.py -- python -W error server.py` | Sim: `Ran 1 test`, `OK` |
| TypeScript | `typescript` | `npm ci` então `npm run build` | `python -W error ..\..\test_transcript.py -- node build\server.js` | Sim, com uma solução alternativa para stdio (veja abaixo) |
| C# | `dotnet` | `dotnet restore` então `dotnet build --no-restore` | `python -W error ..\..\test_transcript.py -- dotnet bin\Debug\net10.0\Stateless.dll` | Sim: `Ran 1 test`, `OK` |
| Java | `java` | `mvn -B -ntp clean verify` | `python -W error ..\..\test_transcript.py -- java -jar target\server.jar` | Sim: `Ran 1 test`, `OK` |
| Rust | `rust` | `cargo build --locked` | `python -W error ..\..\test_transcript.py -- target\debug\server` | Sim: `Ran 1 test`, `OK` |

Os comandos usam caminhos do Windows. No macOS ou Linux, use barras normais.
A CI de exemplo executa a mesma transcrição nas cinco linguagens.

A transcrição encontrou um desvio no SDK. O `serveStdio`
do SDK TypeScript 2.4.0 deixa de verificar a versão do protocolo após a primeira solicitação moderna, então uma
versão sem suporte chegou ao servidor em vez de retornar `-32022`. A
solução para TypeScript adiciona uma verificação identificada por solicitação. O
[cartão de TypeScript](cards/typescript.md#known-issue-sdk-240-stdio-checks-the-version-only-while-opening)
explica isso.

A [matriz de recursos](capability-matrix.md) lista, para cada recurso e
linguagem, o teste que o comprova, os casos que devem ser
sem suporte e o motivo pelo qual uma célula está como UNVERIFIED.

A [observação remota datada](remote-observations/README.md) mostra
por que essa distinção importa: em 5 de dezembro, o Microsoft Learn recusou a
descoberta moderna, enquanto uma conexão legada selecionada separadamente negociou 2025-06-18.
As capturas não alteram a meta de julho do curso. O laboratório normal permanece offline.

## Níveis e ferramentas respondem a perguntas diferentes

- **Níveis dos SDKs.** Na [lista de SDKs](https://modelcontextprotocol.io/docs/sdk),
  Rust e Ruby são Tier 1, e Java é Tier 2. Um nível não garante
  suporte a extensões: a [página de níveis dos SDKs](https://modelcontextprotocol.io/community/sdk-tiers)
  afirma que extensões como Tasks "não são obrigatórias para nenhum nível".
- **Três verificações, três perguntas.** A restauração de um pacote responde: "As
  versões fixadas são resolvidas?" Um sucesso no [Inspector 2.18.0](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0)
  responde: "Este servidor respondeu a este cliente específico?" Um
  [cenário de conformidade upstream](https://github.com/modelcontextprotocol/conformance)
  aprovado responde: "O servidor se comporta conforme o esperado nesse cenário?"
  A versão v0.1.16 de Conformance foi publicada em 2026-03-27, antes da
  revisão 2026-07-28, então verifique se um cenário abrange a revisão desejada. Nenhuma
  das três verificações informa qual revisão uma conexão específica usou. O rastreamento
  informa.

## Execute o laboratório

Em [`solution/python`](solution/python/README.md), instale o SDK fixado
e teste primeiro um par moderno e depois um legado:

```powershell
python -m pip install -r requirements.txt
python -W error probe_client.py --peer modern
python -W error probe_client.py --peer legacy
python -W error probe_client.py --peer legacy --allow-legacy
```

Saída esperada:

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

O segundo comando termina com o código 1, de propósito. A
[solução para Python](solution/python/README.md) lista os outros pares: um silencioso,
um com dados inválidos e um que recusa com um erro de permissão.

## Verificação

Em `solution/python`, execute:

```powershell
python -W error -m unittest -v test_migration
```

Espere `Ran 25 tests` e `OK`. O conjunto de testes não precisa de rede, e os testes
que aguardam um par silencioso passam após um tempo limite de 0,5 segundo, em vez de ficarem esperando. Ele
também verifica que:

- Os rastreamentos confirmados de antes, depois e fallback comprovam 2025-11-25,
  2026-07-28 e um fallback intencional, e uma nova captura corresponde a eles
  (`test_committed_traces_prove_old_and_new`,
  `test_fresh_captures_match_the_committed_traces`).
- O SDK 2.3.0 rejeita uma `x-mcp-header` anotação em um `float` parâmetro quando
  você registra a ferramenta (`test_x_mcp_header_is_validated_at_registration`).
  A [especificação de ferramentas](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
  permite a anotação apenas em parâmetros inteiros, de string e booleanos.

O [README da solução para Python](solution/python/README.md#verify) relaciona os 25
testes ao que eles comprovam.

## Origem das fontes

- Especificação 2026-07-28:
  [compatibilidade retroativa de stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility),
  [compatibilidade retroativa de Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility),
  [versionamento](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning),
  [ciclo de vida](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle),
  [`server/discover`](https://modelcontextprotocol.io/specification/2026-07-28/server/discover),
  [ferramentas](https://modelcontextprotocol.io/specification/2026-07-28/server/tools),
  e o [registro de alterações](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
- `modelcontextprotocol/python-sdk@v2.3.0`: `src/mcp/client/client.py`,
  `src/mcp/client/_probe.py`, `src/mcp/client/session.py`, e
  `src/mcp/server/mcpserver/tools/base.py`. As
  [notas de versão v2.3.0](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)
  descrevem a validação no momento do `x-mcp-header` registro (#3620).
- As fontes de TypeScript, C#, Java, Rust, Go e Ruby estão listadas em cada
  [cartão](#language-deltas).
- Os pares congelados em `solution/python` usam apenas a biblioteca padrão para
  os bytes enviados pela conexão, portanto um upgrade do SDK não pode alterar o que eles enviam.

Voltar ao [percurso de aprendizagem do módulo](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->