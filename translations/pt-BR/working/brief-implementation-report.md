# Relatório de implementação da lacuna de produção

Esta lição tem como alvo a [especificação MCP de 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Data do relatório:** 2026-12-05.
**Brief:** "MCP para iniciantes: onde o curso atual não chega à produção",
auditado em `063e064` com base na revisão estável de 2026-07-28.
**Base da branch:** `063e06425d9eebc2074ab2c85810ecd13ea32140`.
**Escopo:** Fontes em inglês nos módulos 00–12, documentos raiz e CI. Nenhum arquivo em
`translations/` ou `translated_images/` foi editado.

> [!NOTE]
> Este relatório substitui as declarações de lacunas em aberto em
> [o inventário de migração de 2026-07-28](mcp-2026-07-28-migration.md) quando os dois
> divergem. Esse inventário é mantido inalterado como histórico de auditoria datado.

## Como interpretar os resultados

**A barreira ausente do cliente/servidor agora está implementada.** A conciliação do plano
em 5 de dezembro constatou que a barreira original testava apenas servidores. O acompanhamento
adiciona os 32 cenários obrigatórios do cliente upstream e um cliente negativo, com
as evidências mantidas. As 36 linhas da matriz estão OK segundo os critérios do/fixture
didático abaixo, não são uma certificação de prontidão para produção. Cinco falhas canônicas do
servidor foram corrigidas; **29 continuam explicitamente marcadas como não
implementadas no escopo da lição**.

- **Testado** significa que um teste incluído no repositório exercita o comportamento e passou no
  ambiente abaixo.
- **Ensinado** significa que uma lição explica a regra, mas nenhum exemplo do curso tem uma
  interface executável para ela. O motivo é informado.
- **NÃO VERIFICADO** significa que uma verificação não foi executada, com o motivo indicado.
- Um status OK na matriz de lacunas significa que a ação recomendada pelo brief foi
  realizada e que seu fixture ou teste passou. Isso não certifica todas as
  implementações do curso.

## Ambiente

| Ferramenta | Versão usada | Alvo do repositório |
| --- | --- | --- |
| Python | 3.13.14 | 3.13.17 (não disponível na máquina de build; NÃO VERIFICADO no patch exato) |
| `mcp` (SDK do Python) | 2.3.0 | 2.3.0 |
| pytest | 9.2.0 | 9.2.0 |
| Node.js | 26.14.0 | 26.14.0 |
| SDK do .NET | 10.0.404 | 10.0.404 |
| `ModelContextProtocol` (C#) | 2.4.1 | 2.4.1 |
| Java (Temurin) / Maven | 25.0.5.1 / 3.9.11 | 25.0.5.1+2 |
| Rust (`rustc`, `cargo`) / `rmcp` | 1.100.1 / 3.12.1 | 1.100.1 / 3.12.1 |
| Conformidade upstream | `@modelcontextprotocol/conformance@0.2.0-alpha.12` em `c37eec8` | Consulte [a fixação de conformidade](#open-decisions-and-defaults) |

Todas as execuções locais foram feitas no Windows 11. As restaurações de pacotes usaram um espelho interno, portanto uma
restauração pública do npm ou do PyPI NÃO FOI VERIFICADA.

O ambiente local acima é distinto das
[execuções observadas do GitHub Actions](#observed-github-actions). As
[observações remotas datadas](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md)
usaram o mesmo cliente Python, sem credenciais nem chamadas de ferramentas.

## Reprodução da seção 10

| Comando | Resultado |
| --- | --- |
| `python ./03-GettingStarted/17-stateless-core/test_protocol.py -- python ./03-GettingStarted/17-stateless-core/solution/python/server.py` | 5 testes OK, incluindo aceitação de Origin do localhost/127.0.0.1 e rejeição de Origin externo |
| `python ./03-GettingStarted/18-multi-round-trip/test_protocol.py -- python ./03-GettingStarted/18-multi-round-trip/solution/python/server.py` | 5 testes OK |
| `python -m pytest -q -p no:cacheprovider ./03-GettingStarted/samples/python/test_calculator.py ./03-GettingStarted/tests/python/test_mrtr.py` | 8 aprovados |
| `python -m pytest -q -p no:cacheprovider ./03-GettingStarted/tests/python/test_protocol.py` | 18 aprovados |
| `python -m pytest -q -p no:cacheprovider ./06-CommunityContributions/samples/python/test_csv_server.py` | 6 aprovados |

Todos os cinco comandos foram executados novamente em 5 de dezembro, após as alterações nas observações remotas.
Após a alteração de Origin para loopback, os testes de protocolo 3.17 e ambas as
execuções do servidor upstream foram repetidos: o servidor da lição tem 29 verificações conhecidas, 0 inesperadas e 0 obsoletas na
linha de base, e o fixture de referência passa nos 37 cenários obrigatórios
sem uma linha de base. A suíte de migração estendida passou separadamente em **25 testes,
21 subtestes**; e seus cinco testes de observação usam apenas loopback ou quadros congelados.

A sonda de prontidão HTTP 3.18 não expira mais durante uma primeira execução a frio. A correção
está em [`readiness.py`](../../../03-GettingStarted/18-multi-round-trip/readiness.py);
nenhuma asserção foi enfraquecida.

### CI de exemplo e suítes de linguagem

O executor de exemplos é [`samples_ci.py`](../../../.github/scripts/samples_ci.py), acionado
por [`samples.json`](../../../.github/samples.json). Os próprios testes unitários passam (55 OK,
incluindo a seleção da suíte de migração offline quando uma captura remota muda).
Estes são resultados por suíte, não uma taxa de aprovação do curso inteiro.

| Ecossistema | Resultado | Não executado, e motivo |
| --- | --- | --- |
| npm (TypeScript) | Aprovado | Nenhum |
| pip (Python) | Aprovado | `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit` NÃO VERIFICADO (requer o host do AI Toolkit). O comando da suíte do módulo 05 passa (33 aprovados), mas a instalação de CI NÃO FOI VERIFICADA porque o espelho está atrasado `openai==3.61.0`, uma fixação upstream do Dependabot |
| NuGet (.NET) | Aprovado | Nenhum |
| Maven (Java) | Aprovado | Nenhum |
| Cargo (Rust) | Aprovado | `03-llm-client` e o `06-http-streaming` servidor HTTP precisam de um compilador C para `ring`/`aws-lc-sys`; NÃO VERIFICADO nesta máquina |
| Conformidade upstream | Execuções locais de acompanhamento: os 32 cenários obrigatórios do cliente passam (402 verificações); os 37 cenários obrigatórios do servidor de fixture passam; ambos os controles negativos falham exatamente como esperado; servidor canônico tem 29 falhas conhecidas, 0 inesperadas e 0 obsoletas | O GitHub Actions anterior em `def2bac38` cobriu apenas servidores e 34 falhas canônicas; não atesta o acompanhamento |

Um `pytest` em `05-AdvancedTopics` costumava coletar as pastas dos laboratórios
recursivamente, onde `client.py` e `server.py` os nomes entram em conflito.
[`05-AdvancedTopics/pytest.ini`](../../../05-AdvancedTopics/pytest.ini) agora limita a coleta
à suíte do módulo, em conformidade com o comando de CI. Os laboratórios mantêm seus próprios
`unittest` comandos.

### GitHub Actions observado

A [execução de conformidade](https://github.com/microsoft/mcp-for-beginners/actions/runs/47464520711)
foi concluída com sucesso em **2026-12-05 às 01:58:02 UTC** para
`def2bac38bfe60a1c4e59e6d28f708eaef134846`. Os logs mostram:

- Servidor canônico: 34 falhas conhecidas na linha de base, 0 inesperadas, 0 obsoletas.
- Servidor de fixture: nenhuma verificação obrigatória falhou.
- Fixture negativo: código de saída 1 exatamente nas três verificações de versão esperadas.

A [execução de CI de exemplo](https://github.com/microsoft/mcp-for-beginners/actions/runs/47464520813)
para a mesma revisão foi concluída com sucesso em **2026-12-05 às 02:08:12 UTC**:
todos os **58 jobs** foram bem-sucedidos (seleção mais 57 jobs de exemplo). Isso inclui os
testes de autenticação TypeScript, drivers de wire, contratos Python/e .NET e suítes Java/e Rust.
O workflow foi executado em `ubuntu-24.04`; os cinco jobs de linguagem da lição 3.20, incluindo
os novos testes offline de observação remota, passaram. Estes são resultados de
jobs do workflow, não uma taxa de aprovação dos casos de teste do curso inteiro.

Essas execuções substituem as evidências anteriores em `da9ffd081`, incluindo a
ressalva anterior do relatório sobre a verificação pendente no Linux. Elas atestam apenas a revisão indicada;
nem um job na fila nem a aprovação de uma revisão anterior certificam um commit mais recente.

### Acompanhamento de conformidade, 5 de dezembro

A nova barreira do [cliente](../.github/conformance/README.md#sdk-client-and-negative-client)
não tem linha de base de falhas. Todos os 32 cenários obrigatórios passam, incluindo os
casos negativos de emissor, elevação de escopo, metadados, espelhamento de cabeçalhos e MRTR.
Sete cenários informativos adicionais são explicitamente incompatíveis com este
driver, e suas falhas upstream são mantidas separadamente.

O cliente com metadados ausentes falha somente em
`request-metadata:sep-2575-client-populates-meta`. Sete testes do executor cobrem
resultados ausentes, aprovações inesperadas e falhas incorretas. Dois testes com gateway real
cobrem o fluxo de assinatura corrigido e os metadados de identidade. Todos os cinco comandos da seção 10
mantêm as contagens de aprovação registradas após as alterações.

A linha de base canônica caiu de 34 para 29 após corrigir as respostas buffered de listen,
adicionar metadados de versão da réplica e permitir Origins somente de loopback
nas portas HTTP de linguagem 3.17.
Cada item restante está marcado como `not implemented in lesson scope`; o
exemplo de cesta com duas ferramentas não expõe esses recursos do fixture upstream.
Separadamente, o fixture de referência completo passa em todos os 37 cenários obrigatórios do servidor
sem uma linha de base. O resultado desse fixture não certifica o exemplo da lição.

O mock de `json-schema-ref-no-deref` cliente fixado exige um ciclo de vida mais antigo explicitamente
selecionado. Sua aprovação comprova o tratamento seguro, `$ref` não o suporte ao wire de julho
. O driver registra essa exceção junto com as demais evidências de wire.

## Matriz de lacunas atualizada

Cada linha mantém a redação do brief para a área. Os números de linha no brief se referem
ao commit auditado.

| Área da especificação | Antes | Agora | Evidências | Pendência ou bloqueador |
| --- | --- | --- | --- | --- |
| Envelope de solicitação moderno e erros de versão | OK | OK | Envelope anotado em [primeiro servidor](../03-GettingStarted/01-first-server/README.md); [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) verificações `-32022` com `supported`/`requested` | Nenhum |
| O cliente precisa descobrir primeiro? | INCORRETO | OK | [O Inspector](../03-GettingStarted/13-mcp-inspector/README.md) agora diz "este cliente descobre primeiro" e mostra duas primeiras solicitações válidas; [`test_transcript.py`](../../../03-GettingStarted/17-stateless-core/test_transcript.py) envia `tools/list` como a primeira solicitação moderna em cinco linguagens | Nenhum |
| Campos de identidade versus autenticação | INCONSISTENTE | OK | [Segurança](../02-Security/README.md) e [Conceitos básicos](../01-CoreConcepts/README.md) concordam: identidade é uma recomendação (SHOULD) e uma convenção do exemplo. [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py) `test_identity_comes_from_token_not_client_info_or_headers` | Nenhum |
| Compatibilidade de stdio e fallback | SUPERFICIAL | OK | Pares congelados na [lição 3.20](../03-GettingStarted/20-migrate-legacy-peer/README.md); [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) (25 testes, incluindo proteções para observações remotas) além das portas em TypeScript, C#, Rust e Java. Erros de permissão são mantidos separados do fallback | Observações remotas não certificam o suporte hospedado de julho |
| Sem sessões; identificadores emitidos pelo servidor | OK | OK | A expressão "Claim ticket" em [3.17](../03-GettingStarted/17-stateless-core/README.md); o identificador de A é negado a B em [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) | Nenhum |
| Cabeçalhos HTTP obrigatórios e GET obsoleto | OK | OK | Casos negativos de cabeçalho reutilizados em [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py), incluindo `test_tools_list_without_mcp_name_passes` | Nenhum |
| Espelhamento de parâmetros personalizados e política de gateway | SUPERFICIAL | OK | [Laboratório de gateway](../05-AdvancedTopics/mcp-gateway-policy/README.md): anotação não secreta `region`, válida/anotações inválidas, incompatibilidade do corpo; Python (44 testes) e [TypeScript](../../../05-AdvancedTopics/mcp-gateway-policy/solution/typescript/test/gateway.test.ts) (27) | A política opcional do APIM não é aplicada a um gateway ativo (NÃO VERIFICADO; não há recursos pagos) |
| Resposta SSE descartada, novas tentativas | SUPERFICIAL | OK | Testes de resposta descartada do gateway (um novo ID de solicitação não repete a gravação); [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py); [rastreios em tempo real](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | Os rastreios em tempo real usam transportes em memória |
| Assinaturas versus notificações de solicitação | SUPERFICIAL | OK | [Lição 3.19](../03-GettingStarted/19-subscriptions/README.md): confirmação, filtro, ID de assinatura, encerramento e nova escuta, `test_graceful_close_then_relisten_and_refetch`; [gravador de wire](../../../03-GettingStarted/19-subscriptions/solution/python/wire_recorder.py) | somente Python |
| Campos de cache e ordem estável das ferramentas | OK | OK | Verificações 3.17; [`test_tool_design.py`](../../../08-BestPractices/tool-design/solution/python/test_tool_design.py) | Nenhum |
| Cache privado, paginação, economia do cache de prompts | SUPERFICIAL | OK | [Laboratório de cache](../04-PracticalImplementation/caching/README.md); [`test_caching.py`](../../../04-PracticalImplementation/samples/python/tests/test_caching.py) (13: contagens a frio/a quente/e expiradas, cursores distintos, troca de chamador, uma `listChanged` invalidação, MRTR nunca armazenado em cache, estabilidade do prefixo do prompt medida separadamente); [Porta em TypeScript](../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) (8) | A estabilidade do prefixo do prompt é medida em bytes, não em acertos de cache do provedor |
| Erros de recursos e reservados | OK | OK | Referência rápida de erros em [no guia de 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) abrange `-32021`, servidor antigo `-32002` e o intervalo reservado | Nenhum |
| Métodos removidos e Logging obsoleto | OK | OK | Nota sobre nível de log no cartão de referência; `ping` e `logging/setLevel` retorno `404` com `-32601` em [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) | Nenhum |
| Propagação de rastreamento no salto MCP | PARCIAL | OK | W3C `traceparent`/`tracestate`/`baggage` afirmações nos testes do gateway; rastreamentos correlacionados entre dois processos em [`test_two_replicas.py`](../../../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python/test_two_replicas.py) | Nenhum backend de exportação é executado |
| MRTR e `resultType` | OK | OK | [`test_result_type.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_result_type.py) rejeita um valor desconhecido e limita "ausente significa completo" a pares anteriores | Nenhum |
| Solicitação de elicitação no modo URL | PARCIAL | OK | [`test_url_mode.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_url_mode.py) (22): destino exato, consentimento, sem pré-busca, nenhum segredo nos frames, nova tentativa para o resultado, sem `elicitation/complete`; paridade com Java [`UrlClientTest`](../../../03-GettingStarted/18-multi-round-trip/solution/java/src/test/java/com/microsoft/mcp/sample/mrtr/UrlClientTest.java) | Nenhum navegador é iniciado; o destino é um fixture de loopback |
| Raízes/Amostragem como conceitos de compatibilidade | OK | OK | [3.14](../03-GettingStarted/14-sampling/README.md) mantém sua URL e redirecionamento; [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md) começa com argumentos explícitos; [5.6](../05-AdvancedTopics/mcp-sampling/README.md) é "Chamar um modelo diretamente" | Nenhum |
| Negociação genérica de extensões | PARCIAL | OK | Mesma solicitação com e sem a extensão em [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py) e [`test_events.py`](../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/test_events.py); fallback de não suporte do EMA | Nenhum |
| Política de lançamento de extensões | DESATUALIZADO | OK | Experimental, Beta e Stable, e suporte de pacote vs. protocolo vs. host, em [no guia de 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | Nenhum |
| Tarefas assíncronas | PARCIAL | OK | [laboratório de Tasks](../05-AdvancedTopics/mcp-tasks/README.md): adesão opcional, execução imediata vs. tarefa, reinicialização, consulta periódica com jitter, `tasks/update`, resultado terminal, intenção de cancelamento, chamador incorreto; Python (21 testes) e C# [`SelfTest.cs`](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/SelfTest.cs) | especificação de Tasks fixada em `ext-tasks@cc9aaac`; nenhum laboratório de Tasks para TypeScript ou Rust |
| MCP Apps | OK | OK | Comparação com host sem interface em [3.15](../03-GettingStarted/15-mcp-apps/README.md) | Nenhum |
| Autenticação gerenciada empresarial e extensão M2M | AUSENTE | OK | [Eletiva empresarial](../05-AdvancedTopics/mcp-enterprise-auth/README.md): sete transcrições HTTP, Python (33 testes) e TypeScript (13); três públicos distintos, rejeição de público incorreto e fallback de não suporte | Somente emissores locais: Entra e Okta reais, afirmações SAML e o `server/discover` do fixture estão NÃO VERIFICADOS |
| Skills, Server Cards, Events | AUSENTE | OK | [Página de comparação](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) com etapa e data; uma eletiva delimitada em [`mcp-beta-extensions`](../05-AdvancedTopics/mcp-beta-extensions/README.md) (17 testes); verificações de cards e skills em [`test_discover_vs_trust.py`](../../../06-CommunityContributions/discover-vs-trust/solution/python/test_discover_vs_trust.py) | Skills são testadas apenas no lado do host |
| OAuth, metadados de recurso, CIMD/DCR | OK | OK | Ordem de registro indicada em [Segurança](../02-Security/README.md); o teste de fallback de DCR é mantido | Nenhum |
| Verificações de confusão do RFC 9207 | OK | OK | A lição inclui um link para o caso de `flow.test.ts` e nomeia os três emissores | Nenhum |
| Escopos e autenticação step-up | PARCIAL | OK | União de escopos, novas tentativas limitadas, a recusa mantém o acesso existente: testes de step-up do gateway | Sem fluxo de navegador PKCE (NÃO VERIFICADO) |
| Tokens de atualização e descoberta de emissor baseada em caminho | PARCIAL | OK | Ordem de descoberta de emissor com caminho e token de atualização recusado nos testes empresariais; nenhum dos dois amplia o acesso | Nenhum |
| Repasse de token, deputy, SSRF, roubo de handle | OK | OK | "Sequestro de state-handle" para endpoints modernos em [Segurança](../02-Security/README.md) | Nenhum |
| Envenenamento de ferramentas, saída de ferramenta injetada, cadeia de suprimentos | PARCIAL | OK | Gate offline em [descobrir-vs-confiar](../06-CommunityContributions/discover-vs-trust/README.md): descrição alterada exige nova aprovação, a saída permanece como dados; verificações de design de ferramentas | Nenhum |
| Registro/descoberta/publicação | PARCIAL | OK | Local `server.json` validado em relação a um esquema fixado; identidade do pacote e namespace reconciliados; sem envio público | Nenhum |
| Inspector, contratos e regressão | PARCIAL | OK | [`conformance.yml`](../../../.github/workflows/conformance.yml) agora inclui 32 cenários obrigatórios de cliente SDK e 37 cenários obrigatórios de servidor de fixture, registros de protocolo retidos e controles negativos de falha exata para ambas as funções; [resultados de acompanhamento](#conformance-follow-up-december-5) | O servidor canônico mantém 29 verificações rotuladas `not implemented in lesson scope`; o resultado limpo do fixture não o certifica. Um mock de cliente upstream é explicitamente legado; sete cenários informativos não são compatíveis com este driver. Inspector 2.17.0 permanece NÃO VERIFICADO |
| Escalabilidade, serverless e custo/latência | PARCIAL | OK | [Laboratório com duas réplicas](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md): processos separados, armazenamento compartilhado, réplica reciclada, latência e rastreamentos correlacionados (7 testes) | A implantação ACA é uma eletiva opcional, não executada (NÃO VERIFICADO; pago) |
| Design de ferramentas e resultados estruturados | PARCIAL | OK | [Design de ferramentas](../08-BestPractices/tool-design/README.md) (37 testes): saídas em array e escalares, falha de esquema, composição limitada, somente local `$ref` | A escolha de ferramenta pelo modelo usa um stub determinístico, não um modelo ativo |
| Cursor de paginação vazio | OK | OK | Cursores vazios e omitidos testados separadamente em [`test_pagination.py`](../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) | Nenhum |
| Migração entre linguagens | INCONSISTENTE | OK | Um [transcrição de protocolo compartilhada](../../../03-GettingStarted/17-stateless-core/wire-transcript.json); [cards](../../../03-GettingStarted/20-migrate-legacy-peer/cards) por linguagem; [matriz de capacidades](../03-GettingStarted/20-migrate-legacy-peer/capability-matrix.md) com [capturas datadas do Learn](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md) e uma sondagem moderna não compatível esperada | Go e Ruby são apenas notas de referência; revisões hospedadas do Foundry permanecem NÃO VERIFICADAS |
| Orientações para colaboradores e atualidade das evidências | DESATUALIZADO | OK | [AGENTS.md](../AGENTS.md) usa 00–12, a linha do C# 2.4.1 e uma regra explícita de substituição | Nenhum |

## Cobertura da lista de verificação normativa

| Item da lista de verificação | Lição | Teste | Resultado |
| --- | --- | --- | --- |
| M1 Sem sessões; handles não são autorização | [3.17](../03-GettingStarted/17-stateless-core/README.md), [Segurança](../02-Security/README.md) | [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) (chamador B teve o acesso ao handle do chamador A negado); [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) | Testado |
| M2 Sem initialize; por solicitação `_meta`; `-32022` | [3.17](../03-GettingStarted/17-stateless-core/README.md), [primeiro servidor](../03-GettingStarted/01-first-server/README.md) | [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py); [`test_transcript.py`](../../../03-GettingStarted/17-stateless-core/test_transcript.py) | Testado |
| M3 `server/discover`; regras de sondagem stdio | [3.20](../03-GettingStarted/20-migrate-legacy-peer/README.md), [3.13](../03-GettingStarted/13-mcp-inspector/README.md) | [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) e portas | Testado |
| M4 `subscriptions/listen` | [3.19](../03-GettingStarted/19-subscriptions/README.md) | [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) | Testado (Python) |
| M5 Sem `ping`/`logging/setLevel`; por solicitação `logLevel` | [guia de 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py); [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py) | Testado |
| M6 Adesão opcional a Tasks; obter/atualização/cancelamento | [laboratório de Tasks](../05-AdvancedTopics/mcp-tasks/README.md) | [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py); [`SelfTest.cs`](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/SelfTest.cs) | Testado |
| M7 MRTR `input_required`, ID novo, estado opaco vinculado | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_protocol.py`](../../../03-GettingStarted/18-multi-round-trip/test_protocol.py); [`test_mrtr.py`](../../../03-GettingStarted/tests/python/test_mrtr.py) | Testado |
| M8 `resultType`; desconhecido rejeitado; ausente apenas para pares mais antigos | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_result_type.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_result_type.py) | Testado |
| M9 Sem retomada de SSE; ID novo; segurança contra repetição no nível do app | [laboratório do Gateway](../05-AdvancedTopics/mcp-gateway-policy/README.md), [sidecars](../08-BestPractices/reliability-sidecars/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) | Testado |
| m1 Negociação de extensões | [laboratório de Tasks](../05-AdvancedTopics/mcp-tasks/README.md), [eletiva Beta](../05-AdvancedTopics/mcp-beta-extensions/README.md) | [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py); [`test_events.py`](../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/test_events.py) | Testado |
| m2 Chaves de rastreamento W3C em `_meta` | [laboratório do Gateway](../05-AdvancedTopics/mcp-gateway-policy/README.md), [duas réplicas](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`test_two_replicas.py`](../../../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python/test_two_replicas.py) | Testado |
| m3 Determinística `tools/list` ordem | [3.17](../03-GettingStarted/17-stateless-core/README.md) | [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) | Testado |
| m4 `Mcp-Method`, `Mcp-Name`, `Mcp-Param-*`; `400`/`-32020`; não são credenciais | [laboratório do Gateway](../05-AdvancedTopics/mcp-gateway-policy/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`gateway.test.ts`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/typescript/test/gateway.test.ts) | Testado |
| m5 `ttlMs`/`cacheScope`; caches privados; TTL não é consulta periódica | [laboratório de Caching](../04-PracticalImplementation/caching/README.md) | [`test_caching.py`](../../../04-PracticalImplementation/samples/python/tests/test_caching.py); [`cache.test.ts`](../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) | Testado |
| m6 Recurso ausente `-32602`; aceitar recurso antigo `-32002` | [guia de 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py); [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) | `-32602` testado; aceitar `-32002` é ensinado (nenhum fixture de servidor de recursos antigo) |
| m7 RFC 9207 `iss` | [Segurança](../02-Security/README.md) | `02-Security/samples/cimd-dcr-auth/test/flow.test.ts`; testes empresariais | Testado |
| m8 DCR `application_type` | [Segurança](../02-Security/README.md), [transcrição empresarial 07](../05-AdvancedTopics/mcp-enterprise-auth/transcripts/07-client-registration.md) | `cimd-dcr-auth` teste de DCR; [`test_enterprise_auth.py`](../../../05-AdvancedTopics/mcp-enterprise-auth/solution/python/test_enterprise_auth.py) | Testado |
| m9 Credenciais indexadas pelo emissor | [Segurança](../02-Security/README.md) | `flow.test.ts`; testes empresariais em Python e TypeScript | Testado |
| m10 JSON Schema 2020-12; qualquer valor JSON; sem rede `$ref`; composição limitada | [Design de ferramentas](../08-BestPractices/tool-design/README.md) | [`test_tool_design.py`](../../../08-BestPractices/tool-design/solution/python/test_tool_design.py); testes de esquema de saída 3.20 | Testado |
| m11 Não `elicitation/complete`; modo URL para entrada sensível | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_url_mode.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_url_mode.py) | Testado |
| Alocação de erros | [Guia de 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | `-32020` gateway, `-32021` tarefas, `-32022` 3.17 | Testado; "nunca emitir `-32002` ou `-32042`" é ensinado |
| D1 Raízes, amostragem, registro do protocolo | [3.14](../03-GettingStarted/14-sampling/README.md), [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md), [5.6](../05-AdvancedTopics/mcp-sampling/README.md) | Substituições testadas: negação explícita do identificador em `test_advanced.py`; por solicitação `logLevel` em [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py) | Substituições testadas; a data de elegibilidade 2027-07-28 é ensinada, sem promessa de remoção |
| D2 HTTP+SSE legado | [Guia de 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | Legado sem prefixo `404` em `05-AdvancedTopics/tests/conftest.py` | Testado |
| D3 Amostragem `includeContext` | [5.6](../05-AdvancedTopics/mcp-sampling/README.md) | Nenhum | Ensina-se que nenhuma amostra atual envia Sampling |
| D4 Compatibilidade apenas com DCR | [Segurança](../02-Security/README.md) | Teste de fallback de DCR mantido | Testado |
| Limites numéricos do PR 2710 | [Guia de 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | Nenhum | Ensina-se: correção do gerador de esquema sem impacto em tempo de execução |
| ciclo de vida do SEP-2596, processo do SEP-1850 | [Guia de 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | Nenhum | Ensinado como processo, não como RPCs |
| Tokens de atualização do SEP-2207 | [Optativa empresarial](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | Teste de token de atualização recusado | Testado |
| Acumulação de escopos do SEP-2350 | [Laboratório de gateway](../05-AdvancedTopics/mcp-gateway-policy/README.md) | Testes de elevação de privilégio | Testado |
| Ordem dos metadados AS do SEP-2351 | [Optativa empresarial](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | Teste de emissor com caminho | Testado |
| PR 2463: a lista = conjunto autorizado, pode estar vazia | [Guia de 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md), [laboratório de cache](../04-PracticalImplementation/caching/README.md) | Alternância do chamador em `test_caching.py` | Ensina-se; listas por chamador são exercitadas, mas não uma lista autorizada vazia |
| Paginação: cursor vazio, um escopo, variação aleatória/espera exponencial | [Paginação](../04-PracticalImplementation/pagination/README.md) | [`test_pagination.py`](../../../04-PracticalImplementation/samples/python/tests/test_pagination.py); `test_poll_delay_adds_bounded_jitter_and_backs_off_without_a_suggestion` | Testado |
| Cancelamento e enquadramento HTTP | [Recursos do protocolo](../05-AdvancedTopics/mcp-protocol-features/README.md) | `test_http_request_contract_and_boundary` (`404` + `-32601`, `202` vazio) | Testado |
| Sinais de manutenção do SSE, `X-Accel-Buffering: no` | [Recursos do protocolo](../05-AdvancedTopics/mcp-protocol-features/README.md) | `test_progress_commits_an_unbuffered_sse_response_and_plain_results_stay_json` | Testado |
| ciclo de vida do stdio, encerramento, exclusividade de IDs de solicitação | [3.18](../03-GettingStarted/18-multi-round-trip/README.md), [tempo real](../05-AdvancedTopics/mcp-realtimestreaming/README.md) | testes de fechamento de stdin; teste de ID de solicitação em [`test_traces.py`](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | Testado |
| Sem segredos em formulários; Roots não impõem restrições; conclusões limitadas a 100 | [3.18](../03-GettingStarted/18-multi-round-trip/README.md), [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md) | Testes de segredo no quadro em `test_url_mode.py` | Formulários testados; o limite de 100 é ensinado (nenhum exemplo do curso implementa conclusão) |
| SEP-2484 é um requisito do SEP | [README de conformidade](../.github/conformance/README.md) | Nenhum | Ensinado |
| Extensão: Apps (Estável) | [3.15](../03-GettingStarted/15-mcp-apps/README.md) | Projeto de host de Apps existente | Ensinado com comparação de host sem interface do usuário |
| Extensão: EMA, credenciais de cliente (Estável) | [Optativa empresarial](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | [`test_enterprise_auth.py`](../../../05-AdvancedTopics/mcp-enterprise-auth/solution/python/test_enterprise_auth.py) | Testado (emissores locais) |
| Extensão: Tasks (Beta) | [Laboratório de Tasks](../05-AdvancedTopics/mcp-tasks/README.md) | `Mcp-Name` é o ID da tarefa; cancelar não significa concluir | Testado |
| Extensão: Skills, Server Cards, Events (Beta) | [Página de comparação](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) | `test_discover_vs_trust.py`; `test_events.py` | Testado (optativa) |
| Extensão: Experimental | [Página de comparação](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) | Nenhum | Ensina-se: fixar revisões, apenas optativas |

## Resumo das alterações

| Seção breve | Item | O que mudou | Arquivos | Testes | Resultado |
| --- | --- | --- | --- | --- | --- |
| §1, §6.1 | Lacuna 1: cache privado | Cliente de cache com duas identidades; uma `listChanged` invalidação; MRTR nunca é armazenado em cache | [`caching/`](../04-PracticalImplementation/caching/README.md) | `test_caching.py` (13), `cache.test.ts` (8) | Aprovado |
| §1, §6.2 | Lacuna 2: escutar e recuperar | Lição 3.19 com dois fluxos capturados, nova escuta e uma chave de operação | [`19-subscriptions/`](../03-GettingStarted/19-subscriptions/README.md) | `test_subscriptions.py` (14) | Aprovado |
| §1, §6.3 | Lacuna 3: Tasks duráveis | Laboratório de Tasks em Python e C# (pacote Tasks 2.4.1) | [`mcp-tasks/`](../05-AdvancedTopics/mcp-tasks/README.md) | `test_tasks.py` (21), `SelfTest.cs` | Aprovado |
| §1, §6.5 | Lacuna 4: gateway | `x-mcp-header` espelhamento, política autenticada, elevação de privilégio e rastreamento W3C | [`mcp-gateway-policy/`](../05-AdvancedTopics/mcp-gateway-policy/README.md) | Python 44, TypeScript 27 | Aprovado |
| §1, §6.7 | Lacuna 5: requisito de migração | Lição 3.20 com pares congelados em cinco linguagens | [`20-migrate-legacy-peer/`](../03-GettingStarted/20-migrate-legacy-peer/README.md) | Python 25; TypeScript 30; C# 7; Rust 13; Java 19 | Aprovado |
| §2 | Cartões de migração do SDK | Cartões de TypeScript, Python, C#, Rust e Java; Go/nota de referência de Ruby; notas sobre níveis e ferramentas | [`cards/`](../../../03-GettingStarted/20-migrate-legacy-peer/cards) | Conjuntos de testes da lição 3.20 | Aprovado |
| §2, §4 | C# 2.4.1 | As versões fixadas passaram de 2.4.0 após execuções de regressão; pacote Tasks adicionado | `.csproj` arquivos nos módulos 03–05 | Conjuntos de testes do NuGet | Aprovado |
| §3 | Linhas da matriz de lacunas | Todas as 36 linhas agora estão OK, com observações residuais | Consulte [a matriz de lacunas](#updated-gap-matrix) | Conforme listado | Aprovado |
| §4 | Verificação de prontidão 3.18 | A verificação aguarda uma resposta real; nenhuma asserção foi enfraquecida | [`readiness.py`](../../../03-GettingStarted/18-multi-round-trip/readiness.py) | execução da §10 | Aprovado |
| §4 | Paridade entre Java e Rust | Java 3.17 apenas com Core/fixtures 3.18 e portabilidade do Java 3.20 para pares antigos; Rust 3.17 com a seleção Discover | `17-stateless-core/solution/{java,rust}`, `18-multi-round-trip/solution/java`, `20-migrate-legacy-peer/solution/java` | Conjuntos de testes do Maven e Cargo | Aprovado |
| §4 | Ressalvas sobre hospedagem | As páginas do Foundry informam que a revisão de um endpoint hospedado não é atestada | [`16-foundry-toolbox`](../03-GettingStarted/16-foundry-toolbox/README.md), [`mcp-foundry-toolbox`](../05-AdvancedTopics/mcp-foundry-toolbox/README.md) | Nenhum (texto) | Concluído |
| §5 | 3.14, 5.4, 5.6, 3.2, 3.13 | Rótulos antigos de navegação aposentados, URLs mantidas; frases sobre ciclo de vida reescritas | READMEs das lições | Nenhum (texto) | Concluído |
| §5 | Tempo real e processos auxiliares | "Pergunte novamente mais tarde", "avise-me quando mudar", "diga como está indo", lado a lado, um rastreamento de falha para cada um | [`traces/`](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | `test_traces.py` (20) | Aprovado |
| §6.4 | Consentimento no modo URL | Modo de formulário versus modo URL, destino exato, consentimento, sem pré-busca, nova tentativa para obter o resultado | `18-multi-round-trip/solution/{python,java}` | `test_url_mode.py` (22), `UrlClientTest` | Aprovado |
| §6.6 | Discover não é confiança | Registry, Server Cards, `server/discover` e `tools/list` comparados; local `server.json` | [`discover-vs-trust/`](../06-CommunityContributions/discover-vs-trust/README.md) | `test_discover_vs_trust.py` (37) | Aprovado |
| §6.8 | Optativa empresarial | Delegação do usuário, M2M, EMA ID-JAG, três públicos, fallback | [`mcp-enterprise-auth/`](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | Python 33, TypeScript 13 | Aprovado |
| §6.9 | Duas réplicas | Processos separados, armazenamento compartilhado, réplica reciclada, latência e rastreamentos | [`two-replicas/`](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | `test_two_replicas.py` (7) | Aprovado; ACA NÃO VERIFICADO |
| §3 | Design de ferramentas | Resultados estruturados e segurança de esquema | [`tool-design/`](../08-BestPractices/tool-design/README.md) | `test_tool_design.py` (37) | Aprovado |
| §3 | Extensões beta | Comparação identificada por estágio e uma optativa de Events | [`mcp-beta-extensions/`](../05-AdvancedTopics/mcp-beta-extensions/README.md) | `test_events.py` (17) | Aprovado |
| §3, §7 | Requisito de conformidade | Conjuntos de testes fixados de cliente e servidor; controles negativos; transmissão em fluxo/identidade/correção da origem no servidor canônico | [`conformance.yml`](../../../.github/workflows/conformance.yml), [`client.py`](../../../.github/conformance/client.py), [gateway](../../../03-GettingStarted/17-stateless-core/solution/python/server.py) | 32 cenários de cliente, 37 cenários de servidor de fixtures, ambos os controles negativos e testes de regressão do gateway | Fixtures aprovadas sem problemas; exemplo da lição mantém 29 verificações de referência com escopo explícito |
| §7 Posteriormente | Observações remotas datadas | Capturou uma verificação de descoberta de julho recusada e uma conexão legada escolhida de forma independente que negociou 2025-06-18; sem credenciais ou chamadas de ferramentas | [`remote-observations/`](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md), [`observe_learn.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/observe_learn.py) | Cinco `RemoteObservationTests` no conjunto de testes de migração de 25 testes; apenas pares locais e quadros retidos | Aprovado; sem afirmação de suporte remoto em julho |
| §8 | Cobertura | Todos os itens da lista de verificação mapeados | Consulte [a cobertura](#coverage-of-the-normative-checklist) | Conforme listado | Concluído |
| §0.7 | Orientações para colaboradores | Escopo 00–12, tabela datada de SDKs, regra de substituição | [AGENTS.md](../AGENTS.md), [registro de alterações](../changelog.md) | Nenhum (texto) | Concluído |
| §10 | Correção da coleção | Sem prefixo `pytest` no módulo 05 executa apenas o conjunto de testes do módulo | [`pytest.ini`](../../../05-AdvancedTopics/pytest.ini) | 33 aprovados | Aprovado |

## Definições de concluído do roteiro

| Fase | Definição de concluído | Status |
| --- | --- | --- |
| Agora | Nenhuma afirmação de handshake universal ou de primeira chamada no percurso do aluno | Atendido: lições do Inspector e do cliente reescritas; a transcrição compartilhada envia `tools/list` primeiro |
| Agora | O teste de cache falha se as chaves forem compartilhadas entre identidades | Atendido: `test_caching.py` testes de particionamento e de alternância de chamador |
| Agora | O CI identifica a versão, revisão e cenário exatos do upstream; uma fixture negativa faz o job falhar | Atendido: `conformance.yml` fixa a versão, a revisão e o conjunto de requisitos; `broken_server.py` falha `sep-2575`. [Evidências do GitHub Actions](#observed-github-actions) na revisão indicada |
| Agora | Avaliação do patch .NET | Atendido: 2.4.1 revisado e pins atualizados |
| Próximo | Dois fluxos separados capturados | Atendido: gravador de tráfego 3.19 |
| Próximo | Uma tarefa sobrevive à reinicialização do cliente; Tasks não são usados sem opt-in | Atendido: `test_tasks.py` |
| Próximo | Cabeçalho/consistência do corpo e identidade verificadas | Atendido: testes do gateway |
| Próximo | Nenhum teste precisa de credenciais de produção | Atendido: emissores locais, peers loopback e apenas dados congelados |
| Mais tarde | Matriz de recursos com evidências ou um motivo NÃO VERIFICADO para cada célula | Atendido: [matriz de recursos](../03-GettingStarted/20-migrate-legacy-peer/capability-matrix.md) |
| Mais tarde | Observações remotas datadas | Atendido para o endpoint público Learn: [registros com data e hora UTC e reprodução](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md) separar a sondagem de julho, cuja falta de suporte era esperada, do catálogo de 2025-06-18. Foundry e hosts interativos continuam NÃO VERIFICADOS |
| Mais tarde | Verificar novamente as extensões Beta e a meta de março de 2027 após a publicação | Adiado até existir uma revisão estável identificada por tag, conforme exigido pelo brief |

### Reconciliação da aceitação da implementação

O gate de smoke test do servidor da fase Agora não era toda a recomendação da §3. O
acompanhamento fornece o cliente SDK ciente dos cenários, todos os 32 cenários obrigatórios do cliente, um job CI separado do cliente e resultados retidos. As
As
[limitações de conformidade](../.github/conformance/README.md#read-the-results-with-care)
ainda distinguem a cobertura completa das fixtures do servidor canônico da suíte, e
os cenários informativos sem suporte das falhas obrigatórias.

As entradas de implementação anteriormente em aberto foram reconciliadas com seus commits
e evidências de execução. O acompanhamento da tradução foi excluído a pedido do usuário
porque as traduções são geradas automaticamente.

## Decisões em aberto e padrões

Os mantenedores devem confirmar esses padrões.

1. **Gate de interoperabilidade obrigatório:** Python mais TypeScript. O alvo canônico
   de conformidade é o servidor Python da lição 3.17.
2. **Extensões garantidas:** Apps (Estável) e Tasks (Beta). Todo o resto é
   opcional.
3. **Implantação em nuvem paga:** opcional, não é um resultado avaliado.
4. **Nenhuma garantia para cada célula:** Os limites de extensões do Java, as duas ressalvas de hospedagem
   e o módulo Go ausente estão indicados na matriz de recursos.
5. **Pin de conformidade:** o brief nomeou v0.1.16, que é anterior ao conjunto de requisitos de julho
   O gate fixa o conjunto de requisitos `0.2.0-alpha.12` em `c37eec8` com
   `--requirements 2026-07-28`. Substitua-o pela primeira versão estável que
   inclui o conjunto de julho.

### Observações para mantenedores

- TypeScript, C# e Rust `Auto` recorrem a `initialize` após um stdio
  `-32010`. Os laboratórios evitam essa regressão; essa proteção é uma prática, não uma
  regra da especificação. Nenhuma issue foi aberta no projeto upstream até o momento.
- O proxy npm interno aparece nas `resolved` URLs de alguns arquivos de lock.
- Os exemplos de Aspire e Foundry ainda puxam transitivamente pacotes MCP mais antigos.
- `openai==3.61.0` (um pin do Dependabot upstream) não estava no
  espelho da máquina de build; não foi possível reproduzir localmente a instalação de CI do módulo 05.
- markdownlint (regras padrão) não mostra novas ocorrências de regras em comparação com o commit base,
  exceto pelo comprimento da linha (MD013, que já era um problema existente,) e um MD034 em
  `08-BestPractices/tool-design/README.md`. Esse e-mail sem formatação foi mantido de propósito:
  `test_lesson_readme_lists_every_fixture_request` verifica se o README
  contém literalmente cada solicitação de fixture.

## Itens NÃO VERIFICADOS

| Item | Motivo |
| --- | --- |
| Execuções locais no Windows com Python 3.13.17 | Apenas a versão 3.13.14 estava disponível localmente; o workflow Linux observado está configurado para 3.13.17 |
| Restaurações do npm e do PyPI públicos | As restaurações usaram um espelho interno |
| Cenários informativos do gate do cliente | Sete casos de extensão não implementados/pós-lançamento são mantidos como sem suporte, sem pontuação para julho. Os cenários obrigatórios são exercitados |
| Inspector 2.17.0 | Requer uma sessão interativa do navegador |
| Política do APIM | Não aplicada; exigiria um gateway pago |
| Implantação ACA com duas réplicas | Opcional e pago |
| Entra ou Okta reais, SAML, fluxo PKCE no navegador | Apenas emissores locais, por decisão de projeto |
| Exemplos locais de Rust no Windows que precisam de um compilador C | Não há compilador na máquina local; os jobs de CI dos exemplos passaram no Linux na revisão indicada |
| Integração do host do AI Toolkit do módulo 10 | O job de CI offline do exemplo passou; isso não exercita o host real do AI Toolkit |
| Revisões hospedadas do Foundry e interoperabilidade com hosts interativos | A observação remota datada cobre apenas o endpoint público Learn e o cliente Python SDK; nenhum endpoint de tenant, credencial real, Inspector ou VS Code foi usado |
| Java 3.20: Spring AI `protocol: MODERN`; `-32022`, `-32020`, `-32021` de um peer real | A suíte usa o SDK diretamente; nenhum peer congelado envia esses erros, então um transporte stub os cobre |
| Especificação de Tasks além da `ext-tasks@cc9aaac` | extensão Beta pode mudar |
| Tasks em TypeScript ou Rust; Rust 3.18; assinaturas que não sejam Python | Fora das linguagens obrigatórias do brief |

## Acompanhamento da tradução

Excluído a pedido do usuário: as traduções são geradas automaticamente.
Nenhum arquivo traduzido nem configuração de tradução foi alterado.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->