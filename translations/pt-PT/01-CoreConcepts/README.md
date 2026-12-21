# Conceitos fundamentais do MCP: anfitriões, clientes e servidores

**Anterior:** [Introdução ao MCP](../00-Introduction/README.md) ·
**Seguinte:** [A revisão de 2026-07-28](./mcp-2026-07-28.md)

Esta lição tem como alvo a [especificação do MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

[![Conceitos fundamentais do MCP](../../../translated_images/pt-PT/02.8203e26c6fb5a797.webp)](https://youtu.be/earDzWGtE84)

Selecione a imagem acima para ver o vídeo opcional da lição. Poderá apresentar uma
revisão anterior do protocolo; utilize esta lição para conhecer o modelo de pedidos atual.

O [Model Context Protocol (MCP)](https://github.com/modelcontextprotocol)
proporciona uma forma normalizada de as aplicações se ligarem a ferramentas externas e a
dados. Um modelo de linguagem de grande dimensão (LLM) pode sugerir a utilização de uma ferramenta, mas a
aplicação decide se envia o pedido e o que partilha.

**Pré-requisito:** Leia a [introdução](../00-Introduction/README.md). Não é necessário
dispor de um ambiente de programação ou de uma conta, nem ter experiência prévia com o MCP, para realizar o
exercício conceptual.

**Tempo estimado:** 20–40 minutos, sem contar com a configuração e as transferências. Leia a
arquitetura, as primitivas do servidor, o fluxo de informação e os pontos principais e, em seguida,
realize o exercício. Os detalhes do protocolo e o código específico de cada linguagem são
material de referência opcional; consulte-os depois da primeira lição sobre servidores.

## Termos a conhecer

- **Protocolo:** conjunto de regras acordadas para a troca de mensagens.
- **Anfitrião:** a aplicação que utiliza. O seu **cliente** envia mensagens MCP para um
  **servidor**, um programa que disponibiliza capacidades.
- **Transporte:** forma como as mensagens são transmitidas. A entrada/e a saída padrão (stdio) ligam
  processos locais; o HTTP transmissível envia mensagens através de HTTP.
- **JSON-RPC:** um formato para pedidos e respostas escritos em JSON. Um
  **esquema** descreve a estrutura e as restrições dos dados, como os parâmetros de entrada de uma ferramenta.
- **Capacidade:** uma funcionalidade suportada. **Descoberta** permite a um cliente saber o que um
  servidor suporta; um **URI** é um identificador de um recurso.
- **Pedido com várias rondas (MRTR):** um pedido em que o servidor devolve um
  resultado que requer dados de entrada e o cliente pode tentar novamente com os dados solicitados.

## Principais objetivos de aprendizagem

No final desta lição, será capaz de:

- Compreender a arquitetura cliente-servidor do MCP.
- Identificar os papéis e as responsabilidades dos anfitriões, clientes e servidores.
- Analisar as funcionalidades fundamentais que fazem do MCP uma camada de integração flexível.
- Aprender como flui a informação no ecossistema MCP.
- Descrever um pedido seguro a uma ferramenta e testar a sua compreensão com um exemplo.

## Arquitetura do MCP: uma análise mais aprofundada

O ecossistema MCP assenta num modelo cliente-servidor. Esta estrutura modular permite que as aplicações de IA interajam eficazmente com ferramentas, bases de dados, APIs e recursos contextuais. Vamos analisar os componentes fundamentais desta arquitetura.

Na sua essência, o MCP segue uma arquitetura cliente-servidor em que uma aplicação anfitriã pode ligar-se a vários servidores:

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

- **Anfitriões MCP**: Programas como VSCode, Claude Desktop, IDEs ou ferramentas de IA que pretendem aceder a dados através do MCP
- **Clientes MCP**: Componentes do protocolo que mantêm uma relação lógica
  com um servidor; os pedidos MCP `2026-07-28` não dependem de uma
  ligação ou sessão persistente
- **Servidores MCP**: Programas leves que disponibilizam capacidades específicas através do Model Context Protocol normalizado
- **Fontes de dados locais**: Os ficheiros, bases de dados e serviços do seu computador a que os servidores MCP podem aceder de forma segura
- **Serviços remotos**: Sistemas externos disponíveis através da Internet a que os servidores MCP se podem ligar por meio de APIs.

A especificação do MCP é uma norma em evolução que utiliza versões baseadas em datas
(no formato AAAA-MM-DD). A versão estável atual do protocolo é **2026-07-28**
(verificada em 3 de dezembro de 2026). Consulte a
[especificação do protocolo 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/).

> **Versão atual:** O MCP `2026-07-28` torna o protocolo sem estado na
> camada de transporte, removendo o `initialize` handshake e os IDs de
> sessão ao nível do protocolo. Também formaliza uma estrutura de extensões e torna obsoletos
> Roots, Sampling e Logging, em favor de padrões mais recentes. Consulte
> [O que mudou no MCP: a especificação 2026-07-28](./mcp-2026-07-28.md)
> para obter uma explicação e orientações de migração. Os exemplos de código opcionais abaixo
> têm como alvo a versão `2026-07-28`; a lição sobre esta versão assinala a comparação histórica.

### 1. Anfitriões

No Model Context Protocol (MCP), **os anfitriões** são aplicações de IA que constituem a interface principal através da qual os utilizadores interagem com o protocolo. Os anfitriões coordenam vários servidores MCP através de clientes dedicados, mantendo uma relação lógica de cliente por servidor. Alguns exemplos de anfitriões incluem:

- **Aplicações de IA**: Claude Desktop, Visual Studio Code, Claude Code
- **Ambientes de desenvolvimento**: IDEs e editores de código com integração MCP  
- **Aplicações personalizadas**: Agentes e ferramentas de IA concebidos para fins específicos

**Os anfitriões** são aplicações que coordenam as interações com modelos de IA. Estas:

- **Orquestram modelos de IA**: Executam ou interagem com LLMs para gerar respostas e coordenar fluxos de trabalho de IA
- **Gerem relações com clientes**: Criam e gerem um cliente MCP para cada
  servidor utilizado pelo anfitrião
- **Controlam a interface de utilizador**: Gerem o fluxo da conversa, as interações com o utilizador e a apresentação das respostas  
- **Aplicam medidas de segurança**: Controlam as permissões, as restrições de segurança e a autenticação
- **Gerem o consentimento do utilizador**: Gerem a aprovação do utilizador para a partilha de dados e a execução de ferramentas

### 2. Clientes

**Os clientes** são componentes do protocolo criados por um anfitrião para determinados
servidores MCP. Trata-se de uma relação lógica de um para um, não de uma exigência de
ligação de rede persistente. No MCP `2026-07-28`, cada pedido é
autónomo e pode ser processado por qualquer instância do servidor.

**Os clientes** são componentes de ligação integrados na aplicação anfitriã. Estes:

- **Comunicação do protocolo**: Enviam pedidos JSON-RPC 2.0, como `tools/call`, `resources/read`, e `prompts/get`; uma mensagem de conversação do utilizador não é, por si só, um pedido MCP
- **Descoberta de capacidades**: Utilizam `server/discover` para conhecer as versões do protocolo, as capacidades e as extensões
  suportadas por um servidor
- **Execução de ferramentas**: Enviam chamadas a ferramentas autorizadas pelo anfitrião e devolvem-lhe os resultados
- **Atualizações em tempo real**: Inscrevem-se para receber notificações de alterações suportadas através de `subscriptions/listen`
- **Processamento de respostas**: Descodificam os resultados do protocolo; o anfitrião decide o que chega ao modelo e à interface de utilizador

### 3. Servidores

**Os servidores** são programas que fornecem contexto, ferramentas e capacidades aos clientes MCP. Podem ser executados localmente (na mesma máquina que o anfitrião) ou remotamente (em plataformas externas), sendo responsáveis por processar os pedidos dos clientes e fornecer respostas estruturadas. Os servidores disponibilizam funcionalidades específicas através do Model Context Protocol normalizado.

**Os servidores** são serviços que fornecem contexto e capacidades. Estes:

- **Registo de funcionalidades**: Registam e disponibilizam primitivas (recursos, prompts e ferramentas) aos clientes
- **Processamento de pedidos**: Recebem e executam chamadas a ferramentas, pedidos de recursos e pedidos de prompts provenientes dos clientes
- **Disponibilização de contexto**: Fornecem informações contextuais e dados para melhorar as respostas do modelo
- **Gestão do estado**: Mantêm o estado da aplicação através de identificadores explícitos transmitidos
  nos pedidos, quando necessário; o MCP `2026-07-28` não tem sessões ao nível do protocolo
- **Notificações em tempo real**: Enviam notificações de alterações apenas aos clientes que se inscreveram através de `subscriptions/listen`; o progresso associado a um pedido permanece no fluxo de resposta desse pedido

Qualquer pessoa pode desenvolver servidores para ampliar as capacidades dos modelos com funcionalidades especializadas, e estes suportam cenários de implementação locais e remotos.

### 4. Primitivas do servidor

Os servidores no Model Context Protocol (MCP) disponibilizam três **primitivas fundamentais** que definem os blocos de construção essenciais para interações avançadas entre clientes, anfitriões e modelos de linguagem. Estas primitivas especificam os tipos de informação contextual e de ações disponíveis através do protocolo.

Os servidores MCP podem disponibilizar qualquer combinação das três primitivas fundamentais seguintes:

#### Recursos

**Os recursos** são fontes de dados que fornecem informações contextuais às aplicações de IA. Representam conteúdo estático ou dinâmico que pode melhorar a compreensão e a tomada de decisões do modelo:

- **Dados contextuais**: Informações estruturadas e contexto para consumo por modelos de IA
- **Bases de conhecimento**: Repositórios de documentos, artigos, manuais e trabalhos de investigação
- **Fontes de dados locais**: Ficheiros, bases de dados e informações do sistema local  
- **Dados externos**: Respostas de APIs, serviços Web e dados de sistemas remotos
- **Conteúdo dinâmico**: Dados em tempo real que se atualizam com base em condições externas

Os recursos são identificados por URIs e podem ser descobertos através de `resources/list` e obtidos através de `resources/read` métodos:

```text
file:///documents/project-spec.md
database://production/users/schema
api://weather/current
```

Estes URIs são identificadores ilustrativos, não pedidos de acesso a esses sistemas.
Os recursos parametrizados são anunciados através de `resources/templates/list`.
O anfitrião escolhe o conteúdo dos recursos a incluir no contexto do modelo.

#### Prompts

**Os prompts** são modelos reutilizáveis que ajudam a estruturar interações com modelos de linguagem. Fornecem padrões de interação normalizados e fluxos de trabalho baseados em modelos:

- **Interações baseadas em modelos**: Mensagens pré-estruturadas e sugestões para iniciar conversas
- **Modelos de fluxos de trabalho**: Sequências normalizadas para tarefas e interações comuns
- **Exemplos de poucas tentativas**: Modelos com exemplos para instruir o modelo
- **Instruções selecionadas pelo anfitrião**: Modelos que o anfitrião pode incluir no contexto do modelo; não permitem que um servidor substitua as instruções de sistema do anfitrião
- **Modelos dinâmicos**: Prompts parametrizados que se adaptam a contextos específicos

Os prompts suportam a substituição de variáveis e podem ser descobertos através de `prompts/list` e obtidos com `prompts/get`:

```markdown
Generate a {{task_type}} for {{product}} targeting {{audience}} with the following requirements: {{requirements}}
```

Este é um texto de modelo ilustrativo, não uma mensagem transmitida pelo MCP nem uma sintaxe de
interpolação obrigatória. O servidor implementa a substituição de argumentos; o utilizador
normalmente escolhe um prompt através do anfitrião.

#### Ferramentas

**As ferramentas** são funções executáveis que um modelo pode propor utilizar. O anfitrião aplica as políticas e verifica o consentimento; em seguida, o seu cliente MCP envia a chamada ao servidor. As ferramentas representam os «verbos» do ecossistema MCP:

- **Funções executáveis**: Operações individuais que os modelos podem invocar com parâmetros específicos
- **Integração com sistemas externos**: Chamadas a APIs, consultas a bases de dados, operações com ficheiros e cálculos
- **Identidade única**: Cada ferramenta tem um nome, uma descrição e um esquema de parâmetros próprios
- **Entrada//saída estruturada**: As ferramentas aceitam parâmetros validados e devolvem respostas estruturadas e tipadas
- **Capacidades de ação**: Permitem que os modelos realizem ações no mundo real e obtenham dados atualizados

As ferramentas são definidas com JSON Schema para validar parâmetros e descobertas através de `tools/list` e executadas através de `tools/call`. As ferramentas também podem incluir **ícones** como metadados adicionais para uma melhor apresentação na interface de utilizador.

**Anotações de ferramentas**: As ferramentas suportam anotações comportamentais (por exemplo, `readOnlyHint`, `destructiveHint`) que descrevem o comportamento pretendido. São indicações não fidedignas, não concessões de permissões nem provas de segurança.

Esta definição conceptual de ferramenta é um dado do protocolo, não uma chamada de registo de um SDK:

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
implementação, os valores predefinidos para argumentos omitidos; uma anotação de `default` JSON Schema não preenche valores.
Ao adaptar ferramentas MCP para um fornecedor de modelos, preserve o esquema
`inputSchema`completo, incluindo `$defs`, referências e palavras-chave de composição. Não o
reconstrua apenas a partir de `properties` e `required`. Se o fornecedor não
suportar uma funcionalidade do esquema, indique essa limitação em vez de eliminar
restrições sem aviso. Mantenha a validação no servidor, mesmo que o anfitrião também valide.
Consulte as [regras finais para esquemas de ferramentas](https://modelcontextprotocol.io/specification/2026-07-28/server/tools).

## Primitivas do cliente

No Model Context Protocol (MCP), **os clientes** podem disponibilizar primitivas que permitem aos servidores solicitar capacidades adicionais à aplicação anfitriã. Estas primitivas do lado do cliente permitem implementações de servidores mais ricas e interativas, que podem aceder às capacidades dos modelos de IA e às interações com os utilizadores.

### Sampling

> **Obsoleto no MCP `2026-07-28`:** O Sampling continua disponível por motivos de
> compatibilidade, mas as novas implementações devem integrar-se diretamente com a API de um fornecedor de LLM
> . É elegível para remoção na primeira revisão da especificação
> publicada a partir de 28 de julho de 2027. Consulte
> [O que mudou no MCP: a especificação 2026-07-28](./mcp-2026-07-28.md).

**O Sampling** permite aos servidores solicitar conclusões de modelos de linguagem à aplicação de IA do cliente. Esta primitiva permite aos servidores aceder às capacidades dos LLM sem incorporarem dependências dos seus próprios modelos:

- **Acesso independente do modelo**: Os servidores podem solicitar conclusões sem incluir SDKs de LLM nem gerir o acesso a modelos
- **IA associada ao pedido**: Um servidor pode solicitar uma conclusão durante o processamento de um pedido de cliente suportado, sujeito à política do anfitrião
- **Interações recursivas com LLMs**: Suporta cenários complexos em que os servidores precisam de assistência de IA para o processamento
- **Geração de conteúdo dinâmico**: Permite aos servidores criar respostas contextuais utilizando o modelo do anfitrião
- **Suporte para chamadas a ferramentas**: Os servidores podem incluir `tools` e `toolChoice` parâmetros para permitir que o modelo do cliente invoque ferramentas durante o Sampling

Nesta revisão, o Sampling de compatibilidade incorpora `sampling/createMessage` num
pedido `InputRequiredResult`; não é uma chamada RPC independente do servidor para o cliente.

### Roots

> **Obsoleto no MCP `2026-07-28`:** Roots continuam disponíveis por motivos de
> compatibilidade, mas as novas implementações devem transmitir diretórios ou ficheiros através de
> parâmetros de ferramentas, URIs de recursos ou configuração do servidor. As raízes são elegíveis
> para remoção na primeira revisão da especificação publicada em ou após 28 de julho de
> 2027. Consulte
> [O que mudou no MCP: a especificação de 2026-07-28](./mcp-2026-07-28.md).

**Raízes** fornecem uma forma padronizada de os clientes identificarem localizações do sistema de ficheiros
relevantes para os servidores:

- **Indicações do sistema de ficheiros**: Identificam diretórios e ficheiros relevantes para o pedido
- **Autorização separada**: Não concedem acesso nem impõem um limite de segurança
- **Capacidade por pedido**: Os clientes anunciam o suporte a Raízes nos metadados do pedido
- **Identificação baseada em URI**: As raízes usam `file://` URIs para identificar diretórios e ficheiros acessíveis

No MCP `2026-07-28`, um servidor pede `roots/list` através de um
`InputRequiredResult` ao processar um pedido de cliente compatível. O cliente
devolve as raízes quando repete o pedido original.

### Solicitação de informação

**A solicitação de informação** permite que os servidores peçam informações adicionais ou confirmação aos utilizadores através da interface do cliente:

- **Pedidos de dados do utilizador**: Os servidores podem pedir informações adicionais quando forem necessárias para executar uma ferramenta
- **Caixas de diálogo de confirmação**: Pedem a aprovação do utilizador para operações sensíveis ou com impacto significativo
- **Fluxos de trabalho interativos**: Permitem que os servidores criem interações passo a passo com o utilizador
- **Recolha dinâmica de parâmetros**: Recolhe parâmetros em falta ou opcionais durante a execução de ferramentas

A solicitação de informação usa o método `elicitation/create` dentro de um
`InputRequiredResult` para recolher dados do utilizador através da interface do cliente.
O anfitrião tem de anunciar a capacidade de solicitação de informação relevante. Pode recusar
ou cancelar, e o servidor não deve presumir que haverá uma nova tentativa. A solicitação de informação por formulário
não deve recolher palavras-p-passe, tokens ou outras credenciais sensíveis.

**Solicitação de informação em modo URL**: Os servidores podem pedir uma interação Web fora de banda.
O anfitrião apresenta o destino para análise do utilizador; concluir essa interação
não constitui, por si só, autorização para executar uma ação de ferramenta não relacionada. Nesta
revisão, o cliente fica a saber o resultado repetindo o pedido original, e não
através de `notifications/elicitation/complete`.

### Registo

> **Descontinuado no MCP `2026-07-28`:** O registo continua disponível para
> compatibilidade, mas as novas implementações devem usar `stderr` com stdio e
> OpenTelemetry para observabilidade estruturada. O registo é elegível para remoção
> na primeira revisão da especificação publicada em ou após 28 de julho de 2027. Consulte
> [O que mudou no MCP: a especificação de 2026-07-28](./mcp-2026-07-28.md).

**O registo** permite que os servidores enviem mensagens de registo estruturadas aos clientes para depuração, monitorização e visibilidade operacional:

- **Suporte à depuração**: Permite que os servidores forneçam registos de execução detalhados para resolução de problemas
- **Monitorização operacional**: Envia atualizações de estado e métricas de desempenho aos clientes
- **Relatórios de erros**: Fornece contexto detalhado sobre erros e informações de diagnóstico
- **Registos de auditoria**: Cria registos abrangentes das operações e decisões do servidor

O registo de compatibilidade exige `io.modelcontextprotocol/logLevel` no
pedido de origem; sem isso, o servidor não deve emitir `_meta`; sem esse elemento, o servidor não deve emitir
`notifications/message`. `logging/setLevel` foi removido. Nunca escreva registos de diagnóstico
na saída padrão (stdout) de um servidor stdio, que está reservada para mensagens do protocolo.

## Fluxo de informação no MCP

O Model Context Protocol (MCP) define um fluxo estruturado de informação entre anfitriões, clientes, servidores e modelos. Compreender este fluxo ajuda a esclarecer como os pedidos dos utilizadores são processados e como as ferramentas e os dados externos são integrados nas respostas dos modelos.

- **O anfitrião cria um cliente**
  O anfitrião cria um cliente de protocolo para um servidor através de stdio ou HTTP transmitível, os dois transportes padrão. Os transportes personalizados exigem um acordo explícito; o WebSocket não é um transporte padrão do MCP.

- **Descoberta de versões e capacidades**
  O cliente pode chamar `server/discover` para conhecer as versões e capacidades suportadas pelo servidor. Cada pedido inclui a sua versão e as capacidades do cliente em `_meta`; nenhuma negociação de inicialização estabelece uma sessão.

- **Pedido do utilizador**  
  O utilizador interage com o anfitrião (por exemplo, introduzindo uma instrução ou um comando). O anfitrião coordena a conversa com o modelo; o cliente MCP não substitui o anfitrião nem chama o modelo em seu nome.

- **Utilização de recursos ou ferramentas**  
  - O cliente pode pedir contexto ou recursos adicionais ao servidor (como ficheiros, entradas de bases de dados ou artigos de bases de conhecimento) para enriquecer a compreensão do modelo.
  - Se o modelo propuser uma ferramenta (por exemplo, para obter dados ou efetuar um cálculo), o anfitrião verifica as permissões e qualquer aprovação necessária antes de o cliente enviar o nome e os argumentos ao servidor.

- **Execução do servidor**  
  O servidor recebe o pedido de recurso ou ferramenta, executa as operações necessárias (como executar uma função, consultar uma base de dados ou obter um ficheiro), e devolve os resultados ao cliente num formato estruturado.

- **Geração da resposta**  
  O cliente devolve o resultado do protocolo ao anfitrião. O anfitrião trata o conteúdo do servidor como dados não fidedignos e decide o que incluir na interação com o modelo.

- **Apresentação do resultado**  
  O anfitrião apresenta a resposta do modelo e os resultados relevantes de ferramentas ou recursos ao utilizador. O MCP não padroniza a API do fornecedor do modelo nem a interface do utilizador do anfitrião.

Este fluxo permite que o MCP suporte aplicações de IA avançadas, interativas e sensíveis ao contexto, ligando sem dificuldades os modelos a ferramentas e fontes de dados externas.

## Arquitetura e camadas do protocolo

O MCP é composto por duas camadas arquiteturais distintas que funcionam em conjunto para fornecer uma estrutura de comunicação completa:

### Camada de dados

A **Camada de dados** implementa o protocolo MCP central usando **JSON-RPC 2.0** como base. Esta camada define a estrutura das mensagens, a semântica e os padrões de interação:

#### Componentes principais

- **Protocolo JSON-RPC 2.0**: Todas as comunicações usam o formato padronizado de mensagens JSON-RPC 2.0 para chamadas de métodos, respostas e notificações
- **Controlo de versões e descoberta**: Declara a versão do protocolo e as capacidades do cliente em cada pedido; `server/discover` expõe o suporte do servidor
- **Primitivas do servidor**: Permite que os servidores forneçam funcionalidades essenciais através de ferramentas, recursos e instruções
- **Entrada do cliente**: Usa MRTR para solicitar dados ao utilizador (pedindo informações adicionais); Sampling e Roots mantêm-se como funcionalidades de compatibilidade descontinuadas
- **Notificações**: Separa as subscrições de alterações optativas do progresso relacionado com os pedidos

#### Funcionalidades principais

- **Negociação da versão do protocolo**: Usa versões baseadas em datas (YYYY-MM-DD) para garantir a compatibilidade
- **Descoberta de capacidades**: Os clientes podem descobrir as capacidades do servidor e declarar as suas em cada pedido
- **Estado explícito da aplicação**: O estado é indicado através de argumentos normais, como um identificador de cesto emitido pelo servidor, e não através de sessões de protocolo ocultas; um identificador nunca substitui a autorização

### Camada de transporte

A **Camada de transporte** gere os canais de comunicação, o enquadramento das mensagens e a autenticação entre os participantes do MCP:

#### Mecanismos de transporte suportados

1. **Transporte STDIO**:
   - Usa JSON delimitado por linhas novas na entrada padrão/e na saída padrão para comunicação direta entre processos
   - Adequado para processos locais na mesma máquina sem um ponto de escuta HTTP
   - Habitualmente usado para implementações locais de servidores MCP

2. **Transporte HTTP transmitível**:
   - Usa HTTP POST para mensagens do cliente para o servidor  
   - Devolve JSON ou um fluxo de eventos enviados pelo servidor, limitado ao pedido (SSE) como resposta, um fluxo de eventos através de HTTP; os clientes HTTP têm de suportar ambos
   - Permite a comunicação com servidores remotos através de redes
   - Usa a especificação de autorização OAuth do MCP para servidores remotos protegidos
   - Não tem um fluxo de eventos GET autónomo; as alterações optativas usam um fluxo de resposta `subscriptions/listen` de um pedido POST

#### Abstração de transporte

A camada de transporte abstrai os detalhes de comunicação da camada de dados, permitindo usar o mesmo formato de mensagem JSON-RPC 2.0 em todos os mecanismos de transporte. Esta abstração permite que as aplicações alternem facilmente entre servidores locais e remotos.

### Considerações de segurança

As implementações MCP têm de respeitar vários princípios de segurança essenciais para garantir interações seguras, fiáveis e protegidas em todas as operações do protocolo:

- **Consentimento e controlo do utilizador**: Os utilizadores têm de dar consentimento explícito antes de quaisquer dados serem acedidos ou operações serem efetuadas. Devem ter um controlo claro sobre os dados partilhados e as ações autorizadas, com o apoio de interfaces intuitivas para rever e aprovar as atividades.

- **Privacidade dos dados**: Os dados dos utilizadores só devem ser expostos com consentimento explícito e têm de ser protegidos por controlos de acesso adequados. As implementações MCP têm de proteger contra a transmissão não autorizada de dados e garantir a privacidade durante todas as interações.

- **Segurança das ferramentas**: Torne visíveis as ferramentas disponíveis e as respetivas invocações, permita que os utilizadores as recusem e confirme as operações sensíveis ou com consequências. O MCP não exige uma caixa de diálogo de confirmação separada para cada chamada. A autorização do lado do servidor continua a ser obrigatória, mesmo que um anfitrião tenha aprovado a chamada.

Estas são responsabilidades de implementação, não garantias fornecidas apenas por
usar MCP. No caso de HTTP, valide `Origin`, associe os pontos de escuta de desenvolvimento locais a
loopback e autentique os pedidos protegidos. Consulte os
[requisitos de segurança do transporte](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#security-%26-endpoint).

## Exemplos de código: componentes principais

Estes servidores stdio completos expõem uma `add` ferramenta. A aritmética mantém o exemplo
determinístico: não são necessárias API meteorológica, credenciais nem conta de fornecedor de modelos.
Cada SDK trata do enquadramento, da descoberta, dos metadados por pedido e dos envelopes de resultados.
Use um cliente configurado para MCP `2026-07-28`, e não um cliente apenas de `initialize`.
Estas são implementações de referência, não pré-requisitos para o exercício
conceptual. Para uma configuração guiada, execute a
[primeira lição sobre servidores](../03-GettingStarted/01-first-server/README.md) em alternativa;
esta fornece o ambiente e o fluxo de trabalho de testes.

### .NET: atributos e injeção de dependências

Com o .NET SDK 10, crie um projeto de consola e adicione os pacotes fixados:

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

Compile com `dotnet build`. Configure o cliente MCP para iniciar `dotnet` com
o caminho `ConceptsServer.dll` compilado como argumento. Use o DLL compilado
em vez de `dotnet run` para que a saída da compilação não corrompa stdout.
Os atributos descrevem a ferramenta; o anfitrião genérico do .NET regista-a e gere
o encerramento do processo do servidor. Esta abstração de alojamento do .NET não é o anfitrião de IA
descrito anteriormente nesta lição.
A versão explícita do protocolo rejeita a inicialização legada.

Fontes: [guia de início rápido do SDK# C v2.4.0](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.0/samples/QuickstartWeatherServer/Program.cs)
e a [opção de versão do protocolo](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.0/src/ModelContextProtocol.Core/Server/McpServerOptions.cs).

### Java: funcionalidades modernas do servidor

O SDK Java separa o protocolo moderno em
`io.modelcontextprotocol.modern`. Uma funcionalidade de ferramenta fornece tanto uma operação de listagem
como uma pesquisa por nome; o transporte serve o protocolo sem uma negociação
de inicialização.

Com o JDK 25 e o Maven, crie um diretório de projeto vazio e coloque nele este
`pom.xml` ficheiro:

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

Crie os diretórios `src/main/java` dentro do projeto e, em seguida, guarde este conteúdo como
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

Configure o cliente para iniciar `java` com argumentos `-cp`,
`target/classes;target/dependency/*`, e `AddServer`, usando o diretório do projeto
como diretório de trabalho. No Linux e no macOS, use `:` em vez de
`;` como separador do caminho de classes. A funcionalidade valida os argumentos antes de o
processador ser executado. Mantenha o processo ativo com `start().block()` até que stdin seja fechado.

Para um projeto Java baseado numa framework e instruções de compilação, use a
[solução Java do primeiro servidor](../03-GettingStarted/01-first-server/solution/java/README.md).
Fontes: [implementação de referência de servidor stdio moderno](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/mcp-test/src/test/java/io/modelcontextprotocol/modern/client/StdioTestServer.java)
e a [funcionalidade de ferramenta validada](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/mcp-core/src/main/java/io/modelcontextprotocol/modern/server/feature/ToolsFeature.java).

### Python: sugestões de tipo e decoradores

Use Python 3.13.17 e o pacote oficial `mcp` , não o pacote separado
de terceiros `fastmcp` :

```shell
python -m venv .venv
python -m pip --python .venv install "mcp==2.3.0"
```

Execute o comando de instalação com uma versão recente do pip que suporte `--python`, ou
ative `.venv` e execute `python -m pip install "mcp==2.3.0"`.
Guarde este conteúdo como `server.py`:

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

Configure o cliente para iniciar o interpretador Python do ambiente virtual
com o caminho absoluto `server.py` . As sugestões de tipo geram o esquema dos argumentos;
o decorador regista a função. Este servidor suporta pedidos modernos;
o SDK também suporta clientes legados, por isso configure explicitamente o cliente para
`2026-07-28` ao verificar esta lição.

Fonte: [servidor mínimo do Python SDK v2.3.0](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/docs_src/index/tutorial001.py)
e a [implementação do servidor](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/server/mcpserver/server.py).

### JavaScript: esquemas e uma fábrica de servidores

Use Node.js 26.14.0. Num diretório vazio, instale o pacote modular de servidores
e o Zod:

```shell
npm init -y
npm install --save-exact @modelcontextprotocol/server@2.4.0 zod@4.6.7
```

Guarde este conteúdo como `server.mjs` (a `.mjs` extensão ativa os módulos ES):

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

Configure o cliente para iniciar `node` com o caminho absoluto `server.mjs` .
`registerTool` associa um esquema validado à respetiva implementação.
`serveStdio` seleciona o comportamento moderno de disponibilização; ligar diretamente um servidor a
`StdioServerTransport` é o método legado neste SDK, mesmo que esteja configurado um
. `legacy: "reject"` impede uma alternativa automática acidental.

Fontes: [exemplos de registo do TypeScript SDK v2.4.0](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/server/src/server/mcp.examples.ts)
e [ponto de entrada stdio moderno](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/server/src/server/serveStdio.ts).

### Experimente a mesma operação em várias linguagens

Se já configurou um cliente moderno, envie `server/discover`e, em seguida, `tools/list`e chame `add`
com `{"a": 2, "b": 3}`. O resultado deverá representar `5`. Os SDK podem encapsular um resultado
primitivo de forma diferente, por isso inspecione `content` e, quando presente,
`structuredContent` em vez de presumir que todos os SDK devolvem texto idêntico.
Envie também um argumento não numérico e confirme que falha, em vez de produzir uma soma
com êxito. Inspecione as versões suportadas pela descoberta e os metadados reais do
pedido: um processo em execução, por si só, não prova que protocolo disponibiliza.

Os quatro servidores inline usam stdio e aguardam entrada do cliente; executar um
num terminal normal não apresenta uma resposta de chat. Mantenha exclusivamente o stdout
para mensagens MCP e use stderr para diagnósticos. Se o cliente não conseguir iniciar o
servidor, verifique o executável e o caminho absoluto do script ou DLL, o respetivo diretório
de trabalho e a versão instalada do SDK. Se a descoberta falhar, verifique se o
cliente usa `2026-07-28` em vez do handshake de inicialização mais antigo.
Inspecione o stderr do servidor, em vez de presumir que um processo em execução está
a responder. Para um cliente guiado, consulte a
[lição sobre clientes](../03-GettingStarted/02-client/README.md).

## Segurança e autorização

O MCP inclui vários conceitos e mecanismos integrados para gerir a segurança e a autorização em todo o protocolo:

1. **Controlo de permissões das ferramentas**:  
  Os clientes podem especificar que ferramentas um modelo pode usar em cada pedido ou fluxo de trabalho.
  Isto reduz a exposição acidental do modelo, mas não constitui um controlo de
  acesso do lado do servidor. O servidor tem de autorizar o chamador de forma independente em cada pedido.

2. **Autenticação**:  
  Os servidores remotos protegidos seguem a especificação de autorização OAuth do MCP.
  Valide os tokens bearer destinados ao recurso pretendido e distinga
  autenticação (quem está a chamar) de autorização (o que pode fazer).

3. **Validação**:  
  Cada ferramenta define os tipos e as restrições esperados, e o servidor tem de validar
  os argumentos antes da execução. A validação do esquema, por si só, não impede a injeção:
  use consultas parametrizadas à base de dados, APIs seguras para subprocessos e limites explícitos
  para os caminhos na implementação.

4. **Limitação de taxa**:  
  Para impedir abusos e assegurar uma utilização justa dos recursos do servidor, os servidores MCP podem
  implementar a limitação de taxa para chamadas de ferramentas e acesso a recursos. Os limites de taxa podem
  ser aplicados por utilizador, credencial, operação ou globalmente.

Ao combinar estes mecanismos, o MCP proporciona uma base segura para integrar modelos de linguagem com ferramentas externas e fontes de dados, dando aos utilizadores e programadores um controlo detalhado sobre o acesso e a utilização.

## Mensagens do protocolo e fluxo de comunicação

A comunicação MCP utiliza mensagens estruturadas **JSON-RPC 2.0** para facilitar interações claras e fiáveis entre anfitriões, clientes e servidores. O protocolo define padrões de mensagens específicos para diferentes tipos de operações:

### Tipos de mensagens principais

#### Metadados do pedido e descoberta

- **Metadados por pedido**: Cada `2026-07-28` pedido é autónomo.
  A versão do protocolo e as capacidades do cliente em `_meta` são obrigatórias. A identidade do cliente
  é uma (`clientInfo`) recomendação SHOULD: os exemplos deste curso enviam-na como uma
  convenção e aceitam pedidos sem ela. Os três elementos são declarações do próprio
  cliente, não autenticação; nunca autorize um pedido com base neles. A
  etapa `identity-is-optional` do
  [registo de comunicação 3.17](../../../03-GettingStarted/17-stateless-core/wire-transcript.json)
  testa isto.
- **`server/discover` Pedido**: Obtém as versões do protocolo suportadas, a identidade do servidor,
  as capacidades e as extensões quando o cliente precisa delas.
- **Cabeçalhos HTTP do Streamable**: Os pedidos HTTP incluem `MCP-Protocol-Version` e
  `Mcp-Method`; `tools/call`, `resources/read`, e `prompts/get` incluem também
  `Mcp-Name`, correspondendo ao `name` ou recurso `uri`. O cabeçalho do protocolo
  tem de corresponder aos metadados da versão no corpo.

O `initialize`/`notifications/initialized` handshake e os IDs de sessão ao nível do protocolo pertencem
a revisões anteriores do protocolo e não fazem parte do MCP `2026-07-28`.

#### Mensagens de descoberta

- **`tools/list` Pedido**: Descobre as ferramentas disponíveis no servidor
- **`resources/list` Pedido**: Apresenta os recursos disponíveis (fontes de dados)
- **`prompts/list` Pedido**: Obtém os modelos de prompt disponíveis

#### Mensagens de execução

- **`tools/call` Pedido**: Executa uma ferramenta específica com os parâmetros fornecidos
- **`resources/read` Pedido**: Obtém conteúdo de um recurso específico
- **`prompts/get` Pedido**: Obtém um modelo de prompt com parâmetros opcionais

#### Pedidos de entrada do lado do cliente

- **`elicitation/create`**: O servidor pede informações ao utilizador através do cliente
  enquanto processa um pedido do cliente.
- **`sampling/createMessage`**: Pedido do servidor obsoleto para conclusão de LLM.
- **`roots/list`**: Pedido do servidor obsoleto para raízes do sistema de ficheiros do cliente.

Ao abrigo de `2026-07-28`, os pedidos de entrada do servidor para o cliente usam o padrão
`InputRequiredResult` de várias viagens de ida e volta, em vez de dependerem de uma sessão persistente.

#### Mensagens de notificação

As notificações de alteração requerem um pedido `subscriptions/listen` suportado com
o filtro de subscrição correspondente e uma confirmação. Não são difundidas
para todos os clientes ligados:

- **`notifications/tools/list_changed`**: O servidor notifica o cliente de alterações às ferramentas
- **`notifications/resources/list_changed`**: O servidor notifica o cliente de alterações aos recursos  
- **`notifications/prompts/list_changed`**: O servidor notifica o cliente de alterações aos prompts

O progresso associado a um pedido `notifications/progress` requer um token de progresso do
cliente e permanece associado ao pedido que lhe deu origem, não ao fluxo de
subscrição de alterações. Os resultados concluídos e passíveis de colocação em cache de descoberta, listagem e
leitura de recursos requerem `ttlMs` e `cacheScope`; use a
validade anunciada e isole as caches privadas pelo contexto de autorização, não apenas pelo
utilizador. Não coloque em cache resultados intermédios MRTR nem resultados de novas tentativas com
`inputResponses` ou `requestState`. Consulte
[subscrições](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
e [colocação em cache](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching).

### Estrutura das mensagens

Todas as mensagens MCP seguem o formato JSON-RPC 2.0 com:

- **Mensagens de pedido**: Incluem `id` e `method`; os pedidos MCP modernos também requerem `params._meta`, apesar de o JSON-RPC base tornar `params` opcional
- **Mensagens de resposta**: Incluem `id` e um de `result` ou `error`  
- **Mensagens de notificação**: Incluem `method` e, opcionalmente, `params` (nenhum `id` nem resposta esperada)

Os objetos de resultado bem-sucedidos também requerem `resultType`: `"complete"` para um resultado final
ou `"input_required"` para um resultado intermédio MRTR. Trate um
`resultType` em falta como `"complete"` apenas se vier de um servidor com uma revisão anterior do protocolo; um servidor de 2026-07-28 TEM de o enviar. Um cliente TEM de considerar inválido qualquer
valor que não reconheça. Os erros de protocolo
`resultType` usam um
JSON-RPC; uma falha na execução de uma ferramenta pode, em alternativa, ser um resultado `error`concluído da ferramenta com
. Não trate nenhum dos dois como uma saída bem-sucedida. `isError: true`Esta comunicação estruturada assegura interações fiáveis, rastreáveis e extensíveis, que suportam cenários avançados como atualizações em tempo real, encadeamento de ferramentas e um tratamento robusto de erros.

Extensão Tasks

### No MCP

, Tasks é uma extensão oficial, não uma funcionalidade experimental do `2026-07-28`núcleo. Utiliza um
redesenhado `tasks/get`, `tasks/update`ciclo de vida;
`tasks/cancel` foi removido. A API experimental `tasks/list` Tasks não é compatível com versões anteriores desta extensão. Consulte
`2025-11-25` O que mudou no MCP: a especificação de 2026-07-28
[Tasks](./mcp-2026-07-28.md).

**fornece mecanismos duradouros de execução para obter resultados posteriormente e** acompanhar o estado:
Operações de longa duração

- **Acompanhe cálculos dispendiosos, automatização de fluxos de trabalho e processamento em lote**: Resultados diferidos
- **Consulte o estado das tarefas e obtenha os resultados quando as operações forem concluídas**: Acompanhamento do estado
- **Monitorize o progresso das tarefas através de estados de ciclo de vida definidos**: Operações em várias etapas
- **Suporte fluxos de trabalho complexos que abrangem várias interações**: As tarefas envolvem pedidos MCP padrão para permitir padrões de execução assíncrona em operações que não podem ser concluídas imediatamente.

Principais conclusões

## Arquitetura

- **O MCP utiliza uma arquitetura cliente-servidor, na qual os anfitriões gerem várias ligações de cliente a servidores**: Participantes
- **O ecossistema inclui anfitriões**: aplicações de IA (, clientes)conectores de protocolo (e servidores)fornecedores de capacidades (Mecanismos de transporte)
- **A comunicação suporta stdio**: local (e Streamable) HTTP
  remoto (remove o fluxo de eventos GET autónomo); `2026-07-28` Primitivas principais
- **Os servidores expõem ferramentas**: funções executáveis (, recursos)fontes de dados (e prompts)modelos (Primitivas do cliente)
- **A elicitação permite obter informações do utilizador, enquanto Sampling e**: Roots são mantidos apenas como funcionalidades de compatibilidade obsoletas
  Extensões
- **A extensão oficial Tasks proporciona execução duradoura**: com mecanismos para operações de longa duração
  Base do protocolo
- **Assente em JSON-RPC 2.0 com versionamento baseado em datas**: atual:
  (Capacidades em tempo real `2026-07-28`)
- **Suporta subscrições de alterações opcionais e notificações de progresso associadas a pedidos**: Segurança em primeiro lugar
- **O consentimento explícito do utilizador, a proteção da privacidade dos dados e o transporte seguro são requisitos fundamentais**: Exercício

## Pratique sem instalar nada:

Um utilizador pede a um assistente para somar 2 e 3. Identifique o anfitrião, o cliente, o servidor,

1. a ferramenta, a entrada e o resultado neste cenário.
   Indique uma ação que o anfitrião deve realizar antes de uma chamada de ferramenta com consequências relevantes.
2. Conceba uma ferramenta útil no seu domínio. Escreva o nome, os parâmetros de entrada,
3. o resultado esperado e uma situação em que um modelo a poderia sugerir.
   Verifique o seu trabalho

**A aplicação do assistente é o anfitrião, o respetivo componente MCP:** é o cliente e o programa de calculadora é o servidor. A sua
ferramenta `add` recebe
e `2` e devolve `3` . O anfitrião deve apresentar a ação e pedir `5`confirmação quando esta for sensível ou tiver consequências relevantes; o servidor tem, ainda assim, de
autorizar o pedido. A resposta da sua ferramenta poderá ser diferente.
O que se segue

---

## Continue para

a revisão de 2026-07-28 [para compreender](./mcp-2026-07-28.md) o modelo de pedidos atual e reconhecer exemplos mais antigos. Em seguida, crie um
primeiro servidor
[. A](../03-GettingStarted/01-first-server/README.md)lição sobre segurança
[segue-se à sequência introdutória de exercícios práticos](../02-Security/README.md) .
.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->