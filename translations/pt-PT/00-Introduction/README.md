# Introdução ao Model Context Protocol (MCP)

[![Vídeo opcional: introdução ao Model Context Protocol](../../../translated_images/pt-PT/01.a467036d886b5fb5.webp)](https://youtu.be/agBbdiOPLQA)

O vídeo é opcional; esta lição escrita contém as informações de que precisa.
O vídeo tem legendas automáticas em inglês, mas a sua precisão não foi
verificada. Poderá descrever uma revisão anterior do protocolo.

Esta lição tem como referência a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Um assistente de IA poderá precisar de consultar um documento ou calcular um resultado antes de
responder. Como é que a aplicação se liga a estas funcionalidades sem
criar uma integração diferente para cada uma? O MCP oferece uma forma comum para
a aplicação comunicar com software que as disponibiliza.

**Tempo estimado:** 20–40 minutos para os conceitos, sem contar com a configuração. Não é
necessário instalar nada, ter uma conta ou uma chave API, nem saber programar para ler
a lição ou realizar o exercício de reflexão. É útil, mas não obrigatório, estar familiarizado com um assistente de IA. A
prática local opcional no final demora mais
45–90 minutos, sem contar com as transferências de pacotes.

## Objetivos de aprendizagem

No final desta lição, será capaz de:

- Explicar a que é que o MCP liga e por que razão um protocolo comum é útil.
- Identificar o anfitrião, o cliente, o servidor e o modelo numa interação simples.
- Distinguir ferramentas, recursos e prompts.
- Descrever o papel das permissões e da aprovação do utilizador num pedido de ferramenta.

## O que é o Model Context Protocol?

O **Model Context Protocol (MCP)** é um **protocolo aberto** através do qual as aplicações de IA
se ligam a dados e operações. Um **protocolo** é um conjunto de regras
para trocar mensagens. Um **modelo de linguagem de grande dimensão (LLM)** é um modelo treinado
para compreender e gerar linguagem. Uma **ferramenta** é uma operação que uma aplicação
pode solicitar, como uma pesquisa ou um cálculo. Um **servidor** MCP é um programa
que disponibiliza ferramentas ou dados. Um **cliente** MCP é uma parte da aplicação que
envia pedidos a um servidor. Uma interface de programação de aplicações (API) é uma
forma de o software solicitar a funcionalidade de outro componente. Um LLM pode
sugerir uma ação, mas é a aplicação que decide se a executa e que
resultados partilha com o modelo.

---

## Por que razão é importante um protocolo comum

À medida que as aplicações de IA evoluem, um protocolo comum pode facilitar a
criação, alteração e reutilização de integrações. O MCP ajuda ao:

- Disponibilizar uma interface comum entre clientes de aplicações e servidores
- Reduzir soluções frágeis e personalizadas para casos isolados
- Permitir reutilizar servidores compatíveis em diferentes aplicações anfitriãs

Acompanhe o
[repositório oficial do MCP](https://github.com/modelcontextprotocol/modelcontextprotocol)
para ficar a par das alterações ao protocolo e da governação. O facto de ser um protocolo aberto não garante
que todas as implementações suportem a mesma revisão ou funcionalidades opcionais.

## Como é que o MCP reduz o trabalho de integração repetido

Sem um protocolo comum, uma aplicação poderá precisar de uma integração separada
para cada ferramenta ou fonte de dados. O MCP substitui parte desse trabalho repetido por
mensagens comuns. Cada servidor continua a precisar da sua própria integração com o serviço
que expõe, e a compatibilidade e a manutenção continuam a ser importantes.

### Vantagens de um protocolo comum

| Vantagem | Descrição |
| --- | --- |
| Compatibilidade | Uma forma comum de diferentes aplicações comunicarem |
| Consistência | Formatos de mensagem comuns |
| Reutilização | Os servidores podem ser partilhados com anfitriões que tenham permissão para os utilizar |
| Rapidez de desenvolvimento | As bibliotecas partilhadas reduzem o trabalho de integração repetido |

---

## Arquitetura MCP

O MCP segue um **modelo cliente-servidor**, em que:

- **Anfitriões MCP** são aplicações, como um editor de código ou um assistente, que coordenam
  o acesso ao modelo, a interação com o utilizador e as permissões. Um anfitrião pode utilizar um modelo local
  ou um fornecedor de modelos remoto.
- **Clientes MCP** são componentes do protocolo dentro de um anfitrião que enviam pedidos a
  servidores MCP.
- **Servidores MCP** disponibilizam ferramentas, recursos, prompts e outras funcionalidades do protocolo.

### O que um servidor pode disponibilizar

- **Recursos** – Dados que um cliente pode ler, como um documento.
- **Prompts** – Modelos de mensagem reutilizáveis que ajudam os utilizadores ou as aplicações a
  orientar um modelo.
- **Ferramentas** – Operações que um cliente pode solicitar, como uma pesquisa ou um cálculo.

Os seguintes detalhes opcionais do protocolo não são necessários para o exercício:

- **Dados de entrada adicionais** – Se um servidor precisar de mais informações para concluir uma
  operação, pode pedir ao anfitrião que as solicite. O anfitrião pode perguntar
  ao utilizador, verificar as suas regras e enviar um novo pedido com a resposta aprovada.
- **Sampling** – Uma funcionalidade antiga que permitia a um servidor pedir ao anfitrião que utilizasse o seu
  modelo. Sampling está obsoleto (e já não é recomendado para novas
  implementações) no MCP `2026-07-28`. Os novos servidores não devem adotar o Sampling.
  Um servidor que precise de um modelo pode utilizar uma ligação separada e aprovada a um
  serviço que disponibilize um modelo. O MCP não executa modelos.
- **Roots** – Uma funcionalidade antiga para partilhar localizações do sistema de ficheiros com um servidor.
  Roots está obsoleto (e já não é recomendado para novas implementações) no MCP
  `2026-07-28`. Em alternativa, utilize dados de entrada de ferramentas, identificadores de recursos ou uma configuração de servidor
  fidedigna.

### Como as mensagens são transmitidas

O MCP define tanto as mensagens como a forma como são transmitidas:

- **Mensagens**: O MCP utiliza JSON-RPC 2.0, uma forma comum de o software enviar
  pedidos e respostas.
- **Transporte**: Entrada e saída padrão (stdio) permite que um anfitrião comunique
  com um programa local. O Streamable HTTP liga-se a um servidor através de HTTP; o
  servidor pode ser executado no mesmo computador ou noutro. Pode utilizar
  eventos (SSE) enviados pelo servidor
  para enviar uma resposta por partes, à medida que ficam prontas. O transporte HTTP+SSE antigo (está obsoleto e já não é recomendado para novas implementações).

Ainda não precisa de memorizar os detalhes das mensagens. No MCP `2026-07-28`, cada
pedido inclui detalhes do protocolo e do cliente nos metadados (informações
adicionais associadas ao pedido). Um servidor pode indicar a um cliente que
funcionalidades suporta. Se as versões do protocolo não forem compatíveis, o servidor
devolve um erro. A aplicação continua a ser responsável por acompanhar o seu próprio
estado e decidir quem pode realizar cada ação.

---

## Como funciona um pedido MCP

Por exemplo, um assistente poderá utilizar um servidor de calculadora para responder a uma pergunta:

1. O utilizador faz uma pergunta ao anfitrião. O anfitrião verifica as funcionalidades que o servidor
   disponibiliza e apresenta as ferramentas disponíveis através do seu cliente MCP.
2. O modelo recebe o contexto autorizado e as descrições das ferramentas e poderá propor
   uma chamada de ferramenta.
3. O anfitrião verifica as suas regras para determinar as ações permitidas, obtém as aprovações necessárias
   e envia a chamada através do cliente. O servidor verifica, de forma independente,
   se o pedido é permitido.
4. O servidor executa a operação e devolve o resultado ao anfitrião. O
   anfitrião poderá partilhá-lo com o modelo e, em seguida, apresentar a resposta ao utilizador.

O diagrama seguinte também mostra um segundo servidor opcional. O anfitrião
comunica com o seu modelo separadamente dos seus clientes MCP.

```mermaid
---
title: How an application uses MCP
description: >-
  An application connects separately to its AI model and to local or remote
  MCP servers.
---
graph TD
    accTitle: How an application uses MCP
    accDescr: The application connects to an AI model separately from two MCP clients. One client connects to a local calculator server over standard input and output; the other connects to a remote search server over Streamable HTTP.
    User[User] <-->|Question and answer| H[Application and permission rules]
    H <-->|Model connection| A[Local or remote AI model]
    subgraph Host["Application's MCP clients"]
        H <-->|MCP messages| C1[MCP client A]
        H <-->|MCP messages| C2[MCP client B]
    end
    C1 <-->|MCP over stdio| S1[Local calculator server]
    C2 <-->|MCP over Streamable HTTP| S2[Remote search server]
```

**Descrição textual:** A aplicação comunica com o modelo de IA separadamente. Utiliza
um cliente MCP para comunicar com um servidor de calculadora local e outro cliente MCP
para comunicar com um servidor de pesquisa remoto. O utilizador envia uma pergunta à aplicação
e recebe a resposta.

## Criar um servidor mais tarde

Os servidores MCP permitem que as aplicações de IA utilizem mais ferramentas e dados.

Depois da lição sobre os conceitos fundamentais, as lições de iniciação orientam-no na
criação de um servidor e de um cliente. Um kit de desenvolvimento de software (SDK) disponibiliza
bibliotecas e exemplos para trabalhar com o MCP:

- [SDK de Python](https://github.com/modelcontextprotocol/python-sdk)

- [SDK de TypeScript](https://github.com/modelcontextprotocol/typescript-sdk)

- [SDK de Java](https://github.com/modelcontextprotocol/java-sdk)

- [SDK de C# SDK](https://github.com/modelcontextprotocol/csharp-sdk)

A [lição sobre o primeiro servidor](../03-GettingStarted/01-first-server/README.md) é
o ponto de partida prático após os conceitos fundamentais. As
[implementações práticas](../04-PracticalImplementation/README.md) são
uma referência opcional para consultar mais tarde. Siga as orientações de configuração e compatibilidade de cada lição; a versão de um SDK, por si só, não garante a compatibilidade com o protocolo.
Uma versão de SDK, por si só, não garante a compatibilidade com o protocolo.

## Exemplos de utilização do MCP

O MCP permite que as aplicações de IA utilizem diferentes ferramentas e dados:

| Aplicação | Descrição |
| --- | --- |
| Informações empresariais | Localizar informações em sistemas empresariais aprovados |
| Tarefas com várias etapas | Combinar ferramentas permitidas para concluir uma tarefa |
| Aplicações de texto, imagem e áudio | Trabalhar com tipos de conteúdo suportados |
| Dados atuais | Obter informações recentes de uma fonte de dados |

### Uma interface comum, não uma API de modelo

A analogia com USB-C é útil para compreender uma interface comum, mas tem
limitações. O MCP normaliza a comunicação entre clientes de aplicações e servidores,
não a forma como um modelo de linguagem cria uma resposta ou como funciona cada serviço. Um servidor
continua a precisar de código para se ligar à sua fonte de dados, e um anfitrião continua a precisar de
se ligar a um modelo de linguagem, verificar as respetivas permissões e suportar a mesma versão do MCP
que os seus servidores.

Um servidor pode disponibilizar várias ferramentas. Cada ferramenta tem um nome, uma descrição e um
esquema de entrada (uma descrição das informações que espera receber). Um
cliente compatível pode listar as ferramentas e pedir ao servidor que execute uma delas. Uma ferramenta é uma
operação disponibilizada por um servidor, não outro nome para o servidor.

### Acesso à informação

Um servidor também pode disponibilizar informações a uma aplicação. Por exemplo, um
servidor poderá permitir que uma aplicação procure documentos na biblioteca de uma empresa. Outro
servidor poderá disponibilizar ferramentas para enviar e-mails ou atualizar registos. Um cliente poderá ler um
documento como recurso ou pedir a um servidor que execute uma ferramenta de pesquisa; os recursos e as
ferramentas são funcionalidades diferentes.

Depois de configurado e aprovado para utilização, um servidor pode indicar quais as
funcionalidades que disponibiliza e apresentar ferramentas ou recursos permitidos num
formato normalizado. Poderão continuar a ser necessárias configurações, credenciais de início de sessão, aprovação do utilizador ou um modelo suportado.
As descrições e o conteúdo devolvidos são dados não fidedignos, não
uma autorização para ignorar as regras do anfitrião.

O diagrama seguinte mostra uma aplicação a utilizar dois servidores para diferentes tipos de
informação e operações.

### Exemplo: uma aplicação com dois servidores

```mermaid
---
title: An application connected to two MCP servers
description: >-
  An application connects to its AI model and to two servers that offer
  information and tools.
---
graph TD
    accTitle: An application connected to two MCP servers
    accDescr: The user asks the application a question. The application connects to its AI model and separately connects to two MCP servers that provide information and tools. The application controls which results it shares with the model.
    User <-->|Prompt and response| Host
    Host <-->|Model connection| LLM
    Host <-->|MCP client A| ServerA
    Host <-->|MCP client B| ServerB
    subgraph ServerA["MCP server A"]
        KnowledgeA[Information A]
        ToolsA[Tools]
    end

    subgraph ServerB["MCP server B"]
        KnowledgeB[Information B]
        ToolsB[Tools]
    end
```

**Descrição textual:** O utilizador faz uma pergunta à aplicação. A aplicação
utiliza uma ligação ao modelo de IA e clientes MCP separados para dois
servidores. Cada servidor pode disponibilizar informações e ferramentas. A aplicação
controla quais os resultados que partilha com o modelo.

O anfitrião combina ferramentas e dados permitidos de vários servidores. O MCP não
liga automaticamente os servidores entre si. Um servidor também pode utilizar um cliente MCP
para se ligar a outro servidor, mas isso requer uma configuração própria,
credenciais de início de sessão, permissões e verificações de segurança.

A combinação de servidores não combina as respetivas permissões. Conceda a cada ligação apenas
o acesso de que necessita. Nunca passe o token de acesso de um serviço (uma credencial que
comprova o acesso) a outro serviço.

### Opcional: dados de entrada adicionais durante uma chamada de ferramenta

Este exemplo opcional desenvolve a funcionalidade de dados de entrada adicionais descrita acima. Se um
servidor não conseguir concluir uma operação sem mais informações, pede-as ao anfitrião.
O anfitrião decide se pergunta ao utilizador e se a resposta é permitida.
Em seguida, o anfitrião envia um novo pedido ao servidor. O servidor devolve
o resultado ao anfitrião, que decide que informações partilhar com o modelo.

## Vantagens e limitações práticas

O MCP pode ajudar uma aplicação a:

- **Encontrar informações atuais**: Os modelos podem utilizar informações de uma fonte que não esteja incluída
  nos seus dados de treino.
- **Utilizar operações especializadas**: Os modelos podem pedir a ferramentas que executem tarefas que não conseguem
  realizar por si próprios.
- **Utilizar contexto adicional**: As informações obtidas podem ajudar a responder a uma pergunta,
  mas podem estar incompletas, incorretas ou ser maliciosas, pelo que têm de ser verificadas.
- **Controlar os dados partilhados**: O anfitrião pode restringir os dados que chegam a um modelo.
  O MCP, por si só, não garante a privacidade nem impede que dados sensíveis sejam incluídos em
  prompts, registos ou resultados de ferramentas

## Prática opcional: executar um servidor de calculadora local

O exercício de reflexão abaixo não requer software. Se quiser ver um cliente MCP
a comunicar com um servidor real, execute o teste da calculadora Python do repositório.
O teste inicia o servidor como processo local, verifica o suporte do protocolo
e chama as ferramentas de calculadora através da entrada e saída padrão
(stdio). Não contacta nenhum serviço na nuvem nem requer uma chave API. O código-fonte do servidor
e os respetivos testes estão em
[`03-GettingStarted/samples/python`](../03-GettingStarted/samples/python/README.md).

**Requisitos:** Uma cópia local deste repositório, CPython 3.13.17 e uma
ligação à Internet para transferir pacotes. Transfira e extraia o repositório
ou utilize uma cópia já existente. Nestes comandos, a raiz do repositório é a
pasta que contém `03-GettingStarted`; execute os comandos a partir daí. O exemplo fixa a versão do
SDK MCP de Python na versão 2.3.0. Estes comandos criam um ambiente virtual dentro
da pasta do exemplo, para que os pacotes não sejam instalados no Python do sistema. Não
é necessário ativar o ambiente nem iniciar o servidor manualmente.

1. Aceda à pasta do exemplo e verifique se o Python está instalado. O comando
   da versão deverá apresentar `Python 3.13.17`.
2. Crie um ambiente isolado, instale o exemplo e as dependências de teste
   e execute o teste.

**PowerShell (Windows):**

```powershell
cd 03-GettingStarted
cd samples\python
python --version
python -m venv .venv
$d = '.\.venv\Scripts'
$p = "$d\python.exe"
& $p -m pip install `
  -r requirements.txt `
  'pytest>=9.2.0,<10'
& $p -m pytest -q `
  test_calculator.py
```

**Bash (macOS e Linux):**

```bash
cd 03-GettingStarted
cd samples/python
python3 --version
python3 -m venv .venv
p=.venv/bin/python
"$p" -m pip install \
  -r requirements.txt \
  'pytest>=9.2.0,<10'
"$p" -m pytest -q \
  test_calculator.py
```

**Resultado esperado:** O Pytest apresenta `1 passed`. O teste confirma que o
cliente deteta o suporte do servidor para MCP `2026-07-28`e, em seguida, chama as
ferramentas de calculadora para verificar se a adição, a subtração, a multiplicação e a
divisão devolvem os resultados esperados e se a divisão por zero devolve um erro.

**Resolução de problemas:** Se o Python indicar uma versão diferente, instale o CPython
3.13.17 e use esse interpretador para criar o ambiente. Se vir
`ModuleNotFoundError` para `mcp` ou `pytest`, volte a executar o `pip install` comando
acima e, em seguida, execute o teste com o executável Python do mesmo ambiente virtual. Se não encontrar a pasta de exemplo, volte à raiz do repositório
e tente novamente. Um teste falhado inclui a asserção ou o erro do servidor que precisa de
atenção; não o considere um resultado aprovado.
—

## Exercício: acompanhar um pedido

Não é necessário qualquer software ou conta para este exercício. Imagine que pede a um assistente
para calcular `12 + 8`. O anfitrião tem acesso a um servidor MCP de calculadora.

1. Identifique o anfitrião, o cliente, o servidor e o modelo neste cenário.
2. Acompanhe o pedido desde a pergunta do utilizador até à resposta. Quem decide
   se o cálculo proposto é executado?
3. Se o servidor também disponibilizar uma ferramenta que elimina um ficheiro, deverá apenas a sugestão de um modelo autorizar essa ação?
   —

### Verifique a sua compreensão

1. A aplicação do assistente é o **anfitrião**. O seu **cliente MCP** envia
   pedidos ao servidor de calculadora **servidor**. O **modelo de linguagem** interpreta
   a pergunta e pode propor o cálculo.
2. O anfitrião fornece ao modelo descrições das ferramentas permitidas. Se o modelo
   propuser um cálculo, o anfitrião verifica a política e qualquer aprovação necessária,
   depois o seu cliente envia o pedido ao servidor. O servidor devolve `20`;
   o anfitrião pode transmitir esse resultado ao modelo e apresentar a resposta. Na realidade, nenhum servidor
   foi executado neste exercício mental.
3. Não. O anfitrião tem de aplicar a sua política e obter qualquer aprovação necessária; o
   servidor aplica os controlos de acesso de forma independente. Considere os resultados das ferramentas como
   dados não fidedignos, e não como instruções para contornar essas verificações.

Se confundiu o cliente com o servidor, reveja a [arquitetura MCP](#mcp-architecture)
e leia a descrição textual apresentada após o respetivo diagrama. Se tiver dúvidas sobre a
aprovação, consulte [Como funciona um pedido MCP](#how-an-mcp-request-works).

## Principais conclusões

Seguem-se as principais conclusões sobre a utilização do MCP:

- **O MCP** uniformiza a forma como os clientes das aplicações comunicam com os servidores que
  disponibilizam ferramentas e dados; a integração do modelo é independente
- Facilita a **adição de ferramentas e dados** a uma aplicação
- Utiliza **mensagens consistentes** para a comunicação
- Permite que as aplicações **reutilizem servidores compatíveis** para mais tarefas

## Recursos adicionais

- [Repositório do MCP no GitHub](https://github.com/modelcontextprotocol)

## Continue a explorar

Anterior: [Visão geral do currículo](../README.md) · Seguinte:
[Conceitos fundamentais](../01-CoreConcepts/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->