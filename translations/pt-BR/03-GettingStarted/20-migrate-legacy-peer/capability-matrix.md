# Matriz de capacidades: o que cada linguagem comprova

Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Esta página mostra quais `2026-07-28` comportamentos do MCP este curso comprova em cada
linguagem e como. Cada célula é uma destas opções:

- **Testado**: um teste no CI de exemplo exercita o comportamento e falha pelo
  motivo correto. A célula identifica o teste.
- **Não compatível, como esperado**: o SDK fixado não oferece o recurso. Esse é um
  limite conhecido, não uma falha.
- **Não implementado**: o curso não tem um exemplo para este par. A célula informa o
  motivo.
- **NÃO VERIFICADO**: há um exemplo ou trecho de código, mas nenhum teste neste repositório
  executa o comportamento. A célula informa o motivo.

Go é apenas uma coluna de referência. O curso não tem uma trilha de Go, então nenhuma célula de Go é
avaliada. Consulte as [notas de referência de Go e Ruby](cards/reference-go-ruby.md).

Última verificação em 2026-12-05, com base nas versões fixadas em [AGENTS.md](../../AGENTS.md):
Python `mcp` 2.3.0, TypeScript 2.4.0 com adaptador Node 2.1.2, C# 2.4.1, Java
2.2.0 e Rust `rmcp` 3.12.1. Todas as células "Testado" foram aprovadas em uma execução local do CI de exemplo
em 2026-12-04 e 2026-12-05.

> [!IMPORTANT]
> Esta matriz não garante todas as células. A API moderna do Java 2.2.0 não oferece suporte a Tasks
> dois endpoints hospedados do Foundry não atestam uma revisão de protocolo, e o
> curso não tem um módulo Go. Refaça a linha de base desta página apenas em relação a uma revisão MCP estável
> marcada.

## Protocolo principal

| Comportamento | Python | TypeScript | C# | Java | Rust | Go (referência) |
| --- | --- | --- | --- | --- | --- | --- |
| Transcrição de protocolo compartilhada em nove etapas: descoberta, `_meta`, `-32022`, `tools/list` como primeira solicitação moderna, identidade opcional | Testado: [`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py) com `solution/python` | Testado: `npm test` executa `test_transcript.py` com `solution/typescript` | Testado: `test_transcript.py` com `solution/dotnet` | Testado: `test_transcript.py` com `solution/java` | Testado: `test_transcript.py` com `solution/rust` | Apenas referência |
| Identificadores sem estado vinculados ao chamador entre réplicas (M1) | Testado: [`17 test_protocol.py`](../../../../03-GettingStarted/17-stateless-core/test_protocol.py) `test_http_two_replicas_and_boundaries` | Testado: o mesmo script por meio de `npm test` | Testado: o mesmo script contra `solution/dotnet` | Testado: `StatelessServerTest.handleIsBoundToTheCallerAcrossReplicas` | Testado: `tests/wire.rs` `http_gateway_spreads_calls_and_binds_handles_to_callers` | Apenas referência |
| Verificação de versão por solicitação em stdio (M2) | Testado: `17 test_protocol.py` | Testado, com uma solução alternativa identificada: o SDK 2.4.0 `serveStdio` verifica apenas a primeira solicitação. Consulte o [guia de TypeScript](cards/typescript.md#known-issue-sdk-240-stdio-checks-the-version-only-while-opening). | Testado: `17 test_protocol.py` | Testado: `17 test_protocol.py` | Testado: `17 test_protocol.py` | Apenas referência |
| O cliente SDK fixa a revisão (`ProtocolVersion`, saída estruturada anulável, conteúdo anotado) | Testado: [`test_migration.py`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) `test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` | Testado: [`protocol.test.mjs`](../../../../03-GettingStarted/tests/javascript/protocol.test.mjs) | Testado: [`SdkContractSmoke.cs`](../../../../03-GettingStarted/tests/dotnet/SdkContractSmoke.cs) `ProtocolVersionPinAsync`, `NullableStructuredOutputAsync`, `AnnotatedContentAsync` | NÃO VERIFICADO: o guia de Java mostra o cliente moderno, mas apenas o servidor e o cliente URL têm testes | Testado: `tests/wire.rs` `stdio_client_discovers_and_completes_the_flow` | Apenas referência |
| Fallback para peer antigo, proteção contra downgrade silencioso, não compatível versus falha (lição 3.20) | Testado: [`test_migration.py`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py), 25 testes, incluindo verificações datadas de evidências remotas | Testado: [`solution/typescript`](solution/typescript/README.md), 30 `node --test` casos, incluindo um erro de permissão que nunca faz downgrade e uma resposta inválida `structuredContent` | Testado: [`solution/csharp`](solution/csharp/README.md) `SelfTest.cs`, 7 verificações; o SDK faz fallback diante de um erro de sondagem em stdio `-32010` por isso, o wrapper do laboratório o recusa | Testado: [`solution/java`](solution/java/README.md), 19 testes JUnit na API moderna do SDK 2.2.0; não há fallback automático, então o downgrade é uma opção explícita e um cliente estrito falha claramente | Testado: [`solution/rust`](solution/rust/README.md), 13 `cargo test` casos; `Discover` recusa `-32010`, `Auto` faz fallback | Apenas referência |
| Conformidade upstream, `0.2.0-alpha.12` em `c37eec8` | Testado: 32 cenários obrigatórios do cliente SDK e controles negativos para ambos os papéis em [`conformance.yml`](../../../../.github/workflows/conformance.yml). O fixture de referência passa em 37/37 cenários obrigatórios do servidor sem uma linha de base; isso não certifica o servidor canônico da cesta, que mantém 29 verificações rotuladas `not implemented in lesson scope`. [Um mock do harness do cliente é explicitamente legado](../../.github/conformance/README.md#sdk-client-and-negative-client) | Não implementado: por projeto, há apenas uma linguagem canônica | Não implementado: por projeto, há apenas uma linguagem canônica | Não implementado: por projeto, há apenas uma linguagem canônica | Não implementado: por projeto, há apenas uma linguagem canônica | Apenas referência |

## Padrões de interação

| Comportamento | Python | TypeScript | C# | Java | Rust | Go (referência) |
| --- | --- | --- | --- | --- | --- | --- |
| MRTR `input_required`, ID de solicitação novo, estado opaco vinculado (M7) | Testado: [`18 test_protocol.py`](../../../../03-GettingStarted/18-multi-round-trip/test_protocol.py) | Testado: `npm test` executa `18 test_protocol.py` | Testado: `18 test_protocol.py` contra `solution/dotnet` | Não implementado: o exemplo Java 3.18 é apenas um cliente no modo URL | Não implementado: não há exemplo em Rust 3.18; o [guia de Rust](cards/rust.md) identifica os tipos de resposta compatíveis com MRTR | Apenas referência |
| Desconhecido `resultType` rejeitado; ausência significa conclusão apenas para peers anteriores (M8) | Testado: [`test_result_type.py`](../../../../03-GettingStarted/18-multi-round-trip/solution/python/test_result_type.py) | Não implementado | Não implementado | Testado: [`parity_check.py`](../../../../03-GettingStarted/18-multi-round-trip/solution/java/parity_check.py) reescreve uma `resultType` | Não implementado | Apenas referência |
| Elicitação no modo URL: destino exato, consentimento, sem busca antecipada, nova tentativa para obter o resultado (m11) | Testado: [`test_url_mode.py`](../../../../03-GettingStarted/18-multi-round-trip/solution/python/test_url_mode.py) | Não implementado | Não implementado | Testado (paridade do cliente): `UrlClientTest` e `parity_check.py` | Não implementado | Apenas referência |
| `subscriptions/listen`: confirmação, filtro, nova escuta, sem repetição; progresso no fluxo da chamada (M4, M9) | Testado: [`test_subscriptions.py`](../../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) | Não implementado: o resumo solicita TS ou Python | Não implementado | Não implementado | Não implementado | Apenas referência |
| Cache privado entre contextos de autorização; `listChanged` invalida uma vez (m5) | Testado: [`test_caching.py`](../../../../04-PracticalImplementation/samples/python/tests/test_caching.py) | Testado: [`cache.test.ts`](../../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) | Não implementado | Não implementado | Não implementado | Apenas referência |

## Extensões

| Comportamento | Python | TypeScript | C# | Java | Rust | Go (referência) |
| --- | --- | --- | --- | --- | --- | --- |
| MCP Apps (Estável) com alternativa em texto | Não implementado | Testado: [`server.test.mjs`](../../../../03-GettingStarted/15-mcp-apps/code/typescript/my-app/server.test.mjs) | Não implementado | Não implementado | Não implementado | Apenas referência |
| Tasks (Beta): opcional, consultar, `tasks/update`, cancelar, vinculação ao chamador, reiniciar (M6) | Testado: [`test_tasks.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py) | Não implementado | Testado: [`SelfTest.cs`](../../../../05-AdvancedTopics/mcp-tasks/solution/csharp/SelfTest.cs) com `ModelContextProtocol.Extensions.Tasks` | Não compatível, como esperado: a API moderna do SDK Java 2.2.0 não oferece suporte a Tasks | Não implementado | Apenas referência |
| Negociação da extensão com e sem a extensão (m1) | Testado: `test_tasks.py` `test_without_opt_in_same_call_returns_complete_result_and_creates_no_task`; [`test_events.py`](../../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/test_events.py) `test_core_is_unchanged_when_the_extension_is_not_offered` | Não implementado | Testado: `SelfTest.cs` | Não compatível, como esperado: nenhum exercício de extensão em Java | Não implementado | Apenas referência |
| Eventos (Beta) opcional | Testado: `test_events.py` | Não implementado | Não implementado | Não implementado | Não implementado | Apenas referência |
| Autorização gerenciada pela empresa e credenciais do cliente (Estável) | Testado: [`test_enterprise_auth.py`](../../../../05-AdvancedTopics/mcp-enterprise-auth/solution/python/test_enterprise_auth.py) | Testado: [`enterprise-auth.test.ts`](../../../../05-AdvancedTopics/mcp-enterprise-auth/solution/typescript/test/enterprise-auth.test.ts), apenas o contrato principal | Não implementado | Não implementado | Não implementado | Apenas referência |

## Transporte, gateway e autorização

| Comportamento | Python | TypeScript | C# | Java | Rust | Go (referência) |
| --- | --- | --- | --- | --- | --- | --- |
| `Mcp-Method`, `Mcp-Name`, `Mcp-Param-*` correspondem ao corpo; `400` com `-32020` (m4) | Testado: [`test_gateway.py`](../../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py) | Testado: [`gateway.test.ts`](../../../../05-AdvancedTopics/mcp-gateway-policy/solution/typescript/test/gateway.test.ts) | Não implementado | Não implementado | Não implementado | Apenas referência |
| Cabeçalhos projetados nunca autorizam; negação de escopo e elevação de acesso | Testado: `test_gateway.py` | Testado: `gateway.test.ts` | Não implementado | Não implementado | Não implementado | Apenas referência |
| Contexto de rastreamento W3C ao longo do salto (m2) | Testado: `test_gateway.py`; [`test_two_replicas.py`](../../../../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python/test_two_replicas.py) | Testado: `gateway.test.ts` | Não implementado | Não implementado | Não implementado | Apenas referência |
| RFC 9207 `iss` verificação antes da solicitação do token (m7) | Testado: `test_gateway.py` testes de elevação de acesso; `test_enterprise_auth.py` | Testado: [`flow.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/flow.test.ts); `enterprise-auth.test.ts` `rejects an iss mismatch before any token request` | Não implementado | Não implementado | Não implementado | Apenas referência |
| CIMD primeiro, DCR como fallback de compatibilidade (D4, m8) | Testado: `test_enterprise_auth.py` testes de registro | Testado: [`registration.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/registration.test.ts), [`dcr.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/dcr.test.ts) | Não implementado | Não implementado | Não implementado | Apenas referência |

## Observações remotas

Em **2026-12-05 às 01:47 UTC**, Python `mcp==2.3.0` observou o endpoint público do Microsoft
Learn. As [capturas datadas e a reprodução](remote-observations/README.md)
distinguem uma sondagem moderna malsucedida de uma conexão legada selecionada explicitamente.

| Comportamento remoto | Evidências e status |
| --- | --- |
| Julho `server/discover` | Observado como não compatível: HTTP 200 continha `-32601`. O cliente estrito recusou o downgrade; o suporte em julho não foi estabelecido. |
| Inicialização legada e listagem do catálogo | Observado: uma conexão separada negociou **2025-06-18** e listou três ferramentas públicas. Nenhuma ferramenta foi chamada. |
| Autorização, assinaturas, extensões e execução de ferramentas | NÃO VERIFICADO: apenas metadados; os recursos anunciados não foram exercitados. |
| Endpoints hospedados do Foundry Toolbox | NÃO VERIFICADO: nenhum endpoint de projeto ou credencial foi usado. [3.16](../16-foundry-toolbox/README.md) e [ferramenta Foundry 5.x](../../05-AdvancedTopics/mcp-foundry-toolbox/README.md) mantêm suas ressalvas; seus clientes usam fixtures locais no CI. |
| Inspector, VS Code e outros hosts interativos | NÃO VERIFICADO por esta observação: ela usa o cliente do SDK Python, não esses hosts. |

As verificações locais `RemoteObservationTests` verificam essas capturas sem estabelecer contato com
Microsoft Learn, incluindo uma afirmação negativa que não comprova o suporte de julho
suporte. Um endpoint hospedado pode mudar independentemente de seu SDK ou destes
snapshots; não transforme uma observação em garantia de protocolo.

## Como atualizar esta página

1. Adicione ou altere uma célula somente com um teste executado pela CI de exemplo, ou com um motivo declarado
   UNVERIFIED.
2. Registre a data e as versões fixadas do SDK que você verificou.
3. Se um SDK adicionar um recurso que era **Esperado como sem suporte**, altere a célula
   somente depois que um teste passar.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->