# MCP Apps

ಈ ಪಾಠವು ಗುರಿಯಾಗಿರಿಸುವುದು [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**ಮಟ್ಟ:** ಮುಂದುವರಿದ; ಐಚ್ಛಿಕ. **ಯೋಜಿತ ಸಮಯ:** 60–120 ನಿಮಿಷಗಳು, ಇದರಲ್ಲಿ ಸೇರಿಲ್ಲ
ಸೆಟಪ್. **ಪೂರ್ವಾಪೇಕ್ಷೆ:** ನಲ್ಲಿ ಸರ್ವರ್ ನಿರ್ಮಿಸಿ ಪರೀಕ್ಷಿಸಿ
[ಮೂಲ ಕಲಿಕಾ ಮಾರ್ಗ](../README.md#your-learning-path).

**ಐಚ್ಛಿಕ ಮಾರ್ಗ:** ಅನ್ವೇಷಿಸಿ
[MRTR elicitation](../../05-AdvancedTopics/mcp-protocol-features/README.md) ಅಥವಾ
ಹಿಂತಿರುಗಿ [ಕಲಿಕಾ ಮಾರ್ಗಕ್ಕೆ](../README.md#your-learning-path).

MCP Apps ಸರ್ವರ್‌ಗೆ ಸಂವಾದಾತ್ಮಕ ಇಂಟರ್‌ಫೇಸ್ ಒದಗಿಸಲು ಅವಕಾಶ ನೀಡುತ್ತದೆ; ಇದು ಟೂಲ್‌ನ
ಫಲಿತಾಂಶದ ಜೊತೆಯಲ್ಲಿರುತ್ತದೆ. ಹೊಂದಾಣಿಕೆಯ ಹೋಸ್ಟ್ ಆ ಇಂಟರ್‌ಫೇಸ್ ಅನ್ನು ಪ್ರದರ್ಶಿಸಬಲ್ಲದು; ಹೀಗಾಗಿ ಕಲಿಯುವವರು
ಪ್ರತ್ಯೇಕ ಫ್ರಂಟ್‌ಎಂಡ್ ನಿರ್ಮಿಸದೆಯೇ ಫಲಿತಾಂಶದೊಂದಿಗೆ ಕೆಲಸ ಮಾಡಬಹುದು.

## ಅವಲೋಕನ

ಈ ಪಾಠವು MCP Apps ವಿಸ್ತರಣೆಯನ್ನು ಪರಿಚಯಿಸುತ್ತದೆ ಮತ್ತು ಹೊಂದಾಣಿಕೆಯ ಹೋಸ್ಟ್‌ನಲ್ಲಿ ಸರಳ ಆಪ್ ಅನ್ನು ಹೇಗೆ ನಿರ್ಮಿಸಿ
ಪ್ರಯತ್ನಿಸಬಹುದು ಎಂಬುದನ್ನು ತೋರಿಸುತ್ತದೆ.

## ಕಲಿಕಾ ಉದ್ದೇಶಗಳು

ಸಂಪೂರ್ಣ TypeScript ಮಾದರಿಗಾಗಿ `code/typescript/my-app`, ಚಲಾಯಿಸಿ
`npm ci` ಅದಾದ ನಂತರ `npm test` ಆ ಡೈರೆಕ್ಟರಿಯಿಂದ. ಪರೀಕ್ಷೆಯು UI ಅನ್ನು ನಿರ್ಮಿಸಿ
stdio ಮೂಲಕ ಅಧಿಕೃತ SDK ಕ್ಲೈಂಟ್ ಬಳಸಿ ಪ್ರತಿಯೊಂದು ಟೂಲ್‌ನ್ನೂ ಕರೆಮಾಡುತ್ತದೆ ಮತ್ತು ಪ್ರತಿಯೊಂದು
ರಿಸೋರ್ಸ್‌ನ್ನೂ ಓದುತ್ತದೆ. ಮಾದರಿಗಳು modular SDK 2.4.0, MCP Apps extension 2.0.4,
ಮತ್ತು ಪ್ರೋಟೋಕಾಲ್ ಅನ್ನು ಬಳಸುತ್ತವೆ `2026-07-28`.

ಈ ಪಾಠದ ಅಂತ್ಯಕ್ಕೆ, ನೀವು ಇವುಗಳನ್ನು ಮಾಡಲು ಸಾಧ್ಯವಾಗುತ್ತದೆ:

- MCP Apps ಎಂದರೇನು ಎಂಬುದನ್ನು ವಿವರಿಸಲು.
- MCP Apps ಅನ್ನು ಯಾವಾಗ ಬಳಸಬೇಕು ಎಂಬುದನ್ನು ತಿಳಿಯಲು.
- ನಿಮ್ಮದೇ MCP Apps ಅನ್ನು ನಿರ್ಮಿಸಿ ಸಂಯೋಜಿಸಲು.

## MCP Apps - ಇದು ಹೇಗೆ ಕೆಲಸ ಮಾಡುತ್ತದೆ

MCP Apps‌ನ ಉದ್ದೇಶವೆಂದರೆ ಮೂಲತಃ ರೆಂಡರ್ ಮಾಡಬೇಕಾದ ಒಂದು ಘಟಕವಾಗಿರುವ ಪ್ರತಿಕ್ರಿಯೆಯನ್ನು ಒದಗಿಸುವುದು. ಇಂತಹ ಘಟಕವು ದೃಶ್ಯರೂಪ ಮತ್ತು ಸಂವಾದಾತ್ಮಕತೆ ಎರಡನ್ನೂ ಹೊಂದಿರಬಹುದು; ಉದಾಹರಣೆಗೆ, ಬಟನ್ ಕ್ಲಿಕ್‌ಗಳು, ಬಳಕೆದಾರರ ಇನ್‌ಪುಟ್ ಮತ್ತು ಇನ್ನಷ್ಟು. ಸರ್ವರ್ ಬದಿ ಹಾಗೂ ನಮ್ಮ MCP Server‌ನಿಂದ ಪ್ರಾರಂಭಿಸೋಣ. MCP App ಘಟಕವನ್ನು ರಚಿಸಲು, ನೀವು ಟೂಲ್ ಜೊತೆಗೆ ಆಪ್ ರಿಸೋರ್ಸ್ ಅನ್ನೂ ರಚಿಸಬೇಕು. ಈ ಎರಡು ಭಾಗಗಳನ್ನು resourceUri ಸಂಪರ್ಕಿಸುತ್ತದೆ. 
ಕೆಳಗಿನ ತುಣುಕುಗಳು ಆ ಭಾಗಗಳನ್ನು ವಿವರಿಸುತ್ತವೆ; ಎಲ್ಲ ಆಮದುಗಳು, ರಿಸೋರ್ಸ್
[ಸಂಪೂರ್ಣ ಮಾದರಿ](./code/typescript/README.md) ನೋಂದಣಿಗಳು ಮತ್ತು ಪ್ರಾರಂಭದ ಸೂಚನೆಗಳಿಗಾಗಿ ಬಳಸಿ.
ಹಾಗೂ ಪ್ರಾರಂಭದ ಸೂಚನೆಗಳಿಗಾಗಿ ಬಳಸಿ.

ಇಲ್ಲಿ ಒಂದು ಉದಾಹರಣೆ ಇದೆ. ಇದರಲ್ಲಿ ಏನು ಒಳಗೊಂಡಿದೆ ಮತ್ತು ಯಾವ ಭಾಗ ಏನು ಮಾಡುತ್ತದೆ ಎಂಬುದನ್ನು ದೃಶ್ಯರೂಪದಲ್ಲಿ ನೋಡೋಣ:

```text
server.ts -- responsible for registering tools and the component as a UI component
src/
  mcp-app.ts -- wiring up event handlers
mcp-app.html -- the user interface
```

ಈ ಚಿತ್ರವು ಘಟಕ ಮತ್ತು ಅದರ ತರ್ಕವನ್ನು ರಚಿಸುವ ವಾಸ್ತುಶಿಲ್ಪವನ್ನು ವಿವರಿಸುತ್ತದೆ.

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

ಮುಂದೆ, ಬ್ಯಾಕೆಂಡ್ ಮತ್ತು ಫ್ರಂಟ್‌ಎಂಡ್‌ನ ಜವಾಬ್ದಾರಿಗಳನ್ನು ವಿವರಿಸೋಣ.

### ಬ್ಯಾಕೆಂಡ್

ಇಲ್ಲಿ ನಾವು ಸಾಧಿಸಬೇಕಾದ ಎರಡು ಕೆಲಸಗಳಿವೆ:

- ನಾವು ಸಂವಹನ ಮಾಡಲು ಬಯಸುವ ಟೂಲ್‌ಗಳನ್ನು ನೋಂದಾಯಿಸುವುದು.
- ಘಟಕವನ್ನು ವ್ಯಾಖ್ಯಾನಿಸುವುದು. 

**ಟೂಲ್ ನೋಂದಾಯಿಸುವುದು**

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

ಹಿಂದಿನ ಕೋಡ್ ವರ್ತನೆಯನ್ನು ವಿವರಿಸುತ್ತದೆ; ಅದರಲ್ಲಿ `get-time`ಎಂಬ ಟೂಲ್ ಅನ್ನು ಹೊರಗೆ ಒದಗಿಸಲಾಗಿದೆ. ಇದು ಯಾವುದೇ ಇನ್‌ಪುಟ್‌ಗಳನ್ನು ತೆಗೆದುಕೊಳ್ಳುವುದಿಲ್ಲ, ಆದರೆ ಪ್ರಸ್ತುತ ಸಮಯವನ್ನು ನೀಡುತ್ತದೆ. ನಾವು `inputSchema` ಬಳಕೆದಾರರ ಇನ್‌ಪುಟ್ ಸ್ವೀಕರಿಸಬೇಕಾದ ಟೂಲ್‌ಗಳಿಗೆ ವ್ಯಾಖ್ಯಾನಿಸುವ ಸಾಮರ್ಥ್ಯ ಹೊಂದಿದ್ದೇವೆ. 

**ಘಟಕವನ್ನು ನೋಂದಾಯಿಸುವುದು**

ಅದೇ ಫೈಲ್‌ನಲ್ಲಿ, ನಾವು ಘಟಕವನ್ನೂ ನೋಂದಾಯಿಸಬೇಕು:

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

ನಾವು ಹೇಗೆ `resourceUri` ಘಟಕವನ್ನು ಅದರ ಟೂಲ್‌ಗಳೊಂದಿಗೆ ಸಂಪರ್ಕಿಸುತ್ತೇವೆ ಎಂಬುದನ್ನು ಗಮನಿಸಿ. UI ಫೈಲ್ ಅನ್ನು ಲೋಡ್ ಮಾಡಿ ಘಟಕವನ್ನು ಹಿಂತಿರುಗಿಸುವ callback ಕೂಡ ಗಮನಾರ್ಹವಾಗಿದೆ.

### ಘಟಕದ ಫ್ರಂಟ್‌ಎಂಡ್

ಬ್ಯಾಕೆಂಡ್‌ನಂತೆಯೇ, ಇಲ್ಲಿಯೂ ಎರಡು ಭಾಗಗಳಿವೆ:

- ಶುದ್ಧ HTMLನಲ್ಲಿ ಬರೆದ ಫ್ರಂಟ್‌ಎಂಡ್.
- ಈವೆಂಟ್‌ಗಳನ್ನು ನಿರ್ವಹಿಸುವ ಮತ್ತು ಏನು ಮಾಡಬೇಕೆಂದು ನಿರ್ಧರಿಸುವ ಕೋಡ್; ಉದಾಹರಣೆಗೆ, ಟೂಲ್‌ಗಳನ್ನು ಕರೆಯುವುದು ಅಥವಾ ಪೇರೆಂಟ್ ವಿಂಡೋಗೆ ಸಂದೇಶ ಕಳುಹಿಸುವುದು.

**ಬಳಕೆದಾರ ಇಂಟರ್‌ಫೇಸ್**

ಬಳಕೆದಾರ ಇಂಟರ್‌ಫೇಸ್ ಅನ್ನು ನೋಡೋಣ.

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

**ಈವೆಂಟ್ ಸಂಪರ್ಕಿಸುವಿಕೆ**

ಕೊನೆಯ ಭಾಗವೆಂದರೆ ಈವೆಂಟ್ ಸಂಪರ್ಕಿಸುವಿಕೆ. ಅಂದರೆ, ನಮ್ಮ UIಯ ಯಾವ ಭಾಗಕ್ಕೆ ಈವೆಂಟ್ ಹ್ಯಾಂಡ್ಲರ್‌ಗಳು ಬೇಕು ಮತ್ತು ಈವೆಂಟ್‌ಗಳು ಸಂಭವಿಸಿದರೆ ಏನು ಮಾಡಬೇಕು ಎಂಬುದನ್ನು ಗುರುತಿಸುವುದು:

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

ಮೇಲಿನದರಿಂದ ಕಾಣುವಂತೆ, DOM ಅಂಶಗಳನ್ನು ಈವೆಂಟ್‌ಗಳಿಗೆ ಜೋಡಿಸುವ ಸಾಮಾನ್ಯ ಕೋಡ್ ಇದಾಗಿದೆ. ಗಮನಿಸಬೇಕಾದದ್ದು `callServerTool` ಬ್ಯಾಕೆಂಡ್‌ನಲ್ಲಿ ಟೂಲ್ ಅನ್ನು ಕರೆಯುವಂತೆ ಮಾಡುವ ಕರೆ.

## MCP Apps ಬೆಂಬಲವಿರುವ ಮತ್ತು ಇಲ್ಲದ ಹೋಸ್ಟ್‌ಗಳು

MCP Apps ಎಂಬುದು ಐಚ್ಛಿಕ, ಸ್ಥಿರ ವಿಸ್ತರಣೆಯಾಗಿದ್ದು, ಇದರ ಹೆಸರು `io.modelcontextprotocol/ui`.
ಇದನ್ನು ಬೆಂಬಲಿಸುವ ಹೋಸ್ಟ್ ವಿಸ್ತರಣೆಯನ್ನು ಹೀಗೆ ಪ್ರಕಟಿಸುತ್ತದೆ
`io.modelcontextprotocol/clientCapabilities` ಪ್ರತಿ ವಿನಂತಿಯಲ್ಲೂ. ಈ
[ವಿಸ್ತರಣೆಗಳ ಅವಲೋಕನ](https://modelcontextprotocol.io/extensions/overview#graceful-degradation)
ಬಿಟ್ಟುಕೊಟ್ಟಿರುವ ವಿಸ್ತರಣೆಯನ್ನು ಬೆಂಬಲವಿಲ್ಲದ್ದು ಎಂದು ಪರಿಗಣಿಸಬೇಕು ಎಂದು ಹೇಳುತ್ತದೆ; ಹಾಗೆಯೇ
UI-ವರ್ಧಿತ ಟೂಲ್‌ಗಳನ್ನು ಒದಗಿಸುವ ಸರ್ವರ್‌ಗಳು ಇನ್ನೂ ಅರ್ಥಪೂರ್ಣ ಪಠ್ಯ ವಿಷಯವನ್ನು ಹಿಂತಿರುಗಿಸಬೇಕು; ಇದು
UI ವಿಸ್ತರಣೆಯನ್ನು ಬೆಂಬಲಿಸದ ಕ್ಲೈಂಟ್‌ಗಳಿಗೂ ಅನ್ವಯಿಸುತ್ತದೆ.

| ಹಂತ | ಇದನ್ನು ಪ್ರಕಟಿಸುವ ಹೋಸ್ಟ್ `io.modelcontextprotocol/ui` | ವಿಸ್ತರಣೆಯಿಲ್ಲದ ಹೋಸ್ಟ್ |
| --- | --- | --- |
| ಟೂಲ್‌ಗಳ ಪಟ್ಟಿ ತೋರಿಸುವುದು | ಓದುತ್ತದೆ `_meta.ui.resourceUri` ಮತ್ತು ಇದನ್ನು ಮುಂಚಿತವಾಗಿ ಲೋಡ್ ಮಾಡಬಹುದು `ui://` ರಿಸೋರ್ಸ್. | ಸಾಮಾನ್ಯ ಟೂಲ್ ಅನ್ನು ನೋಡುತ್ತದೆ; UI ಮೆಟಾಡೇಟಾದಿಂದ ಅದಕ್ಕೆ ಯಾವುದೇ ಪ್ರಯೋಜನವಿಲ್ಲ. |
| ಟೂಲ್ ಕರೆಯುವುದು | UI ರಿಸೋರ್ಸ್ ಅನ್ನು ರೆಂಡರ್ ಮಾಡುತ್ತದೆ; ಸಾಮಾನ್ಯವಾಗಿ `_meta.ui.csp`ಅನ್ವಯಿಸುವ ಸ್ಯಾಂಡ್‌ಬಾಕ್ಸ್ ಮಾಡಿದ iframeನಲ್ಲಿ, ಮತ್ತು ಫಲಿತಾಂಶವನ್ನು ಅದಕ್ಕೆ ಕಳುಹಿಸುತ್ತದೆ. | ಟೂಲ್‌ನ `content`ಅನ್ನು ಮಾತ್ರ ತೋರಿಸುತ್ತದೆ; ಉದಾಹರಣೆಗೆ, `get-time`. |
| ನಿಂದ ಬಂದ ಸಮಯದ ಸ್ಟ್ರಿಂಗ್. | ಮುಂದಿನ ಕ್ರಿಯೆಗಳು `callServerTool()` ಆಪ್ ಕರೆ ಮಾಡುತ್ತದೆ | ಹೋಸ್ಟ್ ಮೂಲಕ. |
| ಮಾಡೆಲ್ ಅಥವಾ ಬಳಕೆದಾರರು ನೇರವಾಗಿ ಟೂಲ್‌ಗಳನ್ನು ಕರೆಯುತ್ತಾರೆ. | ಸರ್ವರ್ ಏನನ್ನು ಊಹಿಸಬಹುದು | ವಿಸ್ತರಣೆಯನ್ನು ಪ್ರಕಟಿಸಲಾಗಿದೆ ಎಂಬುದನ್ನು ಮಾತ್ರ. ಹೋಸ್ಟ್ ಅದನ್ನು ರೆಂಡರ್ ಮಾಡದಿರಲು ಇನ್ನೂ ನಿರ್ಧರಿಸಬಹುದು. |

ರೆಂಡರಿಂಗ್ ಕುರಿತು ಏನನ್ನೂ ಊಹಿಸಲಾಗದು. ಪಠ್ಯ ಫಲಿತಾಂಶವು ಸ್ವತಂತ್ರವಾಗಿ ಅರ್ಥಪೂರ್ಣವಾಗಿರಬೇಕು.
ಈ ಪಾಠದ ಮಾದರಿಯಲ್ಲಿನ ಪ್ರತಿಯೊಂದು ಟೂಲ್ ಪಠ್ಯ ಫಲಿತಾಂಶವನ್ನು ನೀಡುತ್ತದೆ; ಆದ್ದರಿಂದ ಅದು ಇಂಟರ್‌ಫೇಸ್ ಅನ್ನು ರೆಂಡರ್ ಮಾಡಲಾಗದ
[ಸರ್ವರ್ ಪರೀಕ್ಷೆ](../../../../03-GettingStarted/15-mcp-apps/code/typescript/my-app/server.test.mjs) ಸರಳ SDK ಕ್ಲೈಂಟ್ ಅನ್ನು ಬಳಸುತ್ತದೆ
ಅದು UI ವಿಸ್ತರಣೆಯನ್ನು ಪ್ರಕಟಿಸುವುದಿಲ್ಲ; ಪ್ರತಿಯೊಂದು ಟೂಲ್‌ನ್ನೂ ಕರೆಮಾಡಿ, ಪ್ರತಿ ಫಲಿತಾಂಶದಲ್ಲಿನ ಪಠ್ಯವನ್ನು
ಪರಿಶೀಲಿಸುತ್ತದೆ. ಅಭ್ಯಾಸವಾಗಿ, ಇಂಟರ್‌ಫೇಸ್‌ನಲ್ಲಿ ಮಾತ್ರ ಮಾಹಿತಿಯನ್ನು ಇರಿಸಬೇಡಿ; ಹಾಗೆಯೇ
ಪ್ರೋಟೋಕಾಲ್‌ಗೆ ಬೆಂಬಲವಿದೆ ಎಂದರೆ `2026-07-28` MCP Apps‌ಗೆ ಬೆಂಬಲವಿದೆ ಎಂದರ್ಥ ಎಂದು ಭಾವಿಸಬೇಡಿ; ಬದಲಿಗೆ ಪ್ರಕಟಿಸಿದ
ವಿಸ್ತರಣೆಯನ್ನು ಪರಿಶೀಲಿಸಿ.

## ಬಳಕೆದಾರರ ಇನ್‌ಪುಟ್ ನಿರ್ವಹಿಸುವುದು

ಇಲ್ಲಿಯವರೆಗೆ, ಕ್ಲಿಕ್ ಮಾಡಿದಾಗ ಟೂಲ್ ಅನ್ನು ಕರೆಯುವ ಬಟನ್ ಹೊಂದಿರುವ ಘಟಕವನ್ನು ನೋಡಿದ್ದೇವೆ. ಇನ್‌ಪುಟ್ ಫೀಲ್ಡ್‌ನಂತಹ ಇನ್ನಷ್ಟು UI ಅಂಶಗಳನ್ನು ಸೇರಿಸಿ, ಟೂಲ್‌ಗೆ ಆರ್ಗ್ಯುಮೆಂಟ್‌ಗಳನ್ನು ಕಳುಹಿಸಬಹುದೇ ಎಂದು ನೋಡೋಣ. FAQ ಕಾರ್ಯವೈಶಿಷ್ಟ್ಯವನ್ನು ಅಳವಡಿಸೋಣ. ಇದು ಹೀಗೆ ಕೆಲಸ ಮಾಡಬೇಕು:

- ಬಳಕೆದಾರರು "Shipping" ನಂತಹ ಕೀವರ್ಡ್‌ಗಾಗಿ ಹುಡುಕಲು ಪಠ್ಯವನ್ನು ನಮೂದಿಸುವ ಬಟನ್ ಮತ್ತು ಇನ್‌ಪುಟ್ ಅಂಶ ಇರಬೇಕು. ಇದು FAQ ಡೇಟಾದಲ್ಲಿ ಹುಡುಕುವ ಬ್ಯಾಕೆಂಡ್ ಟೂಲ್ ಅನ್ನು ಕರೆಯಬೇಕು.
- ಸೂಚಿಸಿದ FAQ ಹುಡುಕಾಟವನ್ನು ಬೆಂಬಲಿಸುವ ಟೂಲ್.

ಮೊದಲು ಬ್ಯಾಕೆಂಡ್‌ಗೆ ಅಗತ್ಯ ಬೆಂಬಲವನ್ನು ಸೇರಿಸೋಣ:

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

ಇಲ್ಲಿ ನಾವು ಹೇಗೆ ತುಂಬುತ್ತೇವೆ ಎಂಬುದನ್ನು ನೋಡುತ್ತಿದ್ದೇವೆ `inputSchema` ಮತ್ತು ಅದಕ್ಕೆ `zod` ಸ್ಕೀಮಾವನ್ನು ಹೀಗೆ ನೀಡುತ್ತೇವೆ:

```typescript
inputSchema: zod.object({
  query: zod.string().default("shipping"),
})
```

ಮೇಲಿನ ಸ್ಕೀಮಾದಲ್ಲಿ, ಎಂಬ ಹೆಸರಿನ ಇನ್‌ಪುಟ್ ಪ್ಯಾರಾಮೀಟರ್ ಇದೆ ಎಂದು ಘೋಷಿಸುತ್ತೇವೆ `query` ಮತ್ತು ಅದು ಐಚ್ಛಿಕವಾಗಿದ್ದು, "shipping" ಎಂಬ ಡೀಫಾಲ್ಟ್ ಮೌಲ್ಯವನ್ನು ಹೊಂದಿದೆ. 

ಸರಿ, ಈಗ ಮುಂದುವರಿಯೋಣ *mcp-app.html* ಇದಕ್ಕಾಗಿ ನಾವು ಯಾವ UI ರಚಿಸಬೇಕು ಎಂದು ನೋಡಲು:

```html
<div class="faq">
    <h1>FAQ response</h1>
    <p>FAQ Response: <code id="faq-response">Loading...</code></p>
    <label for="faq-query">FAQ query</label>
    <input type="text" id="faq-query" placeholder="Enter FAQ query" />
    <button id="get-faq-btn">Get FAQ Response</button>
  </div>
```

ಕಾಣುವ ಲೇಬಲ್ ಇನ್‌ಪುಟ್ ಅನ್ನು ಗುರುತಿಸುತ್ತದೆ. ಮುಂದಾಗಿ, ಈವೆಂಟ್‌ಗಳನ್ನು ಜೋಡಿಸಿ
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

ಮೇಲಿನ ಕೋಡ್‌ನಲ್ಲಿ ನಾವು:

- ಸಂವಾದಾತ್ಮಕ UI ಅಂಶಗಳಿಗೆ ಉಲ್ಲೇಖಗಳನ್ನು ರಚಿಸುತ್ತೇವೆ.
- ಬಟನ್ ಕ್ಲಿಕ್ ಅನ್ನು ನಿರ್ವಹಿಸಿ, ಇನ್‌ಪುಟ್ ಅಂಶದ ಮೌಲ್ಯವನ್ನು ಹೊರತೆಗೆಯುತ್ತೇವೆ; ಜೊತೆಗೆ ಕರೆಯುತ್ತೇವೆ `app.callServerTool()` ಇದನ್ನು `name` ಮತ್ತು `arguments` ಇದರ ಕೊನೆಯದು `query` ಅನ್ನು ಮೌಲ್ಯವಾಗಿ ಕಳುಹಿಸುತ್ತದೆ. 

ನೀವು ಕರೆ ಮಾಡಿದಾಗ ನಿಜವಾಗಿ ಏನಾಗುತ್ತದೆ ಎಂದರೆ `callServerTool` ಅದು ಪೇರೆಂಟ್ ವಿಂಡೋಗೆ ಸಂದೇಶ ಕಳುಹಿಸುತ್ತದೆ; ಆ ವಿಂಡೋ ನಂತರ MCP Server ಅನ್ನು ಕರೆಯುತ್ತದೆ.

### ಪ್ರಯತ್ನಿಸಿ

ಇದನ್ನು ಪ್ರಯತ್ನಿಸಿದಾಗ ಈಗ ನಮಗೆ ಹೀಗಿರುವುದನ್ನು ಕಾಣಬೇಕು:
ಈ ಚಿತ್ರಗಳು ಉದಾಹರಣೆಯನ್ನು ತೋರಿಸುತ್ತವೆ; ಹೋಸ್ಟ್ ಇಂಟರ್‌ಫೇಸ್‌ಗಳು ವಿಭಿನ್ನವಾಗಿರಬಹುದು.

![ಲೋಡಿಂಗ್ ಪ್ರತಿಕ್ರಿಯೆ ಮತ್ತು Get FAQ Response ಬಟನ್ ಹೊಂದಿರುವ FAQ ಪ್ರಶ್ನೆ ಫೀಲ್ಡ್](../../../../translated_images/kn/faq.f78abe6b2cc68c83.webp)

ಮತ್ತು "warranty" ಎಂಬ ಇನ್‌ಪುಟ್ ಬಳಸಿ ಪ್ರಯತ್ನಿಸಿದಾಗ ಹೀಗಿರುತ್ತದೆ

![ಒಂದು ವರ್ಷದ ವಾರಂಟಿ ಪ್ರತಿಕ್ರಿಯೆ ಮತ್ತು ಸರ್ವರ್ ಸಮಯವನ್ನು ತೋರಿಸುವ Warranty ಪ್ರಶ್ನೆ](../../../../translated_images/kn/faq-input.3e276f1c3d7e061e.webp)

ಈ ಕೋಡ್ ಅನ್ನು ಚಲಾಯಿಸಲು, ಇಲ್ಲಿಗೆ ಹೋಗಿ [ಕೋಡ್ ವಿಭಾಗ](./code/README.md)

## Visual Studio Codeನಲ್ಲಿ ಪರೀಕ್ಷಿಸುವುದು

ಮಾದರಿ ಸರ್ವರ್ ಚಾಲನೆಯಲ್ಲಿರುವಾಗ, **Copilot** ಅನ್ನು VS Code ಸೆಷನ್‌ನ
ಗುರಿಯಾಗಿ ಆಯ್ಕೆಮಾಡಿ. ಚಲಾಯಿಸಿ **MCP: Add Server**, ಆಯ್ಕೆಮಾಡಿ **HTTP**, ಮತ್ತು ನಮೂದಿಸಿ
`http://127.0.0.1:3001/mcp`. ಸರ್ವರ್‌ಗೆ ಹೆಸರಿಟ್ಟು, ನಂತರ ಆಯ್ಕೆಮಾಡಿ **Global** >
**Copilot Global**. ಸ್ವೀಕರಿಸುವ ಮೊದಲು ಯಾವುದೇ ವಿಶ್ವಾಸ-ಸಂಬಂಧಿತ ಸೂಚನೆಗಳನ್ನು ಪರಿಶೀಲಿಸಿ. ಇತರ ಕಾನ್ಫಿಗರೇಶನ್ ಗುರಿಗಳಿಗಾಗಿ
[ಕಾನ್ಫಿಗರೇಶನ್ ಉಲ್ಲೇಖ](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
ನೋಡಿ.

ಹೋಸ್ಟ್‌ಗೆ ಇದನ್ನು ಬಳಸಲು ಹೇಳಿ `get-faq` ಮತ್ತು ಟೂಲ್-ಕರೆ ವಿವರಗಳನ್ನು ಪರಿಶೀಲಿಸಿ. ಮಾಡೆಲ್‌ನ
ಆಯ್ಕೆ ಮತ್ತು ಹೋಸ್ಟ್ ಇಂಟರ್‌ಫೇಸ್ ಬದಲಾಗಬಹುದು:

![Search FAQ ಟೂಲ್ ಅನ್ನು ಚಲಾಯಿಸಲು VS Code ಅನುಮತಿಯನ್ನು ಕೇಳುತ್ತದೆ.](../../../../translated_images/kn/vscode-run.16cbab9436499f32.webp)

ಉದಾಹರಣೆಗೆ, ಹೋಸ್ಟ್ FAQ ಇಂಟರ್‌ಫೇಸ್ ಅನ್ನು ರೆಂಡರ್ ಮಾಡಬಹುದು:

![ವಾರಂಟಿ ಪ್ರತಿಕ್ರಿಯೆಯನ್ನು ತೋರಿಸುವ VS Codeನ FAQ ಇಂಟರ್‌ಫೇಸ್.](../../../../translated_images/kn/vscode-ui.f2771dcfce25ca0f.webp)

## ಅಸೈನ್‌ಮೆಂಟ್

ರಾಕ್ ಪೇಪರ್ ಸಿಸರ್ಸ್ ಆಟವನ್ನು ರಚಿಸಿ. ಇದರಲ್ಲಿ ಕೆಳಗಿನವುಗಳಿರಬೇಕು:

UI:

- ಆಯ್ಕೆಗಳಿರುವ ಡ್ರಾಪ್‌ಡೌನ್ ಪಟ್ಟಿ
- ಆಯ್ಕೆಯನ್ನು ಸಲ್ಲಿಸಲು ಒಂದು ಬಟನ್
- ಯಾರು ಏನನ್ನು ಆಯ್ಕೆಮಾಡಿದರು ಮತ್ತು ಯಾರು ಗೆದ್ದರು ಎಂದು ತೋರಿಸುವ ಲೇಬಲ್

ಸರ್ವರ್:

- ಇನ್‌ಪುಟ್ ಆಗಿ "choice" ತೆಗೆದುಕೊಳ್ಳುವ rock paper scissor ಟೂಲ್ ಇರಬೇಕು. ಅದು ಕಂಪ್ಯೂಟರ್‌ನ ಆಯ್ಕೆಯನ್ನೂ ತೋರಿಸಿ, ವಿಜೇತರನ್ನು ನಿರ್ಧರಿಸಬೇಕು

## ಪರಿಹಾರ

[ಪರಿಹಾರ](./assignment/README.md)

## ಸಾರಾಂಶ

MCP Apps ಸರ್ವರ್‌ಗೆ ಅದರ ಡೇಟಾದ ಜೊತೆಗೆ ಇಂಟರ್‌ಫೇಸ್ ಒದಗಿಸಲು ಅವಕಾಶ ನೀಡುತ್ತದೆ. ಹೋಸ್ಟ್
ಇಂಟರ್‌ಫೇಸ್ ಅನ್ನು iframeನಲ್ಲಿ ಪ್ರದರ್ಶಿಸಿ, ಅದರ ಸಂದೇಶಗಳನ್ನು ಸರ್ವರ್‌ಗೆ ರವಾನಿಸಬಹುದು.
JavaScript ಮತ್ತು React ಲೈಬ್ರರಿಗಳು ಆ ಸಂವಹನವನ್ನು ನಿರ್ವಹಿಸಲು ಸಹಾಯ ಮಾಡುತ್ತವೆ.

## ಮುಖ್ಯ ಅಂಶಗಳು

ನೀವು ಕಲಿತದ್ದು ಇಲ್ಲಿದೆ:

- ಡೇಟಾ ಮತ್ತು UI ವೈಶಿಷ್ಟ್ಯಗಳನ್ನು ಒಟ್ಟಿಗೆ ಒದಗಿಸಲು ಬಯಸಿದಾಗ MCP Apps ಒಂದು ಹೊಸ ಮಾನದಂಡವಾಗಿದ್ದು ಉಪಯುಕ್ತವಾಗಬಹುದು.
- ಹೋಸ್ಟ್‌ಗಳು ಆಪ್ ಇಂಟರ್‌ಫೇಸ್‌ಗಳನ್ನು iframeನಲ್ಲಿ ಪ್ರತ್ಯೇಕಿಸಬಹುದು. ಆದರೆ ಪ್ರತ್ಯೇಕಿಸುವುದರಿಂದ ಮಾತ್ರ
  ಆಪ್, ಅದರ ಅನುಮತಿಗಳು ಮತ್ತು ಹೋಸ್ಟ್‌ನ ಭದ್ರತಾ ನಿಯಂತ್ರಣಗಳನ್ನು ಪರಿಶೀಲಿಸುವ ಅಗತ್ಯ ತಪ್ಪುವುದಿಲ್ಲ.

## ನಿಮ್ಮ ತಿಳುವಳಿಕೆಯನ್ನು ಪರಿಶೀಲಿಸಿ

ಆಪ್ ಅನ್ನು iframeನಲ್ಲಿ ಇರಿಸುವುದರಿಂದ ಮಾತ್ರ ಅದನ್ನು ನಂಬುವುದು ಸುರಕ್ಷಿತವಾಗುತ್ತದೆಯೇ? ಇಲ್ಲ. ಆಪ್, ಅನುಮತಿಗಳು,
ಸಂದೇಶ ನಿರ್ವಹಣೆ ಮತ್ತು ಹೋಸ್ಟ್‌ನ ಭದ್ರತಾ ನಿಯಂತ್ರಣಗಳನ್ನೂ ಪರಿಶೀಲಿಸಿ.

## ಮುಂದೇನು

ಹಿಂತಿರುಗಿ [ಕಲಿಕಾ ಮಾರ್ಗಕ್ಕೆ](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ಅಸ್ವೀಕಾರ**:
ಈ ದಸ್ತಾವೇಜು AI ಅನುವಾದ ಸೇವೆ [Co-op Translator](https://github.com/Azure/co-op-translator) ಬಳಸಿ ಅನುವಾದಿಸಲಾಗಿದೆ. ನಾವು ನಿಖರತೆಯನ್ನು ಸಾಧಿಸಲು ಪ್ರಯತ್ನಿಸುತ್ತಿದ್ದರೂ, ದಯವಿಟ್ಟು ಗಮನಿಸಿ, ಸ್ವಯಂಚಾಲಿತ ಅನುವಾದಗಳಲ್ಲಿ ದೋಷಗಳು ಅಥವಾ ಅಸಡ್ಡೆಗಳು ಇರಬಹುದು. ಮೂಲ ಭಾಷೆಯಲ್ಲಿರುವ ಮೂಲ ದಸ್ತಾವೇಜು ಪ್ರಾಮಾಣಿಕ ಮೂಲವೆಂದು ಪರಿಗಣಿಸಬೇಕು. ಪ್ರಮುಖ ಮಾಹಿತಿಗಾಗಿ, ವೃತ್ತಿಪರ ಮಾನವ ಅನುವಾದವನ್ನು ಶಿಫಾರಸು ಮಾಡಲಾಗುತ್ತದೆ. ಈ ಅನುವಾದವನ್ನು ಬಳಸುವ ಮೂಲಕ ಉಂಟಾಗುವ ಯಾವುದೇ ತಪ್ಪು ಅರ್ಥಗಳ ಅಥವಾ ತಪ್ಪು ವ್ಯಾಖ್ಯಾನಗಳ ಬಗ್ಗೆ ನಾವು ಹೊಣೆಗಾರರಲ್ಲ.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->