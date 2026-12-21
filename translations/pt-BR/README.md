# Protocolo de Contexto do Modelo (MCP) para iniciantes

![MCP-para-iniciantes](../../translated_images/pt-BR/mcp-beginners.2ce2b317996369ff.webp) 

[![Contribuidores do GitHub](https://img.shields.io/github/contributors/microsoft/mcp-for-beginners.svg)](https://GitHub.com/microsoft/mcp-for-beginners/graphs/contributors)
[![Issues do GitHub](https://img.shields.io/github/issues/microsoft/mcp-for-beginners.svg)](https://GitHub.com/microsoft/mcp-for-beginners/issues)
[![Pull requests do GitHub](https://img.shields.io/github/issues-pr/microsoft/mcp-for-beginners.svg)](https://GitHub.com/microsoft/mcp-for-beginners/pulls)
[![PRs são bem-vindas](https://img.shields.io/badge/PRs-welcome-brightgreen.svg?style=flat-square)](http://makeapullrequest.com)
[![MCP Toplist](https://mcptoplist.com/badge/mcp.so%2Fmcp-for-beginners%2Fmicrosoft.svg)](https://mcptoplist.com/server/mcp.so%2Fmcp-for-beginners%2Fmicrosoft)

[![Observadores do GitHub](https://img.shields.io/github/watchers/microsoft/mcp-for-beginners.svg?style=social&label=Watch)](https://github.com/microsoft/mcp-for-beginners)
[![Forks do GitHub](https://img.shields.io/github/forks/microsoft/mcp-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/mcp-for-beginners/fork)
[![Estrelas do GitHub](https://img.shields.io/github/stars/microsoft/mcp-for-beginners?style=social&label=Star)](https://github.com/microsoft/mcp-for-beginners)


[![Discord do Microsoft Foundry](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

Este currículo de código aberto apresenta os fundamentos do Protocolo de Contexto do Modelo (MCP) com exemplos práticos em várias linguagens, incluindo .NET (C#), Java, TypeScript, JavaScript, Rust e Python. Ele foi desenvolvido para desenvolvedores e se concentra em técnicas práticas para criar fluxos de trabalho de IA modulares, escaláveis e seguros, desde o primeiro servidor baseado em solicitações até descoberta, autorização, testes, implantação, roteamento e escalabilidade.

## O que você aprenderá

- Explicar hosts, clientes e servidores MCP e seus recursos.
- Explicar como funciona o modelo sem estado e baseado em solicitações do MCP: não há sessão para configurar, os servidores se descrevem com `server/discover`, e cada solicitação carrega seus próprios metadados.
- Criar e testar um servidor MCP e conectar um cliente.
- Aplicar práticas de segurança a aplicações MCP.
- Usar o MCP em projetos práticos e explorar padrões avançados.

## Início rápido

Você precisará de conhecimentos básicos de programação, [Git](https://git-scm.com/downloads), [Visual Studio Code](https://code.visualstudio.com/), e [Node.js 26.14.0 LTS](https://nodejs.org/dist/v26.14.0/), que inclui o npm.

1. Clone o repositório e abra-o no VS Code:

   ```bash
   git clone https://github.com/microsoft/mcp-for-beginners.git
   cd mcp-for-beginners
   code .
   ```

   Para baixar sem traduções, use as instruções de sparse-checkout em [Suporte a vários idiomas](#multi-language-support).
2. Instale e compile o exemplo [do primeiro servidor em TypeScript](./03-GettingStarted/01-first-server/solution/typescript/README.md):

   ```bash
   cd 03-GettingStarted/01-first-server/solution/typescript
   npm ci
   npm run build
   ```

3. Execute `npm run inspector` conforme descrito no exemplo. Use a versão corrigida do Inspector 2.18.0, selecione o protocolo moderno, conecte-se e invoque `add` com `1` e `2`; o resultado deve ser `3`. O [guia do Inspector](./03-GettingStarted/13-mcp-inspector/README.md) explica a ferramenta e o aviso de segurança da versão 2.17.0.

   Se o pacote do Inspector não estiver disponível no seu registro, siga as [instruções para compilar a partir do código-fonte](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md), depois execute este comando no diretório do exemplo, substituindo `<inspector-cli-path>` pelo caminho da CLI compilada:

   ```bash
   node "<inspector-cli-path>" node build/index.js stdio --method tools/call --tool-name add --tool-arg a=1 b=2 --protocol-era modern
   ```
4. Continue com a [lição do primeiro servidor](./03-GettingStarted/01-first-server/README.md) e a [jornada de aprendizado](#your-learning-journey). Para usar outra linguagem, escolha um [exemplo de calculadora](#basic-mcp-calculator-samples), como a [calculadora em Python](./03-GettingStarted/samples/python/README.md).

## Versão do MCP

Este currículo tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28). O MCP usa versões de protocolo baseadas em datas; consulte [versionamento da especificação](https://modelcontextprotocol.io/specification/versioning) e [O que mudou no MCP](./01-CoreConcepts/mcp-2026-07-28.md) para saber mais.

A versão `2026-07-28` remove o `initialize` handshake e a `Mcp-Session-Id` sessão de protocolo. Você não abre uma sessão antes de chamar uma ferramenta: cada solicitação inclui a versão do protocolo e os recursos do cliente, e um cliente pode chamar `server/discover` primeiro para descobrir o que um servidor oferece. As aplicações ainda podem manter seu próprio estado; o MCP simplesmente não exige que o protocolo o carregue. As lições que mantêm intencionalmente o comportamento anterior o identificam como legado.

## Status atual

Em 4 de dezembro de 2026, as lições e os exemplos oficiais nos módulos 00 a 12 têm como alvo o MCP `2026-07-28`. Servidores, hosts e provedores externos mencionados nas lições podem oferecer suporte a outras revisões.

- **Verificações automatizadas:** O [fluxo de trabalho de validação de exemplos](https://github.com/microsoft/mcp-for-beginners/actions/runs/48531343374) ([definido](../../.github/workflows/samples-ci.yml)) foi aprovado em 60 tarefas em `main` no commit `7977ad14`; uma tarefa condicional foi ignorada. Ele inclui Rust, Java, JavaScript e TypeScript, .NET e Python. Algumas tarefas são conjuntos de testes compartilhados que abrangem vários exemplos. Alterações posteriores são validadas em suas próprias pull requests.
- **O que as verificações não comprovam:** Elas executam compilações e testes offline. Não executam todos os trechos de código das lições nem testam provedores ativos de modelos ou nuvem, fluxos de entrada ou ferramentas gráficas. Consulte os pré-requisitos de cada lição para ver as etapas que exigem suas próprias contas ou recursos.
- **Detalhes e histórico:** O [registro de alterações](./changelog.md) lista as alterações do currículo por data. O [relatório de correções](./REMEDIATION_REPORT.md) registra o escopo da verificação e as lacunas restantes, e o [relatório de auditoria](./AUDIT_REPORT.md) é a referência histórica de 2 de dezembro.
- **Traduções:** Somente os arquivos em inglês são atualizados manualmente. As cópias traduzidas são geradas e podem ficar defasadas em relação às alterações recentes em inglês.

## Sua jornada de aprendizado

Siga estas etapas na ordem ou use a tabela do currículo para escolher um tópico.

1. **Compreender:** Comece pela [introdução](./00-Introduction/README.md) e pelos [conceitos fundamentais](./01-CoreConcepts/README.md).
2. **Criar:** Crie um [primeiro servidor](./03-GettingStarted/01-first-server/README.md), [cliente](./03-GettingStarted/02-client/README.md), e um [cliente de LLM](./03-GettingStarted/03-llm-client/README.md). Depois, explore [VS Code](./03-GettingStarted/04-vscode/README.md), [stdio](./03-GettingStarted/05-stdio-server/README.md), [HTTP com transmissão contínua](./03-GettingStarted/06-http-streaming/README.md), e o [Inspector](./03-GettingStarted/13-mcp-inspector/README.md). Opcionalmente, experimente o [Foundry Toolkit](./03-GettingStarted/07-aitk/README.md) e outros [hosts MCP](./03-GettingStarted/12-mcp-hosts/README.md).
3. **Proteger:** Estude [segurança](./02-Security/README.md), [autenticação simples](./03-GettingStarted/11-simple-auth/README.md), [OAuth](./05-AdvancedTopics/mcp-oauth2-demo/README.md), e [Microsoft Entra ID](./05-AdvancedTopics/mcp-security-entra/README.md).
4. **Aplicar:** Explore [testes](./03-GettingStarted/08-testing/README.md), [implantação](./03-GettingStarted/09-deployment/README.md), [implementação prática](./04-PracticalImplementation/README.md), [práticas recomendadas](./08-BestPractices/README.md), e [estudos de caso](./09-CaseStudy/README.md).
5. **Avançar:** Escolha entre os demais [tópicos avançados](./05-AdvancedTopics/README.md), [contribuições da comunidade](./06-CommunityContributions/README.md), [lições de adoção antecipada](./07-LessonsfromEarlyAdoption/README.md), [workshop](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md), [laboratórios de banco de dados](./11-MCPServerHandsOnLabs/README.md), e [ferramentas](./12-tooling/README.md). Opcionalmente, explore [uso avançado do servidor](./03-GettingStarted/10-advanced/README.md), [elicitação MRTR](./05-AdvancedTopics/mcp-protocol-features/README.md), e [MCP Apps](./03-GettingStarted/15-mcp-apps/README.md).

## Currículo completo

Os tempos são estimativas aproximadas para planejamento, não durações medidas, e não incluem configuração, downloads nem provisionamento na nuvem. Os índices servem para navegação, não são lições adicionais com duração estimada. **iniciante** pressupõe nenhuma experiência com MCP; **intermediário** pressupõe que você saiba criar uma ferramenta local; **avançado** pressupõe que você saiba proteger e testar uma. Cada lição vinculada apresenta seus próprios pré-requisitos.

| Módulo | Tópico | Descrição | Link | Nível | Tempo estimado |
|--------|-------|-------------|------|-------|----------------|
| 00 | Introdução ao MCP | Visão geral do Protocolo de Contexto do Modelo e sua importância em pipelines de IA | [Leia mais](./00-Introduction/README.md) | Iniciante | 20–40 min |
| 0.1 | Glossário do MCP | Definições em linguagem simples de hosts, clientes, servidores, descoberta, autorização e outros termos fundamentais | [Glossário](./00-Introduction/glossary.md) | Iniciante | Referência |
| 01 | Conceitos fundamentais explicados | Exploração aprofundada dos conceitos fundamentais do MCP | [Leia mais](./01-CoreConcepts/README.md) | Iniciante | 20–40 min |
| 1.1 | O que mudou no MCP (2026-07-28) | Protocolo sem estado, estrutura de extensões e descontinuação de recursos na especificação atual | [Guia](./01-CoreConcepts/mcp-2026-07-28.md) | Iniciante | 20–40 min |
| 02 | Segurança no MCP | Ameaças à segurança e práticas recomendadas; listas de verificação empresariais são opcionais | [Leia mais](./02-Security/README.md) | Iniciante | 20–40 min |
| 2.1 | Autorização CIMD e DCR | Compare o registro CIMD preferencial com a alternativa DCR obsoleta usando um servidor MCP protegido | [Exemplo](./02-Security/samples/cimd-dcr-auth/README.md) | Avançado | 60–120 min |
| 03 | Introdução ao MCP | Configuração do ambiente, servidores básicos/clientes, integração | [Leia mais](./03-GettingStarted/README.md) | Iniciante | Navegação |
| 3.1 | Primeiro servidor | Crie seu primeiro servidor MCP | [Guia](./03-GettingStarted/01-first-server/README.md) | Iniciante | 45–90 min |
| 3.2 | Primeiro cliente | Desenvolva um cliente MCP básico | [Guia](./03-GettingStarted/02-client/README.md) | Iniciante | 45–90 min |
| 3.3 | Cliente com LLM | Integre modelos de linguagem grandes | [Guia](./03-GettingStarted/03-llm-client/README.md) | Iniciante | 45–90 min |
| 3.4 | Integração com VS Code | Consuma servidores MCP no VS Code | [Guia](./03-GettingStarted/04-vscode/README.md) | Iniciante | 45–90 min |
| 3.5 | Servidor stdio | Crie servidores usando o transporte stdio | [Guia](./03-GettingStarted/05-stdio-server/README.md) | Iniciante | 45–90 min |
| 3.6 | Transmissão HTTP | Implemente transmissão HTTP no MCP | [Guia](./03-GettingStarted/06-http-streaming/README.md) | Iniciante | 45–90 min |
| 3.7 | Microsoft Foundry Toolkit | Use o Microsoft Foundry Toolkit com o MCP | [Guia](./03-GettingStarted/07-aitk/README.md) | Iniciante | 45–90 min |
| 3.8 | Testes | Teste sua implementação de servidor MCP | [Guia](./03-GettingStarted/08-testing/README.md) | Intermediário | 45–90 min |
| 3.9 | Implantação | Implante servidores MCP em produção | [Guia](./03-GettingStarted/09-deployment/README.md) | Intermediário | 60–120 min |
| 3.10 | Uso avançado do servidor | Use servidores avançados para aproveitar recursos avançados e aprimorar a arquitetura | [Guia](./03-GettingStarted/10-advanced/README.md) | Avançado | 60–120 min |
| 3.11 | Autenticação simples | Um capítulo que apresenta a autenticação desde o início e o RBAC | [Guia](./03-GettingStarted/11-simple-auth/README.md) | Intermediário | 60–120 min |
| 3.12 | Hosts MCP | Configure Claude Desktop, Cursor, Cline e outros hosts MCP | [Guia](./03-GettingStarted/12-mcp-hosts/README.md) | Iniciante | 45–90 min |
| 3.13 | MCP Inspector | Depure e teste servidores MCP com a ferramenta Inspector | [Guia](./03-GettingStarted/13-mcp-inspector/README.md) | Iniciante | 30–45 min |
| 3.14 | Pergunte a um usuário ou a um modelo (movido) | Mantido para favoritos antigos: perguntar a um usuário na lição 3.18, perguntar a um modelo na 5.6 ou na 3.3 | [Próximos passos](./03-GettingStarted/14-sampling/README.md) | Referência | 5 min |
| 3.15 | MCP Apps | Crie MCP Apps | [Guia](./03-GettingStarted/15-mcp-apps/README.md) | Avançado | 60–120 min |
| 3.16 | O que é o Foundry Toolbox? | **Opcional – requer nuvem.** Liste as ferramentas em um toolbox do Microsoft Foundry com o MCP Inspector e Python; requer Azure (recursos pagos) | [Guia](./03-GettingStarted/16-foundry-toolbox/README.md) | Intermediário | 30–45 min |
| 3.17 | Solicitações sem estado e identificadores explícitos | Descoberta, metadados, cestas vinculadas ao chamador e duas réplicas por trás do roteamento round-robin; Python, TypeScript, C#, além de implementações da troca principal em Java e Rust | [Guia](./03-GettingStarted/17-stateless-core/README.md) | Intermediário | 45–60 min |
| 3.18 | Entrada do usuário em várias interações | Elicitação, consentimento explícito, estado de continuação protegido e novas tentativas seguras; o modo URL solicita informações no navegador sem expor credenciais; Python, TypeScript, C#, além de um cliente Java equivalente no modo URL | [Guia](./03-GettingStarted/18-multi-round-trip/README.md) | Intermediário | 45–60 min |
| 3.19 | Assinaturas e eventos de alteração | Detecte alterações, confirme o recebimento, filtre, assine novamente após a interrupção de um fluxo e elimine duplicatas de novas tentativas com uma chave de operação; Python | [Guia](./03-GettingStarted/19-subscriptions/README.md) | Intermediário | 30–45 min |
| 3.20 | Migração de um peer de novembro | Sonde peers antigos e novos, use o fallback somente quando permitido e nunca em caso de erro de autorização, e comprove qual revisão foi executada com um rastreamento do protocolo; laboratório em Python com cartões de migração para Python, TypeScript, C#, Java e Rust | [Guia](./03-GettingStarted/20-migrate-legacy-peer/README.md) | Avançado | 60–75 min |
| 04 | Implementação prática | SDKs, depuração, testes, modelos de prompt reutilizáveis | [Saiba mais](./04-PracticalImplementation/README.md) | Intermediário | 60–120 min |
| 4.1 | Paginação | Lide com grandes conjuntos de resultados usando paginação baseada em cursor | [Guia](./04-PracticalImplementation/pagination/README.md) | Intermediário | 45–90 min |
| 4.2 | Armazenamento em cache | Armazene um catálogo em cache sem compartilhar os dados de um locatário: `ttlMs`, `cacheScope`, caches privados por contexto de autorização e invalidação após alterações | [Guia](./04-PracticalImplementation/caching/README.md) | Intermediário | 30–45 min |
| 05 | Tópicos avançados do MCP | IA multimodal, escalabilidade, uso empresarial | [Saiba mais](./05-AdvancedTopics/README.md) | Avançado | Navegação |
| 5.1 | Integração com Azure | Integração do MCP com Azure | [Guia](./05-AdvancedTopics/mcp-integration/README.md) | Avançado | 60–120 min |
| 5.2 | Multimodalidade | Trabalhando com várias modalidades | [Guia](./05-AdvancedTopics/mcp-multi-modality/README.md) | Avançado | 60–120 min |
| 5.3 | Demonstração do OAuth2 | Implemente a autenticação OAuth2 | [Guia](./05-AdvancedTopics/mcp-oauth2-demo/README.md) | Intermediário | 60–120 min |
| 5.4 | Contexto explícito | Use argumentos, URIs de recursos e identificadores emitidos pelo servidor; Roots legados estão obsoletos no MCP `2026-07-28` | [Guia](./05-AdvancedTopics/mcp-root-contexts/README.md) | Avançado | 60–120 min |
| 5.5 | Roteamento | Estratégias de roteamento do MCP | [Guia](./05-AdvancedTopics/mcp-routing/README.md) | Avançado | 60–120 min |
| 5.6 | Chamar um modelo diretamente | Gere conteúdo diretamente com um provedor de modelos, com limites de custo e consentimento separado; Sampling legado está obsoleto no MCP `2026-07-28` | [Guia](./05-AdvancedTopics/mcp-sampling/README.md) | Avançado | 60–120 min |
| 5.7 | Escalabilidade | Escale implementações do MCP | [Guia](./05-AdvancedTopics/mcp-scaling/README.md) | Avançado | 60–120 min |
| 5.8 | Segurança | Considerações avançadas sobre segurança | [Guia](./05-AdvancedTopics/mcp-security/README.md) | Avançado | 60–120 min |
| 5.9 | Pesquisa na Web | Implemente recursos de pesquisa na Web | [Guia](./05-AdvancedTopics/web-search-mcp/README.md) | Avançado | 60–120 min |
| 5.10 | Transmissão em tempo real | Crie funcionalidades de transmissão em tempo real | [Guia](./05-AdvancedTopics/mcp-realtimestreaming/README.md) | Avançado | 60–120 min |
| 5.11 | Pesquisa em tempo real | Implemente pesquisas em tempo real | [Guia](./05-AdvancedTopics/mcp-realtimesearch/README.md) | Avançado | 60–120 min |
| 5.12 | Autenticação do Entra ID | Autenticação com Microsoft Entra ID | [Guia](./05-AdvancedTopics/mcp-security-entra/README.md) | Intermediário | 60–120 min |
| 5.13 | Integração com Foundry | Integre com o Microsoft Foundry | [Guia](./05-AdvancedTopics/mcp-foundry-agent-integration/README.md) | Avançado | 60–120 min |
| 5.14 | Engenharia de contexto | Técnicas para uma engenharia de contexto eficaz | [Guia](./05-AdvancedTopics/mcp-contextengineering/README.md) | Avançado | 60–120 min |
| 5.15 | Transporte personalizado do MCP | Implementações de transporte personalizado | [Guia](./05-AdvancedTopics/mcp-transport/README.md) | Avançado | 60–120 min |
| 5.16 | Recursos do protocolo | Notificações de progresso, cancelamento, modelos de recursos | [Guia](./05-AdvancedTopics/mcp-protocol-features/README.md) | Avançado | 60–120 min |
| 5.17 | Raciocínio multiagente adversarial | Dois agentes defendem lados opostos usando ferramentas MCP compartilhadas, com avaliação feita por um agente juiz | [Guia](./05-AdvancedTopics/mcp-adversarial-agents/README.md) | Avançado | 60–120 min |
| 5.18 | Agente hospedado com Foundry Toolbox | **Opcional – requer nuvem.** Agente hospedado em Python ou .NET que usa uma toolbox do Foundry, com verificação de aprovação do lado do chamador, fixação de versão e pesquisa de ferramentas; requer Azure (recursos pagos) | [Guia](./05-AdvancedTopics/mcp-foundry-toolbox/README.md) | Avançado | 60–90 min |
| 5.19 | Extensões beta | **Eletiva.** Compare Skills, Server Cards e Events por etapa do ciclo de vida; execute um fixture local de Events no modo de sondagem | [Guia](./05-AdvancedTopics/mcp-beta-extensions/README.md) | Avançado | 45–60 min |
| 5.20 | Extensão Tasks | Retorne uma tarefa, não uma promessa: habilite, consulte o status, forneça entrada, cancele e retome após uma reinicialização (Extensão beta); Python, C# | [Guia](./05-AdvancedTopics/mcp-tasks/README.md) | Avançado | 60–75 min |
| 5.21 | Política do gateway | Autorize a solicitação que o gateway realmente encaminha: verifique o roteamento e os `Mcp-Param-*` cabeçalhos em relação ao corpo, autorize com base no token, solicite escopos adicionais, propague o contexto de rastreamento W3C e repita gravações perdidas com segurança; Python, TypeScript; política opcional do APIM | [Guia](./05-AdvancedTopics/mcp-gateway-policy/README.md) | Avançado | 75–90 min |
| 5.22 | Autenticação empresarial (eletiva) | Quem emitiu este token e para quem? Compare a delegação de usuário, as credenciais de cliente (M2M) e a troca Enterprise-Managed Authorization ID-JAG por emissor e público-alvo, somente com emissores locais; Python, TypeScript | [Guia](./05-AdvancedTopics/mcp-enterprise-auth/README.md) | Avançado | 60–90 min |
| 06 | Contribuições da comunidade | Como contribuir para o ecossistema MCP | [Guia](./06-CommunityContributions/README.md) | Intermediário | 20–40 min |
| 6.1 | Descoberta não é o mesmo que confiança | Valide uma entrada no registro, fixe as definições das ferramentas e mantenha a descoberta separada das permissões | [Guia](./06-CommunityContributions/discover-vs-trust/README.md) | Intermediário | 45–60 min |
| 07 | Experiências das primeiras adoções | Histórias de implementações reais | [Guia](./07-LessonsfromEarlyAdoption/README.md) | Intermediário | 20–40 min |
| 7.1 | Servidores MCP da Microsoft | Explore exemplos de servidores MCP da Microsoft | [Guia](./07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md) | Intermediário | 20–40 min |
| 08 | Práticas recomendadas para MCP | Desempenho, tolerância a falhas, resiliência | [Guia](./08-BestPractices/README.md) | Intermediário | 20–40 min |
| 8.1 | Sidecars de confiabilidade | Explore padrões de confiabilidade | [Guia](./08-BestPractices/reliability-sidecars/README.md) | Intermediário | 60–120 min |
| 8.2 | Design de ferramentas | Projete ferramentas que um modelo possa escolher e um cliente possa confiar: resultados estruturados, limites de esquema, definições fixadas | [Guia](./08-BestPractices/tool-design/README.md) | Intermediário | 60–90 min |
| 09 | Estudos de caso do MCP | Exemplos de implementação prática | [Guia](./09-CaseStudy/README.md) | Intermediário | 20–40 min |
| 9.1 | Estudo de caso de MCP para documentação | Explore um cenário de servidor de documentação | [Guia](./09-CaseStudy/docs-mcp/README.md) | Intermediário | 45–90 min |
| 10 | Workshop prático | Criando um servidor MCP com o Microsoft Foundry Toolkit | [Workshop](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md) | Intermediário | Navegação |
| 10.1 | Modelos e agentes | Explore modelos e agentes | [Laboratório 1](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab1/README.md) | Intermediário | 45–90 min |
| 10.2 | Agente de navegador | Conecte um agente de navegador | [Laboratório 2](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/README.md) | Intermediário | 45–90 min |
| 10.3 | Servidor de clima | Crie um servidor de clima | [Laboratório 3](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md) | Intermediário | 45–90 min |
| 10.4 | Fluxo de trabalho de desenvolvimento | Automatize um fluxo de trabalho do Git e do editor | [Laboratório 4](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/README.md) | Intermediário | 45–90 min |
| 11 | Integração de banco de dados com servidor MCP | Trilha de aprendizado abrangente com 13 laboratórios práticos para integração com PostgreSQL | [Laboratórios](./11-MCPServerHandsOnLabs/README.md) | Avançado | Navegação |
| 11.1 | Introdução | Visão geral do MCP com integração a banco de dados e caso de uso de análise de varejo | [Laboratório 00](./11-MCPServerHandsOnLabs/00-Introduction/README.md) | Avançado | 45–90 min cada |
| 11.2 | Arquitetura principal | Entenda a arquitetura do servidor MCP, as camadas de banco de dados e os padrões de segurança | [Laboratório 01](./11-MCPServerHandsOnLabs/01-Architecture/README.md) | Avançado | 45–90 min cada |
| 11.3 | Segurança e multilocação | Segurança em nível de linha, autenticação e acesso a dados multilocatário | [Laboratório 02](./11-MCPServerHandsOnLabs/02-Security/README.md) | Avançado | 45–90 min cada |
| 11.4 | Configuração do ambiente | Configure o ambiente de desenvolvimento, o Docker e os recursos do Azure | [Laboratório 03](./11-MCPServerHandsOnLabs/03-Setup/README.md) | Avançado | 45–90 min cada |
| 11.5 | Design do banco de dados | Configuração do PostgreSQL, design de esquema de varejo e dados de exemplo | [Laboratório 04](./11-MCPServerHandsOnLabs/04-Database/README.md) | Avançado | 45–90 min cada |
| 11.6 | Implementação do servidor MCP | Crie um servidor com integração a banco de dados | [Laboratório 05](./11-MCPServerHandsOnLabs/05-MCP-Server/README.md) | Avançado | 45–90 min cada |
| 11.7 | Desenvolvimento de ferramentas | Crie ferramentas de consulta ao banco de dados e introspecção de esquema | [Laboratório 06](./11-MCPServerHandsOnLabs/06-Tools/README.md) | Avançado | 45–90 min cada |
| 11.8 | Pesquisa semântica | Implemente embeddings vetoriais com Azure OpenAI e pgvector | [Laboratório 07](./11-MCPServerHandsOnLabs/07-Semantic-Search/README.md) | Avançado | 45–90 min cada |
| 11.9 | Testes e depuração | Estratégias de teste, ferramentas de depuração e abordagens de validação | [Laboratório 08](./11-MCPServerHandsOnLabs/08-Testing/README.md) | Avançado | 45–90 min cada |
| 11.10 | Integração com VS Code | Configure a integração do MCP com o VS Code e o uso do AI Chat | [Laboratório 09](./11-MCPServerHandsOnLabs/09-VS-Code/README.md) | Avançado | 45–90 min cada |
| 11.11 | Estratégias de implantação | Implantação com Docker, Azure Container Apps e considerações de escalabilidade | [Laboratório 10](./11-MCPServerHandsOnLabs/10-Deployment/README.md) | Avançado | 45–90 min cada |
| 11.11a | Duas réplicas reais | **Eletiva.** Execute a mesma chamada em dois processos de réplica com um armazenamento compartilhado, reinicie um deles, repita com segurança e correlacione os rastreamentos; modelo opcional do Azure com limite de orçamento | [Guia](./11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | Avançado | 45–60 min |
| 11.12 | Monitoramento | Application Insights, registro em log, monitoramento de desempenho | [Laboratório 11](./11-MCPServerHandsOnLabs/11-Monitoring/README.md) | Avançado | 45–90 min cada |
| 11.13 | Práticas recomendadas | Otimização de desempenho, reforço da segurança e dicas para produção | [Laboratório 12](./11-MCPServerHandsOnLabs/12-Best-Practices/README.md) | Avançado | 45–90 min cada |
| 12 | Ferramentas | Conecte servidores MCP a aplicativos host | [Guia](./12-tooling/README.md) | Intermediário | 20–40 min |
| 12.1 | Aplicativo Copilot | Use servidores MCP no aplicativo Copilot | [Guia](./12-tooling/01-copilot-app/README.md) | Intermediário | 45–90 min |

## Projetos de código de exemplo

Escolha um exemplo de calculadora para começar e, em seguida, explore as implementações práticas.

### Exemplos básicos de calculadora MCP

| Linguagem | Descrição | Link |
|----------|-------------|------|
| C# | Exemplo de servidor MCP | [Ver código](./03-GettingStarted/samples/csharp/README.md) |
| Java | Calculadora MCP | [Ver código](./03-GettingStarted/samples/java/calculator/README.md) |
| JavaScript | Demonstração do MCP | [Ver código](./03-GettingStarted/samples/javascript/README.md) |
| Python | Servidor MCP | [Ver código](./03-GettingStarted/samples/python/README.md) |
| TypeScript | Exemplo de MCP | [Ver código](./03-GettingStarted/samples/typescript/README.md) |
| Rust | Exemplo de MCP | [Ver código](./03-GettingStarted/samples/rust/README.md) |

### Implementações avançadas de MCP

| Linguagem | Descrição | Link |
|----------|-------------|------|
| C# | Exemplo avançado | [Ver código](./04-PracticalImplementation/samples/csharp/README.md) |
| Java com Spring | Exemplo de aplicativo em contêiner | [Ver código](./04-PracticalImplementation/samples/java/containerapp/README.md) |
| JavaScript | Exemplo avançado | [Ver código](./04-PracticalImplementation/samples/javascript/README.md) |
| Python | Implementação complexa | [Ver código](./04-PracticalImplementation/samples/python/README.md) |
| TypeScript | Exemplo de contêiner | [Ver código](./04-PracticalImplementation/samples/typescript/README.md) |

## Contexto essencial

O MCP é um protocolo: um conjunto compartilhado de regras para trocar informações. Um **host** é um aplicativo que gerencia interações com um modelo e cria um **cliente** MCP para cada **servidor** MCP ao qual se conecta. Cada cliente se comunica com exatamente um servidor. Os servidores expõem recursos como ferramentas, recursos e prompts. O próprio modelo não é o cliente MCP.

## Ajuda e recursos

- Use o [guia de estudos](./study_guide.md) para consultar um mapa visual e sugestões de percursos de aprendizagem, o [glossário](./00-Introduction/glossary.md) para termos desconhecidos e o [registro de alterações](./changelog.md) para ver atualizações do currículo.
- Participe do [Discord do Microsoft Foundry](https://discord.gg/nTYy5BXMWG) para conversar sobre MCP ou acesse o [Fórum de Desenvolvedores do Microsoft Foundry](https://aka.ms/foundry/forum) para enviar comentários sobre o produto e relatar erros.
- Explore a [documentação do MCP](https://modelcontextprotocol.io/) e a [comunidade MCP](https://modelcontextprotocol.io/community/communication).

### Suporte a vários idiomas

#### Traduções mantidas com o [Co-op Translator](https://github.com/Azure/co-op-translator)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[Árabe](../ar/README.md) | [Bengali](../bn/README.md) | [Búlgaro](../bg/README.md) | [Birmanês (Mianmar)](../my/README.md) | [Chinês (Simplificado)](../zh-CN/README.md) | [Chinês (Tradicional, Hong Kong)](../zh-HK/README.md) | [Chinês (Tradicional, Macau)](../zh-MO/README.md) | [Chinês (Tradicional, Taiwan)](../zh-TW/README.md) | [Croata](../hr/README.md) | [Tcheco](../cs/README.md) | [Dinamarquês](../da/README.md) | [Holandês](../nl/README.md) | [Estoniano](../et/README.md) | [Finlandês](../fi/README.md) | [Francês](../fr/README.md) | [Alemão](../de/README.md) | [Grego](../el/README.md) | [Hebraico](../he/README.md) | [Hindi](../hi/README.md) | [Húngaro](../hu/README.md) | [Indonésio](../id/README.md) | [Italiano](../it/README.md) | [Japonês](../ja/README.md) | [Canarês](../kn/README.md) | [Khmer](../km/README.md) | [Coreano](../ko/README.md) | [Lituano](../lt/README.md) | [Malaio](../ms/README.md) | [Malaiala](../ml/README.md) | [Marata](../mr/README.md) | [Nepalês](../ne/README.md) | [Pidgin nigeriano](../pcm/README.md) | [Norueguês](../no/README.md) | [Persa (Farsi)](../fa/README.md) | [Polonês](../pl/README.md) | [Português (Brasil)](./README.md) | [Português (Portugal)](../pt-PT/README.md) | [Punjabi (Gurmukhi)](../pa/README.md) | [Romeno](../ro/README.md) | [Russo](../ru/README.md) | [Sérvio (Cirílico)](../sr/README.md) | [Eslovaco](../sk/README.md) | [Esloveno](../sl/README.md) | [Espanhol](../es/README.md) | [Suaíli](../sw/README.md) | [Sueco](../sv/README.md) | [Tagalo (Filipino)](../tl/README.md) | [Tâmil](../ta/README.md) | [Telugu](../te/README.md) | [Tailandês](../th/README.md) | [Turco](../tr/README.md) | [Ucraniano](../uk/README.md) | [Urdu](../ur/README.md) | [Vietnamita](../vi/README.md)

> **Prefere clonar localmente??**
>
> Este repositório inclui traduções para mais de 50 idiomas, o que aumenta significativamente o tamanho do download. Para clonar sem as traduções, use o sparse checkout:
>
> **Bash / macOS / Linux:**
> ```bash
> git clone --filter=blob:none --sparse https://github.com/microsoft/mcp-for-beginners.git
> cd mcp-for-beginners
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
>
> **CMD (Windows):**
> ```cmd
> git clone --filter=blob:none --sparse https://github.com/microsoft/mcp-for-beginners.git
> cd mcp-for-beginners
> git sparse-checkout set --no-cone "/*" "!translations" "!translated_images"
> ```
>
> Assim, você terá tudo o que precisa para concluir o curso com um download muito mais rápido.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

## 🤝 Contribua com a comunidade de aprendizagem

Este currículo fica ainda melhor com contribuições de pessoas que estão aprendendo, como você! Seja corrigindo um erro de digitação, sugerindo uma explicação mais clara ou adicionando um novo exemplo, suas contribuições ajudam outras pessoas iniciantes a ter sucesso.

Agradecemos ao Microsoft Valued Professional [Shivam Goyal](https://www.linkedin.com/in/shivam2003/) por contribuir com exemplos de código.

O processo de contribuição foi pensado para ser acolhedor e oferecer apoio. A maioria das contribuições exige um Contrato de Licença de Contribuidor (CLA), mas as ferramentas automatizadas orientarão você durante o processo.

## 📜 Aprendizagem de código aberto

Todo este currículo está disponível sob a licença MIT [LICENÇA](../../LICENSE), o que significa que você pode usá-lo, modificá-lo e compartilhá-lo livremente. Isso apoia nossa missão de tornar o conhecimento sobre MCP acessível a desenvolvedores de todos os lugares.
## 🤝 Diretrizes para contribuições

Este projeto aceita contribuições e sugestões. A maioria das contribuições exige que você concorde com um
Contrato de Licença de Contribuidor (CLA) declarando que você tem o direito de nos conceder, e de fato nos concede,
os direitos de usar sua contribuição. Para obter detalhes, acesse <https://cla.opensource.microsoft.com>.

Quando você enviar uma solicitação pull, um bot de CLA determinará automaticamente se você precisa fornecer
um CLA e identificará a PR adequadamente (por exemplo, com uma verificação de status ou um comentário). Basta seguir as instruções
fornecidas pelo bot. Você só precisará fazer isso uma vez em todos os repositórios que usam nosso CLA.

Este projeto adotou o [Código de Conduta de Código Aberto da Microsoft](https://opensource.microsoft.com/codeofconduct/).
Para obter mais informações, consulte as [Perguntas frequentes sobre o Código de Conduta](https://opensource.microsoft.com/codeofconduct/faq/) ou
entre em contato com [opencode@microsoft.com](mailto:opencode@microsoft.com) se tiver outras dúvidas ou comentários.

---

*Pronto para começar sua jornada no MCP? Comece pelo [Módulo 00 - Introdução ao MCP](./00-Introduction/README.md) e dê seus primeiros passos no mundo do desenvolvimento com o Model Context Protocol!*



## 🎒 Outros cursos
Nossa equipe produz outros cursos! Confira:

<!-- CO-OP TRANSLATOR OTHER COURSES START -->
### LangChain
[![LangChain4j para iniciantes](https://img.shields.io/badge/LangChain4j%20for%20Beginners-22C55E?style=for-the-badge&&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchain4j-for-beginners)
[![LangChain.js para iniciantes](https://img.shields.io/badge/LangChain.js%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchainjs-for-beginners?WT.mc_id=m365-94501-dwahlin)
[![LangChain para iniciantes](https://img.shields.io/badge/LangChain%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://github.com/microsoft/langchain-for-beginners?WT.mc_id=m365-94501-dwahlin)
---

### Azure / Edge / MCP / Agentes
[![AZD para iniciantes](https://img.shields.io/badge/AZD%20for%20Beginners-0078D4?style=for-the-badge&labelColor=E5E7EB&color=0078D4)](https://github.com/microsoft/AZD-for-beginners?WT.mc_id=academic-105485-koreyst)
[![IA de borda para iniciantes](https://img.shields.io/badge/Edge%20AI%20for%20Beginners-00B8E4?style=for-the-badge&labelColor=E5E7EB&color=00B8E4)](https://github.com/microsoft/edgeai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![MCP para iniciantes](https://img.shields.io/badge/MCP%20for%20Beginners-009688?style=for-the-badge&labelColor=E5E7EB&color=009688)](https://github.com/microsoft/mcp-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Agentes de IA para iniciantes](https://img.shields.io/badge/AI%20Agents%20for%20Beginners-00C49A?style=for-the-badge&labelColor=E5E7EB&color=00C49A)](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Série de IA generativa
[![IA generativa para iniciantes](https://img.shields.io/badge/Generative%20AI%20for%20Beginners-8B5CF6?style=for-the-badge&labelColor=E5E7EB&color=8B5CF6)](https://github.com/microsoft/generative-ai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![IA generativa (.NET)](https://img.shields.io/badge/Generative%20AI%20(.NET)-9333EA?style=for-the-badge&labelColor=E5E7EB&color=9333EA)](https://github.com/microsoft/Generative-AI-for-beginners-dotnet?WT.mc_id=academic-105485-koreyst)
[![IA generativa (Java)](https://img.shields.io/badge/Generative%20AI%20(Java)-C084FC?style=for-the-badge&labelColor=E5E7EB&color=C084FC)](https://github.com/microsoft/generative-ai-for-beginners-java?WT.mc_id=academic-105485-koreyst)
[![IA generativa (JavaScript)](https://img.shields.io/badge/Generative%20AI%20(JavaScript)-E879F9?style=for-the-badge&labelColor=E5E7EB&color=E879F9)](https://github.com/microsoft/generative-ai-with-javascript?WT.mc_id=academic-105485-koreyst)

---
 
### Aprendizagem básica
[![Aprendizado de máquina para iniciantes](https://img.shields.io/badge/ML%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=22C55E)](https://aka.ms/ml-beginners?WT.mc_id=academic-105485-koreyst)
[![Ciência de dados para iniciantes](https://img.shields.io/badge/Data%20Science%20for%20Beginners-84CC16?style=for-the-badge&labelColor=E5E7EB&color=84CC16)](https://aka.ms/datascience-beginners?WT.mc_id=academic-105485-koreyst)
[![IA para iniciantes](https://img.shields.io/badge/AI%20for%20Beginners-A3E635?style=for-the-badge&labelColor=E5E7EB&color=A3E635)](https://aka.ms/ai-beginners?WT.mc_id=academic-105485-koreyst)
[![Cibersegurança para iniciantes](https://img.shields.io/badge/Cybersecurity%20for%20Beginners-F97316?style=for-the-badge&labelColor=E5E7EB&color=F97316)](https://github.com/microsoft/Security-101?WT.mc_id=academic-96948-sayoung)
[![Desenvolvimento web para iniciantes](https://img.shields.io/badge/Web%20Dev%20for%20Beginners-EC4899?style=for-the-badge&labelColor=E5E7EB&color=EC4899)](https://aka.ms/webdev-beginners?WT.mc_id=academic-105485-koreyst)
[![IoT para iniciantes](https://img.shields.io/badge/IoT%20for%20Beginners-14B8A6?style=for-the-badge&labelColor=E5E7EB&color=14B8A6)](https://aka.ms/iot-beginners?WT.mc_id=academic-105485-koreyst)
[![Desenvolvimento de XR para iniciantes](https://img.shields.io/badge/XR%20Development%20for%20Beginners-38BDF8?style=for-the-badge&labelColor=E5E7EB&color=38BDF8)](https://github.com/microsoft/xr-development-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Série Copilot
[![Copilot para programação em dupla com IA](https://img.shields.io/badge/Copilot%20for%20AI%20Paired%20Programming-FACC15?style=for-the-badge&labelColor=E5E7EB&color=FACC15)](https://aka.ms/GitHubCopilotAI?WT.mc_id=academic-105485-koreyst)
[![Copilot para C#/.NET](https://img.shields.io/badge/Copilot%20for%20C%23/.NET-FBBF24?style=for-the-badge&labelColor=E5E7EB&color=FBBF24)](https://github.com/microsoft/mastering-github-copilot-for-dotnet-csharp-developers?WT.mc_id=academic-105485-koreyst)
[![Aventura Copilot](https://img.shields.io/badge/Copilot%20Adventure-FDE68A?style=for-the-badge&labelColor=E5E7EB&color=FDE68A)](https://github.com/microsoft/CopilotAdventures?WT.mc_id=academic-105485-koreyst)
<!-- CO-OP TRANSLATOR OTHER COURSES END -->

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->