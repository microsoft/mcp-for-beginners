# MCP Apps

This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Level:** Advanced; optional. **Planning estimate:** 60–120 minutes, excluding
setup. **Prerequisite:** Build and test a server in the
[core learning path](../README.md#your-learning-path).

**Optional path:** Explore
[MRTR elicitation](../../05-AdvancedTopics/mcp-protocol-features/README.md) or
return to [the learning path](../README.md#your-learning-path).

MCP Apps lets a server provide an interactive interface alongside a tool
result. A compatible host can display that interface, so a learner can work
with the result without building a separate frontend.

## Overview

This lesson introduces the MCP Apps extension and shows how to build and
try a simple app in a compatible host.

## Learning Objectives

For the complete TypeScript sample in `code/typescript/my-app`, run
`npm ci` followed by `npm test` from that directory. The test builds the UI
and uses an official SDK client over stdio to call every tool and read every
resource. The samples use modular SDK 2.4.0, MCP Apps extension 2.0.4,
and protocol `2026-07-28`.

By the end of this lesson, you will be able to:

- Explain what MCP Apps are.
- When to use MCP Apps.
- Build and integrate your own MCP Apps.

## MCP Apps - how does it work

The idea with MCP Apps is to provide a response that essentially is a component to be rendered. Such a component can have both visuals and interactivity, e.g., button clicks, user input and more. Let's start with the server side and our MCP Server. To create an MCP App component you need to create a tool but also the application resource. These two halves are connected by a resourceUri. 
The fragments below illustrate the pieces; use the
[complete sample](./code/typescript/README.md) for all imports, resource
registrations and startup instructions.

Here's an example. Let's try to visualize what's involved and what parts does what:

```text
server.ts -- responsible for registering tools and the component as a UI component
src/
  mcp-app.ts -- wiring up event handlers
mcp-app.html -- the user interface
```

This visual describes the architecture for creating a component and its logic.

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

Let's try to describe the responsibilities next for backend and frontend respectively.

### The backend

There's two things we need to accomplish here:

- Registering the tools we want to interact with.
- Define the component. 

**Registering the tool**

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

The preceding code describes the behavior, where it exposes a tool called `get-time`. It takes no inputs but ends up producing the current time. We do have the ability to define an `inputSchema` for tools where we need to be able to accept user input. 

**Registering the component**

In the same file, we also need to register the component:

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

Note how we mention `resourceUri` to connect the component with its tools. Of interest is also the callback where we load the UI file and return the component.

### The component frontend

Just like the backend, there's two pieces here:

- A frontend written in pure HTML.
- Code that handles events and what to do, e.g calling tools or messaging the parent window.

**User interface**

Let's have a look at the user interface.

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

The last piece is the event wireup. That means we identify which part in our UI needs event handlers and what to do if events are raised:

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

As you can see from the above, this is normal code for hooking up DOM elements to events. Worth calling out is the call to `callServerTool` that ends up calling a tool on the backend.

## Hosts with and without MCP Apps support

MCP Apps is an optional, stable extension named `io.modelcontextprotocol/ui`.
A host that supports it advertises the extension in
`io.modelcontextprotocol/clientCapabilities` on each request. The
[extensions overview](https://modelcontextprotocol.io/extensions/overview#graceful-degradation)
says to treat an omitted extension as unsupported, and that a server offering
UI-enhanced tools should still return meaningful text content for clients that
don't support the UI extension.

| Step | Host that advertises `io.modelcontextprotocol/ui` | Host without the extension |
| --- | --- | --- |
| Listing tools | Reads `_meta.ui.resourceUri` and may preload the `ui://` resource. | Sees an ordinary tool and has no use for the UI metadata. |
| Calling a tool | Renders the UI resource, typically in a sandboxed iframe that applies `_meta.ui.csp`, and passes the result to it. | Shows only the tool's `content`, such as the time string from `get-time`. |
| Follow-up actions | The app calls `callServerTool()` through the host. | The model or user calls tools directly. |
| What the server can assume | Only that the extension was advertised. The host can still decide not to render. | Nothing about rendering. The text result must stand on its own. |

Every tool in this lesson's sample returns a text result, so it still works in
a host that can't render the interface. The sample's
[server test](../../../../03-GettingStarted/15-mcp-apps/code/typescript/my-app/server.test.mjs) uses a plain SDK client
that doesn't advertise the UI extension, calls every tool, and checks the text
in each result. As a practice, don't put information only in the interface, and
don't treat support for protocol `2026-07-28` as support for MCP Apps; check the
advertised extension instead.

## Dealing with user input

So far, we've seen a component that has a button that when clicked calls a tool. Let's see if we can add more UI elements like an input field and see if we can send arguments to a tool. Let's implement an FAQ functionality. Here's how it should work:

- There should be a button and an input element where the user types a keyword to search for for example "Shipping". This should call a tool on the backend that does a search in the FAQ data.
- A tool that supports the mentioned FAQ search.

Let's add the needed support to the backend first:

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

What we're seeing here is how we populate `inputSchema` and give it a `zod` schema like so:

```typescript
inputSchema: zod.object({
  query: zod.string().default("shipping"),
})
```

In the above schema we declare we have an input parameter called `query` and that it's optional with a default value of "shipping". 

Ok, let's move on to *mcp-app.html* to see what UI we need to create for this:

```html
<div class="faq">
    <h1>FAQ response</h1>
    <p>FAQ Response: <code id="faq-response">Loading...</code></p>
    <label for="faq-query">FAQ query</label>
    <input type="text" id="faq-query" placeholder="Enter FAQ query" />
    <button id="get-faq-btn">Get FAQ Response</button>
  </div>
```

The visible label identifies the input. Next, wire up the events in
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

In the code above we:

- Create references to the interactive UI elements.
- Handle a button click to parse out the input element value and we also call `app.callServerTool()` with `name` and `arguments` where the latter is passing `query` as value. 

What actually happens when you call `callServerTool` is that it sends a message to the parent window and that window ends up calling the MCP Server.

### Try it out

Trying this out we should now see the following:
These images illustrate the example; host interfaces can differ.

![FAQ query field with a loading response and Get FAQ Response button](../../../../translated_images/en/faq.f78abe6b2cc68c83.webp)

and here's where we try it with input like "warranty"

![Warranty query showing a one-year warranty response and server time](../../../../translated_images/en/faq-input.3e276f1c3d7e061e.webp)

To run this code, head over to [Code section](./code/README.md)

## Testing in Visual Studio Code

With the sample server running, select **Copilot** as the VS Code session
target. Run **MCP: Add Server**, choose **HTTP**, and enter
`http://127.0.0.1:3001/mcp`. Name the server, then choose **Global** >
**Copilot Global**. Review any trust prompts before accepting them. See the
[configuration reference](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
for other configuration destinations.

Ask the host to use `get-faq` and inspect the tool-call details. The model's
choice and the host interface can vary:

![VS Code requests permission to run the Search FAQ tool.](../../../../translated_images/en/vscode-run.16cbab9436499f32.webp)

For example, the host may render the FAQ interface:

![FAQ interface in VS Code showing a warranty response.](../../../../translated_images/en/vscode-ui.f2771dcfce25ca0f.webp)

## Assignment

Create a rock paper scissor game. It should consist of the following:

UI:

- a drop down list with options
- a button to submit a choice
- a label showing who picked what and who won

Server:

- should have a tool rock paper scissor tool that takes "choice" as input. It should also render a computer choice and determine winner

## Solution

[Solution](./assignment/README.md)

## Summary

MCP Apps lets a server offer an interface along with its data. A host can
display the interface in an iframe and relay its messages to the server.
Libraries for JavaScript and React help manage that communication.

## Key Takeaways

Here's what you learned:

- MCP Apps is a new standard that can be useful when you want to ship both data and UI features.
- Hosts can isolate app interfaces in an iframe. Isolation alone doesn't
  replace reviewing the app, its permissions, and the host's security controls.

## Check your understanding

Does placing an app in an iframe by itself make it safe to trust? No. Review
the app, permissions, message handling, and host security controls as well.

## What's Next

Return to [the learning path](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->