# ಕ್ಲೈಂಟ್ ರಚಿಸುವುದು

ಈ ಪಾಠವು ಗುರಿಯಾಗಿರಿಸುವುದು [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**ಮಟ್ಟ:** ಆರಂಭಿಕ. **ಯೋಜಿತ ಸಮಯ:** ಸೆಟಪ್ ಸಮಯ ಹೊರತುಪಡಿಸಿ 45–90 ನಿಮಿಷಗಳು.
**ಪೂರ್ವಾಪೇಕ್ಷಿತ:** [ನಿಮ್ಮ ಮೊದಲ ಸರ್ವರ್](../01-first-server/README.md).

**ಕಲಿಕೆಯ ಹಾದಿ:** [ಹಿಂದಿನದು: ಮೊದಲ ಸರ್ವರ್](../01-first-server/README.md) |
[ಮುಂದಿನದು: LLM ಹೊಂದಿರುವ ಕ್ಲೈಂಟ್](../03-llm-client/README.md).

ಕ್ಲೈಂಟ್‌ಗಳು ಕಸ್ಟಮ್ ಅಪ್ಲಿಕೇಶನ್‌ಗಳು ಅಥವಾ ಸ್ಕ್ರಿಪ್ಟ್‌ಗಳಾಗಿದ್ದು, ಸಂಪನ್ಮೂಲಗಳು, ಪರಿಕರಗಳು ಮತ್ತು ಪ್ರಾಂಪ್ಟ್‌ಗಳನ್ನು ಕೇಳಲು MCP Server‌ನೊಂದಿಗೆ ನೇರವಾಗಿ ಸಂವಹನ ನಡೆಸುತ್ತವೆ. ಸರ್ವರ್‌ನೊಂದಿಗೆ ಸಂವಹನ ನಡೆಸಲು ಗ್ರಾಫಿಕಲ್ ಇಂಟರ್‌ಫೇಸ್ ಒದಗಿಸುವ ಇನ್‌ಸ್ಪೆಕ್ಟರ್ ಪರಿಕರವನ್ನು ಬಳಸುವುದಕ್ಕಿಂತ ಭಿನ್ನವಾಗಿ, ನಿಮ್ಮದೇ ಕ್ಲೈಂಟ್ ಬರೆಯುವುದರಿಂದ ಪ್ರೋಗ್ರಾಮ್ಯಾಟಿಕ್ ಮತ್ತು ಸ್ವಯಂಚಾಲಿತ ಸಂವಹನ ಸಾಧ್ಯವಾಗುತ್ತದೆ. ಇದರಿಂದ ಡೆವಲಪರ್‌ಗಳು MCP ಸಾಮರ್ಥ್ಯಗಳನ್ನು ತಮ್ಮದೇ ಕೆಲಸದ ಹರಿವುಗಳಿಗೆ ಸಂಯೋಜಿಸಲು, ಕಾರ್ಯಗಳನ್ನು ಸ್ವಯಂಚಾಲಿತಗೊಳಿಸಲು ಮತ್ತು ನಿರ್ದಿಷ್ಟ ಅಗತ್ಯಗಳಿಗೆ ತಕ್ಕ ಕಸ್ಟಮ್ ಪರಿಹಾರಗಳನ್ನು ನಿರ್ಮಿಸಲು ಸಾಧ್ಯವಾಗುತ್ತದೆ.

## ಅವಲೋಕನ

ಈ ಪಾಠವು Model Context Protocol ಪರಿಸರ ವ್ಯವಸ್ಥೆಯಲ್ಲಿನ (MCP) ಕ್ಲೈಂಟ್‌ಗಳ ಪರಿಕಲ್ಪನೆಯನ್ನು ಪರಿಚಯಿಸುತ್ತದೆ. ನಿಮ್ಮದೇ ಕ್ಲೈಂಟ್ ಬರೆಯುವುದು ಮತ್ತು ಅದನ್ನು MCP Server‌ಗೆ ಸಂಪರ್ಕಿಸುವುದನ್ನು ನೀವು ಕಲಿಯುವಿರಿ.

## ಕಲಿಕೆಯ ಉದ್ದೇಶಗಳು

ಈ ಪಾಠದ ಅಂತ್ಯದ ವೇಳೆಗೆ, ನಿಮಗೆ ಇವು ಸಾಧ್ಯವಾಗುತ್ತವೆ:

- ಕ್ಲೈಂಟ್ ಏನು ಮಾಡಬಲ್ಲದು ಎಂಬುದನ್ನು ಅರ್ಥಮಾಡಿಕೊಳ್ಳುವುದು.
- ನಿಮ್ಮದೇ ಕ್ಲೈಂಟ್ ಬರೆಯುವುದು.
- ಕ್ಲೈಂಟ್ ಸರಿಯಾಗಿ ಕಾರ್ಯನಿರ್ವಹಿಸುತ್ತಿದೆಯೇ ಎಂದು ಖಚಿತಪಡಿಸಿಕೊಳ್ಳಲು ಅದನ್ನು MCP ಸರ್ವರ್‌ನೊಂದಿಗೆ ಸಂಪರ್ಕಿಸಿ ಪರೀಕ್ಷಿಸುವುದು.

## ಕ್ಲೈಂಟ್ ಬರೆಯಲು ಏನು ಬೇಕು?

ಕ್ಲೈಂಟ್ ಬರೆಯಲು ನೀವು ಈ ಕೆಳಗಿನವುಗಳನ್ನು ಮಾಡಬೇಕು:

- **ಸರಿಯಾದ ಲೈಬ್ರರಿಗಳನ್ನು ಆಮದು ಮಾಡಿಕೊಳ್ಳಿ**. ಹಿಂದಿನಂತೆಯೇ ಅದೇ ಲೈಬ್ರರಿಯನ್ನು ಬಳಸುತ್ತೀರಿ, ಆದರೆ ಬೇರೆ ರಚನೆಗಳನ್ನು ಬಳಸುತ್ತೀರಿ.
- **ಕ್ಲೈಂಟ್ ಅನ್ನು ಇನ್‌ಸ್ಟಾಂಟಿಯೇಟ್ ಮಾಡಿ**. ಇದರಲ್ಲಿ ಕ್ಲೈಂಟ್ ಇನ್‌ಸ್ಟನ್ಸ್ ರಚಿಸಿ, ಆಯ್ದ ಟ್ರಾನ್ಸ್‌ಪೋರ್ಟ್ ವಿಧಾನಕ್ಕೆ ಸಂಪರ್ಕಿಸುವುದು ಸೇರಿರುತ್ತದೆ.
- **ಯಾವ ಸಂಪನ್ಮೂಲಗಳನ್ನು ಪಟ್ಟಿ ಮಾಡಬೇಕೆಂದು ನಿರ್ಧರಿಸಿ**. ನಿಮ್ಮ MCP ಸರ್ವರ್‌ನಲ್ಲಿ ಸಂಪನ್ಮೂಲಗಳು, ಪರಿಕರಗಳು ಮತ್ತು ಪ್ರಾಂಪ್ಟ್‌ಗಳಿವೆ; ಇವುಗಳಲ್ಲಿ ಯಾವುದನ್ನು ಪಟ್ಟಿ ಮಾಡಬೇಕೆಂದು ನೀವು ನಿರ್ಧರಿಸಬೇಕು.
- **ಕ್ಲೈಂಟ್ ಅನ್ನು ಹೋಸ್ಟ್ ಅಪ್ಲಿಕೇಶನ್‌ಗೆ ಸಂಯೋಜಿಸಿ**. ಸರ್ವರ್‌ನ ಸಾಮರ್ಥ್ಯಗಳನ್ನು ತಿಳಿದ ನಂತರ, ಬಳಕೆದಾರರು ಪ್ರಾಂಪ್ಟ್ ಅಥವಾ ಇತರ ಆಜ್ಞೆಯನ್ನು ನಮೂದಿಸಿದಾಗ ಅದಕ್ಕೆ ಹೊಂದುವ ಸರ್ವರ್ ವೈಶಿಷ್ಟ್ಯವನ್ನು ಕರೆಯುವಂತೆ ಇದನ್ನು ನಿಮ್ಮ ಹೋಸ್ಟ್ ಅಪ್ಲಿಕೇಶನ್‌ಗೆ ಸಂಯೋಜಿಸಬೇಕು.

ನಾವು ಏನು ಮಾಡಲಿದ್ದೇವೆ ಎಂಬುದರ ಬಗ್ಗೆ ಈಗ ಮೇಲ್ಮಟ್ಟದ ತಿಳುವಳಿಕೆ ಹೊಂದಿರುವುದರಿಂದ, ಮುಂದಿನ ಉದಾಹರಣೆಯನ್ನು ನೋಡೋಣ.

### ಯಾವ ವಿನಂತಿ ಮೊದಲು ಬರುತ್ತದೆ?

ನಲ್ಲಿ `2026-07-28` ಇಲ್ಲ `initialize` ಹ್ಯಾಂಡ್‌ಶೇಕ್ ಅಥವಾ ಕಡ್ಡಾಯವಾದ ಮೊದಲ ಕರೆಯ ಅಗತ್ಯವಿಲ್ಲ.
ಪ್ರತಿ ವಿನಂತಿಯೂ ತನ್ನ ಪ್ರೋಟೋಕಾಲ್ ಆವೃತ್ತಿ ಮತ್ತು ಕ್ಲೈಂಟ್ ಸಾಮರ್ಥ್ಯಗಳನ್ನು `_meta`,
ಒಳಗೊಂಡಿರುತ್ತದೆ; ಆದ್ದರಿಂದ ಇವೆರಡೂ ಮಾನ್ಯವಾದ ಮೊದಲ ವಿನಂತಿಗಳಾಗಿವೆ:

| ಮೊದಲ ವಿನಂತಿ | ಕ್ಲೈಂಟ್ ಇದನ್ನು ಆಯ್ಕೆ ಮಾಡಿದಾಗ | ಸರ್ವರ್ ಹಿಂತಿರುಗಿಸುವುದು |
| --- | --- | --- |
| `server/discover` | ಬೇರೆ ಏನನ್ನಾದರೂ ಮಾಡುವ ಮೊದಲು ಬೆಂಬಲಿತ ಆವೃತ್ತಿಗಳು ಮತ್ತು ಸರ್ವರ್ ಸಾಮರ್ಥ್ಯಗಳನ್ನು ತಿಳಿದುಕೊಳ್ಳಲು ಅದು ಬಯಸುತ್ತದೆ. | `supportedVersions`, ಸಾಮರ್ಥ್ಯಗಳು ಮತ್ತು ಸರ್ವರ್ ಮಾಹಿತಿ. |
| `tools/list` (ಅಥವಾ ಬೇರೆ ಯಾವುದೇ ಸಾಮಾನ್ಯ ವಿನಂತಿ) | ಅದು ತಾನು ಬಯಸುವ ಆವೃತ್ತಿಯನ್ನು ಈಗಾಗಲೇ ತಿಳಿದಿದೆ. | ಸಾಮಾನ್ಯ ಫಲಿತಾಂಶ, ಅಥವಾ `-32022` ಆವೃತ್ತಿ ತಪ್ಪಾಗಿದ್ದರೆ ಬೆಂಬಲಿತ ಆವೃತ್ತಿಗಳೊಂದಿಗೆ. |

ಸರ್ವರ್‌ಗಳು ಇದನ್ನು ಕಡ್ಡಾಯವಾಗಿ ಅಳವಡಿಸಬೇಕು `server/discover`; ಕ್ಲೈಂಟ್‌ಗಳು ಇದನ್ನು ಕರೆಯಬಹುದು. ಕೆಳಗಿನ ಹಲವಾರು
ಉದಾಹರಣೆಗಳು ಮೊದಲು ಕಂಡುಹಿಡಿಯುತ್ತವೆ; ಅದು ಆ ಕ್ಲೈಂಟ್‌ಗಳು ಆಯ್ಕೆ ಮಾಡಿದ ವಿಧಾನವೇ ಹೊರತು,
ಪ್ರೋಟೋಕಾಲ್ ನಿಯಮವಲ್ಲ. ನೈಜ ಸರ್ವರ್ ಎದುರು `first-request-without-discovery` ಹಂತವು
[3.17 ವೈರ್ ಟ್ರಾನ್ಸ್‌ಕ್ರಿಪ್ಟ್‌ನಲ್ಲಿ](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) ಇದನ್ನು
ಇನ್ನೊಂದು ಕ್ರಮವೂ ಕಾರ್ಯನಿರ್ವಹಿಸುತ್ತದೆ ಎಂದು ಸಾಬೀತುಪಡಿಸುತ್ತದೆ.

ಸ್ಥಳೀಯ ಕೋಡ್ ಮತ್ತು ಪ್ರಕ್ರಿಯೆ ಅನುಮತಿಗಳೊಂದಿಗೆ ಐಚ್ಛಿಕ ಅಭ್ಯಾಸ ಮಾಡಲು,
[Python stdio ಕೋಡ್-ಲುಕ್‌ಅಪ್ ಅಭ್ಯಾಸವನ್ನು](./solution/python/code-lookup/README.md).
ಪ್ರಯತ್ನಿಸಿ. ಇದು ತಾತ್ಕಾಲಿಕ ರೆಪೊಸಿಟರಿಯನ್ನು ಬಳಸುತ್ತದೆ ಮತ್ತು ಮಾದರಿ ಅಥವಾ ಕ್ಲೌಡ್ ಖಾತೆಯ ಅಗತ್ಯವಿಲ್ಲ.

### ಉದಾಹರಣೆ ಕ್ಲೈಂಟ್

ಈ ಉದಾಹರಣೆ ಕ್ಲೈಂಟ್ ಅನ್ನು ನೋಡೋಣ:

### TypeScript

ಈ ಸಂಪೂರ್ಣ ಕ್ಲೈಂಟ್ ಇದರಿಂದ ರನ್ ಆಗುತ್ತದೆ `solution/typescript` ನಂತರ `npm ci` ಮತ್ತು `npm run build`:

```typescript
import { Client } from "@modelcontextprotocol/client";
import { StdioClientTransport } from "@modelcontextprotocol/client/stdio";

const transport = new StdioClientTransport({
  command: "node",
  args: ["./build/index.js"]
});

const client = new Client(
  {
    name: "example-client",
    version: "1.0.0"
  },
  { versionNegotiation: { mode: { pin: "2026-07-28" } } }
);

await client.connect(transport);

// List prompts
const prompts = await client.listPrompts();

// Get a prompt
const prompt = await client.getPrompt({
  name: "review-code",
  arguments: {
    code: "console.log(\"hello\");"
  }
});

console.log("Prompt: ", prompt.messages[0].content);

// List resources
const resources = await client.listResources();
for(let resource in resources.resources) {
  console.log("Resource: ", resource);
}

// List resource templates
const templates = await client.listResourceTemplates();
for(let template of templates.resourceTemplates) {
  console.log("Resource template: ", template.name);
}

// Read a resource
const resource = await client.readResource({
  uri: "greeting://hello"
});
const content = resource.contents[0];
console.log("Resource: ", "text" in content ? content.text : content.blob);

// Call a tool
const result = await client.callTool({
  name: "add",
  arguments: {
    a: 1,
    b: 8
  }
});

console.log("Tool result: ", result);

await client.close();
```

ಚೆಕ್-ಇನ್ ಮಾಡಲಾದ ಕ್ಲೈಂಟ್‌ನ `for...in` ಲೂಪ್ ಸಂಪನ್ಮೂಲಗಳ ಹೆಸರುಗಳ ಬದಲಿಗೆ ಅವುಗಳ ಸೂಚ್ಯಂಕಗಳನ್ನು ಮುದ್ರಿಸುತ್ತದೆ.
ಸರ್ವರ್ ಯಾವುದೇ ನಿರ್ದಿಷ್ಟ ಸಂಪನ್ಮೂಲಗಳನ್ನು ಪಟ್ಟಿ ಮಾಡದಿದ್ದರೆ ಅದು ಸಂಪನ್ಮೂಲ ಸೂಚ್ಯಂಕಗಳನ್ನು ಮುದ್ರಿಸುವುದಿಲ್ಲ;
ಟೆಂಪ್ಲೇಟ್‌ಗಳನ್ನು ಪ್ರತ್ಯೇಕವಾಗಿ ಪಟ್ಟಿ ಮಾಡಲಾಗುತ್ತದೆ.

## ಅಭ್ಯಾಸ: ಕ್ಲೈಂಟ್ ಬರೆಯುವುದು

ಮೇಲೆ ಹೇಳಿದಂತೆ, ಕೋಡ್ ಅನ್ನು ವಿವರಿಸಲು ಸ್ವಲ್ಪ ಸಮಯ ತೆಗೆದುಕೊಳ್ಳೋಣ; ಇಷ್ಟವಿದ್ದರೆ ನಮ್ಮೊಂದಿಗೆ ಕೋಡ್ ಬರೆಯಬಹುದು.
ಒಂದು ಭಾಷೆಯನ್ನು ಆರಿಸಿ. ಕೆಳಗಿನ ಕೋಡ್ ತುಣುಕುಗಳು ಒಂದರ ಮೇಲೊಂದು ಆಧಾರಿತವಾಗಿವೆ; Python ಬಳಸುವಾಗ,
ಪಟ್ಟಿ ಮತ್ತು ಕರೆ ಮಾಡುವ ಕೋಡ್ ತುಣುಕುಗಳನ್ನು ಸಂಪರ್ಕಿತ `async with`
ಬ್ಲಾಕ್‌ನಿಂದ ನಿರ್ಗಮಿಸುವ ಮೊದಲು ಅದರೊಳಗೆ ಇರಿಸಿ. ಲಿಂಕ್ ಮಾಡಲಾದ ಪರಿಹಾರಗಳಲ್ಲಿ ಸಂಪೂರ್ಣ ಫೈಲ್‌ಗಳಿವೆ.

### -1- ಲೈಬ್ರರಿಗಳನ್ನು ಆಮದು ಮಾಡಿಕೊಳ್ಳಿ

ಕ್ಲೈಂಟ್ ಮತ್ತು ಟ್ರಾನ್ಸ್‌ಪೋರ್ಟ್ ಲೈಬ್ರರಿಗಳನ್ನು ಆಮದು ಮಾಡಿಕೊಳ್ಳಿ. **stdio**, ಬಳಸುವಾಗ ಕ್ಲೈಂಟ್
ಸ್ಥಳೀಯ ಸರ್ವರ್ ಅನ್ನು ಪ್ರಾರಂಭಿಸಿ, ಅದರ ಪ್ರಮಾಣಿತ ಇನ್‌ಪುಟ್ ಮತ್ತು ಔಟ್‌ಪುಟ್ ಮೂಲಕ ಸಂದೇಶಗಳನ್ನು ವಿನಿಮಯ ಮಾಡುತ್ತದೆ.
ಪ್ರತ್ಯೇಕವಾಗಿ ಹೋಸ್ಟ್ ಮಾಡಲಾದ ಸರ್ವರ್‌ಗಾಗಿ,
[Streamable HTTP](../06-http-streaming/README.md)ನೋಡಿ. ಹಳೆಯ HTTP+SSE
ಟ್ರಾನ್ಸ್‌ಪೋರ್ಟ್ ಬಳಕೆಯಲ್ಲಿಲ್ಲವೆಂದು ಘೋಷಿಸಲಾಗಿದೆ; ಹೊಸ ಅಳವಡಿಕೆಗಳಲ್ಲಿ ಅದನ್ನು ಬಳಸಬೇಡಿ.

#### TypeScript

```typescript
import { Client } from "@modelcontextprotocol/client";
import { StdioClientTransport } from "@modelcontextprotocol/client/stdio";
```

#### Python

```python
from mcp import Client, StdioServerParameters
```

#### .NET

```csharp
using Microsoft.Extensions.Configuration;
using Microsoft.Extensions.Hosting;
using ModelContextProtocol.Client;
using ModelContextProtocol.Protocol;
```

#### Java

Java ಗಾಗಿ, ಹಿಂದಿನ ಅಭ್ಯಾಸದ MCP ಸರ್ವರ್‌ಗೆ ಸಂಪರ್ಕಿಸುವ ಕ್ಲೈಂಟ್ ಅನ್ನು ನೀವು ರಚಿಸುತ್ತೀರಿ. ಅದೇ Java Spring Boot ಪ್ರಾಜೆಕ್ಟ್ ರಚನೆಯನ್ನು ಬಳಸಿ [MCP ಸರ್ವರ್‌ನೊಂದಿಗೆ ಪ್ರಾರಂಭಿಸುವುದು](../../../../03-GettingStarted/01-first-server/solution/java)ನಿಂದ, `SDKClient` ನಲ್ಲಿ `src/main/java/com/microsoft/mcp/sample/client/` ಹೊಸ Java ಕ್ಲಾಸ್ ರಚಿಸಿ ಮತ್ತು ಕೆಳಗಿನ ಆಮದುಗಳನ್ನು ಸೇರಿಸಿ:

```java
import java.util.Map;
import io.modelcontextprotocol.modern.client.McpClient;
import io.modelcontextprotocol.modern.client.transport.HttpClientMcpTransport;
import io.modelcontextprotocol.modern.client.transport.McpClientTransport;
import io.modelcontextprotocol.modern.McpSchema.CallToolResult;
import io.modelcontextprotocol.modern.McpSchema.ListToolsResult;
```

#### Rust

ನಿಮ್ಮ `Cargo.toml` ಫೈಲ್‌ಗೆ ಈ ಅವಲಂಬನೆಗಳನ್ನು ಸೇರಿಸಬೇಕು.

```toml
[package]
name = "calculator-client"
version = "0.1.0"
edition = "2024"

[dependencies]
rmcp = { version = "3.12.1", features = ["client", "transport-child-process"] }
serde_json = "1.0.141"
tokio = { version = "1.46.1", features = ["rt-multi-thread"] }
```

ಅಲ್ಲಿಂದ, ನಿಮ್ಮ ಕ್ಲೈಂಟ್ ಕೋಡ್‌ನಲ್ಲಿ ಅಗತ್ಯವಾದ ಲೈಬ್ರರಿಗಳನ್ನು ಆಮದು ಮಾಡಿಕೊಳ್ಳಬಹುದು.

```rust
use rmcp::{
    RmcpError,
    model::{CallToolRequestParams, ClientConfig, ProtocolVersion},
    service::{ClientLifecycleMode, ClientServiceExt},
    transport::{ConfigureCommandExt, TokioChildProcess},
};
use tokio::process::Command;
```

ಈಗ ಇನ್‌ಸ್ಟಾಂಟಿಯೇಶನ್‌ಗೆ ಮುಂದುವರಿಯೋಣ.

### -2- ಕ್ಲೈಂಟ್ ಮತ್ತು ಟ್ರಾನ್ಸ್‌ಪೋರ್ಟ್ ಇನ್‌ಸ್ಟಾಂಟಿಯೇಟ್ ಮಾಡುವುದು

ಟ್ರಾನ್ಸ್‌ಪೋರ್ಟ್‌ನ ಒಂದು ಇನ್‌ಸ್ಟನ್ಸ್ ಮತ್ತು ನಮ್ಮ ಕ್ಲೈಂಟ್‌ನ ಒಂದು ಇನ್‌ಸ್ಟನ್ಸ್ ರಚಿಸಬೇಕು:

#### TypeScript

ರಿವಿಷನ್ ಅನ್ನು ಸ್ಪಷ್ಟವಾಗಿ ನಿಗದಿಪಡಿಸಿ. `connect()` ಇದು `server/discover`ನಿರ್ವಹಿಸುತ್ತದೆ; ಈ ಆವೃತ್ತಿಯನ್ನು ಒದಗಿಸದ ಸರ್ವರ್ ಮೌನವಾಗಿ ಹಳೆಯ ಆವೃತ್ತಿಗೆ ಇಳಿಯುವ ಬದಲು ವಿಫಲವಾಗುತ್ತದೆ.

```typescript
const transport = new StdioClientTransport({
  command: "node",
  args: ["./build/index.js"]
});

const client = new Client(
  {
    name: "example-client",
    version: "1.0.0"
  },
  { versionNegotiation: { mode: { pin: "2026-07-28" } } }
);

await client.connect(transport);
```

#### Python

```python
from mcp.types import DiscoverResult
import asyncio
from pathlib import Path
import sys
from mcp import Client, StdioServerParameters

async def main() -> None:
    parameters = StdioServerParameters(
        command=sys.executable, args=[str(Path(__file__).with_name("server.py"))],
    )
    async with Client(parameters, mode="2026-07-28") as client:
        discovery = DiscoverResult.model_validate(await client.session.send_discover("2026-07-28"))
        client.session.adopt(discovery)
        print(discovery.supported_versions)

if __name__ == "__main__":
    asyncio.run(main())
```

ಈ ಉದಾಹರಣೆಯಲ್ಲಿ, `StdioServerParameters` ಸರ್ವರ್ ಪ್ರಕ್ರಿಯೆಯನ್ನು ಗುರುತಿಸುತ್ತದೆ.
`main` ಕ್ಲೈಂಟ್ ಅನ್ನು ಸಂಪರ್ಕಿಸಿ, ಅನ್ವೇಷಣಾ ವಿನಂತಿಯನ್ನು ಕಳುಹಿಸಿ, ಪ್ರತಿಕ್ರಿಯೆಯನ್ನು ಮೌಲ್ಯೀಕರಿಸುತ್ತದೆ,
ಮತ್ತು ಸರ್ವರ್ ಪ್ರಕಟಿಸಿದ ಸಾಮರ್ಥ್ಯಗಳನ್ನು ಸ್ವೀಕರಿಸುತ್ತದೆ. ಎಂಟ್ರಿ ಪಾಯಿಂಟ್ `main`
ಇದರೊಂದಿಗೆ `asyncio.run`.

#### .NET

```csharp
using Microsoft.Extensions.Configuration;
using Microsoft.Extensions.Hosting;
using ModelContextProtocol.Client;
using ModelContextProtocol.Protocol;

var builder = Host.CreateApplicationBuilder(args);

builder.Configuration
    .AddEnvironmentVariables()
    .AddUserSecrets<Program>();

var clientTransport = new StdioClientTransport(new()
{
    Name = "Demo Server",
    Command = Environment.GetEnvironmentVariable("DOTNET_HOST_PATH") ?? "dotnet",
    Arguments = [Path.GetFullPath(Path.Combine(AppContext.BaseDirectory,
        "../../../../server/bin/Debug/net10.0/server.dll"))],
    InheritEnvironmentVariables = false,
    EnvironmentVariables = new Dictionary<string, string?>
    {
        ["DOTNET_ROOT"] = Environment.GetEnvironmentVariable("DOTNET_ROOT")
    },
});

await using var mcpClient = await McpClient.CreateAsync(clientTransport,
    new McpClientOptions { ProtocolVersion = "2026-07-28" });
```

ಹಿಂದಿನ ಕೋಡ್‌ನಲ್ಲಿ ನಾವು ಹೀಗೆ ಮಾಡಿದ್ದೇವೆ:

- ಅಗತ್ಯವಿರುವ ಲೈಬ್ರರಿಗಳನ್ನು ಆಮದು ಮಾಡಿಕೊಂಡಿದ್ದೇವೆ.
- stdio ಟ್ರಾನ್ಸ್‌ಪೋರ್ಟ್ ರಚಿಸಿ, ಕ್ಲೈಂಟ್ ಅನ್ನು ರಚಿಸಿದ್ದೇವೆ `mcpClient`. MCP Server‌ನ ವೈಶಿಷ್ಟ್ಯಗಳನ್ನು ಪಟ್ಟಿ ಮಾಡಲು ಮತ್ತು ಕರೆಯಲು ನಾವು ಇದನ್ನು ಬಳಸುತ್ತೇವೆ.

ಆರ್ಗ್ಯುಮೆಂಟ್ ಕಂಪೈಲ್ ಮಾಡಿದ ಸರ್ವರ್ DLL ಅನ್ನು ಸೂಚಿಸುತ್ತದೆ. ಈ ಕ್ಲೈಂಟ್ ಚಲಾಯಿಸುವ ಮೊದಲು ಸಹೋದರ
[ಸರ್ವರ್ ಪ್ರಾಜೆಕ್ಟ್ ಅನ್ನು](./solution/server/README.md) ಬಿಲ್ಡ್ ಮಾಡಿ.

#### Java

```java
public class SDKClient {
    
    public static void main(String[] args) {
        var transport = HttpClientMcpTransport.builder("http://127.0.0.1:8080/mcp").build();
        new SDKClient(transport).run();
    }
    
    private final McpClientTransport transport;

    public SDKClient(McpClientTransport transport) {
        this.transport = transport;
    }

    public void run() {
        var client = McpClient.sync(this.transport).build();
        System.out.println("Server = " + client.discover());
        
        // Your client logic goes here
    }
}
```

ಹಿಂದಿನ ಕೋಡ್‌ನಲ್ಲಿ ನಾವು ಹೀಗೆ ಮಾಡಿದ್ದೇವೆ:

- ಗೆ ಸೂಚಿಸುವ Streamable HTTP ಟ್ರಾನ್ಸ್‌ಪೋರ್ಟ್ ಅನ್ನು ಸೆಟಪ್ ಮಾಡುವ ಮುಖ್ಯ ವಿಧಾನವನ್ನು ರಚಿಸಿದ್ದೇವೆ `http://localhost:8080`; ಇದು ಸರ್ವರ್‌ನ ಡೀಫಾಲ್ಟ್ MCP ಎಂಡ್‌ಪಾಯಿಂಟ್‌ನೊಂದಿಗೆ ಸಂವಹನ ನಡೆಸುತ್ತದೆ, `/mcp`.
- ಕನ್‌ಸ್ಟ್ರಕ್ಟರ್ ಪ್ಯಾರಾಮೀಟರ್ ಆಗಿ ಟ್ರಾನ್ಸ್‌ಪೋರ್ಟ್ ಸ್ವೀಕರಿಸುವ ಕ್ಲೈಂಟ್ ಕ್ಲಾಸ್ ಅನ್ನು ರಚಿಸಿದ್ದೇವೆ.
- ಅಧಿಕೃತ SDK ಯ `io.modelcontextprotocol.modern` ಪ್ಯಾಕೇಜ್‌ನಿಂದ ಸಿಂಕ್ರೋನಸ್ ಕ್ಲೈಂಟ್ ರಚಿಸಿ, ಅನ್ವೇಷಣೆ ಮಾಡಿ `2026-07-28`.
- ಬಳಸಿ `HttpClientMcpTransport` ಪ್ರತಿ ವಿನಂತಿಗೂ Streamable HTTP ಬಳಸಲು; ಲೆಗಸಿ ಇನಿಷಿಯಲೈಸೇಶನ್ ಅಥವಾ ಪ್ರೋಟೋಕಾಲ್ ಸೆಷನ್‌ಗಳ ಅಗತ್ಯವಿಲ್ಲ.

#### Rust

ಚೆಕ್-ಇನ್ ಮಾಡಲಾದ Rust ಕ್ಲೈಂಟ್ ಸರ್ವರ್ ಅನ್ನು ಇದರಿಂದ ಪ್ರಾರಂಭಿಸುತ್ತದೆ `03-GettingStarted/01-first-server/solution/rust`. ಇದು ಅನ್ವೇಷಣೆಗಾಗಿ `2026-07-28` ಅನ್ನು ತನ್ನ ಏಕೈಕ ಆದ್ಯತೆಯ ಆವೃತ್ತಿಯಾಗಿ ಬಳಸುತ್ತದೆ.

```rust
async fn main() -> Result<(), Box<dyn std::error::Error>> {
    let server_dir = std::path::Path::new(env!("CARGO_MANIFEST_DIR"))
        .join("../../../01-first-server/solution/rust");

    let client = ClientConfig::default()
        .with_protocol_version(ProtocolVersion::V_2026_07_28)
        .serve_with_lifecycle(
            TokioChildProcess::new(Command::new("cargo").configure(|cmd| {
                cmd.args(["run", "--quiet", "--locked"])
                    .current_dir(server_dir);
            }))
            .map_err(RmcpError::transport_creation::<TokioChildProcess>)?,
            ClientLifecycleMode::Discover {
                preferred_versions: vec![ProtocolVersion::V_2026_07_28],
            },
        )
        .await?;

    // Discovery has completed; later requests carry their own protocol context.

    // TODO: List tools

    // TODO: Call add tool with arguments = {"a": 3, "b": 2}

    client.cancel().await?;
    Ok(())
}
```

### -3- ಸರ್ವರ್ ವೈಶಿಷ್ಟ್ಯಗಳನ್ನು ಪಟ್ಟಿ ಮಾಡುವುದು

ಪ್ರೋಗ್ರಾಂ ರನ್ ಮಾಡಿದಾಗ ಸಂಪರ್ಕಿಸಬಹುದಾದ ಕ್ಲೈಂಟ್ ಈಗ ನಮ್ಮಲ್ಲಿದೆ. ಆದರೆ ಅದು ನಿಜವಾಗಿ ತನ್ನ ವೈಶಿಷ್ಟ್ಯಗಳನ್ನು ಪಟ್ಟಿ ಮಾಡುವುದಿಲ್ಲ; ಈಗ ಅದನ್ನು ಮಾಡೋಣ:

#### TypeScript

ಸರ್ವರ್ ಪ್ರಕಟಿಸಿರುವ ವೈಶಿಷ್ಟ್ಯಗಳನ್ನು ಪರಿಶೀಲಿಸಿ:

```typescript
const tools = await client.listTools();
const resources = await client.listResources();
const templates = await client.listResourceTemplates();
const prompts = await client.listPrompts();
```

#### Python

```python
# Inside the connected Client block:
resources = await client.list_resources()
print([str(resource.uri) for resource in resources.resources])
tools = await client.list_tools()
print([tool.name for tool in tools.tools])
templates = await client.list_resource_templates()
print([template.uri_template for template in templates.resource_templates])
```

ಇಲ್ಲಿ ಲಭ್ಯವಿರುವ ಸಂಪನ್ಮೂಲಗಳನ್ನು ಪಟ್ಟಿ ಮಾಡುತ್ತೇವೆ, `list_resources()` ಮತ್ತು ಪರಿಕರಗಳನ್ನು, `list_tools` ಅವುಗಳನ್ನು ಮುದ್ರಿಸುತ್ತೇವೆ.

#### .NET

```csharp
Console.WriteLine("Listing tools");
var tools = await mcpClient.ListToolsAsync();
foreach (var tool in tools)
{
    Console.WriteLine($"Connected to server with tools: {tool.Name}");
}
```

ಸರ್ವರ್‌ನಲ್ಲಿರುವ ಪರಿಕರಗಳನ್ನು ನಾವು ಹೇಗೆ ಪಟ್ಟಿ ಮಾಡಬಹುದು ಎಂಬುದಕ್ಕೆ ಮೇಲಿನದು ಒಂದು ಉದಾಹರಣೆ. ನಂತರ ಪ್ರತಿ ಪರಿಕರದ ಹೆಸರನ್ನು ಮುದ್ರಿಸುತ್ತೇವೆ.

#### Java

```java
// List and demonstrate tools
ListToolsResult toolsList = client.tools().list();
System.out.println("Available Tools = " + toolsList);
```

ಹಿಂದಿನ ಕೋಡ್‌ನಲ್ಲಿ ನಾವು ಹೀಗೆ ಮಾಡಿದ್ದೇವೆ:

- ಸರ್ವರ್‌ನ ಪರಿಕರಗಳನ್ನು ಪಡೆಯಲು `client.tools().list()` ಅನ್ನು ಕರೆದಿದ್ದೇವೆ.
- ನಾವು `ListToolsResult` ಅನ್ನು ಸ್ವೀಕರಿಸಿದ್ದೇವೆ; ಇದರಲ್ಲಿ ಹೆಸರುಗಳು, ವಿವರಣೆಗಳು ಮತ್ತು ಇನ್‌ಪುಟ್ ಸ್ಕೀಮಾಗಳು ಸೇರಿದಂತೆ ಎಲ್ಲಾ ಪರಿಕರಗಳ ಮಾಹಿತಿ ಇರುತ್ತದೆ.

ಪ್ರೋಟೋಕಾಲ್ ಇನ್ನು ಮುಂದೆ `ping`ಅನ್ನು ವ್ಯಾಖ್ಯಾನಿಸುವುದಿಲ್ಲ. ಆವೃತ್ತಿ ಬೆಂಬಲ ಅಥವಾ ಸಾಮರ್ಥ್ಯಗಳನ್ನು ಪರಿಶೀಲಿಸಬೇಕಾದಾಗ, `server/discover`.

ಚೆನ್ನಾಗಿದೆ, ಈಗ ನಾವು ಎಲ್ಲಾ ವೈಶಿಷ್ಟ್ಯಗಳನ್ನು ಪಡೆದುಕೊಂಡಿದ್ದೇವೆ. ಹಾಗಾದರೆ ಅವುಗಳನ್ನು ಯಾವಾಗ ಬಳಸುತ್ತೇವೆ? ಈ ಕ್ಲೈಂಟ್ ಸರಳವಾಗಿದೆ; ಅಂದರೆ ನಮಗೆ ಬೇಕಾದಾಗ ವೈಶಿಷ್ಟ್ಯಗಳನ್ನು ಸ್ಪಷ್ಟವಾಗಿ ಕರೆಯಬೇಕು. ಮುಂದಿನ ಅಧ್ಯಾಯದಲ್ಲಿ, ತನ್ನದೇ ದೊಡ್ಡ ಭಾಷಾ ಮಾದರಿ (LLM) ಬಳಸುವ ಹೆಚ್ಚು ಸುಧಾರಿತ ಕ್ಲೈಂಟ್ ಅನ್ನು ರಚಿಸುತ್ತೇವೆ. ಆದರೆ ಸದ್ಯಕ್ಕೆ, ಸರ್ವರ್‌ನಲ್ಲಿರುವ ವೈಶಿಷ್ಟ್ಯಗಳನ್ನು ಹೇಗೆ ಕರೆಯಬಹುದು ಎಂದು ನೋಡೋಣ:

#### Rust

ಕಾರ್ಯದಲ್ಲಿ `main` ಕ್ಲೈಂಟ್ ಅನ್ನು ಸಂಪರ್ಕಿಸಿದ ನಂತರ, ಸರ್ವರ್ ಮಾಹಿತಿಯನ್ನು ಓದಿ ಅದರ ಕೆಲವು ವೈಶಿಷ್ಟ್ಯಗಳನ್ನು ಪಟ್ಟಿ ಮಾಡಿ. ಯಾವುದೇ `initialize` ಹ್ಯಾಂಡ್‌ಶೇಕ್ ಇಲ್ಲ; ಪ್ರತಿ ವಿನಂತಿಯೂ ತನ್ನದೇ ಪ್ರೋಟೋಕಾಲ್ ಮೆಟಾಡೇಟಾವನ್ನು ಹೊಂದಿರುತ್ತದೆ.

```rust
let server_info = client.peer_info();
println!("Server info: {:?}", server_info);

// List tools
let tools = client.list_tools(Default::default()).await?;
println!("Available tools: {:?}", tools);
```

### -4- ವೈಶಿಷ್ಟ್ಯಗಳನ್ನು ಕರೆಯುವುದು

ವೈಶಿಷ್ಟ್ಯಗಳನ್ನು ಕರೆಯಲು, ಸರಿಯಾದ ಆರ್ಗ್ಯುಮೆಂಟ್‌ಗಳನ್ನು ಮತ್ತು ಕೆಲವು ಸಂದರ್ಭಗಳಲ್ಲಿ ನಾವು ಕರೆಯಲು ಪ್ರಯತ್ನಿಸುತ್ತಿರುವ ವೈಶಿಷ್ಟ್ಯದ ಹೆಸರನ್ನು ಸೂಚಿಸಿರುವುದನ್ನು ಖಚಿತಪಡಿಸಿಕೊಳ್ಳಬೇಕು.

#### TypeScript

ಶುಭಾಶಯವನ್ನು ಓದಿ, ವಿಮರ್ಶೆಯ ಪ್ರಾಂಪ್ಟ್ ಪಡೆಯಿರಿ ಮತ್ತು ಸಂಕಲನವನ್ನು ಕರೆ ಮಾಡಿ:

```typescript
const resource = await client.readResource({ uri: "greeting://Ada" });
const prompt = await client.getPrompt({ name: "review-code", arguments: { code: "const x = 1;" } });
const result = await client.callTool({ name: "add", arguments: { a: 1, b: 8 } });
console.log(resource.contents, prompt.messages, result.content);
await client.close();
```

#### Python

```python
from mcp.types import TextResourceContents

resource = await client.read_resource("greeting://World")
for content in resource.contents:
    if isinstance(content, TextResourceContents):
        print(content.text)
result = await client.call_tool("add", {"a": 1, "b": 7})
if result.is_error:
    raise RuntimeError(str(result.content))
print(result.structured_content)
```

ಹಿಂದಿನ ಕೋಡ್‌ನಲ್ಲಿ ನಾವು ಹೀಗೆ ಮಾಡಿದ್ದೇವೆ:

- ಎಂಬ ಸಂಪನ್ಮೂಲವನ್ನು ಕರೆದಿದ್ದೇವೆ `greeting` ಬಳಸಿ `read_resource`.
- ಎಂಬ ಪರಿಕರವನ್ನು ಕರೆ ಮಾಡಿದ್ದೇವೆ `add` ಬಳಸಿ `call_tool`.

#### .NET

1. ಪರಿಕರವನ್ನು ಕರೆ ಮಾಡಲು ಸ್ವಲ್ಪ ಕೋಡ್ ಸೇರಿಸೋಣ:

  ```csharp
  var result = await mcpClient.CallToolAsync(
      "add",
      new Dictionary<string, object?>() { ["a"] = 1, ["b"] = 3  },
      cancellationToken:CancellationToken.None);
  ```

1. ಫಲಿತಾಂಶವನ್ನು ಮುದ್ರಿಸಲು, ಅದನ್ನು ನಿರ್ವಹಿಸುವ ಕೋಡ್ ಇಲ್ಲಿದೆ:

  ```csharp
  Console.WriteLine("Result: " + ((TextContentBlock)result.Content[0]).Text);
  // Result: Sum 4
  ```

#### Java

```java
// Call various calculator tools
CallToolResult resultAdd = client.tool("add").arguments(Map.of("a", 5.0, "b", 3.0)).call();
System.out.println("Add Result = " + resultAdd);

CallToolResult resultSubtract = client.tool("subtract").arguments(Map.of("a", 10.0, "b", 4.0)).call();
System.out.println("Subtract Result = " + resultSubtract);

CallToolResult resultMultiply = client.tool("multiply").arguments(Map.of("a", 6.0, "b", 7.0)).call();
System.out.println("Multiply Result = " + resultMultiply);

CallToolResult resultDivide = client.tool("divide").arguments(Map.of("a", 20.0, "b", 4.0)).call();
System.out.println("Divide Result = " + resultDivide);

CallToolResult resultHelp = client.tool("help").arguments(Map.of()).call();
System.out.println("Help = " + resultHelp);
```

ಹಿಂದಿನ ಕೋಡ್‌ನಲ್ಲಿ ನಾವು ಹೀಗೆ ಮಾಡಿದ್ದೇವೆ:

- ಆಧುನಿಕ SDK ಯ `client.tool(...).arguments(...).call()` ಬಿಲ್ಡರ್ ಬಳಸಿ ಕ್ಯಾಲ್ಕುಲೇಟರ್ ಪರಿಕರಗಳನ್ನು ಕರೆದಿದ್ದೇವೆ.
- ಪ್ರತಿ ಪರಿಕರ ಕರೆಯೂ ಪರಿಕರದ ಹೆಸರನ್ನು ಮತ್ತು `Map` ಅದಕ್ಕೆ ಅಗತ್ಯವಿರುವ ಆರ್ಗ್ಯುಮೆಂಟ್‌ಗಳ
- ವಿಶಿಷ್ಟ ಪ್ಯಾರಾಮೀಟರ್ ಹೆಸರುಗಳನ್ನು ಸರ್ವರ್‌ನ ಪರಿಕರಗಳು ನಿರೀಕ್ಷಿಸುತ್ತವೆ (ಉದಾಹರಣೆಗೆ ಗಣಿತದ ಕಾರ್ಯಾಚರಣೆಗಳಿಗೆ "a", "b").
- ಫಲಿತಾಂಶಗಳನ್ನು `CallToolResult` ಸರ್ವರ್‌ನ ಪ್ರತಿಕ್ರಿಯೆಯನ್ನು ಒಳಗೊಂಡಿರುವ ಆಬ್ಜೆಕ್ಟ್‌ಗಳಾಗಿ ಹಿಂತಿರುಗಿಸಲಾಗುತ್ತದೆ.

#### Rust

```rust
// Call add tool with arguments = {"a": 3, "b": 2}
let a = 3;
let b = 2;
let tool_result = client
    .call_tool(
        CallToolRequestParams::new("add").with_arguments(
            serde_json::json!({ "a": a, "b": b })
                .as_object()
                .cloned()
                .unwrap_or_default(),
        ),
    )
    .await?;
println!("Result of {:?} + {:?}: {:?}", a, b, tool_result);
```

### -5- ಕ್ಲೈಂಟ್ ರನ್ ಮಾಡುವುದು

ಕ್ಲೈಂಟ್ ರನ್ ಮಾಡಲು, ಟರ್ಮಿನಲ್‌ನಲ್ಲಿ ಈ ಕೆಳಗಿನ ಆಜ್ಞೆಯನ್ನು ನಮೂದಿಸಿ:

#### TypeScript

ಇಂದ `solution/typescript`, ರನ್ ಮಾಡಿ:

```sh
npm ci
npm run build
npm run client
```

ಕ್ಲೈಂಟ್ ತನ್ನ ಪಕ್ಕದ `build/index.js` ಸರ್ವರ್ ಅನ್ನು ಪ್ರಾರಂಭಿಸುತ್ತದೆ; ಪ್ರತ್ಯೇಕ ಸರ್ವರ್ ಟರ್ಮಿನಲ್ ಅಗತ್ಯವಿಲ್ಲ.

#### Python

ಇಂದ `solution/python`, ಅದರ
[ಸೆಟಪ್ ಸೂಚನೆಗಳನ್ನು](./solution/python/README.md)ಅನುಸರಿಸಿ, ನಂತರ ರನ್ ಮಾಡಿ:

```sh
python client.py
```

#### .NET

ಪಕ್ಕದ [ಸರ್ವರ್ ಪ್ರಾಜೆಕ್ಟ್ ಅನ್ನು](./solution/server/README.md)ಬಿಲ್ಡ್ ಮಾಡಿ, ನಂತರ
ನಿಂದ ಕ್ಲೈಂಟ್ ಅನ್ನು ರನ್ ಮಾಡಿ `solution/dotnet`:

```sh
dotnet run
```

#### Java

ಮೊದಲು, ನಿಮ್ಮ MCP ಸರ್ವರ್ `http://localhost:8080`ನಲ್ಲಿ ರನ್ ಆಗುತ್ತಿದೆಯೇ ಎಂದು ಖಚಿತಪಡಿಸಿಕೊಳ್ಳಿ. ನಂತರ ಕ್ಲೈಂಟ್ ಅನ್ನು ರನ್ ಮಾಡಿ:

```bash
# Build you project
./mvnw clean compile

# Run the client
./mvnw exec:java -Dexec.mainClass="com.microsoft.mcp.sample.client.SDKClient"
```

ಪರ್ಯಾಯವಾಗಿ, ಪರಿಹಾರ ಫೋಲ್ಡರ್‌ನಲ್ಲಿರುವ ಸಂಪೂರ್ಣ ಕ್ಲೈಂಟ್ ಪ್ರಾಜೆಕ್ಟ್ ಅನ್ನು ರನ್ ಮಾಡಬಹುದು `03-GettingStarted\02-client\solution\java`:

```bash
# Navigate to the solution directory
cd 03-GettingStarted/02-client/solution/java

# Build and run the JAR
./mvnw clean package
java -jar target/calculator-client-0.0.1-SNAPSHOT.jar
```

#### Rust

ಇಂದ `solution/rust`,
[Rust ಸೆಟಪ್ ಮಾರ್ಗದರ್ಶಿಯನ್ನು](./solution/rust/README.md)ಅನುಸರಿಸಿ, ನಂತರ ರನ್ ಮಾಡಿ:

```bash
cargo fmt
cargo run
```

## ಕಾರ್ಯ

ಈ ಕಾರ್ಯದಲ್ಲಿ, ಕ್ಲೈಂಟ್ ರಚಿಸುವುದರ ಬಗ್ಗೆ ನೀವು ಕಲಿತದ್ದನ್ನು ಬಳಸಿ, ನಿಮ್ಮದೇ ಕ್ಲೈಂಟ್ ಅನ್ನು ರಚಿಸುತ್ತೀರಿ.

ನಿಮ್ಮ ಕ್ಲೈಂಟ್ ಕೋಡ್ ಮೂಲಕ ಕರೆ ಮಾಡಬಹುದಾದ ಸರ್ವರ್ ಇಲ್ಲಿದೆ. ಸರ್ವರ್ ಅನ್ನು ಇನ್ನಷ್ಟು ಆಸಕ್ತಿದಾಯಕವಾಗಿಸಲು ಹೆಚ್ಚಿನ ವೈಶಿಷ್ಟ್ಯಗಳನ್ನು ಸೇರಿಸಬಹುದೇ ಎಂದು ನೋಡಿ.

### TypeScript

ಈ ಪ್ರಸ್ತುತ ಸರ್ವರ್ ಅನ್ನು ಕಾರ್ಯಕ್ಕಾಗಿ ಬಳಸಿ. ಇನ್ನೊಂದು ಪರಿಕರವನ್ನು ಸೇರಿಸಿ, ನಂತರ ಅದನ್ನು ಕರೆಯಲು ನಿಗದಿಪಡಿಸಿದ ಕ್ಲೈಂಟ್ ಅನ್ನು ವಿಸ್ತರಿಸಿ:

```typescript
import { McpServer, ResourceTemplate } from "@modelcontextprotocol/server";
import { serveStdio } from "@modelcontextprotocol/server/stdio";
import { z } from "zod";

function createServer(): McpServer {
const server = new McpServer({
  name: "Demo",
  version: "1.0.0"
});

// Add an addition tool
server.registerTool("add",
  { inputSchema: z.object({ a: z.number(), b: z.number() }) },
  async ({ a, b }) => ({
    content: [{ type: "text", text: String(a + b) }]
  })
);

// Add a dynamic greeting resource
server.registerResource(
  "greeting",
  new ResourceTemplate("greeting://{name}", { list: undefined }),
  { mimeType: "text/plain" },
  async (uri, { name }) => ({
    contents: [{
      uri: uri.href,
      text: `Hello, ${name}!`
    }]
  })
);

server.registerPrompt(
  "review-code",
  { argsSchema: z.object({ code: z.string() }) },
  ({ code }) => ({
    messages: [{
      role: "user",
      content: {
        type: "text",
        text: `Please review this code:\n\n${code}`
      }
    }]
  })
);

return server;
}

serveStdio(createServer, { legacy: "reject", onerror: console.error });
```

### Python

```python
# server.py
from mcp.server import MCPServer

# Create an MCP server
mcp = MCPServer("Demo")


# Add an addition tool
@mcp.tool()
def add(a: int, b: int) -> int:
    """Add two numbers"""
    return a + b


# Add a dynamic greeting resource
@mcp.resource("greeting://{name}")
def get_greeting(name: str) -> str:
    """Get a personalized greeting"""
    return f"Hello, {name}!"


if __name__ == "__main__":
    mcp.run()
```

### .NET

```csharp
using Microsoft.Extensions.DependencyInjection;
using Microsoft.Extensions.Hosting;
using Microsoft.Extensions.Logging;
using ModelContextProtocol.Server;
using System.ComponentModel;

var builder = Host.CreateApplicationBuilder(args);
builder.Logging.AddConsole(consoleLogOptions =>
{
    // Configure all logs to go to stderr
    consoleLogOptions.LogToStandardErrorThreshold = LogLevel.Trace;
});

builder.Services
    .AddMcpServer()
    .WithStdioServerTransport()
    .WithToolsFromAssembly();
await builder.Build().RunAsync();

[McpServerToolType]
public static class CalculatorTool
{
    [McpServerTool, Description("Adds two numbers")]
    public static string Add(int a, int b) => $"Sum {a + b}";
}
```

ಸೇರಿಸುವ ಬಗ್ಗೆ ಅಧಿಕೃತ ಉದಾಹರಣೆಗಳನ್ನು ನೋಡಿ [ಪ್ರಾಂಪ್ಟ್‌ಗಳು](https://github.com/modelcontextprotocol/csharp-sdk/tree/main/samples/EverythingServer.Core/Prompts) ಮತ್ತು [ಸಂಪನ್ಮೂಲಗಳು](https://github.com/modelcontextprotocol/csharp-sdk/tree/main/samples/EverythingServer.Core/Resources).

ಇದನ್ನೂ ನೋಡಿ: ಹೇಗೆ ಕರೆ ಮಾಡುವುದು [ಪ್ರಾಂಪ್ಟ್‌ಗಳು ಮತ್ತು ಸಂಪನ್ಮೂಲಗಳನ್ನು](https://github.com/modelcontextprotocol/csharp-sdk/tree/main/src/ModelContextProtocol.Core/Client).

### Rust

ನಲ್ಲಿ [ಹಿಂದಿನ ವಿಭಾಗದಲ್ಲಿ](../../../../03-GettingStarted/01-first-server), Rust ಬಳಸಿ ಸರಳ MCP ಸರ್ವರ್ ರಚಿಸುವುದನ್ನು ಕಲಿತಿದ್ದೀರಿ. ಅದನ್ನೇ ಮುಂದುವರಿಸಿ ನಿರ್ಮಿಸಬಹುದು ಅಥವಾ Rust ಆಧಾರಿತ ಹೆಚ್ಚಿನ MCP ಸರ್ವರ್ ಉದಾಹರಣೆಗಳಿಗಾಗಿ ಈ ಲಿಂಕ್ ನೋಡಬಹುದು: [MCP ಸರ್ವರ್ ಉದಾಹರಣೆಗಳು](https://github.com/modelcontextprotocol/rust-sdk/tree/main/examples/servers)

## ಪರಿಹಾರ

ಈ **ಪರಿಹಾರ ಫೋಲ್ಡರ್‌ನಲ್ಲಿ** ಭಾಷೆಗನುಗುಣವಾದ ಕ್ಲೈಂಟ್‌ಗಳಿವೆ. ಕೆಲವು ಸ್ಥಳೀಯ ಸರ್ವರ್ ಅನ್ನು ಪ್ರಾರಂಭಿಸಿದರೆ,
Java ಕ್ಲೈಂಟ್ ಪ್ರತ್ಯೇಕವಾಗಿ ಚಾಲನೆಯಲ್ಲಿರುವ ಸರ್ವರ್‌ಗೆ ಸಂಪರ್ಕಿಸುತ್ತದೆ.
ಸಾಮರ್ಥ್ಯಗಳು ಮತ್ತು ಸೆಟಪ್ ಬೇರೆಬೇರೆಯಾಗಿರುತ್ತವೆ; ನಿಮ್ಮ ಭಾಷೆಗೆ ಹೊಂದುವ README ಅನುಸರಿಸಿ.

### 📁 ಪರಿಹಾರದ ರಚನೆ

ಇದರಲ್ಲಿನ ಭಾಷೆಯನ್ನು ಆಯ್ಕೆಮಾಡಿ [ಪರಿಹಾರಗಳ ಸೂಚ್ಯಂಕ](./solution/README.md). ಪ್ರತಿಯೊಂದು ಪರಿಹಾರದಲ್ಲೂ
ತನ್ನದೇ ಪ್ರಾಜೆಕ್ಟ್ ಫೈಲ್‌ಗಳು ಮತ್ತು ಸೆಟಪ್ ಮಾರ್ಗದರ್ಶಿ ಇರುತ್ತವೆ. ಹೆಚ್ಚುವರಿ .NET ಸರ್ವರ್ `solution/server` ಡೈರೆಕ್ಟರಿಯಲ್ಲಿ
ಇದೆ.

### 🚀 ಪ್ರತಿ ಪರಿಹಾರದಲ್ಲಿರುವುದು

ಪ್ರತಿ ಭಾಷೆಗನುಗುಣವಾದ ಪರಿಹಾರದಲ್ಲೂ ಪ್ರಾಜೆಕ್ಟ್ ಅಥವಾ ಸ್ಕ್ರಿಪ್ಟ್ ಮತ್ತು README ಇರುತ್ತದೆ
; ಅದರಲ್ಲಿ ಸೆಟಪ್ ಮತ್ತು ರನ್ ಮಾಡುವ ಸೂಚನೆಗಳಿವೆ.

### 📖 ಪರಿಹಾರಗಳನ್ನು ಬಳಸುವುದು

ಅವಲಂಬನೆಗಳನ್ನು ಇನ್‌ಸ್ಟಾಲ್ ಮಾಡಲು, ಬಿಲ್ಡ್ ಮಾಡಲು ಮತ್ತು ರನ್ ಮಾಡಲು ಆಯ್ದ ಭಾಷೆಯ README ಅನ್ನು ಅನುಸರಿಸಿ
ಕ್ಲೈಂಟ್ ಅನ್ನು. **TypeScript ಉದಾಹರಣೆ ಔಟ್‌ಪುಟ್** ಪ್ರಾಂಪ್ಟ್ ಆಬ್ಜೆಕ್ಟ್ ಮತ್ತು ಶುಭಾಶಯವನ್ನು ಒಳಗೊಂಡಿದೆ
ಟೆಂಪ್ಲೇಟ್, ಸಂಪನ್ಮೂಲದ ಪಠ್ಯ ಮತ್ತು ಉಪಕರಣದ ಫಲಿತಾಂಶ. ಉದಾಹರಣೆಗೆ:

```text
Prompt:  { type: 'text', text: 'Please review this code:\n\nconsole.log("hello");' }
Resource template:  greeting
Resource:  Hello, hello!
Tool result:  { _meta: ..., content: [ { type: 'text', text: '9' } ] }
```

ಸಂಪೂರ್ಣ ದಸ್ತಾವೇಜೀಕರಣ ಮತ್ತು ಹಂತ-ಹಂತದ ಸೂಚನೆಗಳಿಗಾಗಿ, ನೋಡಿ: **[📖 ಪರಿಹಾರದ ದಸ್ತಾವೇಜೀಕರಣ](./solution/README.md)**

## 🎯 ಸಂಪೂರ್ಣ ಉದಾಹರಣೆಗಳು

ಈ ಸ್ವತಂತ್ರ ಉದಾಹರಣೆಗಳು ವಿಭಿನ್ನ ಕ್ಲೈಂಟ್ ಕಾರ್ಯಾಚರಣೆಗಳನ್ನು ತೋರಿಸುತ್ತವೆ. ಅವು
ಎಲ್ಲವೂ ಒಂದೇ ವೈಶಿಷ್ಟ್ಯಗಳನ್ನು ಅಳವಡಿಸುವುದಿಲ್ಲ ಅಥವಾ ಒಂದೇ ಸಾರಿಗೆಯನ್ನು ಬಳಸುವುದಿಲ್ಲ.

### ಲಭ್ಯವಿರುವ ಸಂಪೂರ್ಣ ಉದಾಹರಣೆಗಳು

| ಭಾಷೆ | ಫೈಲ್ | ವಿವರಣೆ |
|----------|------|-------------|
| **Java** | [`client_example_java.java`](../../../../03-GettingStarted/02-client/client_example_java.java) | Streamable HTTP ಬಳಸುವ Java ಕ್ಲೈಂಟ್ |
| **C#** | [`client_example_csharp.cs`](../../../../03-GettingStarted/02-client/client_example_csharp.cs) | ಸಂಪೂರ್ಣ C# ಸ್ವಯಂಚಾಲಿತ ಸರ್ವರ್ ಪ್ರಾರಂಭದೊಂದಿಗೆ stdio ಸಾರಿಗೆಯನ್ನು ಬಳಸುವ ಕ್ಲೈಂಟ್ |
| **TypeScript** | [`client_example_typescript.ts`](../../../../03-GettingStarted/02-client/client_example_typescript.ts) | ಉಪಕರಣಗಳು, ಸಂಪನ್ಮೂಲ ಮತ್ತು ಪ್ರಾಂಪ್ಟ್ ಅನ್ನು ತೋರಿಸುವ TypeScript ಕ್ಲೈಂಟ್ |
| **Python** | [`client_example_python.py`](../../../../03-GettingStarted/02-client/client_example_python.py) | ಲಭ್ಯವಿರುವ ಪ್ರತಿಯೊಂದು ಉಪಕರಣವನ್ನು ಪಟ್ಟಿ ಮಾಡಲು ಪುಟೀಕರಣ ಕರ್ಸರ್‌ಗಳನ್ನು ಅನುಸರಿಸುವ ಅಸಿಂಕ್ Python ಕ್ಲೈಂಟ್ |
| **Rust** | [`solution/rust/README.md`](./solution/rust/README.md) | ಅಸಿಂಕ್ ಕಾರ್ಯಾಚರಣೆಗಳಿಗಾಗಿ Tokio ಬಳಸುವ ಪ್ರಸ್ತುತ Rust ಕ್ಲೈಂಟ್ |

**ಇದನ್ನು ಯಾವುದರಿಂದ ಬದಲಾಯಿಸಲಾಗಿದೆ:** ನಕಲಿ Rust ಪಟ್ಟಿಯನ್ನು ತೆಗೆದುಹಾಕಲಾಗಿದೆ, ಏಕೆಂದರೆ ಅದು
ಹಳೆಯ ಜೀವನಚಕ್ರ ಮತ್ತು ಅಸ್ತಿತ್ವದಲ್ಲಿಲ್ಲದ ಸಹೋದರ ಸರ್ವರ್ ಮಾರ್ಗವನ್ನು ಬಳಸುತ್ತಿತ್ತು. ಕಾರ್ಯಗತಗೊಳಿಸಬಹುದಾದ
[Rust ಪರಿಹಾರ](./solution/rust/README.md), ಆಧುನಿಕ ಅನ್ವೇಷಣೆಯನ್ನು ಆಯ್ಕೆಮಾಡುವುದನ್ನು ಬಳಸಿ.
ತೆಗೆದುಹಾಕಲಾದ ಹ್ಯಾಂಡ್‌ಶೇಕ್ ಕುರಿತು [2026-07-28 ಬದಲಾವಣೆಗಳ ದಾಖಲೆ](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
ನೋಡಿ.

### ಸಂಪೂರ್ಣ ಉದಾಹರಣೆಗಳೊಂದಿಗೆ ಪ್ರಾರಂಭಿಸುವುದು

1. **ನಿಮಗೆ ಇಷ್ಟವಾದ ಭಾಷೆಯನ್ನು** ಮೇಲಿನ ಕೋಷ್ಟಕದಿಂದ ಆಯ್ಕೆಮಾಡಿ
2. **ಸಂಪೂರ್ಣ ಉದಾಹರಣೆಯ ಫೈಲ್ ಅನ್ನು ಪರಿಶೀಲಿಸಿ** ಪೂರ್ಣ ಅಳವಡಿಕೆಯನ್ನು ಅರ್ಥಮಾಡಿಕೊಳ್ಳಲು
3. **ಉದಾಹರಣೆಯನ್ನು ಚಲಾಯಿಸಿ** ಇದನ್ನು ಬಳಸಿ [`complete_examples.md`](./complete_examples.md)
   ಅಥವಾ Rust ಪರಿಹಾರ ಮಾರ್ಗದರ್ಶಿಯನ್ನು ಬಳಸಿ
4. **ಮಾರ್ಪಡಿಸಿ ಮತ್ತು ವಿಸ್ತರಿಸಿ** ನಿಮ್ಮ ನಿರ್ದಿಷ್ಟ ಬಳಕೆಯ ಸಂದರ್ಭಕ್ಕೆ ಅನುಗುಣವಾಗಿ ಉದಾಹರಣೆಯನ್ನು

ಈ ಉದಾಹರಣೆಗಳನ್ನು ಚಲಾಯಿಸುವ ಮತ್ತು ಕಸ್ಟಮೈಸ್ ಮಾಡುವ ಕುರಿತು ವಿವರವಾದ ದಸ್ತಾವೇಜೀಕರಣಕ್ಕಾಗಿ, ನೋಡಿ: **[📖 ಸಂಪೂರ್ಣ ಉದಾಹರಣೆಗಳ ದಸ್ತಾವೇಜೀಕರಣ](./complete_examples.md)**

### 💡 ಪರಿಹಾರ ಮತ್ತು ಸಂಪೂರ್ಣ ಉದಾಹರಣೆಗಳು

| **ಪರಿಹಾರ ಫೋಲ್ಡರ್** | **ಸಂಪೂರ್ಣ ಉದಾಹರಣೆಗಳು** |
|--------------------|--------------------- |
| ಬಿಲ್ಡ್ ಫೈಲ್‌ಗಳೊಂದಿಗೆ ಸಂಪೂರ್ಣ ಪ್ರಾಜೆಕ್ಟ್ ರಚನೆ | ಏಕ-ಫೈಲ್ ಅಳವಡಿಕೆಗಳು |
| ಅವಲಂಬನೆಗಳೊಂದಿಗೆ ಚಲಾಯಿಸಲು ಸಿದ್ಧ | ಕೇಂದ್ರೀಕೃತ ಕೋಡ್ ಉದಾಹರಣೆಗಳು |
| ಭಾಷಾ-ನಿರ್ದಿಷ್ಟ ಪ್ರಾಜೆಕ್ಟ್ | ಶೈಕ್ಷಣಿಕ ಉಲ್ಲೇಖ |
| ಭಾಷಾ-ನಿರ್ದಿಷ್ಟ ಉಪಕರಣಗಳು | ಭಾಷೆಗಳಾದ್ಯಂತ ಹೋಲಿಕೆ |

ಎರಡೂ ವಿಧಾನಗಳು ಉಪಯುಕ್ತವಾಗಿವೆ - **ಸಂಪೂರ್ಣ ಪ್ರಾಜೆಕ್ಟ್‌ಗಳಿಗಾಗಿ** ಪರಿಹಾರ ಫೋಲ್ಡರ್ ಅನ್ನು ಮತ್ತು **ಕಲಿಕೆ ಹಾಗೂ ಉಲ್ಲೇಖಕ್ಕಾಗಿ** ಸಂಪೂರ್ಣ ಉದಾಹರಣೆಗಳನ್ನು ಬಳಸಿ.

## ಮುಖ್ಯ ಅಂಶಗಳು

ಈ ಅಧ್ಯಾಯದಲ್ಲಿ ಕ್ಲೈಂಟ್‌ಗಳ ಕುರಿತು ತಿಳಿದುಕೊಳ್ಳಬೇಕಾದ ಮುಖ್ಯ ಅಂಶಗಳು ಹೀಗಿವೆ:

- ಸರ್ವರ್‌ನಲ್ಲಿನ ವೈಶಿಷ್ಟ್ಯಗಳನ್ನು ಕಂಡುಹಿಡಿಯಲು ಮತ್ತು ಆಹ್ವಾನಿಸಲು ಎರಡಕ್ಕೂ ಬಳಸಬಹುದು.
- ಸರ್ವರ್ ತಾನೇ ಪ್ರಾರಂಭವಾಗುವಂತೆ ಪ್ರಾರಂಭಿಸಬಹುದು (ಈ ಅಧ್ಯಾಯದಲ್ಲಿರುವಂತೆ) ಆದರೆ ಕ್ಲೈಂಟ್‌ಗಳು ಈಗಾಗಲೇ ಚಾಲನೆಯಲ್ಲಿರುವ ಸರ್ವರ್‌ಗಳಿಗೂ ಸಂಪರ್ಕಿಸಬಹುದು.
- ಹಿಂದಿನ ಅಧ್ಯಾಯದಲ್ಲಿ ವಿವರಿಸಿದ Inspector ನಂತಹ ಪರ್ಯಾಯಗಳ ಜೊತೆಗೆ ಸರ್ವರ್‌ನ ಸಾಮರ್ಥ್ಯಗಳನ್ನು ಪರೀಕ್ಷಿಸಲು ಇದು ಉತ್ತಮ ಮಾರ್ಗವಾಗಿದೆ.

## ನಿಮ್ಮ ತಿಳುವಳಿಕೆಯನ್ನು ಪರಿಶೀಲಿಸಿ

ಒಂದನ್ನು ಕರೆಯುವ ಮೊದಲು ಉಪಕರಣಗಳ ಪಟ್ಟಿಯನ್ನು ಏಕೆ ಪಡೆಯಬೇಕು? ಪಟ್ಟಿಯು ಕ್ಲೈಂಟ್‌ಗೆ ಯಾವ ಉಪಕರಣಗಳು
ಲಭ್ಯವಿವೆ ಮತ್ತು ಪ್ರತಿಯೊಂದು ಉಪಕರಣಕ್ಕೂ ಯಾವ ಇನ್‌ಪುಟ್ ಬೇಕು ಎಂಬುದನ್ನು ತಿಳಿಸುತ್ತದೆ.

## ಹೆಚ್ಚುವರಿ ಸಂಪನ್ಮೂಲಗಳು

- [MCP ನಲ್ಲಿ ಕ್ಲೈಂಟ್‌ಗಳನ್ನು ನಿರ್ಮಿಸುವುದು](https://modelcontextprotocol.io/quickstart/client)

## ಮಾದರಿಗಳು

- [Java ಕ್ಯಾಲ್ಕುಲೇಟರ್](../samples/java/calculator/README.md)
- [.NET ಕ್ಯಾಲ್ಕುಲೇಟರ್](../../../../03-GettingStarted/samples/csharp)
- [JavaScript ಕ್ಯಾಲ್ಕುಲೇಟರ್](../samples/javascript/README.md)
- [TypeScript ಕ್ಯಾಲ್ಕುಲೇಟರ್](../samples/typescript/README.md)
- [Python ಕ್ಯಾಲ್ಕುಲೇಟರ್](../../../../03-GettingStarted/samples/python)
- [Rust ಕ್ಯಾಲ್ಕುಲೇಟರ್](../../../../03-GettingStarted/samples/rust)

## ಮುಂದೇನು

- ಮುಂದೆ: [LLM ಬಳಸಿ ಕ್ಲೈಂಟ್ ರಚಿಸುವುದು](../03-llm-client/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ಅಸ್ವೀಕಾರ**:
ಈ ದಸ್ತಾವೇಜು AI ಅನುವಾದ ಸೇವೆ [Co-op Translator](https://github.com/Azure/co-op-translator) ಬಳಸಿ ಅನುವಾದಿಸಲಾಗಿದೆ. ನಾವು ನಿಖರತೆಯನ್ನು ಸಾಧಿಸಲು ಪ್ರಯತ್ನಿಸುತ್ತಿದ್ದರೂ, ದಯವಿಟ್ಟು ಗಮನಿಸಿ, ಸ್ವಯಂಚಾಲಿತ ಅನುವಾದಗಳಲ್ಲಿ ದೋಷಗಳು ಅಥವಾ ಅಸಡ್ಡೆಗಳು ಇರಬಹುದು. ಮೂಲ ಭಾಷೆಯಲ್ಲಿರುವ ಮೂಲ ದಸ್ತಾವೇಜು ಪ್ರಾಮಾಣಿಕ ಮೂಲವೆಂದು ಪರಿಗಣಿಸಬೇಕು. ಪ್ರಮುಖ ಮಾಹಿತಿಗಾಗಿ, ವೃತ್ತಿಪರ ಮಾನವ ಅನುವಾದವನ್ನು ಶಿಫಾರಸು ಮಾಡಲಾಗುತ್ತದೆ. ಈ ಅನುವಾದವನ್ನು ಬಳಸುವ ಮೂಲಕ ಉಂಟಾಗುವ ಯಾವುದೇ ತಪ್ಪು ಅರ್ಥಗಳ ಅಥವಾ ತಪ್ಪು ವ್ಯಾಖ್ಯಾನಗಳ ಬಗ್ಗೆ ನಾವು ಹೊಣೆಗಾರರಲ್ಲ.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->