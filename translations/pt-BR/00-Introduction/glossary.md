# Glossário do MCP

Use este glossário quando um termo não for familiar e, em seguida, volte ao
[guia de estudo](../study_guide.md) ou à [introdução](./README.md).
As definições descrevem o MCP, não a interface de um aplicativo host específico.
As três últimas entradas mencionam produtos do Microsoft Foundry e um padrão de curso.

Esta lição tem como alvo a [especificação do MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
As referências ao protocolo abaixo foram verificadas em 3 de dezembro de 2026.

## Encontre um termo

[MCP](#model-context-protocol-mcp), [Host](#host), [Cliente](#client),
[Servidor](#server), [LLM](#large-language-model-llm), [Agente](#agent),
[Ferramenta](#tool), [Recurso](#resource), [Prompt](#prompt),
[Contexto](#context), [Transporte](#transport), [stdio](#stdio),
[HTTP Streamable](#streamable-http), [SSE](#server-sent-events-sse),
[JSON-RPC](#json-rpc), [Esquema](#schema), [SDK](#software-development-kit-sdk),
[Descoberta](#discovery), [Recurso](#capability),
[Metadados da solicitação](#request-metadata), [Tipo de resultado](#result-type),
[Sem estado](#stateless), [Solicitação de informações](#elicitation),
[MRTR](#multi-round-trip-requests-mrtr), [Extensão](#extension),
[Tarefa](#task), [Autenticação](#authentication),
[Autorização](#authorization), [OAuth](#oauth), [Token](#access-token),
[Escopo](#scope), [PKCE](#proof-key-for-code-exchange-pkce),
[JWT](#json-web-token-jwt), [CIMD](#client-id-metadata-document-cimd),
[DCR](#dynamic-client-registration-dcr),
[Injeção de prompt](#prompt-injection), [Anotação de ferramenta](#tool-annotation),
[Paginação](#pagination), [RAG](#retrieval-augmented-generation-rag),
[Incorporação](#embedding), [Raízes](#roots), [Amostragem](#sampling),
[Foundry Toolkit](#foundry-toolkit), [Foundry Toolbox](#foundry-toolbox),
[Ponte MCP](#mcp-bridge)

## Protocolo de Contexto de Modelo (MCP)

Um protocolo aberto para trocar contexto e invocar recursos entre
aplicativos e servidores. O MCP padroniza o limite entre cliente e/servidor, não a
API usada para chamar um modelo. Comece pela [introdução](./README.md).

## Host

O aplicativo que coordena a interface do usuário, o acesso ao modelo, as permissões
e os clientes MCP. Por exemplo, um editor pode ser um host. O host decide se
deve enviar uma chamada de ferramenta proposta pelo modelo; o modelo não é, por si só, o cliente MCP.

## Cliente

Um componente do protocolo criado por um host para se comunicar com um servidor MCP.
Um host pode gerenciar vários clientes, cada um associado a um servidor diferente.
Entenda a diferença em [conceitos básicos](../01-CoreConcepts/README.md).

## Servidor

Um processo local ou serviço remoto que expõe recursos do MCP, como ferramentas,
recursos e prompts. Um servidor de calculadora pode oferecer uma `add` ferramenta sem
executar um LLM. Experimente o [primeiro servidor](../03-GettingStarted/01-first-server/README.md).

## Modelo de linguagem grande (LLM)

Um modelo que processa e gera linguagem. Um aplicativo pode fornecer descrições de ferramentas a um LLM
e pedir que ele proponha chamadas. O aplicativo ainda controla
a execução e quais resultados são compartilhados com o modelo.

## Agente

Um fluxo de trabalho de aplicativo que usa um modelo para ajudar a escolher ações em direção a um objetivo.
Um agente pode usar ferramentas MCP, mas o MCP não define seu ciclo de planejamento nem
concede automaticamente permissão para agir.

## Ferramenta

Uma operação nomeada que um cliente pode invocar com argumentos estruturados, como
`add(a, b)` ou uma pesquisa de documentos. Ferramentas podem ter efeitos colaterais. Um esquema de entrada
descreve argumentos válidos; não estabelece permissão para executá-los.

## Recurso

Dados expostos por um servidor por meio de um URI, como um documento ou esquema de banco de dados.
Um modelo de recurso descreve uma família de URIs com parâmetros. Conhecer um
URI de recurso não concede acesso ao seu conteúdo.

## Prompt

No uso comum de IA, entrada ou instruções fornecidas a um modelo. Um **prompt MCP**
é um modelo de mensagem reutilizável fornecido pelo servidor que um cliente pode recuperar,
opcionalmente com argumentos. Recuperar um prompt não chama um modelo por si só.
Compare [ferramentas, recursos e prompts](../04-PracticalImplementation/README.md).

## Contexto

Informações fornecidas para ajudar um modelo ou aplicativo a realizar uma tarefa, como um
trecho de documento ou resultado de ferramenta. O contexto não é automaticamente confiável e
não substitui as permissões. Explore o
[contexto explícito](../05-AdvancedTopics/mcp-root-contexts/README.md).

## Transporte

O mecanismo que transporta mensagens do protocolo. O MCP define os transportes stdio e HTTP
Streamable; ambos transportam a mesma semântica básica das mensagens. Consulte a
[visão geral oficial dos transportes](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports).

## stdio

Entrada e saída padrão, usadas para trocar mensagens com um
subprocesso iniciado pelo cliente. Envie logs de diagnóstico para o erro padrão, (`stderr`),
não para a saída padrão do protocolo (`stdout`). Experimente a
[lição de stdio](../03-GettingStarted/05-stdio-server/README.md).

## HTTP Streamable

O transporte HTTP padrão para MCP. Cada mensagem é uma solicitação HTTP POST para um
endpoint; uma resposta pode ser JSON ou um fluxo SSE vinculado à solicitação. Ele não
exige uma sessão de protocolo MCP. Experimente
[transmissão por HTTP](../03-GettingStarted/06-http-streaming/README.md).

## Eventos enviados pelo servidor (SSE)

Um formato de resposta HTTP para transmitir eventos de um servidor. O HTTP Streamable
pode usar o enquadramento SSE; isso não é o mesmo que o transporte HTTP+SSE obsoleto.
Uma resposta SSE não prova que um modelo está transmitindo texto gerado.

## JSON-RPC

Um formato de mensagem estruturado para solicitações, respostas, erros e notificações.
O MCP usa JSON-RPC 2.0. Uma solicitação tem um ID para que sua resposta possa ser associada; uma
notificação não solicita uma resposta.

## Esquema

Uma descrição legível por máquina de uma estrutura de dados. Os esquemas de entrada de ferramentas usam
JSON Schema para descrever argumentos, como propriedades obrigatórias e tipos numéricos.
A validação verifica a estrutura, não se uma operação está autorizada.

## Kit de desenvolvimento de software (SDK)

Uma biblioteca e ferramentas de suporte para implementar um cliente ou servidor em uma
linguagem de programação. As versões dos pacotes de SDK e as revisões da especificação MCP
são identificadores diferentes. Verifique separadamente as dependências do exemplo e a revisão
do protocolo compatível em [Primeiros passos](../03-GettingStarted/README.md).

## Descoberta

Encontrar as versões e os recursos que um servidor anuncia por meio da
`server/discover`. Descoberta não é autenticação, e o suporte anunciado não é
permissão para invocar uma ferramenta. Consulte a
[descoberta de servidores](https://modelcontextprotocol.io/specification/2026-07-28/server/discover).

## Recurso

Uma declaração de que um cliente ou servidor oferece suporte a um recurso. Os clientes incluem seus
recursos em cada solicitação; os servidores anunciam os próprios por meio da descoberta.
Um recurso opcional exige o suporte aplicável dos dois lados.
Consulte a [arquitetura oficial](https://modelcontextprotocol.io/specification/2026-07-28/architecture).

## Metadados da solicitação

Informações do protocolo transportadas nos `_meta` campos de uma solicitação, incluindo sua
versão e os recursos do cliente. O HTTP Streamable também espelha campos selecionados
em cabeçalhos. Os metadados não comprovam a identidade de quem fez a chamada.

## Tipo de resultado

O campo `resultType` que identifica o tipo de resultado de protocolo bem-sucedido,
como `complete` ou `input_required`. Um erro JSON-RPC é uma resposta de erro separada,
não um resultado bem-sucedido. Saiba mais na
[lição sobre recursos do protocolo](../05-AdvancedTopics/mcp-protocol-features/README.md).

## Sem estado

Cada solicitação do protocolo é autossuficiente, em vez de depender de uma negociação de inicialização anterior ou de uma sessão do protocolo.
Os aplicativos ainda podem gerenciar o estado explicitamente, por exemplo, por meio de identificadores autorizados. Sem estado
não significa que toda operação possa ser repetida ou que seja seguro tentar novamente.
Elicitação

## Uma forma de um servidor solicitar informações adicionais do usuário como parte de uma resposta.

O host apresenta a solicitação e coleta as informações aprovadas. No protocolo atual,
isso usa o padrão MRTR, não uma chamada de retorno não solicitada do servidor.
Solicitações com várias idas e voltas

## MRTR (Um padrão no qual um servidor retorna)

, o cliente obtém as `input_required`informações solicitadas e tenta novamente a operação com as respostas
às solicitações e o estado opaco da solicitação. A nova solicitação ainda precisa ser autorizada.
Consulte a
definição oficial de MRTR [Extensão](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr).

## Um complemento opcional do MCP que exige suporte explícito a recursos.

As extensões não estão automaticamente disponíveis em todos os hosts ou servidores.
Exemplos incluem Tasks e MCP Apps; consulte a
visão geral da especificação
[Tarefa](https://modelcontextprotocol.io/specification/2026-07-28).

## Na extensão opcional Tasks, uma operação de longa duração representada por um

identificador que um cliente pode usar para verificar o progresso e recuperar um resultado.
Isso não é o mesmo que uma chamada de ferramenta comum ou um exercício do curso.
Leia os
conceitos básicos [antes de usar a extensão.](../01-CoreConcepts/README.md) Autenticação

## Estabelecer quem ou o que está fazendo uma solicitação. Por exemplo, validar uma credencial

pode estabelecer a identidade de quem fez a chamada. Isso é diferente de decidir qual
operação específica essa identidade pode executar.
Autorização

## Decidir o que uma pessoa autenticada pode acessar ou fazer. Aplique isso a cada

operação e recurso solicitado, não apenas no momento da conexão.
Comece pela
segurança do MCP [OAuth](../02-Security/README.md).

## Uma estrutura para acesso delegado usando tokens de acesso. No fluxo de autorização HTTP do MCP,

o servidor MCP é um servidor de recursos protegidos e o cliente MCP
obtém tokens de um servidor de autorização. OAuth, por si só, não é um protocolo de
login de usuário; o OpenID Connect adiciona uma camada de identidade.
Consulte
a autorização do MCP [e o](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
exercício de OAuth [Token de acesso](../05-AdvancedTopics/mcp-oauth2-demo/README.md).

## Uma credencial apresentada a um serviço protegido. Um servidor deve validar o

token, incluindo o emissor, o público-alvo pretendido, a expiração e as permissões
aplicáveis. Nunca registre tokens em logs nem encaminhe a outro serviço um token destinado a um
serviço diferente como atalho.
Escopo

## Uma permissão nomeada solicitada ou concedida por meio de um fluxo de autorização.

Um escopo limita o acesso; ele não substitui as verificações dos dados ou da
operação específica. Solicite apenas as permissões necessárias.
Prova de posse da chave para troca de código

## PKCE (Uma proteção do OAuth que vincula uma troca de código de autorização a um segredo)

gerado pelo cliente, chamado verificador de código. A solicitação de autorização envia
um desafio derivado; a solicitação de token comprova o conhecimento do verificador.
A autorização do MCP usa o método de desafio S256.
JSON Web Token

## JWT (Um formato para representar declarações, muitas vezes usado para tokens de acesso. Um JWT assinado)

não é confiável só porque pode ser decodificado: verifique sua assinatura, emissor,
público-alvo, expiração e permissões aplicáveis antes de aceitá-lo.
Consulte a
autenticação simples [Documento de metadados de ID do cliente](../03-GettingStarted/11-simple-auth/README.md).

## CIMD (Um documento de metadados OAuth do cliente recuperado usando uma URL HTTPS como ID do cliente.)

O servidor de autorização valida o documento e os locais de redirecionamento
registrados. O documento descreve um cliente; não concede acesso aos dados.
Consulte a
autorização do MCP [Registro dinâmico de cliente](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization).

## DCR (Um mecanismo OAuth para registrar um cliente programaticamente. O DCR está obsoleto)

no MCP 2026-07-28; novas integrações devem usar Documentos de metadados de ID do cliente
ou o pré-registro, conforme apropriado. O
exemplo de comparação
[mantém um caminho legado para fins de aprendizado, não como padrão para novos trabalhos.](../02-Security/samples/cimd-dcr-auth/README.md)
Injeção de prompt

## Conteúdo não confiável que tenta desviar um modelo ou aplicativo das

instruções pretendidas. Uma página recuperada ou o resultado de uma ferramenta pode conter esse tipo de
conteúdo. Trate textos externos como dados e aplique as permissões fora do modelo.
Explore os
controles de segurança [Anotação de ferramenta](../02-Security/mcp-security-controls.md).

## Dicas de metadados sobre uma ferramenta, como

, ou `readOnlyHint`, `destructiveHint`. As dicas ajudam um cliente a explicar ou lidar com chamadas; elas não são
`idempotentHint`mecanismos de segurança nem comprovam que uma ferramenta é segura.
Paginação

## Retornar uma parte limitada de uma lista com um cursor para a página seguinte.

Isso limita o tamanho da resposta e permite que os clientes busquem o restante deliberadamente.
Isso limita o tamanho da resposta e permite que os clientes busquem o restante deliberadamente.
Experimente [a paginação](../04-PracticalImplementation/pagination/README.md).

## Geração aumentada por recuperação (RAG)

Um padrão de aplicação que recupera informações relevantes e as fornece a
um modelo antes de gerar uma resposta. O MCP pode expor ferramentas ou dados de recuperação,
mas não define nem garante a qualidade de um pipeline de RAG.
Explore os [laboratórios de banco de dados e RAG](../11-MCPServerHandsOnLabs/README.md).

## Embedding

Uma representação numérica do conteúdo usada em operações como busca por similaridade
A similaridade não comprova que um resultado esteja correto nem que haja permissão para acessá-lo.
Experimente [busca semântica](../11-MCPServerHandsOnLabs/07-Semantic-Search/README.md).

## Roots

Um recurso obsoleto do MCP para descrever locais relevantes do sistema de arquivos.
Roots eram informativos, não uma fronteira de controle de acesso. Para novos trabalhos, passe
caminhos aprovados por argumentos de ferramentas, URIs de recursos ou configuração do servidor,
e imponha o controle de acesso de forma independente.

## Sampling

Um recurso obsoleto do MCP pelo qual um servidor podia solicitar a geração de modelo
de um cliente. Isso não significa que a geração comum de modelos esteja obsoleta.
Para novas integrações no servidor, use uma API de provedor de modelos
explicitamente autorizada; consulte [geração direta pelo provedor](../05-AdvancedTopics/mcp-sampling/README.md).
O registro oficial de [descontinuações](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
distingue recursos obsoletos dos removidos.

## Foundry Toolkit

Microsoft Foundry Toolkit para Visual Studio Code: uma extensão para criar
e testar agentes, modelos e servidores MCP no editor. É uma
ferramenta de desenvolvimento, não um endpoint MCP, embora possa gerar código inicial
para um [Foundry Toolbox](#foundry-toolbox). Não é uma [ponte MCP](#mcp-bridge).
Experimente a [lição do Foundry Toolkit](../03-GettingStarted/07-aitk/README.md#toolkit-vs-toolbox-vs-bridge)
ou leia a [visão geral do Learn](https://learn.microsoft.com/en-us/azure/foundry/how-to/develop/get-started-projects-visual-studio-code).

## Foundry Toolbox

Um endpoint MCP gerenciado em um projeto do Microsoft Foundry. Ele oferece aos agentes um
endpoint para várias ferramentas, como servidores MCP, OpenAPI, A2A e pesquisa na web,
e requer recursos do Azure (pagos). Uma ferramenta marcada como `require_approval=always`
não bloqueia `tools/call`; o código do agente precisa pedir autorização ao usuário primeiro.
A compatibilidade com MCP 2026-07-28 não foi testada
([#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334)).
Compare [Foundry Toolkit](#foundry-toolkit) e [ponte MCP](#mcp-bridge), ou
leia a [visão geral do Toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview).

## Ponte MCP

Neste curso, código do host que oferece as ferramentas de um servidor MCP a um agente do Foundry
como ferramentas de função. O host verifica uma lista de permissões, pede que você aprove cada
chamada, executa-a com um cliente MCP e retorna o resultado. É um padrão do curso,
não um produto da Microsoft, e difere do
[Foundry Toolbox](#foundry-toolbox) e do [Foundry Toolkit](#foundry-toolkit).
Consulte [a lição 5.13](../05-AdvancedTopics/mcp-foundry-agent-integration/README.md)
e [chamadas de função do Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/function-calling).

## Continue aprendendo

Volte ao [caminho de aprendizagem de cinco etapas](../study_guide.md#five-stage-learning-path)
ou [conceitos básicos](../01-CoreConcepts/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->