# Relatório de implementação: lacunas de produção

Esta lição tem como objetivo [a especificação MCP de 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Data do relatório:** 2026-12-05.
**Resumo:** «MCP para principiantes: onde o curso atual fica aquém da produção»,
auditado `063e064` em relação à revisão estável de 2026-07-28.
**Base do ramo:** `063e06425d9eebc2074ab2c85810ecd13ea32140`.
**Âmbito:** fontes em inglês dos módulos 00–12, documentos de raiz e CI. Não foi editado nenhum ficheiro em
`translations/` nem em `translated_images/` .

> [!NOTE]
> Este relatório substitui as afirmações sobre lacunas ainda em aberto em
> [no inventário de migração de 2026-07-28](mcp-2026-07-28-migration.md) em que os dois
> discordam. Esse inventário é mantido sem alterações como histórico de auditoria datado.

## Como interpretar os resultados

**O controlo em falta do cliente/servidor está agora implementado.** Reconciliação do plano
em 5 de dezembro concluiu que o controlo original testava apenas os servidores. O seguimento
acrescenta os 32 cenários obrigatórios do cliente a montante e um cliente negativo, mantendo
as evidências. As 36 linhas da matriz estão OK segundo os critérios do/fixture de ensino
abaixo, não constituindo uma certificação da prontidão para produção. Foram corrigidas cinco
falhas canónicas do servidor; **29 continuam explicitamente registadas como não
implementadas no âmbito da lição**.

- **Testado** significa que um teste incluído no repositório exercita o comportamento e passou no
  ambiente abaixo.
- **Ensinado** significa que uma lição explica a regra, mas nenhum exemplo do curso tem uma
  superfície executável para a demonstrar. O motivo é indicado.
- **NÃO VERIFICADO** significa uma verificação que não foi executada, com indicação do motivo.
- Um estado OK na matriz de lacunas significa que a ação recomendada no resumo foi
  realizada e o respetivo fixture ou teste passou. Não certifica todas as
  implementações do curso.

## Ambiente

| Ferramenta | Versão utilizada | Alvo do repositório |
| --- | --- | --- |
| Python | 3.13.14 | 3.13.17 (não disponível na máquina de compilação; NÃO VERIFICADO na revisão exata do patch) |
| `mcp` (SDK de Python) | 2.3.0 | 2.3.0 |
| pytest | 9.2.0 | 9.2.0 |
| Node.js | 26.14.0 | 26.14.0 |
| SDK .NET | 10.0.404 | 10.0.404 |
| `ModelContextProtocol` (C#) | 2.4.1 | 2.4.1 |
| Java (Temurin) / Maven | 25.0.5.1 / 3.9.11 | 25.0.5.1+2 |
| Rust (`rustc`, `cargo`) / `rmcp` | 1.100.1 / 3.12.1 | 1.100.1 / 3.12.1 |
| Conformidade a montante | `@modelcontextprotocol/conformance@0.2.0-alpha.12` em `c37eec8` | Ver [a versão fixada de conformidade](#open-decisions-and-defaults) |

Todas as execuções locais foram feitas no Windows 11. As instalações de pacotes usaram um espelho interno, pelo que a
instalação a partir do npm ou PyPI público NÃO foi VERIFICADA.

O ambiente local acima é distinto das
[execuções observadas do GitHub Actions](#observed-github-actions). As
[observações remotas datadas](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md)
usaram o mesmo cliente Python, sem credenciais nem chamadas a ferramentas.

## Reprodução da secção 10

| Comando | Resultado |
| --- | --- |
| `python ./03-GettingStarted/17-stateless-core/test_protocol.py -- python ./03-GettingStarted/17-stateless-core/solution/python/server.py` | 5 testes OK, incluindo aceitação de Origin localhost/127.0.0.1 e rejeição de Origin externo |
| `python ./03-GettingStarted/18-multi-round-trip/test_protocol.py -- python ./03-GettingStarted/18-multi-round-trip/solution/python/server.py` | 5 testes OK |
| `python -m pytest -q -p no:cacheprovider ./03-GettingStarted/samples/python/test_calculator.py ./03-GettingStarted/tests/python/test_mrtr.py` | 8 passaram |
| `python -m pytest -q -p no:cacheprovider ./03-GettingStarted/tests/python/test_protocol.py` | 18 passaram |
| `python -m pytest -q -p no:cacheprovider ./06-CommunityContributions/samples/python/test_csv_server.py` | 6 passaram |

Os cinco comandos foram executados novamente a 5 de dezembro, após as alterações à observação remota.
Após a alteração de Origin para loopback, os testes de protocolo 3.17 e ambas as
execuções do servidor a montante foram repetidos: o servidor da lição tem 29 verificações conhecidas, 0 inesperadas e 0 obsoletas na
linha de base, e o fixture de referência passa os 37 cenários obrigatórios
sem linha de base. O conjunto alargado de testes de migração passou separadamente **25 testes,
21 subtestes**; e os seus cinco testes de observação usam apenas loopback ou quadros congelados.

A sonda de prontidão HTTP 3.18 já não excede o tempo limite na primeira execução a frio. A correção
está em [`readiness.py`](../../../03-GettingStarted/18-multi-round-trip/readiness.py);
nenhuma asserção foi enfraquecida.

### CI de exemplo e conjuntos de testes por linguagem

O executor de exemplo é [`samples_ci.py`](../../../.github/scripts/samples_ci.py), conduzido
por [`samples.json`](../../../.github/samples.json). Os próprios testes unitários passam (55 OK,
incluindo a seleção do conjunto de migração offline quando uma captura remota se altera).
Estes são resultados por conjunto de testes, não uma taxa de aprovação do curso inteiro.

| Ecossistema | Resultado | Não executado e motivo |
| --- | --- | --- |
| npm (TypeScript) | Passou | Nenhum |
| pip (Python) | Passou | `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit` NÃO VERIFICADO (requer o anfitrião AI Toolkit). O comando do conjunto do módulo 05 passa (33 passaram), mas a instalação de CI NÃO foi VERIFICADA porque o espelho está desatualizado `openai==3.61.0`, uma versão fixada pelo Dependabot a montante |
| NuGet (.NET) | Passou | Nenhum |
| Maven (Java) | Passou | Nenhum |
| Cargo (Rust) | Passou | `03-llm-client` e o `06-http-streaming` servidor HTTP requer um compilador C para `ring`/`aws-lc-sys`; NÃO VERIFICADO nesta máquina |
| Conformidade a montante | Execuções locais de seguimento: os 32 cenários obrigatórios do cliente passam (402 verificações); passam os 37 cenários obrigatórios do servidor fixture; ambos os controlos negativos falham exatamente como esperado; o servidor canónico tem 29 falhas conhecidas, 0 inesperadas e 0 obsoletas na linha de base | As execuções anteriores do GitHub Actions em `def2bac38` abrangiam apenas os servidores e 34 falhas canónicas; não atestam o seguimento |

Um `pytest` em `05-AdvancedTopics` era usado para recolher as pastas dos laboratórios
recursivamente, onde `client.py` e `server.py` os nomes entram em conflito.
[`05-AdvancedTopics/pytest.ini`](../../../05-AdvancedTopics/pytest.ini) agora limita-o
ao conjunto de testes do módulo, em conformidade com o comando de CI. Os laboratórios mantêm os seus próprios
`unittest` comandos.

### GitHub Actions observados

A [execução de conformidade](https://github.com/microsoft/mcp-for-beginners/actions/runs/47464520711)
foi concluída com êxito em **2026-12-05 às 01:58:02 UTC** para
`def2bac38bfe60a1c4e59e6d28f708eaef134846`. Os registos mostram:

- Servidor canónico: 34 falhas conhecidas na linha de base, 0 inesperadas, 0 obsoletas.
- Servidor fixture: nenhuma verificação obrigatória falhou.
- Fixture negativo: saída 1 exatamente nas três verificações de versão esperadas.

A [execução de CI de exemplo](https://github.com/microsoft/mcp-for-beginners/actions/runs/47464520813)
para a mesma revisão foi concluída com êxito em **2026-12-05 às 02:08:12 UTC**:
todos os **58 trabalhos** foram concluídos com êxito (seleção mais 57 trabalhos de exemplo). Isto inclui os
testes de autenticação TypeScript, controladores de protocolo, Python/contratos .NET e conjuntos de testes Java/e Rust.
O fluxo de trabalho foi executado em `ubuntu-24.04`; os cinco trabalhos por linguagem da lição 3.20, incluindo
os novos testes offline de observação remota, passaram. Estes são resultados de
trabalhos do fluxo de trabalho, não uma taxa de aprovação dos casos de teste do curso inteiro.

Estas execuções substituem as evidências anteriores em `da9ffd081`, incluindo a
antiga ressalva do relatório sobre a verificação Linux pendente. Atestam apenas a revisão indicada;
nem um trabalho na fila nem a aprovação de uma revisão anterior certificam um commit mais recente.

### Seguimento de conformidade, 5 de dezembro

O novo [controlo do cliente](../.github/conformance/README.md#sdk-client-and-negative-client)
não tem uma linha de base de falhas. Todos os 32 cenários obrigatórios passam, incluindo os casos
negativos de emissor, aumento de âmbito, metadados, espelhamento de cabeçalhos e MRTR.
Sete cenários informativos adicionais são explicitamente não suportados por este
controlador, mantendo-se separadamente as respetivas falhas a montante.

O cliente com metadados em falta falha apenas em
`request-metadata:sep-2575-client-populates-meta`. Sete testes do executor abrangem
resultados em falta, aprovações inesperadas e falhas incorretas. Dois testes com gateway real
abrangem o fluxo de subscrição corrigido e os metadados de identidade. Os cinco comandos da §10
mantêm as contagens de aprovação registadas após as alterações.

A linha de base canónica passou de 34 para 29 após a correção das respostas de escuta
em buffer, a adição de metadados de versão da réplica e a permissão de Origins apenas de loopback
nas implementações HTTP em diferentes linguagens da versão 3.17.
Cada entrada restante está identificada como `not implemented in lesson scope`; o
exemplo do cabaz de duas ferramentas não expõe essas capacidades do fixture a montante.
Separadamente, o fixture de referência completo passa os 37 cenários obrigatórios do servidor
sem uma linha de base. O resultado desse fixture não certifica o exemplo da lição.

O mock `json-schema-ref-no-deref` fixado do cliente requer um ciclo de vida mais antigo, selecionado
explicitamente. A sua aprovação demonstra um `$ref` tratamento seguro, não suporte para o protocolo de julho
. O controlador regista essa exceção juntamente com as restantes evidências de protocolo.

## Matriz de lacunas atualizada

Cada linha mantém a formulação do resumo para a área. Os números de linha do resumo referem-se
ao commit auditado.

| Área da especificação | Antes | Agora | Evidências | Limitação ou impedimento restante |
| --- | --- | --- | --- | --- |
| Envelope de pedido moderno e erros de versão | OK | OK | Envelope anotado em [primeiro servidor](../03-GettingStarted/01-first-server/README.md); [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) verificações `-32022` com `supported`/`requested` | Nenhum |
| O cliente tem de descobrir primeiro? | INCORRETO | OK | [O Inspector](../03-GettingStarted/13-mcp-inspector/README.md) diz agora «este cliente descobre primeiro» e mostra dois primeiros pedidos válidos; [`test_transcript.py`](../../../03-GettingStarted/17-stateless-core/test_transcript.py) envia `tools/list` como primeiro pedido moderno em cinco linguagens | Nenhum |
| Campos de identidade versus autenticação | INCONSISTENTE | OK | [Segurança](../02-Security/README.md) e [Conceitos Fundamentais](../01-CoreConcepts/README.md) concordam: a identidade é uma recomendação (SHOULD) e uma convenção dos exemplos. [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py) `test_identity_comes_from_token_not_client_info_or_headers` | Nenhum |
| Compatibilidade de stdio e alternativa | SUPERFICIAL | OK | Pares congelados na [lição 3.20](../03-GettingStarted/20-migrate-legacy-peer/README.md); [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) (25 testes, incluindo salvaguardas de observação remota) mais implementações em TypeScript, C#, Rust e Java. Os erros de permissão são separados da alternativa | As observações remotas não certificam o suporte alojado de julho |
| Sem sessões; identificadores atribuídos pelo servidor | OK | OK | Formulação «bilhete de reivindicação» em [3.17](../03-GettingStarted/17-stateless-core/README.md); o identificador de A é recusado a B em [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) | Nenhum |
| Cabeçalhos HTTP obrigatórios e GET obsoleto | OK | OK | Casos negativos de cabeçalhos reutilizados em [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py), incluindo `test_tools_list_without_mcp_name_passes` | Nenhum |
| Espelhamento de parâmetros personalizados e política de gateway | SUPERFICIAL | OK | [Laboratório de gateway](../05-AdvancedTopics/mcp-gateway-policy/README.md): anotação não secreta `region`, válida/anotações inválidas, divergência no corpo; Python (44 testes) e [TypeScript](../../../05-AdvancedTopics/mcp-gateway-policy/solution/typescript/test/gateway.test.ts) (27) | A política opcional do APIM não é aplicada a um gateway ativo (NÃO VERIFICADO; sem recursos pagos) |
| Resposta SSE descartada, novas tentativas | SUPERFICIAL | OK | Testes de resposta descartada no gateway (um novo ID de pedido não repete a escrita); [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py); [rastos em tempo real](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | Os rastos em tempo real usam transportes em memória |
| Subscrições versus notificações de pedidos | SUPERFICIAL | OK | [Lição 3.19](../03-GettingStarted/19-subscriptions/README.md): confirmação, filtro, ID de subscrição, encerrar e voltar a escutar, `test_graceful_close_then_relisten_and_refetch`; [gravador de protocolo](../../../03-GettingStarted/19-subscriptions/solution/python/wire_recorder.py) | apenas Python |
| Campos de cache e ordem estável das ferramentas | OK | OK | Verificações 3.17; [`test_tool_design.py`](../../../08-BestPractices/tool-design/solution/python/test_tool_design.py) | Nenhum |
| Cache privado, paginação, economia da cache de prompts | SUPERFICIAL | OK | [Laboratório de caching](../04-PracticalImplementation/caching/README.md); [`test_caching.py`](../../../04-PracticalImplementation/samples/python/tests/test_caching.py) (13: contagens a frio/a quente/e expiradas, cursores distintos, mudança de chamador, uma `listChanged` invalidação, MRTR nunca colocado em cache, estabilidade do prefixo do prompt medida separadamente); [Implementação em TypeScript](../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) (8) | A estabilidade do prefixo do prompt é medida em bytes, não em acertos da cache do fornecedor |
| Erros de recursos e reservados | OK | OK | Referência rápida de erros em [no guia de 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) abrange `-32021`, servidor antigo `-32002` e o intervalo reservado | Nenhum |
| Métodos removidos e Logging obsoleto | OK | OK | Nota sobre níveis de registo no cartão de referência; `ping` e `logging/setLevel` retornar `404` com `-32601` em [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) | Nenhum |
| Propagação de rastreios no salto MCP | SUPERFICIAL | OK | W3C `traceparent`/`tracestate`/`baggage` asserções nos testes do gateway; rastreios correlacionados entre dois processos em [`test_two_replicas.py`](../../../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python/test_two_replicas.py) | Não é executado nenhum backend de exportação |
| MRTR e `resultType` | OK | OK | [`test_result_type.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_result_type.py) rejeita um valor desconhecido e limita «ausente significa completo» aos pares anteriores | Nenhum |
| Elicitação em modo URL | SUPERFICIAL | OK | [`test_url_mode.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_url_mode.py) (22): destino exato, consentimento, sem pré-carregamento, sem segredos nos frames, repetição para obter o resultado, sem `elicitation/complete`; paridade com Java [`UrlClientTest`](../../../03-GettingStarted/18-multi-round-trip/solution/java/src/test/java/com/microsoft/mcp/sample/mrtr/UrlClientTest.java) | Não é iniciado nenhum browser; o destino é um elemento de teste de loopback |
| Raízes/Amostragem como conceitos de compatibilidade | OK | OK | [3.14](../03-GettingStarted/14-sampling/README.md) mantém o respetivo URL e redirecionamento; [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md) apresenta primeiro os argumentos explícitos; [5.6](../05-AdvancedTopics/mcp-sampling/README.md) é «Chamar um modelo diretamente» | Nenhum |
| Negociação genérica de extensões | SUPERFICIAL | OK | Mesmo pedido com e sem a extensão em [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py) e [`test_events.py`](../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/test_events.py); alternativa para a falta de suporte da EMA | Nenhum |
| Política de lançamento de extensões | DESATUALIZADO | OK | Experimental, Beta e Stable, e suporte do pacote vs. do protocolo vs. do anfitrião, em [no guia de 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | Nenhum |
| Tarefas assíncronas | SUPERFICIAL | OK | [laboratório de Tarefas](../05-AdvancedTopics/mcp-tasks/README.md): adesão opcional, execução imediata vs. tarefa, reinício, consulta periódica com variação aleatória, `tasks/update`, resultado terminal, intenção de cancelamento, chamador incorreto; Python (21 testes) e C# [`SelfTest.cs`](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/SelfTest.cs) | especificação de Tarefas fixada em `ext-tasks@cc9aaac`; não existe laboratório de Tarefas para TypeScript ou Rust |
| Aplicações MCP | OK | OK | Comparação com anfitrião sem interface de utilizador em [3.15](../03-GettingStarted/15-mcp-apps/README.md) | Nenhum |
| Autenticação gerida empresarial e extensão M2M | EM FALTA | OK | [eletiva empresarial](../05-AdvancedTopics/mcp-enterprise-auth/README.md): sete transcrições HTTP, Python (33 testes) e TypeScript (13); três públicos distintos, rejeição de público incorreto e alternativa para a falta de suporte | Apenas emissores locais: Entra e Okta reais, asserções SAML e o `server/discover` do elemento de teste NÃO ESTÁ VERIFICADO |
| Competências, cartões de servidor, eventos | EM FALTA | OK | [Página de comparação](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) com fase e data; uma eletiva delimitada em [`mcp-beta-extensions`](../05-AdvancedTopics/mcp-beta-extensions/README.md) (17 testes); verificações de cartões e competências em [`test_discover_vs_trust.py`](../../../06-CommunityContributions/discover-vs-trust/solution/python/test_discover_vs_trust.py) | As competências são testadas apenas do lado do anfitrião |
| OAuth, metadados de recursos, CIMD/DCR | OK | OK | Ordem de registo indicada em [Segurança](../02-Security/README.md); o teste alternativo de DCR é mantido | Nenhum |
| Verificações de confusão do RFC 9207 | OK | OK | A lição estabelece uma ligação para o `flow.test.ts` caso e identifica os três emissores | Nenhum |
| Âmbitos e autenticação reforçada | SUPERFICIAL | OK | União de âmbitos, novas tentativas limitadas, a recusa mantém o acesso existente: testes de autenticação reforçada do gateway | Sem fluxo de browser PKCE (NÃO VERIFICADO) |
| Tokens de atualização e descoberta de emissores com base no caminho | SUPERFICIAL | OK | Ordem de descoberta de emissores com caminho e token de atualização recusado nos testes empresariais; nenhum dos dois alarga o acesso | Nenhum |
| Transferência direta de tokens, deputy, SSRF, roubo de identificadores | OK | OK | «Sequestro de identificadores de estado» para endpoints modernos em [Segurança](../02-Security/README.md) | Nenhum |
| Envenenamento de ferramentas, saída de ferramenta injetada, cadeia de fornecimento | SUPERFICIAL | OK | Verificação offline em [descobrir-vs-confiar](../06-CommunityContributions/discover-vs-trust/README.md): uma descrição alterada exige nova aprovação, a saída continua a ser dados; verificações de conceção de ferramentas | Nenhum |
| Registo/descoberta/publicação | SUPERFICIAL | OK | Local `server.json` validado com base num esquema fixado; identidade do pacote e espaço de nomes reconciliados; sem submissão pública | Nenhum |
| Inspector, contratos e regressão | SUPERFICIAL | OK | [`conformance.yml`](../../../.github/workflows/conformance.yml) agora inclui 32 cenários obrigatórios de cliente SDK e 37 cenários obrigatórios de servidor de teste, registos do protocolo retidos e controlos negativos de falhas exatas para ambas as funções; [resultados de seguimento](#conformance-follow-up-december-5) | O servidor canónico mantém 29 verificações identificadas como `not implemented in lesson scope`; o resultado limpo do elemento de teste não o certifica. Um mock de cliente a montante é explicitamente legado; sete cenários informativos não são suportados por este controlador. Inspector 2.17.0 continua NÃO VERIFICADO |
| Escalabilidade, sem servidor e custos/latência | SUPERFICIAL | OK | [Laboratório de duas réplicas](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md): processos separados, armazenamento partilhado, réplica reciclada, latência e rastreios correlacionados (7 testes) | A implementação ACA é uma eletiva opcional, não executada (NÃO VERIFICADO; pago) |
| Conceção de ferramentas e resultados estruturados | SUPERFICIAL | OK | [Conceção de ferramentas](../08-BestPractices/tool-design/README.md) (37 testes): saídas em matriz e escalares, falha de esquema, composição limitada, apenas local `$ref` | A escolha de ferramentas pelo modelo usa um substituto determinístico, não um modelo em execução |
| Cursor de paginação vazio | OK | OK | Os cursores vazios e omitidos são testados separadamente em [`test_pagination.py`](../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) | Nenhum |
| Migração entre linguagens | INCONSISTENTE | OK | Uma [transcrição partilhada do protocolo](../../../03-GettingStarted/17-stateless-core/wire-transcript.json); [cartões](../../../03-GettingStarted/20-migrate-legacy-peer/cards) por linguagem; [matriz de capacidades](../03-GettingStarted/20-migrate-legacy-peer/capability-matrix.md) com [capturas datadas do Learn](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md) e uma sondagem moderna não suportada prevista | Go e Ruby são apenas notas de referência; as revisões alojadas no Foundry continuam NÃO VERIFICADAS |
| Orientações para colaboradores e atualidade das evidências | DESATUALIZADO | OK | [AGENTS.md](../AGENTS.md) usa 00–12, a linha C# 2.4.1 e uma regra explícita de substituição | Nenhum |

## Cobertura da lista de verificação normativa

| Item da lista de verificação | Lição | Teste | Resultado |
| --- | --- | --- | --- |
| M1 Sem sessões; os identificadores não são autorização | [3.17](../03-GettingStarted/17-stateless-core/README.md), [Segurança](../02-Security/README.md) | [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) (o chamador B tem o acesso negado ao identificador do chamador A); [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) | Testado |
| M2 Sem inicialização; por pedido `_meta`; `-32022` | [3.17](../03-GettingStarted/17-stateless-core/README.md), [primeiro servidor](../03-GettingStarted/01-first-server/README.md) | [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py); [`test_transcript.py`](../../../03-GettingStarted/17-stateless-core/test_transcript.py) | Testado |
| M3 `server/discover`; regras da sondagem stdio | [3.20](../03-GettingStarted/20-migrate-legacy-peer/README.md), [3.13](../03-GettingStarted/13-mcp-inspector/README.md) | [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) e portas | Testado |
| M4 `subscriptions/listen` | [3.19](../03-GettingStarted/19-subscriptions/README.md) | [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) | Testado (Python) |
| M5 Sem `ping`/`logging/setLevel`; por pedido `logLevel` | [guia de 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py); [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py) | Testado |
| M6 Adesão opcional a Tarefas; obter/atualização/cancelamento | [laboratório de Tarefas](../05-AdvancedTopics/mcp-tasks/README.md) | [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py); [`SelfTest.cs`](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/SelfTest.cs) | Testado |
| M7 MRTR `input_required`, novo ID, estado opaco associado | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_protocol.py`](../../../03-GettingStarted/18-multi-round-trip/test_protocol.py); [`test_mrtr.py`](../../../03-GettingStarted/tests/python/test_mrtr.py) | Testado |
| M8 `resultType`; desconhecido rejeitado; ausente apenas para pares mais antigos | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_result_type.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_result_type.py) | Testado |
| M9 Sem retoma de SSE; novo ID; segurança de repetição ao nível da aplicação | [laboratório do gateway](../05-AdvancedTopics/mcp-gateway-policy/README.md), [sidecars](../08-BestPractices/reliability-sidecars/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) | Testado |
| m1 Negociação de extensões | [laboratório de Tarefas](../05-AdvancedTopics/mcp-tasks/README.md), [eletiva Beta](../05-AdvancedTopics/mcp-beta-extensions/README.md) | [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py); [`test_events.py`](../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/test_events.py) | Testado |
| m2 Chaves de rastreio W3C em `_meta` | [laboratório do gateway](../05-AdvancedTopics/mcp-gateway-policy/README.md), [duas réplicas](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`test_two_replicas.py`](../../../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python/test_two_replicas.py) | Testado |
| m3 Determinístico `tools/list` ordem | [3.17](../03-GettingStarted/17-stateless-core/README.md) | [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) | Testado |
| m4 `Mcp-Method`, `Mcp-Name`, `Mcp-Param-*`; `400`/`-32020`; não são credenciais | [laboratório do gateway](../05-AdvancedTopics/mcp-gateway-policy/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`gateway.test.ts`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/typescript/test/gateway.test.ts) | Testado |
| m5 `ttlMs`/`cacheScope`; caches privados; o TTL não é consulta periódica | [laboratório de colocação em cache](../04-PracticalImplementation/caching/README.md) | [`test_caching.py`](../../../04-PracticalImplementation/samples/python/tests/test_caching.py); [`cache.test.ts`](../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) | Testado |
| m6 Recurso em falta `-32602`; aceitar o antigo `-32002` | [guia de 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py); [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) | `-32602` testado; aceitar `-32002` é ensinado (nenhum servidor de recursos antigo no elemento de teste) |
| m7 RFC 9207 `iss` | [Segurança](../02-Security/README.md) | `02-Security/samples/cimd-dcr-auth/test/flow.test.ts`; testes empresariais | Testado |
| m8 DCR `application_type` | [Segurança](../02-Security/README.md), [transcrição empresarial 07](../05-AdvancedTopics/mcp-enterprise-auth/transcripts/07-client-registration.md) | `cimd-dcr-auth` teste DCR; [`test_enterprise_auth.py`](../../../05-AdvancedTopics/mcp-enterprise-auth/solution/python/test_enterprise_auth.py) | Testado |
| m9 Credenciais indexadas pelo emissor | [Segurança](../02-Security/README.md) | `flow.test.ts`; testes empresariais de Python e TypeScript | Testado |
| m10 JSON Schema 2020-12; qualquer valor JSON; sem rede `$ref`; composição limitada | [Conceção de ferramentas](../08-BestPractices/tool-design/README.md) | [`test_tool_design.py`](../../../08-BestPractices/tool-design/solution/python/test_tool_design.py); testes de esquema de saída 3.20 | Testado |
| m11 Não `elicitation/complete`; modo URL para dados sensíveis | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_url_mode.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_url_mode.py) | Testado |
| m12 Alocação de erros | [guia de 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | `-32020` gateway, `-32021` Tarefas, `-32022` 3.17 | Testado; ensina-se «nunca emitir `-32002` ou `-32042`» |
| D1 Raízes, amostragem, registo de protocolo | [3.14](../03-GettingStarted/14-sampling/README.md), [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md), [5.6](../05-AdvancedTopics/mcp-sampling/README.md) | Substituições testadas: negação explícita de identificador em `test_advanced.py`; por pedido `logLevel` em [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py) | Substituições testadas; ensina-se a data de elegibilidade de 2027-07-28, não uma promessa de remoção |
| D2 HTTP+SSE antigo | [guia de 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | Legado sem `404` em `05-AdvancedTopics/tests/conftest.py` | Testado |
| D3 Amostragem `includeContext` | [5.6](../05-AdvancedTopics/mcp-sampling/README.md) | Nenhum | Ensina-se: nenhuma amostra atual envia Sampling |
| D4 Compatibilidade apenas com DCR | [Segurança](../02-Security/README.md) | Teste de recurso DCR mantido | Testado |
| Limites numéricos do PR 2710 | [guia de 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | Nenhum | Ensina-se: correção do gerador de esquemas sem impacto em tempo de execução |
| Ciclo de vida SEP-2596, processo SEP-1850 | [guia de 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | Nenhum | Ensina-se como processo, não como RPCs |
| Tokens de atualização SEP-2207 | [Optativa empresarial](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | Teste de token de atualização recusado | Testado |
| Acumulação de âmbitos SEP-2350 | [Laboratório de gateway](../05-AdvancedTopics/mcp-gateway-policy/README.md) | Testes de autenticação reforçada | Testado |
| Ordem dos metadados AS SEP-2351 | [Optativa empresarial](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | Teste de emissor com caminho | Testado |
| PR 2463 lista = conjunto autorizado, pode estar vazio | [guia de 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md), [laboratório de colocação em cache](../04-PracticalImplementation/caching/README.md) | Mudança de chamador em `test_caching.py` | Ensina-se; exercitam-se listas por chamador, mas não uma lista autorizada vazia |
| Paginação: cursor vazio, um âmbito, variação aleatória/recuo exponencial | [Paginação](../04-PracticalImplementation/pagination/README.md) | [`test_pagination.py`](../../../04-PracticalImplementation/samples/python/tests/test_pagination.py); `test_poll_delay_adds_bounded_jitter_and_backs_off_without_a_suggestion` | Testado |
| Cancelamento e enquadramento HTTP | [Funcionalidades do protocolo](../05-AdvancedTopics/mcp-protocol-features/README.md) | `test_http_request_contract_and_boundary` (`404` + `-32601`, `202` vazio) | Testado |
| Sinais de atividade SSE, `X-Accel-Buffering: no` | [Funcionalidades do protocolo](../05-AdvancedTopics/mcp-protocol-features/README.md) | `test_progress_commits_an_unbuffered_sse_response_and_plain_results_stay_json` | Testado |
| ciclo de vida de stdio, encerramento, unicidade de ID de pedido | [3.18](../03-GettingStarted/18-multi-round-trip/README.md), [em tempo real](../05-AdvancedTopics/mcp-realtimestreaming/README.md) | testes de fecho de stdin; teste de ID de pedido em [`test_traces.py`](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | Testado |
| Sem segredos nos formulários; Roots não impõe limites; conclusões limitadas a 100 | [3.18](../03-GettingStarted/18-multi-round-trip/README.md), [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md) | Testes de segredos em frames em `test_url_mode.py` | Formulários testados; ensina-se o limite de 100 (nenhuma amostra do curso implementa conclusões) |
| SEP-2484 é um requisito SEP | [README de conformidade](../.github/conformance/README.md) | Nenhum | Ensina-se |
| Extensão: Apps (Estável) | [3.15](../03-GettingStarted/15-mcp-apps/README.md) | Projeto existente de anfitrião Apps | Ensina-se com comparação de anfitrião sem interface de utilizador |
| Extensão: EMA, credenciais de cliente (Estável) | [Optativa empresarial](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | [`test_enterprise_auth.py`](../../../05-AdvancedTopics/mcp-enterprise-auth/solution/python/test_enterprise_auth.py) | Testado (emissores locais) |
| Extensão: Tasks (Beta) | [Laboratório de Tasks](../05-AdvancedTopics/mcp-tasks/README.md) | `Mcp-Name` é o ID da tarefa; cancelar não significa concluir | Testado |
| Extensão: Skills, Server Cards, Events (Beta) | [Página de comparação](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) | `test_discover_vs_trust.py`; `test_events.py` | Testado (optativa) |
| Extensão: Experimental | [Página de comparação](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) | Nenhum | Ensina-se: fixar revisões, apenas optativas |

## Resumo das alterações

| Secção breve | Item | O que mudou | Ficheiros | Testes | Resultado |
| --- | --- | --- | --- | --- | --- |
| §1, §6.1 | Lacuna 1: colocação em cache privada | Cliente de cache com dois principais; uma `listChanged` invalidação; MRTR nunca é colocado em cache | [`caching/`](../04-PracticalImplementation/caching/README.md) | `test_caching.py` (13), `cache.test.ts` (8) | Aprovado |
| §1, §6.2 | Lacuna 2: escutar e recuperar | Lição 3.19 com dois fluxos capturados, nova escuta e uma chave de operação | [`19-subscriptions/`](../03-GettingStarted/19-subscriptions/README.md) | `test_subscriptions.py` (14) | Aprovado |
| §1, §6.3 | Lacuna 3: Tasks duradouras | Laboratório de Tasks em Python e C# (Pacote Tasks 2.4.1) | [`mcp-tasks/`](../05-AdvancedTopics/mcp-tasks/README.md) | `test_tasks.py` (21), `SelfTest.cs` | Aprovado |
| §1, §6.5 | Lacuna 4: gateway | `x-mcp-header` espelhamento, política autenticada, autenticação reforçada e rastreio W3C | [`mcp-gateway-policy/`](../05-AdvancedTopics/mcp-gateway-policy/README.md) | Python 44, TypeScript 27 | Aprovado |
| §1, §6.7 | Lacuna 5: gate de migração | Lição 3.20 com pares congelados em cinco linguagens | [`20-migrate-legacy-peer/`](../03-GettingStarted/20-migrate-legacy-peer/README.md) | Python 25; TypeScript 30; C# 7; Rust 13; Java 19 | Aprovado |
| §2 | Cartões de migração de SDK | Cartões de TypeScript, Python, C#, Rust e Java; Go/nota de referência de Ruby; notas sobre níveis e ferramentas | [`cards/`](../../../03-GettingStarted/20-migrate-legacy-peer/cards) | Conjuntos de testes da lição 3.20 | Aprovado |
| §2, §4 | C# 2.4.1 | Pins alterados de 2.4.0 após testes de regressão; pacote Tasks adicionado | `.csproj` ficheiros nos módulos 03–05 | Conjuntos de testes NuGet | Aprovado |
| §3 | Linhas da matriz de lacunas | Todas as 36 linhas estão agora OK com notas residuais | Ver [matriz de lacunas](#updated-gap-matrix) | Conforme listado | Aprovado |
| §4 | Sonda de prontidão 3.18 | A sonda aguarda uma resposta real; nenhuma asserção foi enfraquecida | [`readiness.py`](../../../03-GettingStarted/18-multi-round-trip/readiness.py) | execução de §10 | Aprovado |
| §4 | Paridade entre Java e Rust | Java 3.17 apenas com núcleo/ficheiros de teste 3.18 e adaptação do Java 3.20 para pares antigos; Rust 3.17 com a seleção Discover | `17-stateless-core/solution/{java,rust}`, `18-multi-round-trip/solution/java`, `20-migrate-legacy-peer/solution/java` | Conjuntos de testes Maven e Cargo | Aprovado |
| §4 | Ressalvas de alojamento | As páginas do Foundry indicam que a revisão de um ponto final alojado não é atestada | [`16-foundry-toolbox`](../03-GettingStarted/16-foundry-toolbox/README.md), [`mcp-foundry-toolbox`](../05-AdvancedTopics/mcp-foundry-toolbox/README.md) | Nenhum (prosa) | Concluído |
| §5 | 3.14, 5.4, 5.6, 3.2, 3.13 | Rótulos de navegação antigos retirados, URLs mantidos; frases sobre o ciclo de vida reformuladas | READMEs das lições | Nenhum (prosa) | Concluído |
| §5 | Tempo real e processos auxiliares | «Perguntar novamente mais tarde», «avisar-me quando mudar», «dizer-me como está a correr», lado a lado, com um rastreio de falha para cada um | [`traces/`](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | `test_traces.py` (20) | Aprovado |
| §6.4 | Consentimento no modo URL | Modo formulário vs. modo URL, destino exato, consentimento, sem pré-carregamento, nova tentativa para obter o resultado | `18-multi-round-trip/solution/{python,java}` | `test_url_mode.py` (22), `UrlClientTest` | Aprovado |
| §6.6 | Discover não é confiança | Registo, Server Cards, `server/discover` e `tools/list` comparados; local `server.json` | [`discover-vs-trust/`](../06-CommunityContributions/discover-vs-trust/README.md) | `test_discover_vs_trust.py` (37) | Aprovado |
| §6.8 | Optativa empresarial | Delegação do utilizador, M2M, EMA ID-JAG, três audiências, alternativa | [`mcp-enterprise-auth/`](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | Python 33, TypeScript 13 | Aprovado |
| §6.9 | Duas réplicas | Processos separados, armazenamento partilhado, réplica reciclada, latência e rastreios | [`two-replicas/`](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | `test_two_replicas.py` (7) | Aprovado; ACA NÃO VERIFICADO |
| §3 | Conceção de ferramentas | Resultados estruturados e segurança dos esquemas | [`tool-design/`](../08-BestPractices/tool-design/README.md) | `test_tool_design.py` (37) | Aprovado |
| §3 | Extensões beta | Comparação identificada por fase e uma optativa Events | [`mcp-beta-extensions/`](../05-AdvancedTopics/mcp-beta-extensions/README.md) | `test_events.py` (17) | Aprovado |
| §3, §7 | Gate de conformidade | Conjuntos de testes de cliente e servidor fixados; controlos negativos; transmissão em fluxo/identidade/correção da origem no servidor canónico | [`conformance.yml`](../../../.github/workflows/conformance.yml), [`client.py`](../../../.github/conformance/client.py), [gateway](../../../03-GettingStarted/17-stateless-core/solution/python/server.py) | 32 cenários de cliente, 37 cenários de servidor de testes, ambos os controlos negativos e testes de regressão do gateway | Os testes com servidor de testes passam sem problemas; a amostra da lição mantém 29 verificações de base com âmbito explícito |
| §7 Posteriormente | Observações remotas datadas | Foi capturada uma sonda de descoberta de julho recusada e uma ligação legada escolhida de forma independente que negociou 2025-06-18; sem credenciais nem chamadas de ferramentas | [`remote-observations/`](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md), [`observe_learn.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/observe_learn.py) | Cinco `RemoteObservationTests` no conjunto de testes de migração de 25 testes; apenas pares locais e frames retidos | Aprovado; sem afirmações de suporte remoto em julho |
| §8 | Cobertura | Cada item da lista de verificação foi mapeado | Ver [cobertura](#coverage-of-the-normative-checklist) | Conforme listado | Concluído |
| §0.7 | Orientações para contribuidores | Âmbito 00–12, tabela de SDK datada, regra de substituição | [AGENTS.md](../AGENTS.md), [registo de alterações](../changelog.md) | Nenhum (prosa) | Concluído |
| §10 | Correção da coleção | Sem `pytest` em módulo 05 executa apenas o conjunto de testes do módulo | [`pytest.ini`](../../../05-AdvancedTopics/pytest.ini) | 33 aprovados | Aprovado |

## Definições de conclusão do roteiro

| Fase | Definição de conclusão | Estado |
| --- | --- | --- |
| Agora | Sem afirmação universal sobre o handshake ou a primeira chamada no percurso do formando | Cumprido: lições de Inspector e cliente reformuladas; a transcrição partilhada envia `tools/list` primeiro |
| Agora | O teste de cache falha se as chaves forem partilhadas entre principais | Cumprido: `test_caching.py` testes de partição e de mudança de chamador |
| Agora | O CI indica a versão, a revisão e o cenário exatos a montante; uma fixture negativa faz o trabalho falhar | Cumprido: `conformance.yml` fixa versão, revisão e conjunto de requisitos; `broken_server.py` falha `sep-2575`. [Provas do GitHub Actions](#observed-github-actions) na revisão indicada |
| Agora | Patch .NET avaliado | Cumprido: 2.4.1 revisto e pins atualizados |
| A seguir | Foram capturados dois fluxos separados | Cumprido: gravador wire 3.19 |
| A seguir | Uma tarefa sobrevive ao reinício do cliente; Tasks não são usadas sem ativação explícita | Cumprido: `test_tasks.py` |
| A seguir | Consistência entre cabeçalho/e corpo e identidade verificadas | Testes do gateway aprovados |
| A seguir | Nenhum teste necessita de credenciais de produção | Apenas emissores locais, pares loopback e dados congelados |
| Mais tarde | Matriz de capacidades com evidências ou um motivo UNVERIFIED para cada célula | Cumprido: [matriz de capacidades](../03-GettingStarted/20-migrate-legacy-peer/capability-matrix.md) |
| Mais tarde | Observações remotas datadas | Cumprido para o endpoint público Learn: [frames com data/hora UTC e reprodução](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md) separar a sonda de julho, que se espera não ser suportada, de um catálogo de 2025-06-18. Foundry e hosts interativos permanecem UNVERIFIED |
| Mais tarde | Voltar a verificar as extensões Beta e o objetivo de março de 2027 após a publicação | Adiado até existir uma revisão estável etiquetada, conforme exigido pelo brief |

### Aceitação da implementação reconciliada

O gate de smoke do servidor da fase Agora não abrangia toda a recomendação §3. O
acompanhamento fornece o cliente SDK com reconhecimento de cenários, os 32 cenários de cliente
obrigatórios, um job de CI de cliente separado e resultados retidos. As
[limitações de conformidade](../.github/conformance/README.md#read-the-results-with-care)
continuam a distinguir a cobertura completa de fixtures do servidor da cesta canónica, e
os cenários informativos não suportados das falhas obrigatórias.

Os itens de implementação anteriormente em aberto foram reconciliados com os respetivos commits
e evidências de execução. O acompanhamento da tradução é excluído a pedido do utilizador
porque as traduções são geradas automaticamente.

## Decisões em aberto e predefinições

Os responsáveis pela manutenção devem confirmar estas predefinições.

1. **Gate de interoperabilidade obrigatório:** Python mais TypeScript. O destino canónico de
   conformidade é o servidor Python da lição 3.17.
2. **Extensões garantidas:** Apps (Estáveis) e Tasks (Beta). Tudo o resto é
   opcional.
3. **Implementação na cloud paga:** opcional, não é um resultado avaliado.
4. **Sem garantias para todas as células:** Os limites das extensões de Java, as duas ressalvas dos serviços alojados
   e a ausência do módulo Go são indicados na matriz de capacidades.
5. **Pin de conformidade:** o brief indicava v0.1.16, anterior ao conjunto de requisitos de julho
   conjunto de requisitos. O gate fixa `0.2.0-alpha.12` em `c37eec8` com
   `--requirements 2026-07-28`. Substitua-o pela primeira versão estável que
   inclua o conjunto de julho.

### Notas para os responsáveis pela manutenção

- TypeScript, C# e Rust `Auto` recorrem a `initialize` após um stdio
  `-32010`. Os laboratórios protegem contra essa regressão; esta proteção é prática, não uma
  regra da especificação. Ainda não foi registado nenhum problema a montante.
- O proxy npm interno aparece nos `resolved` URLs de alguns ficheiros de lock.
- As amostras de Aspire e Foundry ainda obtêm transitivamente pacotes MCP mais antigos.
- `openai==3.61.0` (um pin do Dependabot a montante) não estava no
  espelho; a instalação de CI do módulo 05 não pôde ser reproduzida localmente.
- markdownlint (regras predefinidas) não apresenta novas ocorrências de regras em comparação com a
  confirmação base, exceto o comprimento da linha (MD013, a linha de base existente) e um MD034 em
  `08-BestPractices/tool-design/README.md`. Esse endereço de correio eletrónico sem adornos é intencional:
  `test_lesson_readme_lists_every_fixture_request` verifica se o README
  contém literalmente cada pedido de fixture.

## Itens UNVERIFIED

| Item | Motivo |
| --- | --- |
| Execuções locais do Windows com Python 3.13.17 | Apenas 3.13.14 estava disponível localmente; o fluxo de trabalho Linux observado está configurado para 3.13.17 |
| Restauros de npm e PyPI públicos | Os restauros usaram um mirror interno |
| Cenários informativos do gate do cliente | Sete extensões não implementadas/casos pós-lançamento são mantidos como não suportados, sem serem pontuados para julho. Os cenários obrigatórios são exercitados |
| Inspector 2.17.0 | Requer uma sessão de browser interativa |
| Política APIM | Não aplicada; exigiria um gateway pago |
| Implementação ACA com duas réplicas | Opcional pago |
| Entra ou Okta reais, SAML, fluxo de browser PKCE | Apenas emissores locais, por conceção |
| Amostras Rust locais no Windows que necessitam de um compilador C | Não há compilador na máquina local; os respetivos jobs de CI de amostra passaram em Linux na revisão indicada |
| Integração do host AI Toolkit do módulo 10 | O respetivo job de CI da amostra offline passou; isso não exercita o host real do AI Toolkit |
| Revisões alojadas no Foundry e interoperabilidade com hosts interativos | A observação remota datada abrange apenas o endpoint público Learn e o cliente SDK Python; não foram usados endpoint de tenant, credenciais reais, Inspector nem VS Code |
| Java 3.20: Spring AI `protocol: MODERN`; `-32022`, `-32020`, `-32021` de um peer real | A suite usa o SDK diretamente; nenhum peer congelado envia esses erros, pelo que um transporte stub os cobre |
| Especificação de Tasks além de `ext-tasks@cc9aaac` | A extensão Beta pode mudar |
| Tasks de TypeScript ou Rust; Rust 3.18; subscrições não Python | Fora das linguagens obrigatórias do brief |

## Acompanhamento da tradução

Excluído a pedido do utilizador: as traduções são geradas automaticamente.
Não foram alterados ficheiros traduzidos nem a configuração de tradução.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->