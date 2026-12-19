# Inventário de migração do MCP 2026-07-28

Esta lição tem como alvo a [especificação do MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Data do inventário:** 2026-12-04.
**Referência:** `752147d06c4577ba597d187625e29159ffa7b783`.
**Estado:** inventário com resultados da migração da camada 1, da remoção da camada 2 e dos exemplos da camada 3;
não é um certificado de conclusão de todo o repositório.
Os resultados da camada 1 (migração) estão registrados em
[Resultados da camada 1](#layer-1-outcomes-migration-pr). As exclusões efetivas estão registradas
no [registro de remoções](#removal-ledger) e os
[resultados da camada 2](#layer-2-outcomes-removal-pr). Os novos exemplos executáveis e
as lacunas restantes estão registrados em [Resultados da camada 3](#layer-3-outcomes-feature-pr).

## Escopo e método

Antes de editar qualquer arquivo do repositório, todos os 13.887 caminhos rastreados foram enumerados.
Arquivos de texto, incluindo todas as traduções rastreadas, foram pesquisados em busca dos padrões solicitados de
versão, ciclo de vida, Roots, Sampling, Logging, transporte, Tasks e progresso.
Os manifestos de dependências foram inventariados independentemente das ocorrências de palavras-chave.
O inventário encontrou 77 manifestos, 160 arquivos README de exemplo ou módulos em inglês/de amostra
em Markdown, 156 arquivos em inglês que correspondiam a termos antigos ou novos do protocolo e
2.896 arquivos correspondentes traduzidos em 55 diretórios de idiomas.
Esses são números de arquivos, não de exemplos com problemas.

As buscas incluíram `2025-11-25`, `protocolVersion`, `MCP-Protocol-Version`,
`initialize`, `notifications/initialized`, `Mcp-Session-Id`, armazenamentos de sessão,
roteamento persistente, `roots/list`, `list_roots`, `listRoots`, callbacks de roots/de alteração
de notificações, `sampling/createMessage`, `create_message`, `createMessage`,
`sampling_callback`, `logging/setLevel`, `set_logging_level`,
`ctx.log/debug/info/warning/error`, `send_log_message`, `notifications/message`,
`ping`, `send_ping`, assinaturas de recursos, `Last-Event-ID`, `tasks/result`,
`tasks/list`, `-32002`, e progresso do cliente para o servidor.
O conjunto de extensões também incluiu notebooks, scripts, manifestos e arquivos de lock.

A maioria dos exemplos já havia sido portada em alterações anteriores. A ocorrência de uma palavra não
é prova de comportamento legado no protocolo. Por exemplo, testes negativos afirmam que um
cabeçalho removido está ausente; a lição de Apps tem uma ferramenta comum chamada `ping`; e Java
usa `initialize` para um gerador de chaves. Nenhum deles é uma mensagem de manutenção de conexão do protocolo.

## Fontes oficiais e diferenças em relação à solicitação

Leia antes de classificar os exemplos:

- [Changelog final](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
- [Registro de recursos obsoletos](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
- [Blog da versão candidata](https://blog.modelcontextprotocol.io/posts/2026-07-28-release-candidate/)
- [Obsolescências do SDK do Python](https://py.sdk.modelcontextprotocol.io/deprecated/)
- [Lição de migração existente](../01-CoreConcepts/mcp-2026-07-28.md)
- [Regras finais de versionamento](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)
- [Regras finais do MRTR](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr)
- [Extensão Tasks](https://modelcontextprotocol.io/extensions/tasks)

| Grupo de recursos solicitado | Estado verificado e consequência para a implementação |
| --- | --- |
| Handshake, cabeçalho de sessão do protocolo, mensagem de manutenção de conexão do protocolo | Removidos do núcleo moderno; preserve testes negativos e documentação intencional de compatibilidade, não o uso ativo recomendado. |
| Recursos Roots, Sampling e Logging | Obsoletos, não removidos; a remoção elegível mais cedo é em uma revisão em ou após 2027-07-28. Não os introduza em novos exemplos. |
| Substituição do Sampling | O registro normativo recomenda APIs diretas do provedor. O MRTR altera a entrega do payload Sampling, que continua obsoleto; não torna o Sampling um recurso ativo e não obsoleto. Prefira os exemplos existentes de integração direta com o provedor. |
| Elicitation | Use o MRTR. Os `inputRequests` valores finais contêm `method` e `params`; não copie o formato obsoleto do `type`/`schema` blog da versão candidata. |
| Substituição do Roots | Use argumentos explícitos de ferramentas, URIs de recursos ou configuração do servidor. Uma solicitação Roots incorporada é suporte à compatibilidade, não o design novo preferido. |
| Metadados da solicitação | A versão do protocolo e os recursos do cliente são obrigatórios; a identidade do cliente é SHOULD, não MUST. Envie a identidade nestes exemplos. Ela não é autenticação. |
| Descoberta e roteamento HTTP | Implemente a descoberta; replique o método e a versão do protocolo nos cabeçalhos HTTP. `Mcp-Name` aplica-se a operações nomeadas, não indiscriminadamente a todas as RPCs. |
| Resultados e dicas de cache | Resultados comuns do núcleo usam `complete`; o MRTR usa `input_required`. Resultados concluídos de descoberta que podem ser armazenados em cache/de listagem/e leitura exigem `ttlMs` e `cacheScope`; nem todo resultado pode ser armazenado em cache. |
| Tasks | A extensão introduz `resultType: "task"`. Preserve-o em vez de forçar toda resposta a `complete`. Use get/update/cancel; as operações removidas de resultado/de listagem não são substitutas. |
| Notificações e streaming | Use assinaturas de alterações em respostas POST com adesão explícita. O progresso vai do servidor para o cliente e é vinculado à solicitação. Não há GET independente nem retomada/de reprodução de eventos. |
| Logs | Prefira o registro da linguagem em stderr e o OpenTelemetry. O registro de protocolo por solicitação continua sendo um comportamento de compatibilidade obsoleto, não um novo exemplo de observabilidade. |
| Autorização e esquemas | Valide um emissor presente antes do resgate do código; vincule as credenciais ao emissor; prefira o pré-registro por CIMD/em vez de DCR. Use suporte real a JSON Schema 2020-12, incluindo referências locais e validação com limites. |
| Auditoria de zero correspondências literais | Incompatível com as traduções mantidas, o relatório histórico de migração obrigatório/e os avisos, testes negativos e payloads válidos de compatibilidade incorporados. Relate as correspondências brutas e classifique cada exceção; não exclua testes úteis nem reescreva a história para forçar zero correspondências. |

A afirmação do registro de obsolescências de que nenhum recurso foi removido *de acordo com
a política de ciclo de vida* não anula as remoções incompatíveis introduzidas no changelog.
A especificação final, não o antigo blog da versão candidata, é a referência.

## Suporte dos SDKs

As notas de versão foram verificadas, em vez de inferir o suporte ao protocolo a partir de uma versão
principal. O requisito mínimo de suporte e o alvo/fixado e testado pelo repositório são distintos.
Mantenha os alvos atuais exigidos por [AGENTS.md](../AGENTS.md), em vez de
rebaixar exemplos já migrados para uma primeira versão com suporte.
Nenhum exemplo é LEGACY apenas porque falta um compilador local ou um espelho de pacotes.

| SDK | Primeiro suporte estável comprovado pelas notas de versão | Alvo existente do repositório | Ressalvas |
| --- | --- | --- | --- |
| Python | [2.0.0](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.0.0) | 2.3.0 | Use `MCPServer` e `Client`modernos; inspecione o tráfego real de descoberta. |
| TypeScript/SDK modular de JavaScript | [núcleo 2.0.0](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/%40modelcontextprotocol%2Fcore%402.0.0) e pacotes modulares correspondentes | 2.4.0; adaptador Node 2.1.2 | O antigo adaptador monolítico/legado não é o alvo. Os pacotes têm versões de adaptador independentes. |
| C# | [2.0.0](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.0.0) | 2.4.0, net10.0 | Verifique a negociação/por solicitação, não apenas as referências aos pacotes. |
| Java | [2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0) | 2.2.0 | Use `io.modelcontextprotocol.modern`. As notas de versão declaram explicitamente que as extensões modernas do cliente ainda não são compatíveis. |
| Spring AI | [versão 2.1.0 verificada com suporte](https://github.com/spring-projects/spring-ai/releases/tag/v2.1.0) | 2.1.0 | A configuração explícita `MODERN` está presente nas configurações do servidor. A primeira versão com suporte não foi estabelecida de forma independente. |
| Rust | [rmcp 3.0.0](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0) | 3.12.1 | `serve()` sozinho ainda seleciona o ciclo de vida legado; use o ciclo de vida de descoberta explícito. |
| Inspector | [versão estável atual 2.17.0](https://github.com/modelcontextprotocol/inspector/releases/tag/2.17.0) | 2.17.0 | A versão inclui correções de segurança. Não substitua por um padrão mais antigo do espelho. |

## Inventário e decisões dos exemplos

Caminhos com chaves enumeram pastas irmãs, não projetos adicionais que não tenham sido examinados.
`ok` significa que o inventário estático não identificou nenhum uso proibido ativo; a execução
continua **NÃO VERIFICADA** até ser registrada abaixo. Uma versão compatível do SDK não é uma
afirmação de que todas as extensões opcionais estão implementadas. Os manifestos de teste compartilhados herdam
o SDK do exemplo ao qual pertencem; exemplos que usam apenas SDKs de nuvem não são SDKs de servidor MCP.

| arquivo/pasta | lição | linguagem/SDK | recursos usados | estado (removido/obsoleto/ok) | o SDK é compatível com 2026-07-28? (Sim/Não + versão) | decisão (MIGRAR / REMOVER / LEGADO / MANTER) |
| --- | --- | --- | --- | --- | --- | --- |
| `02-Security/samples/cimd-dcr-auth` | Segurança | SDK modular de TypeScript | HTTP moderno, CIMD, verificações de emissor, compatibilidade explícita com DCR | ok | Sim, 2.4.0 | MANTER |
| `03-GettingStarted/01-first-server/solution/{dotnet,java,python,rust,typescript}` | Primeiro servidor | C#, Spring AI, Python, Rust, TypeScript | Descoberta, ferramentas, stdio/HTTP, metadados | ok | Sim, 2.4.0 / 2.1.0 com Java 2.2.0 / 2.3.0 / 3.12.1 / 2.4.0 | MANTER |
| `03-GettingStarted/02-client/solution/{dotnet,java,python,rust,server,typescript}` | Cliente | C#, Java, Python, Rust, TypeScript | Descoberta moderna e chamadas à calculadora | ok | Sim, 2.4.0 / 2.2.0 / 2.3.0 / 3.12.1 / 2.4.0 | MANTER |
| `03-GettingStarted/02-client/client_example_{csharp.cs,java.java,python.py,typescript.ts}` | Listagens de clientes | C#, Java, Python, TypeScript | Exemplos modernos de cliente cobertos pelas suítes | ok | Sim, a suíte correspondente fixa a versão | MANTER |
| `03-GettingStarted/02-client/client_example_rust.rs` | Listagem de cliente órfã | Rust | Legado `serve()` e caminho inexistente da calculadora irmã | removido | Sim, rmcp 3.12.1 é compatível com a substituição | REMOVER: concluído na camada 2; duplicata da solução Rust executável |
| `03-GettingStarted/03-llm-client/solution/{dotnet,java,python,rust,typescript}` | Cliente de modelo | C#, Java, Python, Rust, TypeScript | Integração direta com o provedor e despacho de ferramentas | ok | Sim, os manifestos correspondentes usam alvos atuais | MANTER |
| `03-GettingStarted/04-vscode/solution` | VS Code | Configuração do host | Iniciar calculadora local | ok | Sim, servidores referenciados modernos; suporte do host é independente | MANTER |
| `03-GettingStarted/05-stdio-server/solution/{dotnet,python}` | Stdio | C#, Python | Transporte local moderno | ok | Sim, 2.4.0 / 2.3.0 | MANTER |
| `03-GettingStarted/05-stdio-server/solution/typescript` | Stdio | TypeScript | Servidor modular atual, mas descrição de pacote obsoleta | ok | Sim, 2.4.0 | MIGRAR: corrigir o rótulo da especificação e verificar o executável. **Concluído na camada 1:** `package.json` a descrição agora diz 2026-07-28; compilação, protocolo bruto stdio e Inspector 2.17.0 verificados (ver resultados) |
| `03-GettingStarted/06-http-streaming/solution/{dotnet,python}` | HTTP com streaming | C#, Python | Progresso vinculado à solicitação e chamadas sem estado | ok | Sim, 2.4.0 / 2.3.0 | MANTER |
| `03-GettingStarted/06-http-streaming/solution/java/{calculator-client,calculator-server}` | HTTP com streaming | Java/Spring AI | Cliente moderno, servidor MODERN, progresso | ok | Sim, 2.2.0 / Spring AI 2.1.0 | MANTER |
| `03-GettingStarted/06-http-streaming/solution/rust/{calculator-httpclient,calculator-httpserver}` | HTTP com streaming | Rust | Descoberta explícita, HTTP sem estado | ok | Sim, 3.12.1 | MANTER |
| `03-GettingStarted/07-aitk/solution` | Tarefa do toolkit | Listagem em Python | Ferramenta de raiz quadrada da calculadora | ok | Sim, solução referenciada em Python 2.3.0 | MANTER |
| `03-GettingStarted/10-advanced/code/{python,typescript}` | Servidor avançado | Python/TypeScript | Esquemas e manipuladores de ferramentas de baixo nível | ok | Sim, 2.3.0 / 2.4.0 | MANTER |
| `03-GettingStarted/11-simple-auth/code/basic/{python,typescript}` | Autenticação local com bearer | Python/TypeScript | Endpoint moderno protegido | ok | Sim, 2.3.0 / 2.4.0 | MANTER |
| `03-GettingStarted/11-simple-auth/code/jwt-lab/{python,typescript}` | Laboratório de JWT | Bibliotecas JWT, sem SDK MCP | Exercícios de verificação de tokens | ok | Sim, por meio de exemplos de autenticação moderna associados; sem dependência MCP independente | MANTER |
| `03-GettingStarted/11-simple-auth/solution/{python,typescript}` | Autenticação com escopo | Python/TypeScript | Tokens de acesso JWT e ferramentas modernas | ok | Sim, 2.3.0 / 2.4.0 | MANTER |
| `03-GettingStarted/14-sampling/code/python` | Solicitações de modelo controladas pelo cliente | Python | Incorporação de Sampling obsoleto via MRTR, callback do provedor, comparação direta com LLM | obsoleto | Sim, 2.3.0; não é uma exceção por SDK sem suporte | REMOVER: concluído na camada 2; substituições por integração direta com o provedor e Elicitation vinculadas |
| `03-GettingStarted/14-sampling/solution/python` | Atribuição de descrição do produto | Python | Mesmo payload de Sampling obsoleto via MRTR | obsoleto | Y, 2.3.0 | REMOVER: feito na camada 2; pontos úteis de aprendizado mantidos na nota substituta |
| `03-GettingStarted/15-mcp-apps/{assignment/typescript/my-app,code/typescript/my-app,ext-apps/examples/basic-host}` | MCP Apps | TypeScript; ext-apps | Recursos de UI, host em sandbox, chamadas de ferramentas do app | ok | Y, core 2.4.0; ext-apps 2.0.4 | MANTER; distinguir o nome da ferramenta do aplicativo da RPC removida do core |
| `03-GettingStarted/15-mcp-apps/code/typescript` | Inicializador de Apps | wrapper npm | Iniciar projeto filho | ok | Y via manifesto filho | MANTER |
| `03-GettingStarted/16-foundry-toolbox/python` | Foundry Toolbox | Python/SDK do provedor | Descoberta do Toolbox em serviço externo | ok | Y, MCP 2.3.0; serviço ativo não verificado | MANTER |
| `03-GettingStarted/samples/{csharp,java/calculator,javascript,python,rust,typescript}` | Calculadoras | Todos os seis idiomas principais | Ferramentas, descoberta, transportes modernos | ok | Y, pins do destino atual | MANTER |
| `03-GettingStarted/tests/{dotnet,javascript,python}` | Verificações compartilhadas | C#, Node, Python | Comportamento moderno positivo e afirmações negativas sobre métodos removidos | ok | Y, pins das amostras responsáveis | MIGRAR apenas os testes vinculados às amostras alteradas/removidas; manter as afirmações negativas |
| `04-PracticalImplementation/samples/csharp/{src/AppHost,src/Calculator,src/ServiceDefaults,tests}` | Implantação prática | C#/Aspire | HTTP moderno e padrões de serviço | ok | Y, MCP 2.4.0; projetos de infraestrutura não têm dependência de MCP | MANTER |
| `04-PracticalImplementation/samples/java/containerapp` | Segurança de conteúdo | Java/LangChain4j | Chamadas modernas de ferramentas e provedor externo de segurança | ok | Y, cliente moderno configurado; provedor requer credenciais | MANTER |
| `04-PracticalImplementation/samples/{javascript,typescript,python}` | Servidores práticos | JavaScript, TypeScript, Python | Ferramentas modernas/recursos/prompts | ok | Y, 2.4.0 / 2.3.0 | MANTER |
| `04-PracticalImplementation/pagination` | Paginação | Python | Listagem limitada e cursores | ok | Y, conjunto de testes Python compartilhado 2.3.0 | MANTER |
| `05-AdvancedTopics/samples` e requisitos da raiz | Conjunto avançado compartilhado | Python | Identificadores explícitos, elicitação MRTR, progresso, provedor direto, transporte em fila | ok | Y, 2.3.0 | MANTER; ampliar a cobertura de idiomas separadamente |
| `05-AdvancedTopics/mcp-root-contexts` | Contexto explícito | Conjunto compartilhado do Python | Argumentos explícitos/recursos e identificadores autorizados, não a capacidade Roots | ok | Y, 2.3.0 | MANTER: já é uma substituição útil |
| `05-AdvancedTopics/mcp-sampling` | Geração direta com provedor | Conjunto compartilhado do Python | API Responses do provedor, não Sampling do protocolo | ok | Y, 2.3.0 | MANTER: substituição recomendada pelo registro |
| `05-AdvancedTopics/mcp-oauth2-demo` | OAuth | Java/Spring AI | Servidor protegido MODERNO | ok | Y, 2.2.0 / 2.1.0 | MANTER |
| `05-AdvancedTopics/web-search-mcp` | Busca na Web | Conjunto compartilhado do Python | Ferramentas de busca e chamadas diretas ao provedor | ok | Y, 2.3.0 | MANTER |
| `05-AdvancedTopics/mcp-foundry-agent-integration` | Integração com agentes | Python/notebook | Ponte MCP local e limite da nuvem | ok | Y, pin compartilhado 2.3.0; serviço ativo não verificado | MANTER |
| `05-AdvancedTopics/mcp-foundry-toolbox/{python,dotnet/Caller,dotnet/HostedAgent,dotnet/tests}` | Agente hospedado | Provedor/SDKs de agente | Aprovação de toolbox externa e busca de ferramentas | ok | Sem SDK de servidor MCP direto; protocolo externo não verificado | MANTER; preservar explicitamente as ressalvas sobre a versão do serviço |
| `06-CommunityContributions/samples/python` | Contribuição de CSV | Python | Ferramentas modernas e entrada CSV limitada | ok | Y, 2.3.0 | MANTER |
| `07-LessonsfromEarlyAdoption/samples/python` | Cenários de adoção inicial | Python | Ferramentas modernas e testes isolados do provedor | ok | Y, 2.3.0 | MANTER |
| `08-BestPractices/samples/python` | Práticas recomendadas | Python | Validação de ferramentas, comportamento limitado, metadados modernos | ok | Y, 2.3.0 | MANTER |
| `08-BestPractices/reliability-sidecars/python` | Componente auxiliar de confiabilidade | Python, sem dependência de MCP | Novas tentativas e idempotência no nível do aplicativo | ok | Sem SDK de rede; pode ser usado junto com servidores modernos | MANTER |
| `09-CaseStudy/docs-mcp/solution/python` | Recuperação de documentação | Python | Ferramentas modernas de documentação e planos de estudo | ok | Y, 2.3.0 | MANTER |
| `09-CaseStudy/docs-mcp/solution/scenario3` | Documentação do editor | Configuração do host | Servidor externo no VS Code | ok | Host externo/comportamento do servidor não verificado | MANTER |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/{lab2/code,lab3/code/weather_mcp,lab4/code/github_mcp_server}` e pyproject da raiz | Laboratórios de fluxo de trabalho | Python | Navegador/clima/Ferramentas do GitHub, descoberta, aprovações explícitas | ok | Y, 2.3.0 | MANTER |
| `11-MCPServerHandsOnLabs/solution` e requirements-test | Banco de dados/Laboratórios de RAG | Python | Ferramentas modernas, MRTR, chamada obsoleta de registro de protocolo | obsoleto | Y, 2.3.0 | MIGRAR a emissão de registros para stderr e atualizar as verificações dependentes/docs. **Concluído na camada 1:** `sales_summary` registros para stderr via `logging`; teste de rede, cinco READMEs de laboratório e `VALIDATION.md` atualizado (consulte os resultados) |
| `00-Introduction`, `01-CoreConcepts`, `02-Security`, `03-GettingStarted`, `04-PracticalImplementation`, `05-AdvancedTopics`, `06-CommunityContributions`, `07-LessonsfromEarlyAdoption`, `08-BestPractices`, `09-CaseStudy`, `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit`, `11-MCPServerHandsOnLabs`, `12-tooling` Texto didático em inglês | Currículo | Documentação e trechos de código incorporados | Explicações atuais e referências históricas à/descontinuação | ok | Aplicar a tabela do SDK responsável aos trechos de código | MIGRAR recomendações residuais/apenas de navegação; preservar avisos precisos |
| `01-CoreConcepts/mcp-2026-07-28.md` | O que mudou | Comparação histórica | Intencional antes dos exemplos/depois na rede | ok | Não é uma amostra legada executável | MANTER; nunca excluir |
| `AUDIT_REPORT.md`, `REMEDIATION_REPORT.md`, `changelog.md` | Evidências históricas | Documentação | Revisões anteriores e limitações registradas | ok | Não são amostras executáveis | MANTER o histórico; acrescentar os resultados atuais |
| `translations/**`, `translated_images/**` | Currículo gerado | Cópias geradas | Referências a protocolos antigos, inclusive lições em inglês já removidas | obsoletas/referências removidas | Não inferir suporte do SDK com base em prosa traduzida | MANTER sem alterações; regenerar a partir das fontes em inglês afetadas |

Não há amostras LEGACY confirmadas com SDK sem suporte neste inventário inicial.
Não adicionar um falso aviso de legado a um SDK com suporte moderno porque a execução falha
nesta máquina. A falta de suporte a recursos deve constar na tabela de lacunas.

## Registro de remoções

A camada 2 exclui os seguintes arquivos da base da camada 1. Os caminhos abaixo são
registros históricos, não links para arquivos que já não existem. A lição protegida
sobre o que mudou e as traduções geradas permanecem inalteradas.

| Área efetivamente removida ou mantida | Motivo | O que a substitui |
| --- | --- | --- |
| EXCLUIR `03-GettingStarted/02-client/client_example_rust.rs` | Ciclo de vida legado; duplica o cliente Rust moderno e executável e não tem manifesto independente/nem entrada de teste; faz referência a um servidor irmão inexistente | [Solução moderna em Rust](../03-GettingStarted/02-client/solution/rust/README.md); a lição do cliente mantém esse link e acrescenta uma nota de substituição |
| EXCLUIR `03-GettingStarted/14-sampling/code/python/{.env.example,README.md,client.py,provider.py,requirements.txt,server.py,server_direct_llm.py}` | O transporte MRTR é moderno, mas Sampling continua obsoleto; a comparação com provedor direto duplica o ensino de geração existente | [Clientes de modelo com provedor direto](../03-GettingStarted/03-llm-client/README.md), [geração direta](../05-AdvancedTopics/mcp-sampling/README.md), e [elicitação MRTR](../05-AdvancedTopics/mcp-protocol-features/README.md) |
| EXCLUIR `03-GettingStarted/14-sampling/solution/README.md` e `solution/python/{.env.example,README.md,client.py,requirements.txt,server.py}` | A tarefa de produto repete a mesma capacidade obsoleta e depende do auxiliar de provedor excluído | [Nota de substituição da lição](../03-GettingStarted/14-sampling/README.md); sem tarefa duplicada nem link quebrado para uma futura amostra |
| REMOVER seções de tutorial e trechos de `03-GettingStarted/14-sampling/README.md` | O texto antigo apresentava incorretamente o MRTR como tornando Sampling atual | Nota breve de substituição no caminho existente, com links para provedores diretos,/elicitação atual e descontinuação normativa/e registro de alterações |
| EXCLUIR `03-GettingStarted/tests/python/test_sampling.py`; substituir apenas as verificações de proteção independentes dos recursos | Catálogo específico da amostra/as verificações do provedor deixam de ter uma amostra responsável; excluir a proteção de continuação não relacionada reduziria a cobertura | [Dispositivo de teste apenas para elicitação](../../../03-GettingStarted/tests/python/mrtr_fixture.py), [Regressões de MRTR](../../../03-GettingStarted/tests/python/test_mrtr.py), e testes existentes de [provedor direto](../../../03-GettingStarted/tests/python/test_llm.py); `test_auth.py` mantém a vinculação ao sujeito autenticado |
| Roots independente/nomes de pastas da lição de Sampling no Módulo 05 | Não são candidatos à remoção: o conteúdo já ensina contexto explícito/APIs diretas | Manter as substituições atuais e esclarecer as notas sobre descontinuação |
| Ferramenta de aplicativo Apps chamada `ping` | Não é uma RPC removida do core; nomes comuns `tools/call` são definidos pelo aplicativo | Manter a funcionalidade do Apps; esclarecer ou renomear apenas se necessário para evitar confusão |

Foram removidos 15 arquivos no total: a listagem do Rust, 13 arquivos de código e/documentação
da lição 14 e o arquivo de teste de Sampling. O caminho da lição permanece como uma nota breve.
Nenhuma versão de SDK foi alterada; remover dois manifestos obsoletos não é uma atualização de versão.

Os reparos de navegação de entrada abrangem a raiz `README.md`, `study_guide.md`,
`03-GettingStarted/README.md`, as lições do cliente e do servidor avançado, Apps
navegação, documentação de testes compartilhados em Python e a entrada `changelog.md`
atual. As menções ao caminho de auditoria do changelog/permanecem como histórico, não como
links ou instruções ativos. `.github/samples.json` não registra mais nenhuma das amostras excluídas
as verificações de trechos da documentação não esperam mais blocos de código Python
na nota de substituição, e as regressões de seleção de CI rejeitam raízes retiradas.

A integridade da continuação, a expiração, a vinculação do solicitante/e a reprodução idêntica
continuam cobertas por elicitação real do SDK. O dispositivo de teste não é uma
nova amostra de lacuna, sistema de aprovação de produção ou substituição da camada 3.

## Mapa do currículo

Os idiomas indicam código-fonte executável ou trechos demonstrados, não traduções.
O Módulo 03 normalmente oferece suporte a Python, TypeScript, C#, Java e Rust; sua calculadora em JavaScript
também é um exemplo de destaque. O Módulo 05 é principalmente Python, além de Java
para OAuth e Python/C# para agentes hospedados. As omissões de idiomas abaixo não são falhas de SDK.

| Módulo/lição | Conceitos | Idiomas ou formato |
| --- | --- | --- |
| 00 Introdução; glossário | Hosts, clientes, servidores, terminologia | Conceitual |
| 01 Conceitos básicos; o que mudou | Ferramentas/recursos/prompts, metadados, descoberta, comparação histórica | Python, JavaScript, C#, trechos em Java; diagramas de migração |
| 02 Segurança; controles de segurança; práticas recomendadas e páginas de consulta rápida | Limites de autorização, injeção de prompt, confiança, escopos | Conceitos, exemplo de CIMD em TypeScript |
| 02 Azure Content Safety e guia de implementação | Limite de segurança do provedor | Conceitos vinculados a amostras práticas |
| 03.01 Primeiro servidor | Ferramentas e transportes | Python, TypeScript, C#, Java, Rust |
| 03.02 Cliente | Descoberta, listagem de ferramentas/chamada | Python, TypeScript, C#, Java, Rust |
| 03.03 Cliente de LLM | Integração direta com provedor, controlada pelo cliente | Python, TypeScript, C#, Java, Rust |
| 03.04 VS Code | Configuração do host | JSON e links para servidores executáveis |
| 03.05 Stdio | Transporte de processo local, disciplina de stderr | Python, TypeScript, C# |
| 03.06 HTTP com streaming | HTTP sem estado, progresso no escopo da solicitação | Python, C#, Java, Rust |
| 03.07 Toolkit | Host/experimentos com modelos | Tarefa em Python e orientação para hosts |
| 03.08 Testes | Asserções de rede e mocks de provedor | Conjuntos compartilhados de Python, Node, C#, Java, Rust |
| 03.09 Implantação | Implantação sem estado e autorização | Conceitual |
| 03.10 Avançado | Ferramentas de baixo nível e validação | Python, TypeScript |
| 03.11 Autenticação simples | Bearer/tokens de acesso JWT, escopos | Python, TypeScript |
| 03.12 Hosts | Configuração específica do host | JSON e orientações |
| 03.13 Inspector | Descoberta, execução e depuração de ferramentas | Comandos do Inspector |
| 03.14 Nota de substituição de Sampling | Referências a provedor direto e elicitação; tutorial obsoleto removido na camada 2 | Apenas referência; sem demonstração executável de Sampling |
| 03.15 Apps | Recurso de UI, ferramentas, host em sandbox | Somente TypeScript |
| 03.16 Foundry Toolbox | Ferramentas de toolbox externa | Python; requer nuvem |
| 03.17 Núcleo sem estado | Descoberta, metadados, identificadores explícitos, listeners round-robin, dicas de cache privado | Python, TypeScript, C# |
| 03.18 Entrada com múltiplas viagens de ida e volta | Elicitação, decisões do usuário, estado protegido, IDs de nova tentativa, limites de reprodução | Python, TypeScript, C# |
| 03 Calculadoras | Implementações de ferramentas, erros, verificações modernas de rede | Python, TypeScript, JavaScript, C#, Java, Rust |
| 04 Implementação prática; paginação | Ferramentas/recursos/prompts, segurança de conteúdo, implantação, paginação | Python, TypeScript, JavaScript, C#, Java; paginação em Python |
| 05.01 Integração | Limites do provedor | Python compartilhado |
| 05.02 Multimodal | Imagem tipada/áudio/conteúdo de texto | Python compartilhado |
| 05.03 OAuth | MCP moderno protegido por OAuth | Java/Spring AI |
| 05.04 Contexto explícito | Argumentos permitidos, URIs de recursos, identificadores com expiração | Python compartilhado |
| 05.05 Roteamento | Roteamento de aplicativos; orientações sobre cabeçalhos | Python compartilhado; sem gateway de cabeçalho executável |
| 05.06 Geração direta | API direta do provedor, limites de uso, tratamento de falhas | Python compartilhado |
| 05.07 Escalabilidade | Réplicas e estado da aplicação | Conceitual; sem exemplo executável de round-robin |
| 05.08 Segurança | Autorização por operação | Links e orientações para Python |
| 05.09 Pesquisa na web | Ferramentas com suporte de provedores | Python |
| 05.10 Streaming em tempo real | Progresso limitado/cancelamento | Python compartilhado; sem exemplo executável de assinatura |
| 05.11 Pesquisa em tempo real | Consultas com reconhecimento de contexto | Python compartilhado |
| 05.12 Entra | Identidade e autorização | Orientações; limite da nuvem |
| 05.13 Integração de agentes do Foundry | Ponte MCP e isolamento de provedores | Python/notebook |
| 05.14 Engenharia de contexto | Orçamentos de contexto e recuperação | Python compartilhado |
| 05.15 Transporte personalizado | Fila no mesmo processo que transporta mensagens MCP reais | Python |
| 05.16 Recursos do protocolo | Descoberta, elicitação de MRTR, progresso, dicas de cache | Python compartilhado |
| 05.17 Agentes adversários | Ferramentas compartilhadas, papéis de raciocínio opostos | Python compartilhado |
| 05.18 Agente hospedado | Descoberta da caixa de ferramentas, aprovações, pesquisa de ferramentas | Python, C#; requer nuvem |
| 06 Comunidade | Projeto de contribuições e ferramentas CSV com escopo limitado | Python |
| 07 Adoção inicial; servidores Microsoft | Compensações de cenários e limites do/serviço | Cenários em Python e orientações conceituais |
| 08 Práticas recomendadas; componentes auxiliares de confiabilidade | Validação, novas tentativas, idempotência, cancelamento | Python |
| 09 Índice de estudos de caso | Padrões de produção e ressalvas | Conceitual |
| 09 Azure DevOps/YouTube | Automação externa e aprovação de gravação | Conceitual/externo |
| 09 API Management | Gateway de API para ferramenta | Externo/orientações para a nuvem |
| 09 Docs MCP, cenários 1–3 | Recuperação, planos de estudo, integração com editor | Python e configuração do host |
| 09 Publora | Publicação remota e autorização | Orientações para serviço externo |
| 09 Agentes de viagem | Orquestração de agentes | Orientações para exemplo externo |
| 10 Laboratório 1 | Modelos e hosts | Configuração do toolkit |
| 10 Laboratório 2 | Ferramentas de navegador e cliente de modelo | Python |
| 10 Laboratório 3 | Servidor de clima e Inspector | Python |
| 10 Laboratório 4 | GitHub autorizado/Automação do VS Code | Python |
| 11.00 Introdução | Integração com banco de dados | Solução de varejo compartilhada em Python |
| 11.01 Arquitetura | Repositório/limites entre provedores | Solução de varejo compartilhada em Python |
| 11.02 Segurança | Autorização de lojas e isolamento de locatários | Solução de varejo compartilhada em Python |
| 11.03 Configuração | Dependências e serviços locais | Python, SQL, contêineres |
| 11.04 Banco de dados | Esquema, segurança em nível de linha, vetores | SQL |
| 11.05 Servidor MCP | Ciclo de vida moderno e MRTR | Python |
| 11.06 Ferramentas | Consultas de varejo com escopo limitado | Python |
| 11.07 Pesquisa semântica | Limite de embeddings e recuperação | Python, PostgreSQL/pgvector |
| 11.08 Testes | Integração de protocolo e banco de dados | Python |
| 11.09 VS Code | Configuração do host local | JSON |
| 11.10 Implantação | Limite remoto protegido | Orientações; o exemplo local usa stdio |
| 11.11 Monitoramento | Logs e métricas da aplicação | Python; o registro de protocolo requer migração |
| 11.12 Práticas recomendadas | Autorização, tratamento de falhas, operações | Solução compartilhada em Python |
| 12 Ferramentas; 12.01 Aplicativo Copilot | Configuração do host e aprovação de ferramentas | Configuração e orientações |

## Análise de lacunas

P1 é o servidor principal/correção do cliente e substituição do conteúdo didático removido.
P2 são extensões opcionais, profundidade operacional e paridade adicional entre linguagens.
P3 é conteúdo pedagógico complementar. Os caminhos propostos não são links até existirem.
Uma pesquisa em todo o repositório não encontrou nenhum exemplo executável explícito de `subscriptions/listen`,
`tasks/get`, `tasks/update`, `traceparent`, nem de esquema JSON `2020-12` exercício.
O suporte implícito do SDK não equivale a uma aula que exercite esse recurso.

| conceito | coberto atualmente? (onde) | lacuna | exemplo proposto | módulo-alvo | linguagens | prioridade (P1/P2/P3) |
| --- | --- | --- | --- | --- | --- | --- |
| Solicitações sem estado e identificadores explícitos | [03.17](../03-GettingStarted/17-stateless-core/README.md), adicionados na camada 3 | Concluído para três linguagens; persistência distribuída está fora do escopo | Armazenamento compartilhado da aplicação, identificador explícito de cesta, dois listeners, sem afinidade | 03 | Python, TypeScript, C# | P1 |
| Descoberta e seleção de versão | [03.17](../03-GettingStarted/17-stateless-core/README.md), adicionadas na camada 3 | Concluído para três linguagens; as versões exatas do Python foram verificadas no CI | Descoberta STDIO real, erros para versões de abertura não compatíveis, recuperação HTTP, clientes SDK somente modernos | 03 | Python, TypeScript, C# | P1 |
| Elicitação de MRTR | [03.18](../03-GettingStarted/18-multi-round-trip/README.md), adicionada na camada 3 | Concluída para três linguagens; as versões exatas do Python foram verificadas no CI | Entrada do usuário não sensível, aceitar/recusar/cancelar, estado protegido, eco exato e novos IDs | 03 | Python, TypeScript, C# | P1 |
| Substituição de Roots | [03.17](../03-GettingStarted/17-stateless-core/README.md), adicionada na camada 3 | Concluída para três linguagens | Chaves de documentos em lista de permissões como argumentos comuns; sem caminhos arbitrários ou recurso Roots | 03 | Python, TypeScript, C# | P1 |
| Substituição de Sampling | Clientes de provedores diretos em 03.03; geração em 05.06; [nota de substituição](../03-GettingStarted/14-sampling/README.md) | Concluída com reutilização e novos links de entrada do usuário entre linguagens/de contexto | Sem exemplo duplicado de payload de Sampling; MRTR não reverte a descontinuação de Sampling | 03 e 05 | Clientes existentes em Python, TypeScript, C#, Java, Rust | P1 |
| Assinaturas de alterações | Prosa nas aulas de protocolo/de streaming | Sem fluxo opcional executável, confirmação, marcação de notificações ou limpeza após desconexão | `mcp-subscriptions` | 05 | Python, TypeScript, C# após verificação do código-fonte | P2 |
| Extensão Tasks | Prosa das aulas sobre conceitos básicos e migração | Sem ciclo de vida executável de tarefas duráveis/obter/atualizar/cancelar | `mcp-tasks` com negociação explícita da extensão e erros terminais | 05 | Python, TypeScript, C# após verificação do código-fonte; lacuna da extensão do cliente moderno Java 2.2 confirmada | P2 |
| MCP Apps | Servidor TypeScript executável/host em 03.15 | Python/C# paridade e matriz de hosts | Estender a aula existente, não criar outra cópia em TypeScript | 03.15 | Python, C# somente se as APIs do SDK da extensão forem verificadas | P2 |
| Escopo do cache e cabeçalhos de roteamento | [03.17](../03-GettingStarted/17-stateless-core/README.md) verificações do gateway e do protocolo | Consistência dos cabeçalhos/Dicas privadas de TTL zero cobertas; isolamento de acertos de cache ainda adiado | Sem implementação de cache nem alegação de reutilização de cache testada | 03/05 | Python, TypeScript, C# | P2 |
| OpenTelemetry e stderr | Prosa sobre loggers stderr e monitoramento | Sem exercício de propagação de contexto de rastreamento; o varejo ainda emite logs de protocolo descontinuados | `mcp-observability`, explícito `_meta` contexto e captura de stderr | 05 | Python, TypeScript, C# após verificação do código-fonte | P2 |
| Reforço da autorização | Exemplo CIMD em TypeScript e testes do emissor | Paridade adicional entre linguagens; não se pode presumir que o serviço de autenticação externo tenha sido testado | Estender a aula de autenticação existente, em vez de duplicá-la | 02 | Python, C# após confirmar o suporte do SDK de autenticação | P2 |
| Esquema JSON completo 2020-12 | Esquemas gerados comuns | Sem demonstração específica de `$defs`/`$ref`/composição e saída não-objeto | `mcp-json-schema` com resolução de referências somente local e limites de validação | 05 | Python, TypeScript, C# após verificação do código-fonte | P2 |
| Antes/após a migração | Aula protegida sobre o que mudou em 01 | Sem comparação executável da migração lado a lado | Adicionar uma comparação anotada à aula existente depois de comprovar os exemplos de substituição | 01 | Python primeiro; não retomar recomendações antigas | P3 |

## Plano de verificação e evidências

**Inventário concluído:** varredura completa dos arquivos rastreados, manifestos do SDK, mapa de tópicos em inglês,
comparação com a especificação oficial e verificações de suporte nas notas de versão.
**Evidências de execução da camada 1:** registradas em
[Resultados da camada 1](#layer-1-outcomes-migration-pr). Os exemplos que a camada 1 não
alterou não foram executados novamente, e as alegações anteriores sobre testes do repositório não constituem evidências recentes
.

A descoberta inicial do ambiente encontrou apenas um inicializador Python da Windows Store, nenhum comando
Node/npm/Java/Maven/Rust no PATH e um inicializador .NET sem nenhum
SDK instalado informado. A tentativa de inventário do Python não iniciou um processo Python e
foi interrompida; o inventário concluído usou PowerShell/em vez do .NET.
Tente provisionar ferramentas isoladamente após falhas concretas por falta de ferramentas, sem
alterar configurações compartilhadas da máquina. Não atribua um runtime indisponível à
sandbox nem rotule incorretamente o exemplo como LEGACY.

Para cada amostra alterada/ou nova, registre: SDK exato,/runtime, comando de compilação/e teste,
código de saída, erros de versão/do protocolo, metadados da solicitação, `resultType`, dicas de cache,
recursos expostos e resultado no Inspector 2.17.0. Considere falhas os avisos de descontinuação.
Para HTTP bruto, valide os cabeçalhos obrigatórios e a ausência de estado de sessão do protocolo.
Simule os limites dos provedores apenas nos testes; relate separadamente as verificações com provedores reais.
Encerre todos os processos iniciados para a verificação.

Execute a validação local de destinos de links e fragmentos em inglês e nas traduções,
separando falhas preexistentes nas traduções de regressões. Os arquivos de tradução
não podem ser corrigidos manualmente. A disponibilidade de links externos é uma verificação de rede
separada; uma busca por sintaxe Markdown não é um verificador de links.
Não alegue que não há links quebrados enquanto alguma categoria não tiver sido verificada ou apresentar falhas.

## Resultados da camada 1 (PR de migração)

Data: 2026-12-04. Branch `leestott-migrate-samples-mcp-2026-07-28`.

### Alterações feitas

| Caminho | Alteração | Motivo |
| --- | --- | --- |
| `11-MCPServerHandsOnLabs/solution/server.py` | `sales_summary` logs `sales_summary row_count=<n>` por meio de Python `logging` (stderr) em vez de `ctx.session.send_log_message` | O recurso Logging do protocolo foi descontinuado em 2026-07-28; o auxiliar do SDK gerou `MCPDeprecationWarning` (4 avisos na execução de referência) |
| `11-MCPServerHandsOnLabs/solution/tests/stdio_server.py` | Chamadas `logging.basicConfig(level=logging.INFO)` no ponto de entrada do servidor de teste | Tornar a linha de stderr observável no teste do protocolo |
| `11-MCPServerHandsOnLabs/solution/tests/test_stdio.py` | `wire` o fixture captura stderr; `test_wire_mrtr_and_stderr_logging` afirma que não há `notifications/message` mesmo com `io.modelcontextprotocol/logLevel: info`, afirma a linha de stderr e confirma que a nova tentativa não envia notificação de log | Substitui a afirmação de que chega uma notificação de log do protocolo |
| `11-MCPServerHandsOnLabs/{README.md,01-Architecture,05-MCP-Server,08-Testing,11-Monitoring}/README.md` | O texto da aula agora diz que os logs do operador vão para stderr e que notificações de log do protocolo não são emitidas; `08-Testing` mostra um comando `-W error` pytest | Manter as aulas em inglês coerentes com o código |
| `11-MCPServerHandsOnLabs/solution/VALIDATION.md` | Linhas atualizadas e uma subseção "revalidação em 2026-12-04" | Registrar a divergência e as evidências |
| `03-GettingStarted/05-stdio-server/solution/typescript/package.json` | `description` diz 2026-07-28 (era 2025-11-25) | Rótulo desatualizado; o código já usava `serveStdio` com `legacy: "reject"` |
| `changelog.md` | Nova entrada "4 de dezembro de 2026" | Convenção do repositório para alterações significativas |

### Atualizações de versão do SDK

Nenhuma. Todos os manifestos já correspondem às versões-alvo fixadas em AGENTS.md (Python `mcp`
2.3.0, TypeScript 2.4.0 com adaptador Node 2.1.2, C# 2.4.0 em net10.0, SDK Java
2.2.0 com Spring AI 2.1.0, `rmcp` 3.12.1, Inspector 2.17.0). Os limites mínimos de suporte na tabela do SDK acima são informados separadamente e nada foi rebaixado.
na tabela do SDK acima são informados separadamente e nada foi rebaixado.

### Pontos de entrada verificados (análise estática; nenhuma alteração necessária)

| Área | Evidências | Resultado |
| --- | --- | --- |
| TypeScript/clientes JavaScript | `versionNegotiation` fixados em 2026-07-28 | Moderno; sem alterações |
| TypeScript/servidores stdio JavaScript | `serveStdio(..., { legacy: "reject" })` | Moderno; sem alterações |
| TypeScript/servidores HTTP JavaScript | `createMcpHandler` transporte por solicitação | Moderno; sem alterações |
| C# | Todos os clientes definem `McpClientOptions { ProtocolVersion = "2026-07-28" }`; servidores HTTP usam `WithHttpTransport(o => o.Stateless = true)` | Moderno; sem alterações |
| Java | Todas as importações usam `io.modelcontextprotocol.modern.*`; servidores Spring AI selecionam `MODERN` | Moderno; sem alterações |
| servidores stdio Rust (`01-first-server/solution/rust`, `samples/rust`) | Eles chamam `.serve(stdio())` mas substituem `supported_protocol_versions()` por `[V_2026_07_28]` somente. No rmcp 3.12.1, `serve_server_with_ct_inner` as respostas `server/discover`, aceita a primeira solicitação com `_meta`em linha completas e rejeita `initialize` porque `negotiate_protocol_version` não encontra versão alguma com handshake. A ressalva do inventário sobre `serve()` se aplica ao lado do cliente. | Moderno segundo a leitura do código-fonte; **NÃO VERIFICADO por execução** (nenhum toolchain Rust provisionado; nenhum arquivo Rust alterado) |
| Python `docs_client.py` | O padrão é `PROTOCOL_VERSION` com um `send_discover`; `--legacy-server` é opcional para um endpoint externo explícito, exibe um aviso em stderr e é rejeitado para a demonstração incluída | Opção de compatibilidade intencional; sem alterações |
| Python `ClientSession(*streams)` em `05-AdvancedTopics/samples/queue_transport.py` | Executado com `python -W error`: a descoberta lista 2026-07-28, `tools/list` e `tools/call` tem êxito, código de saída 0 | Moderno; sem alterações |
| Órfão `client_example_rust.rs`, pastas de amostragem lesson-14 | Não foi alterado | Pertencem à camada de remoção |

### Evidências de validação

Os runtimes do host foram provisionados em uma pasta de sessão isolada; nenhum
ambiente foi alterado. Python 3.13.17 (pacote NuGet oficial), Node 26.14.0
(SHA-256 verificado em relação ao oficial `SHASUMS256.txt`) e npm 11.21.3.

| Verificação | Comando (no diretório indicado) | Resultado |
| --- | --- | --- |
| Referência de Labs antes da correção | `pytest -q -W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning` em `11-MCPServerHandsOnLabs/solution` | 39 aprovados, 1 ignorado, 4 `MCPDeprecationWarning` de `server.py:99` |
| O filtro detecta o código antigo | Mesmo comando com o código antigo `server.py` restaurado | 4 falharam |
| Labs após a correção | Mesmo comando | 39 aprovados, 1 ignorado, sem avisos (execução final em 2026-12-04 16:42 UTC) |
| Instalação e compilação de Labs (`.github/samples.json`) | `pip check`; `python -m compileall -q .` | Nenhum requisito inválido; código de saída 0 |
| Compilação stdio do TypeScript | `npm ci` depois `npm run build` em `03-GettingStarted/05-stdio-server/solution/typescript` | Código de saída 0 |
| Protocolo stdio do TypeScript | JSON-RPC bruto sobre stdio | `server/discover` retorna `resultType: "complete"` com `supportedVersions: ["2026-07-28"]`; `tools/list` e `tools/call` têm êxito; `ping` e `initialize` retornam -32601; stdout contém somente JSON-RPC |
| Inspector stdio do TypeScript | CLI do Inspector 2.17.0, `--protocol-era modern`, `tools/list` e `tools/call` | Tem êxito |
| Exemplo de transporte de fila | `python -W error queue_transport.py` em `05-AdvancedTopics/samples` | Código de saída 0 |
| Lint de Markdown | `markdownlint-cli2` nos 7 arquivos Markdown alterados, comparados com a base | ocorrências antes e depois; nenhuma nova ocorrência (todas preexistentes, principalmente MD013/MD022/MD032 nas entradas antigas `changelog.md` entradas) |
| Links locais e fragmentos | Script executado nos 7 arquivos Markdown alterados | 80 links locais verificados, 0 ausentes, 0 fragmentos inválidos |

### Itens NÃO VERIFICADOS e bloqueios

- **Testes do banco de dados de Labs.** Um teste é ignorado porque `TEST_DATABASE_URL` não está definido. Nenhum PostgreSQL ativo/ou pgvector estava disponível.
- **Local `httpx2` fixa.** `requirements-test.txt` fixa a versão 2.17.0; o único índice acessível (é um proxy de pacotes da Microsoft desatualizado) só chega até a versão 2.16.2 e `files.pythonhosted.org` falha no handshake TLS deste host. A suíte local de Labs foi executada com a versão 2.16.2. Não foram usados sinalizadores para ignorar o TLS nem instalações globais. **Atualização do CI upstream informada pelo coordenador:** [tarefa de Labs Linux da camada 1](https://github.com/microsoft/mcp-for-beginners/actions/runs/47380283122/job/145206990877) instalou a versão exata `mcp==2.3.0` e `httpx2==2.17.0`; `python -m pytest -q` retornou `39 passed, 1 skipped in 3.00s` em `2026-12-04T16:51:34.6614726Z`. Isso resolve a execução offline de Labs com a versão exata fixada no CI, não a limitação do espelho local.
- **Inspector para o servidor de Labs.** Não foi executado novamente para esta alteração; a execução anterior registrada está em `VALIDATION.md`. O teste do protocolo stdio exercita o mesmo comportamento.
- **Modo web do Inspector.** O Inspector 2.17.0 usa por padrão a era do protocolo legado, portanto execuções ad hoc da CLI contra servidores somente modernos são rejeitadas, a menos que `--protocol-era modern` seja informado. Os `npm run inspector` scripts e READMEs existentes não foram alterados; os usuários selecionam a era moderna na interface. Registrado apenas como observação.
- **Fixação da versão stdio do TypeScript.** `serveStdio` fixa a conexão na versão da primeira solicitação. Um `protocolVersion` como primeira solicitação retorna -32022, mas uma versão diferente após uma primeira solicitação válida não é rejeitada. Isso corresponde à nota de migração do TypeScript SDK 2.4.0 e não é um defeito do exemplo.
- **Não executado na camada 1:** Java, C# e exemplos Rust (nenhum JDK/Maven, .NET SDK ou toolchain Rust provisionado, e nenhum desses códigos foi alterado), além das suítes de exemplos que a camada 1 não tocou. Não interprete isso como lacunas de suporte ou status LEGACY.
- **Referência de links do repositório (informada pelo coordenador).** Foram examinados 8.375 arquivos Markdown rastreados e 36.470 possíveis destinos locais, com 56 falsos positivos de código em linha filtrados. Destinos locais ausentes: inglês 0, traduções geradas 2.413 (por exemplo `translations/ar/01-CoreConcepts/README.md:71` para `./mcp-2026-07-28-release-candidate.md`, e `translations/ar/02-Security/README.md:492` para `./mcp-security-best-practices-2025.md`). Eles são anteriores a este trabalho e não podem ser editados manualmente. Links HTTP externos (54.630 ocorrências) e 973 links com fragmentos não foram verificados; portanto, não se afirma que há "zero links quebrados" em todo o repositório.

### Exceções de grep classificadas

Intencionalmente, não foi produzido um grep com zero correspondências literais. As ocorrências restantes fora
da lição de migração protegida são:

- Asserções negativas de que `Mcp-Session-Id` está ausente: `03-GettingStarted/tests/*`, `02-Security/samples/cimd-dcr-auth/test/server.test.ts`, `05-AdvancedTopics/tests/test_advanced.py`, `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/.../test_protocol.py`, `09-CaseStudy/docs-mcp/.../test_scenarios.py`, e os testes de Java e Rust.
- `05-AdvancedTopics/tests/test_advanced.py:195`, que afirma que `ping` e `logging/setLevel` são rejeitados.
- Texto histórico ou explicativo `2025-11-25` em `01-CoreConcepts/mcp-2026-07-28.md`, `01-CoreConcepts/README.md`, `08-BestPractices/README.md`, `changelog.md`, `AUDIT_REPORT.md` e `05-AdvancedTopics/mcp-foundry-toolbox/README.md`.
- Lesson-14 `sampling_callback` e `03-GettingStarted/tests/python/test_sampling.py` estavam presentes na camada 1; ambos foram removidos na camada 2.
- Todo o `translations/` conteúdo, que é regenerado em vez de editado.

### Arquivos em inglês que precisam ter a tradução regenerada

Somente Markdown é traduzido. `translations/` não foi modificado.

- `11-MCPServerHandsOnLabs/README.md`
- `11-MCPServerHandsOnLabs/01-Architecture/README.md`
- `11-MCPServerHandsOnLabs/05-MCP-Server/README.md`
- `11-MCPServerHandsOnLabs/08-Testing/README.md`
- `11-MCPServerHandsOnLabs/11-Monitoring/README.md`
- `11-MCPServerHandsOnLabs/solution/VALIDATION.md`
- `changelog.md`

Alterações que não são Markdown (`server.py`, `tests/stdio_server.py`, `tests/test_stdio.py`,
`package.json`) e este relatório de trabalho não precisam de regeneração.

## Resultados da camada 2 (PR de remoção)

Data: 2026-12-04. Branch `leestott-mcp-invalid-sample-removals`.
Base: `leestott-migrate-samples-mcp-2026-07-28` em
`1b97fd49ed6dfffbc6413ac81d1bd95d509f9261`.

O [registro de remoções](#removal-ledger) documenta cada exclusão efetiva e sua
substituição. Nenhuma atualização de SDK, novo exemplo curricular ou edição manual de tradução.

### Evidências de validação das remoções

Runtime local: CPython 3.13.17 isolado; MCP 2.3.0, pytest 9.2.0,
PyJWT 2.15.1, python-dotenv 1.2.2, OpenAI **3.60.0**, e httpx2 **2.16.2**.
A versão do provedor é um substituto diagnóstico, não a versão
OpenAI 3.61.0 fixada no repositório; consulte a limitação abaixo. Nenhum manifesto foi revertido para uma versão anterior.
Node 26.14.0 executa diretamente o iniciador em cache do Inspector 2.17.0, com
`MCP_CATALOG_PATH` direcionado aos artefatos da sessão, e não à pasta pessoal do usuário.
Todos os comandos abaixo são executados a partir da raiz do repositório, salvo indicação em contrário.

| Verificação | Comando ou evidência | Resultado |
| --- | --- | --- |
| Continuação direcionada/regressões de autenticação | `python -m pytest -q -W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning 03-GettingStarted/tests/python/test_mrtr.py 03-GettingStarted/tests/python/test_auth.py --tb=short` | 11 aprovados em 4,20 s; sem avisos |
| Suíte Python sobrevivente do Módulo 03 | Mesmos sinalizadores de aviso com `03-GettingStarted/tests/python 03-GettingStarted/samples/python --tb=short` | 47 aprovados em 39,72 s; stdio do SDK real/HTTP e limite do provedor direto simulados; sem avisos |
| Coleta, dependências, sintaxe | `python -m pytest -q --collect-only 03-GettingStarted/tests/python 03-GettingStarted/samples/python`; `python -m pip check`; `python -m compileall -q 03-GettingStarted` | 47 coletados; nenhum requisito inválido; código de saída 0 |
| Seleção de suítes e registro | `python -m unittest discover -s .github/scripts -p "test_*.py" -v`; `python .github/scripts/samples_ci.py --full --report <session-artifact>` | 51 aprovados; 30 raízes de suítes executáveis selecionadas; nenhuma raiz de exemplo desativado |
| Substituto MRTR atual existente | `python -W error 05-AdvancedTopics/samples/advanced_client.py` | Código de saída 0; `Protocol: 2026-07-28 complete`, sete ferramentas, resultados de recursos/prompt, `beginner brief about weather`, três observações |
| Inspector, fixture somente de teste | `node $Inspector --cli --protocol-era modern --transport stdio --method tools/list $Python 03-GettingStarted/tests/python/mrtr_fixture.py`; repetir com `--method tools/call --tool-name list_records` | Lista `record` e `list_records`; retorna uma lista vazia, `isError: false`; código de saída 0 |
| Inspector, servidor MRTR sobrevivente | Mesmo `tools/list` comando com `05-AdvancedTopics/samples/advanced_server.py` | Sete ferramentas atuais; código de saída 0. A elicitação interativa foi exercitada pelos testes do cliente SDK/e não por esta chamada da CLI |
| Todos os links e âncoras locais em inglês | Somente leitura `md_link_audit.py --english` da sessão da camada 1, com relatório JSON nesta sessão | 177 arquivos Markdown em inglês, 1.696 links locais, 0 destinos ausentes, 0 fragmentos inválidos; 1.061 links externos não foram acessados |
| Destinos locais de todo o repositório | Auditoria PowerShell de referências em linha do coordenador/após preparar as exclusões | 8.372 arquivos Markdown, 36.370 possíveis destinos locais, 0 ausentes em inglês; 2.468 ausentes nas traduções geradas |
| Arquivos protegidos e exclusões | `git diff --cached --exit-code` para traduções, imagens traduzidas, a lição de novidades e as duas lições substitutas do Módulo 05; verificações da existência no sistema de arquivos para todos os caminhos excluídos | Conteúdo protegido inalterado; destinos excluídos ausentes |

Cobertura mantida: resultados intermediários `input_required` e finais, descoberta,
dicas de cache, erros de versão não suportada, capacidade de elicitação ausente,
adulteração do/estado expirado, argumentos alterados, reutilização da ferramenta errada, associação autenticada
do assunto, entrada/recusada/cancelada e repetição idêntica.
As novas tentativas brutas de autorização agora usam IDs JSON-RPC novos. Asserções negativas existentes
do protocolo para cabeçalhos removidos/e métodos permanecem intactas.

### Limitações restantes das remoções

- **O lint de Markdown não está limpo.** O padrão `markdownlint-cli2` nos dez
  arquivos Markdown alterados aponta 757 ocorrências, contra 747 na base da camada 1
  Somente MD013 (comprimento de linha de 80 colunas) aparece nas linhas adicionadas, principalmente nas
  tabelas de evidências/obrigatórias; não há novas falhas de regras que não sejam de comprimento.
  O repositório recomenda comprimentos razoáveis, não um limite rígido. A formatação existente
  não foi reescrita como parte desta camada de remoção.
- **Conjunto exato de dependências locais: NÃO VERIFICADO.** O proxy de pacotes configurado
  tem OpenAI somente até a versão 3.60.0, portanto a instalação do requisito inalterado
  `openai==3.61.0` falha. O PyPI direto falha no handshake TLS com
  `files.pythonhosted.org`. A execução dos 47 testes usa OpenAI 3.60.0 para diagnóstico;
  ela não confirma a versão exata do provedor fixada. Não foram usados contornos inseguros de TLS,
  alterações nas configurações da máquina compartilhada nem mudanças na versão fixada no repositório.
- **As traduções geradas precisam ser regeneradas.** Os 2.468 destinos locais
  ausentes compreendem a base de 2.413 destinos, mais **55 links obsoletos novos**:
  `translations/<language>/03-GettingStarted/02-client/README.md` ainda aponta para
  para `../../../../03-GettingStarted/02-client/client_example_rust.rs`.
  O código-fonte do cliente em inglês agora aponta para a solução executável. Regenere
  todas as 55 versões correspondentes em vez de editá-las manualmente ou manter um remendo de código inválido.
- **Escopo dos links.** A auditoria por regex de todo o repositório não acessa seus 54.491 possíveis
  links externos nem valida seus 981 possíveis links com fragmentos.
  A auditoria separada em inglês valida fragmentos Markdown locais, não todas as
  âncoras traduzidas nem um site renderizado completo. As contagens de candidatos diferem
  da auditoria inicial porque falsos positivos de código em linha são filtrados antes.
  Isso significa zero referências locais quebradas em inglês, não zero em todo o repositório.
- **Runtimes de exemplos inalterados.** Rust, Java e C# não foram executados localmente;
  nenhum SDK correspondente está instalado e o código-fonte não foi alterado.
  Chamadas a provedores ativos e autorização na nuvem permanecem **NÃO VERIFICADAS** sem
  credenciais. O novo fixture é somente de teste, não uma nova lição implantável.
- **A alegação de zero ocorrências literais em grep não é feita intencionalmente.** Palavras de recursos removidos
  permanecem em testes negativos, registros históricos, explicações de descontinuação,
  na lição protegida sobre novidades, em traduções imutáveis e no nome da ferramenta
  Apps. As implementações ativas de Sampling da lição 14 foram excluídas; os nomes
  não foram ocultados para fabricar uma contagem zero.

### Fontes em inglês para regeneração da camada 2

Regere estas fontes em inglês alteradas nos idiomas gerados listados
abaixo; não edite manualmente os arquivos traduzidos:

- `README.md`
- `study_guide.md`
- `changelog.md`
- `03-GettingStarted/README.md`
- `03-GettingStarted/02-client/README.md`
- `03-GettingStarted/10-advanced/README.md`
- `03-GettingStarted/14-sampling/README.md`
- `03-GettingStarted/15-mcp-apps/README.md`
- `03-GettingStarted/tests/python/README.md`

Reconcilie ou remova, pelo fluxo de tradução, as contrapartes geradas obsoletas destas fontes excluídas
por meio do fluxo de tradução:

- `03-GettingStarted/14-sampling/code/python/README.md`
- `03-GettingStarted/14-sampling/solution/README.md`
- `03-GettingStarted/14-sampling/solution/python/README.md`

Este relatório de trabalho e os arquivos de configuração/de fixture/de teste que não são Markdown não
precisam de regeneração de tradução. Os links gerados existentes podem continuar desatualizados
até que esse fluxo seja executado; eles não são apresentados como corrigidos neste PR.

### Solicitação de limpeza de traduções: bloqueada

Uma solicitação de acompanhamento pediu a exclusão de traduções obsoletas. Uma verificação dos caminhos rastreados
encontrou **165 arquivos traduzidos realmente órfãos**: os três caminhos de README em inglês excluídos
acima têm contrapartes em todos os 55 idiomas gerados.
Os 55 READMEs raiz traduzidos da lição 14 ainda têm uma fonte em inglês (agora
a nota substituta), assim como as 55 lições de cliente que contêm links Rust obsoletos
Esses 110 arquivos precisam ser regenerados, não excluídos por inteiro.

O fluxo de trabalho documentado do Co-op Translator não está presente neste branch:
`.github/workflows/` contém apenas `samples-ci.yml`. A lista de fluxos de trabalho ativos do repositório
também não tem um fluxo de trabalho de limpeza de traduções. Portanto,/a limpeza automatizada não pôde ser executada. Nenhuma edição manual de arquivos gerados nem
alternativa com script de exclusão foi usada. Os mantenedores do repositório precisam restaurar
o processo de tradução aprovado para reconciliar os 165 arquivos órfãos e
regenerar as fontes afetadas; este PR não afirma que isso aconteceu.
; este PR não afirma que isso aconteceu.

## Resultados da camada 3 (PR de recurso)

Data: 2026-12-04. As novas amostras usam os pins de destino existentes do repositório, em vez
de rebaixar para os limites mínimos da primeira versão compatível. Nenhuma tradução gerada foi editada.

### Amostra de núcleo sem estado

Adicionados [03.17](../03-GettingStarted/17-stateless-core/README.md) servidores e clientes SDK em
Python, TypeScript e C. Dois listeners HTTP independentes# compartilham um armazenamento limitado em processo; um terceiro listener encaminha as solicitações em round-robin.
Isso comprova handles entre listeners, não armazenamento durável em processos separados.
Todos os listeners aceitam conexões apenas no loopback. As credenciais de demonstração públicas não são uma
autenticação real, e
nunca fornece o proprietário. `clientInfo` Implementação

| Novos pins | Evidências de | compilação/execução/Inspector 2.17.0, STDIO moderno | Python |
| --- | --- | --- | --- |
| mcp 2.3.0; uvicorn 0.54.0; httpx2 2.17.0 | Cinco testes passaram no Python 3.13.17 com | ; o httpx2 local era 2.16.2, portanto a validação HTTP com o pin exato é `-W error`NÃO VERIFICADA **e** | `tools/list` passou no mesmo ambiente de diagnóstico `tools/call create_basket` TypeScript |
| cliente modular | servidor/core 2.4.0; node adapter 2.1.2; zod 4.6.7; TypeScript 6.0.3/; cinco testes passaram no Node 26.14.0 | `npm run build`e | `tools/list` passou `tools/call create_basket` C |
| ModelContextProtocol# | AspNetCore 2.4.0; net10.0 / compilação do SDK 10.0.404: zero avisos | erros; cinco testes passaram/e | `tools/list` passou `tools/call create_basket` Os comandos estão no README de cada linguagem. O driver de testes comum da biblioteca padrão |

executa implementações reais do SDK e registra o tráfego HTTP real do cliente SDK.
Ele verifica descoberta, metadados em cada solicitação, cabeçalhos de roteamento correspondentes,
dicas de lista de ferramentas com TTL zero, ordenação estável de ferramentas,
, cabeçalhos `complete`privados/de ferramenta com TTL zero, ordenação estável das ferramentas,
versão incompatível (`-32022`), metadados ausentes (`-32602`), incompatibilidade de
cabeçalho nomeado (`-32020`), continuação entre réplicas, negação de proprietário incorreto, chaves de documento
não permitidas, adições idempotentes e rejeição no limite HTTP local.
Processos STDIO novos exercitam, de forma independente, a rejeição da versão de abertura.

A revisão identificou um bug no gateway TypeScript mascarado pela normalização de cabeçalhos do gravador de testes.
Solicitações chunked diretas reproduziram HTTP 500 antes da correção. Agora o gateway remove o
cabeçalho recebido `Transfer-Encoding` junto com
antes de encaminhar o corpo em buffer com `Content-Length` A parte compartilhada do teste entre réplicas envia solicitações reais de criação e continuação chunked `fetch`.
diretamente pelos três gateways, sem o gravador.
A restauração do pin exato do Python falhou com o proxy configurado porque ele para

no httpx2 2.16.2. Uma nova tentativa segura no PyPI encontrou a versão 2.17.0, mas falhou no handshake TLS
com files.pythonhosted.org. Os pins não foram rebaixados e a verificação TLS
não foi desativada. Posteriormente, o CI com o pin exato passou, conforme registrado abaixo. Os logs de desligamento do C do Inspector
incluem o cancelamento da assinatura automática; os comandos terminam com código zero.# Isso não é um aviso de descontinuação nem uma lição de assinaturas testada.
Amostra de múltiplas interações
Adicionada

### nos mesmos três

idiomas, com os mesmos pins de SDK [03.18](../03-GettingStarted/18-multi-round-trip/README.md) e runtime. A ferramenta somente de leitura
solicita uma escolha de estilo não sensível. Python e/TypeScript mostram novas tentativas explícitas; `preview_note` C
usa o manipulador de entrada do SDK. Todos os clientes aguardam uma decisão./Implementação
Proteção de estado e tratamento de recursos# Evidências de compilação/

| execução | Inspector 2.17.0 | Python/SDK | , chave aleatória, vinculação |
| --- | --- | --- | --- |
| da solicitação ao chamador, TTL de dez minutos; verificação explícita do recurso de formulário | Cinco testes passaram com `RequestStateSecurity`; httpx2 2.16.2 local significa que a validação exata da versão 2.17.0 está/NÃO VERIFICADA | Descoberta STDIO moderna e `-W error`passou **TypeScript** | codec assinado do SDK, chave aleatória, vinculação `tools/list` do método ao chamador, tópico da ferramenta |
| verificado, TTL; o SDK verifica cada nova solicitação de entrada | Compilação aprovada; cinco testes passaram/Descoberta STDIO moderna e/passou | C | Proteção de dados efêmera e limitada por tempo, vinculação do `tools/list` método do chamador |
| à ferramenta# | e ao tópico; exceção explícita de recurso/Compilação: zero avisos/erros; cinco testes passaram/Descoberta STDIO moderna e | passou/A cobertura inclui | brutos e `tools/list` resultados, recurso de formulário ausente |

somente URL, verificações de recursos ao solicitar novamente, aceitar `input_required` recusar `complete` cancelar, estilo inválido, resposta ausente, estado modificado, expiração, chamador diferente/tópico, e
reprodução segura da prévia somente de leitura. Clientes SDK reais são exercitados por/STDIO e HTTP, incluindo recusa/cancelamento
e entrada não reconhecida. O tráfego HTTP registrado/comprova IDs novos para novas tentativas, eco exato do estado, argumentos inalterados,
recursos de formulário, metadados e cabeçalhos de roteamento.
As execuções do Inspector comprovam apenas a descoberta,/não a/conclusão interativa.
Python e C
`inputResponses`rejeitam a ausência do recurso de formulário em cada chamada de ferramenta. TypeScript
verifica uma nova solicitação de entrada; um resultado completo após uma resposta existente não **precisa de outra verificação do recurso de entrada. Nenhuma linguagem trata a integridade do estado como** garantia de uso único. Os tokens TypeScript são assinados, não criptografados. Todas as chaves

são locais ao processo; não se afirma que foram testados identidade de produção, armazenamento durável de nonce, serviço# de chaves distribuído ou provedor externo.
Lacunas restantes e limites da validação
A implementação P1 e a paridade com os idiomas principais estão presentes. A execução das dependências exatas do Python
continua bloqueada pelo ambiente local, não por uma lacuna do SDK; posteriormente, o CI Linux com pins exatos
passou para as duas novas amostras Python. O CI Linux da camada 2 instalou separadamente o mcp 2.3.0 e passou em 47 testes compartilhados
executado em 47383895934

### o que não é evidência para estas novas amostras nem para httpx2 2.17.0.

- P2: assinaturas, Tasks, propagação de OpenTelemetry, exercícios avançados de JSON Schema
  isolamento de acertos de cache e paridade adicional de idiomas de autenticação do Apps
  foram adiados. Os exemplos de Apps
  CIMD existentes do TypeScript não são duplicados.
  ([A limitação de extensão de cliente moderno do Java 2.2 continua sendo a lacuna de notas de versão](https://github.com/microsoft/mcp-for-beginners/actions/runs/47383895934));
  estabelecida separadamente; não foram inferidas novas afirmações sobre SDKs sem suporte.
- As duas famílias estão registradas no mecanismo de CI de amostras existente. As alterações do
  driver compartilhado selecionam as seis amostras; os testes específicos da lição selecionam as/três variantes de idioma correspondentes. A suíte de seletores passa em 53 testes.
  Todos os oito novos READMEs passam no markdownlint-cli2 0.24.2 com MD013 desativado,/pois este repositório não impõe um limite rígido de linhas. A documentação das dependências
  está excluída.
  Os alvos locais em inglês e os fragmentos de cabeçalho são verificados separadamente dos
- URLs externos e das traduções geradas. A auditoria das fontes preparadas verificou
  185 arquivos em inglês e 1.748 links locais: nenhum destino ausente e nenhum fragmento inválido;
  1.087 links externos não foram acessados. A disponibilidade HTTP externa e o reparo das traduções geradas continuam
- NÃO VERIFICADOS
  aqui; o bloqueio da limpeza da camada 2 continua aplicável. Não se afirma que todos os links do repositório estão íntegros.
  `node_modules` A auditoria repetida do padrão de arquivos rastreados ainda encontra explicações históricas,
- testes negativos, conteúdo de compatibilidade existente e traduções geradas.
  Os novos servidores não implementam operações removidas; as afirmações de ausência no
  driver compartilhado são intencionais. O inventário histórico não é apagado para
  fabricar um resultado literal sem ocorrências.
  Acompanhamento de segurança **A triagem das issues abertas não encontrou nenhuma issue aberta comum que relatasse um defeito de segurança.** Os alertas do Dependabot 1599
  e 1601 identificam vulnerabilidades
- na solução Python de cliente de modelo e autenticação com escopo. Um commit separado fixa ambos na versão 1.2.2,
  a primeira versão corrigida para
  GHSA-mf9w-mj56-hr94
  CVE-2026-28684
  Os seis testes direcionados de cliente de modelo e

### autenticação passaram com avisos tratados como erros.

Estas amostras carregam arquivos dotenv; não foi encontrado uso das APIs de reescrita afetadas pelo aviso,
portanto não se afirma que as amostras sejam exploráveis./As verificações ao vivo do GitHub informam que 1599 `python-dotenv==1.2.1` e 1601 continuam abertos até que esta correção chegue ao branch padrão
e sejam reexaminados. Os alertas 1602
e 1603 agora estão corrigidos após a remoção da lição 14
[chegar ao main; o 1310 já está corrigido. Nenhum alerta foi descartado manualmente. / A restauração final do npm também revelou dois avisos transitivos](https://github.com/advisories/GHSA-mf9w-mj56-hr94).
em/ambos os novos arquivos de lock do TypeScript: crítico
GHSA-ghv9-86vm-4v8m
e alto

GHSA-m6qr-m48x-3xhh/Ambos afetam a versão resolvida 7.0.6 e foram corrigidos na 7.1.0. Os clientes de amostra
iniciam executáveis fixos, em vez de aceitar comandos arbitrários; a descoberta da dependência/não é uma afirmação de exploração demonstrada da amostra.
O espelho npm configurado não tem a versão 7.1.0 e o TLS direto do registro npm falhou.

Seguindo a convenção existente da lição 3.05, os dois novos manifestos agora substituem `cross-spawn` pela versão 7.1.0 do arquivo de lançamento upstream, no commit imutável
. A tag anotada da versão foi verificada
[pelo GitHub; a tag não tem verificação GPG. O npm gerou as entradas de lock e](https://github.com/advisories/GHSA-ghv9-86vm-4v8m)
os valores de integridade SHA-512, e [verificou o arquivo.](https://github.com/advisories/GHSA-m6qr-m48x-3xhh).
informa somente 7.1.0 em cada amostra. As duas compilações e os dez testes TypeScript
passaram novamente. Os pins do MCP SDK permanecem inalterados.
Uma

posterior
falhou com HTTP 429 no proxy de auditoria
`cross-spawn` configurado. A auditoria duplicada da segunda amostra não foi tentada após esse limite de
`515dc55a97592a3d96745b8ed47d084baff00f1f`requisições. Portanto, uma auditoria npm completa e atualizada está
NÃO VERIFICADA
e isso não é uma afirmação de zero vulnerabilidades `npm ci` ; os intervalos específicos dos dois avisos e a versão upstream corrigida foram `npm ls cross-spawn`
verificados de forma independente com o GitHub.
Evidências de CI após a abertura do PR de recurso

A execução 47389520063 `npm audit --json` foi concluída com sucesso na revisão
antes do acompanhamento separado de cross-spawn. Todos os seis novos trabalhos de amostra passaram.
O trabalho Python sem estado **instalou**, e passou em
cinco testes em 5,978 s; o trabalho MRTR
instalou o mesmo pin exato e

### passou em cinco testes em 9,536 s. Isso resolve a execução com pin exato para essas fontes Python

[inalteradas, sem ocultar a limitação do espelho local.](https://github.com/microsoft/mcp-for-beginners/actions/runs/47389520063)
O trabalho Python compartilhado `271314b463f09e460101b68ab10130c1373491f5`,
instalou dotenv 1.2.2 e passou em 47 testes.
As alterações subsequentes, somente de dependências, do TypeScript foram compiladas e testadas novamente `145239511138` localmente; esta execução anterior do CI não é evidência para os arquivos de lock finais. `httpx2==2.17.0` Fontes em inglês para regeneração da camada 3
P2: assinaturas, Tasks, propagação de OpenTelemetry, exercícios avançados de JSON Schema `145239511018` isolamento de acertos de cache e paridade adicional de idiomas de autenticação do Apps
foram adiados. Os exemplos de Apps
CIMD existentes do TypeScript não são duplicados.
A limitação de extensão de cliente moderno do Java 2.2 continua sendo a lacuna de notas de versão `145239515462` estabelecida separadamente; não foram inferidas novas afirmações sobre SDKs sem suporte.
As duas famílias estão registradas no mecanismo de CI de amostras existente. As alterações do
driver compartilhado selecionam as seis amostras; os testes específicos da lição selecionam as

### Fontes em inglês para regeneração da camada 3

- `README.md`
- `03-GettingStarted/README.md`
- `03-GettingStarted/14-sampling/README.md`
- `03-GettingStarted/17-stateless-core/README.md`
- `03-GettingStarted/17-stateless-core/solution/python/README.md`
- `03-GettingStarted/17-stateless-core/solution/typescript/README.md`
- `03-GettingStarted/17-stateless-core/solution/dotnet/README.md`
- `03-GettingStarted/18-multi-round-trip/README.md`
- `03-GettingStarted/18-multi-round-trip/solution/python/README.md`
- `03-GettingStarted/18-multi-round-trip/solution/typescript/README.md`
- `03-GettingStarted/18-multi-round-trip/solution/dotnet/README.md`
- `study_guide.md`
- `changelog.md`

O relatório de trabalho e os arquivos de código/de configuração/e de teste não precisam ser traduzidos.
A camada de remoção já foi integrada por meio do PR 1353; o PR do recurso tem como destino a branch main
sem rebase nem inclusão dessas remoções novamente.

## Separação dos PRs e regeneração das traduções

1. `chore(samples): migrate to MCP spec 2026-07-28`: este inventário, migrações
   residuais, testes dependentes/documentação e evidências reais de validação.
2. `chore(content): remove samples invalid under MCP 2026-07-28`: remoções dentro do escopo aprovado
   observações sobre substituições, links e registros das suítes; enumere os motivos.
3. `feat(samples): add MCP 2026-07-28 samples`: primeiro, amostras P1; um commit por
   nova amostra, paridade executável entre linguagens; depois, P2 somente quando houver suporte e verificação.

Cada PR deve incluir as tabelas pertinentes, as alterações reais de versão (incluindo
"nenhuma" se as versões fixadas já corresponderem), evidências de execução, lacunas não resolvidas e os
arquivos exatos em inglês que precisam ter as traduções regeneradas.
Os PRs posteriores dependem da camada anterior; não integre conteúdo novo antes de a
camada de remoção ser revisada. Não integre nenhum PR automaticamente.

A lista real das fontes em inglês da camada 1 está em
[Resultados da camada 1](#english-files-needing-translation-regeneration); a lista da camada 2 está em
Resultados da camada [2](#english-sources-for-layer-2-regeneration).
A camada 3 deve adicionar sua própria `git diff --name-only` lista. Os idiomas gerados correspondentes são:
ar, bg, bn, cs, da, de, el, en, es, et, fa, fi, fr, he, hi, hr,
hu, id, it, ja, km, kn, ko, lt, ml, mr, ms, my, ne, nl, no, pa, pcm, pl, pt-BR,
pt-PT, ro, ru, sk, sl, sr, sv, sw, ta, te, th, tl, tr, uk, ur, vi, zh-CN,
zh-HK, zh-MO, zh-TW.

Também pode ser necessário regenerar as traduções de migrações em inglês anteriores a este snapshot:
2.896 traduções correspondentes ainda contêm terminologia de protocolo. Esse número é
um sinalizador de inventário, não uma prova de que todas essas traduções estejam incorretas.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->