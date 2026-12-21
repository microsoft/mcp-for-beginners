# Inventário de migração MCP 2026-07-28

Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Data do inventário:** 2026-12-04.
**Referência:** `752147d06c4577ba597d187625e29159ffa7b783`.
**Estado:** inventário com migração da camada 1, remoção da camada 2 e resultados dos exemplos da camada 3;
não é um certificado de conclusão de todo o repositório.
Camada 1 (migração) os resultados estão registados em
[Resultados da camada 1](#layer-1-outcomes-migration-pr). As eliminações efetivas estão registadas
no [registo de remoções](#removal-ledger) e
[Resultados da camada 2](#layer-2-outcomes-removal-pr). Os novos exemplos executáveis e
as lacunas restantes estão registados em [Resultados da camada 3](#layer-3-outcomes-feature-pr).

## Âmbito e método

Antes de editar qualquer ficheiro do repositório, foram enumerados todos os 13 887 caminhos controlados por versões.
Os ficheiros de texto, incluindo todas as traduções controladas por versões, foram pesquisados em busca dos padrões pedidos relativos à
versão, ciclo de vida, Roots, Sampling, Logging, transporte, Tasks e progresso.
Os manifestos de dependências foram inventariados independentemente dos resultados das pesquisas por palavras-chave.
O inventário identificou 77 manifestos, 160 ficheiros README de exemplos de lições em inglês/ou módulos
em Markdown, 156 ficheiros em inglês correspondentes a termos de protocolo antigos ou novos e
2 896 ficheiros traduzidos correspondentes em 55 diretórios de idiomas.
Estas são contagens de ficheiros, não contagens de exemplos com problemas.

As pesquisas incluíram `2025-11-25`, `protocolVersion`, `MCP-Protocol-Version`,
`initialize`, `notifications/initialized`, `Mcp-Session-Id`, armazenamentos de sessão,
encaminhamento persistente, `roots/list`, `list_roots`, `listRoots`, callbacks de roots/de alteração
e notificações, `sampling/createMessage`, `create_message`, `createMessage`,
`sampling_callback`, `logging/setLevel`, `set_logging_level`,
`ctx.log/debug/info/warning/error`, `send_log_message`, `notifications/message`,
`ping`, `send_ping`, subscrições de recursos, `Last-Event-ID`, `tasks/result`,
`tasks/list`, `-32002`, e progresso do cliente para o servidor.
O conjunto de extensões também incluiu notebooks, scripts, manifestos e ficheiros de bloqueio.

A maioria dos exemplos já foi portada em alterações anteriores. A presença de uma palavra correspondente não é
prova de comportamento legado na comunicação. Por exemplo, os testes negativos confirmam que um
cabeçalho removido está ausente; a lição Apps tem uma ferramenta normal chamada `ping`; e Java
usa `initialize` para um gerador de chaves. Nenhum destes casos é um mecanismo de keep-alive do protocolo.

## Fontes oficiais e diferenças em relação ao pedido

Consulte antes de classificar os exemplos:

- [Registo final de alterações](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
- [Registo de funcionalidades preteridas](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
- [Publicação sobre a versão candidata](https://blog.modelcontextprotocol.io/posts/2026-07-28-release-candidate/)
- [Funcionalidades preteridas do SDK Python](https://py.sdk.modelcontextprotocol.io/deprecated/)
- [Lição de migração existente](../01-CoreConcepts/mcp-2026-07-28.md)
- [Regras finais de versionamento](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)
- [Regras finais do MRTR](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr)
- [Extensão Tasks](https://modelcontextprotocol.io/extensions/tasks)

| Grupo de funcionalidades pedido | Estado verificado e consequência para a implementação |
| --- | --- |
| Handshake, cabeçalho de sessão de protocolo, keep-alive de protocolo | Removidos do núcleo moderno; preserve os testes negativos e a documentação de compatibilidade intencional, não a utilização ativa recomendada. |
| Capacidades Roots, Sampling, Logging | Preteridas, não removidas; a remoção mais próxima elegível é uma revisão em ou após 2027-07-28. Não as introduza em exemplos novos. |
| Substituição de Sampling | O registo normativo recomenda APIs diretas do fornecedor. O MRTR altera a entrega do payload de Sampling, ainda preterido; não torna Sampling uma funcionalidade ativa e não preterida. Prefira os exemplos existentes com fornecedores diretos. |
| Elicitation | Utilize MRTR. Os `inputRequests` valores finais contêm `method` e `params`; não copie a forma obsoleta da `type`/`schema` publicação da versão candidata. |
| Substituição de Roots | Utilize argumentos explícitos de ferramentas, URIs de recursos ou configuração do servidor. Um pedido Roots incorporado é um mecanismo de compatibilidade, não o novo design preferencial. |
| Metadados do pedido | A versão do protocolo e as capacidades do cliente são obrigatórias; a identidade do cliente é SHOULD, não MUST. Inclua a identidade nestes exemplos. Não é autenticação. |
| Descoberta e encaminhamento HTTP | Implemente a descoberta; replique o método e a versão do protocolo nos cabeçalhos HTTP. `Mcp-Name` aplica-se a operações com nome, não indiscriminadamente a todas as chamadas RPC. |
| Resultados e sugestões de cache | Os resultados normais do núcleo utilizam `complete`; o MRTR utiliza `input_required`. Os resultados concluídos e passíveis de cache de/list/e `ttlMs` read requerem `cacheScope`; nem todos os resultados são passíveis de cache. |
| Tasks | A extensão introduz `resultType: "task"`. Preserve-o em vez de forçar todas as respostas a `complete`. As operações get/update/e cancel; as operações de resultado list removidas/não são substituições. |
| Notificações e transmissão em fluxo | Utilize subscrições de respostas POST ativadas explicitamente para alterações. O progresso é do servidor para o cliente e está associado ao pedido. Não há GET autónomo nem retoma/da reprodução de eventos. |
| Registos | Prefira o registo da linguagem para stderr e OpenTelemetry. O registo de protocolo por pedido continua a ser um comportamento de compatibilidade preterido, não um novo exemplo de observabilidade. |
| Autorização e esquemas | Valide o emissor, se estiver presente, antes do resgate do código; associe as credenciais ao emissor; prefira o pré-registo CIMD/em vez de DCR. Utilize suporte efetivo para JSON Schema 2020-12, incluindo referências locais e validação com limites definidos. |
| Auditoria de correspondências literais nulas | Incompatível com as traduções mantidas, os avisos obrigatórios do relatório histórico de migração/e os payloads de compatibilidade incorporados válidos. Comunique as correspondências em bruto e classifique cada exceção; não elimine testes úteis nem reescreva a história para obter artificialmente zero correspondências. |

A afirmação do registo de funcionalidades preteridas de que nenhuma funcionalidade foi removida *ao abrigo
da política do ciclo de vida* não anula as remoções incompatíveis com versões anteriores do registo de alterações.
Prevalece a especificação final, não a publicação histórica da versão candidata.

## Suporte dos SDKs

As notas de lançamento foram verificadas, em vez de se inferir o suporte do protocolo a partir de uma versão principal.
O nível mínimo de suporte e o destino/fixado e testado pelo repositório são distintos.
Mantenha os destinos atuais exigidos por [AGENTS.md](../AGENTS.md), em vez de
reverter exemplos já migrados para uma primeira versão com suporte.
Nenhum exemplo é LEGACY apenas porque falta um compilador local ou um espelho de pacotes.

| SDK | Primeiro suporte estável confirmado por evidências de lançamento | Destino existente do repositório | Observações |
| --- | --- | --- | --- |
| Python | [2.0.0](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.0.0) | 2.3.0 | Utilize `MCPServer` e modernos `Client`; inspecione o tráfego de descoberta efetivo. |
| TypeScript/SDK modular de JavaScript | [núcleo 2.0.0](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/%40modelcontextprotocol%2Fcore%402.0.0) e pacotes modulares correspondentes | 2.4.0; adaptador Node 2.1.2 | O antigo adaptador monolítico/legado não é o destino. Os pacotes têm versões de adaptador independentes. |
| C# | [2.0.0](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.0.0) | 2.4.0, net10.0 | Verifique a descoberta/e a negociação por pedido, não apenas as referências a pacotes. |
| Java | [2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0) | 2.2.0 | Utilize `io.modelcontextprotocol.modern`. As notas de lançamento indicam explicitamente que as extensões modernas do cliente ainda não são suportadas. |
| Spring AI | [versão 2.1.0 verificada com suporte](https://github.com/spring-projects/spring-ai/releases/tag/v2.1.0) | 2.1.0 | A opção explícita `MODERN` está presente nas configurações do servidor. A primeira versão com suporte não foi estabelecida de forma independente. |
| Rust | [rmcp 3.0.0](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0) | 3.12.1 | `serve()` por si só ainda seleciona o ciclo de vida legado; utilize o ciclo de vida de descoberta explícito. |
| Inspector | [versão estável atual 2.17.0](https://github.com/modelcontextprotocol/inspector/releases/tag/2.17.0) | 2.17.0 | A versão inclui correções de segurança. Não substitua-a por uma versão predefinida mais antiga de um espelho. |

## Inventário e decisões dos exemplos

Os caminhos com chavetas enumeram pastas irmãs, não projetos adicionais por examinar.
`ok` significa que o inventário estático não identificou qualquer utilização ativa proibida; a execução
continua **NÃO VERIFICADA** até ser registada abaixo. Uma versão de SDK com suporte não é uma
afirmação de que todas as extensões opcionais estão implementadas. Os manifestos de teste partilhados herdam o SDK do exemplo a que pertencem; os exemplos que utilizam apenas SDKs de cloud não são SDKs de servidor MCP.
Os manifestos de teste partilhados herdam o SDK do exemplo a que pertencem; os exemplos que utilizam apenas SDKs de cloud não são SDKs de servidor MCP.

| ficheiro/pasta | lição | linguagem/SDK | funcionalidades utilizadas | estado (removidas/preteridas/ok) | o SDK suporta 2026-07-28? (S/N + versão) | decisão (MIGRAR / REMOVER / LEGADO / MANTER) |
| --- | --- | --- | --- | --- | --- | --- |
| `02-Security/samples/cimd-dcr-auth` | Segurança | SDK modular de TypeScript | HTTP moderno, CIMD, verificações do emissor, compatibilidade explícita com DCR | ok | S, 2.4.0 | MANTER |
| `03-GettingStarted/01-first-server/solution/{dotnet,java,python,rust,typescript}` | Primeiro servidor | C#, Spring AI, Python, Rust, TypeScript | Descoberta, ferramentas, stdio/HTTP, metadados | ok | S, 2.4.0 / 2.1.0 com Java 2.2.0 / 2.3.0 / 3.12.1 / 2.4.0 | MANTER |
| `03-GettingStarted/02-client/solution/{dotnet,java,python,rust,server,typescript}` | Cliente | C#, Java, Python, Rust, TypeScript | Descoberta moderna e chamadas à calculadora | ok | S, 2.4.0 / 2.2.0 / 2.3.0 / 3.12.1 / 2.4.0 | MANTER |
| `03-GettingStarted/02-client/client_example_{csharp.cs,java.java,python.py,typescript.ts}` | Listagens de clientes | C#, Java, Python, TypeScript | Exemplos de clientes modernos abrangidos por conjuntos de testes | ok | S, versões fixadas pelo conjunto de testes proprietário | MANTER |
| `03-GettingStarted/02-client/client_example_rust.rs` | Listagem de cliente órfã | Rust | Legado `serve()` e caminho inexistente para a calculadora irmã | removido | S, rmcp 3.12.1 suporta a substituição | REMOVER: concluído na camada 2; duplicado da solução Rust executável |
| `03-GettingStarted/03-llm-client/solution/{dotnet,java,python,rust,typescript}` | Cliente de modelo | C#, Java, Python, Rust, TypeScript | Integração direta com fornecedor e encaminhamento de ferramentas | ok | S, os manifestos proprietários utilizam destinos atuais | MANTER |
| `03-GettingStarted/04-vscode/solution` | VS Code | Configuração do anfitrião | Iniciar calculadora local | ok | S, servidores modernos referenciados; o suporte do anfitrião é independente | MANTER |
| `03-GettingStarted/05-stdio-server/solution/{dotnet,python}` | Stdio | C#, Python | Transporte local moderno | ok | S, 2.4.0 / 2.3.0 | MANTER |
| `03-GettingStarted/05-stdio-server/solution/typescript` | Stdio | TypeScript | Servidor modular atual, mas descrição obsoleta do pacote | ok | S, 2.4.0 | MIGRAR: corrigir a designação da especificação e verificar o executável. **Concluído na camada 1:** `package.json` a descrição indica agora 2026-07-28; compilação, protocolo stdio em bruto e Inspector 2.17.0 verificados (consulte os resultados) |
| `03-GettingStarted/06-http-streaming/solution/{dotnet,python}` | Streamable HTTP | C#, Python | Progresso associado ao pedido e chamadas sem estado | ok | S, 2.4.0 / 2.3.0 | MANTER |
| `03-GettingStarted/06-http-streaming/solution/java/{calculator-client,calculator-server}` | Streamable HTTP | Java/Spring AI | Cliente moderno, servidor MODERN, progresso | ok | S, 2.2.0 / Spring AI 2.1.0 | MANTER |
| `03-GettingStarted/06-http-streaming/solution/rust/{calculator-httpclient,calculator-httpserver}` | Streamable HTTP | Rust | Descoberta explícita, HTTP sem estado | ok | S, 3.12.1 | MANTER |
| `03-GettingStarted/07-aitk/solution` | Atribuição de toolkit | Listagem Python | Ferramenta de raiz quadrada da calculadora | ok | S, solução Python 2.3.0 referenciada | MANTER |
| `03-GettingStarted/10-advanced/code/{python,typescript}` | Servidor avançado | Python/TypeScript | Esquemas e handlers de ferramentas de baixo nível | ok | S, 2.3.0 / 2.4.0 | MANTER |
| `03-GettingStarted/11-simple-auth/code/basic/{python,typescript}` | Autenticação local por bearer | Python/TypeScript | Ponto final moderno protegido | ok | S, 2.3.0 / 2.4.0 | MANTER |
| `03-GettingStarted/11-simple-auth/code/jwt-lab/{python,typescript}` | Laboratório JWT | Bibliotecas JWT, sem SDK MCP | Exercícios de verificação de tokens | ok | S através dos exemplos de autenticação modernos incluídos; sem dependência autónoma de MCP | MANTER |
| `03-GettingStarted/11-simple-auth/solution/{python,typescript}` | Autenticação com âmbito | Python/TypeScript | Tokens de acesso JWT e ferramentas modernas | ok | S, 2.3.0 / 2.4.0 | MANTER |
| `03-GettingStarted/14-sampling/code/python` | Pedidos de modelo controlados pelo cliente | Python | MRTR a incorporar Sampling preterido, callback do fornecedor, comparação com LLM direto | preterido | S, 2.3.0; não é uma exceção por falta de suporte do SDK | REMOVER: concluído na camada 2; substituições com fornecedor direto e elicitation ligadas |
| `03-GettingStarted/14-sampling/solution/python` | Atribuição de descrição do produto | Python | Mesmo payload de Sampling obsoleto via MRTR | obsoleto | Y, 2.3.0 | REMOVER: concluído na camada 2; pontos de aprendizagem úteis mantidos na nota de substituição |
| `03-GettingStarted/15-mcp-apps/{assignment/typescript/my-app,code/typescript/my-app,ext-apps/examples/basic-host}` | MCP Apps | TypeScript; ext-apps | Recursos de IU, anfitrião em sandbox, chamadas de ferramentas da aplicação | ok | Y, núcleo 2.4.0; ext-apps 2.0.4 | MANTER; distinguir o nome da ferramenta da aplicação do RPC do núcleo removido |
| `03-GettingStarted/15-mcp-apps/code/typescript` | Iniciador de Apps | invólucro npm | Iniciar projeto subordinado | ok | Y através do manifesto subordinado | MANTER |
| `03-GettingStarted/16-foundry-toolbox/python` | Foundry Toolbox | Python/SDK do provider | Descoberta do Toolbox num serviço externo | ok | Y, MCP 2.3.0; serviço em produção não verificado | MANTER |
| `03-GettingStarted/samples/{csharp,java/calculator,javascript,python,rust,typescript}` | Calculadoras | Todas as seis linguagens principais | Ferramentas, descoberta, transportes modernos | ok | Y, pins do destino atual | MANTER |
| `03-GettingStarted/tests/{dotnet,javascript,python}` | Testes partilhados | C#, Node, Python | Comportamento moderno positivo e asserções negativas de métodos removidos | ok | Y, pins dos exemplos proprietários | MIGRAR apenas os testes associados aos exemplos/removidos; manter as asserções negativas |
| `04-PracticalImplementation/samples/csharp/{src/AppHost,src/Calculator,src/ServiceDefaults,tests}` | Implementação prática | C#/Aspire | HTTP moderno e predefinições de serviço | ok | Y, MCP 2.4.0; os projetos de infraestrutura não têm dependência de MCP | MANTER |
| `04-PracticalImplementation/samples/java/containerapp` | Segurança do conteúdo | Java/LangChain4j | Chamadas de ferramentas modernas e provider externo de segurança | ok | Y, cliente moderno configurado; o provider requer credenciais | MANTER |
| `04-PracticalImplementation/samples/{javascript,typescript,python}` | Servidores práticos | JavaScript, TypeScript, Python | Ferramentas modernas/recursos/prompts | ok | Y, 2.4.0 / 2.3.0 | MANTER |
| `04-PracticalImplementation/pagination` | Paginação | Python | Listagem limitada e cursores | ok | Y, conjunto de testes Python partilhado 2.3.0 | MANTER |
| `05-AdvancedTopics/samples` e requisitos da raiz | Conjunto de testes avançados partilhado | Python | Identificadores explícitos, elicitação MRTR, progresso, provider direto, transporte em fila | ok | Y, 2.3.0 | MANTER; alargar separadamente a cobertura das linguagens |
| `05-AdvancedTopics/mcp-root-contexts` | Contexto explícito | Conjunto de testes Python partilhado | Argumentos explícitos/recursos e identificadores autorizados, não a capacidade Roots | ok | Y, 2.3.0 | MANTER: já é uma substituição útil |
| `05-AdvancedTopics/mcp-sampling` | Geração direta pelo provider | Conjunto de testes Python partilhado | API Responses do provider, não Sampling do protocolo | ok | Y, 2.3.0 | MANTER: substituição recomendada pelo registo |
| `05-AdvancedTopics/mcp-oauth2-demo` | OAuth | Java/Spring AI | Servidor MODERNO protegido | ok | Y, 2.2.0 / 2.1.0 | MANTER |
| `05-AdvancedTopics/web-search-mcp` | Pesquisa na Web | Conjunto de testes Python partilhado | Ferramentas de pesquisa e chamadas diretas ao provider | ok | Y, 2.3.0 | MANTER |
| `05-AdvancedTopics/mcp-foundry-agent-integration` | Integração de agentes | Python/notebook | Ponte MCP local e limite da cloud | ok | Y, pin partilhado 2.3.0; serviço em produção não verificado | MANTER |
| `05-AdvancedTopics/mcp-foundry-toolbox/{python,dotnet/Caller,dotnet/HostedAgent,dotnet/tests}` | Agente alojado | Provider/SDKs de agentes | Aprovação de Toolbox externo e pesquisa de ferramentas | ok | Sem SDK direto de servidor MCP; protocolo externo não verificado | MANTER; conservar explicitamente as ressalvas sobre as versões do serviço |
| `06-CommunityContributions/samples/python` | Contribuição CSV | Python | Ferramentas modernas e entrada CSV limitada | ok | Y, 2.3.0 | MANTER |
| `07-LessonsfromEarlyAdoption/samples/python` | Cenários de adoção inicial | Python | Ferramentas modernas e testes isolados do provider | ok | Y, 2.3.0 | MANTER |
| `08-BestPractices/samples/python` | Boas práticas | Python | Validação de ferramentas, comportamento limitado, metadados modernos | ok | Y, 2.3.0 | MANTER |
| `08-BestPractices/reliability-sidecars/python` | Componente auxiliar de fiabilidade | Python, sem dependência de MCP | Novas tentativas e idempotência ao nível da aplicação | ok | Sem SDK de protocolo; utilizável em conjunto com servidores modernos | MANTER |
| `09-CaseStudy/docs-mcp/solution/python` | Recuperação de documentação | Python | Ferramentas modernas de documentação e planos de estudo | ok | Y, 2.3.0 | MANTER |
| `09-CaseStudy/docs-mcp/solution/scenario3` | Documentação do editor | Configuração do anfitrião | Servidor externo no VS Code | ok | Anfitrião externo/comportamento do servidor não verificado | MANTER |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/{lab2/code,lab3/code/weather_mcp,lab4/code/github_mcp_server}` e pyproject da raiz | Laboratórios de fluxos de trabalho | Python | Navegador/meteorologia/Ferramentas do GitHub, descoberta, aprovações explícitas | ok | Y, 2.3.0 | MANTER |
| `11-MCPServerHandsOnLabs/solution` e requirements-test | Base de dados/Laboratórios RAG | Python | Ferramentas modernas, MRTR, chamada obsoleta de registo do protocolo | obsoleto | Y, 2.3.0 | MIGRAR a emissão de registos para stderr e atualizar as verificações dependentes/documentação. **Concluído na camada 1:** `sales_summary` registos para stderr através de `logging`; teste de protocolo, cinco READMEs de laboratórios e `VALIDATION.md` atualizado (ver resultados) |
| `00-Introduction`, `01-CoreConcepts`, `02-Security`, `03-GettingStarted`, `04-PracticalImplementation`, `05-AdvancedTopics`, `06-CommunityContributions`, `07-LessonsfromEarlyAdoption`, `08-BestPractices`, `09-CaseStudy`, `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit`, `11-MCPServerHandsOnLabs`, `12-tooling` Texto pedagógico em inglês | Programa curricular | Documentação e excertos de código integrados | Explicações atuais e referências históricas à/obsolescência | ok | Aplicar aos excertos a tabela do SDK responsável | MIGRAR recomendações residuais/apenas a navegação; preservar avisos corretos |
| `01-CoreConcepts/mcp-2026-07-28.md` | O que mudou | Comparação histórica | Exemplos de protocolo anteriores/e posteriores intencionais | ok | Não é um exemplo legado executável | MANTER; nunca eliminar |
| `AUDIT_REPORT.md`, `REMEDIATION_REPORT.md`, `changelog.md` | Registo histórico | Documentação | Revisões anteriores e limitações registadas | ok | Não são exemplos executáveis | MANTER o histórico; acrescentar os resultados atuais |
| `translations/**`, `translated_images/**` | Programa curricular gerado | Cópias geradas | Referências anteriores ao protocolo, incluindo lições em inglês já removidas | obsoleto/referências removidas | Não inferir suporte do SDK a partir de texto traduzido | MANTER sem alterações; regenerar a partir das fontes em inglês afetadas |

Não existem exemplos LEGACY confirmados com SDK não suportado neste inventário inicial.
Não adicionar um falso aviso de legado a um SDK compatível com a versão moderna porque a execução falha
nesta máquina. A falta de suporte a funcionalidades deve constar da tabela de lacunas.

## Registo de remoções

A camada 2 elimina os seguintes ficheiros da base da camada 1. Os caminhos abaixo são
registos históricos, não ligações para ficheiros que já não existem. A lição protegida
sobre o que mudou e as traduções geradas permanecem inalteradas.

| Área efetivamente removida ou mantida | Motivo | O que a substitui |
| --- | --- | --- |
| ELIMINAR `03-GettingStarted/02-client/client_example_rust.rs` | Ciclo de vida legado; duplica o cliente Rust moderno executável e não tem um manifesto de teste independente; refere um servidor irmão inexistente/; refere um servidor irmão inexistente | [Solução Rust moderna](../03-GettingStarted/02-client/solution/rust/README.md); a lição do cliente mantém essa ligação e acrescenta uma nota de substituição |
| ELIMINAR `03-GettingStarted/14-sampling/code/python/{.env.example,README.md,client.py,provider.py,requirements.txt,server.py,server_direct_llm.py}` | O transporte MRTR é moderno, mas Sampling continua obsoleto; a comparação com geração direta pelo provider duplica o ensino existente sobre geração | [Clientes de modelos com provider direto](../03-GettingStarted/03-llm-client/README.md), [geração direta](../05-AdvancedTopics/mcp-sampling/README.md), e [elicitação MRTR](../05-AdvancedTopics/mcp-protocol-features/README.md) |
| ELIMINAR `03-GettingStarted/14-sampling/solution/README.md` e `solution/python/{.env.example,README.md,client.py,requirements.txt,server.py}` | A atribuição de produto repete a mesma capacidade obsoleta e depende do auxiliar de provider eliminado | [Nota de substituição da lição](../03-GettingStarted/14-sampling/README.md); sem atribuição duplicada nem ligação para um exemplo futuro inexistente |
| REMOVER secções do tutorial e excertos de `03-GettingStarted/14-sampling/README.md` | O texto antigo apresentava incorretamente o MRTR como tornando Sampling atual | Nota de substituição breve no percurso existente, com ligações para a elicitação atual/com provider direto e para a obsolescência normativa/no registo de alterações |
| ELIMINAR `03-GettingStarted/tests/python/test_sampling.py`; substituir apenas as verificações de proteção independentes das capacidades | Catálogo específico do exemplo/as verificações do provider já não têm um exemplo responsável; eliminar a proteção de continuação não relacionada reduziria a cobertura | [Dispositivo de teste de elicitação](../../../03-GettingStarted/tests/python/mrtr_fixture.py), [Regressões MRTR](../../../03-GettingStarted/tests/python/test_mrtr.py), e testes existentes de [provider direto](../../../03-GettingStarted/tests/python/test_llm.py); `test_auth.py` mantêm a associação ao sujeito autenticado |
| Roots autónomo/Nomes de pastas da lição Sampling no Módulo 05 | Não são candidatos a remoção: o conteúdo já ensina contexto explícito/APIs diretas | Manter as substituições atuais e clarificar as notas de obsolescência |
| Ferramenta da aplicação Apps com o nome `ping` | Não é um RPC do núcleo removido; os nomes comuns `tools/call` são definidos pela aplicação | Manter a funcionalidade Apps; clarificar ou mudar o nome apenas se necessário para evitar confusão |

Foram removidos 15 ficheiros no total: a listagem de Rust, 13 ficheiros de código/e documentação
da lição 14 e o ficheiro de teste de Sampling. O percurso da lição permanece como uma nota breve.
As versões dos SDK não mudaram; a remoção de dois manifestos obsoletos não é uma atualização de versão.

As correções da navegação de entrada abrangem a raiz `README.md`, `study_guide.md`,
`03-GettingStarted/README.md`, as lições do cliente e do servidor avançado, Apps
a navegação, a documentação dos testes Python partilhados e a entrada `changelog.md`
atual. As referências ao percurso de auditoria/do registo histórico de alterações permanecem como histórico, não como
ligações ou instruções ativas. `.github/samples.json` já não regista nenhum dos exemplos
eliminados, as verificações de excertos da documentação já não esperam blocos Python
na nota de substituição e as regressões da seleção de CI rejeitam as raízes retiradas.

A integridade da continuação, a expiração, a associação ao/chamador do pedido e a repetição idêntica
continuam abrangidas através da elicitação real do SDK. O dispositivo de teste não é um
novo exemplo de lacuna, sistema de aprovação de produção nem substituto da camada 3.

## Mapa do programa curricular

As linguagens indicam código-fonte executável ou excertos demonstrados, não traduções.
O Módulo 03 suporta normalmente Python, TypeScript, C#, Java e Rust; a calculadora JavaScript
também é um exemplo de primeira classe. O Módulo 05 é sobretudo Python, mais Java
OAuth e agentes alojados em Python/C# . As omissões de linguagens abaixo não indicam falhas do SDK.

| Módulo/lição | Conceitos | Linguagens ou formato |
| --- | --- | --- |
| 00 Introdução; glossário | Anfitriões, clientes, servidores, terminologia | Conceptual |
| 01 Conceitos fundamentais; o que mudou | Ferramentas/recursos/prompts, metadados, descoberta, diferenças históricas | Python, JavaScript, C#, excertos de Java; diagramas de migração |
| 02 Segurança; controlos de segurança; boas práticas e páginas de consulta rápida | Limites de autorização, injeção de prompts, confiança, âmbitos | Conceitos, exemplo CIMD em TypeScript |
| 02 Azure Content Safety e guia de implementação | Limite de segurança do provider | Conceitos ligados a exemplos práticos |
| 03.01 Primeiro servidor | Ferramentas e transportes | Python, TypeScript, C#, Java, Rust |
| 03.02 Cliente | Descoberta, listagem de ferramentas/chamadas | Python, TypeScript, C#, Java, Rust |
| 03.03 Cliente LLM | Integração direta do provider, controlada pelo cliente | Python, TypeScript, C#, Java, Rust |
| 03.04 VS Code | Configuração do anfitrião | JSON e ligações para servidores executáveis |
| 03.05 Stdio | Transporte por processo local, disciplina de stderr | Python, TypeScript, C# |
| 03.06 HTTP streaming | HTTP sem estado, progresso associado ao pedido | Python, C#, Java, Rust |
| 03.07 Toolkit | Anfitrião/experiências com modelos | Atribuição Python e orientações para o anfitrião |
| 03.08 Testes | Asserções de protocolo e mocks de provider | Conjuntos de testes partilhados em Python, Node, C#, Java, Rust |
| 03.09 Implementação | Implementação sem estado e autorização | Conceptual |
| 03.10 Avançado | Ferramentas de baixo nível e validação | Python, TypeScript |
| 03.11 Autenticação simples | Bearer/tokens de acesso JWT, âmbitos | Python, TypeScript |
| 03.12 Anfitriões | Configuração específica do anfitrião | JSON e orientações |
| 03.13 Inspector | Descoberta de ferramentas, execução, depuração | Comandos do Inspector |
| 03.14 Nota de substituição de Sampling | Referências a provider direto e elicitação; tutorial obsoleto removido na camada 2 | Apenas referência; sem demonstração executável de Sampling |
| 03.15 Apps | Recurso de IU, ferramentas, anfitrião em sandbox | Apenas TypeScript |
| 03.16 Foundry Toolbox | Ferramentas de Toolbox externo | Python; requer cloud |
| 03.17 Núcleo sem estado | Descoberta, metadados, identificadores explícitos, listeners em round-robin, sugestões de cache privadas | Python, TypeScript, C# |
| 03.18 Entrada com múltiplas interações | Elicitação, decisões do utilizador, estado protegido, IDs de repetição, limites de reprodução | Python, TypeScript, C# |
| 03 Calculadoras | Implementações de ferramentas, erros, verificações modernas do protocolo | Python, TypeScript, JavaScript, C#, Java, Rust |
| 04 Implementação prática; paginação | Ferramentas/recursos/prompts, segurança do conteúdo, implementação, paginação | Python, TypeScript, JavaScript, C#, Java; paginação em Python |
| 05.01 Integração | Limites do provider | Python partilhado |
| 05.02 Multimodal | Imagem tipada/áudio/conteúdo de texto | Python partilhado |
| 05.03 OAuth | MCP moderno protegido por OAuth | Java/Spring AI |
| 05.04 Contexto explícito | Argumentos permitidos, URIs de recursos, identificadores com expiração | Python partilhado |
| 05.05 Encaminhamento | Encaminhamento da aplicação; orientações sobre cabeçalhos | Python partilhado; sem gateway de cabeçalhos executável |
| 05.06 Geração direta | API direta do provider, orçamentos, gestão de falhas | Python partilhado |
| 05.07 Escalabilidade | Réplicas e estado da aplicação | Conceptual; sem exemplo executável de round-robin |
| 05.08 Segurança | Autorização por operação | Ligações e orientações de Python |
| 05.09 Pesquisa na Web | Ferramentas suportadas por fornecedores | Python |
| 05.10 Transmissão em tempo real | Progresso limitado/cancelamento | Python partilhado; sem exemplo executável de subscrição |
| 05.11 Pesquisa em tempo real | Consultas sensíveis ao contexto | Python partilhado |
| 05.12 Entra | Identidade e autorização | Orientações; limite da cloud |
| 05.13 Integração de agentes do Foundry | Ponte MCP e isolamento de fornecedores | Python/notebook |
| 05.14 Engenharia de contexto | Orçamentos de contexto e recuperação | Python partilhado |
| 05.15 Transporte personalizado | Fila no processo que transporta mensagens MCP reais | Python |
| 05.16 Funcionalidades do protocolo | Descoberta, elicitação MRTR, progresso, sugestões de cache | Python partilhado |
| 05.17 Agentes adversariais | Ferramentas partilhadas, funções de raciocínio opostas | Python partilhado |
| 05.18 Agente alojado | Descoberta de caixa de ferramentas, aprovações, pesquisa de ferramentas | Python, C#; requer cloud |
| 06 Comunidade | Conceção de contribuições e ferramentas CSV limitadas | Python |
| 07 Adoção inicial; servidores Microsoft | Compromissos entre cenários e anfitrião/limites do serviço | Cenários Python e orientações conceptuais |
| 08 Boas práticas; componentes auxiliares de fiabilidade | Validação, novas tentativas, idempotência, cancelamento | Python |
| 09 Índice de estudos de caso | Padrões de produção e ressalvas | Conceptual |
| 09 Azure DevOps/YouTube | Automação externa e aprovação de escrita | Conceptual/externo |
| 09 API Management | Gateway de API para ferramentas | Externo/orientações para cloud |
| 09 Docs MCP, cenários 1-3 | Recuperação, planos de estudo, integração com o editor | Python e configuração do anfitrião |
| 09 Publora | Publicação remota e autorização | Orientações para serviços externos |
| 09 Agentes de viagem | Orquestração de agentes | Orientações para exemplos externos |
| 10 Laboratório 1 | Modelos e anfitriões | Configuração do conjunto de ferramentas |
| 10 Laboratório 2 | Ferramentas do browser e cliente de modelo | Python |
| 10 Laboratório 3 | Servidor meteorológico e Inspector | Python |
| 10 Laboratório 4 | GitHub autorizado/Automação do VS Code | Python |
| 11.00 Introdução | Integração com bases de dados | Solução de retalho partilhada em Python |
| 11.01 Arquitetura | Repositório/limites dos fornecedores | Solução de retalho partilhada em Python |
| 11.02 Segurança | Autorização por loja e multi-inquilino | Solução de retalho partilhada em Python |
| 11.03 Configuração | Dependências e serviços locais | Python, SQL, contentores |
| 11.04 Base de dados | Esquema, segurança ao nível das linhas, vetores | SQL |
| 11.05 Servidor MCP | Ciclo de vida moderno e MRTR | Python |
| 11.06 Ferramentas | Consultas de retalho limitadas | Python |
| 11.07 Pesquisa semântica | Limite de incorporação e recuperação | Python, PostgreSQL/pgvector |
| 11.08 Testes | Protocolo e integração com a base de dados | Python |
| 11.09 VS Code | Configuração do anfitrião local | JSON |
| 11.10 Implementação | Limite remoto protegido | Orientações; o exemplo local usa stdio |
| 11.11 Monitorização | Registos e métricas da aplicação | Python; o registo do protocolo requer migração |
| 11.12 Boas práticas | Autorização, tratamento de falhas, operações | Solução partilhada em Python |
| 12 Ferramentas; 12.01 Aplicação Copilot | Configuração do anfitrião e aprovação de ferramentas | Configuração e orientações |

## Análise de lacunas

P1 corresponde ao servidor principal/correção do cliente e substituição do material didático removido.
P2 corresponde a extensões opcionais, profundidade operacional e paridade adicional entre linguagens.
P3 corresponde a material pedagógico complementar. Os percursos propostos não são ligações até existirem.
Uma pesquisa em todo o repositório não encontrou nenhum `subscriptions/listen`,
`tasks/get`, `tasks/update`, `traceparent`nem de JSON Schema `2020-12` explícito e executável.
O suporte implícito do SDK não equivale a uma lição que exercite essa funcionalidade.

| conceito | abrangido atualmente? (onde) | lacuna | exemplo proposto | módulo-alvo | linguagens | prioridade (P1/P2/P3) |
| --- | --- | --- | --- | --- | --- | --- |
| Pedidos sem estado e identificadores explícitos | [03.17](../03-GettingStarted/17-stateless-core/README.md), adicionados na camada 3 | Resolvido para três linguagens; a persistência distribuída está fora do âmbito | Armazenamento de aplicação partilhado, identificador explícito do cesto, dois listeners, sem afinidade | 03 | Python, TypeScript, C# | P1 |
| Descoberta e seleção de versões | [03.17](../03-GettingStarted/17-stateless-core/README.md), adicionadas na camada 3 | Resolvido para três linguagens; as versões exatas de Python estão verificadas em CI | Descoberta real por STDIO, erros de versão de abertura não suportada, recuperação HTTP, clientes SDK apenas modernos | 03 | Python, TypeScript, C# | P1 |
| Elicitação MRTR | [03.18](../03-GettingStarted/18-multi-round-trip/README.md), adicionada na camada 3 | Resolvido para três linguagens; as versões exatas de Python estão verificadas em CI | Entrada do utilizador não sensível, aceitar/recusar/cancelar, estado protegido, eco exato e novos IDs | 03 | Python, TypeScript, C# | P1 |
| Substituição de Roots | [03.17](../03-GettingStarted/17-stateless-core/README.md), adicionada na camada 3 | Resolvido para três linguagens | Chaves de documentos permitidas como argumentos normais; sem caminhos arbitrários nem capacidade Roots | 03 | Python, TypeScript, C# | P1 |
| Substituição de Sampling | Clientes de fornecedor diretos em 03.03; geração em 05.06; [nota de substituição](../03-GettingStarted/14-sampling/README.md) | Resolvido por reutilização e novas ligações de contexto/de entrada do utilizador entre linguagens | Sem exemplo duplicado do payload de Sampling; MRTR não reverte a descontinuação de Sampling | 03 e 05 | Clientes Python, TypeScript e C existentes#, Java e Rust | P1 |
| Subscrições de alterações | Prosa nas lições/de transmissão do protocolo | Sem fluxo opcional executável, confirmação, etiquetagem de notificações ou limpeza após desligação | `mcp-subscriptions` | 05 | Python, TypeScript, C# após verificação do código-fonte | P2 |
| Extensão Tasks | Prosa das lições sobre conceitos fundamentais e migração | Sem ciclo de vida de tarefas duradouras executável/obter/atualizar/cancelar | `mcp-tasks` com negociação explícita da extensão e erros terminais | 05 | Python, TypeScript, C# após verificação do código-fonte; confirmada a lacuna da extensão do cliente moderno Java 2.2 | P2 |
| MCP Apps | Servidor TypeScript executável/anfitrião em 03.15 | Python/C# paridade e matriz de anfitriões | Estender a lição existente, sem outra cópia em TypeScript | 03.15 | Python, C# apenas se as APIs do SDK da extensão forem verificadas | P2 |
| Âmbito da cache e cabeçalhos de encaminhamento | [03.17](../03-GettingStarted/17-stateless-core/README.md) gateway e verificações no protocolo | Consistência dos cabeçalhos/Sugestões privadas de TTL zero abrangidas; isolamento dos acertos de cache ainda adiado | Sem implementação de cache nem alegação de reutilização da cache testada | 03/05 | Python, TypeScript, C# | P2 |
| OpenTelemetry e stderr | Prosa sobre registadores stderr e monitorização | Sem exercício de propagação do contexto de rastreio; o sistema de retalho continua a emitir registos de protocolo descontinuados | `mcp-observability`, explícito `_meta` contexto e captura de stderr | 05 | Python, TypeScript, C# após verificação do código-fonte | P2 |
| Reforço da autorização | Exemplo CIMD em TypeScript e testes do emissor | Paridade com linguagens adicionais; não se pode presumir que o serviço de autenticação externo foi testado | Estender a lição de autenticação existente em vez de a duplicar | 02 | Python, C# após confirmação do suporte no SDK de autenticação | P2 |
| JSON Schema 2020-12 completo | Esquemas gerados normais | Sem demonstração específica de `$defs`/`$ref`/composição e saída não baseada em objetos | `mcp-json-schema` com resolução de referências apenas local e limites de validação | 05 | Python, TypeScript, C# após verificação do código-fonte | P2 |
| Antes/após a migração | Lição protegida 01 sobre as alterações | Sem comparação executável da migração, lado a lado | Adicionar uma comparação anotada à lição existente depois de os exemplos de substituição serem comprovados | 01 | Python primeiro; não voltar a recomendar opções antigas | P3 |

## Plano de verificação e evidências

**Inventário concluído:** análise completa dos ficheiros monitorizados, manifestos do SDK, mapa de tópicos em inglês,
comparação com a especificação oficial e verificações de suporte nas notas de versão.
**Evidências da execução da camada 1:** registadas em
[Resultados da camada 1](#layer-1-outcomes-migration-pr). Os exemplos que a camada 1 não
alterou não foram executados novamente, e as alegações anteriores sobre testes do repositório não constituem evidências
atuais.

A análise inicial do ambiente encontrou apenas um iniciador do Python da Windows Store, sem comandos
Node/npm/Java/Maven/ou Rust no PATH, e um iniciador de .NET sem nenhum
SDK instalado. A tentativa de inventário de Python não iniciou um processo Python e
foi interrompida; o inventário concluído utilizou o PowerShell/em vez de .NET.
Tentar disponibilizar ferramentas de forma isolada após falhas concretas por falta de ferramentas, sem
alterar as definições partilhadas da máquina. Não atribuir a indisponibilidade de um runtime a uma
sandbox nem classificar erradamente o exemplo como LEGACY.

Para cada exemplo alterado/ou novo, registar: versões exatas do SDK/e do runtime, comandos de compilação/e teste,
código de saída, versão do protocolo,/metadados do pedido, `resultType`, sugestões de cache,
funcionalidades expostas e resultado do Inspector 2.17.0. Falhar perante avisos de descontinuação.
Para HTTP bruto, validar os cabeçalhos obrigatórios e a ausência de estado de sessão do protocolo.
Simular os limites do fornecedor apenas nos testes; comunicar separadamente as verificações junto do fornecedor real.
Limpar todos os processos iniciados para a verificação.

Executar a validação local dos destinos das ligações e dos fragmentos em inglês e nas traduções,
distinguindo falhas de tradução preexistentes de regressões. Os ficheiros de tradução
não podem ser reparados manualmente. A disponibilidade de ligações externas é uma verificação de rede
separada; uma pesquisa de Markdown apenas sintática não verifica ligações.
Não afirmar que não existem ligações quebradas enquanto houver categorias por verificar ou com falhas.

## Resultados da camada 1 (PR de migração)

Data: 2026-12-04. Ramo `leestott-migrate-samples-mcp-2026-07-28`.

### Alterações efetuadas

| Caminho | Alteração | Motivo |
| --- | --- | --- |
| `11-MCPServerHandsOnLabs/solution/server.py` | `sales_summary` registos `sales_summary row_count=<n>` através de Python `logging` (stderr) em vez de `ctx.session.send_log_message` | A capacidade de registo do protocolo está obsoleta desde 2026-07-28; o auxiliar do SDK gerou `MCPDeprecationWarning` (4 avisos na execução de referência) |
| `11-MCPServerHandsOnLabs/solution/tests/stdio_server.py` | Chamadas `logging.basicConfig(level=logging.INFO)` no ponto de entrada do servidor de testes | Tornar a linha stderr observável no teste do protocolo |
| `11-MCPServerHandsOnLabs/solution/tests/test_stdio.py` | `wire` a fixture captura stderr; `test_wire_mrtr_and_stderr_logging` afirma que não há `notifications/message` mesmo com `io.modelcontextprotocol/logLevel: info`, afirma a linha stderr e confirma que a nova tentativa não envia nenhuma notificação de registo | Substitui a asserção de que chega uma notificação de registo do protocolo |
| `11-MCPServerHandsOnLabs/{README.md,01-Architecture,05-MCP-Server,08-Testing,11-Monitoring}/README.md` | O texto da lição indica agora que os registos do operador vão para stderr e que não são emitidas notificações de registo do protocolo; `08-Testing` mostra um comando `-W error` pytest | Manter as lições em inglês consistentes com o código |
| `11-MCPServerHandsOnLabs/solution/VALIDATION.md` | Linhas atualizadas e uma subsecção «revalidação de 2026-12-04» | Registar o desvio e as evidências |
| `03-GettingStarted/05-stdio-server/solution/typescript/package.json` | `description` indica 2026-07-28 (era 2025-11-25) | Etiqueta desatualizada; o código já utilizava `serveStdio` com `legacy: "reject"` |
| `changelog.md` | Nova entrada «4 de dezembro de 2026» | Convenção do repositório para alterações significativas |

### Atualizações de versões do SDK

Nenhuma. Todos os manifestos já correspondem às versões-alvo fixadas em AGENTS.md (Python `mcp`
2.3.0, TypeScript 2.4.0 com adaptador Node 2.1.2, C# 2.4.0 em net10.0, SDK Java
2.2.0 com Spring AI 2.1.0, `rmcp` 3.12.1, Inspector 2.17.0). Os requisitos mínimos de suporte na tabela do SDK acima são indicados separadamente e nada foi revertido para uma versão anterior.
na tabela do SDK acima são indicados separadamente e nada foi revertido para uma versão anterior.

### Pontos de entrada verificados (revisão estática, não são necessárias alterações)

| Área | Evidência | Resultado |
| --- | --- | --- |
| TypeScript/clientes JavaScript | `versionNegotiation` fixados em 2026-07-28 | Moderno; sem alterações |
| TypeScript/servidores stdio JavaScript | `serveStdio(..., { legacy: "reject" })` | Moderno; sem alterações |
| TypeScript/servidores HTTP JavaScript | `createMcpHandler` transporte por pedido | Moderno; sem alterações |
| C# | Todos os clientes definem `McpClientOptions { ProtocolVersion = "2026-07-28" }`; os servidores HTTP utilizam `WithHttpTransport(o => o.Stateless = true)` | Moderno; sem alterações |
| Java | Todas as importações usam `io.modelcontextprotocol.modern.*`; os servidores Spring AI selecionam `MODERN` | Moderno; sem alterações |
| servidores stdio Rust (`01-first-server/solution/rust`, `samples/rust`) | Chamam `.serve(stdio())` mas substituem `supported_protocol_versions()` por `[V_2026_07_28]` apenas. No rmcp 3.12.1 `serve_server_with_ct_inner` responde `server/discover`, aceita o primeiro pedido com `_meta`integrado completo e rejeita `initialize` porque `negotiate_protocol_version` não encontra qualquer versão com negociação inicial. A ressalva do inventário sobre `serve()` aplica-se ao lado do cliente. | Moderno, segundo a leitura do código-fonte; **NÃO VERIFICADO por execução** (não foi disponibilizado um conjunto de ferramentas Rust; nenhum ficheiro Rust foi alterado) |
| Python `docs_client.py` | A predefinição é `PROTOCOL_VERSION` com um verdadeiro `send_discover`; `--legacy-server` é opcional para um ponto final externo explícito, imprime um aviso em stderr e é rejeitada para a demonstração incluída | Opção de compatibilidade intencional; sem alterações |
| Python `ClientSession(*streams)` em `05-AdvancedTopics/samples/queue_transport.py` | Executado com `python -W error`: a descoberta lista 2026-07-28, `tools/list` e `tools/call` são bem-sucedidos, código de saída 0 | Moderno; sem alterações |
| Órfão `client_example_rust.rs`, pastas de amostragem lesson-14 | Não alterado | Pertence à camada de remoção |

### Evidências de validação

Os ambientes de execução do anfitrião foram disponibilizados numa pasta de sessão isolada; nenhum ambiente
partilhado foi alterado. Python 3.13.17 (pacote NuGet oficial), Node 26.14.0
(SHA-256 verificado face ao oficial `SHASUMS256.txt`) e npm 11.21.3.

| Verificação | Comando (a partir do diretório indicado) | Resultado |
| --- | --- | --- |
| Estado de referência dos Labs antes da correção | `pytest -q -W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning` em `11-MCPServerHandsOnLabs/solution` | 39 passaram, 1 foi ignorado, 4 `MCPDeprecationWarning` de `server.py:99` |
| O filtro deteta o código antigo | Mesmo comando com o `server.py` restaurado | 4 falharam |
| Labs após a correção | Mesmo comando | 39 passaram, 1 foi ignorado, sem avisos (execução final 2026-12-04 16:42 UTC) |
| Instalação e compilação dos Labs (`.github/samples.json`) | `pip check`; `python -m compileall -q .` | Sem requisitos quebrados; código de saída 0 |
| Compilação stdio de TypeScript | `npm ci` depois `npm run build` em `03-GettingStarted/05-stdio-server/solution/typescript` | Código de saída 0 |
| Protocolo stdio de TypeScript | JSON-RPC bruto através de stdio | `server/discover` devolve `resultType: "complete"` com `supportedVersions: ["2026-07-28"]`; `tools/list` e `tools/call` são bem-sucedidos; `ping` e `initialize` devolvem -32601; stdout contém apenas JSON-RPC |
| Inspector stdio de TypeScript | CLI do Inspector 2.17.0, `--protocol-era modern`, `tools/list` e `tools/call` | Bem-sucedido |
| Exemplo de transporte de fila | `python -W error queue_transport.py` em `05-AdvancedTopics/samples` | Código de saída 0 |
| Lint de Markdown | `markdownlint-cli2` nos 7 ficheiros Markdown alterados, comparados com a versão de base | 351 ocorrências antes e depois; nenhuma ocorrência nova (todas preexistentes, principalmente MD013/MD022/MD032 em `changelog.md` entradas) |
| Ligações e fragmentos locais | Script nos 7 ficheiros Markdown alterados | 80 ligações locais verificadas, 0 em falta, 0 fragmentos inválidos |

### Itens por verificar e bloqueios

- **Testes da base de dados dos Labs.** Um teste é ignorado porque `TEST_DATABASE_URL` não está definido. Não estava disponível nenhum PostgreSQL ativo/com pgvector.
- **O `httpx2` bloqueio local.** `requirements-test.txt` fixa a versão 2.17.0; o único índice acessível (é um proxy de pacotes Microsoft desatualizado) cuja versão máxima é a 2.16.2 e `files.pythonhosted.org` falha a negociação TLS neste anfitrião. O conjunto de testes local dos Labs foi executado com a versão 2.16.2. Não foram utilizadas opções para contornar o TLS nem instalações globais. **Atualização de CI a montante comunicada pelo coordenador:** [tarefa dos Labs Linux da camada 1](https://github.com/microsoft/mcp-for-beginners/actions/runs/47380283122/job/145206990877) instalou a versão exata `mcp==2.3.0` e `httpx2==2.17.0`; `python -m pytest -q` devolveu `39 passed, 1 skipped in 3.00s` em `2026-12-04T16:51:34.6614726Z`. Isto resolve a execução offline dos Labs com a versão exata fixada em CI, mas não a limitação do espelho local.
- **Inspector para o servidor dos Labs.** Não foi executado novamente para esta alteração; a execução registada anteriormente está em `VALIDATION.md`. O teste do protocolo stdio exercita o mesmo comportamento.
- **Modo Web do Inspector.** O Inspector 2.17.0 utiliza por predefinição a era do protocolo legado, pelo que as execuções ad hoc da CLI contra servidores apenas modernos são rejeitadas, a menos que `--protocol-era modern` seja passada. Os `npm run inspector` scripts e ficheiros README existentes não foram alterados; os utilizadores selecionam a era moderna na interface. Registado apenas como observação.
- **Fixação da versão stdio de TypeScript.** `serveStdio` fixa a ligação à versão do primeiro pedido. Um `protocolVersion` inválido como primeiro pedido devolve -32022, mas uma versão diferente após um primeiro pedido válido não é rejeitada. Isto corresponde à nota de migração do SDK de TypeScript 2.4.0 e não é um defeito do exemplo.
- **Não executado na camada 1:** Java, C# e exemplos de Rust (nenhum JDK/Maven, SDK do .NET ou cadeia de ferramentas de Rust disponibilizados, e nenhum desse código foi alterado), além dos conjuntos de testes dos exemplos que a camada 1 não abrangia. Não interprete isto como lacunas de suporte ou estado LEGACY.
- **Referência de base das ligações do repositório (comunicada pelo coordenador).** Foram examinados 8 375 ficheiros Markdown controlados e 36 470 candidatos a destinos locais, tendo sido filtrados 56 falsos positivos em código inline. Destinos locais em falta: inglês 0, traduções geradas 2 413 (por exemplo `translations/ar/01-CoreConcepts/README.md:71` para `./mcp-2026-07-28-release-candidate.md`, e `translations/ar/02-Security/README.md:492` para `./mcp-security-best-practices-2025.md`). Estes casos são anteriores a este trabalho e não podem ser editados manualmente. Ligações HTTP externas (54 630 ocorrências) e 973 ligações com fragmentos não foram verificadas, pelo que não se afirma que haja «zero ligações quebradas» em todo o repositório.

### Exceções classificadas do grep

Não é intencionalmente produzido um grep com zero correspondências literal. As ocorrências restantes fora
da lição de migração protegida são:

- Afirmações negativas de que `Mcp-Session-Id` está ausente: `03-GettingStarted/tests/*`, `02-Security/samples/cimd-dcr-auth/test/server.test.ts`, `05-AdvancedTopics/tests/test_advanced.py`, `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/.../test_protocol.py`, `09-CaseStudy/docs-mcp/.../test_scenarios.py`, e os testes de Java e Rust.
- `05-AdvancedTopics/tests/test_advanced.py:195`, que afirma que `ping` e `logging/setLevel` são rejeitados.
- Texto histórico ou explicativo `2025-11-25` em `01-CoreConcepts/mcp-2026-07-28.md`, `01-CoreConcepts/README.md`, `08-BestPractices/README.md`, `changelog.md`, `AUDIT_REPORT.md` e `05-AdvancedTopics/mcp-foundry-toolbox/README.md`.
- Lesson-14 `sampling_callback` e `03-GettingStarted/tests/python/test_sampling.py` existiam na camada 1; ambos são removidos na camada 2.
- Todo o conteúdo `translations/` , que é regenerado em vez de editado.

### Ficheiros em inglês que precisam de regeneração das traduções

Só o Markdown é traduzido. `translations/` não foi modificado.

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

Data: 2026-12-04. Ramo `leestott-mcp-invalid-sample-removals`.
Base: `leestott-migrate-samples-mcp-2026-07-28` em
`1b97fd49ed6dfffbc6413ac81d1bd95d509f9261`.

O [registo de remoção](#removal-ledger) documenta cada eliminação efetiva e a respetiva
substituição. Sem atualização do SDK, novo exemplo curricular ou edição manual de traduções.

### Evidências de validação das remoções

Ambiente de execução local: CPython 3.13.17 isolado; MCP 2.3.0, pytest 9.2.0,
PyJWT 2.15.1, python-dotenv 1.2.2, OpenAI **3.60.0**, e httpx2 **2.16.2**.
A versão do fornecedor é um substituto para diagnóstico, não a versão
OpenAI 3.61.0 fixada no repositório; consulte a limitação abaixo. Nenhum manifesto foi revertido para uma versão anterior.
Node 26.14.0 executa diretamente o iniciador em cache do Inspector 2.17.0, com
`MCP_CATALOG_PATH` limitado a artefactos da sessão em vez da pasta pessoal do utilizador.
Todos os comandos abaixo são executados a partir da raiz do repositório, salvo indicação em contrário.

| Verificação | Comando ou evidência | Resultado |
| --- | --- | --- |
| Continuação direcionada/regressões de autenticação | `python -m pytest -q -W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning 03-GettingStarted/tests/python/test_mrtr.py 03-GettingStarted/tests/python/test_auth.py --tb=short` | 11 passaram em 4,20 s; sem avisos |
| Conjunto de testes Python sobrevivente do Módulo 03 | Mesmas opções de avisos com `03-GettingStarted/tests/python 03-GettingStarted/samples/python --tb=short` | 47 passaram em 39,72 s; stdio do SDK real/HTTP, limite do fornecedor direto simulado, sem avisos |
| Recolha, dependências, sintaxe | `python -m pytest -q --collect-only 03-GettingStarted/tests/python 03-GettingStarted/samples/python`; `python -m pip check`; `python -m compileall -q 03-GettingStarted` | 47 recolhidos; sem requisitos quebrados; código de saída 0 |
| Seleção do conjunto de testes e registo | `python -m unittest discover -s .github/scripts -p "test_*.py" -v`; `python .github/scripts/samples_ci.py --full --report <session-artifact>` | 51 passaram; 30 raízes de conjuntos executáveis selecionadas; nenhuma raiz de exemplo desativada |
| Substituto MRTR atual existente | `python -W error 05-AdvancedTopics/samples/advanced_client.py` | Código de saída 0; `Protocol: 2026-07-28 complete`, sete ferramentas, resultados de recursos/de pedidos `beginner brief about weather`, três observações |
| Inspector, dispositivo de teste | `node $Inspector --cli --protocol-era modern --transport stdio --method tools/list $Python 03-GettingStarted/tests/python/mrtr_fixture.py`; repetir com `--method tools/call --tool-name list_records` | Apresenta `record` e `list_records`; devolve uma lista vazia, `isError: false`; código de saída 0 |
| Servidor MRTR sobrevivente do Inspector | Mesmo `tools/list` comando com `05-AdvancedTopics/samples/advanced_server.py` | Sete ferramentas atuais; código de saída 0. A elicitação interativa foi testada pelos testes do cliente SDK/e não por esta chamada da CLI |
| Todas as ligações e âncoras locais em inglês | Auditoria só de leitura `md_link_audit.py --english` da sessão da camada 1, com relatório JSON nesta sessão | 177 ficheiros Markdown em inglês, 1 696 ligações locais, 0 destinos em falta, 0 fragmentos inválidos; 1 061 ligações externas não obtidas |
| Destinos locais de todo o repositório | Auditoria PowerShell de referências inline do coordenador/após preparar as eliminações | 8 372 ficheiros Markdown, 36 370 candidatos a destinos locais, 0 em falta em inglês; 2 468 em falta nas traduções geradas |
| Ficheiros protegidos e eliminações | `git diff --cached --exit-code` para traduções, imagens traduzidas, a lição de alterações e ambas as lições de substituição do Módulo 05; verificações da existência no sistema de ficheiros de todos os caminhos eliminados | Conteúdo protegido inalterado; destinos eliminados ausentes |

Cobertura mantida: resultados intermédios `input_required` e finais, descoberta,
indicações de cache, erros de versão não suportada, capacidade de elicitação em falta,
estado/adulterado ou expirado, argumentos alterados, reutilização com ferramenta errada, associação de assunto
autenticada aceite/recusada/entrada cancelada e repetição idêntica.
As novas tentativas de autorização em bruto utilizam agora IDs JSON-RPC novos. As afirmações negativas existentes
no protocolo relativas a cabeçalhos removidos/e métodos mantêm-se intactas.

### Limitações restantes das remoções

- **O lint de Markdown não está limpo.** O `markdownlint-cli2` predefinido nos dez
  ficheiros Markdown alterados deteta 757 ocorrências, face a 747 na versão de base da camada 1
  Apenas MD013 (comprimento de linha de 80 colunas) aparece em linhas adicionadas, sobretudo nas
  tabelas de evidências/de inventário obrigatórias; não há novas falhas de regras que não sejam de comprimento.
  O repositório recomenda comprimentos razoáveis, não um limite rígido. A formatação existente
  não foi reescrita como parte desta camada de remoção.
- **Conjunto exato de dependências locais: NÃO VERIFICADO.** O proxy de pacotes configurado
  disponibiliza OpenAI apenas até à versão 3.60.0, pelo que a instalação do requisito
  `openai==3.61.0` inalterado falha. O PyPI direto falha a negociação TLS para
  `files.pythonhosted.org`. A execução dos 47 testes utiliza OpenAI 3.60.0 para diagnóstico;
  não confirma a versão exata fixada do fornecedor. Não foi utilizada nenhuma substituição TLS insegura,
  alteração das definições da máquina partilhada ou alteração da versão fixada no repositório.
- **As traduções geradas precisam de ser regeneradas.** Os 2 468
  destinos locais em falta correspondem aos 2 413 destinos de base mais **55 ligações obsoletas novas**:
  `translations/<language>/03-GettingStarted/02-client/README.md` continua a ligar
  a `../../../../03-GettingStarted/02-client/client_example_rust.rs`.
  . O código-fonte do cliente em inglês aponta agora para a solução executável. Regenere
  todas as 55 versões correspondentes em vez de as editar manualmente ou manter um código de substituição falso.
- **Âmbito das ligações.** A auditoria com expressões regulares de todo o repositório não obtém os seus 54 491 candidatos a ligações
  externas nem valida os seus 981 candidatos com fragmentos.
  A auditoria inglesa separada valida os fragmentos locais de Markdown, não todas as
  âncoras traduzidas nem um sítio renderizado completo. As contagens de candidatos diferem
  da auditoria inicial porque os falsos positivos em código inline são filtrados anteriormente.
  Isto significa zero referências locais em inglês quebradas, não zero em todo o repositório.
- **Ambientes de execução dos exemplos inalterados.** Rust, Java e C# não foram executados localmente;
  não está instalado nenhum SDK correspondente e o respetivo código-fonte não foi alterado.
  As chamadas a fornecedores em produção e a autorização na nuvem permanecem **NÃO VERIFICADAS** sem
  credenciais. O novo dispositivo é apenas para testes, não é uma nova lição implementável.
- **Não se afirma intencionalmente que a pesquisa literal por zero resultados produza zero ocorrências.** As palavras das funcionalidades removidas
  mantêm-se em testes negativos, registos históricos, explicações de descontinuação,
  na lição protegida sobre novidades, em traduções imutáveis e no nome da ferramenta
  Apps. As implementações ativas de Sampling da lição 14 foram eliminadas; os nomes
  não foram ocultados para fabricar uma contagem igual a zero.

### Fontes em inglês para regeneração da camada 2

Regenerar estas fontes em inglês alteradas nas línguas geradas indicadas
abaixo; não editar manualmente os ficheiros traduzidos:

- `README.md`
- `study_guide.md`
- `changelog.md`
- `03-GettingStarted/README.md`
- `03-GettingStarted/02-client/README.md`
- `03-GettingStarted/10-advanced/README.md`
- `03-GettingStarted/14-sampling/README.md`
- `03-GettingStarted/15-mcp-apps/README.md`
- `03-GettingStarted/tests/python/README.md`

Conciliar ou remover os homólogos gerados desatualizados destas fontes eliminadas
através do fluxo de trabalho de tradução:

- `03-GettingStarted/14-sampling/code/python/README.md`
- `03-GettingStarted/14-sampling/solution/README.md`
- `03-GettingStarted/14-sampling/solution/python/README.md`

Este relatório de trabalho e os ficheiros de configuração/e de teste/de exemplo em Markdown não
precisam de regeneração da tradução. As ligações geradas existentes podem continuar desatualizadas
até à execução desse fluxo de trabalho; não se pretende que esta PR as tenha corrigido.

### Pedido de limpeza das traduções: bloqueado

Um pedido de seguimento solicitou a eliminação das traduções desatualizadas. Uma verificação dos caminhos controlados
encontrou **165 ficheiros traduzidos verdadeiramente órfãos**: os três caminhos de README em inglês eliminados
têm homólogos em todas as 55 línguas geradas. Os READMEs raiz traduzidos da lição 14, nas 55 línguas, continuam a ter uma fonte em inglês
que agora contém (a nota de substituição
; o mesmo se aplica aos 55 ficheiros de lições de cliente que contêm ligações Rust)desatualizadas. Estes 110 ficheiros precisam de ser regenerados, não eliminados na totalidade.
O fluxo de trabalho documentado do Co-op Translator não está disponível neste ramo:

contém apenas
`.github/workflows/` . A lista de fluxos de trabalho ativos do repositório `samples-ci.yml`também não inclui um fluxo de trabalho de
limpeza de traduções. Consequentemente,/não foi possível executar a limpeza automatizada. Não foram feitas edições manuais aos ficheiros gerados nem
foi usada qualquer alternativa com um script de eliminação. Os responsáveis pelo repositório têm de restaurar
o processo de tradução aprovado para reconciliar os 165 ficheiros órfãos e
regenerar as fontes afetadas; esta PR não afirma que isso tenha acontecido.
Resultados da camada 3

## PR de funcionalidade (Data: 2026-12-04. Os novos exemplos usam as versões fixadas de destino já existentes no repositório, em vez de recuarem para as versões mínimas com suporte inicial. Não foram editadas traduções geradas.)

Exemplo de núcleo sem estado
Adicionado

### com Python,

TypeScript e [03.17](../03-GettingStarted/17-stateless-core/README.md) servidores C e clientes SDK. Dois listeners HTTP independentes
partilham um armazenamento limitado em processo; um terceiro listener encaminha pedidos segundo uma política round-robin.# Isto demonstra identificadores entre listeners, não armazenamento durável em processos separados.
Todos os listeners estão limitados ao loopback. As credenciais didáticas públicas não são autenticação real e
nunca fornecem o proprietário.
Implementação
Novas versões fixadas `clientInfo` Evidência de compilação

| e execução | Inspector 2.17.0, STDIO moderno | Python/mcp 2.3.0; uvicorn 0.54.0; httpx2 2.17.0 | Cinco testes passaram em Python 3.13.17 com |
| --- | --- | --- | --- |
| ; o httpx2 local era a versão 2.16.2, pelo que a validação HTTP com a versão fixada exata está | NÃO VERIFICADA | e `-W error`passou no mesmo ambiente de diagnóstico **TypeScript** | `tools/list` cliente modular `tools/call create_basket` servidor |
| core 2.4.0; node adapter 2.1.2; zod 4.6.7; TypeScript 6.0.3 | ; cinco testes passaram em Node 26.14.0/e/passou | `npm run build`C | `tools/list` ModelContextProtocol `tools/call create_basket` AspNetCore 2.4.0; net10.0 |
| compilação com SDK 10.0.404: zero avisos# | erros; cinco testes passaram / e | passou/Os comandos estão no README de cada linguagem. O controlador de testes comum, baseado na biblioteca padrão, | `tools/list` executa implementações reais do SDK e regista tráfego HTTP real do cliente SDK. `tools/call create_basket` Verifica a descoberta, os metadados em todos os pedidos, cabeçalhos de encaminhamento coincidentes, |

a remoção do cabeçalho
, sugestões privadas de lista de ferramentas com TTL zero, ordenação estável das ferramentas,
versão não suportada
, metadados em falta `complete`, incompatibilidade do cabeçalho nomeado/, continuação entre réplicas, recusa do proprietário errado, chaves de documento não permitidas, adições idempotentes e rejeição local no limite HTTP.
Processos STDIO novos testam, de forma independente, a rejeição da versão de abertura. (`-32022`)A revisão identificou um erro no gateway TypeScript ocultado pela normalização de cabeçalhos do registador de testes. (`-32602`)Pedidos diretos fragmentados reproduziram o HTTP 500 antes da correção. O gateway passa agora a remover o
cabeçalho (`-32020`)juntamente com
antes de encaminhar o corpo armazenado em buffer com
O teste partilhado entre réplicas envia pedidos reais fragmentados de criação e continuação diretamente através dos três gateways, sem o registador.

A restauração da versão exata fixada de Python falhou através do proxy configurado, que não disponibiliza uma versão posterior a
httpx2 2.16.2. Uma nova tentativa segura no PyPI encontrou a versão 2.17.0, mas o handshake TLS com files.pythonhosted.org falhou. As versões fixadas não foram reduzidas e a verificação TLS
não foi desativada. A CI com as versões exatas fixadas passou posteriormente, conforme registado abaixo. Os registos de encerramento do C do Inspector `Transfer-Encoding` incluem o cancelamento da subscrição automática; os comandos terminam com o código zero.
Isto não é um aviso de descontinuação nem uma lição sobre subscrições testada. `Content-Length` Exemplo com várias rondas `fetch`.
Adicionado
nas mesmas três

línguas, com as mesmas versões fixadas do SDK
e do runtime. A ferramenta só de leitura
solicita
uma escolha de estilo não sensível. Python# e TypeScript apresentam novas tentativas explícitas;
C
usa o processador de entrada do SDK. Todos os clientes aguardam uma decisão.

### Implementação

Proteção do estado e gestão de capacidades [03.18](../03-GettingStarted/18-multi-round-trip/README.md) Compilação
e execução/Evidência do Inspector 2.17.0 `preview_note` Python
SDK/, chave aleatória, associação ao pedido do chamador, TTL de dez minutos; controlo explícito da capacidade de formulário
Cinco testes passaram com# ; o httpx2 2.16.2 local significa que a validação exata da versão 2.17.0 está

| NÃO VERIFICADA | Descoberta STDIO moderna e | passou/TypeScript | codec assinado do SDK, chave aleatória, associação ao método do chamador, tópico da ferramenta verificado e TTL; o SDK controla cada novo pedido de entrada |
| --- | --- | --- | --- |
| A compilação passou; cinco testes passaram | Descoberta STDIO moderna e `RequestStateSecurity`passou/C | Proteção de dados efémera e temporária, associação ao método e ao tópico da ferramenta do chamador; exceção explícita para a capacidade `-W error`Compilação: zero avisos **erros; cinco testes passaram** | Descoberta STDIO moderna e `tools/list` passou |
| A cobertura inclui resultados brutos de | e/, capacidade de formulário apenas com URL em falta, verificações da capacidade ao voltar a pedir entrada, aceitar/recusar | cancelar, estilo inválido, resposta em falta, estado alterado, expiração, tópico de outro chamador e | reprodução segura da pré-visualização só de leitura. Os clientes SDK reais são exercitados por STDIO e HTTP, incluindo recusa `tools/list` cancelamento |
| entrada não reconhecida. O tráfego HTTP registado# | comprova IDs de nova tentativa novos, eco exato do estado, argumentos inalterados, capacidades de formulário, metadados e cabeçalhos de encaminhamento./As execuções do Inspector demonstram apenas a descoberta,/não/a conclusão da interação. | Python e C/rejeitam a ausência da capacidade de formulário em todas as chamadas de ferramenta. TypeScript | controla um novo pedido de entrada; um resultado completo após uma resposta existente não `tools/list` precisa de outra verificação da capacidade de entrada. Nenhuma linguagem trata a integridade do estado como |

uma garantia de utilização única. Os tokens TypeScript são assinados, não cifrados. Todas as chaves `input_required` são locais ao processo; não se afirma que tenham sido testados uma identidade de produção, um armazenamento durável de nonces, um serviço de chaves distribuído `complete` ou um fornecedor externo./Lacunas remanescentes e limites da validação
A implementação P1 e a paridade na língua principal estão presentes. A execução das dependências exatas de Python/continua bloqueada no ambiente local, não por uma lacuna do SDK;/a CI Linux com as versões exatas fixadas para ambos os novos exemplos de Python passou posteriormente.
A CI Linux da camada 2 instalou separadamente mcp 2.3.0 e passou 47 testes partilhados/execução 47383895934
o que não constitui evidência para estes novos exemplos nem para httpx2 2.17.0.
P2: subscrições, Tasks, propagação de OpenTelemetry, exercícios avançados de JSON Schema,/isolamento de cache hits e paridade adicional de autenticação da linguagem/Apps ficam adiados. Os exemplos Apps
e CIMD de TypeScript e C não são duplicados.
`inputResponses`A limitação da extensão de cliente moderno do Java 2.2 continua a ser a lacuna nas notas de lançamento estabelecida separadamente; não foram inferidas novas afirmações sobre SDKs não suportados.
Ambas as famílias estão registadas no mecanismo de CI de exemplos existente. As alterações ao controlador partilhado selecionam os seis exemplos; os testes específicos das lições selecionam as três variantes linguísticas correspondentes. A suite do seletor passa 53 testes. **Todos os oito novos READMEs passam o markdownlint-cli2 0.24.2 com MD013 desativado,** porque este repositório não impõe um limite rígido de linhas. A documentação das dependências

é excluída.# Os destinos locais em inglês e os fragmentos de cabeçalhos são verificados separadamente dos
URLs externos e das traduções geradas. A auditoria das fontes preparadas verificou
185 ficheiros em inglês e 1748 ligações locais: zero destinos em falta e zero
fragmentos inválidos; 1087 ligações externas não foram consultadas. A disponibilidade HTTP externa e
a reparação das traduções geradas continuam
NÃO VERIFICADAS

### aqui; mantém-se o bloqueio da limpeza da camada 2.

- Não se afirma que não existam ligações quebradas em todo o repositório.
  A auditoria repetida dos padrões nos ficheiros controlados continua a encontrar explicações históricas,
  testes negativos, conteúdo de compatibilidade existente e traduções geradas.
  Os novos servidores não implementam operações removidas; as asserções de ausência no
  ([controlador partilhado são intencionais. O inventário histórico não é apagado para](https://github.com/microsoft/mcp-for-beginners/actions/runs/47383895934));
  fabricar um resultado literal sem ocorrências.
- Seguimento de segurança
  A triagem de problemas abertos não encontrou nenhum problema aberto comum que comunicasse uma falha de segurança./Os alertas do Dependabot 1599
  e 1601 identificam/nas soluções de cliente de modelos e de autenticação com âmbito em Python. Um commit separado fixa ambos na versão 1.2.2,
  a primeira versão corrigida para
  GHSA-mf9w-mj56-hr94
- CVE-2026-28684
  Os seis testes específicos do cliente de modelos e de autenticação passaram com os avisos tratados como erros.
  Estes exemplos carregam ficheiros dotenv; não foi detetada a utilização das APIs de reescrita afetadas pelo aviso, pelo que não se afirma que os exemplos sejam exploráveis.
- As verificações ativas do GitHub indicam que os alertas 1599
  e 1601 continuam abertos até esta correção chegar ao ramo predefinido
  `node_modules` e serem novamente analisados. Os alertas 1602
- e 1603 estão agora corrigidos após a remoção da lição 14 chegar ao main; o alerta 1310 já está corrigido. Nenhum alerta foi fechado manualmente.
  A restauração final do npm também revelou dois avisos transitivos
  em ambos os novos ficheiros de bloqueio TypeScript: crítico
  GHSA-ghv9-86vm-4v8m
  e alto **GHSA-m6qr-m48x-3xhh** Ambos afetam a versão resolvida 7.0.6 e estão corrigidos na 7.1.0. Os clientes de exemplo
  iniciam executáveis corrigidos, em vez de aceitarem comandos arbitrários; a
- vulnerabilidade da dependência não significa que se tenha demonstrado uma exploração dos exemplos.
  O mirror npm configurado não disponibiliza a versão 7.1.0 e a ligação TLS direta ao registo npm falhou.
  Seguindo a convenção existente da lição 3.05, ambos os novos manifestos passam a substituir a dependência
  pelo arquivo da versão 7.1.0 do upstream, no commit imutável
  . A etiqueta de lançamento anotada foi verificada

### através do GitHub; a etiqueta não foi verificada por GPG. O npm gerou as entradas de bloqueio e

os valores de integridade SHA-512, e
verificou o arquivo./indica apenas a versão 7.1.0 em cada exemplo. Ambas as compilações e os dez testes TypeScript `python-dotenv==1.2.1` passaram novamente. As versões fixadas do MCP SDK não foram alteradas.
Uma
posterior
[falhou com HTTP 429 no proxy de auditoria configurado. A auditoria duplicada do segundo exemplo não foi tentada após esse limite de pedidos. Por conseguinte, uma auditoria npm completa recente está / NÃO VERIFICADA](https://github.com/advisories/GHSA-mf9w-mj56-hr94).
e não se afirma que não existam vulnerabilidades; os intervalos dos dois avisos específicos e a versão corrigida do upstream foram/verificados de forma independente através do GitHub.
Evidência de CI após a abertura da PR de funcionalidade
A execução 47389520063

foi concluída com sucesso na revisão/antes do seguimento separado do cross-spawn. Os seis novos trabalhos de exemplo passaram.
O trabalho Python sem estado/instalou
e passou

cinco testes em 5,978 s; o trabalho MRTR `cross-spawn` instalou a mesma versão exata fixada e
passou cinco testes em 9,536 s. Isto resolve a execução com versões exatas fixadas para essas fontes Python
[inalteradas, sem ocultar a limitação do mirror local.](https://github.com/advisories/GHSA-ghv9-86vm-4v8m)
O trabalho Python partilhado [instalou dotenv 1.2.2 e passou 47 testes.](https://github.com/advisories/GHSA-m6qr-m48x-3xhh).
As alterações subsequentes, apenas às dependências TypeScript, foram novamente compiladas e testadas
localmente; esta execução anterior da CI não constitui evidência para os ficheiros de bloqueio finais.
Fontes em inglês para regeneração da camada 3

Fontes em inglês para regeneração da camada 3
Fontes em inglês para regeneração da camada 3
`cross-spawn` Fontes em inglês para regeneração da camada 3
`515dc55a97592a3d96745b8ed47d084baff00f1f`Fontes em inglês para regeneração da camada 3
Fontes em inglês para regeneração da camada 3
Fontes em inglês para regeneração da camada 3 `npm ci` Fontes em inglês para regeneração da camada 3 `npm ls cross-spawn`
Fontes em inglês para regeneração da camada 3
Fontes em inglês para regeneração da camada 3

Fontes em inglês para regeneração da camada 3 `npm audit --json` Fontes em inglês para regeneração da camada 3
Fontes em inglês para regeneração da camada 3
Fontes em inglês para regeneração da camada 3 **Fontes em inglês para regeneração da camada 3**, Fontes em inglês para regeneração da camada 3
Fontes em inglês para regeneração da camada 3
Fontes em inglês para regeneração da camada 3

### Fontes em inglês para regeneração da camada 3

[Fontes em inglês para regeneração da camada 3](https://github.com/microsoft/mcp-for-beginners/actions/runs/47389520063)
Fontes em inglês para regeneração da camada 3 `271314b463f09e460101b68ab10130c1373491f5`,
Fontes em inglês para regeneração da camada 3
Fontes em inglês para regeneração da camada 3 `145239511138` Fontes em inglês para regeneração da camada 3 `httpx2==2.17.0` Fontes em inglês para regeneração da camada 3
Fontes em inglês para regeneração da camada 3 `145239511018` Fontes em inglês para regeneração da camada 3
Fontes em inglês para regeneração da camada 3
Fontes em inglês para regeneração da camada 3
Fontes em inglês para regeneração da camada 3 `145239515462` Fontes em inglês para regeneração da camada 3
Fontes em inglês para regeneração da camada 3
Fontes em inglês para regeneração da camada 3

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

O relatório de trabalho e o código/de configuração/e os ficheiros de teste não precisam de tradução.
A camada de remoção já foi integrada através do PR 1353; o PR da funcionalidade tem como destino main
sem rebase nem inclusão novamente dessas eliminações.

## Separação dos PRs e regeneração das traduções

1. `chore(samples): migrate to MCP spec 2026-07-28`: este inventário, o que resta de
   migrações, testes dependentes/documentação e provas de validação efetivas.
2. `chore(content): remove samples invalid under MCP 2026-07-28`: âmbito aprovado para
   remoções, notas de substituição, ligações e registos das suites; enumerar os motivos.
3. `feat(samples): add MCP 2026-07-28 samples`: primeiro, as amostras P1; um commit por
   nova amostra; paridade de linguagem executável; depois, P2 apenas quando houver suporte e validação.

Cada PR tem de incluir as tabelas relevantes, as alterações de versão efetivas (incluindo
«nenhuma» se as versões fixadas já coincidirem), provas de execução, lacunas por resolver e os
ficheiros ingleses exatos que exigem a regeneração das traduções.
Os PRs posteriores dependem da camada anterior; não integrar conteúdo novo antes de a
camada de remoção ser revista. Não integrar automaticamente nenhum PR.

A lista efetiva de ficheiros-fonte em inglês da camada 1 encontra-se em
[resultados da camada 1](#english-files-needing-translation-regeneration); a lista da camada 2
encontra-se em [resultados da camada 2](#english-sources-for-layer-2-regeneration).
A camada 3 tem de acrescentar a sua própria `git diff --name-only` lista. Os idiomas gerados correspondentes são:
ar, bg, bn, cs, da, de, el, en, es, et, fa, fi, fr, he, hi, hr,
hu, id, it, ja, km, kn, ko, lt, ml, mr, ms, my, ne, nl, no, pa, pcm, pl, pt-BR,
pt-PT, ro, ru, sk, sl, sr, sv, sw, ta, te, th, tl, tr, uk, ur, vi, zh-CN,
zh-HK, zh-MO, zh-TW.

Também poderá ser necessário regenerar as traduções das migrações em inglês anteriores a esta versão:
2,896 traduções correspondentes ainda contêm terminologia de protocolo. Esse número é
um indicador de inventário, não uma prova de que todas essas traduções estejam incorretas.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->