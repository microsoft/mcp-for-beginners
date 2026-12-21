# Conceitos fundamentais do MCP: hosts, clientes e servidores

**Anterior:** [Introdução ao MCP](../00-Introduction/README.md) ·
**Próximo:** [A revisão de 2026-07-28](./mcp-2026-07-28.md)

Esta lição tem como alvo a [especificação do MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

[![Conceitos fundamentais do MCP](../../../translated_images/pt-BR/02.8203e26c6fb5a797.webp)](https://youtu.be/earDzWGtE84)

Selecione a imagem acima para assistir ao vídeo opcional da lição. Ele pode mostrar uma
revisão anterior do protocolo; use esta lição para conhecer o modelo de solicitações atual.

O [Model Context Protocol (MCP)](https://github.com/modelcontextprotocol)
oferece uma maneira padrão para que aplicativos se conectem a ferramentas externas e
dados. Um modelo de linguagem grande (LLM) pode sugerir o uso de uma ferramenta, mas o
aplicativo decide se enviará a solicitação e o que compartilhará.

**Pré-requisito:** Leia a [introdução](../00-Introduction/README.md). Não é necessário ter
ambiente de programação, conta ou experiência prévia com MCP para fazer o
exercício conceitual.

**Tempo estimado:** 20–40 minutos, sem incluir configuração e downloads. Leia sobre a
arquitetura, as primitivas do servidor, o fluxo de informações e os principais aprendizados; em seguida,
faça o exercício. Os detalhes do protocolo e o código específico de cada linguagem são
materiais de referência opcionais; consulte-os após a primeira lição sobre servidores.

## Termos que você precisa conhecer

- **Protocolo:** conjunto de regras acordadas para a troca de mensagens.
- **Host:** o aplicativo que você usa. Seu **cliente** envia mensagens MCP para um
  **servidor**, programa que fornece funcionalidades.
- **Transporte:** como as mensagens são transmitidas. A entrada/e a saída padrão (stdio) conectam
  processos locais; o Streamable HTTP envia mensagens por HTTP.
- **JSON-RPC:** formato para solicitações e respostas escritas em JSON. Um
  **esquema** descreve a estrutura e as restrições dos dados, como as entradas de ferramentas.
- **Capacidade:** funcionalidade compatível. **Descoberta** permite que um cliente saiba o que um
  servidor oferece; um **URI** é um identificador de um recurso.
- **Solicitação com várias rodadas (MRTR):** solicitação em que o servidor retorna um resultado que requer
  uma entrada, e o cliente pode tentar novamente com a entrada solicitada.

## Principais objetivos de aprendizagem

Ao final desta lição, você será capaz de:

- Entender a arquitetura cliente-servidor do MCP.
- Identificar os papéis e as responsabilidades de Hosts, Clientes e Servidores.
- Analisar os principais recursos que fazem do MCP uma camada de integração flexível.
- Entender como as informações fluem no ecossistema MCP.
- Descrever uma solicitação segura de ferramenta e verificar sua compreensão com um exemplo.

## Arquitetura do MCP: uma análise mais aprofundada

O ecossistema MCP se baseia em um modelo cliente-servidor. Essa estrutura modular permite que aplicativos de IA interajam com ferramentas, bancos de dados, APIs e recursos contextuais com eficiência. Vamos dividir essa arquitetura em seus componentes principais.

Em essência, o MCP segue uma arquitetura cliente-servidor na qual um aplicativo host pode se conectar a vários servidores:

```mermaid
flowchart LR
    Model["Language model (local or remote)"]
    subgraph "Host application"
        Host["Orchestration, policy, and consent"]
        C1["MCP client A"]
        C2["MCP client B"]
        C3["MCP client C"]
        Host <--> C1
        Host <--> C2
        Host <--> C3
    end
    Host <-->|"Model provider API"| Model
    C1 <-->|"MCP"| S1["Local MCP server A"]
    C2 <-->|"MCP"| S2["Local MCP server B"]
    C3 <-->|"MCP"| S3["Remote MCP server C"]
    S1 <--> D1[("Local data source A")]
    S2 <--> D2[("Local data source B")]
    S3 <-->|"Web API"| D3[("Remote service")]
```

- **Hosts MCP**: Programas como VSCode, Claude Desktop, IDEs ou ferramentas de IA que querem acessar dados por meio do MCP
- **Clientes MCP**: Componentes do protocolo que mantêm uma relação lógica
  com um servidor; as `2026-07-28` solicitações MCP não dependem de uma
  conexão ou sessão persistente
- **Servidores MCP**: Programas leves que expõem funcionalidades específicas por meio do Model Context Protocol padronizado
- **Fontes de dados locais**: Arquivos, bancos de dados e serviços do seu computador aos quais os servidores MCP podem acessar com segurança
- **Serviços remotos**: Sistemas externos disponíveis pela internet aos quais os servidores MCP podem se conectar por meio de APIs.

A especificação do MCP é um padrão em evolução que usa versionamento baseado em datas, no
(formato AAAA-MM-DD). A versão estável atual do protocolo é **2026-07-28**
(verificada em 3 de dezembro de 2026). Consulte a
[especificação do protocolo 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/).

> **Versão atual:** O MCP `2026-07-28` torna o protocolo sem estado na
> camada de transporte ao remover o `initialize` handshake e os
> IDs de sessão no nível do protocolo. Também formaliza uma estrutura de extensões e descontinua
> Roots, Sampling e Logging em favor de padrões mais recentes. Consulte
> [O que mudou no MCP: a especificação 2026-07-28](./mcp-2026-07-28.md)
> para ver uma explicação e orientações de migração. Os exemplos de código opcionais abaixo têm como alvo
> a versão `2026-07-28`; a lição sobre a versão identifica a comparação histórica.

### 1. Hosts

No Model Context Protocol (MCP), **Hosts** são aplicativos de IA que servem como a interface principal por meio da qual os usuários interagem com o protocolo. Os Hosts coordenam vários servidores MCP por meio de clientes dedicados, com uma relação lógica de cliente por servidor. Exemplos de Hosts incluem:

- **Aplicativos de IA**: Claude Desktop, Visual Studio Code, Claude Code
- **Ambientes de desenvolvimento**: IDEs e editores de código com integração MCP  
- **Aplicativos personalizados**: Agentes e ferramentas de IA criados para fins específicos

**Hosts** são aplicativos que coordenam as interações com modelos de IA. Eles:

- **Orquestram modelos de IA**: Executam ou interagem com LLMs para gerar respostas e coordenar fluxos de trabalho de IA
- **Gerenciam relações com clientes**: Criam e gerenciam um cliente MCP para cada
  servidor que o host usa
- **Controlam a interface do usuário**: Gerenciam o fluxo da conversa, as interações com o usuário e a apresentação das respostas  
- **Aplicam medidas de segurança**: Controlam permissões, restrições de segurança e autenticação
- **Gerenciam o consentimento do usuário**: Gerenciam a aprovação do usuário para o compartilhamento de dados e a execução de ferramentas

### 2. Clientes

**Clientes** são componentes do protocolo criados por um host para servidores MCP
específicos. Trata-se de uma relação lógica um para um, não de um requisito de
conexão de rede `2026-07-28`persistente. No MCP, cada solicitação é
autossuficiente e pode ser processada por qualquer instância do servidor.

**Clientes** são componentes de conexão dentro do aplicativo host. Eles:

- **Comunicação do protocolo**: Enviam solicitações JSON-RPC 2.0, como `tools/call`, `resources/read`, e `prompts/get`; a mensagem de chat do usuário não é, por si só, uma solicitação MCP
- **Descoberta de capacidades**: Usam `server/discover` para descobrir as versões do protocolo, as capacidades e as extensões
  compatíveis com o servidor
- **Execução de ferramentas**: Enviam chamadas de ferramentas autorizadas pelo host e retornam os resultados ao host
- **Atualizações em tempo real**: Inscrevem-se para receber notificações de alteração compatíveis com `subscriptions/listen`
- **Processamento de respostas**: Decodificam os resultados do protocolo; o host decide o que chega ao modelo e à interface do usuário

### 3. Servidores

**Servidores** são programas que fornecem contexto, ferramentas e capacidades aos clientes MCP. Eles podem ser executados localmente (na mesma máquina que o Host) ou remotamente (em plataformas externas), e são responsáveis por processar as solicitações dos clientes e fornecer respostas estruturadas. Os servidores expõem funcionalidades específicas por meio do Model Context Protocol padronizado.

**Servidores** são serviços que fornecem contexto e capacidades. Eles:

- **Registro de funcionalidades**: Registram e expõem as primitivas disponíveis (recursos, prompts e ferramentas) aos clientes
- **Processamento de solicitações**: Recebem e executam chamadas de ferramentas, solicitações de recursos e solicitações de prompts dos clientes
- **Fornecimento de contexto**: Fornecem informações contextuais e dados para aprimorar as respostas do modelo
- **Gerenciamento de estado**: Mantêm o estado do aplicativo com identificadores explícitos passados
  nas solicitações quando necessário; o MCP `2026-07-28` não tem sessões no nível do protocolo
- **Notificações em tempo real**: Enviam notificações de alteração apenas aos clientes que se inscreveram por meio de `subscriptions/listen`; o progresso relacionado à solicitação permanece no fluxo de resposta da solicitação de origem

Qualquer pessoa pode desenvolver servidores para ampliar as capacidades do modelo com funcionalidades especializadas, com suporte para implantação local e remota.

### 4. Primitivas do servidor

Os servidores no Model Context Protocol (MCP) fornecem três primitivas **fundamentais** que definem os elementos básicos de interações ricas entre clientes, hosts e modelos de linguagem. Essas primitivas especificam os tipos de informações contextuais e ações disponíveis por meio do protocolo.

Os servidores MCP podem expor qualquer combinação das três primitivas fundamentais a seguir:

#### Recursos

**Recursos** são fontes de dados que fornecem informações contextuais aos aplicativos de IA. Eles representam conteúdo estático ou dinâmico que pode aprimorar a compreensão e a tomada de decisões do modelo:

- **Dados contextuais**: Informações estruturadas e contexto para uso por modelos de IA
- **Bases de conhecimento**: Repositórios de documentos, artigos, manuais e trabalhos de pesquisa
- **Fontes de dados locais**: Arquivos, bancos de dados e informações do sistema local  
- **Dados externos**: Respostas de APIs, serviços da web e dados de sistemas remotos
- **Conteúdo dinâmico**: Dados em tempo real que são atualizados conforme as condições externas

Os recursos são identificados por URIs e oferecem suporte à descoberta por meio de `resources/list` e à recuperação por meio de `resources/read` métodos:

```text
file:///documents/project-spec.md
database://production/users/schema
api://weather/current
```

Esses URIs são identificadores ilustrativos, não solicitações para acessar esses sistemas.
Recursos parametrizados são anunciados por meio de `resources/templates/list`.
O host escolhe qual conteúdo dos recursos incluir no contexto do modelo.

#### Prompts

**Prompts** são modelos reutilizáveis que ajudam a estruturar interações com modelos de linguagem. Eles fornecem padrões de interação padronizados e fluxos de trabalho baseados em modelos:

- **Interações baseadas em modelos**: Mensagens pré-estruturadas e iniciadores de conversa
- **Modelos de fluxo de trabalho**: Sequências padronizadas para tarefas e interações comuns
- **Exemplos few-shot**: Modelos baseados em exemplos para instruir o modelo
- **Instruções selecionadas pelo host**: Modelos que o host pode incluir no contexto do modelo; não são uma forma de o servidor substituir as instruções de sistema do host
- **Modelos dinâmicos**: Prompts parametrizados que se adaptam a contextos específicos

Os prompts oferecem suporte à substituição de variáveis e podem ser descobertos por meio de `prompts/list` e recuperados com `prompts/get`:

```markdown
Generate a {{task_type}} for {{product}} targeting {{audience}} with the following requirements: {{requirements}}
```

Este é um texto ilustrativo de modelo, não uma mensagem transmitida pelo MCP nem uma
sintaxe de interpolação obrigatória. O servidor implementa a substituição de argumentos; normalmente, o usuário
escolhe um prompt por meio do host.

#### Ferramentas

**Ferramentas** são funções executáveis que um modelo pode propor usar. O host aplica as verificações de política e consentimento e, em seguida, seu cliente MCP envia a invocação ao servidor. As ferramentas representam os «verbos» do ecossistema MCP:

- **Funções executáveis**: Operações específicas que os modelos podem invocar com parâmetros determinados
- **Integração com sistemas externos**: Chamadas de API, consultas a bancos de dados, operações com arquivos e cálculos
- **Identidade exclusiva**: Cada ferramenta tem um nome, uma descrição e um esquema de parâmetros distintos
- **Entrada/Saída estruturada**: As ferramentas aceitam parâmetros validados e retornam respostas estruturadas e tipadas
- **Capacidades de ação**: Permitem que os modelos realizem ações no mundo real e recuperem dados atualizados

As ferramentas são definidas com JSON Schema para validar parâmetros e descobertas por meio de `tools/list` e executadas por meio de `tools/call`. As ferramentas também podem incluir **ícones** como metadados adicionais para melhorar a apresentação na interface do usuário.

**Anotações de ferramentas**: As ferramentas oferecem suporte a anotações comportamentais (por exemplo, `readOnlyHint`, `destructiveHint`) que descrevem o comportamento pretendido. São indicações não confiáveis, não concessões de permissão nem comprovações de segurança.

Esta definição conceitual de ferramenta é um dado do protocolo, não uma chamada de registro de SDK:

```json
{
  "name": "search_products",
  "description": "Search the product catalog",
  "inputSchema": {
    "type": "object",
    "properties": {
      "query": { "type": "string", "minLength": 1 },
      "category": { "type": "string" },
      "max_results": { "type": "integer", "minimum": 1, "maximum": 100 }
    },
    "required": ["query"],
    "additionalProperties": false
  }
}
```

O servidor valida os argumentos e aplica, na sua
implementação, os valores padrão para argumentos omitidos; uma anotação `default` do JSON Schema não preenche valores.
Ao adaptar ferramentas MCP para um provedor de modelos, preserve o
`inputSchema`esquema completo, incluindo `$defs`referências e palavras-chave de composição. Não
o reconstrua usando apenas `properties` e `required`. Se o provedor não
for compatível com algum recurso do esquema, informe essa limitação em vez de descartar restrições silenciosamente. Mantenha a validação no servidor mesmo quando o host também validar.
Mantenha a validação no servidor mesmo quando o host também validar.
Consulte as regras finais de [esquema de ferramentas](https://modelcontextprotocol.io/specification/2026-07-28/server/tools).

## Primitivas do cliente

No Model Context Protocol (MCP), **os clientes** podem expor primitivas que permitem aos servidores solicitar capacidades adicionais do aplicativo host. Essas primitivas do lado do cliente possibilitam implementações de servidor mais ricas e interativas, capazes de acessar recursos de modelos de IA e interações com o usuário.

### Sampling

> **Descontinuado no MCP `2026-07-28`:** O Sampling continua disponível para
> compatibilidade, mas novas implementações devem se integrar diretamente à API de um provedor de LLM
> . Ele poderá ser removido na primeira revisão da especificação
> publicada em ou após 28 de julho de 2027. Consulte
> [O que mudou no MCP: a especificação 2026-07-28](./mcp-2026-07-28.md).

**Sampling** permite que os servidores solicitem conclusões de modelos de linguagem ao aplicativo de IA do cliente. Essa primitiva permite que os servidores acessem recursos de LLM sem incorporar dependências próprias de modelos:

- **Acesso independente de modelo**: Os servidores podem solicitar conclusões sem incluir SDKs de LLM nem gerenciar o acesso a modelos
- **IA no escopo da solicitação**: Um servidor pode solicitar uma conclusão ao processar uma solicitação compatível do cliente, sujeita à política do host
- **Interações recursivas com LLMs**: Oferece suporte a cenários complexos nos quais os servidores precisam de assistência de IA para processamento
- **Geração de conteúdo dinâmico**: Permite que os servidores criem respostas contextuais usando o modelo do host
- **Suporte a chamadas de ferramentas**: Os servidores podem incluir parâmetros `tools` e `toolChoice` para permitir que o modelo do cliente invoque ferramentas durante o Sampling

Nesta revisão, o Sampling por compatibilidade incorpora `sampling/createMessage` em
uma `InputRequiredResult`solicitação; não é uma chamada RPC independente do servidor para o cliente.

### Roots

> **Descontinuado no MCP `2026-07-28`:** Roots continua disponível para
> compatibilidade, mas novas implementações devem passar diretórios ou arquivos por meio de
> para remoção na primeira revisão da especificação lançada em ou após
> 28 de julho de 2027. Consulte
> As novidades do MCP: especificação de 2026-07-28
> [O que mudou no MCP: especificação de 2026-07-28](./mcp-2026-07-28.md).

**Roots** fornecem uma maneira padronizada para que os clientes identifiquem locais do sistema de arquivos
relevantes para os servidores:

- **Indicações do sistema de arquivos**: Identificam diretórios e arquivos relevantes para a solicitação
- **Autorização separada**: Não concedem acesso nem impõem uma barreira de segurança
- **Recurso por solicitação**: Os clientes anunciam o suporte a Roots nos metadados da solicitação
- **Identificação baseada em URI**: Roots usam `file://` URIs para identificar diretórios e arquivos acessíveis

No MCP `2026-07-28`, um servidor solicita `roots/list` por meio de um
`InputRequiredResult` ao processar uma solicitação compatível do cliente. O cliente
retorna as raízes quando tenta novamente essa solicitação original.

### Elicitação

**Elicitação** permite que os servidores solicitem informações adicionais ou confirmação dos usuários por meio da interface do cliente:

- **Solicitações de entrada do usuário**: Os servidores podem solicitar informações adicionais quando necessário para a execução de ferramentas
- **Caixas de diálogo de confirmação**: Solicitam a aprovação do usuário para operações sensíveis ou de grande impacto
- **Fluxos de trabalho interativos**: Permitem que os servidores criem interações passo a passo com o usuário
- **Coleta dinâmica de parâmetros**: Coleta parâmetros ausentes ou opcionais durante a execução de ferramentas

A elicitação usa o método `elicitation/create` dentro de um
`InputRequiredResult` para coletar a entrada do usuário por meio da interface do cliente.
O host deve anunciar o recurso de elicitação relevante. Ele pode recusar
ou cancelar, e o servidor não deve presumir que haverá uma nova tentativa. A elicitação por formulário
não deve coletar senhas, tokens ou outras credenciais confidenciais.

**Elicitação no modo URL**: Os servidores podem solicitar uma interação web fora de banda.
O host apresenta o destino para análise do usuário; concluir essa interação
não constitui, por si só, autorização para realizar uma ação de ferramenta não relacionada. Nesta
revisão, o cliente toma conhecimento do resultado ao tentar novamente a solicitação original, e não
por meio de `notifications/elicitation/complete`.

### Registro em log

> **Obsoleto no MCP `2026-07-28`:** O registro em log continua disponível para
> compatibilidade, mas novas implementações devem usar `stderr` com stdio e
> OpenTelemetry para observabilidade estruturada. O registro em log pode ser removido
> na primeira revisão da especificação lançada em ou após 28 de julho de 2027. Consulte
> [O que mudou no MCP: especificação de 2026-07-28](./mcp-2026-07-28.md).

**O registro em log** permite que os servidores enviem mensagens de log estruturadas aos clientes para depuração, monitoramento e visibilidade operacional:

- **Suporte à depuração**: Permite que os servidores forneçam logs detalhados de execução para a solução de problemas
- **Monitoramento operacional**: Envia atualizações de status e métricas de desempenho aos clientes
- **Relatórios de erros**: Fornece contexto detalhado sobre erros e informações de diagnóstico
- **Trilhas de auditoria**: Cria logs abrangentes das operações e decisões do servidor

O registro em log por compatibilidade exige `io.modelcontextprotocol/logLevel` na
solicitação de origem `_meta`; sem isso, o servidor não deve emitir
`notifications/message`. `logging/setLevel` foi removido. Nunca grave logs de diagnóstico
na saída padrão de um servidor stdio, que é reservada para mensagens do protocolo.

## Fluxo de informações no MCP

O Model Context Protocol (MCP) define um fluxo estruturado de informações entre hosts, clientes, servidores e modelos. Entender esse fluxo ajuda a esclarecer como as solicitações dos usuários são processadas e como ferramentas e dados externos são integrados às respostas dos modelos.

- **O host cria um cliente**
  O host cria um cliente de protocolo para um servidor usando stdio ou Streamable HTTP, os dois transportes padrão. Transportes personalizados exigem um acordo explícito; WebSocket não é um transporte padrão do MCP.

- **Descoberta de versão e recursos**
  O cliente pode chamar `server/discover` para conhecer as versões e os recursos compatíveis com o servidor. Cada solicitação inclui sua versão e os recursos do cliente em `_meta`; nenhuma negociação de inicialização estabelece uma sessão.

- **Solicitação do usuário**  
  O usuário interage com o host (por exemplo, insere um prompt ou comando). O host coordena a conversa com o modelo; o cliente MCP não substitui o host nem chama o modelo em seu nome.

- **Uso de recursos ou ferramentas**  
  - O cliente pode solicitar contexto adicional ou recursos ao servidor (como arquivos, entradas de banco de dados ou artigos de uma base de conhecimento) para enriquecer a compreensão do modelo.
  - Se o modelo propuser uma ferramenta (por exemplo, para buscar dados ou realizar um cálculo), o host verifica as permissões e qualquer aprovação necessária antes que seu cliente envie o nome e os argumentos ao servidor.

- **Execução do servidor**  
  O servidor recebe a solicitação de recurso ou ferramenta, executa as operações necessárias (como executar uma função, consultar um banco de dados ou recuperar um arquivo)e retorna os resultados ao cliente em um formato estruturado.

- **Geração de resposta**  
  O cliente retorna o resultado do protocolo ao host. O host trata o conteúdo do servidor como dados não confiáveis e decide o que incluir na interação com o modelo.

- **Apresentação dos resultados**  
  O host apresenta a resposta do modelo e os resultados relevantes de ferramentas ou recursos ao usuário. O MCP não padroniza a API do provedor de modelos nem a interface do usuário do host.

Esse fluxo permite que o MCP ofereça suporte a aplicações de IA avançadas, interativas e sensíveis ao contexto, conectando modelos perfeitamente a ferramentas e fontes de dados externas.

## Arquitetura e camadas do protocolo

O MCP consiste em duas camadas arquitetônicas distintas que trabalham juntas para oferecer uma estrutura de comunicação completa:

### Camada de dados

A **Camada de dados** implementa o protocolo central do MCP usando **JSON-RPC 2.0** como base. Essa camada define a estrutura das mensagens, a semântica e os padrões de interação:

#### Componentes principais

- **Protocolo JSON-RPC 2.0**: Todas as comunicações usam o formato padronizado de mensagens JSON-RPC 2.0 para chamadas de métodos, respostas e notificações
- **Controle de versão e descoberta**: Declara a versão do protocolo e os recursos do cliente por solicitação; `server/discover` expõe o suporte do servidor
- **Primitivas do servidor**: Permite que os servidores forneçam funcionalidades essenciais por meio de ferramentas, recursos e prompts
- **Entrada do cliente**: Usa MRTR para elicitação do usuário (solicitando entradas adicionais); Sampling e Roots continuam sendo recursos obsoletos de compatibilidade
- **Notificações**: Separa as inscrições opcionais para receber alterações do progresso relacionado às solicitações

#### Principais recursos

- **Negociação da versão do protocolo**: Usa controle de versão baseado em datas (YYYY-MM-DD) para garantir a compatibilidade
- **Descoberta de recursos**: Os clientes podem descobrir os recursos do servidor e declarar os próprios em cada solicitação
- **Estado explícito da aplicação**: O estado é referenciado por meio de argumentos comuns, como um identificador de cesta criado pelo servidor, e não por sessões ocultas do protocolo; um identificador nunca substitui a autorização

### Camada de transporte

A **Camada de transporte** gerencia os canais de comunicação, o enquadramento das mensagens e a autenticação entre os participantes do MCP:

#### Mecanismos de transporte compatíveis

1. **Transporte STDIO**:
   - Usa JSON delimitado por novas linhas na entrada padrão/e na saída para comunicação direta entre processos
   - Adequado para processos locais na mesma máquina, sem um listener HTTP
   - Comumente usado em implementações locais de servidores MCP

2. **Transporte Streamable HTTP**:
   - Usa HTTP POST para mensagens do cliente ao servidor  
   - Retorna JSON ou um fluxo de eventos enviados pelo servidor (SSE) específico da solicitação, uma transmissão de eventos por HTTP; os clientes HTTP devem ser compatíveis com ambos
   - Permite a comunicação com servidores remotos em redes
   - Usa a especificação de autorização OAuth do MCP para servidores remotos protegidos
   - Não tem um fluxo de eventos GET independente; as alterações opcionais usam um fluxo de resposta `subscriptions/listen` POST

#### Abstração de transporte

A camada de transporte abstrai os detalhes de comunicação da camada de dados, permitindo o mesmo formato de mensagem JSON-RPC 2.0 em todos os mecanismos de transporte. Essa abstração permite que as aplicações alternem perfeitamente entre servidores locais e remotos.

### Considerações de segurança

As implementações do MCP devem seguir vários princípios essenciais de segurança para garantir interações seguras e confiáveis em todas as operações do protocolo:

- **Consentimento e controle do usuário**: Os usuários devem dar consentimento explícito antes que quaisquer dados sejam acessados ou operações sejam realizadas. Eles devem ter controle claro sobre quais dados são compartilhados e quais ações são autorizadas, com o apoio de interfaces intuitivas para revisar e aprovar atividades.

- **Privacidade dos dados**: Os dados do usuário só devem ser expostos com consentimento explícito e devem ser protegidos por controles de acesso adequados. As implementações do MCP devem se proteger contra a transmissão não autorizada de dados e garantir a privacidade em todas as interações.

- **Segurança das ferramentas**: Deixe as ferramentas disponíveis e suas invocações visíveis, permita que os usuários as recusem e confirme operações sensíveis ou com consequências importantes. O MCP não exige uma caixa de diálogo de confirmação separada para cada chamada. A autorização no lado do servidor continua sendo necessária mesmo que um host tenha aprovado a chamada.

Essas são responsabilidades de implementação, não garantias fornecidas simplesmente
pelo uso do MCP. Para HTTP, valide `Origin`, vincule listeners de desenvolvimento locais ao
loopback e autentique solicitações protegidas. Consulte os
[requisitos de segurança do transporte](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#security-%26-endpoint).

## Exemplos de código: componentes principais

Esses servidores stdio completos expõem uma `add` ferramenta. A aritmética mantém o exemplo
determinístico: não são necessárias API de clima, credenciais nem conta de provedor de modelos.
Cada SDK gerencia o enquadramento, a descoberta, os metadados por solicitação e os envelopes de resultados.
Use um cliente configurado para MCP `2026-07-28`, não um cliente `initialize`exclusivo.
Estas são implementações de referência, não pré-requisitos para o exercício
conceitual. Para uma configuração guiada, execute a
[primeira lição sobre servidores](../03-GettingStarted/01-first-server/README.md) ;
ela fornece o ambiente e o fluxo de trabalho de testes.

### .NET: atributos e injeção de dependência

Com o .NET SDK 10, crie um projeto de console e adicione os pacotes fixados:

```shell
dotnet new console -f net10.0 -n ConceptsServer
cd ConceptsServer
dotnet add package ModelContextProtocol --version 2.4.0
dotnet add package Microsoft.Extensions.Hosting --version 10.0.15
```

Substitua `Program.cs` por:

```csharp
using Microsoft.Extensions.DependencyInjection;
using Microsoft.Extensions.Hosting;
using Microsoft.Extensions.Logging;
using ModelContextProtocol.Server;
using System.ComponentModel;

var builder = Host.CreateApplicationBuilder(args);
builder.Logging.AddConsole(options =>
    options.LogToStandardErrorThreshold = LogLevel.Trace);
builder.Services
    .AddMcpServer(options => options.ProtocolVersion = "2026-07-28")
    .WithStdioServerTransport()
    .WithTools<CalculatorTools>();

await builder.Build().RunAsync();

[McpServerToolType]
public sealed class CalculatorTools
{
    [McpServerTool(Name = "add"), Description("Add two numbers.")]
    public static double Add(double a, double b) => a + b;
}
```

Compile com `dotnet build`. Configure seu cliente MCP para iniciar `dotnet` com
o caminho `ConceptsServer.dll` compilado como argumento. Use a DLL compilada
em vez de `dotnet run` para que a saída da compilação não corrompa o stdout.
Os atributos descrevem a ferramenta; o host genérico do .NET a registra e gerencia
o encerramento do processo do servidor. Essa abstração de hospedagem do .NET não é o host de IA
descrito anteriormente na lição.
A versão explícita do protocolo rejeita a inicialização legada.

Fontes: [Início rápido do SDK v2.4.0 em C# Guia de início rápido do SDK v2.4.0 em C#](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.0/samples/QuickstartWeatherServer/Program.cs)
e [opção de versão do protocolo](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.0/src/ModelContextProtocol.Core/Server/McpServerOptions.cs).

### Java: recursos modernos do servidor

O SDK Java separa o protocolo moderno em
`io.modelcontextprotocol.modern`. Um recurso de ferramenta fornece tanto uma operação de listagem
quanto uma busca por nome; o transporte atende ao protocolo sem uma negociação de
inicialização.

Com o JDK 25 e o Maven, crie um diretório de projeto vazio e coloque este
`pom.xml` arquivo nele:

```xml
<project xmlns="http://maven.apache.org/POM/4.0.0">
  <modelVersion>4.0.0</modelVersion>
  <groupId>example</groupId>
  <artifactId>concepts-server</artifactId>
  <version>1.0.0</version>
  <properties>
    <maven.compiler.release>25</maven.compiler.release>
    <project.build.sourceEncoding>UTF-8</project.build.sourceEncoding>
  </properties>
  <build>
    <plugins>
      <plugin>
        <groupId>org.apache.maven.plugins</groupId>
        <artifactId>maven-compiler-plugin</artifactId>
        <version>3.14.1</version>
      </plugin>
    </plugins>
  </build>
  <dependencies>
    <dependency>
      <groupId>io.modelcontextprotocol.sdk</groupId>
      <artifactId>mcp</artifactId>
      <version>2.2.0</version>
    </dependency>
  </dependencies>
</project>
```

Crie os diretórios `src/main/java` dentro do projeto e salve isto como
`src/main/java/AddServer.java`:

```java
import io.modelcontextprotocol.json.McpJsonDefaults;
import io.modelcontextprotocol.modern.McpSchema.CallToolResult;
import io.modelcontextprotocol.modern.McpSchema.Implementation;
import io.modelcontextprotocol.modern.McpSchema.TextContent;
import io.modelcontextprotocol.modern.McpSchema.Tool;
import io.modelcontextprotocol.modern.server.McpRequestContext;
import io.modelcontextprotocol.modern.server.McpServer;
import io.modelcontextprotocol.modern.server.McpSyncResponse;
import io.modelcontextprotocol.modern.server.feature.McpSyncTool;
import io.modelcontextprotocol.modern.server.feature.McpSyncToolRepository;
import io.modelcontextprotocol.modern.server.feature.ToolsFeature;
import io.modelcontextprotocol.modern.server.feature.ToolsPage;
import io.modelcontextprotocol.modern.server.transport.StdioMcpTransport;
import java.util.List;
import java.util.Map;

public class AddServer {
    public static void main(String[] args) {
        var definition = Tool.builder("add", Map.of(
                "type", "object",
                "properties", Map.of("a", Map.of("type", "number"),
                                     "b", Map.of("type", "number")),
                "required", List.of("a", "b"),
                "additionalProperties", false))
                .description("Add two numbers.").build();
        var add = McpSyncTool.of(definition, (context, request) -> {
            double a = ((Number) request.arguments().get("a")).doubleValue();
            double b = ((Number) request.arguments().get("b")).doubleValue();
            return McpSyncResponse.result(CallToolResult.builder()
                    .addContent(TextContent.builder(Double.toString(a + b)).build())
                    .build());
        });
        var tools = new McpSyncToolRepository() {
            public ToolsPage list(McpRequestContext context, String cursor) {
                return ToolsPage.of(List.of(definition));
            }
            public McpSyncTool find(McpRequestContext context, String name) {
                return "add".equals(name) ? add : null;
            }
        };
        var server = McpServer.builder()
                .serverInfo(Implementation.builder("Concepts", "1.0.0").build())
                .supportedVersions(List.of("2026-07-28"))
                .feature(ToolsFeature.ofSync(tools)).build();
        var transport = new StdioMcpTransport(server, McpJsonDefaults.getMapper());
        try {
            transport.start().block();
        } finally {
            transport.closeGracefully().block();
            server.closeGracefully();
        }
    }
}
```

Compile a classe e copie as dependências de execução:

```shell
mvn -B -ntp compile dependency:copy-dependencies
```

Configure seu cliente para iniciar `java` com argumentos `-cp`,
`target/classes;target/dependency/*`e `AddServer`, usando o diretório do projeto
como diretório de trabalho. No Linux e no macOS, use `:` em vez de
`;` como separador do classpath. O recurso valida os argumentos antes de o
manipulador ser executado. Mantenha o processo ativo com `start().block()` até que stdin seja fechado.

Para um projeto Java baseado em framework e instruções de compilação, use a
[solução Java da primeira lição sobre servidores](../03-GettingStarted/01-first-server/solution/java/README.md).
Fontes: [implementação de referência moderna de servidor stdio](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/mcp-test/src/test/java/io/modelcontextprotocol/modern/client/StdioTestServer.java)
e [recurso de ferramenta validado](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/mcp-core/src/main/java/io/modelcontextprotocol/modern/server/feature/ToolsFeature.java).

### Python: dicas de tipo e decoradores

Use Python 3.13.17 e o pacote oficial `mcp` , não o pacote separado de terceiros
de terceiros `fastmcp` pacote:

```shell
python -m venv .venv
python -m pip --python .venv install "mcp==2.3.0"
```

Execute o comando de instalação com uma versão recente do pip compatível com `--python`, ou
ative `.venv` e execute `python -m pip install "mcp==2.3.0"`.
Salve isto como `server.py`:

```python
from mcp.server import MCPServer

mcp = MCPServer("Concepts", version="1.0.0")


@mcp.tool()
def add(a: float, b: float) -> float:
    """Add two numbers."""
    return a + b


if __name__ == "__main__":
    mcp.run(transport="stdio")
```

Configure seu cliente para iniciar o interpretador Python do ambiente virtual
com o caminho absoluto `server.py` . As dicas de tipo geram o esquema dos argumentos;
o decorador registra a função. Este servidor oferece suporte a solicitações modernas;
o SDK também é compatível com clientes legados, então configure explicitamente o cliente para
`2026-07-28` ao testar esta lição.

Fonte: [servidor mínimo do Python SDK v2.3.0](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/docs_src/index/tutorial001.py)
e [implementação do servidor](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/server/mcpserver/server.py).

### JavaScript: esquemas e uma fábrica de servidor

Use Node.js 26.14.0. Em um diretório vazio, instale o pacote modular de servidor
e o Zod:

```shell
npm init -y
npm install --save-exact @modelcontextprotocol/server@2.4.0 zod@4.6.7
```

Salve isto como `server.mjs` (a `.mjs` extensão habilita módulos ES):

```javascript
import { McpServer } from "@modelcontextprotocol/server";
import { serveStdio } from "@modelcontextprotocol/server/stdio";
import { z } from "zod";

function createServer() {
  const server = new McpServer({ name: "Concepts", version: "1.0.0" });
  server.registerTool(
    "add",
    {
      description: "Add two numbers.",
      inputSchema: z.object({ a: z.number(), b: z.number() })
    },
    ({ a, b }) => ({
      content: [{ type: "text", text: String(a + b) }]
    })
  );
  return server;
}

serveStdio(createServer, { legacy: "reject", onerror: console.error });
```

Configure seu cliente para iniciar `node` com o caminho absoluto `server.mjs` do arquivo.
`registerTool` associa um esquema validado à sua implementação.
`serveStdio` seleciona o comportamento moderno de atendimento; conectar diretamente um servidor a
`StdioServerTransport` é o caminho legado neste SDK, mesmo que uma versão esteja
configurada. `legacy: "reject"` evita o retorno acidental ao comportamento legado.

Fontes: [exemplos de registro do TypeScript SDK v2.4.0](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/server/src/server/mcp.examples.ts)
e [ponto de entrada stdio moderno](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/server/src/server/serveStdio.ts).

### Experimente a mesma operação em diferentes linguagens

Se você já configurou um cliente moderno, envie `server/discover`e, em seguida, `tools/list`e chame `add`
com `{"a": 2, "b": 3}`. O resultado deve representar `5`. Os SDKs podem encapsular um
resultado primitivo de forma diferente, então examine `content` e, quando presente,
`structuredContent` em vez de presumir que todos os SDKs retornam um texto idêntico.
Envie também um argumento não numérico e confirme que a operação falha, em vez de produzir uma
soma bem-sucedida. Examine as versões compatíveis anunciadas pela descoberta e os metadados reais da
solicitação: um processo em execução, por si só, não prova qual protocolo ele oferece.

Os quatro servidores inline usam stdio e aguardam a entrada do cliente; executar um deles em
um terminal comum não exibe uma resposta de chat. Reserve o stdout exclusivamente
para mensagens MCP e use o stderr para diagnósticos. Se o cliente não conseguir iniciar o
servidor, verifique o executável, o caminho absoluto do script ou da DLL, o diretório de
trabalho e a versão do SDK instalada. Se a descoberta falhar, verifique se o
cliente usa `2026-07-28` em vez do handshake de inicialização mais antigo.
Examine o stderr do servidor, em vez de presumir que um processo em execução está
respondendo. Para um cliente guiado, consulte a
[lição sobre clientes](../03-GettingStarted/02-client/README.md).

## Segurança e autorização

O MCP inclui vários conceitos e mecanismos integrados para gerenciar a segurança e a autorização em todo o protocolo:

1. **Controle de permissões de ferramentas**:  
  Os clientes podem especificar quais ferramentas um modelo pode usar em cada solicitação ou fluxo de trabalho.
  Isso reduz a exposição acidental ao modelo, mas não é um controle de acesso
  no servidor. O servidor deve autorizar o chamador de forma independente em cada solicitação.

2. **Autenticação**:  
  Os servidores remotos protegidos seguem a especificação de autorização OAuth do MCP.
  Valide os tokens bearer para o recurso pretendido e diferencie
  autenticação (quem está chamando) de autorização (o que essa pessoa pode fazer).

3. **Validação**:  
  Cada ferramenta define os tipos e as restrições esperados, e o servidor deve validar
  os argumentos antes da execução. A validação do esquema, por si só, não impede injeções:
  use consultas parametrizadas ao banco de dados, APIs seguras para subprocessos e limites explícitos
  de caminho na implementação.

4. **Limitação de taxa**:  
  Para evitar abusos e garantir o uso justo dos recursos do servidor, os servidores MCP podem
  implementar a limitação de taxa para chamadas de ferramentas e acesso a recursos. Os limites podem
  ser aplicados por usuário, credencial, operação ou globalmente.

Ao combinar esses mecanismos, o MCP oferece uma base segura para integrar modelos de linguagem com ferramentas e fontes de dados externas, permitindo que usuários e desenvolvedores controlem o acesso e o uso com precisão.

## Mensagens do protocolo e fluxo de comunicação

A comunicação MCP usa mensagens estruturadas **JSON-RPC 2.0** para facilitar interações claras e confiáveis entre hosts, clientes e servidores. O protocolo define padrões de mensagem específicos para diferentes tipos de operação:

### Tipos principais de mensagem

#### Metadados de solicitação e descoberta

- **Metadados por solicitação**: Toda `2026-07-28` solicitação é autocontida.
  A versão do protocolo e os recursos do cliente em `_meta` são obrigatórios. A
  identidade (`clientInfo`) do cliente é um SHOULD: os exemplos deste curso a enviam como uma
  convenção e aceitam solicitações sem ela. Os três são declarações do
  cliente, não autenticação; nunca autorize uma solicitação com base neles.
  A etapa `identity-is-optional` na
  [transcrição de protocolo 3.17](../../../03-GettingStarted/17-stateless-core/wire-transcript.json)
  testa isso.
- **`server/discover` Solicitação**: Recupera as versões de protocolo compatíveis, a
  identidade do servidor, os recursos e as extensões quando o cliente precisa deles.
- **Cabeçalhos HTTP do Streamable**: As solicitações HTTP incluem `MCP-Protocol-Version` e
  `Mcp-Method`; `tools/call`, `resources/read`, além de `prompts/get` também incluem
  `Mcp-Name`, correspondente ao `name` ou recurso do corpo. O cabeçalho do protocolo `uri`deve corresponder aos metadados de versão do corpo.
  deve corresponder aos metadados de versão do corpo.

O `initialize`/`notifications/initialized` handshake e os IDs de sessão no nível do protocolo pertencem
a revisões anteriores do protocolo e não fazem parte do MCP `2026-07-28`.

#### Mensagens de descoberta

- **`tools/list` Solicitação**: Descobre as ferramentas disponíveis no servidor
- **`resources/list` Solicitação**: Lista os recursos disponíveis (fontes de dados)
- **`prompts/list` Solicitação**: Recupera os modelos de prompt disponíveis

#### Mensagens de execução

- **`tools/call` Solicitação**: Executa uma ferramenta específica com os parâmetros fornecidos
- **`resources/read` Solicitação**: Recupera conteúdo de um recurso específico
- **`prompts/get` Solicitação**: Busca um modelo de prompt com parâmetros opcionais

#### Solicitações de entrada do lado do cliente

- **`elicitation/create`**: O servidor solicita a entrada do usuário por meio da interface do cliente
  enquanto processa uma solicitação do cliente.
- **`sampling/createMessage`**: Solicitação de servidor obsoleta para uma conclusão de LLM.
- **`roots/list`**: Solicitação de servidor obsoleta para raízes do sistema de arquivos do cliente.

Em `2026-07-28`, as solicitações de entrada do servidor para o cliente usam o padrão
`InputRequiredResult` de várias idas e voltas, em vez de depender de uma sessão persistente.

#### Mensagens de notificação

As notificações de alteração exigem uma solicitação `subscriptions/listen` compatível com
o filtro de inscrição correspondente e uma confirmação. Elas não são transmitidas
a todos os clientes conectados:

- **`notifications/tools/list_changed`**: O servidor notifica o cliente sobre alterações nas ferramentas
- **`notifications/resources/list_changed`**: O servidor notifica o cliente sobre alterações nos recursos  
- **`notifications/prompts/list_changed`**: O servidor notifica o cliente sobre alterações nos prompts

O progresso no escopo da solicitação `notifications/progress` exige um token de progresso do
cliente e permanece associado à solicitação que o originou, não ao fluxo de
inscrição de alterações. Resultados concluídos e armazenáveis em cache de descoberta, listagem e
leitura de recursos exigem `ttlMs` e `cacheScope`; use a validade anunciada
e isole os caches privados pelo contexto de autorização, não apenas pelo
usuário. Não armazene em cache resultados intermediários de MRTR nem resultados de novas tentativas com
`inputResponses` ou `requestState`. Consulte
[inscrições](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
e [cache](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching).

### Estrutura das mensagens

Todas as mensagens MCP seguem o formato JSON-RPC 2.0, com:

- **Mensagens de solicitação**: Incluem `id` e `method`; as solicitações MCP modernas também exigem `params._meta`, embora o JSON-RPC básico torne `params` opcional
- **Mensagens de resposta**: Incluem `id` e uma entre `result` ou `error`  
- **Mensagens de notificação**: Incluem `method` e opcionalmente `params` (nenhum `id` nem se espera resposta)

Os objetos de resultado bem-sucedidos também exigem `resultType`: `"complete"` para um
resultado final ou `"input_required"` para um resultado intermediário de MRTR. Trate a ausência de
`resultType` como `"complete"` apenas em um servidor de uma revisão de protocolo anterior
; um servidor de 2026-07-28 DEVE enviá-lo. Um cliente DEVE considerar inválido um
`resultType` valor que não reconheça. Erros de protocolo
usam um `error`JSON-RPC; uma falha na execução de uma ferramenta pode, em vez disso, ser um resultado concluído da
ferramenta com `isError: true`. Não trate nenhum dos dois como saída bem-sucedida.

Essa comunicação estruturada garante interações confiáveis, rastreáveis e extensíveis, que dão suporte a cenários avançados como atualizações em tempo real, encadeamento de ferramentas e tratamento robusto de erros.

### Extensão Tasks

No MCP `2026-07-28`, Tasks é uma extensão oficial, não um recurso experimental do
núcleo. Ela usa um `tasks/get`, `tasks/update`redesenhado e um
`tasks/cancel` ciclo de vida; `tasks/list` foi removido. A API experimental
`2025-11-25` Tasks não é compatível com versões anteriores desta extensão. Consulte
[O que mudou no MCP: especificação de 2026-07-28](./mcp-2026-07-28.md).

**Tasks** fornecem wrappers de execução duráveis para recuperar resultados posteriormente e
acompanhar o status:

- **Operações de longa duração**: Acompanhe cálculos dispendiosos, automação de fluxos de trabalho e processamento em lote
- **Resultados adiados**: Consulte o status da tarefa e recupere os resultados quando as operações forem concluídas
- **Acompanhamento de status**: Monitore o progresso da tarefa por meio de estados de ciclo de vida definidos
- **Operações em várias etapas**: Dê suporte a fluxos de trabalho complexos que abrangem várias interações

Tasks encapsulam solicitações MCP padrão para permitir padrões de execução assíncrona em operações que não podem ser concluídas imediatamente.

## Principais conclusões

- **Arquitetura**: O MCP usa uma arquitetura cliente-servidor em que os hosts gerenciam várias conexões de clientes com servidores
- **Participantes**: O ecossistema inclui hosts (aplicativos de IA), clientes (conectores de protocolo)e servidores (provedores de recursos)
- **Mecanismos de transporte**: A comunicação oferece suporte a stdio (local) e Streamable
  HTTP (remoto); `2026-07-28` remove o fluxo de eventos GET independente
- **Primitivas principais**: Os servidores expõem ferramentas (funções executáveis), recursos (fontes de dados)e prompts (modelos)
- **Primitivas do cliente**: A elicitação dá suporte à entrada do usuário, enquanto Sampling e
  Roots são mantidos apenas como recursos de compatibilidade obsoletos
- **Extensões**: A extensão oficial Tasks oferece execução durável
  com wrappers para operações de longa duração
- **Base do protocolo**: Baseado em JSON-RPC 2.0 com versionamento baseado em datas
  (atual: `2026-07-28`)
- **Recursos em tempo real**: Oferece suporte a inscrições de alteração opcionais e notificações de progresso no escopo da solicitação
- **Segurança em primeiro lugar**: Consentimento explícito do usuário, proteção da privacidade dos dados e transporte seguro são requisitos fundamentais

## Exercício

Pratique sem instalar nada:

1. Um usuário pede a um assistente que some 2 e 3. Identifique o host, o cliente, o servidor, a
   ferramenta, a entrada e o resultado nesse cenário.
2. Cite uma ação que o host deve realizar antes de uma chamada de ferramenta com consequências importantes.
3. Crie uma ferramenta útil na sua área. Escreva o nome, os parâmetros de entrada,
   a saída esperada e uma situação em que um modelo poderia sugeri-la.

**Confira seu trabalho:** O aplicativo do assistente é o host, seu componente MCP
é o cliente e o programa de calculadora é o servidor. Sua `add` ferramenta
recebe `2` e `3` e retorna `5`. O host deve mostrar a ação e pedir
confirmação quando ela for sensível ou tiver consequências importantes; o servidor ainda deve
autorizar a solicitação. A resposta da sua própria ferramenta pode variar.

---

## Próximos passos

Continue para [a revisão de 2026-07-28](./mcp-2026-07-28.md) para entender
o modelo atual de solicitações e reconhecer exemplos mais antigos. Em seguida, crie um
[primeiro servidor](../03-GettingStarted/01-first-server/README.md). A
[lição de segurança](../02-Security/README.md) vem depois da sequência introdutória
prática.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->