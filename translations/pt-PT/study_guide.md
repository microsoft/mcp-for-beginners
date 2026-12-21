# Guia de estudo do MCP para principiantes

Siga cinco etapas, desde compreender o MCP até criar, proteger e aplicar
a sua própria integração. Comece pelo [README principal](./README.md), use o
mapa de aulas abaixo para planear o seu estudo e mantenha o
[glossário](./00-Introduction/glossary.md) por perto para consultar termos desconhecidos.

Esta aula tem como referência [a especificação MCP de 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
A especificação e os pontos de entrada do currículo associados foram verificados em
3 de dezembro de 2026. A revisão de referência de uma aula não garante que todos os
serviços ou alojamentos externos a suportem; siga as notas de compatibilidade dessa aula.

## Escolha o seu percurso

- **Novo no MCP:** Comece por [Compreender](#stage-1-understand), e depois conclua
  [Criar](#stage-2-build), [Proteger](#stage-3-secure), e
  [Aplicar](#stage-4-apply) antes de escolher um tema de [Aprofundamento](#stage-5-go-further) .
- **Percurso rápido opcional:** [00](./00-Introduction/README.md) ->
  [01](./01-CoreConcepts/README.md) ->
  [03.01](./03-GettingStarted/01-first-server/README.md) ->
  [03.02](./03-GettingStarted/02-client/README.md) ->
  [03.13](./03-GettingStarted/13-mcp-inspector/README.md) ->
  [02](./02-Security/README.md).
  **Estimativa: 180-345 minutos (cerca de 3-6 horas), sem contar a configuração.** Este percurso
  omite as aulas de Criação; consulte-as novamente na [Etapa 2](#stage-2-build) antes de
  depender de clientes LLM, integrações de anfitrião ou transportes remotos.
- **Já criou um servidor local:** Verifique os marcos de Compreender e Criar,
  e depois comece em Proteger. Escolha uma linguagem, não todas as implementações.
- **A explorar sem acesso à cloud:** Siga Compreender e os exercícios locais de
  servidor/e cliente em Criar. Os exercícios de fornecedores de modelos, fornecedores de identidade e
  implementação têm pré-requisitos próprios; não configure serviços
  apenas para consultar o currículo.

## Antes de começar

A etapa Compreender não exige experiência com MCP nem uma conta na cloud. Para Criar, saiba
editar um ficheiro e executar um comando no terminal numa das linguagens suportadas.
Use [Introdução](./03-GettingStarted/README.md) para preparar o
ambiente de execução, o gestor de pacotes e o editor dessa linguagem. O README de cada exemplo inclui as suas próprias
dependências e comandos.

Um [anfitrião](./00-Introduction/glossary.md#host) gere o acesso a modelos e as permissões;
os seus [clientes](./00-Introduction/glossary.md#client) comunicam com
[servidores](./00-Introduction/glossary.md#server). O modelo pode propor uma
[chamada de ferramenta](./00-Introduction/glossary.md#tool) , mas não é o cliente MCP.
Comece com uma calculadora local antes de ligar dados reais ou ferramentas que possam escrever.

**Os níveis descrevem os conhecimentos iniciais:** Principiante significa não ter experiência prévia com MCP;
intermédio significa saber criar e inspecionar uma ferramenta local; avançado significa
saber também testá-la e explicar os seus limites de autorização.

**Todos os tempos são estimativas de planeamento, não tempos de conclusão medidos.** Reserve
20-40 minutos para a leitura de um conceito ou estudo de caso, 45-90 minutos para uma aula prática comum
e 60-120 minutos para uma integração avançada. As exceções são
indicadas abaixo. Os tempos não incluem a instalação do ambiente de execução, transferências, configuração da cloud
nem resolução de problemas. Os índices de navegação e as soluções em linguagens alternativas
não são aulas adicionais com tempo previsto.

## Percurso de aprendizagem em cinco etapas

| Etapa | Objetivo | Estará preparado para avançar quando conseguir... |
| --- | --- | --- |
| [1. Compreender](#stage-1-understand) | Explicar o protocolo e os seus limites | Distinguir anfitrião, cliente, servidor, ferramenta, recurso e prompt. |
| [2. Criar](#stage-2-build) | Executar e inspecionar um servidor e um cliente locais | Invocar uma ferramenta, inspecionar os seus argumentos e resultado e explicar o transporte. |
| [3. Proteger](#stage-3-secure) | Proteger o acesso antes de partilhar uma integração | Distinguir autenticação de autorização e rejeitar uma operação não autorizada. |
| [4. Aplicar](#stage-4-apply) | Testar e utilizar a integração num cenário real | Demonstrar um teste aprovado, explicar uma falha e justificar os controlos de implementação. |
| [5. Aprofundar](#stage-5-go-further) | Escolher uma especialização ou contribuir | Concluir um ramo à sua escolha e documentar os pressupostos e as limitações. |

Cada aula tem uma **etapa principal** indicada abaixo. Os números das pastas mantêm-se estáveis:
a ordem de aprendizagem não corresponde simplesmente à ordem dos diretórios. Os READMEs de exemplos de apoio e de soluções
pertencem à mesma etapa que a aula principal. As referências e o
glossário podem ser consultados em qualquer etapa.

## Etapa 1: Compreender

**Conhecimentos iniciais:** Sem experiência com MCP. **Nível:** Principiante.
Leia pela ordem indicada; use o glossário como referência, não como algo para memorizar.

| Ordem | Aula | Tempo estimado |
| --- | --- | --- |
| 1 | [00 Introdução](./00-Introduction/README.md) | 20-40 min |
| 2 | [01 Conceitos fundamentais](./01-CoreConcepts/README.md) | 20-40 min |
| 3 | [A especificação de 2026-07-28](./01-CoreConcepts/mcp-2026-07-28.md) | 20-40 min |

**Ponto de verificação:** Descreva como um anfitrião utiliza um cliente para chamar um servidor e dê
um exemplo de cada um: [recurso](./00-Introduction/glossary.md#resource),
[prompt](./00-Introduction/glossary.md#prompt)e ferramenta. Explique por que a
descrição de uma ferramenta não concede permissão para a executar. Continue para Criar.

## Etapa 2: Criar

**Conhecimentos iniciais:** Conclusão do ponto de verificação de Compreender e um ambiente de programação configurado.
**Nível:** Principiante. Comece pela
[configuração do ambiente](./03-GettingStarted/README.md)e depois siga a ordem principal.
O cliente LLM exige a configuração do fornecedor descrita nessa aula;
não coloque credenciais em ficheiros de código-fonte.

| Ordem | Aula | Tempo estimado |
| --- | --- | --- |
| 1 | [03.01 O seu primeiro servidor](./03-GettingStarted/01-first-server/README.md) | 45-90 min |
| 2 | [03.02 Cliente](./03-GettingStarted/02-client/README.md) | 45-90 min |
| 3 | [03.03 Cliente com um LLM](./03-GettingStarted/03-llm-client/README.md) | 45-90 min |
| 4 | [03.04 Integração com VS Code](./03-GettingStarted/04-vscode/README.md) | 45-90 min |
| 5 | [03.05 Transporte stdio](./03-GettingStarted/05-stdio-server/README.md) | 45-90 min |
| 6 | [03.06 Streamable HTTP](./03-GettingStarted/06-http-streaming/README.md) | 45-90 min |
| 7 | [03.13 MCP Inspector](./03-GettingStarted/13-mcp-inspector/README.md) | 30-45 min |
| Opcional | [03.07 Microsoft Foundry Toolkit](./03-GettingStarted/07-aitk/README.md) | 45-90 min |
| Opcional | [03.12 Configurar anfitriões MCP](./03-GettingStarted/12-mcp-hosts/README.md) | 45-90 min |
| Opcional – requer cloud | [03.16 O que é o Foundry Toolbox?](./03-GettingStarted/16-foundry-toolbox/README.md) (Azure, recursos pagos) | 30-45 min |

Para 03.02, os [exemplos completos de cliente](./03-GettingStarted/02-client/complete_examples.md)
são material de apoio opcional, não mais uma etapa principal com tempo previsto.

As aulas opcionais são exercícios alternativos de ferramentas de/anfitrião, não pré-requisitos
para todas as aulas posteriores. Tenha em conta os requisitos de editor e conta indicados.
Se não tiver uma conta de fornecedor de modelos, conclua primeiro o trabalho com o servidor/e cliente
local e os transportes; regresse mais tarde ao exercício de LLM.

Para o Inspector, utilize a versão corrigida 2.18.0 e selecione o protocolo moderno.
Se o seu registo não tiver essa versão, o
[guia do Inspector](./03-GettingStarted/13-mcp-inspector/README.md) inclui uma ligação para uma
alternativa de CLI compilada a partir do código-fonte. Não utilize como substituição a versão afetada 2.17.0.

**Ponto de verificação:** Faça uma chamada à calculadora através do seu cliente, inspecione o resultado
e explique [stdio](./00-Introduction/glossary.md#stdio) em comparação com
[Streamable HTTP](./00-Introduction/glossary.md#streamable-http).
Se for útil, pratique já as verificações locais de [03.08 Testes](./03-GettingStarted/08-testing/README.md)
; a etapa principal desta aula é Aplicar. Mantenha os exemplos sem autenticação localmente,
e avance para Proteger antes de utilizar dados sensíveis ou partilhar um servidor.

## Etapa 3: Proteger

**Conhecimentos iniciais:** Conclusão do ponto de verificação de Criar. **Nível:** Intermédio para o trabalho prático;
a visão geral da segurança é acessível a principiantes. As leituras de apoio têm
os seus próprios níveis indicados abaixo.
Leia a visão geral antes de adicionar credenciais à sua aplicação.

| Ordem | Aula | Tempo estimado |
| --- | --- | --- |
| 1 | [02 Visão geral da segurança](./02-Security/README.md) | 20-40 min |
| 2 | [03.11 Autenticação simples](./03-GettingStarted/11-simple-auth/README.md) | 60-120 min |
| 3 | [05 Autorização OAuth](./05-AdvancedTopics/mcp-oauth2-demo/README.md) | 60-120 min |
| 4 | [05 Microsoft Entra ID](./05-AdvancedTopics/mcp-security-entra/README.md) | 60-120 min |

O exercício de Entra requer a configuração da aplicação/do inquilino descrita no respetivo
README. Se não tiver esse acesso, leia o desenho sem provisionar recursos.
A autenticação básica ou uma demonstração autónoma de
[JWT](./00-Introduction/glossary.md#json-web-token-jwt) não substitui
o fluxo de autorização HTTP do MCP.

Consulte estas leituras de apoio conforme necessário; todas pertencem à etapa Proteger. As listas de verificação empresariais
são referências opcionais, não pré-requisitos para um primeiro servidor local.

| Leitura ou exercício | Nível | Tempo estimado |
| --- | --- | --- |
| [Melhores práticas de segurança](./02-Security/mcp-security-best-practices.md) | Intermédio a avançado | 30 min |
| [Controlos de segurança](./02-Security/mcp-security-controls.md) | Avançado | 40 min |
| [Referência rápida de melhores práticas](./02-Security/mcp-best-practices.md) | Intermédio | 30 min |
| [Conceitos do Azure Content Safety](./02-Security/azure-content-safety.md) | Principiante a intermédio | 20 min |
| [Implementação do Azure Content Safety](./02-Security/azure-content-safety-implementation.md) (referência de conceção) | Intermédio | 20 min |
| [Comparação entre CIMD e DCR legado](./02-Security/samples/cimd-dcr-auth/README.md) | Avançado | 60-120 min |

[CIMD](./00-Introduction/glossary.md#client-id-metadata-document-cimd) descreve os
metadados do cliente; o [DCR](./00-Introduction/glossary.md#dynamic-client-registration-dcr)
é a alternativa de registo obsoleta.

**Ponto de verificação:** Explique a diferença entre [autenticação](./00-Introduction/glossary.md#authentication)
e [autorização](./00-Introduction/glossary.md#authorization), identifique
a que serviço se destina um token de acesso e demonstre a recusa de um pedido
não autorizado no seu exercício local. As aulas de OAuth e Entra estão
aqui, apesar de estarem guardadas no módulo 05. Consulte-as novamente antes da
aula de implementação e de qualquer integração de Aprofundamento que dependa de identidade.

## Etapa 4: Aplicar

**Conhecimentos iniciais:** Conclusão do ponto de verificação de Proteger. **Nível:** Intermédio.
Regresse ao módulo 03 para testes e implementação e, em seguida, aplique essas competências no
módulo 04, reveja a fiabilidade no módulo 08 e escolha um estudo de caso do módulo 09.
A implementação requer os pré-requisitos específicos da plataforma indicados na aula e pode
gerar custos; um plano de implementação não prova que um ambiente esteja pronto.

| Ordem | Aula | Tempo estimado |
| --- | --- | --- |
| 1 | [03.08 Testes](./03-GettingStarted/08-testing/README.md) | 45-90 min |
| 2 | [03.09 Implementação](./03-GettingStarted/09-deployment/README.md) | 60-120 min |
| 3 | [04 Implementação prática](./04-PracticalImplementation/README.md) | 60-120 min |
| 4 | [04 Paginação](./04-PracticalImplementation/pagination/README.md) | 45-90 min |
| Prática opcional | [04 Colocação em cache](./04-PracticalImplementation/caching/README.md) | 30-45 min |
| 5 | [08 Melhores práticas](./08-BestPractices/README.md) | 20-40 min |
| Prática opcional | [08 Sidecars de fiabilidade](./08-BestPractices/reliability-sidecars/README.md) | 60-120 min |
| Prática opcional | [08 Conceção de ferramentas](./08-BestPractices/tool-design/README.md) | 60-90 min |
| 6 | [09 Visão geral dos estudos de caso](./09-CaseStudy/README.md) | 20-40 min |

Escolha um estudo de caso depois da prática principal. Estas opções são alternativas; não é
necessário implementar todos os serviços referidos:

| Estudo de caso | Tempo estimado |
| --- | --- |
| [Agentes de viagens](./09-CaseStudy/travelagentsample.md) | 20-40 min |
| [Azure DevOps e YouTube](./09-CaseStudy/UpdateADOItemsFromYT.md) | 20-40 min |
| [Obtenção de documentação, planos de estudo e integração com editores](./09-CaseStudy/docs-mcp/README.md) | 45-90 min |
| [Azure API Management](./09-CaseStudy/apimsample.md) | 20–40 min |
| [Registo MCP do GitHub](./09-CaseStudy/README.md#7-github-mcp-registry--accelerating-agentic-integration) | 20–40 min |
| [Publicação nas redes sociais](./09-CaseStudy/publora-social-publishing.md) | 20–40 min |

**Ponto de verificação:** Execute as verificações para o exemplo escolhido, explique uma
falha prevista e identifique os requisitos de serviços externos e permissões.
Antes de o partilhar, volte a Segurança e repita os testes após alterações
à configuração. Continue para um ramo de aprofundamento; não precisa de concluir todos os ramos.

## Etapa 5: Aprofundamento

**Entrada:** Aplique o ponto de verificação e os pré-requisitos do ramo abaixo.
Escolha tópicos que apoiem o seu objetivo, em vez de ler todas as lições avançadas
pela ordem do diretório. O [índice de tópicos avançados](./05-AdvancedTopics/README.md)
e o [índice de exemplos](./05-AdvancedTopics/samples/README.md) associam as leituras às
respetivas implementações. OAuth e Entra continuam atribuídos à secção Segurança.

### Amplie a sua implementação

**Nível:** Avançado. Use o seu servidor local testado como ponto de partida.
Os tópicos que dependem de fornecedores requerem as credenciais e os recursos indicados em cada
lição; a geração direta por fornecedores não é a funcionalidade MCP Sampling obsoleta.
Para o exercício de geração direta, escolha uma implementação suportada compatível
com a API Responses e as definições de esforço de raciocínio. Verifique os
pré-requisitos e os custos da lição; os testes locais não requerem uma conta na cloud.

| Lição | Pré-requisito adicional ou foco | Tempo estimado |
| --- | --- | --- |
| [03.10 Utilização avançada do servidor](./03-GettingStarted/10-advanced/README.md) | Ferramentas, recursos e prompts | 60–120 min |
| [03.14 Perguntar a um utilizador ou a um modelo (movido)](./03-GettingStarted/14-sampling/README.md) | Mantido para marcadores antigos; aponta para 3.18 (perguntar a um utilizador) e 5.6 ou 3.3 (perguntar a um modelo) | 5 min |
| [03.15 Aplicações MCP](./03-GettingStarted/15-mcp-apps/README.md) | Anfitrião compatível com suporte para Aplicações | 60–120 min |
| [03.16 O que é o Foundry Toolbox?](./03-GettingStarted/16-foundry-toolbox/README.md) (opcional – requer cloud) | Subscrição do Azure e um projeto Foundry com um toolbox (recursos pagos) | 30–45 min |
| [03.17 Pedidos sem estado e identificadores explícitos](./03-GettingStarted/17-stateless-core/README.md) | Primeiras lições de servidor/e cliente; Python, TypeScript ou C# (As versões para Java e Rust abrangem apenas a troca principal); sem dependência da cloud | 45–60 min |
| [03.18 Entrada do utilizador em várias interações](./03-GettingStarted/18-multi-round-trip/README.md) | Pedidos sem estado; Python, TypeScript ou C#; entrada local não sensível; modo URL em Python, com um cliente de paridade para o modo URL em Java | 45–60 min |
| [03.19 Subscrições e eventos de alteração](./03-GettingStarted/19-subscriptions/README.md) | Pedidos sem estado e laboratório de colocação em cache; apenas Python; sem dependência da cloud | 30–45 min |
| [03.20 Migrar um par de novembro e provar qual o protocolo executado](./03-GettingStarted/20-migrate-legacy-peer/README.md) | Pedidos sem estado; laboratório de Python, com cartões de migração para Python, TypeScript, C#, Java e Rust; sem dependência da cloud | 60–75 min |
| [05 Integração com o Azure](./05-AdvancedTopics/mcp-integration/README.md) | Configuração do Azure para trabalho em tempo real | 60–120 min |
| [05 Multimodalidade](./05-AdvancedTopics/mcp-multi-modality/README.md) | Suporte do fornecedor de/modelos para os suportes selecionados | 60–120 min |
| [05 Apêndice sobre conceção de implementações OAuth](./05-AdvancedTopics/mcp-oauth2-demo/apimoauth.md) (opcional) | [Lição local sobre OAuth](./05-AdvancedTopics/mcp-oauth2-demo/README.md) e [estudos de caso](./09-CaseStudy/README.md) | 60–120 min |
| [05 Contexto explícito](./05-AdvancedTopics/mcp-root-contexts/README.md) | URIs de recursos e autorização | 60–120 min |
| [05 Encaminhamento](./05-AdvancedTopics/mcp-routing/README.md) | Gestão de pedidos e esquemas de ferramentas | 60–120 min |
| [05 Chamar um modelo diretamente](./05-AdvancedTopics/mcp-sampling/README.md) | Configuração explícita do fornecedor do modelo, limites de custos e consentimento | 60–120 min |
| [05 Dimensionamento](./05-AdvancedTopics/mcp-scaling/README.md) | Aplicar lições de fiabilidade e implementação | 60–120 min |
| [05 Reforço da segurança](./05-AdvancedTopics/mcp-security/README.md) | Reveja primeiro a secção Segurança | 60–120 min |
| [05 Exemplo de ferramenta de pesquisa na Web](./05-AdvancedTopics/web-search-mcp/README.md) | Credenciais SerpAPI para pesquisa em tempo real | 60–120 min |
| [05 Transmissão em fluxo em tempo real](./05-AdvancedTopics/mcp-realtimestreaming/README.md) | HTTP transmitível e cancelamento | 60–120 min |
| [05 Pesquisa em tempo real](./05-AdvancedTopics/mcp-realtimesearch/README.md) | Fluxo de trabalho de pesquisa e gestão de resultados | 60–120 min |
| [05 Integração com agentes Foundry](./05-AdvancedTopics/mcp-foundry-agent-integration/README.md) | Configuração do Foundry para integração em tempo real | 60–120 min |
| [05 Engenharia de contexto](./05-AdvancedTopics/mcp-contextengineering/README.md) | Contexto explícito e resultados das ferramentas | 60–120 min |
| [05 Transportes personalizados](./05-AdvancedTopics/mcp-transport/README.md) | Transportes padrão e JSON-RPC | 60–120 min |
| [05 Funcionalidades do protocolo](./05-AdvancedTopics/mcp-protocol-features/README.md) | Descoberta, metadados e erros | 60–120 min |
| [05 Raciocínio multiagente adversarial](./05-AdvancedTopics/mcp-adversarial-agents/README.md) | Orquestração de agentes e acesso limitado às ferramentas | 60–120 min |
| [05.18 Agente alojado com Foundry Toolbox](./05-AdvancedTopics/mcp-foundry-toolbox/README.md) (opcional – requer cloud) | Lição 03.16; subscrição do Azure, projeto Foundry com um toolbox e modelo implementado (recursos pagos); apenas Python ou .NET | 60–90 min |
| [05.19 Extensões beta: Skills, Server Cards e Events](./05-AdvancedTopics/mcp-beta-extensions/README.md) (opcional) | Funcionalidades do protocolo; apenas Python; cenário de teste local de Events no modo de consulta | 45–60 min |
| [05.20 Extensão Tasks: devolver uma tarefa, não uma promessa](./05-AdvancedTopics/mcp-tasks/README.md) | Funcionalidades do protocolo; Python ou C#; arquivo de tarefas local | 60–75 min |
| [05.21 Política de gateway: autorizar o pedido que um gateway realmente encaminha](./05-AdvancedTopics/mcp-gateway-policy/README.md) | Pedidos sem estado e noções básicas de OAuth; Python ou TypeScript; emissor local; a política opcional do APIM não é aplicada | 75–90 min |
| [05.22 Autenticação empresarial: quem emitiu este token e para quem?](./05-AdvancedTopics/mcp-enterprise-auth/README.md) | Noções básicas de OAuth e a [lição sobre segurança](./02-Security/README.md); Python ou TypeScript; apenas emissores locais, sem inquilino Entra ou Okta | 60–90 min |

### Aprender com a comunidade

**Nível:** Intermédio. Traga uma pergunta concreta ou uma pequena alteração para discutir.
Leia 06 e, em seguida, 07; use o guia de servidores como referência, não como aprovação
de todas as integrações listadas.

| Lição | Tempo estimado |
| --- | --- |
| [06 Contribuições da comunidade](./06-CommunityContributions/README.md) | 20–40 min |
| [06 Descobrir não é o mesmo que confiar](./06-CommunityContributions/discover-vs-trust/README.md) | 45–60 min |
| [07 Lições da adoção inicial](./07-LessonsfromEarlyAdoption/README.md) | 20–40 min |
| [07 Guia de servidores MCP da Microsoft](./07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md) | 20–40 min |

### Criar um fluxo de trabalho completo

**Nível:** Intermédio. Siga os
[pré-requisitos do módulo 10](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md)
para Python, Git, o editor e os exercícios com o navegador/e modelos selecionados.
Conclua estes laboratórios por ordem:

| Laboratório | Tempo estimado |
| --- | --- |
| [10.1 Explorar modelos e agentes](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab1/README.md) | 45–90 min |
| [10.2 Ligar um agente de navegador](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/README.md) | 45–90 min |
| [10.3 Criar um servidor meteorológico](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md) | 45–90 min |
| [10.4 Automatizar um fluxo de trabalho de desenvolvimento](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/README.md) | 45–90 min |

### Adicionar recuperação de dados de bases de dados

**Nível:** Avançado. Use a
[visão geral do laboratório de bases de dados e RAG](./11-MCPServerHandsOnLabs/README.md)
para escolher exercícios offline ou trabalho configurado com PostgreSQL no/Azure.
Aprenda [RAG](./00-Introduction/glossary.md#retrieval-augmented-generation-rag)
e [embeddings](./00-Introduction/glossary.md#embedding) como conceitos de aplicações,
não como primitivas MCP adicionais. Siga os laboratórios por ordem; em conjunto, constroem uma aplicação.

| Laboratório | Tempo estimado |
| --- | --- |
| [11.00 Introdução](./11-MCPServerHandsOnLabs/00-Introduction/README.md) | 45–90 min |
| [11.01 Arquitetura](./11-MCPServerHandsOnLabs/01-Architecture/README.md) | 45–90 min |
| [11.02 Segurança](./11-MCPServerHandsOnLabs/02-Security/README.md) | 45–90 min |
| [11.03 Configuração](./11-MCPServerHandsOnLabs/03-Setup/README.md) | 45–90 min |
| [11.04 Base de dados](./11-MCPServerHandsOnLabs/04-Database/README.md) | 45–90 min |
| [11.05 Servidor MCP](./11-MCPServerHandsOnLabs/05-MCP-Server/README.md) | 45–90 min |
| [11.06 Ferramentas](./11-MCPServerHandsOnLabs/06-Tools/README.md) | 45–90 min |
| [11.07 Pesquisa semântica](./11-MCPServerHandsOnLabs/07-Semantic-Search/README.md) | 45–90 min |
| [11.08 Testes](./11-MCPServerHandsOnLabs/08-Testing/README.md) | 45–90 min |
| [11.09 VS Code](./11-MCPServerHandsOnLabs/09-VS-Code/README.md) | 45–90 min |
| [11.10 Implementação](./11-MCPServerHandsOnLabs/10-Deployment/README.md) | 45–90 min |
| [11.10 Opcional: duas réplicas reais](./11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | 45–60 min |
| [11.11 Monitorização](./11-MCPServerHandsOnLabs/11-Monitoring/README.md) | 45–90 min |
| [11.12 Melhores práticas](./11-MCPServerHandsOnLabs/12-Best-Practices/README.md) | 45–90 min |

### Explorar outro anfitrião

**Nível:** Intermédio. Use a
[visão geral das ferramentas](./12-tooling/README.md) e verifique a revisão do protocolo e o modelo de permissões suportados pelo anfitrião
antes de ligar um servidor.

| Lição | Tempo estimado |
| --- | --- |
| [12.01 MCP na aplicação GitHub Copilot](./12-tooling/01-copilot-app/README.md) | 45–90 min |

**Ponto de verificação:** Explique o que o ramo selecionado acrescenta, reproduza o exercício
local, quando disponível, e distinga os cenários de teste locais do comportamento
em tempo real do fornecedor. Regresse a Testes e Segurança sempre que alterar transportes,
credenciais, acesso a dados ou efeitos secundários.

## Continue a aprender

Use o [glossário](./00-Introduction/glossary.md) para consultar definições, a
[documentação oficial do MCP](https://modelcontextprotocol.io/) para obter orientações sobre o protocolo, e a
organização MCP no GitHub [para acompanhar o desenvolvimento dos SDK e da especificação.](https://github.com/modelcontextprotocol)
Para contribuir com uma pequena melhoria, siga as

Contribuições da comunidade
[da comunidade.](./06-CommunityContributions/README.md).
O currículo inclui exemplos específicos de cada linguagem, ilustrações do código-fonte e
traduções geradas automaticamente; use a lição em inglês e o respetivo ficheiro README
de exemplo como ponto de partida para uma alteração ao código-fonte.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->