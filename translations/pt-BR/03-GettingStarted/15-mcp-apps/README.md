# MCP Apps

Esta lição tem como alvo [a especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nível:** Avançado; opcional. **Estimativa de duração:** 60–120 minutos, sem incluir
a configuração. **Pré-requisito:** Criar e testar um servidor no
[percurso de aprendizagem principal](../README.md#your-learning-path).

**Percurso opcional:** Explore
[elicitação MRTR](../../05-AdvancedTopics/mcp-protocol-features/README.md) ou
volte ao [percurso de aprendizagem](../README.md#your-learning-path).

O MCP Apps permite que um servidor forneça uma interface interativa junto com o resultado de uma
ferramenta. Um host compatível pode exibir essa interface para que a pessoa possa trabalhar
com o resultado sem criar um frontend separado.

## Visão geral

Esta lição apresenta a extensão MCP Apps e mostra como criar e
testar um app simples em um host compatível.

## Objetivos de aprendizagem

Para obter o exemplo completo em TypeScript em `code/typescript/my-app`, execute
`npm ci` seguido de `npm test` nesse diretório. O teste compila a interface
e usa um cliente oficial do SDK por stdio para chamar todas as ferramentas e ler todos os
recursos. Os exemplos usam o SDK modular 2.4.0, a extensão MCP Apps 2.0.4,
e o protocolo `2026-07-28`.

Ao final desta lição, você poderá:

- Explicar o que são MCP Apps.
- Saber quando usar MCP Apps.
- Criar e integrar seus próprios MCP Apps.

## MCP Apps: como funciona

A ideia do MCP Apps é fornecer uma resposta que seja essencialmente um componente a ser renderizado. Esse componente pode incluir elementos visuais e interatividade, como cliques em botões, entrada de dados pelo usuário e muito mais. Vamos começar pelo lado do servidor e pelo nosso servidor MCP. Para criar um componente MCP App, você precisa criar uma ferramenta e também o recurso do aplicativo. Essas duas partes são conectadas por um resourceUri. 
Os fragmentos abaixo ilustram as partes; use o
[exemplo completo](./code/typescript/README.md) para ver todas as importações, os registros de recursos
e as instruções de inicialização.

Veja um exemplo. Vamos visualizar o que está envolvido e qual é a função de cada parte:

```text
server.ts -- responsible for registering tools and the component as a UI component
src/
  mcp-app.ts -- wiring up event handlers
mcp-app.html -- the user interface
```

Este diagrama descreve a arquitetura para criar um componente e sua lógica.

```mermaid
flowchart LR
  subgraph Backend[Backend: MCP Server]
    T["Register tools: registerAppTool()"]
    C["Register component resource: registerAppResource()"]
    U[resourceUri]
    T --- U
    C --- U
  end

  subgraph Parent[Parent Web Page]
    H[Host application]
    IFRAME[IFrame container]
    H -->|Inject MCP App UI| IFRAME
  end

  subgraph Frontend[Frontend: MCP App inside IFrame]
    UI["User interface: mcp-app.html"]
    EH["Event handlers: src/mcp-app.ts"]
    UI --> EH
  end

  IFRAME --> UI
  EH -->|Click triggers server tool call| T
  T -->|Tool result data| EH
  EH -->|Send message to parent page| H
```

Agora vamos descrever as responsabilidades do backend e do frontend, respectivamente.

### O backend

Há duas coisas que precisamos fazer aqui:

- Registrar as ferramentas com as quais queremos interagir.
- Definir o componente. 

**Registrando a ferramenta**

```typescript
registerAppTool(
    server,
    "get-time",
    {
      title: "Get Time",
      description: "Returns the current server time.",
      inputSchema: zod.object({}),
      _meta: { ui: { resourceUri } }, // Links this tool to its UI resource
    },
    async () => {
      const time = new Date().toISOString();
      return { content: [{ type: "text", text: time }] };
    },
  );

```

O código anterior descreve o comportamento, expondo uma ferramenta chamada `get-time`. Ela não recebe entradas, mas produz a hora atual. Também podemos definir um `inputSchema` para ferramentas que precisam aceitar entradas do usuário. 

**Registrando o componente**

No mesmo arquivo, também precisamos registrar o componente:

```typescript
const resourceUri = "ui://get-time/mcp-app.html";

// Register the resource, which returns the bundled HTML/JavaScript for the UI.
registerAppResource(
  server,
  resourceUri,
  resourceUri,
  { mimeType: RESOURCE_MIME_TYPE },
  async () => {
    const html = await fs.readFile(path.join(DIST_DIR, "mcp-app.html"), "utf-8");

    return {
    contents: [
        { uri: resourceUri, mimeType: RESOURCE_MIME_TYPE, text: html },
    ],
    };
  },
);
```

Observe que mencionamos `resourceUri` para conectar o componente às ferramentas. Também vale destacar o callback, no qual carregamos o arquivo da interface e retornamos o componente.

### O frontend do componente

Assim como no backend, há duas partes aqui:

- Um frontend escrito em HTML puro.
- Código que trata dos eventos e define o que fazer, como chamar ferramentas ou enviar mensagens à janela pai.

**Interface do usuário**

Vamos dar uma olhada na interface do usuário.

```html
<!-- mcp-app.html -->
<!DOCTYPE html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <title>Get Time App</title>
  </head>
  <body>
    <p>
      <strong>Server Time:</strong> <code id="server-time">Loading...</code>
    </p>
    <button id="get-time-btn">Get Server Time</button>
    <script type="module" src="/src/mcp-app.ts"></script>
  </body>
</html>
```

**Conexão de eventos**

A última parte é a conexão de eventos. Isso significa identificar quais partes da interface precisam de manipuladores de eventos e o que fazer quando os eventos forem acionados:

```typescript
// mcp-app.ts

import { App } from "@modelcontextprotocol/ext-apps";

// Get element references
const serverTimeEl = document.getElementById("server-time")!;
const getTimeBtn = document.getElementById("get-time-btn")!;

// Create app instance
const app = new App({ name: "Get Time App", version: "1.0.0" });

// Handle tool results from the server. Set before `app.connect()` to avoid
// missing the initial tool result.
app.ontoolresult = (result) => {
  const time = result.content?.find((c) => c.type === "text")?.text;
  serverTimeEl.textContent = time ?? "[ERROR]";
};

// Wire up button click
getTimeBtn.addEventListener("click", async () => {
  // `app.callServerTool()` lets the UI request fresh data from the server
  const result = await app.callServerTool({ name: "get-time", arguments: {} });
  const time = result.content?.find((c) => c.type === "text")?.text;
  serverTimeEl.textContent = time ?? "[ERROR]";
});

// Connect to host
app.connect();
```

Como você pode ver acima, este é um código comum para associar elementos do DOM a eventos. Vale destacar a chamada a `callServerTool` que acaba chamando uma ferramenta no backend.

## Hosts com e sem suporte a MCP Apps

MCP Apps é uma extensão opcional e estável chamada `io.modelcontextprotocol/ui`.
Um host que oferece suporte a ela anuncia a extensão em
`io.modelcontextprotocol/clientCapabilities` em cada solicitação. A
[visão geral das extensões](https://modelcontextprotocol.io/extensions/overview#graceful-degradation)
recomenda tratar uma extensão omitida como não compatível e diz que um servidor que oferece
ferramentas com interface aprimorada ainda deve retornar conteúdo de texto significativo para clientes que
não oferecem suporte à extensão de interface.

| Etapa | Host que anuncia `io.modelcontextprotocol/ui` | Host sem a extensão |
| --- | --- | --- |
| Listagem de ferramentas | Lê `_meta.ui.resourceUri` e pode pré-carregar o `ui://` recurso. | Vê uma ferramenta comum e não usa os metadados da interface. |
| Chamada de uma ferramenta | Renderiza o recurso da interface, geralmente em um iframe isolado que aplica `_meta.ui.csp`, e passa o resultado para ele. | Exibe apenas o `content`da ferramenta, como a string da hora retornada por `get-time`. |
| Ações de acompanhamento | O app chama `callServerTool()` por meio do host. | O modelo ou o usuário chama as ferramentas diretamente. |
| O que o servidor pode presumir | Somente que a extensão foi anunciada. Ainda assim, o host pode decidir não renderizar a interface. | Nada sobre a renderização. O resultado em texto precisa ser compreensível por si só. |

Todas as ferramentas do exemplo desta lição retornam um resultado em texto, então ele continua funcionando em
um host que não consegue renderizar a interface. O
[teste do servidor](../../../../03-GettingStarted/15-mcp-apps/code/typescript/my-app/server.test.mjs) usa um cliente simples do SDK
que não anuncia a extensão de interface, chama todas as ferramentas e verifica o texto
em cada resultado. Como boa prática, não coloque informações apenas na interface e
não trate o suporte ao protocolo `2026-07-28` como suporte a MCP Apps; verifique a
extensão anunciada.

## Como lidar com entradas do usuário

Até agora, vimos um componente com um botão que, ao ser clicado, chama uma ferramenta. Vamos adicionar outros elementos de interface, como um campo de entrada, e verificar se conseguimos enviar argumentos para uma ferramenta. Vamos implementar uma funcionalidade de perguntas frequentes. Veja como ela deve funcionar:

- Deve haver um botão e um campo de entrada no qual o usuário digita uma palavra-chave para pesquisar, por exemplo, "Shipping". Isso deve chamar uma ferramenta no backend que faz uma busca nos dados das perguntas frequentes.
- Uma ferramenta compatível com a pesquisa de perguntas frequentes mencionada.

Primeiro, vamos adicionar o suporte necessário ao backend:

```typescript
const faq: { [key: string]: string } = {
    "shipping": "Our standard shipping time is 3-5 business days.",
    "return policy": "You can return any item within 30 days of purchase.",
    "warranty": "All products come with a 1-year warranty covering manufacturing defects.",
  }

const faqResourceUri = "ui://get-faq/mcp-faq.html";

registerAppTool(
    server,
    "get-faq",
    {
      title: "Search FAQ",
      description: "Searches the FAQ for relevant answers.",
      inputSchema: zod.object({
        query: zod.string().default("shipping"),
      }),
      _meta: { ui: { resourceUri: faqResourceUri } }, // Links this tool to its UI resource
    },
    async ({ query }) => {
      const answer: string = faq[query.toLowerCase()] || "Sorry, I don't have an answer for that.";
      return { content: [{ type: "text", text: answer }] };
    },
  );
```

Aqui vemos como preenchemos `inputSchema` e fornecemos um `zod` esquema como este:

```typescript
inputSchema: zod.object({
  query: zod.string().default("shipping"),
})
```

No esquema acima, declaramos que temos um parâmetro de entrada chamado `query` e que ele é opcional, com o valor padrão "shipping". 

Certo, vamos passar para *mcp-app.html* para ver qual interface precisamos criar:

```html
<div class="faq">
    <h1>FAQ response</h1>
    <p>FAQ Response: <code id="faq-response">Loading...</code></p>
    <label for="faq-query">FAQ query</label>
    <input type="text" id="faq-query" placeholder="Enter FAQ query" />
    <button id="get-faq-btn">Get FAQ Response</button>
  </div>
```

O rótulo visível identifica o campo de entrada. Em seguida, configure os eventos em
*mcp-app.ts*:

```typescript
const getFaqBtn = document.getElementById("get-faq-btn")!;
const faqQueryInput = document.getElementById("faq-query") as HTMLInputElement;
const faqResponseEl = document.getElementById("faq-response")!;

getFaqBtn.addEventListener("click", async () => {
  const query = faqQueryInput.value;
  const result = await app.callServerTool({ name: "get-faq", arguments: { query } });
  const faq = result.content?.find((c) => c.type === "text")?.text;
  faqResponseEl.textContent = faq ?? "[ERROR]";
});
```

No código acima, nós:

- Criamos referências aos elementos interativos da interface.
- Tratamos o clique no botão para extrair o valor do campo de entrada e também chamamos `app.callServerTool()` com `name` e `arguments` em que o último passa `query` como valor. 

O que acontece quando você chama `callServerTool` é que uma mensagem é enviada à janela pai, que então chama o servidor MCP.

### Experimente

Ao testar, agora devemos ver o seguinte:
Estas imagens ilustram o exemplo; as interfaces dos hosts podem variar.

![Campo de consulta de perguntas frequentes com resposta de carregamento e botão Get FAQ Response](../../../../translated_images/pt-BR/faq.f78abe6b2cc68c83.webp)

e aqui está o teste com uma entrada como "warranty"

![Consulta sobre garantia exibindo uma resposta de garantia de um ano e o horário do servidor](../../../../translated_images/pt-BR/faq-input.3e276f1c3d7e061e.webp)

Para executar este código, acesse a [seção Código](./code/README.md)

## Testando no Visual Studio Code

Com o servidor de exemplo em execução, selecione **Copilot** como destino da sessão do VS Code. Execute
MCP: Add Server **e escolha**, HTTP **e informe**, . Dê um nome ao servidor e escolha
`http://127.0.0.1:3001/mcp`Global **Copilot Global** >
**. Revise as solicitações de confiança antes de aceitá-las. Consulte a**. referência de configuração
[para ver outros destinos de configuração.](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
Peça ao host para usar

e inspecione os detalhes da chamada à ferramenta. A `get-faq` escolha do modelo e a interface do host podem variar:
O VS Code solicita permissão para executar a ferramenta Search FAQ.

![Por exemplo, o host pode renderizar a interface de perguntas frequentes:](../../../../translated_images/pt-BR/vscode-run.16cbab9436499f32.webp)

Interface de perguntas frequentes no VS Code exibindo uma resposta sobre garantia.

![Exercício](../../../../translated_images/pt-BR/vscode-ui.f2771dcfce25ca0f.webp)

## Crie um jogo de pedra, papel e tesoura. Ele deve incluir o seguinte:

Interface do usuário:

uma lista suspensa com opções

- um botão para enviar uma escolha
- um rótulo mostrando quem escolheu o quê e quem venceu
- Servidor:

deve ter uma ferramenta de pedra, papel e tesoura que receba "choice" como entrada. Ela também deve gerar a escolha do computador e determinar o vencedor

- Solução

## Solução

[Resumo](./assignment/README.md)

## O MCP Apps permite que um servidor ofereça uma interface junto com seus dados. Um host pode

exibir a interface em um iframe e encaminhar as mensagens dela para o servidor.
Bibliotecas para JavaScript e React ajudam a gerenciar essa comunicação.
Principais aprendizados

## Veja o que você aprendeu:

MCP Apps é um novo padrão que pode ser útil quando você quer distribuir tanto dados quanto recursos de interface do usuário.

- Os hosts podem isolar interfaces de apps em um iframe. O isolamento, por si só, não
- substitui a análise do app, de suas permissões e dos controles de segurança do host.
  Verifique sua compreensão

## Colocar um app em um iframe, por si só, torna seguro confiar nele? Não. Analise

também o app, as permissões, o tratamento de mensagens e os controles de segurança do host.
Próximos passos

## Volte ao

percurso de aprendizagem [.](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->