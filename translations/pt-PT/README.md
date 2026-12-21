# Protocolo de Contexto do Modelo (MCP) para principiantes

![MCP para principiantes](../../translated_images/pt-PT/mcp-beginners.2ce2b317996369ff.webp) 

[![Contribuidores do GitHub](https://img.shields.io/github/contributors/microsoft/mcp-for-beginners.svg)](https://GitHub.com/microsoft/mcp-for-beginners/graphs/contributors)
[![Problemas do GitHub](https://img.shields.io/github/issues/microsoft/mcp-for-beginners.svg)](https://GitHub.com/microsoft/mcp-for-beginners/issues)
[![Pedidos de pull do GitHub](https://img.shields.io/github/issues-pr/microsoft/mcp-for-beginners.svg)](https://GitHub.com/microsoft/mcp-for-beginners/pulls)
[![Aceitam-se contribuições](https://img.shields.io/badge/PRs-welcome-brightgreen.svg?style=flat-square)](http://makeapullrequest.com)
[![Lista de referência do MCP](https://mcptoplist.com/badge/mcp.so%2Fmcp-for-beginners%2Fmicrosoft.svg)](https://mcptoplist.com/server/mcp.so%2Fmcp-for-beginners%2Fmicrosoft)

[![Observadores do GitHub](https://img.shields.io/github/watchers/microsoft/mcp-for-beginners.svg?style=social&label=Watch)](https://github.com/microsoft/mcp-for-beginners)
[![Forks do GitHub](https://img.shields.io/github/forks/microsoft/mcp-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/mcp-for-beginners/fork)
[![Estrelas do GitHub](https://img.shields.io/github/stars/microsoft/mcp-for-beginners?style=social&label=Star)](https://github.com/microsoft/mcp-for-beginners)


[![Discord do Microsoft Foundry](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

Este currículo de código aberto apresenta os fundamentos do Protocolo de Contexto do Modelo (MCP) através de exemplos práticos em várias linguagens, incluindo .NET (C#), Java, TypeScript, JavaScript, Rust e Python. Foi concebido para programadores e centra-se em técnicas práticas para criar fluxos de trabalho de IA modulares, escaláveis e seguros, desde o primeiro servidor baseado em pedidos até à descoberta, autorização, testes, implementação, encaminhamento e escalabilidade.

## O que irá aprender

- Explicar os anfitriões, clientes, servidores e capacidades do MCP.
- Explicar como funciona o modelo do MCP sem estado e baseado em pedidos: não é necessário configurar uma sessão; os servidores descrevem-se através de `server/discover`, e cada pedido inclui os seus próprios metadados.
- Criar e testar um servidor MCP e ligar um cliente.
- Aplicar práticas de segurança a aplicações MCP.
- Utilizar o MCP em projetos práticos e explorar padrões avançados.

## Início rápido

Irá precisar de conhecimentos básicos de programação, [Git](https://git-scm.com/downloads), [Visual Studio Code](https://code.visualstudio.com/), e [Node.js 26.14.0 LTS](https://nodejs.org/dist/v26.14.0/), que inclui o npm.

1. Clone o repositório e abra-o no VS Code:

   ```bash
   git clone https://github.com/microsoft/mcp-for-beginners.git
   cd mcp-for-beginners
   code .
   ```

   Para transferir sem traduções, utilize as instruções de sparse-checkout em [Suporte multilingue](#multi-language-support).
2. Instale e compile o exemplo [primeiro-servidor em TypeScript](./03-GettingStarted/01-first-server/solution/typescript/README.md):

   ```bash
   cd 03-GettingStarted/01-first-server/solution/typescript
   npm ci
   npm run build
   ```

3. Execute `npm run inspector` conforme descrito no exemplo. Utilize a versão corrigida do Inspector 2.18.0, selecione o protocolo moderno, ligue-se e invoque `add` com `1` e `2`; o resultado deverá ser `3`. O [guia do Inspector](./03-GettingStarted/13-mcp-inspector/README.md) explica a ferramenta e o aviso de segurança da versão 2.17.0.

   Se o pacote Inspector não estiver disponível no seu registo, siga as [instruções para compilar a partir do código-fonte](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md), e execute este comando a partir da pasta do exemplo, substituindo `<inspector-cli-path>` pelo caminho para o CLI compilado:

   ```bash
   node "<inspector-cli-path>" node build/index.js stdio --method tools/call --tool-name add --tool-arg a=1 b=2 --protocol-era modern
   ```
4. Continue com a [lição do primeiro servidor](./03-GettingStarted/01-first-server/README.md) e o [percurso de aprendizagem](#your-learning-journey). Para utilizar outra linguagem, escolha um [exemplo de calculadora](#basic-mcp-calculator-samples), como a [calculadora em Python](./03-GettingStarted/samples/python/README.md).

## Versão do MCP

Este currículo tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28). O MCP utiliza versões de protocolo baseadas em datas; consulte o [versionamento da especificação](https://modelcontextprotocol.io/specification/versioning) e [O que mudou no MCP](./01-CoreConcepts/mcp-2026-07-28.md) para obter mais informações.

A versão `2026-07-28` remove o `initialize` handshake e a `Mcp-Session-Id` sessão de protocolo. Não é necessário abrir uma sessão antes de chamar uma ferramenta: cada pedido inclui a versão do protocolo e as capacidades do cliente, e um cliente pode chamar primeiro `server/discover` para descobrir o que um servidor suporta. As aplicações podem continuar a manter o seu próprio estado; o MCP simplesmente não exige que o protocolo o transporte. As lições que mantêm deliberadamente o comportamento anterior assinalam-no como legado.

## Estado atual

A 4 de dezembro de 2026, as lições e os exemplos oficiais dos módulos 00-12 têm como alvo o MCP `2026-07-28`. Os servidores, anfitriões e fornecedores externos mencionados nas lições poderão suportar outras revisões.

- **Verificações automatizadas:** O [fluxo de trabalho de validação dos exemplos](https://github.com/microsoft/mcp-for-beginners/actions/runs/48531343374) ([definido](../../.github/workflows/samples-ci.yml)) foi aprovado em 60 tarefas em `main` na submissão `7977ad14`; uma tarefa condicional foi ignorada. Inclui Rust, Java, JavaScript e TypeScript, .NET e Python. Algumas tarefas são conjuntos de testes partilhados que abrangem vários exemplos. As alterações posteriores são validadas nos respetivos pedidos de pull.
- **O que as verificações não comprovam:** Executam compilações e testes offline. Não executam todos os excertos de código das lições nem testam fornecedores de modelos ou serviços na nuvem em funcionamento, fluxos de início de sessão ou ferramentas gráficas. Consulte os pré-requisitos de cada lição para ver os passos que exigem contas ou recursos próprios.
- **Detalhes e histórico:** O [registo de alterações](./changelog.md) enumera as alterações ao currículo por data. O [relatório de remediação](./REMEDIATION_REPORT.md) regista o âmbito da verificação e as lacunas ainda existentes, e o [relatório de auditoria](./AUDIT_REPORT.md) corresponde à referência histórica de 2 de dezembro.
- **Traduções:** Apenas os ficheiros em inglês são atualizados manualmente. As cópias traduzidas são geradas e poderão não refletir as alterações recentes feitas à versão inglesa.

## O seu percurso de aprendizagem

Siga estas etapas pela ordem apresentada ou utilize a tabela do currículo para escolher um tema.

1. **Compreender:** Comece pela [introdução](./00-Introduction/README.md) e pelos [conceitos fundamentais](./01-CoreConcepts/README.md).
2. **Construir:** Crie um [primeiro servidor](./03-GettingStarted/01-first-server/README.md), [cliente](./03-GettingStarted/02-client/README.md), e um [cliente LLM](./03-GettingStarted/03-llm-client/README.md). Explore depois o [VS Code](./03-GettingStarted/04-vscode/README.md), [stdio](./03-GettingStarted/05-stdio-server/README.md), [HTTP em fluxo contínuo](./03-GettingStarted/06-http-streaming/README.md), e o [Inspector](./03-GettingStarted/13-mcp-inspector/README.md). Opcionalmente, experimente o [Foundry Toolkit](./03-GettingStarted/07-aitk/README.md) e outros [anfitriões MCP](./03-GettingStarted/12-mcp-hosts/README.md).
3. **Proteger:** Estude [a segurança](./02-Security/README.md), [a autenticação simples](./03-GettingStarted/11-simple-auth/README.md), [o OAuth](./05-AdvancedTopics/mcp-oauth2-demo/README.md), e o [Microsoft Entra ID](./05-AdvancedTopics/mcp-security-entra/README.md).
4. **Aplicar:** Explore [os testes](./03-GettingStarted/08-testing/README.md), [a implementação](./03-GettingStarted/09-deployment/README.md), [a implementação prática](./04-PracticalImplementation/README.md), [as melhores práticas](./08-BestPractices/README.md), e [os estudos de caso](./09-CaseStudy/README.md).
5. **Ir mais longe:** Escolha entre os restantes [temas avançados](./05-AdvancedTopics/README.md), [contributos da comunidade](./06-CommunityContributions/README.md), [lições de adoção antecipada](./07-LessonsfromEarlyAdoption/README.md), [workshop](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md), [laboratórios de bases de dados](./11-MCPServerHandsOnLabs/README.md), e [ferramentas](./12-tooling/README.md). Opcionalmente, explore a [utilização avançada do servidor](./03-GettingStarted/10-advanced/README.md), [elicitação MRTR](./05-AdvancedTopics/mcp-protocol-features/README.md), e as [MCP Apps](./03-GettingStarted/15-mcp-apps/README.md).

## Currículo completo

Os tempos são estimativas aproximadas para planeamento, não durações medidas, e não incluem configuração, transferências ou aprovisionamento da nuvem. Os índices servem para navegação e não representam lições adicionais com duração própria. **Principiante** pressupõe que não tem experiência com MCP; **intermédio** pressupõe que sabe criar uma ferramenta local; **avançado** pressupõe que sabe proteger e testar uma. Cada lição ligada indica os seus próprios pré-requisitos.

| Módulo | Tema | Descrição | Ligação | Nível | Tempo estimado |
|--------|-------|-------------|------|-------|----------------|
| 00 | Introdução ao MCP | Visão geral do Protocolo de Contexto do Modelo e da sua importância nos fluxos de IA | [Ler mais](./00-Introduction/README.md) | Principiante | 20–40 min |
| 0.1 | Glossário do MCP | Definições em linguagem simples de anfitriões, clientes, servidores, descoberta, autorização e outros termos fundamentais | [Glossário](./00-Introduction/glossary.md) | Principiante | Referência |
| 01 | Conceitos fundamentais explicados | Exploração aprofundada dos conceitos fundamentais do MCP | [Ler mais](./01-CoreConcepts/README.md) | Principiante | 20–40 min |
| 1.1 | O que mudou no MCP (2026-07-28) | Protocolo sem estado, estrutura de extensões e funcionalidades descontinuadas na especificação atual | [Guia](./01-CoreConcepts/mcp-2026-07-28.md) | Principiante | 20–40 min |
| 02 | Segurança no MCP | Ameaças à segurança e melhores práticas; as listas de verificação empresariais são opcionais | [Ler mais](./02-Security/README.md) | Principiante | 20–40 min |
| 2.1 | Autorização CIMD e DCR | Compare o registo CIMD preferencial com a alternativa DCR descontinuada utilizando um servidor MCP protegido | [Exemplo](./02-Security/samples/cimd-dcr-auth/README.md) | Avançado | 60–120 min |
| 03 | Introdução ao MCP | Configuração do ambiente, servidores básicos/clientes, integração | [Ler mais](./03-GettingStarted/README.md) | Principiante | Navegação |
| 3.1 | Primeiro servidor | Crie o seu primeiro servidor MCP | [Guia](./03-GettingStarted/01-first-server/README.md) | Principiante | 45–90 min |
| 3.2 | Primeiro cliente | Desenvolva um cliente MCP básico | [Guia](./03-GettingStarted/02-client/README.md) | Principiante | 45–90 min |
| 3.3 | Cliente com LLM | Integre modelos de linguagem de grande dimensão | [Guia](./03-GettingStarted/03-llm-client/README.md) | Principiante | 45–90 min |
| 3.4 | Integração com o VS Code | Utilize servidores MCP no VS Code | [Guia](./03-GettingStarted/04-vscode/README.md) | Principiante | 45–90 min |
| 3.5 | Servidor stdio | Crie servidores utilizando o transporte stdio | [Guia](./03-GettingStarted/05-stdio-server/README.md) | Principiante | 45–90 min |
| 3.6 | HTTP em fluxo contínuo | Implemente HTTP em fluxo contínuo no MCP | [Guia](./03-GettingStarted/06-http-streaming/README.md) | Principiante | 45–90 min |
| 3.7 | Microsoft Foundry Toolkit | Utilize o Microsoft Foundry Toolkit com MCP | [Guia](./03-GettingStarted/07-aitk/README.md) | Principiante | 45–90 min |
| 3.8 | Testes | Teste a implementação do seu servidor MCP | [Guia](./03-GettingStarted/08-testing/README.md) | Intermédio | 45–90 min |
| 3.9 | Implementação | Implemente servidores MCP em produção | [Guia](./03-GettingStarted/09-deployment/README.md) | Intermédio | 60–120 min |
| 3.10 | Utilização avançada do servidor | Utilize servidores avançados para tirar partido de funcionalidades avançadas e melhorar a arquitetura | [Guia](./03-GettingStarted/10-advanced/README.md) | Avançado | 60–120 min |
| 3.11 | Autenticação simples | Um capítulo que apresenta a autenticação desde o início e o RBAC | [Guia](./03-GettingStarted/11-simple-auth/README.md) | Intermédio | 60–120 min |
| 3.12 | Anfitriões MCP | Configure o Claude Desktop, o Cursor, o Cline e outros anfitriões MCP | [Guia](./03-GettingStarted/12-mcp-hosts/README.md) | Principiante | 45–90 min |
| 3.13 | MCP Inspector | Depure e teste servidores MCP com a ferramenta Inspector | [Guia](./03-GettingStarted/13-mcp-inspector/README.md) | Principiante | 30–45 min |
| 3.14 | Perguntar a um utilizador ou a um modelo (movido) | Mantido para marcadores antigos: perguntar a um utilizador em 3.18, perguntar a um modelo em 5.6 ou 3.3 | [Para onde ir agora](./03-GettingStarted/14-sampling/README.md) | Referência | 5 min |
| 3.15 | MCP Apps | Crie MCP Apps | [Guia](./03-GettingStarted/15-mcp-apps/README.md) | Avançado | 60–120 min |
| 3.16 | O que é o Foundry Toolbox? | **Opcional – requer a nuvem.** Apresente as ferramentas numa caixa de ferramentas do Microsoft Foundry com o MCP Inspector e Python; requer Azure (recursos pagos) | [Guia](./03-GettingStarted/16-foundry-toolbox/README.md) | Intermédio | 30–45 min |
| 3.17 | Pedidos sem estado e identificadores explícitos | Descoberta, metadados, cestos associados ao chamador e duas réplicas por trás de encaminhamento round-robin; Python, TypeScript, C#, além de implementações da troca principal em Java e Rust | [Guia](./03-GettingStarted/17-stateless-core/README.md) | Intermédio | 45–60 min |
| 3.18 | Introdução de dados do utilizador em várias interações | Solicitação de informações, consentimento explícito, estado de continuação protegido e novas tentativas seguras; o modo URL solicita dados no browser sem expor credenciais; Python, TypeScript, C#, além de um cliente Java com paridade no modo URL | [Guia](./03-GettingStarted/18-multi-round-trip/README.md) | Intermédio | 45–60 min |
| 3.19 | Subscrições e eventos de alteração | Detete alterações, confirme a receção, filtre, volte a subscrever após a interrupção de uma transmissão e elimine duplicados nas novas tentativas com uma chave de operação; Python | [Guia](./03-GettingStarted/19-subscriptions/README.md) | Intermédio | 30–45 min |
| 3.20 | Migrar um peer de novembro | Sondar peers antigos e novos, recorrer à alternativa apenas quando permitido e nunca perante um erro de autorização, e comprovar qual revisão foi executada através de um rastreio de rede; laboratório Python com cartões de migração para Python, TypeScript, C#, Java e Rust | [Guia](./03-GettingStarted/20-migrate-legacy-peer/README.md) | Avançado | 60–75 min |
| 04 | Implementação prática | SDKs, depuração, testes, modelos de prompts reutilizáveis | [Ler mais](./04-PracticalImplementation/README.md) | Intermédio | 60–120 min |
| 4.1 | Paginação | Gerir grandes conjuntos de resultados com paginação baseada em cursores | [Guia](./04-PracticalImplementation/pagination/README.md) | Intermédio | 45–90 min |
| 4.2 | Armazenamento em cache | Armazene um catálogo em cache sem partilhar os dados de um inquilino: `ttlMs`, `cacheScope`, caches privados por contexto de autorização e invalidação quando há alterações | [Guia](./04-PracticalImplementation/caching/README.md) | Intermédio | 30–45 min |
| 05 | Tópicos avançados de MCP | IA multimodal, escalabilidade, utilização empresarial | [Ler mais](./05-AdvancedTopics/README.md) | Avançado | Navegação |
| 5.1 | Integração com Azure | Integração do MCP com o Azure | [Guia](./05-AdvancedTopics/mcp-integration/README.md) | Avançado | 60–120 min |
| 5.2 | Multimodalidade | Trabalhar com várias modalidades | [Guia](./05-AdvancedTopics/mcp-multi-modality/README.md) | Avançado | 60–120 min |
| 5.3 | Demonstração de OAuth2 | Implementar autenticação OAuth2 | [Guia](./05-AdvancedTopics/mcp-oauth2-demo/README.md) | Intermédio | 60–120 min |
| 5.4 | Contexto explícito | Utilize argumentos, URIs de recursos e identificadores emitidos pelo servidor; Roots, uma funcionalidade legada, está obsoleta no MCP `2026-07-28` | [Guia](./05-AdvancedTopics/mcp-root-contexts/README.md) | Avançado | 60–120 min |
| 5.5 | Encaminhamento | Estratégias de encaminhamento MCP | [Guia](./05-AdvancedTopics/mcp-routing/README.md) | Avançado | 60–120 min |
| 5.6 | Chamar um modelo diretamente | Gere conteúdo diretamente com um fornecedor de modelos, com limites de custos e consentimento separado; Sampling, uma funcionalidade legada, está obsoleta no MCP `2026-07-28` | [Guia](./05-AdvancedTopics/mcp-sampling/README.md) | Avançado | 60–120 min |
| 5.7 | Escalabilidade | Escalar implementações MCP | [Guia](./05-AdvancedTopics/mcp-scaling/README.md) | Avançado | 60–120 min |
| 5.8 | Segurança | Considerações avançadas de segurança | [Guia](./05-AdvancedTopics/mcp-security/README.md) | Avançado | 60–120 min |
| 5.9 | Pesquisa na Web | Implementar capacidades de pesquisa na Web | [Guia](./05-AdvancedTopics/web-search-mcp/README.md) | Avançado | 60–120 min |
| 5.10 | Transmissão em tempo real | Criar funcionalidades de transmissão em tempo real | [Guia](./05-AdvancedTopics/mcp-realtimestreaming/README.md) | Avançado | 60–120 min |
| 5.11 | Pesquisa em tempo real | Implementar pesquisa em tempo real | [Guia](./05-AdvancedTopics/mcp-realtimesearch/README.md) | Avançado | 60–120 min |
| 5.12 | Autenticação do Entra ID | Autenticação com o Microsoft Entra ID | [Guia](./05-AdvancedTopics/mcp-security-entra/README.md) | Intermédio | 60–120 min |
| 5.13 | Integração com o Foundry | Integrar com o Microsoft Foundry | [Guia](./05-AdvancedTopics/mcp-foundry-agent-integration/README.md) | Avançado | 60–120 min |
| 5.14 | Engenharia de contexto | Técnicas para uma engenharia de contexto eficaz | [Guia](./05-AdvancedTopics/mcp-contextengineering/README.md) | Avançado | 60–120 min |
| 5.15 | Transporte MCP personalizado | Implementações de transporte personalizado | [Guia](./05-AdvancedTopics/mcp-transport/README.md) | Avançado | 60–120 min |
| 5.16 | Funcionalidades do protocolo | Notificações de progresso, cancelamento, modelos de recursos | [Guia](./05-AdvancedTopics/mcp-protocol-features/README.md) | Avançado | 60–120 min |
| 5.17 | Raciocínio adversarial multiagente | Dois agentes defendem perspetivas opostas com ferramentas MCP partilhadas, avaliados por um agente juiz | [Guia](./05-AdvancedTopics/mcp-adversarial-agents/README.md) | Avançado | 60–120 min |
| 5.18 | Agente alojado com Foundry Toolbox | **Opcional – requer cloud.** Agente alojado em Python ou .NET que utiliza uma caixa de ferramentas Foundry, com verificação de aprovação do lado do chamador, fixação de versões e pesquisa de ferramentas; requer Azure (recursos pagos) | [Guia](./05-AdvancedTopics/mcp-foundry-toolbox/README.md) | Avançado | 60–90 min |
| 5.19 | Extensões beta | **Opcional.** Compare Skills, Server Cards e Events por fase do ciclo de vida; execute localmente uma configuração de Events em modo de consulta periódica | [Guia](./05-AdvancedTopics/mcp-beta-extensions/README.md) | Avançado | 45–60 min |
| 5.20 | Extensão Tasks | Devolva uma tarefa, não uma promessa: ative-a, consulte o estado, forneça dados, cancele-a e retome-a após um reinício (Extensão beta); Python, C# | [Guia](./05-AdvancedTopics/mcp-tasks/README.md) | Avançado | 60–75 min |
| 5.21 | Política do gateway | Autorize o pedido que o gateway encaminha efetivamente: verifique o encaminhamento e os `Mcp-Param-*` cabeçalhos em relação ao corpo, autorize com base no token, aumente os âmbitos de autorização, propague o contexto de rastreio W3C e repita em segurança as escritas perdidas; Python, TypeScript; política APIM opcional | [Guia](./05-AdvancedTopics/mcp-gateway-policy/README.md) | Avançado | 75–90 min |
| 5.22 | Autenticação empresarial (opcional) | Quem emitiu este token e para quem? Compare a delegação de utilizadores e as credenciais de cliente (M2M) e a troca Enterprise-Managed Authorization ID-JAG por emissor e audiência, utilizando apenas emissores locais; Python, TypeScript | [Guia](./05-AdvancedTopics/mcp-enterprise-auth/README.md) | Avançado | 60–90 min |
| 06 | Contribuições da comunidade | Como contribuir para o ecossistema MCP | [Guia](./06-CommunityContributions/README.md) | Intermédio | 20–40 min |
| 6.1 | Descoberta não é o mesmo que confiança | Valide uma entrada de registo, fixe as definições das ferramentas e mantenha a descoberta separada das permissões | [Guia](./06-CommunityContributions/discover-vs-trust/README.md) | Intermédio | 45–60 min |
| 07 | Perspetivas da adoção inicial | Histórias de implementação no mundo real | [Guia](./07-LessonsfromEarlyAdoption/README.md) | Intermédio | 20–40 min |
| 7.1 | Servidores MCP da Microsoft | Explore exemplos de servidores MCP da Microsoft | [Guia](./07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md) | Intermédio | 20–40 min |
| 08 | Melhores práticas para MCP | Desempenho, tolerância a falhas, resiliência | [Guia](./08-BestPractices/README.md) | Intermédio | 20–40 min |
| 8.1 | Componentes auxiliares de fiabilidade | Explore padrões de fiabilidade | [Guia](./08-BestPractices/reliability-sidecars/README.md) | Intermédio | 60–120 min |
| 8.2 | Conceção de ferramentas | Conceba ferramentas que um modelo possa escolher e um cliente possa utilizar com confiança: resultados estruturados, limites de esquema, definições fixas | [Guia](./08-BestPractices/tool-design/README.md) | Intermédio | 60–90 min |
| 09 | Estudos de caso MCP | Exemplos de implementação prática | [Guia](./09-CaseStudy/README.md) | Intermédio | 20–40 min |
| 9.1 | Estudo de caso MCP sobre documentação | Explore um cenário de servidor de documentação | [Guia](./09-CaseStudy/docs-mcp/README.md) | Intermédio | 45–90 min |
| 10 | Oficina prática | Criar um servidor MCP com o Microsoft Foundry Toolkit | [Oficina](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md) | Intermédio | Navegação |
| 10.1 | Modelos e agentes | Explore modelos e agentes | [Laboratório 1](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab1/README.md) | Intermédio | 45–90 min |
| 10.2 | Agente de browser | Ligar um agente de browser | [Laboratório 2](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/README.md) | Intermédio | 45–90 min |
| 10.3 | Servidor meteorológico | Criar um servidor meteorológico | [Laboratório 3](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md) | Intermédio | 45–90 min |
| 10.4 | Fluxo de trabalho de desenvolvimento | Automatizar um fluxo de trabalho com Git e um editor | [Laboratório 4](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/README.md) | Intermédio | 45–90 min |
| 11 | Integração de servidores MCP com bases de dados | Percurso de aprendizagem prática abrangente, com 13 laboratórios, para integração com PostgreSQL | [Laboratórios](./11-MCPServerHandsOnLabs/README.md) | Avançado | Navegação |
| 11.1 | Introdução | Descrição geral do MCP com integração de bases de dados e um caso de utilização de análise de retalho | [Laboratório 00](./11-MCPServerHandsOnLabs/00-Introduction/README.md) | Avançado | 45–90 min cada |
| 11.2 | Arquitetura principal | Compreender a arquitetura do servidor MCP, as camadas da base de dados e os padrões de segurança | [Laboratório 01](./11-MCPServerHandsOnLabs/01-Architecture/README.md) | Avançado | 45–90 min cada |
| 11.3 | Segurança e vários inquilinos | Segurança ao nível das linhas, autenticação e acesso a dados de vários inquilinos | [Laboratório 02](./11-MCPServerHandsOnLabs/02-Security/README.md) | Avançado | 45–90 min cada |
| 11.4 | Configuração do ambiente | Configurar o ambiente de desenvolvimento, o Docker e os recursos do Azure | [Laboratório 03](./11-MCPServerHandsOnLabs/03-Setup/README.md) | Avançado | 45–90 min cada |
| 11.5 | Conceção da base de dados | Configuração do PostgreSQL, conceção do esquema de retalho e dados de exemplo | [Laboratório 04](./11-MCPServerHandsOnLabs/04-Database/README.md) | Avançado | 45–90 min cada |
| 11.6 | Implementação do servidor MCP | Criar um servidor com integração de bases de dados | [Laboratório 05](./11-MCPServerHandsOnLabs/05-MCP-Server/README.md) | Avançado | 45–90 min cada |
| 11.7 | Desenvolvimento de ferramentas | Criar ferramentas de consulta à base de dados e de introspeção do esquema | [Laboratório 06](./11-MCPServerHandsOnLabs/06-Tools/README.md) | Avançado | 45–90 min cada |
| 11.8 | Pesquisa semântica | Implementar embeddings vetoriais com o Azure OpenAI e o pgvector | [Laboratório 07](./11-MCPServerHandsOnLabs/07-Semantic-Search/README.md) | Avançado | 45–90 min cada |
| 11.9 | Testes e depuração | Estratégias de teste, ferramentas de depuração e abordagens de validação | [Laboratório 08](./11-MCPServerHandsOnLabs/08-Testing/README.md) | Avançado | 45–90 min cada |
| 11.10 | Integração com o VS Code | Configurar a integração MCP do VS Code e utilizar o AI Chat | [Laboratório 09](./11-MCPServerHandsOnLabs/09-VS-Code/README.md) | Avançado | 45–90 min cada |
| 11.11 | Estratégias de implementação | Implementação com Docker, Azure Container Apps e considerações de escalabilidade | [Laboratório 10](./11-MCPServerHandsOnLabs/10-Deployment/README.md) | Avançado | 45–90 min cada |
| 11.11a | Duas réplicas reais | **Opcional.** Execute a mesma chamada em dois processos de réplica com um armazenamento partilhado, reinicie um deles, volte a tentar em segurança e correlacione os rastreios; modelo do Azure opcional com orçamento limitado | [Guia](./11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | Avançado | 45–60 min |
| 11.12 | Monitorização | Application Insights, registo e monitorização do desempenho | [Laboratório 11](./11-MCPServerHandsOnLabs/11-Monitoring/README.md) | Avançado | 45–90 min cada |
| 11.13 | Melhores práticas | Otimização do desempenho, reforço da segurança e recomendações para produção | [Laboratório 12](./11-MCPServerHandsOnLabs/12-Best-Practices/README.md) | Avançado | 45–90 min cada |
| 12 | Ferramentas | Ligar servidores MCP a aplicações anfitriãs | [Guia](./12-tooling/README.md) | Intermédio | 20–40 min |
| 12.1 | Aplicação Copilot | Utilizar servidores MCP na aplicação Copilot | [Guia](./12-tooling/01-copilot-app/README.md) | Intermédio | 45–90 min |

## Projetos de código de exemplo

Escolha um exemplo de calculadora para começar e explore depois as implementações práticas.

### Exemplos básicos de calculadoras MCP

| Linguagem | Descrição | Ligação |
|----------|-------------|------|
| C# | Exemplo de servidor MCP | [Ver código](./03-GettingStarted/samples/csharp/README.md) |
| Java | Calculadora MCP | [Ver código](./03-GettingStarted/samples/java/calculator/README.md) |
| JavaScript | Demonstração de MCP | [Ver código](./03-GettingStarted/samples/javascript/README.md) |
| Python | Servidor MCP | [Ver código](./03-GettingStarted/samples/python/README.md) |
| TypeScript | Exemplo de MCP | [Ver código](./03-GettingStarted/samples/typescript/README.md) |
| Rust | Exemplo de MCP | [Ver código](./03-GettingStarted/samples/rust/README.md) |

### Implementações avançadas de MCP

| Linguagem | Descrição | Ligação |
|----------|-------------|------|
| C# | Exemplo avançado | [Ver código](./04-PracticalImplementation/samples/csharp/README.md) |
| Java com Spring | Exemplo de aplicação de contentor | [Ver código](./04-PracticalImplementation/samples/java/containerapp/README.md) |
| JavaScript | Exemplo avançado | [Ver código](./04-PracticalImplementation/samples/javascript/README.md) |
| Python | Implementação complexa | [Ver código](./04-PracticalImplementation/samples/python/README.md) |
| TypeScript | Exemplo de contentor | [Ver código](./04-PracticalImplementation/samples/typescript/README.md) |

## Contexto essencial

O MCP é um protocolo: um conjunto partilhado de regras para trocar informações. Um **anfitrião** é uma aplicação que gere as interações com um modelo e cria um **cliente** MCP para cada **servidor** MCP a que se liga. Cada cliente comunica com exatamente um servidor. Os servidores expõem capacidades como ferramentas, recursos e sugestões. O próprio modelo não é o cliente MCP.

## Ajuda e recursos

- Utilize o [guia de estudo](./study_guide.md) para consultar um mapa visual e percursos de aprendizagem sugeridos, o [glossário](./00-Introduction/glossary.md) para termos desconhecidos e o [registo de alterações](./changelog.md) para ver as atualizações do currículo.
- Junte-se ao [Discord do Microsoft Foundry](https://discord.gg/nTYy5BXMWG) para falar sobre MCP ou visite o [Fórum de Programadores do Microsoft Foundry](https://aka.ms/foundry/forum) para enviar comentários sobre produtos e comunicar erros.
- Explore a [documentação do MCP](https://modelcontextprotocol.io/) e a [comunidade MCP](https://modelcontextprotocol.io/community/communication).

### Suporte multilingue

#### Traduções mantidas com o [Co-op Translator](https://github.com/Azure/co-op-translator)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[Árabe](../ar/README.md) | [Bengali](../bn/README.md) | [Búlgaro](../bg/README.md) | [Birmanês (Mianmar)](../my/README.md) | [Chinês (Simplificado)](../zh-CN/README.md) | [Chinês (Tradicional, Hong Kong)](../zh-HK/README.md) | [Chinês (Tradicional, Macau)](../zh-MO/README.md) | [Chinês (Tradicional, Taiwan)](../zh-TW/README.md) | [Croata](../hr/README.md) | [Checo](../cs/README.md) | [Dinamarquês](../da/README.md) | [Neerlandês](../nl/README.md) | [Estónio](../et/README.md) | [Finlandês](../fi/README.md) | [Francês](../fr/README.md) | [Alemão](../de/README.md) | [Grego](../el/README.md) | [Hebraico](../he/README.md) | [Hindi](../hi/README.md) | [Húngaro](../hu/README.md) | [Indonésio](../id/README.md) | [Italiano](../it/README.md) | [Japonês](../ja/README.md) | [Canarês](../kn/README.md) | [Khmer](../km/README.md) | [Coreano](../ko/README.md) | [Lituano](../lt/README.md) | [Malaio](../ms/README.md) | [Malaiala](../ml/README.md) | [Marata](../mr/README.md) | [Nepalês](../ne/README.md) | [Pidgin nigeriano](../pcm/README.md) | [Norueguês](../no/README.md) | [Persa (Farsi)](../fa/README.md) | [Polaco](../pl/README.md) | [Português (Brasil)](../pt-BR/README.md) | [Português (Portugal)](./README.md) | [Punjabi (Gurmukhi)](../pa/README.md) | [Romeno](../ro/README.md) | [Russo](../ru/README.md) | [Sérvio (Cirílico)](../sr/README.md) | [Eslovaco](../sk/README.md) | [Esloveno](../sl/README.md) | [Espanhol](../es/README.md) | [Suaíli](../sw/README.md) | [Sueco](../sv/README.md) | [Tagalo (Filipino)](../tl/README.md) | [Tâmil](../ta/README.md) | [Telugu](../te/README.md) | [Tailandês](../th/README.md) | [Turco](../tr/README.md) | [Ucraniano](../uk/README.md) | [Urdu](../ur/README.md) | [Vietnamita](../vi/README.md)

> **Preferir clonar localmente?**
>
> Este repositório inclui traduções em mais de 50 idiomas, o que aumenta significativamente o tamanho da transferência. Para clonar sem as traduções, utilize o sparse checkout:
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
> Assim, terá tudo o que precisa para concluir o curso, com uma transferência muito mais rápida.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

## 🤝 Contribuir para a comunidade de aprendizagem

Este currículo torna-se melhor graças a contribuições de pessoas como tu! Quer esteja a corrigir um erro tipográfico, a sugerir uma explicação mais clara ou a adicionar um novo exemplo, a sua contribuição ajuda outras pessoas que estão a começar a ter sucesso.

Obrigado ao Microsoft Valued Professional [Shivam Goyal](https://www.linkedin.com/in/shivam2003/) por contribuir com exemplos de código.

O processo de contribuição foi concebido para ser acolhedor e dar apoio. A maioria das contribuições exige um Acordo de Licença de Contribuidor (CLA), mas as ferramentas automatizadas irão orientá-lo ao longo do processo de forma simples.

## 📜 Aprendizagem de código aberto

Todo este currículo está disponível ao abrigo da licença MIT [LICENÇA](../../LICENSE), o que significa que pode utilizá-lo, modificá-lo e partilhá-lo livremente. Isto apoia a nossa missão de tornar os conhecimentos sobre MCP acessíveis a programadores de todo o mundo.
## 🤝 Diretrizes para contribuições

Este projeto acolhe contribuições e sugestões. A maioria das contribuições exige que aceite um
Acordo de Licença de Contribuidor (CLA) declarando que tem o direito de nos conceder, e que efetivamente nos concede,
os direitos de utilizar a sua contribuição. Para obter mais informações, visite <https://cla.opensource.microsoft.com>.

Quando submeter um pedido de pull, um bot do CLA determinará automaticamente se precisa de fornecer
um CLA e tratará adequadamente do PR (por exemplo, verificação de estado, comentário). Basta seguir as instruções
fornecidas pelo bot. Só terá de o fazer uma vez em todos os repositórios que utilizem o nosso CLA.

Este projeto adotou o [Código de Conduta de Código Aberto da Microsoft](https://opensource.microsoft.com/codeofconduct/).
Para obter mais informações, consulte as [perguntas frequentes sobre o Código de Conduta](https://opensource.microsoft.com/codeofconduct/faq/) ou
contacte [opencode@microsoft.com](mailto:opencode@microsoft.com) se tiver outras perguntas ou comentários.

---

*Pronto para começar a sua jornada com MCP? Comece pelo [Módulo 00 - Introdução ao MCP](./00-Introduction/README.md) e dê os primeiros passos no mundo do desenvolvimento com o Model Context Protocol!*



## 🎒 Outros cursos
A nossa equipa cria outros cursos! Explore:

<!-- CO-OP TRANSLATOR OTHER COURSES START -->
### LangChain
[![LangChain4j para principiantes](https://img.shields.io/badge/LangChain4j%20for%20Beginners-22C55E?style=for-the-badge&&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchain4j-for-beginners)
[![LangChain.js para principiantes](https://img.shields.io/badge/LangChain.js%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchainjs-for-beginners?WT.mc_id=m365-94501-dwahlin)
[![LangChain para principiantes](https://img.shields.io/badge/LangChain%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://github.com/microsoft/langchain-for-beginners?WT.mc_id=m365-94501-dwahlin)
---

### Azure / Edge / MCP / Agentes
[![AZD para principiantes](https://img.shields.io/badge/AZD%20for%20Beginners-0078D4?style=for-the-badge&labelColor=E5E7EB&color=0078D4)](https://github.com/microsoft/AZD-for-beginners?WT.mc_id=academic-105485-koreyst)
[![IA Edge para principiantes](https://img.shields.io/badge/Edge%20AI%20for%20Beginners-00B8E4?style=for-the-badge&labelColor=E5E7EB&color=00B8E4)](https://github.com/microsoft/edgeai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![MCP para principiantes](https://img.shields.io/badge/MCP%20for%20Beginners-009688?style=for-the-badge&labelColor=E5E7EB&color=009688)](https://github.com/microsoft/mcp-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Agentes de IA para principiantes](https://img.shields.io/badge/AI%20Agents%20for%20Beginners-00C49A?style=for-the-badge&labelColor=E5E7EB&color=00C49A)](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Série sobre IA generativa
[![IA generativa para principiantes](https://img.shields.io/badge/Generative%20AI%20for%20Beginners-8B5CF6?style=for-the-badge&labelColor=E5E7EB&color=8B5CF6)](https://github.com/microsoft/generative-ai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![IA generativa (.NET)](https://img.shields.io/badge/Generative%20AI%20(.NET)-9333EA?style=for-the-badge&labelColor=E5E7EB&color=9333EA)](https://github.com/microsoft/Generative-AI-for-beginners-dotnet?WT.mc_id=academic-105485-koreyst)
[![IA generativa (Java)](https://img.shields.io/badge/Generative%20AI%20(Java)-C084FC?style=for-the-badge&labelColor=E5E7EB&color=C084FC)](https://github.com/microsoft/generative-ai-for-beginners-java?WT.mc_id=academic-105485-koreyst)
[![IA generativa (JavaScript)](https://img.shields.io/badge/Generative%20AI%20(JavaScript)-E879F9?style=for-the-badge&labelColor=E5E7EB&color=E879F9)](https://github.com/microsoft/generative-ai-with-javascript?WT.mc_id=academic-105485-koreyst)

---
 
### Aprendizagem fundamental
[![Aprendizagem automática para principiantes](https://img.shields.io/badge/ML%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=22C55E)](https://aka.ms/ml-beginners?WT.mc_id=academic-105485-koreyst)
[![Ciência de dados para principiantes](https://img.shields.io/badge/Data%20Science%20for%20Beginners-84CC16?style=for-the-badge&labelColor=E5E7EB&color=84CC16)](https://aka.ms/datascience-beginners?WT.mc_id=academic-105485-koreyst)
[![IA para principiantes](https://img.shields.io/badge/AI%20for%20Beginners-A3E635?style=for-the-badge&labelColor=E5E7EB&color=A3E635)](https://aka.ms/ai-beginners?WT.mc_id=academic-105485-koreyst)
[![Cibersegurança para principiantes](https://img.shields.io/badge/Cybersecurity%20for%20Beginners-F97316?style=for-the-badge&labelColor=E5E7EB&color=F97316)](https://github.com/microsoft/Security-101?WT.mc_id=academic-96948-sayoung)
[![Desenvolvimento Web para principiantes](https://img.shields.io/badge/Web%20Dev%20for%20Beginners-EC4899?style=for-the-badge&labelColor=E5E7EB&color=EC4899)](https://aka.ms/webdev-beginners?WT.mc_id=academic-105485-koreyst)
[![IoT para principiantes](https://img.shields.io/badge/IoT%20for%20Beginners-14B8A6?style=for-the-badge&labelColor=E5E7EB&color=14B8A6)](https://aka.ms/iot-beginners?WT.mc_id=academic-105485-koreyst)
[![Desenvolvimento XR para principiantes](https://img.shields.io/badge/XR%20Development%20for%20Beginners-38BDF8?style=for-the-badge&labelColor=E5E7EB&color=38BDF8)](https://github.com/microsoft/xr-development-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Série Copilot
[![Copilot para programação em par com IA](https://img.shields.io/badge/Copilot%20for%20AI%20Paired%20Programming-FACC15?style=for-the-badge&labelColor=E5E7EB&color=FACC15)](https://aka.ms/GitHubCopilotAI?WT.mc_id=academic-105485-koreyst)
[![Copilot para C#/.NET](https://img.shields.io/badge/Copilot%20for%20C%23/.NET-FBBF24?style=for-the-badge&labelColor=E5E7EB&color=FBBF24)](https://github.com/microsoft/mastering-github-copilot-for-dotnet-csharp-developers?WT.mc_id=academic-105485-koreyst)
[![Aventura Copilot](https://img.shields.io/badge/Copilot%20Adventure-FDE68A?style=for-the-badge&labelColor=E5E7EB&color=FDE68A)](https://github.com/microsoft/CopilotAdventures?WT.mc_id=academic-105485-koreyst)
<!-- CO-OP TRANSLATOR OTHER COURSES END -->

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->