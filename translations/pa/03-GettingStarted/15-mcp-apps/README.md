# MCP Apps

ਇਹ ਪਾਠ ਇਸ ਨੂੰ ਨਿਸ਼ਾਨਾ ਬਣਾਉਂਦਾ ਹੈ [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**ਪੱਧਰ:** ਉੱਨਤ; ਵਿਕਲਪਿਕ। **ਯੋਜਨਾਬੱਧ ਸਮਾਂ:** 60–120 ਮਿੰਟ, ਇਸ ਤੋਂ ਇਲਾਵਾ
ਸੈੱਟਅੱਪ ਲਈ ਸਮਾਂ। **ਪੂਰਵ-ਲੋੜ:** ਵਿੱਚ ਸਰਵਰ ਬਣਾਉਣਾ ਅਤੇ ਜਾਂਚਣਾ
[ਮੁੱਖ ਸਿੱਖਣ ਮਾਰਗ](../README.md#your-learning-path).

**ਵਿਕਲਪਿਕ ਮਾਰਗ:** ਪੜਚੋਲ ਕਰੋ
[MRTR elicitation](../../05-AdvancedTopics/mcp-protocol-features/README.md) ਜਾਂ
ਵਾਪਸ ਜਾਓ [ਸਿੱਖਣ ਮਾਰਗ ਵੱਲ](../README.md#your-learning-path).

MCP Apps ਸਰਵਰ ਨੂੰ ਟੂਲ ਦੇ ਨਤੀਜੇ ਦੇ ਨਾਲ ਇੱਕ ਇੰਟਰਐਕਟਿਵ ਇੰਟਰਫੇਸ ਦੇਣ ਦਿੰਦਾ ਹੈ
ਨਤੀਜਾ। ਅਨੁਕੂਲ ਹੋਸਟ ਉਹ ਇੰਟਰਫੇਸ ਦਿਖਾ ਸਕਦਾ ਹੈ, ਤਾਂ ਜੋ ਸਿੱਖਣ ਵਾਲਾ ਵੱਖਰਾ ਫਰੰਟਐਂਡ
ਬਣਾਏ ਬਿਨਾਂ ਨਤੀਜੇ ਨਾਲ ਕੰਮ ਕਰ ਸਕੇ।

## ਜਾਣ-ਪਛਾਣ

ਇਹ ਪਾਠ MCP Apps ਐਕਸਟੈਂਸ਼ਨ ਦੀ ਜਾਣ-ਪਛਾਣ ਕਰਾਉਂਦਾ ਹੈ ਅਤੇ ਦਿਖਾਉਂਦਾ ਹੈ ਕਿ ਅਨੁਕੂਲ ਹੋਸਟ ਵਿੱਚ ਇੱਕ ਸਧਾਰਨ ਐਪ ਕਿਵੇਂ ਬਣਾਈਏ ਅਤੇ
ਅਜ਼ਮਾਈਏ।

## ਸਿੱਖਣ ਦੇ ਉਦੇਸ਼

ਪੂਰੇ TypeScript ਨਮੂਨੇ ਲਈ `code/typescript/my-app`, ਚਲਾਓ
`npm ci` ਇਸ ਤੋਂ ਬਾਅਦ `npm test` ਉਸ ਡਾਇਰੈਕਟਰੀ ਵਿੱਚੋਂ। ਟੈਸਟ UI ਬਣਾਉਂਦਾ ਹੈ
ਅਤੇ stdio ਰਾਹੀਂ ਅਧਿਕਾਰਤ SDK ਕਲਾਇੰਟ ਵਰਤ ਕੇ ਹਰ ਟੂਲ ਨੂੰ ਕਾਲ ਕਰਦਾ ਅਤੇ ਹਰ
ਸਰੋਤ ਨੂੰ ਪੜ੍ਹਦਾ ਹੈ। ਨਮੂਨਿਆਂ ਵਿੱਚ ਮਾਡਿਊਲਰ SDK 2.4.0, MCP Apps ਐਕਸਟੈਂਸ਼ਨ 2.0.4,
ਅਤੇ ਪ੍ਰੋਟੋਕੋਲ ਵਰਤੇ ਗਏ ਹਨ `2026-07-28`.

ਇਸ ਪਾਠ ਦੇ ਅੰਤ ਤੱਕ, ਤੁਸੀਂ ਇਹ ਕਰ ਸਕੋਗੇ:

- ਸਮਝਾਉਣਾ ਕਿ MCP Apps ਕੀ ਹਨ।
- ਜਾਣਨਾ ਕਿ MCP Apps ਕਦੋਂ ਵਰਤਣੇ ਹਨ।
- ਆਪਣੇ MCP Apps ਬਣਾਉਣਾ ਅਤੇ ਏਕੀਕ੍ਰਿਤ ਕਰਨਾ।

## MCP Apps — ਇਹ ਕਿਵੇਂ ਕੰਮ ਕਰਦਾ ਹੈ

MCP Apps ਦਾ ਵਿਚਾਰ ਅਜਿਹਾ ਜਵਾਬ ਦੇਣਾ ਹੈ ਜੋ ਅਸਲ ਵਿੱਚ ਰੈਂਡਰ ਕੀਤੇ ਜਾਣ ਵਾਲੇ ਕੰਪੋਨੈਂਟ ਵਾਂਗ ਹੋਵੇ। ਅਜਿਹੇ ਕੰਪੋਨੈਂਟ ਵਿੱਚ ਦ੍ਰਿਸ਼ ਅਤੇ ਇੰਟਰਐਕਟਿਵ ਵਿਸ਼ੇਸ਼ਤਾਵਾਂ ਦੋਵੇਂ ਹੋ ਸਕਦੀਆਂ ਹਨ, ਜਿਵੇਂ ਬਟਨ ਕਲਿੱਕ, ਵਰਤੋਂਕਾਰ ਇਨਪੁੱਟ ਅਤੇ ਹੋਰ। ਆਓ ਸਰਵਰ ਵਾਲੇ ਪਾਸੇ ਅਤੇ ਆਪਣੇ MCP ਸਰਵਰ ਤੋਂ ਸ਼ੁਰੂ ਕਰੀਏ। MCP App ਕੰਪੋਨੈਂਟ ਬਣਾਉਣ ਲਈ ਤੁਹਾਨੂੰ ਇੱਕ ਟੂਲ ਦੇ ਨਾਲ ਐਪਲੀਕੇਸ਼ਨ ਸਰੋਤ ਵੀ ਬਣਾਉਣਾ ਪਵੇਗਾ। ਇਹ ਦੋਵੇਂ ਹਿੱਸੇ resourceUri ਰਾਹੀਂ ਜੁੜੇ ਹੁੰਦੇ ਹਨ। 
ਹੇਠਾਂ ਦਿੱਤੇ ਟੁਕੜੇ ਇਸ ਦੇ ਹਿੱਸੇ ਦਰਸਾਉਂਦੇ ਹਨ; ਸਾਰੇ
[ਪੂਰੇ ਨਮੂਨੇ](./code/typescript/README.md) ਇੰਪੋਰਟਾਂ, ਸਰੋਤ
ਰਜਿਸਟ੍ਰੇਸ਼ਨਾਂ ਅਤੇ ਸ਼ੁਰੂ ਕਰਨ ਦੀਆਂ ਹਦਾਇਤਾਂ ਲਈ ਵਰਤੋ।

ਇੱਥੇ ਇੱਕ ਉਦਾਹਰਨ ਹੈ। ਆਓ ਵੇਖੀਏ ਕਿ ਇਸ ਵਿੱਚ ਕੀ ਕੁਝ ਸ਼ਾਮਲ ਹੈ ਅਤੇ ਕਿਹੜਾ ਹਿੱਸਾ ਕੀ ਕਰਦਾ ਹੈ:

```text
server.ts -- responsible for registering tools and the component as a UI component
src/
  mcp-app.ts -- wiring up event handlers
mcp-app.html -- the user interface
```

ਇਹ ਦ੍ਰਿਸ਼ ਕੰਪੋਨੈਂਟ ਅਤੇ ਇਸ ਦੇ ਤਰਕ ਨੂੰ ਬਣਾਉਣ ਵਾਲੀ ਬਣਤਰ ਦਰਸਾਉਂਦਾ ਹੈ।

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

ਆਓ ਹੁਣ ਬੈਕਐਂਡ ਅਤੇ ਫਰੰਟਐਂਡ ਦੀਆਂ ਜ਼ਿੰਮੇਵਾਰੀਆਂ ਬਿਆਨ ਕਰੀਏ।

### ਬੈਕਐਂਡ

ਇੱਥੇ ਸਾਨੂੰ ਦੋ ਕੰਮ ਕਰਨੇ ਹਨ:

- ਉਹਨਾਂ ਟੂਲਾਂ ਨੂੰ ਰਜਿਸਟਰ ਕਰਨਾ ਜਿਨ੍ਹਾਂ ਨਾਲ ਅਸੀਂ ਇੰਟਰੈਕਟ ਕਰਨਾ ਚਾਹੁੰਦੇ ਹਾਂ।
- ਕੰਪੋਨੈਂਟ ਪਰਿਭਾਸ਼ਿਤ ਕਰਨਾ। 

**ਟੂਲ ਰਜਿਸਟਰ ਕਰਨਾ**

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

ਉੱਪਰ ਦਿੱਤਾ ਕੋਡ ਵਿਹਾਰ ਦਰਸਾਉਂਦਾ ਹੈ, ਜਿੱਥੇ ਇਹ ਇੱਕ ਟੂਲ ਉਪਲਬਧ ਕਰਾਉਂਦਾ ਹੈ ਜਿਸ ਦਾ ਨਾਮ ਹੈ `get-time`. ਇਹ ਕੋਈ ਇਨਪੁੱਟ ਨਹੀਂ ਲੈਂਦਾ, ਪਰ ਮੌਜੂਦਾ ਸਮਾਂ ਦਿੰਦਾ ਹੈ। ਸਾਡੇ ਕੋਲ ਟੂਲਾਂ ਲਈ ਇੱਕ `inputSchema` ਪਰਿਭਾਸ਼ਿਤ ਕਰਨ ਦੀ ਸਹੂਲਤ ਵੀ ਹੈ, ਜਿੱਥੇ ਵਰਤੋਂਕਾਰ ਤੋਂ ਇਨਪੁੱਟ ਲੈਣਾ ਲੋੜੀਂਦਾ ਹੋਵੇ। 

**ਕੰਪੋਨੈਂਟ ਰਜਿਸਟਰ ਕਰਨਾ**

ਉਸੇ ਫ਼ਾਈਲ ਵਿੱਚ, ਸਾਨੂੰ ਕੰਪੋਨੈਂਟ ਵੀ ਰਜਿਸਟਰ ਕਰਨਾ ਪਵੇਗਾ:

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

ਧਿਆਨ ਦਿਓ ਕਿ ਅਸੀਂ `resourceUri` ਦਾ ਜ਼ਿਕਰ ਕਰਦੇ ਹਾਂ, ਤਾਂ ਜੋ ਕੰਪੋਨੈਂਟ ਨੂੰ ਇਸ ਦੇ ਟੂਲਾਂ ਨਾਲ ਜੋੜਿਆ ਜਾ ਸਕੇ। ਉਹ callback ਵੀ ਮਹੱਤਵਪੂਰਨ ਹੈ ਜਿੱਥੇ ਅਸੀਂ UI ਫ਼ਾਈਲ ਲੋਡ ਕਰਕੇ ਕੰਪੋਨੈਂਟ ਵਾਪਸ ਕਰਦੇ ਹਾਂ।

### ਕੰਪੋਨੈਂਟ ਦਾ ਫਰੰਟਐਂਡ

ਬੈਕਐਂਡ ਵਾਂਗ, ਇੱਥੇ ਵੀ ਦੋ ਹਿੱਸੇ ਹਨ:

- ਸਿਰਫ਼ HTML ਵਿੱਚ ਲਿਖਿਆ ਫਰੰਟਐਂਡ।
- ਇਵੈਂਟ ਸੰਭਾਲਣ ਅਤੇ ਇਹ ਨਿਰਧਾਰਤ ਕਰਨ ਵਾਲਾ ਕੋਡ ਕਿ ਕੀ ਕਰਨਾ ਹੈ, ਜਿਵੇਂ ਟੂਲ ਕਾਲ ਕਰਨਾ ਜਾਂ ਪੇਰੈਂਟ ਵਿੰਡੋ ਨੂੰ ਸੁਨੇਹਾ ਭੇਜਣਾ।

**ਯੂਜ਼ਰ ਇੰਟਰਫੇਸ**

ਆਓ ਯੂਜ਼ਰ ਇੰਟਰਫੇਸ ਵੇਖੀਏ।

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

**ਇਵੈਂਟ ਜੋੜਨਾ**

ਆਖ਼ਰੀ ਹਿੱਸਾ ਇਵੈਂਟ ਜੋੜਨਾ ਹੈ। ਇਸ ਦਾ ਮਤਲਬ ਹੈ ਕਿ ਅਸੀਂ ਪਛਾਣਦੇ ਹਾਂ ਕਿ ਸਾਡੇ UI ਦੇ ਕਿਹੜੇ ਹਿੱਸੇ ਨੂੰ ਇਵੈਂਟ ਹੈਂਡਲਰਾਂ ਦੀ ਲੋੜ ਹੈ ਅਤੇ ਇਵੈਂਟ ਆਉਣ 'ਤੇ ਕੀ ਕਰਨਾ ਹੈ:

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

ਜਿਵੇਂ ਤੁਸੀਂ ਉੱਪਰੋਂ ਵੇਖ ਸਕਦੇ ਹੋ, ਇਹ DOM ਐਲੀਮੈਂਟਾਂ ਨੂੰ ਇਵੈਂਟਾਂ ਨਾਲ ਜੋੜਨ ਵਾਲਾ ਆਮ ਕੋਡ ਹੈ। ਖ਼ਾਸ ਤੌਰ 'ਤੇ ਇਸ ਕਾਲ ਵੱਲ ਧਿਆਨ ਦਿਓ `callServerTool` ਜੋ ਅੰਤ ਵਿੱਚ ਬੈਕਐਂਡ ਉੱਤੇ ਇੱਕ ਟੂਲ ਕਾਲ ਕਰਦੀ ਹੈ।

## MCP Apps ਸਮਰਥਨ ਵਾਲੇ ਅਤੇ ਬਿਨਾਂ ਸਮਰਥਨ ਵਾਲੇ ਹੋਸਟ

MCP Apps ਇੱਕ ਵਿਕਲਪਿਕ, ਸਥਿਰ ਐਕਸਟੈਂਸ਼ਨ ਹੈ ਜਿਸ ਦਾ ਨਾਮ `io.modelcontextprotocol/ui`.
ਇਸ ਦਾ ਸਮਰਥਨ ਕਰਨ ਵਾਲਾ ਹੋਸਟ ਇਸ ਐਕਸਟੈਂਸ਼ਨ ਦਾ ਇਸ਼ਤਿਹਾਰ
`io.modelcontextprotocol/clientCapabilities` ਹਰ ਬੇਨਤੀ ਉੱਤੇ ਦਿੰਦਾ ਹੈ।
[ਐਕਸਟੈਂਸ਼ਨਾਂ ਬਾਰੇ ਜਾਣਕਾਰੀ](https://modelcontextprotocol.io/extensions/overview#graceful-degradation)
ਦੱਸਦੀ ਹੈ ਕਿ ਛੱਡੀ ਗਈ ਐਕਸਟੈਂਸ਼ਨ ਨੂੰ ਅਸਮਰਥਿਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ, ਅਤੇ UI-ਸੁਧਰੇ ਟੂਲ ਦੇਣ ਵਾਲੇ ਸਰਵਰ ਨੂੰ
ਉਹਨਾਂ ਕਲਾਇੰਟਾਂ ਲਈ ਵੀ ਅਰਥਪੂਰਨ ਟੈਕਸਟ ਸਮੱਗਰੀ ਵਾਪਸ ਕਰਨੀ ਚਾਹੀਦੀ ਹੈ ਜੋ
UI ਐਕਸਟੈਂਸ਼ਨ ਦਾ ਸਮਰਥਨ ਨਹੀਂ ਕਰਦੇ।

| ਕਦਮ | ਇਸ਼ਤਿਹਾਰ ਦੇਣ ਵਾਲਾ ਹੋਸਟ `io.modelcontextprotocol/ui` | ਐਕਸਟੈਂਸ਼ਨ ਤੋਂ ਬਿਨਾਂ ਹੋਸਟ |
| --- | --- | --- |
| ਟੂਲਾਂ ਦੀ ਸੂਚੀ | ਪੜ੍ਹਦਾ ਹੈ `_meta.ui.resourceUri` ਅਤੇ ਸ਼ਾਇਦ ਪਹਿਲਾਂ ਹੀ ਲੋਡ ਕਰ ਲੈਂਦਾ ਹੈ `ui://` ਸਰੋਤ। | ਆਮ ਟੂਲ ਵੇਖਦਾ ਹੈ ਅਤੇ UI ਮੈਟਾਡੇਟਾ ਦੀ ਵਰਤੋਂ ਨਹੀਂ ਕਰ ਸਕਦਾ। |
| ਟੂਲ ਕਾਲ ਕਰਨਾ | UI ਸਰੋਤ ਨੂੰ ਰੈਂਡਰ ਕਰਦਾ ਹੈ, ਆਮ ਤੌਰ 'ਤੇ ਇੱਕ sandbox ਕੀਤੇ iframe ਵਿੱਚ ਜੋ `_meta.ui.csp`ਲਾਗੂ ਕਰਦਾ ਹੈ, ਅਤੇ ਨਤੀਜਾ ਉਸ ਨੂੰ ਦਿੰਦਾ ਹੈ। | ਸਿਰਫ਼ ਟੂਲ ਦਾ `content`ਦਿਖਾਉਂਦਾ ਹੈ, ਜਿਵੇਂ `get-time`. |
| ਅਗਲੀਆਂ ਕਾਰਵਾਈਆਂ | ਐਪ ਕਾਲ ਕਰਦਾ ਹੈ `callServerTool()` ਹੋਸਟ ਰਾਹੀਂ। | ਮਾਡਲ ਜਾਂ ਵਰਤੋਂਕਾਰ ਸਿੱਧੇ ਟੂਲ ਕਾਲ ਕਰਦੇ ਹਨ। |
| ਸਰਵਰ ਕੀ ਮੰਨ ਸਕਦਾ ਹੈ | ਸਿਰਫ਼ ਇਹ ਕਿ ਐਕਸਟੈਂਸ਼ਨ ਦਾ ਇਸ਼ਤਿਹਾਰ ਦਿੱਤਾ ਗਿਆ ਸੀ। ਹੋਸਟ ਫਿਰ ਵੀ ਇਸ ਨੂੰ ਰੈਂਡਰ ਨਾ ਕਰਨ ਦਾ ਫ਼ੈਸਲਾ ਕਰ ਸਕਦਾ ਹੈ। | ਰੈਂਡਰਿੰਗ ਬਾਰੇ ਕੁਝ ਵੀ ਨਹੀਂ। ਟੈਕਸਟ ਨਤੀਜਾ ਆਪਣੇ ਆਪ ਵਿੱਚ ਪੂਰਾ ਹੋਣਾ ਚਾਹੀਦਾ ਹੈ। |

ਇਸ ਪਾਠ ਦੇ ਨਮੂਨੇ ਵਿੱਚ ਹਰ ਟੂਲ ਟੈਕਸਟ ਨਤੀਜਾ ਵਾਪਸ ਕਰਦਾ ਹੈ, ਇਸ ਲਈ ਇਹ ਉਸ ਹੋਸਟ ਵਿੱਚ ਵੀ ਕੰਮ ਕਰਦਾ ਹੈ ਜੋ
ਇੰਟਰਫੇਸ ਰੈਂਡਰ ਨਹੀਂ ਕਰ ਸਕਦਾ। ਨਮੂਨੇ ਦਾ
[ਸਰਵਰ ਟੈਸਟ](../../../../03-GettingStarted/15-mcp-apps/code/typescript/my-app/server.test.mjs) ਇੱਕ ਸਧਾਰਨ SDK ਕਲਾਇੰਟ ਵਰਤਦਾ ਹੈ
ਜੋ UI ਐਕਸਟੈਂਸ਼ਨ ਦਾ ਇਸ਼ਤਿਹਾਰ ਨਹੀਂ ਦਿੰਦਾ, ਹਰ ਟੂਲ ਕਾਲ ਕਰਦਾ ਹੈ ਅਤੇ ਹਰੇਕ ਨਤੀਜੇ ਵਿੱਚ
ਟੈਕਸਟ ਦੀ ਜਾਂਚ ਕਰਦਾ ਹੈ। ਅਭਿਆਸ ਵਜੋਂ, ਜਾਣਕਾਰੀ ਸਿਰਫ਼ ਇੰਟਰਫੇਸ ਵਿੱਚ ਨਾ ਰੱਖੋ ਅਤੇ
ਪ੍ਰੋਟੋਕੋਲ `2026-07-28` ਦੇ ਸਮਰਥਨ ਨੂੰ MCP Apps ਦੇ ਸਮਰਥਨ ਦੇ ਬਰਾਬਰ ਨਾ ਸਮਝੋ; ਇਸ ਦੀ ਬਜਾਏ
ਇਸ਼ਤਿਹਾਰ ਦਿੱਤੀ ਐਕਸਟੈਂਸ਼ਨ ਦੀ ਜਾਂਚ ਕਰੋ।

## ਵਰਤੋਂਕਾਰ ਇਨਪੁੱਟ ਸੰਭਾਲਣਾ

ਹੁਣ ਤੱਕ ਅਸੀਂ ਇੱਕ ਅਜਿਹਾ ਕੰਪੋਨੈਂਟ ਵੇਖਿਆ ਹੈ ਜਿਸ ਵਿੱਚ ਇੱਕ ਬਟਨ ਹੈ, ਜਿਸ ਨੂੰ ਕਲਿੱਕ ਕਰਨ 'ਤੇ ਟੂਲ ਕਾਲ ਹੁੰਦਾ ਹੈ। ਆਓ ਵੇਖੀਏ ਕਿ ਕੀ ਅਸੀਂ ਇਨਪੁੱਟ ਫ਼ੀਲਡ ਵਰਗੇ ਹੋਰ UI ਐਲੀਮੈਂਟ ਜੋੜ ਸਕਦੇ ਹਾਂ ਅਤੇ ਟੂਲ ਨੂੰ ਆਰਗੂਮੈਂਟ ਭੇਜ ਸਕਦੇ ਹਾਂ। ਆਓ FAQ ਫੰਕਸ਼ਨੈਲਿਟੀ ਬਣਾਈਏ। ਇਹ ਇਸ ਤਰ੍ਹਾਂ ਕੰਮ ਕਰੇਗੀ:

- ਇੱਕ ਬਟਨ ਅਤੇ ਇੱਕ ਇਨਪੁੱਟ ਐਲੀਮੈਂਟ ਹੋਣਾ ਚਾਹੀਦਾ ਹੈ, ਜਿੱਥੇ ਵਰਤੋਂਕਾਰ ਖੋਜ ਲਈ ਕੋਈ ਕੀਵਰਡ ਲਿਖੇ, ਉਦਾਹਰਨ ਵਜੋਂ "Shipping"। ਇਸ ਨਾਲ ਬੈਕਐਂਡ ਉੱਤੇ ਇੱਕ ਟੂਲ ਕਾਲ ਹੋਵੇਗਾ ਜੋ FAQ ਡੇਟਾ ਵਿੱਚ ਖੋਜ ਕਰਦਾ ਹੈ।
- ਦੱਸੇ ਗਏ FAQ ਖੋਜ ਨੂੰ ਸਮਰਥਨ ਦੇਣ ਵਾਲਾ ਇੱਕ ਟੂਲ।

ਆਓ ਪਹਿਲਾਂ ਬੈਕਐਂਡ ਵਿੱਚ ਲੋੜੀਂਦਾ ਸਮਰਥਨ ਜੋੜੀਏ:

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

ਇੱਥੇ ਅਸੀਂ ਵੇਖ ਰਹੇ ਹਾਂ ਕਿ ਕਿਵੇਂ ਅਸੀਂ `inputSchema` ਨੂੰ ਭਰਦੇ ਹਾਂ ਅਤੇ ਇਸ ਨੂੰ `zod` ਸਕੀਮਾ ਦਿੰਦੇ ਹਾਂ:

```typescript
inputSchema: zod.object({
  query: zod.string().default("shipping"),
})
```

ਉੱਪਰਲੇ ਸਕੀਮਾ ਵਿੱਚ ਅਸੀਂ ਘੋਸ਼ਿਤ ਕਰਦੇ ਹਾਂ ਕਿ ਸਾਡੇ ਕੋਲ ਇੱਕ ਇਨਪੁੱਟ ਪੈਰਾਮੀਟਰ ਹੈ ਜਿਸ ਦਾ ਨਾਮ ਹੈ `query` ਅਤੇ ਇਹ ਵਿਕਲਪਿਕ ਹੈ, ਜਿਸ ਦਾ ਮੂਲ ਮੁੱਲ "shipping" ਹੈ। 

ਠੀਕ ਹੈ, ਹੁਣ ਅੱਗੇ ਵਧੀਏ *mcp-app.html* ਇਹ ਵੇਖਣ ਲਈ ਕਿ ਸਾਨੂੰ ਕਿਹੜਾ UI ਬਣਾਉਣਾ ਹੈ:

```html
<div class="faq">
    <h1>FAQ response</h1>
    <p>FAQ Response: <code id="faq-response">Loading...</code></p>
    <label for="faq-query">FAQ query</label>
    <input type="text" id="faq-query" placeholder="Enter FAQ query" />
    <button id="get-faq-btn">Get FAQ Response</button>
  </div>
```

ਦਿਖਾਈ ਦੇਣ ਵਾਲਾ ਲੇਬਲ ਇਨਪੁੱਟ ਦੀ ਪਛਾਣ ਕਰਾਉਂਦਾ ਹੈ। ਅੱਗੇ, ਇਵੈਂਟ ਜੋੜੋ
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

ਉੱਪਰਲੇ ਕੋਡ ਵਿੱਚ ਅਸੀਂ:

- ਇੰਟਰਐਕਟਿਵ UI ਐਲੀਮੈਂਟਾਂ ਦੇ ਹਵਾਲੇ ਬਣਾਉਂਦੇ ਹਾਂ।
- ਬਟਨ ਕਲਿੱਕ ਸੰਭਾਲ ਕੇ ਇਨਪੁੱਟ ਐਲੀਮੈਂਟ ਦਾ ਮੁੱਲ ਕੱਢਦੇ ਹਾਂ ਅਤੇ ਇਹ ਵੀ ਕਾਲ ਕਰਦੇ ਹਾਂ `app.callServerTool()` ਨਾਲ `name` ਅਤੇ `arguments` ਜਿੱਥੇ ਆਖ਼ਰੀ ਪੈਰਾਮੀਟਰ ਵਜੋਂ `query` ਮੁੱਲ ਦਿੱਤਾ ਜਾਂਦਾ ਹੈ। 

ਜਦੋਂ ਤੁਸੀਂ `callServerTool` ਨੂੰ ਕਾਲ ਕਰਦੇ ਹੋ ਤਾਂ ਅਸਲ ਵਿੱਚ ਕੀ ਹੁੰਦਾ ਹੈ ਕਿ ਇਹ ਪੇਰੈਂਟ ਵਿੰਡੋ ਨੂੰ ਸੁਨੇਹਾ ਭੇਜਦਾ ਹੈ ਅਤੇ ਉਹ ਵਿੰਡੋ ਅੰਤ ਵਿੱਚ MCP ਸਰਵਰ ਨੂੰ ਕਾਲ ਕਰਦੀ ਹੈ।

### ਅਜ਼ਮਾ ਕੇ ਵੇਖੋ

ਇਸ ਨੂੰ ਅਜ਼ਮਾਉਣ 'ਤੇ ਸਾਨੂੰ ਹੁਣ ਇਹ ਦਿਖਾਈ ਦੇਣਾ ਚਾਹੀਦਾ ਹੈ:
ਇਹ ਤਸਵੀਰਾਂ ਉਦਾਹਰਨ ਦਿਖਾਉਂਦੀਆਂ ਹਨ; ਹੋਸਟ ਇੰਟਰਫੇਸ ਵੱਖਰੇ ਹੋ ਸਕਦੇ ਹਨ।

![ਲੋਡ ਹੋਣ ਦਾ ਜਵਾਬ ਅਤੇ Get FAQ Response ਬਟਨ ਵਾਲਾ FAQ ਪੁੱਛਗਿੱਛ ਫ਼ੀਲਡ](../../../../translated_images/pa/faq.f78abe6b2cc68c83.webp)

ਅਤੇ ਇੱਥੇ ਅਸੀਂ "warranty" ਵਰਗਾ ਇਨਪੁੱਟ ਦੇ ਕੇ ਅਜ਼ਮਾਉਂਦੇ ਹਾਂ

![ਇੱਕ ਸਾਲ ਦੀ ਵਾਰੰਟੀ ਦੇ ਜਵਾਬ ਅਤੇ ਸਰਵਰ ਸਮੇਂ ਸਮੇਤ ਵਾਰੰਟੀ ਪੁੱਛਗਿੱਛ](../../../../translated_images/pa/faq-input.3e276f1c3d7e061e.webp)

ਇਸ ਕੋਡ ਨੂੰ ਚਲਾਉਣ ਲਈ, ਇੱਥੇ ਜਾਓ [ਕੋਡ ਭਾਗ](./code/README.md)

## Visual Studio Code ਵਿੱਚ ਜਾਂਚ

ਨਮੂਨਾ ਸਰਵਰ ਚੱਲ ਰਿਹਾ ਹੋਣ 'ਤੇ, ਚੁਣੋ **Copilot** VS Code ਸੈਸ਼ਨ ਦੇ
ਨਿਸ਼ਾਨੇ ਵਜੋਂ। ਚਲਾਓ **MCP: Add Server**, ਚੁਣੋ **HTTP**, ਅਤੇ ਦਰਜ ਕਰੋ
`http://127.0.0.1:3001/mcp`. ਸਰਵਰ ਦਾ ਨਾਮ ਦਿਓ, ਫਿਰ ਚੁਣੋ **Global** >
**Copilot Global**. ਸਵੀਕਾਰ ਕਰਨ ਤੋਂ ਪਹਿਲਾਂ ਭਰੋਸੇ ਸੰਬੰਧੀ ਕਿਸੇ ਵੀ ਸੁਨੇਹੇ ਦੀ ਸਮੀਖਿਆ ਕਰੋ। ਹੋਰ ਜਾਣਕਾਰੀ ਲਈ ਵੇਖੋ
[ਸੰਰਚਨਾ ਸੰਦਰਭ](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
ਸੰਰਚਨਾ ਦੇ ਹੋਰ ਟਿਕਾਣਿਆਂ ਲਈ।

ਹੋਸਟ ਨੂੰ ਵਰਤਣ ਲਈ ਕਹੋ `get-faq` ਅਤੇ ਟੂਲ-ਕਾਲ ਦੇ ਵੇਰਵਿਆਂ ਦੀ ਜਾਂਚ ਕਰੋ। ਮਾਡਲ ਦੀ
ਚੋਣ ਅਤੇ ਹੋਸਟ ਇੰਟਰਫੇਸ ਵੱਖਰੇ ਹੋ ਸਕਦੇ ਹਨ:

![VS Code Search FAQ ਟੂਲ ਚਲਾਉਣ ਦੀ ਇਜਾਜ਼ਤ ਮੰਗਦਾ ਹੈ।](../../../../translated_images/pa/vscode-run.16cbab9436499f32.webp)

ਉਦਾਹਰਨ ਲਈ, ਹੋਸਟ FAQ ਇੰਟਰਫੇਸ ਰੈਂਡਰ ਕਰ ਸਕਦਾ ਹੈ:

![VS Code ਵਿੱਚ ਵਾਰੰਟੀ ਦਾ ਜਵਾਬ ਦਿਖਾਉਂਦਾ FAQ ਇੰਟਰਫੇਸ।](../../../../translated_images/pa/vscode-ui.f2771dcfce25ca0f.webp)

## ਅਸਾਈਨਮੈਂਟ

ਪੱਥਰ-ਕਾਗਜ਼-ਕੈਂਚੀ ਦੀ ਖੇਡ ਬਣਾਓ। ਇਸ ਵਿੱਚ ਇਹ ਚੀਜ਼ਾਂ ਹੋਣੀਆਂ ਚਾਹੀਦੀਆਂ ਹਨ:

UI:

- ਵਿਕਲਪਾਂ ਵਾਲੀ ਡ੍ਰੌਪ-ਡਾਊਨ ਸੂਚੀ
- ਚੋਣ ਜਮ੍ਹਾਂ ਕਰਨ ਲਈ ਇੱਕ ਬਟਨ
- ਇੱਕ ਲੇਬਲ ਜੋ ਦਿਖਾਏ ਕਿ ਕਿਸ ਨੇ ਕੀ ਚੁਣਿਆ ਅਤੇ ਕੌਣ ਜਿੱਤਿਆ

ਸਰਵਰ:

- ਇਸ ਵਿੱਚ rock paper scissor ਟੂਲ ਹੋਣਾ ਚਾਹੀਦਾ ਹੈ ਜੋ ਇਨਪੁੱਟ ਵਜੋਂ "choice" ਲੈਂਦਾ ਹੈ। ਇਸ ਨੂੰ ਕੰਪਿਊਟਰ ਦੀ ਚੋਣ ਵੀ ਦਿਖਾਉਣੀ ਅਤੇ ਜੇਤੂ ਨਿਰਧਾਰਤ ਕਰਨਾ ਚਾਹੀਦਾ ਹੈ

## ਹੱਲ

[ਹੱਲ](./assignment/README.md)

## ਸਾਰ

MCP Apps ਸਰਵਰ ਨੂੰ ਆਪਣੇ ਡੇਟਾ ਦੇ ਨਾਲ ਇੱਕ ਇੰਟਰਫੇਸ ਦੇਣ ਦਿੰਦਾ ਹੈ। ਹੋਸਟ
ਇੰਟਰਫੇਸ ਨੂੰ iframe ਵਿੱਚ ਦਿਖਾ ਸਕਦਾ ਹੈ ਅਤੇ ਇਸ ਦੇ ਸੁਨੇਹੇ ਸਰਵਰ ਤੱਕ ਪਹੁੰਚਾ ਸਕਦਾ ਹੈ।
JavaScript ਅਤੇ React ਦੀਆਂ ਲਾਇਬ੍ਰੇਰੀਆਂ ਇਸ ਸੰਚਾਰ ਨੂੰ ਸੰਭਾਲਣ ਵਿੱਚ ਮਦਦ ਕਰਦੀਆਂ ਹਨ।

## ਮੁੱਖ ਸਿੱਖਿਆਵਾਂ

ਤੁਸੀਂ ਇਹ ਸਿੱਖਿਆ:

- MCP Apps ਇੱਕ ਨਵਾਂ ਮਿਆਰ ਹੈ, ਜੋ ਡੇਟਾ ਅਤੇ UI ਵਿਸ਼ੇਸ਼ਤਾਵਾਂ ਦੋਵੇਂ ਦੇਣ ਸਮੇਂ ਲਾਭਦਾਇਕ ਹੋ ਸਕਦਾ ਹੈ।
- ਹੋਸਟ ਐਪ ਇੰਟਰਫੇਸਾਂ ਨੂੰ iframe ਵਿੱਚ ਅਲੱਗ ਰੱਖ ਸਕਦੇ ਹਨ। ਸਿਰਫ਼ ਅਲੱਗ ਰੱਖਣਾ
  ਐਪ, ਇਸ ਦੀਆਂ ਇਜਾਜ਼ਤਾਂ ਅਤੇ ਹੋਸਟ ਦੇ ਸੁਰੱਖਿਆ ਨਿਯੰਤਰਣਾਂ ਦੀ ਸਮੀਖਿਆ ਕਰਨ ਦੀ ਲੋੜ ਖ਼ਤਮ ਨਹੀਂ ਕਰਦਾ।

## ਆਪਣੀ ਸਮਝ ਦੀ ਜਾਂਚ ਕਰੋ

ਕੀ ਐਪ ਨੂੰ ਸਿਰਫ਼ iframe ਵਿੱਚ ਰੱਖਣ ਨਾਲ ਉਸ ਉੱਤੇ ਭਰੋਸਾ ਕਰਨਾ ਸੁਰੱਖਿਅਤ ਹੋ ਜਾਂਦਾ ਹੈ? ਨਹੀਂ। ਸਮੀਖਿਆ ਕਰੋ
ਐਪ, ਇਜਾਜ਼ਤਾਂ, ਸੁਨੇਹਾ ਸੰਭਾਲਣ ਅਤੇ ਹੋਸਟ ਦੇ ਸੁਰੱਖਿਆ ਨਿਯੰਤਰਣਾਂ ਦੀ ਵੀ।

## ਅੱਗੇ ਕੀ

ਵਾਪਸ ਜਾਓ [ਸਿੱਖਣ ਮਾਰਗ ਵੱਲ](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->