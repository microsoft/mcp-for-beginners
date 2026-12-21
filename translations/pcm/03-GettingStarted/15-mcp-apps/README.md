# MCP Apps

Dis lesson na for [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Level:** Advanced; you fit skip am. **Time wey you fit plan:** 60–120 minutes, no include
setup. **Wetin you suppose don sabi:** Build and test server for di
[core learning path](../README.md#your-learning-path).

**Optional path:** Explore
[MRTR elicitation](../../05-AdvancedTopics/mcp-protocol-features/README.md) or
go back to [di learning path](../README.md#your-learning-path).

MCP Apps dey allow server provide interactive interface join tool
result. Host wey support am fit show di interface, so learner fit work
with di result without building another frontend.

## Overview

Dis lesson introduce di MCP Apps extension and show how to build and
try simple app for host wey support am.

## Learning Objectives

For di complete TypeScript sample wey dey `code/typescript/my-app`, run
`npm ci` followed by `npm test` from dat directory. Di test go build di UI
and use official SDK client over stdio to call every tool and read every
resource. Di samples dey use modular SDK 2.4.0, MCP Apps extension 2.0.4,
and protocol `2026-07-28`.

By di end of dis lesson, you go fit:

- Explain wetin MCP Apps be.
- Know when to use MCP Apps.
- Build and connect your own MCP Apps.

## MCP Apps - how e dey work

Di idea of MCP Apps na to provide response wey be component wey go show. Such component fit get both visuals and interactivity, like button clicks, user input and more. Make we start from di server side and our MCP Server. To create MCP App component, you need create tool and the application resource too. These two parts connect through resourceUri. 
Di fragments below show di different parts; use di
[complete sample](./code/typescript/README.md) for all imports, resource
registrations and startup instructions.

Na so e be. Make we try picture wetin dey involved and wetin each part dey do:

```text
server.ts -- responsible for registering tools and the component as a UI component
src/
  mcp-app.ts -- wiring up event handlers
mcp-app.html -- the user interface
```

Dis visual show di architecture for creating component and e logic.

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

Make we describe wetin backend and frontend each suppose do.

### Di backend

We need do two things here:

- Register di tools we wan interact with.
- Define di component. 

**Registering di tool**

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

Di code wey come before dey describe di behavior, where e expose tool wey dem call `get-time`. E no dey take any input, but e go produce di current time. We fit define an `inputSchema` for tools wey need to accept user input. 

**Registering di component**

For di same file, we need register di component too:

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

Notice say we mention `resourceUri` to connect di component with e tools. Another important thing na di callback wey load di UI file and return di component.

### Di component frontend

Just like backend, two parts dey here:

- Frontend wey dem write with plain HTML.
- Code wey dey handle events and wetin to do, like calling tools or messaging di parent window.

**User interface**

Make we check di user interface.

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

**Event wireup**

Di last part na di event wireup. E mean say we identify which part for our UI need event handlers and wetin to do if events happen:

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

As you fit see for di code above, na normal code to connect DOM elements to events. Make we point out di call to `callServerTool` wey go call tool for backend.

## Hosts wey support MCP Apps and dem wey no support am

MCP Apps na optional, stable extension wey dem call `io.modelcontextprotocol/ui`.
Host wey support am dey advertise di extension inside
`io.modelcontextprotocol/clientCapabilities` for every request. Di
[extensions overview](https://modelcontextprotocol.io/extensions/overview#graceful-degradation)
talk say make you treat extension wey no dey there as unsupported, and say server wey dey offer
UI-enhanced tools still suppose return meaningful text content for clients wey
no support di UI extension.

| Step | Host wey advertise `io.modelcontextprotocol/ui` | Host wey no get di extension |
| --- | --- | --- |
| Listing tools | E read `_meta.ui.resourceUri` and fit preload di `ui://` resource. | E see normal tool and no get use for di UI metadata. |
| Calling a tool | E show di UI resource, usually inside sandboxed iframe wey dey apply `_meta.ui.csp`, then e send di result give am. | E show only di tool `content`, like di time string from `get-time`. |
| Follow-up actions | Di app dey call `callServerTool()` through di host. | Di model or user dey call tools directly. |
| Wetin di server fit assume | Only say dem advertise di extension. Host still fit decide not to show am. | Nothing about showing am. Di text result suppose make sense by itself. |

Every tool for dis lesson sample dey return text result, so e still dey work for
host wey no fit show di interface. Di sample
[server test](../../../../03-GettingStarted/15-mcp-apps/code/typescript/my-app/server.test.mjs) dey use plain SDK client
wey no advertise di UI extension, call every tool, and check di text
for each result. As good practice, no put information only for di interface, and
no treat support for protocol `2026-07-28` as support for MCP Apps; check di
extension wey dem advertise instead.

## Handling user input

So far, we don see component wey get button wey dey call tool when person click am. Make we see if we fit add more UI elements, like input field, and send arguments give tool. Make we build FAQ feature. Na so e suppose work:

- E suppose get button and input element wey user go type keyword inside to search, like "Shipping". Dis go call tool for backend wey go search inside FAQ data.
- Tool wey fit do di FAQ search wey we mention.

Make we add di support we need for backend first:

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

Wetin we dey see here na how we dey populate `inputSchema` and give am `zod` schema like dis:

```typescript
inputSchema: zod.object({
  query: zod.string().default("shipping"),
})
```

For schema wey dey above, we declare say we get input parameter wey dem call `query` and say e optional, with default value "shipping". 

Okay, make we move go *mcp-app.html* to see di UI we need create for dis:

```html
<div class="faq">
    <h1>FAQ response</h1>
    <p>FAQ Response: <code id="faq-response">Loading...</code></p>
    <label for="faq-query">FAQ query</label>
    <input type="text" id="faq-query" placeholder="Enter FAQ query" />
    <button id="get-faq-btn">Get FAQ Response</button>
  </div>
```

Di label wey dey show identify di input. Next, connect di events inside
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

For di code above, we:

- Create references to di interactive UI elements.
- Handle button click to get di input element value, and we also call `app.callServerTool()` with `name` and `arguments` where di last one dey pass `query` as value. 

Wetin dey happen when you call `callServerTool` na say e dey send message go parent window, and dat window go call di MCP Server.

### Try am

If we try am now, we suppose see wetin dey below:
Dis images show di example; host interfaces fit dey different.

![FAQ query field with loading response and Get FAQ Response button](../../../../translated_images/pcm/faq.f78abe6b2cc68c83.webp)

and na here we try am with input like "warranty"

![Warranty query wey show one-year warranty response and server time](../../../../translated_images/pcm/faq-input.3e276f1c3d7e061e.webp)

To run dis code, go [Code section](./code/README.md)

## Testing for Visual Studio Code

As di sample server dey run, select **Copilot** as di VS Code session
target. Run **MCP: Add Server**, choose **HTTP**, and enter
`http://127.0.0.1:3001/mcp`. Name di server, then choose **Global** >
**Copilot Global**. Check any trust prompts before you accept dem. See di
[configuration reference](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
for other configuration destinations.

Tell di host make e use `get-faq` and check di tool-call details. Di model
choice and di host interface fit vary:

![VS Code dey ask permission to run di Search FAQ tool.](../../../../translated_images/pcm/vscode-run.16cbab9436499f32.webp)

For example, di host fit show di FAQ interface:

![FAQ interface for VS Code wey dey show warranty response.](../../../../translated_images/pcm/vscode-ui.f2771dcfce25ca0f.webp)

## Assignment

Create rock paper scissor game. E suppose get these things:

UI:

- drop-down list with options
- button to submit choice
- label wey show who pick wetin and who win

Server:

- e suppose get rock paper scissor tool wey dey take "choice" as input. E suppose also show computer choice and decide who win

## Solution

[Solution](./assignment/README.md)

## Summary

MCP Apps dey allow server offer interface join e data. Host fit
show di interface inside iframe and pass e messages go server.
Libraries for JavaScript and React dey help manage dat communication.

## Key Takeaways

Na wetin you don learn:

- MCP Apps na new standard wey fit help when you wan ship both data and UI features.
- Hosts fit isolate app interfaces inside iframe. Isolation by itself no
  replace checking di app, e permissions, and di host security controls.

## Check wetin you understand

If dem put app inside iframe, e safe to trust by itself? No. Check
di app, permissions, message handling, and host security controls too.

## Wetin Next

Go back to [di learning path](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->