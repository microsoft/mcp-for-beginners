# Glossário MCP

Utilize este glossário quando não conhecer um termo e, em seguida, regresse ao
[guia de estudo](../study_guide.md) ou à [introdução](./README.md).
As definições descrevem o MCP, não a interface de uma aplicação anfitriã específica.
As três últimas entradas designam produtos Microsoft Foundry e um padrão do curso.

Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
As referências ao protocolo abaixo foram verificadas em 3 de dezembro de 2026.

## Encontrar um termo

[MCP](#model-context-protocol-mcp), [Aplicação anfitriã](#host), [Cliente](#client),
[Servidor](#server), [LLM](#large-language-model-llm), [Agente](#agent),
[Ferramenta](#tool), [Recurso](#resource), [Prompt](#prompt),
[Contexto](#context), [Transporte](#transport), [stdio](#stdio),
[HTTP transmissível](#streamable-http), [SSE](#server-sent-events-sse),
[JSON-RPC](#json-rpc), [Esquema](#schema), [SDK](#software-development-kit-sdk),
[Descoberta](#discovery), [Capacidade](#capability),
[Metadados do pedido](#request-metadata), [Tipo de resultado](#result-type),
[Sem estado](#stateless), [Solicitação de informação](#elicitation),
[MRTR](#multi-round-trip-requests-mrtr), [Extensão](#extension),
[Tarefa](#task), [Autenticação](#authentication),
[Autorização](#authorization), [OAuth](#oauth), [Token](#access-token),
[Âmbito](#scope), [PKCE](#proof-key-for-code-exchange-pkce),
[JWT](#json-web-token-jwt), [CIMD](#client-id-metadata-document-cimd),
[DCR](#dynamic-client-registration-dcr),
[Injeção de prompt](#prompt-injection), [Anotação de ferramenta](#tool-annotation),
[Paginação](#pagination), [RAG](#retrieval-augmented-generation-rag),
[Incorporação](#embedding), [Raízes](#roots), [Amostragem](#sampling),
[Foundry Toolkit](#foundry-toolkit), [Foundry Toolbox](#foundry-toolbox),
[Ponte MCP](#mcp-bridge)

## Model Context Protocol (MCP)

Um protocolo aberto para trocar contexto e invocar capacidades entre
aplicações e servidores. O MCP normaliza a fronteira entre cliente e/servidor, não a
API utilizada para chamar um modelo. Comece pela [introdução](./README.md).

## Aplicação anfitriã

A aplicação que coordena a interface de utilizador, o acesso ao modelo, as permissões
e os clientes MCP. Por exemplo, um editor pode ser uma aplicação anfitriã. A aplicação anfitriã decide se
deve enviar uma chamada de ferramenta proposta pelo modelo; o próprio modelo não é o cliente MCP.

## Cliente

Um componente do protocolo criado por uma aplicação anfitriã para comunicar com um servidor MCP.
Uma aplicação anfitriã pode gerir vários clientes, cada um associado a um servidor diferente.
Saiba mais sobre a distinção nos [conceitos fundamentais](../01-CoreConcepts/README.md).

## Servidor

Um processo local ou serviço remoto que expõe capacidades MCP, como ferramentas,
recursos e prompts. Um servidor de calculadora pode disponibilizar uma `add` ferramenta sem
executar um LLM. Experimente o [primeiro servidor](../03-GettingStarted/01-first-server/README.md).

## Modelo de linguagem de grande dimensão (LLM)

Um modelo que processa e gera linguagem. Uma aplicação pode fornecer a um LLM
descrições de ferramentas e pedir-lhe que proponha chamadas. A aplicação continua a controlar
a execução e os resultados que são partilhados com o modelo.

## Agente

Um fluxo de trabalho de aplicação que utiliza um modelo para ajudar a escolher ações com vista a um objetivo.
Um agente pode utilizar ferramentas MCP, mas o MCP não define o seu ciclo de planeamento nem
lhe concede automaticamente autorização para agir.

## Ferramenta

Uma operação com um nome que um cliente pode invocar com argumentos estruturados, como
`add(a, b)` ou uma pesquisa de documentos. As ferramentas podem ter efeitos secundários. Um esquema de entrada
descreve os argumentos válidos; não estabelece autorização para os executar.

## Recurso

Dados expostos por um servidor através de um URI, como um documento ou esquema de base de dados.
Um modelo de recurso descreve uma família de URIs com parâmetros. Conhecer um
URI de recurso não concede acesso ao respetivo conteúdo.

## Prompt

Na utilização comum de IA, dados de entrada ou instruções fornecidos a um modelo. Um **prompt MCP**
é um modelo de mensagem reutilizável, fornecido por um servidor, que um cliente pode obter,
opcionalmente com argumentos. Obter um prompt não chama, por si só, um modelo.
Compare [ferramentas, recursos e prompts](../04-PracticalImplementation/README.md).

## Contexto

Informação fornecida para ajudar um modelo ou uma aplicação a executar uma tarefa, como um
excerto de documento ou resultado de ferramenta. O contexto não é automaticamente fiável e
não prevalece sobre as permissões. Explore o
[contexto explícito](../05-AdvancedTopics/mcp-root-contexts/README.md).

## Transporte

O mecanismo que transporta mensagens do protocolo. O MCP define as ligações stdio e HTTP
transmissível; ambas transportam a mesma semântica de mensagens fundamentais. Consulte a
[descrição geral oficial dos transportes](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports).

## stdio

Entrada padrão e saída padrão, utilizadas para trocar mensagens com um subprocesso
iniciado pelo cliente. Envie os registos de diagnóstico para o erro padrão (`stderr`),
e não para a saída padrão do protocolo (`stdout`). Experimente a
[lição sobre stdio](../03-GettingStarted/05-stdio-server/README.md).

## HTTP transmissível

O transporte HTTP padrão para MCP. Cada mensagem é um pedido HTTP POST para um
ponto de acesso MCP; uma resposta pode ser JSON ou um fluxo SSE associado ao pedido. Não
exige uma sessão de protocolo MCP. Experimente o
[fluxo HTTP](../03-GettingStarted/06-http-streaming/README.md).

## Eventos enviados pelo servidor (SSE)

Um formato de resposta HTTP para transmitir eventos de um servidor. O HTTP transmissível
pode utilizar o enquadramento SSE; não é o mesmo que o transporte HTTP+SSE obsoleto.
Uma resposta SSE não prova que um modelo esteja a transmitir texto gerado.

## JSON-RPC

Um formato de mensagem estruturado para pedidos, respostas, erros e notificações.
O MCP utiliza JSON-RPC 2.0. Um pedido tem um ID para que a respetiva resposta possa ser associada; uma
notificação não solicita uma resposta.

## Esquema

Uma descrição legível por máquina de uma estrutura de dados. Os esquemas de entrada de ferramentas utilizam
JSON Schema para descrever argumentos, como propriedades obrigatórias e tipos numéricos.
A validação verifica a estrutura, não se uma operação está autorizada.

## Kit de desenvolvimento de software (SDK)

Uma biblioteca e ferramentas de apoio para implementar um cliente ou servidor numa
linguagem de programação. As versões dos pacotes SDK e as revisões da especificação MCP
são identificadores diferentes. Verifique as dependências do exemplo e a revisão do
protocolo suportada separadamente em [Introdução](../03-GettingStarted/README.md).

## Descoberta

Encontrar as versões e capacidades que um servidor anuncia através da
`server/discover`. A descoberta não é autenticação, e o suporte anunciado não constitui
autorização para invocar uma ferramenta. Consulte a
[descoberta de servidores](https://modelcontextprotocol.io/specification/2026-07-28/server/discover).

## Capacidade

Uma declaração de que um cliente ou servidor suporta uma funcionalidade. Os clientes incluem as suas
capacidades em cada pedido; os servidores anunciam as suas através da descoberta.
Uma funcionalidade opcional exige o suporte aplicável de ambas as partes.
Consulte a [arquitetura oficial](https://modelcontextprotocol.io/specification/2026-07-28/architecture).

## Metadados do pedido

Informação do protocolo transportada nos `_meta` campos de um pedido, incluindo a sua
versão e as capacidades do cliente. O HTTP transmissível também replica campos selecionados
nos cabeçalhos. Os metadados não provam a identidade do autor do pedido.

## Tipo de resultado

O campo `resultType` que identifica o tipo de resultado de protocolo bem-sucedido,
como `complete` ou `input_required`. Um erro JSON-RPC é uma resposta de erro
separada, não um resultado bem-sucedido. Saiba mais na
[lição sobre funcionalidades do protocolo](../05-AdvancedTopics/mcp-protocol-features/README.md).

## Sem estado

Cada pedido de protocolo é autónomo, em vez de depender de uma negociação de inicialização
anterior ou de uma sessão de protocolo. As aplicações podem, ainda assim, gerir
o estado explicitamente, por exemplo, através de identificadores autorizados. Não ter estado
não significa que todas as operações possam ser repetidas ou que seja seguro repeti-las.

## Solicitação de informação

Uma forma de um servidor pedir informações adicionais ao utilizador como parte de uma resposta.
A aplicação anfitriã apresenta o pedido e recolhe as informações aprovadas. No protocolo
atual, isto utiliza o padrão MRTR, não uma chamada de retorno não solicitada do servidor.

## Pedidos com várias interações (MRTR)

Um padrão em que um servidor devolve `input_required`, o cliente obtém as
informações solicitadas e o cliente repete a operação com respostas às informações
e o estado opaco do pedido. O novo pedido continua a ter de ser autorizado.
Consulte a [definição oficial de MRTR](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr).

## Extensão

Uma adição opcional ao MCP que exige suporte explícito para a capacidade.
As extensões não estão automaticamente disponíveis em todas as aplicações anfitriãs ou servidores.
Alguns exemplos são Tasks e MCP Apps; consulte a
[visão geral da especificação](https://modelcontextprotocol.io/specification/2026-07-28).

## Tarefa

Na extensão opcional Tasks, uma operação de longa duração representada por um
identificador que um cliente pode utilizar para verificar o progresso e obter um resultado.
Não é o mesmo que uma chamada de ferramenta comum ou um exercício do curso.
Leia os [conceitos fundamentais](../01-CoreConcepts/README.md) antes de utilizar a extensão.

## Autenticação

Estabelecer quem ou o que está a fazer um pedido. Por exemplo, validar uma credencial
pode estabelecer a identidade de quem faz o pedido. Isto é diferente de decidir
quais as operações específicas que essa identidade pode executar.

## Autorização

Decidir a que recursos ou ações pode aceder um autor de pedido autenticado. Aplique-a a cada
operação e recurso solicitado, não apenas no momento da ligação.
Comece pela [segurança do MCP](../02-Security/README.md).

## OAuth

Uma estrutura para acesso delegado através de tokens de acesso. No fluxo de
autorização HTTP do MCP, o servidor MCP é um servidor de recursos protegidos e o cliente MCP
obtém tokens de um servidor de autorização. O OAuth, por si só, não é um protocolo de
início de sessão do utilizador; o OpenID Connect acrescenta uma camada de identidade.
Consulte [a autorização MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
e o [exercício de OAuth](../05-AdvancedTopics/mcp-oauth2-demo/README.md).

## Token de acesso

Uma credencial apresentada a um serviço protegido. Um servidor tem de validar o
token, incluindo o emissor, o público-alvo, a validade e as permissões aplicáveis.
Nunca registe tokens em logs nem reencaminhe como atalho um token destinado a um serviço para
outro serviço.

## Âmbito

Uma permissão nomeada solicitada ou concedida através de um fluxo de autorização.
Um âmbito limita o acesso; não substitui as verificações dos dados ou da
operação específica. Solicite apenas as permissões necessárias.

## Chave de prova para troca de código (PKCE)

Uma proteção OAuth que associa uma troca de código de autorização a um segredo
gerado pelo cliente, denominado verificador de código. O pedido de autorização envia
um desafio derivado; o pedido de token comprova o conhecimento do verificador.
A autorização MCP utiliza o método de desafio S256.

## JSON Web Token (JWT)

Um formato para representar declarações, frequentemente utilizado para tokens de acesso. Um JWT assinado
não é fiável apenas por poder ser descodificado: verifique a assinatura, o emissor,
o público-alvo, a validade e as permissões aplicáveis antes de o aceitar.
Consulte a [autenticação simples](../03-GettingStarted/11-simple-auth/README.md).

## Documento de metadados de ID de cliente (CIMD)

Um documento de metadados OAuth do cliente obtido através de um URL HTTPS utilizado como ID do cliente.
O servidor de autorização valida o documento e as respetivas localizações de redirecionamento
registadas. O documento descreve um cliente; não concede acesso a dados.
Consulte [a autorização MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization).

## Registo dinâmico de cliente (DCR)

Um mecanismo OAuth para registar um cliente programaticamente. O DCR foi descontinuado
no MCP 2026-07-28; as novas integrações devem utilizar Documentos de metadados de ID de cliente
ou o pré-registo, conforme adequado. O
[exemplo de comparação](../02-Security/samples/cimd-dcr-auth/README.md)
mantém um percurso legado para fins didáticos, não como predefinição para novos trabalhos.

## Injeção de prompt

Conteúdo não fiável que tenta desviar um modelo ou uma aplicação das
instruções pretendidas. Uma página obtida ou o resultado de uma ferramenta pode conter esse
conteúdo. Trate o texto externo como dados e aplique as permissões fora do modelo.
Explore os [controlos de segurança](../02-Security/mcp-security-controls.md).

## Anotação de ferramenta

Indicações nos metadados sobre uma ferramenta, como `readOnlyHint`, `destructiveHint`, ou
`idempotentHint`. As indicações ajudam um cliente a explicar ou gerir chamadas; não constituem
medidas de segurança nem provam que uma ferramenta seja segura.

## Paginação

Devolver uma parte limitada de uma lista com um cursor para a página seguinte.
Limita o tamanho da resposta e permite que os clientes obtenham o restante deliberadamente.
Experimente a [paginação](../04-PracticalImplementation/pagination/README.md).

## Geração aumentada com recuperação (RAG)

Um padrão de aplicação que obtém informações relevantes e as fornece a
um modelo antes de gerar uma resposta. O MCP pode expor ferramentas ou dados de recuperação,
mas não define nem garante a qualidade de um pipeline de RAG.
Explore os [laboratórios de bases de dados e RAG](../11-MCPServerHandsOnLabs/README.md).

## Incorporação

Uma representação numérica de conteúdo utilizada em operações como a pesquisa
por semelhança. A semelhança não prova que um resultado esteja correto ou que tenha permissão para lhe aceder.
Experimente a [pesquisa semântica](../11-MCPServerHandsOnLabs/07-Semantic-Search/README.md).

## Raízes

Uma funcionalidade obsoleta do MCP para descrever localizações relevantes do sistema de ficheiros.
As raízes eram informativas, não constituíam um limite de controlo de acesso. Para novos trabalhos, passe
caminhos aprovados através de argumentos de ferramentas, URIs de recursos ou configuração do servidor,
e aplique o controlo de acesso de forma independente.

## Amostragem

Uma funcionalidade obsoleta do MCP através da qual um servidor podia solicitar a geração de modelos
a partir de um cliente. Isto não significa que a geração normal de modelos esteja obsoleta.
Para novas integrações do lado do servidor, utilize uma API de fornecedor de modelos
explicitamente autorizada; consulte [geração direta pelo fornecedor](../05-AdvancedTopics/mcp-sampling/README.md).
O registo oficial de [descontinuação](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
distingue as funcionalidades descontinuadas das que foram removidas.

## Foundry Toolkit

Microsoft Foundry Toolkit para Visual Studio Code: uma extensão para criar
e testar agentes, modelos e servidores MCP no seu editor. É uma
ferramenta de desenvolvimento, não um ponto final MCP, embora possa gerar código inicial
para um [Foundry Toolbox](#foundry-toolbox). Não é uma [ponte MCP](#mcp-bridge).
Experimente a lição do [Foundry Toolkit](../03-GettingStarted/07-aitk/README.md#toolkit-vs-toolbox-vs-bridge)
ou consulte a [visão geral do Learn](https://learn.microsoft.com/en-us/azure/foundry/how-to/develop/get-started-projects-visual-studio-code).

## Foundry Toolbox

Um ponto final MCP gerido num projeto do Microsoft Foundry. Fornece aos agentes um único
ponto final para muitas ferramentas, como servidores MCP, OpenAPI, A2A e pesquisa na Web,
e requer recursos Azure (pagos). Uma ferramenta marcada como `require_approval=always`
não bloqueia `tools/call`; o código do agente tem de pedir primeiro a autorização do utilizador.
A compatibilidade com o MCP 2026-07-28 não foi testada
([#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334)).
Compare o [Foundry Toolkit](#foundry-toolkit) e a [ponte MCP](#mcp-bridge), ou
consulte a [visão geral do Toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview).

## Ponte MCP

Neste curso, código anfitrião que disponibiliza as ferramentas de um servidor MCP a um agente do Foundry
como ferramentas de função. O anfitrião verifica uma lista de permissões, pede-lhe que aprove cada
chamada, executa-a com um cliente MCP e devolve o resultado. É um padrão do curso,
não um produto da Microsoft, e difere do
[Foundry Toolbox](#foundry-toolbox) e do [Foundry Toolkit](#foundry-toolkit).
Consulte a [lição 5.13](../05-AdvancedTopics/mcp-foundry-agent-integration/README.md)
e as [chamadas de função do Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/function-calling).

## Continue a aprender

Regresse ao [percurso de aprendizagem em cinco etapas](../study_guide.md#five-stage-learning-path)
ou aos [conceitos fundamentais](../01-CoreConcepts/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->