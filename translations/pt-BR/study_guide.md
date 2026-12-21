# Guia de estudos de MCP para iniciantes

Siga cinco etapas, desde entender o MCP até criar, proteger e aplicar
sua própria integração. Comece pelo [README principal](./README.md), use o
mapa
[glossário](./00-Introduction/glossary.md) das lições abaixo para planejar seus estudos e mantenha o por perto para consultar termos desconhecidos.

Esta lição tem como alvo a [especificação do MCP de 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
A especificação e os pontos de entrada do currículo vinculados foram verificados em
3 de dezembro de 2026. A revisão-alvo de uma lição não garante que todos os
hosts ou serviços externos sejam compatíveis com ela; siga as observações de compatibilidade da lição.

## Escolha seu caminho

- **Novo no MCP:** Comece por [Entender](#stage-1-understand), depois conclua
  [Criar](#stage-2-build), [Proteger](#stage-3-secure)e
  [Aplicar](#stage-4-apply) antes de escolher um tópico de [Aprofundamento](#stage-5-go-further) .
- **Atalho opcional:** [00](./00-Introduction/README.md) ->
  [01](./01-CoreConcepts/README.md) ->
  [03.01](./03-GettingStarted/01-first-server/README.md) ->
  [03.02](./03-GettingStarted/02-client/README.md) ->
  [03.13](./03-GettingStarted/13-mcp-inspector/README.md) ->
  [02](./02-Security/README.md).
  **Estimativa: 180–345 minutos (cerca de 3–6 horas), sem contar a configuração.** Este caminho
  pula as lições de Criar; retome-as na [Etapa 2](#stage-2-build) antes de
  depender de clientes LLM, integrações com hosts ou transportes remotos.
- **Já criou um servidor local:** Confira os marcos de Entender e Criar,
  depois comece por Proteger. Escolha uma linguagem, não todas as implementações.
- **Explorando sem acesso à nuvem:** Siga Entender e os exercícios de
  servidor/e cliente locais em Criar. Os exercícios de provedor de modelos, provedor de identidade e
  implantação têm pré-requisitos separados; não provisione serviços
  só para ler o currículo.

## Antes de começar

Entender não exige experiência com MCP nem uma conta na nuvem. Para Criar, saiba
editar um arquivo e executar um comando no terminal em uma linguagem compatível.
Use [Introdução](./03-GettingStarted/README.md) para preparar o
ambiente de execução, o gerenciador de pacotes e o editor dessa linguagem. O README de cada exemplo fornece suas próprias
dependências e comandos.

Um [host](./00-Introduction/glossary.md#host) gerencia o acesso ao modelo e as permissões;
seus [clientes](./00-Introduction/glossary.md#client) se comunicam com
[servidores](./00-Introduction/glossary.md#server). O modelo pode propor uma chamada de
[ferramenta](./00-Introduction/glossary.md#tool) , mas não é o cliente MCP.
Comece com uma calculadora local antes de conectar dados reais ou ferramentas capazes de gravar.

**Os níveis descrevem as habilidades de entrada:** Iniciante significa não ter trabalhado antes com MCP;
intermediário significa que você consegue criar e inspecionar uma ferramenta local; avançado significa que também consegue testá-la e explicar seus limites de autorização.
e explicar seus limites de autorização.

**Todas as durações são estimativas para planejamento, não tempos de conclusão medidos.** Reserve
20–40 minutos para ler um conceito ou estudo de caso, 45–90 minutos para uma lição prática comum e
60–120 minutos para uma integração avançada. As exceções estão
indicadas abaixo. As durações não incluem a instalação do ambiente de execução, downloads, provisionamento na nuvem
nem solução de problemas. Índices de navegação e soluções em linguagens
alternativas não são lições extras cronometradas.

## Trilha de aprendizagem em cinco etapas

| Etapa | Objetivo | Você estará pronto para avançar quando conseguir... |
| --- | --- | --- |
| [1. Entender](#stage-1-understand) | Explicar o protocolo e seus limites | Diferenciar host, cliente, servidor, ferramenta, recurso e prompt. |
| [2. Criar](#stage-2-build) | Executar e inspecionar um servidor e cliente locais | Invocar uma ferramenta, inspecionar seus argumentos e resultado e explicar o transporte. |
| [3. Proteger](#stage-3-secure) | Proteger o acesso antes de compartilhar uma integração | Diferenciar autenticação de autorização e rejeitar uma operação não autorizada. |
| [4. Aplicar](#stage-4-apply) | Testar e usar a integração em um cenário real | Demonstrar um teste aprovado, explicar uma falha e justificar os controles de implantação. |
| [5. Aprofundar](#stage-5-go-further) | Escolher uma especialização ou contribuir | Concluir uma ramificação selecionada e documentar suas premissas e limitações. |

Cada lição tem uma **etapa principal** abaixo. Os números das pastas permanecem estáveis:
a ordem de aprendizagem não corresponde simplesmente à ordem dos diretórios. Os READMEs de apoio dos exemplos e das soluções
pertencem à mesma etapa da lição correspondente. As referências e o
glossário podem ser consultados novamente em qualquer etapa.

## Etapa 1: Entender

**Pré-requisito:** Nenhuma experiência com MCP. **Nível:** Iniciante.
Leia nesta ordem; use o glossário como referência, em vez de tentar memorizar tudo.

| Ordem | Lição | Duração estimada |
| --- | --- | --- |
| 1 | [00 Introdução](./00-Introduction/README.md) | 20–40 min |
| 2 | [01 Conceitos básicos](./01-CoreConcepts/README.md) | 20–40 min |
| 3 | [A especificação de 2026-07-28](./01-CoreConcepts/mcp-2026-07-28.md) | 20–40 min |

**Ponto de verificação:** Descreva como um host usa um cliente para chamar um servidor e dê
um exemplo de cada: [recurso](./00-Introduction/glossary.md#resource),
[prompt](./00-Introduction/glossary.md#prompt)e ferramenta. Explique por que uma
descrição de ferramenta não concede permissão para executá-la. Continue para Criar.

## Etapa 2: Criar

**Pré-requisito:** Ponto de verificação de Entender e um ambiente de programação configurado.
**Nível:** Iniciante. Comece pela
[configuração do ambiente](./03-GettingStarted/README.md), depois siga a ordem principal.
O cliente LLM requer a configuração do provedor descrita nessa lição;
não coloque credenciais em arquivos de código-fonte.

| Ordem | Lição | Duração estimada |
| --- | --- | --- |
| 1 | [03.01 Seu primeiro servidor](./03-GettingStarted/01-first-server/README.md) | 45–90 min |
| 2 | [03.02 Cliente](./03-GettingStarted/02-client/README.md) | 45–90 min |
| 3 | [03.03 Cliente com um LLM](./03-GettingStarted/03-llm-client/README.md) | 45–90 min |
| 4 | [03.04 Integração com o VS Code](./03-GettingStarted/04-vscode/README.md) | 45–90 min |
| 5 | [03.05 Transporte stdio](./03-GettingStarted/05-stdio-server/README.md) | 45–90 min |
| 6 | [03.06 HTTP transmissível](./03-GettingStarted/06-http-streaming/README.md) | 45–90 min |
| 7 | [03.13 MCP Inspector](./03-GettingStarted/13-mcp-inspector/README.md) | 30–45 min |
| Opcional | [03.07 Microsoft Foundry Toolkit](./03-GettingStarted/07-aitk/README.md) | 45–90 min |
| Opcional | [03.12 Configurar hosts MCP](./03-GettingStarted/12-mcp-hosts/README.md) | 45–90 min |
| Opcional – requer nuvem | [03.16 O que é o Foundry Toolbox?](./03-GettingStarted/16-foundry-toolbox/README.md) (Azure, recursos pagos) | 30–45 min |

Para 03.02, os [exemplos completos de cliente](./03-GettingStarted/02-client/complete_examples.md)
são material de apoio opcional, não outra etapa principal cronometrada.

As lições opcionais são exercícios alternativos de ferramentas para hosts,/não pré-requisitos
para todas as lições posteriores. Consulte os requisitos de editor e conta indicados nelas.
Se você não tiver uma conta de provedor de modelos, conclua primeiro o servidor/e cliente
locais e o trabalho com transportes; depois retome o exercício de LLM.

Para o Inspector, use a versão corrigida 2.18.0 e selecione o protocolo moderno.
Se o seu registro não tiver essa versão, o
[guia do Inspector](./03-GettingStarted/13-mcp-inspector/README.md) aponta para uma
alternativa de CLI compilada a partir do código-fonte. Não substitua pela versão afetada 2.17.0.

**Ponto de verificação:** Faça uma chamada à calculadora pelo cliente, inspecione o resultado
e explique [stdio](./00-Introduction/glossary.md#stdio) em comparação com
[Streamable HTTP](./00-Introduction/glossary.md#streamable-http).
Se for útil, pratique agora as verificações locais de [03.08 Testes](./03-GettingStarted/08-testing/README.md)
, cuja etapa principal é Aplicar. Mantenha os exemplos sem autenticação em ambiente local;
depois continue para Proteger antes de usar dados confidenciais ou compartilhar um servidor.

## Etapa 3: Proteger

**Pré-requisito:** Ponto de verificação de Criar. **Nível:** Intermediário para as atividades práticas;
a visão geral de segurança é acessível para iniciantes. As leituras de apoio têm
seus próprios níveis indicados abaixo.
Leia a visão geral antes de adicionar credenciais à sua aplicação.

| Ordem | Lição | Duração estimada |
| --- | --- | --- |
| 1 | [02 Visão geral de segurança](./02-Security/README.md) | 20–40 min |
| 2 | [03.11 Autenticação simples](./03-GettingStarted/11-simple-auth/README.md) | 60–120 min |
| 3 | [05 Autorização OAuth](./05-AdvancedTopics/mcp-oauth2-demo/README.md) | 60–120 min |
| 4 | [05 Microsoft Entra ID](./05-AdvancedTopics/mcp-security-entra/README.md) | 60–120 min |

O exercício do Entra requer a configuração do aplicativo/no locatário descrita no
README. Se você não tiver esse acesso, leia sobre o design sem provisionar os recursos.
A autenticação básica ou uma demonstração independente de
[JWT](./00-Introduction/glossary.md#json-web-token-jwt) não substitui
o fluxo de autorização HTTP do MCP.

Consulte estas leituras de apoio conforme necessário; todas pertencem à etapa Proteger. As listas de verificação empresariais
são referências opcionais, não pré-requisitos para um primeiro servidor local.

| Leitura ou exercício | Nível | Duração estimada |
| --- | --- | --- |
| [Práticas recomendadas de segurança](./02-Security/mcp-security-best-practices.md) | Intermediário a avançado | 30 min |
| [Controles de segurança](./02-Security/mcp-security-controls.md) | Avançado | 40 min |
| [Referência rápida de práticas recomendadas](./02-Security/mcp-best-practices.md) | Intermediário | 30 min |
| [Conceitos do Azure Content Safety](./02-Security/azure-content-safety.md) | Iniciante a intermediário | 20 min |
| [Implementação do Azure Content Safety](./02-Security/azure-content-safety-implementation.md) (referência de design) | Intermediário | 20 min |
| [Comparação entre CIMD e DCR legado](./02-Security/samples/cimd-dcr-auth/README.md) | Avançado | 60–120 min |

[CIMD](./00-Introduction/glossary.md#client-id-metadata-document-cimd) descreve
os metadados do cliente; [DCR](./00-Introduction/glossary.md#dynamic-client-registration-dcr)
é a alternativa de registro obsoleta.

**Ponto de verificação:** Explique a diferença entre [autenticação](./00-Introduction/glossary.md#authentication)
e [autorização](./00-Introduction/glossary.md#authorization), identifique
para qual serviço um token de acesso se destina e demonstre a rejeição de uma solicitação
não autorizada no exercício local. As lições de OAuth e Entra ficam
nesta etapa, embora estejam armazenadas no módulo 05. Revise-as antes da lição de
implantação e de qualquer integração de Aprofundamento que dependa de identidade.

## Etapa 4: Aplicar

**Pré-requisito:** Ponto de verificação de Proteger. **Nível:** Intermediário.
Volte ao módulo 03 para testes e implantação; depois aplique essas habilidades no
módulo 04, revise a confiabilidade no módulo 08 e escolha um estudo de caso do módulo 09.
A implantação requer os pré-requisitos específicos da plataforma indicados na lição e pode
gerar cobranças; um plano de implantação não comprova que um ambiente está pronto.

| Ordem | Lição | Duração estimada |
| --- | --- | --- |
| 1 | [03.08 Testes](./03-GettingStarted/08-testing/README.md) | 45–90 min |
| 2 | [03.09 Implantação](./03-GettingStarted/09-deployment/README.md) | 60–120 min |
| 3 | [04 Implementação prática](./04-PracticalImplementation/README.md) | 60–120 min |
| 4 | [04 Paginação](./04-PracticalImplementation/pagination/README.md) | 45–90 min |
| Prática opcional | [04 Armazenamento em cache](./04-PracticalImplementation/caching/README.md) | 30–45 min |
| 5 | [08 Práticas recomendadas](./08-BestPractices/README.md) | 20–40 min |
| Prática opcional | [08 Sidecars de confiabilidade](./08-BestPractices/reliability-sidecars/README.md) | 60–120 min |
| Prática opcional | [08 Design de ferramentas](./08-BestPractices/tool-design/README.md) | 60–90 min |
| 6 | [09 Visão geral dos estudos de caso](./09-CaseStudy/README.md) | 20–40 min |

Escolha um estudo de caso depois da prática principal. Eles são alternativas, não uma
exigência de implantação de todos os serviços mencionados:

| Estudo de caso | Duração estimada |
| --- | --- |
| [Agentes de viagem](./09-CaseStudy/travelagentsample.md) | 20–40 min |
| [Azure DevOps e YouTube](./09-CaseStudy/UpdateADOItemsFromYT.md) | 20–40 min |
| [Recuperação de documentação, planos de estudo e integração com editores](./09-CaseStudy/docs-mcp/README.md) | 45–90 min |
| [Azure API Management](./09-CaseStudy/apimsample.md) | 20–40 min |
| [GitHub MCP Registry](./09-CaseStudy/README.md#7-github-mcp-registry--accelerating-agentic-integration) | 20–40 min |
| [Publicação em redes sociais](./09-CaseStudy/publora-social-publishing.md) | 20–40 min |

**Ponto de verificação:** Execute as verificações do exemplo escolhido, explique uma falha esperada
e identifique os requisitos de serviço externo e de permissões.
Antes de compartilhar, volte a Secure e repita os testes após alterações
de configuração. Continue para uma ramificação de aprofundamento; não é necessário concluir todas.

## Etapa 5: aprofunde-se

**Pré-requisito:** Aplique o ponto de verificação, além dos pré-requisitos da ramificação abaixo.
Escolha tópicos que apoiem seu objetivo, em vez de ler todas as lições avançadas
na ordem do diretório. O [índice de tópicos avançados](./05-AdvancedTopics/README.md)
e o [índice de exemplos](./05-AdvancedTopics/samples/README.md) conectam as leituras às
respectivas implementações. OAuth e Entra continuam atribuídos a Secure.

### Amplie sua implementação

**Nível:** Avançado. Use seu servidor local testado como ponto de partida.
Os tópicos que dependem de provedores exigem as credenciais e os recursos indicados em cada
lição; a geração direta pelo provedor não é o recurso obsoleto MCP Sampling.
Para o exercício de geração direta, escolha uma implantação compatível
com a API Responses e as configurações de esforço de raciocínio. Verifique os
pré-requisitos e os custos da lição; os testes locais não exigem uma conta na nuvem.

| Lição | Pré-requisito adicional ou foco | Tempo estimado |
| --- | --- | --- |
| [03.10 Uso avançado do servidor](./03-GettingStarted/10-advanced/README.md) | Ferramentas, recursos e prompts | 60–120 min |
| [03.14 Pergunte a um usuário ou modelo (movido)](./03-GettingStarted/14-sampling/README.md) | Mantido para favoritos antigos; direciona para 3.18 (perguntar a um usuário) e 5.6 ou 3.3 (perguntar a um modelo) | 5 min |
| [03.15 MCP Apps](./03-GettingStarted/15-mcp-apps/README.md) | Host compatível com suporte a Apps | 60–120 min |
| [03.16 O que é o Foundry Toolbox?](./03-GettingStarted/16-foundry-toolbox/README.md) (opcional – requer nuvem) | Assinatura do Azure e um projeto do Foundry com um toolbox (recursos pagos) | 30–45 min |
| [03.17 Solicitações sem estado e identificadores explícitos](./03-GettingStarted/17-stateless-core/README.md) | Primeiras lições de servidor/e cliente; Python, TypeScript ou C# (As versões de Java e Rust abrangem apenas a troca principal); sem dependência de nuvem | 45–60 min |
| [03.18 Entrada do usuário em várias etapas](./03-GettingStarted/18-multi-round-trip/README.md) | Solicitações sem estado; Python, TypeScript ou C#; entrada local não confidencial; modo URL em Python, com cliente de paridade do modo URL em Java | 45–60 min |
| [03.19 Assinaturas e eventos de alteração](./03-GettingStarted/19-subscriptions/README.md) | Solicitações sem estado e laboratório de cache; somente Python; sem dependência de nuvem | 30–45 min |
| [03.20 Migre um par de novembro e comprove qual protocolo foi executado](./03-GettingStarted/20-migrate-legacy-peer/README.md) | Solicitações sem estado; laboratório de Python, com cartões de migração para Python, TypeScript, C#, Java e Rust; sem dependência de nuvem | 60–75 min |
| [05 Integração com Azure](./05-AdvancedTopics/mcp-integration/README.md) | Configuração do Azure para uso real | 60–120 min |
| [05 Multimodalidade](./05-AdvancedTopics/mcp-multi-modality/README.md) | Suporte do provedor de/modelos para a mídia selecionada | 60–120 min |
| [05 Apêndice de design de implantação OAuth](./05-AdvancedTopics/mcp-oauth2-demo/apimoauth.md) (opcional) | [Lição local sobre OAuth](./05-AdvancedTopics/mcp-oauth2-demo/README.md) e [estudos de caso](./09-CaseStudy/README.md) | 60–120 min |
| [05 Contexto explícito](./05-AdvancedTopics/mcp-root-contexts/README.md) | URIs de recursos e autorização | 60–120 min |
| [05 Roteamento](./05-AdvancedTopics/mcp-routing/README.md) | Tratamento de solicitações e esquemas de ferramentas | 60–120 min |
| [05 Chamar um modelo diretamente](./05-AdvancedTopics/mcp-sampling/README.md) | Configuração explícita do provedor de modelos, limites de custo e consentimento | 60–120 min |
| [05 Dimensionamento](./05-AdvancedTopics/mcp-scaling/README.md) | Aplique as lições de confiabilidade e implantação | 60–120 min |
| [05 Fortalecimento da segurança](./05-AdvancedTopics/mcp-security/README.md) | Revise Secure primeiro | 60–120 min |
| [05 Exemplo de ferramenta de pesquisa na Web](./05-AdvancedTopics/web-search-mcp/README.md) | Credenciais do SerpAPI para pesquisa ao vivo | 60–120 min |
| [05 Streaming em tempo real](./05-AdvancedTopics/mcp-realtimestreaming/README.md) | HTTP transmitível e cancelamento | 60–120 min |
| [05 Pesquisa em tempo real](./05-AdvancedTopics/mcp-realtimesearch/README.md) | Fluxo de trabalho de pesquisa e tratamento de resultados | 60–120 min |
| [05 Integração com agente do Foundry](./05-AdvancedTopics/mcp-foundry-agent-integration/README.md) | Configuração do Foundry para integração ao vivo | 60–120 min |
| [05 Engenharia de contexto](./05-AdvancedTopics/mcp-contextengineering/README.md) | Contexto explícito e resultados de ferramentas | 60–120 min |
| [05 Transportes personalizados](./05-AdvancedTopics/mcp-transport/README.md) | Transportes padrão e JSON-RPC | 60–120 min |
| [05 Recursos do protocolo](./05-AdvancedTopics/mcp-protocol-features/README.md) | Descoberta, metadados e erros | 60–120 min |
| [05 Raciocínio multiagente adversarial](./05-AdvancedTopics/mcp-adversarial-agents/README.md) | Orquestração de agentes e acesso limitado a ferramentas | 60–120 min |
| [05.18 Agente hospedado com Foundry Toolbox](./05-AdvancedTopics/mcp-foundry-toolbox/README.md) (opcional – requer nuvem) | Lição 03.16; assinatura do Azure, projeto do Foundry com um toolbox e modelo implantado (recursos pagos); somente Python ou .NET | 60–90 min |
| [05.19 Extensões beta: Skills, Server Cards e Events](./05-AdvancedTopics/mcp-beta-extensions/README.md) (eletiva) | Recursos do protocolo; somente Python; fixture local de Events em modo de sondagem | 45–60 min |
| [05.20 Extensão Tasks: retorne uma tarefa, não uma promessa](./05-AdvancedTopics/mcp-tasks/README.md) | Recursos do protocolo; Python ou C#; armazenamento local de tarefas | 60–75 min |
| [05.21 Política de gateway: autorize a solicitação que o gateway realmente encaminha](./05-AdvancedTopics/mcp-gateway-policy/README.md) | Solicitações sem estado e fundamentos de OAuth; Python ou TypeScript; emissor local; a política opcional do APIM não é aplicada | 75–90 min |
| [05.22 Autenticação empresarial: quem emitiu este token e para quem?](./05-AdvancedTopics/mcp-enterprise-auth/README.md) | Fundamentos de OAuth e a [lição de segurança](./02-Security/README.md); Python ou TypeScript; somente emissores locais, sem locatário do Entra ou Okta | 60–90 min |

### Aprenda com a comunidade

**Nível:** Intermediário. Traga uma pergunta concreta ou uma pequena alteração para discutir.
Leia 06 e depois 07; use o guia de servidor como referência, não como endosso
de todas as integrações listadas.

| Lição | Tempo estimado |
| --- | --- |
| [06 Contribuições da comunidade](./06-CommunityContributions/README.md) | 20–40 min |
| [06 Descobrir não é o mesmo que confiar](./06-CommunityContributions/discover-vs-trust/README.md) | 45–60 min |
| [07 Lições das primeiras adoções](./07-LessonsfromEarlyAdoption/README.md) | 20–40 min |
| [07 Guia de servidores MCP da Microsoft](./07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md) | 20–40 min |

### Crie um fluxo de trabalho completo

**Nível:** Intermediário. Siga os
[pré-requisitos do módulo 10](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md)
para Python, Git, o editor e os exercícios com o modelo de navegador/.
Conclua estes laboratórios na ordem:

| Laboratório | Tempo estimado |
| --- | --- |
| [10.1 Explore modelos e agentes](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab1/README.md) | 45–90 min |
| [10.2 Conecte um agente de navegador](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/README.md) | 45–90 min |
| [10.3 Crie um servidor meteorológico](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md) | 45–90 min |
| [10.4 Automatize um fluxo de trabalho de desenvolvimento](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/README.md) | 45–90 min |

### Adicione recuperação de dados de banco de dados

**Nível:** Avançado. Use a
[visão geral do laboratório de banco de dados e RAG](./11-MCPServerHandsOnLabs/README.md)
para escolher exercícios offline ou trabalhos com PostgreSQL configurado/no Azure.
Aprenda [RAG](./00-Introduction/glossary.md#retrieval-augmented-generation-rag)
e [embeddings](./00-Introduction/glossary.md#embedding) como conceitos de aplicação,
não como primitivas MCP adicionais. Siga os laboratórios na ordem; eles desenvolvem um único aplicativo.

| Laboratório | Tempo estimado |
| --- | --- |
| [11.00 Introdução](./11-MCPServerHandsOnLabs/00-Introduction/README.md) | 45–90 min |
| [11.01 Arquitetura](./11-MCPServerHandsOnLabs/01-Architecture/README.md) | 45–90 min |
| [11.02 Segurança](./11-MCPServerHandsOnLabs/02-Security/README.md) | 45–90 min |
| [11.03 Configuração](./11-MCPServerHandsOnLabs/03-Setup/README.md) | 45–90 min |
| [11.04 Banco de dados](./11-MCPServerHandsOnLabs/04-Database/README.md) | 45–90 min |
| [11.05 Servidor MCP](./11-MCPServerHandsOnLabs/05-MCP-Server/README.md) | 45–90 min |
| [11.06 Ferramentas](./11-MCPServerHandsOnLabs/06-Tools/README.md) | 45–90 min |
| [11.07 Pesquisa semântica](./11-MCPServerHandsOnLabs/07-Semantic-Search/README.md) | 45–90 min |
| [11.08 Testes](./11-MCPServerHandsOnLabs/08-Testing/README.md) | 45–90 min |
| [11.09 VS Code](./11-MCPServerHandsOnLabs/09-VS-Code/README.md) | 45–90 min |
| [11.10 Implantação](./11-MCPServerHandsOnLabs/10-Deployment/README.md) | 45–90 min |
| [11.10 Eletiva: duas réplicas reais](./11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | 45–60 min |
| [11.11 Monitoramento](./11-MCPServerHandsOnLabs/11-Monitoring/README.md) | 45–90 min |
| [11.12 Práticas recomendadas](./11-MCPServerHandsOnLabs/12-Best-Practices/README.md) | 45–90 min |

### Explore outro host

**Nível:** Intermediário. Use a
[visão geral das ferramentas](./12-tooling/README.md) e verifique a revisão de protocolo e o modelo de permissões compatíveis com o host
antes de conectar um servidor.

| Lição | Tempo estimado |
| --- | --- |
| [12.01 MCP no aplicativo GitHub Copilot](./12-tooling/01-copilot-app/README.md) | 45–90 min |

**Ponto de verificação:** Explique o que a ramificação selecionada acrescenta, reproduza o exercício local
quando disponível e diferencie fixtures locais do comportamento
de provedores ao vivo. Volte a Testing e Secure sempre que alterar transportes,
credenciais, acesso a dados ou efeitos colaterais.

## Continue aprendendo

Use o [glossário](./00-Introduction/glossary.md) para consultar definições,
[a documentação oficial do MCP](https://modelcontextprotocol.io/) para obter orientações sobre o protocolo,
e a [organização MCP no GitHub](https://github.com/modelcontextprotocol)
para acompanhar o desenvolvimento de SDKs e da especificação.

Para contribuir com uma pequena melhoria, siga as
[Contribuições da comunidade](./06-CommunityContributions/README.md).
O currículo inclui exemplos específicos de cada linguagem, ilustrações do código-fonte e
traduções geradas automaticamente; use a lição em inglês e o README do exemplo
como ponto de partida para uma alteração no código-fonte.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->