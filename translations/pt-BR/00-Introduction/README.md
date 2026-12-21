# Introdução ao Model Context Protocol (MCP)

[![Vídeo opcional: introdução ao Model Context Protocol](../../../translated_images/pt-BR/01.a467036d886b5fb5.webp)](https://youtu.be/agBbdiOPLQA)

O vídeo é opcional; esta aula por escrito contém as informações necessárias.
O vídeo tem legendas automáticas em inglês, mas a precisão delas não foi
verificada. Ele pode descrever uma revisão anterior do protocolo.

Esta aula aborda a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Um assistente de IA talvez precise consultar um documento ou calcular um resultado antes de
responder. Como o aplicativo dele se conecta a esses recursos sem
criar uma integração diferente para cada um? O MCP oferece uma maneira compartilhada de
o aplicativo se comunicar com softwares que os disponibilizam.

**Tempo estimado:** 20–40 minutos para os conceitos, sem contar a configuração. Não é necessário
instalar nada, ter uma conta ou uma chave de API, nem saber programar para ler
a aula ou concluir o exercício de reflexão. Ter familiaridade com um assistente de IA
ajuda, mas não é necessário. A prática local opcional no final leva mais
45–90 minutos, sem contar o download dos pacotes.

## Objetivos de aprendizagem

Ao final desta aula, você poderá:

- Explicar a que o MCP conecta e por que um protocolo comum é útil.
- Identificar o host, o cliente, o servidor e o modelo em uma interação simples.
- Diferenciar ferramentas, recursos e prompts.
- Descrever onde as permissões e a aprovação do usuário se encaixam em uma solicitação de ferramenta.

## O que é o Model Context Protocol?

O **Model Context Protocol (MCP)** é um **protocolo aberto** por meio do qual aplicativos de IA
se conectam a dados e operações. Um **protocolo** é um conjunto de regras
para trocar mensagens. Um **modelo de linguagem grande (LLM)** é um modelo treinado
para compreender e gerar linguagem. Uma **ferramenta** é uma operação que um aplicativo
pode solicitar, como uma pesquisa ou um cálculo. Um **servidor** MCP é um programa
que disponibiliza ferramentas ou dados. Um **cliente** MCP é uma parte do aplicativo que
envia solicitações a um servidor. Uma interface de programação de aplicativos (API) é uma
maneira de um software solicitar a funcionalidade de outro componente. Um LLM pode
sugerir uma ação, mas o aplicativo decide se deve executá-la e quais
resultados compartilhar com o modelo.

---

## Por que um protocolo compartilhado é importante

À medida que os aplicativos de IA crescem, um protocolo compartilhado pode facilitar a
criação, a alteração e a reutilização de integrações. O MCP ajuda a:

- Oferecer uma interface comum entre clientes de aplicativos e servidores
- Reduzir soluções personalizadas frágeis e criadas para casos específicos
- Permitir a reutilização de servidores compatíveis em diferentes aplicativos host

Acompanhe o
[repositório oficial do MCP](https://github.com/modelcontextprotocol/modelcontextprotocol)
para conferir mudanças no protocolo e sua governança. Ser um protocolo aberto não garante
que toda implementação ofereça suporte à mesma revisão ou aos mesmos recursos opcionais.

## Como o MCP reduz o trabalho repetido de integração

Sem um protocolo compartilhado, um aplicativo talvez precise de uma integração separada
para cada ferramenta ou fonte de dados. O MCP substitui parte desse trabalho repetido por
mensagens comuns. Cada servidor ainda precisa de sua própria integração com o serviço
que expõe, e a compatibilidade e a manutenção continuam sendo importantes.

### Benefícios de um protocolo compartilhado

| Benefício | Descrição |
| --- | --- |
| Compatibilidade | Uma maneira comum para diferentes aplicativos se comunicarem |
| Consistência | Formatos de mensagem comuns |
| Reutilização | Servidores podem ser compartilhados com hosts que tenham permissão para usá-los |
| Velocidade de desenvolvimento | Bibliotecas compartilhadas reduzem o trabalho repetido de integração |

---

## Arquitetura do MCP

O MCP segue um **modelo cliente-servidor**, em que:

- **Hosts MCP** são aplicativos, como um editor de código ou assistente, que coordenam
  o acesso ao modelo, a interação com o usuário e as permissões. Um host pode usar um modelo local
  ou um provedor de modelos remoto.
- **Clientes MCP** são componentes do protocolo dentro de um host que enviam solicitações aos
  servidores MCP.
- **Servidores MCP** disponibilizam ferramentas, recursos, prompts e outros recursos do protocolo.

### O que um servidor pode oferecer

- **Recursos** – Dados que um cliente pode ler, como um documento.
- **Prompts** – Modelos de mensagem reutilizáveis que ajudam usuários ou aplicativos a
  orientar um modelo.
- **Ferramentas** – Operações que um cliente pode solicitar, como uma pesquisa ou um cálculo.

Os detalhes opcionais do protocolo a seguir não são necessários para o exercício:

- **Informações adicionais** – Se um servidor precisar de mais informações para concluir uma
  operação, ele pode pedir ao host que solicite essas informações. O host pode perguntar
  ao usuário, verificar suas regras e enviar uma nova solicitação com a resposta aprovada.
- **Sampling** – Um recurso antigo que permitia a um servidor pedir ao host que usasse seu
  modelo. Sampling está obsoleto (e não é mais recomendado para novas
  implementações) no MCP `2026-07-28`. Novos servidores não devem adotar Sampling.
  Um servidor que precise de um modelo pode usar uma conexão separada e aprovada com um
  serviço que forneça um modelo. O MCP não executa modelos.
- **Roots** – Um recurso antigo para compartilhar locais do sistema de arquivos com um servidor.
  Roots está obsoleto (e não é mais recomendado para novas implementações) no MCP
  `2026-07-28`. Em vez disso, use entradas de ferramentas, identificadores de recursos ou uma
  configuração confiável do servidor.

### Como as mensagens são transmitidas

O MCP define tanto as mensagens quanto a forma como são transmitidas:

- **Mensagens**: O MCP usa JSON-RPC 2.0, uma maneira comum de softwares enviarem
  solicitações e respostas.
- **Transporte**: Entrada e saída padrão (stdio) permite que um host se comunique
  com um programa local. O Streamable HTTP se conecta a um servidor por HTTP; o
  servidor pode ser executado no mesmo computador ou em outro. Ele pode usar
  eventos (SSE) enviados pelo servidor para transmitir uma resposta em partes, à medida que ficam prontas. O transporte HTTP+SSE
  mais antigo está obsoleto (e não é mais recomendado para novas implementações).

Você ainda não precisa memorizar os detalhes das mensagens. No MCP `2026-07-28`, cada
solicitação inclui detalhes do protocolo e do cliente nos metadados (informações
adicionais anexadas à solicitação). Um servidor pode informar a um cliente quais
recursos ele oferece. Se as versões do protocolo forem incompatíveis, o servidor
retornará um erro. O aplicativo continua sendo responsável por acompanhar seu próprio
estado e decidir quem pode executar cada ação.

---

## Como funciona uma solicitação MCP

Por exemplo, um assistente poderia usar um servidor de calculadora para responder a uma pergunta:

1. O usuário faz uma pergunta ao host. O host verifica quais recursos o servidor
   oferece e lista as ferramentas disponíveis por meio de seu cliente MCP.
2. O modelo recebe o contexto permitido e as descrições das ferramentas e pode propor
   uma chamada de ferramenta.
3. O host verifica suas regras para determinar as ações permitidas, obtém as aprovações necessárias
   e envia a chamada pelo cliente. O servidor verifica de forma independente
   se a solicitação é permitida.
4. O servidor executa a operação e retorna o resultado ao host. O
   host pode compartilhá-lo com o modelo e, em seguida, exibe a resposta ao usuário.

O diagrama a seguir também mostra um segundo servidor opcional. O host
se comunica com seu modelo separadamente de seus clientes MCP.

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

**Descrição textual:** O aplicativo se comunica separadamente com o modelo de IA. Ele
usa um cliente MCP para se comunicar com um servidor de calculadora local e outro cliente MCP
para se comunicar com um servidor de pesquisa remoto. O usuário envia uma pergunta ao aplicativo
e recebe a resposta.

## Crie um servidor mais tarde

Os servidores MCP permitem que aplicativos de IA usem mais ferramentas e dados.

Após a aula sobre os conceitos fundamentais, as aulas para começar orientam você
na criação de um servidor e de um cliente. Um kit de desenvolvimento de software (SDK) oferece
bibliotecas e exemplos para trabalhar com o MCP:

- [SDK de Python](https://github.com/modelcontextprotocol/python-sdk)

- [SDK de TypeScript](https://github.com/modelcontextprotocol/typescript-sdk)

- [SDK de Java](https://github.com/modelcontextprotocol/java-sdk)

- [SDK de C# SDK](https://github.com/modelcontextprotocol/csharp-sdk)

A [aula sobre o primeiro servidor](../03-GettingStarted/01-first-server/README.md) é
o ponto de partida prático após os conceitos fundamentais. As
[implementações práticas](../04-PracticalImplementation/README.md) são
uma referência opcional para consultar mais adiante. Siga as instruções de configuração e compatibilidade de cada aula; usar apenas uma versão do SDK não garante compatibilidade com o protocolo.
O uso de uma versão do SDK, por si só, não garante compatibilidade com o protocolo.

## Exemplos de uso do MCP

O MCP permite que aplicativos de IA usem diferentes ferramentas e dados:

| Aplicativo | Descrição |
| --- | --- |
| Informações empresariais | Encontrar informações em sistemas empresariais aprovados |
| Tarefas com várias etapas | Combinar ferramentas permitidas para concluir uma tarefa |
| Aplicativos de texto, imagem e áudio | Trabalhar com tipos de conteúdo compatíveis |
| Dados atuais | Recuperar informações recentes de uma fonte de dados |

### Uma interface compartilhada, não uma API de modelo

A analogia com USB-C é útil para entender uma interface compartilhada, mas tem
limitações. O MCP padroniza a comunicação entre clientes de aplicativos e servidores,
não a maneira como um modelo de linguagem cria uma resposta nem o funcionamento de cada serviço. Um servidor
ainda precisa de código para se conectar à sua fonte de dados, e um host ainda precisa
se conectar a um modelo de linguagem, verificar suas permissões e oferecer suporte à mesma versão do MCP
que seus servidores.

Um servidor pode oferecer várias ferramentas. Cada ferramenta tem um nome, uma descrição e um
esquema de entrada (uma descrição das informações que ela espera). Um
cliente compatível pode listar as ferramentas e solicitar ao servidor que execute uma delas. Uma ferramenta é uma
operação oferecida por um servidor, não outro nome para o servidor.

### Acesso a informações

Um servidor também pode disponibilizar informações para um aplicativo. Por exemplo, um
servidor pode permitir que um aplicativo encontre documentos na biblioteca de uma empresa. Outro
servidor pode oferecer ferramentas para enviar e-mails ou atualizar registros. Um cliente pode ler um
documento como recurso ou pedir a um servidor que execute uma ferramenta de pesquisa; recursos e
ferramentas são recursos diferentes.

Depois que um servidor é configurado e aprovado para uso, o host pode descobrir quais
recursos ele oferece e listar ferramentas ou recursos permitidos por meio de um formato
padrão. Ainda podem ser necessárias configurações, credenciais de acesso, aprovação do usuário ou um modelo compatível.
Descrições e conteúdos retornados são dados não confiáveis, não
uma permissão para ignorar as regras do host.

O diagrama a seguir mostra um aplicativo usando dois servidores para obter diferentes
informações e operações.

### Exemplo: um aplicativo com dois servidores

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

**Descrição textual:** O usuário faz uma pergunta ao aplicativo. O aplicativo
usa uma conexão com um modelo de IA e clientes MCP separados para dois
servidores. Cada servidor pode fornecer informações e ferramentas. O aplicativo
controla quais resultados compartilhar com o modelo.

O host combina ferramentas e dados permitidos de vários servidores. O MCP não
conecta servidores uns aos outros automaticamente. Um servidor também pode usar um cliente MCP
para se conectar a outro servidor, mas isso requer sua própria configuração,
credenciais de acesso, permissões e verificações de segurança.

Combinar servidores não combina as permissões deles. Conceda a cada conexão apenas
o acesso necessário. Nunca passe o token de acesso de um serviço (uma credencial que
comprova o acesso) a outro serviço.

### Opcional: informações adicionais durante uma chamada de ferramenta

Este exemplo opcional detalha o recurso de informações adicionais apresentado acima. Se um
servidor não puder concluir uma operação sem mais informações, ele as solicita ao host.
O host decide se deve perguntar ao usuário e se a resposta é
permitida. Em seguida, o host envia uma nova solicitação ao servidor. O servidor retorna
o resultado ao host, que decide quais informações compartilhar com o modelo.

## Benefícios práticos e limitações

O MCP pode ajudar um aplicativo a:

- **Encontrar informações atuais**: Os modelos podem usar informações de fontes além
  dos dados de treinamento.
- **Usar operações especializadas**: Os modelos podem solicitar que ferramentas executem tarefas que não conseguem
  realizar por conta própria.
- **Usar contexto adicional**: As informações recuperadas podem ajudar a responder a uma pergunta,
  mas podem estar incompletas, incorretas ou ser maliciosas e precisam ser verificadas.
- **Controlar os dados compartilhados**: O host pode restringir quais dados chegam a um modelo.
  O MCP, por si só, não garante privacidade nem impede que dados confidenciais sejam incluídos
  em prompts, registros ou resultados de ferramentas

## Prática opcional: execute um servidor de calculadora local

O exercício de reflexão abaixo não exige nenhum software. Se quiser ver um cliente MCP
se comunicar com um servidor real, execute o teste de calculadora Python do repositório.
O teste inicia o servidor como um processo local, verifica o suporte ao protocolo
e chama as ferramentas de calculadora dele por meio da entrada e saída padrão
(stdio). Ele não chama um serviço em nuvem nem exige uma chave de API. O código-fonte do servidor
e os testes estão em
[`03-GettingStarted/samples/python`](../03-GettingStarted/samples/python/README.md).

**Requisitos:** Uma cópia local deste repositório, CPython 3.13.17 e uma
conexão com a internet para baixar pacotes. Baixe e extraia o repositório
ou use uma cópia já existente. Nestes comandos, a raiz do repositório é a
pasta que contém `03-GettingStarted`; comece nela. O exemplo fixa a versão do
SDK MCP para Python em 2.3.0. Estes comandos criam um ambiente virtual dentro
da pasta de exemplo, para que os pacotes não sejam instalados no Python do sistema. Você
não precisa ativar o ambiente nem iniciar o servidor por conta própria.

1. Acesse a pasta de exemplo e verifique se o Python está instalado. O comando
   de versão deve informar `Python 3.13.17`.
2. Crie um ambiente isolado, instale as dependências do exemplo e do teste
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

**Resultado esperado:** O Pytest informa `1 passed`. O teste confirma que o
cliente descobre o suporte do servidor ao MCP `2026-07-28`, e então chama o
ferramentas de calculadora para verificar se adição, subtração, multiplicação e
divisão retornam os resultados esperados e se a divisão por zero retorna um erro.

**Solução de problemas:** Se o Python informar uma versão diferente, instale o CPython
3.13.17 e use esse interpretador para criar o ambiente. Se você vir
`ModuleNotFoundError` for `mcp` or `pytest`, execute novamente o `pip install` command
acima e, em seguida, execute o teste com o executável Python do mesmo ambiente virtual. Se não encontrar a pasta de exemplo, volte à raiz do repositório
e tente novamente. Um teste com falha inclui a asserção ou o erro do servidor que precisa de atenção; não o considere aprovado.
e tente novamente. Um teste com falha inclui a asserção ou o erro do servidor que precisa de atenção; não o considere aprovado.
e tente novamente. Um teste com falha inclui a asserção ou o erro do servidor que precisa de atenção; não o considere aprovado.

## Exercício: acompanhe uma solicitação

Nenhum software ou conta é necessário para este exercício. Imagine pedir a um assistente
para calcular `12 + 8`. Seu host tem acesso a um servidor MCP de calculadora.

1. Identifique o host, o cliente, o servidor e o modelo nesse cenário.
2. Acompanhe a solicitação desde a pergunta do usuário até a resposta. Quem decide
   se o cálculo proposto será executado?
3. Se o servidor também oferecer uma ferramenta que exclui um arquivo, a sugestão de um modelo, por si só, deve autorizar essa ação?
   a sugestão de um modelo, por si só, deve autorizar essa ação?

### Verifique sua compreensão

1. O aplicativo do assistente é o **host**. Seu **cliente MCP** envia
   solicitações à calculadora **servidor**. O **modelo de linguagem** interpreta
   a pergunta e pode propor o cálculo.
2. O host fornece ao modelo as descrições das ferramentas permitidas. Se o modelo propuser um cálculo, o host verifica a política e qualquer aprovação necessária,
   O host fornece ao modelo as descrições das ferramentas permitidas. Se o modelo propuser um cálculo, o host verifica a política e qualquer aprovação necessária,
   em seguida, seu cliente envia a solicitação ao servidor. O servidor retorna `20`;
   o host pode passar esse resultado ao modelo e mostrar a resposta. Nenhum servidor foi realmente executado neste exercício mental.
   foi realmente executado neste exercício mental.
3. Não. O host precisa aplicar sua política e obter qualquer aprovação necessária; o servidor aplica o controle de acesso de forma independente. Trate os resultados das ferramentas como
   dados não confiáveis, não como instruções para ignorar essas verificações.
   dados não confiáveis, não como instruções para ignorar essas verificações.

Se você confundiu o cliente com o servidor, consulte novamente [a arquitetura do MCP](#mcp-architecture)
e leia a descrição textual alternativa após o diagrama. Se tiver dúvidas sobre
a aprovação, consulte [Como funciona uma solicitação MCP](#how-an-mcp-request-works).

## Principais conclusões

Estas são as principais conclusões sobre o uso do MCP:

- **O MCP** padroniza a comunicação entre clientes de aplicativos e servidores que
  oferecem ferramentas e dados; a integração com modelos é separada
- Facilita **a adição de ferramentas e dados** a um aplicativo
- Usa **mensagens consistentes** para a comunicação
- Permite que os aplicativos **reutilizem servidores compatíveis** para mais tarefas

## Recursos adicionais

- [Repositório do MCP no GitHub](https://github.com/modelcontextprotocol)

## Continue a jornada

Anterior: [Visão geral do currículo](../README.md) · Próximo:
[Conceitos fundamentais](../01-CoreConcepts/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->