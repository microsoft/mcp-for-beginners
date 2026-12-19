# MCP Apps

Esta lição tem como alvo a [Especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nível:** Avançado; opcional. **Estimativa de duração:** 60–120 minutos, sem contar a
configuração. **Pré-requisito:** Criar e testar um servidor no
[percurso de aprendizagem principal](../README.md#your-learning-path).

**Percurso opcional:** Explorar
[elicitação MRTR](../../05-AdvancedTopics/mcp-protocol-features/README.md) ou
regressar ao [percurso de aprendizagem](../README.md#your-learning-path).

O MCP Apps permite que um servidor forneça uma interface interativa juntamente com o
resultado de uma ferramenta. Um anfitrião compatível pode apresentar essa interface, permitindo que o formando trabalhe
com o resultado sem criar um frontend separado.

## Descrição geral

Esta lição apresenta a extensão MCP Apps e mostra como criar e
experimentar uma aplicação simples num anfitrião compatível.

## Objetivos de aprendizagem

Para obter o exemplo completo em TypeScript em `code/typescript/my-app`, execute
`npm ci` seguido de `npm test` a partir desse diretório. O teste compila a interface
e utiliza um cliente oficial do SDK através de stdio para chamar todas as ferramentas e ler todos os
recursos. Os exemplos utilizam o SDK modular 2.4.0, a extensão MCP Apps 2.0.4,
e o protocolo `2026-07-28`.

No final desta lição, será capaz de:

- Explicar o que são MCP Apps.
- Saber quando utilizar MCP Apps.
- Criar e integrar os seus próprios MCP Apps.

## MCP Apps — como funciona

A ideia dos MCP Apps é fornecer uma resposta que seja essencialmente um componente a apresentar. Esse componente pode ter elementos visuais e interativos, por exemplo, cliques em botões, dados introduzidos pelo utilizador e muito mais. Comecemos pelo lado do servidor e pelo nosso servidor MCP. Para criar um componente MCP App, é necessário criar uma ferramenta e também o recurso da aplicação. Estas duas partes estão ligadas por um resourceUri. 
Os fragmentos abaixo ilustram os componentes; consulte o
[exemplo completo](./code/typescript/README.md) para ver todas as importações, os registos dos recursos
e as instruções de arranque.

Eis um exemplo. Vamos tentar visualizar o que está envolvido e a função de cada parte:

```text
server.ts -- responsible for registering tools and the component as a UI component
src/
  mcp-app.ts -- wiring up event handlers
mcp-app.html -- the user interface
```

Este diagrama descreve a arquitetura para criar um componente e a respetiva lógica.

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

Vamos descrever as responsabilidades do backend e do frontend, respetivamente.

### O backend

Há duas coisas que temos de fazer:

- Registar as ferramentas com que queremos interagir.
- Definir o componente. 

**Registar a ferramenta**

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

O código anterior descreve o comportamento, expondo uma ferramenta chamada `get-time`. Não recebe quaisquer dados de entrada, mas acaba por produzir a hora atual. Também podemos definir um `inputSchema` para ferramentas que tenham de aceitar dados introduzidos pelo utilizador. 

**Registar o componente**

No mesmo ficheiro, também temos de registar o componente:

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

Repare que mencionamos `resourceUri` para ligar o componente às respetivas ferramentas. Também é relevante a função de chamada de retorno, na qual carregamos o ficheiro da interface e devolvemos o componente.

### O frontend do componente

Tal como no backend, há duas partes:

- Um frontend escrito em HTML puro.
- Código que processa eventos e determina o que fazer, por exemplo, chamar ferramentas ou enviar mensagens à janela principal.

**Interface do utilizador**

Vejamos a interface do utilizador.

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

**Ligação dos eventos**

A última parte é a ligação dos eventos. Isto significa identificar os elementos da interface que precisam de processadores de eventos e o que fazer quando os eventos são acionados:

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

Como pode ver acima, trata-se de código normal para associar elementos do DOM a eventos. Vale a pena destacar a chamada a `callServerTool` que acaba por chamar uma ferramenta no backend.

## Anfitriões com e sem suporte para MCP Apps

MCP Apps é uma extensão opcional e estável denominada `io.modelcontextprotocol/ui`.
Um anfitrião que a suporte anuncia a extensão em
`io.modelcontextprotocol/clientCapabilities` em cada pedido. A
[visão geral das extensões](https://modelcontextprotocol.io/extensions/overview#graceful-degradation)
indica que uma extensão omitida deve ser considerada não suportada e que um servidor que disponibilize
ferramentas com uma interface melhorada deve continuar a devolver conteúdo de texto significativo para os clientes que
não suportem a extensão de interface.

| Etapa | Anfitrião que anuncia `io.modelcontextprotocol/ui` | Anfitrião sem a extensão |
| --- | --- | --- |
| Listar ferramentas | Lê `_meta.ui.resourceUri` e pode pré-carregar o `ui://` recurso. | Vê uma ferramenta normal e não utiliza os metadados da interface. |
| Chamar uma ferramenta | Apresenta o recurso da interface, normalmente num iframe isolado que aplica `_meta.ui.csp`, e passa-lhe o resultado. | Apresenta apenas o `content`, como a cadeia com a hora proveniente de `get-time`. |
| Ações de seguimento | A aplicação chama `callServerTool()` através do anfitrião. | O modelo ou o utilizador chama diretamente as ferramentas. |
| O que o servidor pode pressupor | Apenas que a extensão foi anunciada. O anfitrião pode ainda decidir não apresentar a interface. | Nada acerca da apresentação. O resultado de texto tem de ser autónomo. |

Todas as ferramentas do exemplo desta lição devolvem um resultado de texto, pelo que continuam a funcionar num
anfitrião que não consiga apresentar a interface. O
[teste do servidor](../../../../03-GettingStarted/15-mcp-apps/code/typescript/my-app/server.test.mjs) utiliza um cliente simples do SDK
que não anuncia a extensão de interface, chama todas as ferramentas e verifica o texto
em cada resultado. Como boa prática, não coloque informações apenas na interface e
não considere o suporte para o protocolo `2026-07-28` como suporte para MCP Apps; verifique antes a
extensão anunciada.

## Como lidar com dados introduzidos pelo utilizador

Até agora, vimos um componente com um botão que, quando clicado, chama uma ferramenta. Vamos ver se podemos adicionar mais elementos à interface, como um campo de entrada, e enviar argumentos para uma ferramenta. Vamos implementar uma funcionalidade de perguntas frequentes. Eis como deverá funcionar:

- Deverá haver um botão e um campo de entrada onde o utilizador escreve uma palavra-chave para pesquisar, por exemplo, «Envio». Esta ação deverá chamar uma ferramenta no backend que pesquisa os dados das perguntas frequentes.
- Uma ferramenta que suporte a pesquisa de perguntas frequentes mencionada.

Vamos primeiro adicionar o suporte necessário ao backend:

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

O que vemos aqui é como preenchemos `inputSchema` e lhe atribuímos um `zod` esquema, da seguinte forma:

```typescript
inputSchema: zod.object({
  query: zod.string().default("shipping"),
})
```

No esquema acima, declaramos que temos um parâmetro de entrada chamado `query` e que é opcional, com o valor predefinido «shipping». 

Muito bem, vamos passar a *mcp-app.html* para ver que interface temos de criar:

```html
<div class="faq">
    <h1>FAQ response</h1>
    <p>FAQ Response: <code id="faq-response">Loading...</code></p>
    <label for="faq-query">FAQ query</label>
    <input type="text" id="faq-query" placeholder="Enter FAQ query" />
    <button id="get-faq-btn">Get FAQ Response</button>
  </div>
```

O rótulo visível identifica o campo de entrada. Em seguida, ligue os eventos em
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

No código acima:

- Criamos referências aos elementos interativos da interface.
- Processamos um clique no botão para obter o valor do campo de entrada e também chamamos `app.callServerTool()` com `name` e `arguments` em que o último passa `query` como valor. 

Quando chama `callServerTool` é enviada uma mensagem à janela principal, que acaba por chamar o servidor MCP.

### Experimente

Ao experimentar, deverá ver o seguinte:
Estas imagens ilustram o exemplo; as interfaces dos anfitriões podem ser diferentes.

![Campo de consulta das perguntas frequentes com uma resposta de carregamento e o botão Obter resposta às perguntas frequentes](../../../../translated_images/pt-PT/faq.f78abe6b2cc68c83.webp)

e eis uma tentativa com «garantia» como entrada

![Consulta sobre a garantia, com uma resposta indicando uma garantia de um ano e a hora do servidor](../../../../translated_images/pt-PT/faq-input.3e276f1c3d7e061e.webp)

Para executar este código, aceda à [secção Código](./code/README.md)

## Testar no Visual Studio Code

Com o servidor de exemplo em execução, selecione **Copilot** como sessão do VS Code
de destino. Execute **MCP: Add Server**, selecione **HTTP**, e introduza
`http://127.0.0.1:3001/mcp`. Dê um nome ao servidor e, em seguida, selecione **Global** >
**Copilot Global**. Reveja quaisquer pedidos de confiança antes de os aceitar. Consulte a
[referência de configuração](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
para conhecer outros destinos de configuração.

Peça ao anfitrião para utilizar `get-faq` e inspecione os detalhes da chamada à ferramenta. A
escolha do modelo e a interface do anfitrião podem variar:

![O VS Code pede autorização para executar a ferramenta Search FAQ.](../../../../translated_images/pt-PT/vscode-run.16cbab9436499f32.webp)

Por exemplo, o anfitrião pode apresentar a interface das perguntas frequentes:

![Interface das perguntas frequentes no VS Code a mostrar uma resposta sobre a garantia.](../../../../translated_images/pt-PT/vscode-ui.f2771dcfce25ca0f.webp)

## Exercício

Crie um jogo de pedra, papel e tesoura. Deve incluir o seguinte:

Interface:

- uma lista pendente com opções
- um botão para submeter uma escolha
- um rótulo que indique quem escolheu o quê e quem ganhou

Servidor:

- deverá ter uma ferramenta de pedra, papel e tesoura que receba «choice» como entrada. Também deverá gerar uma escolha do computador e determinar o vencedor

## Solução

[Solução](./assignment/README.md)

## Resumo

O MCP Apps permite que um servidor disponibilize uma interface juntamente com os seus dados. Um anfitrião pode
apresentar a interface num iframe e transmitir as respetivas mensagens ao servidor.
As bibliotecas para JavaScript e React ajudam a gerir essa comunicação.

## Principais conclusões

Eis o que aprendeu:

- MCP Apps é uma nova norma que pode ser útil quando pretende disponibilizar dados e funcionalidades de interface do utilizador.
- Os anfitriões podem isolar as interfaces das aplicações num iframe. O isolamento, por si só, não
  substitui a análise da aplicação, das respetivas permissões e dos controlos de segurança do anfitrião.

## Verifique a sua compreensão

Colocar uma aplicação num iframe torna-a, por si só, segura e fiável? Não. Analise
também a aplicação, as permissões, o tratamento das mensagens e os controlos de segurança do anfitrião.

## O que se segue

Regresse ao [percurso de aprendizagem](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->