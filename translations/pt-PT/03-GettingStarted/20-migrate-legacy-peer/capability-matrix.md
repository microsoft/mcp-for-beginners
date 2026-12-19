# Matriz de capacidades: o que cada linguagem comprova

Esta lição destina-se à [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Esta página mostra que comportamentos do MCP `2026-07-28` este curso comprova em cada
linguagem e de que forma. Cada célula corresponde a um dos seguintes casos:

- **Testado**: um teste na CI de exemplo exercita o comportamento e falha pela
  razão esperada. A célula indica o teste.
- **Não suportado como esperado**: o SDK fixado não disponibiliza a funcionalidade. Este é um
  limite conhecido, não uma falha.
- **Não implementado**: o curso não tem um exemplo para este par. A célula indica o
  motivo.
- **NÃO VERIFICADO**: há um exemplo ou fragmento de código, mas nenhum teste neste repositório
  executa o comportamento. A célula indica o motivo.

Go é apenas uma coluna de referência. O curso não tem um percurso de Go, pelo que nenhuma célula Go é
avaliada. Consulte as [notas de referência de Go e Ruby](cards/reference-go-ruby.md).

Última verificação em 2026-12-05 com base nas versões fixadas em [AGENTS.md](../../AGENTS.md):
Python `mcp` 2.3.0, TypeScript 2.4.0 com o adaptador Node 2.1.2, C# 2.4.1, Java
2.2.0 e Rust `rmcp` 3.12.1. Todas as células «Testado» passaram numa execução local de CI de exemplo
em 2026-12-04 e 2026-12-05.

> [!IMPORTANT]
> Esta matriz não garante todas as células. A API moderna do Java 2.2.0 não tem suporte para Tasks,
> dois pontos finais Foundry alojados não atestam uma revisão do protocolo e o
> curso não tem um módulo Go. Reavalie esta página apenas com base numa revisão estável
> do MCP identificada por uma etiqueta.

## Protocolo principal

| Comportamento | Python | TypeScript | C# | Java | Rust | Go (referência) |
| --- | --- | --- | --- | --- | --- | --- |
| Transcrição partilhada do protocolo em nove etapas: descoberta, `_meta`, `-32022`, `tools/list` como primeiro pedido moderno, identidade opcional | Testado: [`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py) com `solution/python` | Testado: `npm test` executa `test_transcript.py` com `solution/typescript` | Testado: `test_transcript.py` com `solution/dotnet` | Testado: `test_transcript.py` com `solution/java` | Testado: `test_transcript.py` com `solution/rust` | Apenas referência |
| Identificadores sem estado associados ao chamador entre réplicas (M1) | Testado: [`17 test_protocol.py`](../../../../03-GettingStarted/17-stateless-core/test_protocol.py) `test_http_two_replicas_and_boundaries` | Testado: o mesmo script através de `npm test` | Testado: o mesmo script com `solution/dotnet` | Testado: `StatelessServerTest.handleIsBoundToTheCallerAcrossReplicas` | Testado: `tests/wire.rs` `http_gateway_spreads_calls_and_binds_handles_to_callers` | Apenas referência |
| Verificação da versão por pedido em stdio (M2) | Testado: `17 test_protocol.py` | Testado, com uma solução alternativa identificada: o SDK 2.4.0 `serveStdio` verifica apenas o primeiro pedido. Consulte o [cartão de TypeScript](cards/typescript.md#known-issue-sdk-240-stdio-checks-the-version-only-while-opening). | Testado: `17 test_protocol.py` | Testado: `17 test_protocol.py` | Testado: `17 test_protocol.py` | Apenas referência |
| O cliente do SDK fixa a revisão (`ProtocolVersion`, saída estruturada anulável, conteúdo anotado) | Testado: [`test_migration.py`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) `test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` | Testado: [`protocol.test.mjs`](../../../../03-GettingStarted/tests/javascript/protocol.test.mjs) | Testado: [`SdkContractSmoke.cs`](../../../../03-GettingStarted/tests/dotnet/SdkContractSmoke.cs) `ProtocolVersionPinAsync`, `NullableStructuredOutputAsync`, `AnnotatedContentAsync` | NÃO VERIFICADO: o cartão de Java mostra o cliente moderno, mas só existem testes para o servidor e o cliente URL | Testado: `tests/wire.rs` `stdio_client_discovers_and_completes_the_flow` | Apenas referência |
| Alternativa para pares antigos, proteção contra redução silenciosa, não suportado versus falhado (lição 3.20) | Testado: [`test_migration.py`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py), 25 testes, incluindo verificações datadas de evidências remotas | Testado: [`solution/typescript`](solution/typescript/README.md), 30 `node --test` casos, incluindo um erro de permissão que nunca reduz a versão e um `structuredContent` | Testado: [`solution/csharp`](solution/csharp/README.md) `SelfTest.cs`, 7 verificações; o SDK recorre à alternativa em caso de erro na `-32010` sondagem stdio, pelo que o wrapper do laboratório recusa essa opção | Testado: [`solution/java`](solution/java/README.md), 19 testes JUnit na API moderna do SDK 2.2.0; não há alternativa automática, por isso a redução é uma opção explícita e um cliente estrito falha claramente | Testado: [`solution/rust`](solution/rust/README.md), 13 `cargo test` casos; `Discover` recusa `-32010`, `Auto` recorre à alternativa | Apenas referência |
| Conformidade a montante, `0.2.0-alpha.12` em `c37eec8` | Testado: 32 cenários obrigatórios do cliente do SDK e controlos negativos para ambos os papéis em [`conformance.yml`](../../../../.github/workflows/conformance.yml). O conjunto de referência passa 37/37 cenários obrigatórios do servidor sem linha de base; isto não certifica o servidor canónico do conjunto de testes, que mantém 29 verificações identificadas como `not implemented in lesson scope`. [Um mock do harness do cliente é explicitamente legado](../../.github/conformance/README.md#sdk-client-and-negative-client) | Não implementado: apenas uma linguagem canónica, por conceção | Não implementado: apenas uma linguagem canónica, por conceção | Não implementado: apenas uma linguagem canónica, por conceção | Não implementado: apenas uma linguagem canónica, por conceção | Apenas referência |

## Padrões de interação

| Comportamento | Python | TypeScript | C# | Java | Rust | Go (referência) |
| --- | --- | --- | --- | --- | --- | --- |
| MRTR `input_required`, ID de pedido novo, estado opaco associado (M7) | Testado: [`18 test_protocol.py`](../../../../03-GettingStarted/18-multi-round-trip/test_protocol.py) | Testado: `npm test` executa `18 test_protocol.py` | Testado: `18 test_protocol.py` com `solution/dotnet` | Não implementado: o exemplo Java 3.18 é apenas um cliente em modo URL | Não implementado: não há exemplo Rust 3.18; o [cartão de Rust](cards/rust.md) indica os tipos de resposta compatíveis com MRTR | Apenas referência |
| Desconhecido `resultType` rejeitado; a ausência significa concluído apenas para pares anteriores (M8) | Testado: [`test_result_type.py`](../../../../03-GettingStarted/18-multi-round-trip/solution/python/test_result_type.py) | Não implementado | Não implementado | Testado: [`parity_check.py`](../../../../03-GettingStarted/18-multi-round-trip/solution/java/parity_check.py) reescreve um `resultType` | Não implementado | Apenas referência |
| Solicitação em modo URL: destino exato, consentimento, sem pré-carregamento, nova tentativa para obter o resultado (m11) | Testado: [`test_url_mode.py`](../../../../03-GettingStarted/18-multi-round-trip/solution/python/test_url_mode.py) | Não implementado | Não implementado | Testado (paridade do cliente): `UrlClientTest` e `parity_check.py` | Não implementado | Apenas referência |
| `subscriptions/listen`: confirmação, filtro, voltar a escutar, sem repetição; progresso no fluxo da chamada (M4, M9) | Testado: [`test_subscriptions.py`](../../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) | Não implementado: o pedido especifica TS ou Python | Não implementado | Não implementado | Não implementado | Apenas referência |
| Cache privado entre contextos de autorização; `listChanged` invalida uma vez (m5) | Testado: [`test_caching.py`](../../../../04-PracticalImplementation/samples/python/tests/test_caching.py) | Testado: [`cache.test.ts`](../../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) | Não implementado | Não implementado | Não implementado | Apenas referência |

## Extensões

| Comportamento | Python | TypeScript | C# | Java | Rust | Go (referência) |
| --- | --- | --- | --- | --- | --- | --- |
| MCP Apps (Estável) com alternativa em texto | Não implementado | Testado: [`server.test.mjs`](../../../../03-GettingStarted/15-mcp-apps/code/typescript/my-app/server.test.mjs) | Não implementado | Não implementado | Não implementado | Apenas referência |
| Tasks (Beta): adesão opcional, sondagem, `tasks/update`, cancelamento, associação ao chamador, reinício (M6) | Testado: [`test_tasks.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py) | Não implementado | Testado: [`SelfTest.cs`](../../../../05-AdvancedTopics/mcp-tasks/solution/csharp/SelfTest.cs) com `ModelContextProtocol.Extensions.Tasks` | Não suportado como esperado: a API moderna do SDK Java 2.2.0 não tem suporte para Tasks | Não implementado | Apenas referência |
| Negociação da extensão com e sem a extensão (m1) | Testado: `test_tasks.py` `test_without_opt_in_same_call_returns_complete_result_and_creates_no_task`; [`test_events.py`](../../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/test_events.py) `test_core_is_unchanged_when_the_extension_is_not_offered` | Não implementado | Testado: `SelfTest.cs` | Não suportado como esperado: nenhum exercício de extensão Java | Não implementado | Apenas referência |
| Eventos (Beta) opcional | Testado: `test_events.py` | Não implementado | Não implementado | Não implementado | Não implementado | Apenas referência |
| Autorização gerida pela empresa e credenciais de cliente (Estável) | Testado: [`test_enterprise_auth.py`](../../../../05-AdvancedTopics/mcp-enterprise-auth/solution/python/test_enterprise_auth.py) | Testado: [`enterprise-auth.test.ts`](../../../../05-AdvancedTopics/mcp-enterprise-auth/solution/typescript/test/enterprise-auth.test.ts), apenas contrato principal | Não implementado | Não implementado | Não implementado | Apenas referência |

## Transporte, gateway e autorização

| Comportamento | Python | TypeScript | C# | Java | Rust | Go (referência) |
| --- | --- | --- | --- | --- | --- | --- |
| `Mcp-Method`, `Mcp-Name`, `Mcp-Param-*` correspondem ao corpo; `400` com `-32020` (m4) | Testado: [`test_gateway.py`](../../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py) | Testado: [`gateway.test.ts`](../../../../05-AdvancedTopics/mcp-gateway-policy/solution/typescript/test/gateway.test.ts) | Não implementado | Não implementado | Não implementado | Apenas referência |
| Os cabeçalhos projetados nunca autorizam; recusa de âmbito e elevação de privilégio | Testado: `test_gateway.py` | Testado: `gateway.test.ts` | Não implementado | Não implementado | Não implementado | Apenas referência |
| Contexto de rastreio W3C ao longo do salto (m2) | Testado: `test_gateway.py`; [`test_two_replicas.py`](../../../../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python/test_two_replicas.py) | Testado: `gateway.test.ts` | Não implementado | Não implementado | Não implementado | Apenas referência |
| RFC 9207 `iss` verificação antes do pedido do token (m7) | Testado: `test_gateway.py` testes de elevação de privilégio; `test_enterprise_auth.py` | Testado: [`flow.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/flow.test.ts); `enterprise-auth.test.ts` `rejects an iss mismatch before any token request` | Não implementado | Não implementado | Não implementado | Apenas referência |
| CIMD primeiro, DCR como alternativa de compatibilidade (D4, m8) | Testado: `test_enterprise_auth.py` testes de registo | Testado: [`registration.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/registration.test.ts), [`dcr.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/dcr.test.ts) | Não implementado | Não implementado | Não implementado | Apenas referência |

## Observações remotas

Em **2026-12-05 às 01:47 UTC**, Python `mcp==2.3.0` observou o ponto final público Microsoft
Learn. As [capturas datadas e a reprodução](remote-observations/README.md)
distinguem uma sondagem moderna falhada de uma ligação legada selecionada explicitamente.

| Comportamento remoto | Evidências e estado |
| --- | --- |
| Julho `server/discover` | Observou-se que não era suportado: HTTP 200 continha `-32601`. O cliente estrito recusou uma redução de versão; não foi comprovado o suporte em julho. |
| Inicialização legada e listagem do catálogo | Observado: uma ligação separada negociou **2025-06-18** e listou três ferramentas públicas. Nenhuma ferramenta foi invocada. |
| Autorização, subscrições, extensões e execução de ferramentas | NÃO VERIFICADO: apenas metadados; as capacidades anunciadas não foram exercitadas. |
| Pontos finais alojados do Foundry Toolbox | NÃO VERIFICADO: não foram utilizados pontos finais de projeto nem credenciais. [3.16](../16-foundry-toolbox/README.md) e [Foundry Toolbox 5.x](../../05-AdvancedTopics/mcp-foundry-toolbox/README.md) mantêm as respetivas ressalvas; os seus clientes utilizam dados de teste locais na CI. |
| Inspector, VS Code e outros anfitriões interativos | NÃO VERIFICADO por esta observação: utiliza o cliente do SDK Python, não esses anfitriões. |

O comando local `RemoteObservationTests` verifica estas capturas sem estabelecer contacto
Microsoft Learn, incluindo uma afirmação negativa que não comprova o suporte no mês de
julho. Um endpoint alojado pode mudar independentemente do seu SDK ou destes
instantâneos; não transforme uma observação numa garantia do protocolo.

## Como atualizar esta página

1. Adicione ou altere uma célula apenas se existir um teste executado pela CI de exemplo, ou indique um motivo
   UNVERIFIED.
2. Registe a data e as versões fixadas do SDK que verificou.
3. Se um SDK adicionar uma funcionalidade que era **prevista como não suportada**, , altere a célula
   apenas depois de um teste passar.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->