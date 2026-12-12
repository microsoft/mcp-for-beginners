# ಉನ್ನತ ಸರ್ವರ್ ಬಳಕೆ

ಈ ಪಾಠವು ಗುರಿಯಾಗಿರಿಸಿಕೊಂಡಿರುವುದು [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**ಮಟ್ಟ:** ಉನ್ನತ; ಐಚ್ಛಿಕ. **ಯೋಜಿತ ಸಮಯ:** 60–120 ನಿಮಿಷಗಳು, ಇದನ್ನು ಹೊರತುಪಡಿಸಿ
ಸೆಟಪ್. **ಪೂರ್ವಾಪೇಕ್ಷೆ:** ನಲ್ಲಿ ಸರ್ವರ್ ನಿರ್ಮಿಸಿ ಪರೀಕ್ಷಿಸಿ
[ಕೋರ್ ಕಲಿಕಾ ಮಾರ್ಗ](../README.md#your-learning-path).

**ಐಚ್ಛಿಕ ಮಾರ್ಗ:** ಇಂದ [ಕಲಿಕಾ ಮಾರ್ಗ](../README.md#your-learning-path);
ನಂತರ ಅದಕ್ಕೆ ಮರಳಿ ಅಥವಾ ಅನ್ವೇಷಿಸಿ
[MRTR elicitation](../../05-AdvancedTopics/mcp-protocol-features/README.md).

## ನೀವು ಏನು ಕಲಿಯುವಿರಿ

ಉನ್ನತ-ಮಟ್ಟದ ನೋಂದಣಿಯನ್ನು ಕೆಳಮಟ್ಟದ ಹ್ಯಾಂಡ್ಲರ್‌ಗಳೊಂದಿಗೆ ಹೋಲಿಸಿ, ಟೂಲ್‌ನ
ಆರ್ಗ್ಯುಮೆಂಟ್‌ಗಳನ್ನು Pydantic ಅಥವಾ Zod ಬಳಸಿ ಪರಿಶೀಲಿಸಿ.

ಕೆಳಗಿನ ಕೋಡ್ ತುಣುಕುಗಳು ಅನುಷ್ಠಾನದ ಪ್ರತ್ಯೇಕ ಭಾಗಗಳನ್ನು ತೋರಿಸುತ್ತವೆ.
ಸಂಪೂರ್ಣ ಸೆಟಪ್ ಮತ್ತು ರನ್ ಮಾಡಬಹುದಾದ ಉದಾಹರಣೆಗಳಿಗಾಗಿ, ಆಯ್ಕೆಮಾಡಿ
[Python ಅಥವಾ TypeScript ಮಾರ್ಗದರ್ಶಿ](./code/README.md).

MCP SDKಯಲ್ಲಿ ಬಹಿರಂಗಗೊಳಿಸಲಾದ ಸರ್ವರ್‌ಗಳಲ್ಲಿ ಎರಡು ವಿಭಿನ್ನ ವಿಧಗಳಿವೆ: ಸಾಮಾನ್ಯ ಸರ್ವರ್ ಮತ್ತು ಕೆಳಮಟ್ಟದ ಸರ್ವರ್. ಸಾಮಾನ್ಯವಾಗಿ, ವೈಶಿಷ್ಟ್ಯಗಳನ್ನು ಸೇರಿಸಲು ನೀವು ಸಾಮಾನ್ಯ ಸರ್ವರ್ ಅನ್ನು ಬಳಸುತ್ತೀರಿ. ಆದರೆ ಕೆಲವು ಸಂದರ್ಭಗಳಲ್ಲಿ, ಕೆಳಮಟ್ಟದ ಸರ್ವರ್ ಅನ್ನು ಅವಲಂಬಿಸಲು ನೀವು ಬಯಸಬಹುದು, ಉದಾಹರಣೆಗೆ:

- ಉತ್ತಮ ಆರ್ಕಿಟೆಕ್ಚರ್. ಸಾಮಾನ್ಯ ಸರ್ವರ್ ಮತ್ತು ಕೆಳಮಟ್ಟದ ಸರ್ವರ್ ಎರಡನ್ನೂ ಬಳಸಿ ಸ್ವಚ್ಛವಾದ ಆರ್ಕಿಟೆಕ್ಚರ್ ರಚಿಸಲು ಸಾಧ್ಯವಿದೆ; ಆದರೆ ಕೆಳಮಟ್ಟದ ಸರ್ವರ್‌ನೊಂದಿಗೆ ಇದು ಸ್ವಲ್ಪ ಸುಲಭ ಎಂದು ವಾದಿಸಬಹುದು.
- ಪ್ರೋಟೋಕಾಲ್ ನಿಯಂತ್ರಣ. ಕೆಳಮಟ್ಟದ ಸರ್ವರ್ ಟೈಪ್ ಮಾಡಲಾದ ವಿನಂತಿ ಹ್ಯಾಂಡ್ಲರ್‌ಗಳನ್ನು
  ನೇರವಾಗಿ ಒದಗಿಸುತ್ತದೆ. ಕ್ಲೈಂಟ್-ಮಾಲೀಕತ್ವದ ಮಾದರಿ ಕರೆಗಳಿಗಾಗಿ, ಬಳಸಿ
  [ನೇರ-ಪ್ರೊವೈಡರ್ LLM ಕ್ಲೈಂಟ್‌ಗಳು](../03-llm-client/README.md), ಅಸಮ್ಮತಿಗೊಳಿಸಲಾದ
  ಸ್ಯಾಂಪ್ಲಿಂಗ್. ಸೂಕ್ಷ್ಮವಲ್ಲದ ಬಳಕೆದಾರ ಇನ್‌ಪುಟ್‌ಗಾಗಿ, ಬಳಸಿ
  [MRTR elicitation](../../05-AdvancedTopics/mcp-protocol-features/README.md).

## ಸಾಮಾನ್ಯ ಸರ್ವರ್ ವಿರುದ್ಧ ಕೆಳಮಟ್ಟದ ಸರ್ವರ್

ಸಾಮಾನ್ಯ ಸರ್ವರ್ ಬಳಸಿ MCP ಸರ್ವರ್ ರಚಿಸುವುದು ಹೀಗೆ ಕಾಣುತ್ತದೆ

**Python**

```python
from mcp.server import MCPServer

mcp = MCPServer("Demo")

# Add an addition tool

@mcp.tool()

def add(a: int, b: int) -> int:

    """Add two numbers"""

    return a + b
```

**TypeScript**

```typescript
import { McpServer } from "@modelcontextprotocol/server";
import { z } from "zod";
const server = new McpServer({ name: "demo-server", version: "1.0.0" });
server.registerTool("add", { inputSchema: z.object({ a: z.number(), b: z.number() }) }, async ({ a, b }) => ({ content: [{ type: "text", text: String(a + b) }] }));
```

ನೀವು ಸರ್ವರ್‌ನಲ್ಲಿ ಇರಬೇಕೆಂದು ಬಯಸುವ ಪ್ರತಿಯೊಂದು ಟೂಲ್, ಸಂಪನ್ಮೂಲ ಅಥವಾ ಪ್ರಾಂಪ್ಟ್ ಅನ್ನು ಸ್ಪಷ್ಟವಾಗಿ ಸೇರಿಸಬೇಕು ಎಂಬುದೇ ಮುಖ್ಯ. ಅದರಲ್ಲಿ ತಪ್ಪೇನಿಲ್ಲ.  

### ಕೆಳಮಟ್ಟದ ಸರ್ವರ್ ವಿಧಾನ

ಕೆಳಮಟ್ಟದ ವಿಧಾನದಲ್ಲಿ, ನೀವು ಪ್ರೋಟೋಕಾಲ್ ವಿಧಾನಗಳನ್ನು ನೇರವಾಗಿ ನಿರ್ವಹಿಸುತ್ತೀರಿ. ಈ ಉದಾಹರಣೆಯಲ್ಲಿನ
ಟೂಲ್‌ಗಳಿಗಾಗಿ, ಎರಡು ಹ್ಯಾಂಡ್ಲರ್‌ಗಳನ್ನು ವ್ಯಾಖ್ಯಾನಿಸಿ:

- ಎಲ್ಲಾ ಟೂಲ್‌ಗಳನ್ನು ಪಟ್ಟಿ ಮಾಡುವುದು. ಟೂಲ್‌ಗಳನ್ನು ಪಟ್ಟಿ ಮಾಡುವ ಎಲ್ಲ ಪ್ರಯತ್ನಗಳ ಜವಾಬ್ದಾರಿ ಒಂದು ಫಂಕ್ಷನ್‌ಗೆ ಇರುತ್ತದೆ.
- ಎಲ್ಲಾ ಟೂಲ್‌ಗಳನ್ನು ಕರೆಯುವುದು. ಇಲ್ಲಿಯೂ, ಟೂಲ್ ಕರೆಯುವಿಕೆಯನ್ನು ನಿರ್ವಹಿಸುವುದು ಒಂದೇ ಫಂಕ್ಷನ್

ಹಾಗಾದರೆ ಇದರಿಂದ ಕೆಲಸ ಕಡಿಮೆಯಾಗಬಹುದೆಂದು ತೋರುತ್ತದೆ, ಅಲ್ಲವೇ? ಟೂಲ್ ಅನ್ನು ನೋಂದಾಯಿಸುವ ಬದಲು, ಎಲ್ಲಾ ಟೂಲ್‌ಗಳನ್ನು ಪಟ್ಟಿ ಮಾಡುವಾಗ ಅದು ಪಟ್ಟಿಯಲ್ಲಿದೆ ಮತ್ತು ಟೂಲ್ ಕರೆಯುವ ವಿನಂತಿ ಬಂದಾಗ ಅದನ್ನು ಕರೆಯಲಾಗುತ್ತದೆ ಎಂಬುದನ್ನು ಖಚಿತಪಡಿಸಿಕೊಳ್ಳಬೇಕಷ್ಟೆ. 

ಕೋಡ್ ಈಗ ಹೇಗೆ ಕಾಣುತ್ತದೆ ಎಂದು ನೋಡೋಣ:

**Python:** SDK 2.xನಲ್ಲಿ (`mcp>=2.3.0,<3`), ಅಸಿಂಕ್ ಹ್ಯಾಂಡ್ಲರ್‌ಗಳನ್ನು
`Server` ಕನ್‌ಸ್ಟ್ರಕ್ಟರ್‌ಗೆ ಪಾಸ್ ಮಾಡಿ. ಪ್ರತಿಯೊಂದೂ ವಿನಂತಿಯ ಸಂದರ್ಭ ಮತ್ತು ಟೈಪ್ ಮಾಡಲಾದ ಪ್ಯಾರಾಮೀಟರ್‌ಗಳನ್ನು ಪಡೆಯುತ್ತದೆ
ಮತ್ತು ಪೂರ್ಣ ಫಲಿತಾಂಶದ ಆಬ್ಜೆಕ್ಟ್ ಅನ್ನು ಹಿಂತಿರುಗಿಸುತ್ತದೆ. ಈ ಅಭ್ಯಾಸವು ತೋರಿಸುವುದು
[ಪಟ್ಟಿ ಮಾಡುವ ಹ್ಯಾಂಡ್ಲರ್](#-3--handle-tool-listing).

ಇದರ [TypeScript ಪಟ್ಟಿ ಮಾಡುವ ಹ್ಯಾಂಡ್ಲರ್](#-3--handle-tool-listing) ಅದೇ
ಅಭ್ಯಾಸದಲ್ಲಿ ಕಾಣಿಸುತ್ತದೆ.

ಈ ಹ್ಯಾಂಡ್ಲರ್‌ಗಳು ಟೂಲ್ ವ್ಯಾಖ್ಯಾನಗಳನ್ನು ಹಿಂತಿರುಗಿಸುತ್ತವೆ. ಪ್ರತಿಯೊಂದು ಟೂಲ್‌ಗೂ ಹೆಸರು ಮತ್ತು ಇನ್‌ಪುಟ್
ಸ್ಕೀಮಾ ಇರುತ್ತದೆ; Python ಅಭ್ಯಾಸದಲ್ಲಿ ವಿವರಣೆಯೂ ಸೇರಿದೆ. ವ್ಯಾಖ್ಯಾನಗಳನ್ನು
ಪ್ರತ್ಯೇಕ ಫೋಲ್ಡರ್‌ನಲ್ಲಿ ಇರಿಸಬಹುದು, ಉದಾಹರಣೆಗೆ:

```text
app
--| tools
----| add
----| substract
--| resources
----| products
----| schemas
--| prompts
----| product-description
```

ಅದ್ಭುತ, ನಮ್ಮ ಆರ್ಕಿಟೆಕ್ಚರ್ ಅನ್ನು ಸಾಕಷ್ಟು ಸ್ವಚ್ಛವಾಗಿ ರೂಪಿಸಬಹುದು.

ಟೂಲ್‌ಗಳನ್ನು ಕರೆಯುವುದರ ಬಗ್ಗೆ ಏನು? ಅದೇ ಆಲೋಚನೆಯೇ—ಯಾವುದೇ ಟೂಲ್ ಕರೆಯಲು ಒಂದೇ ಹ್ಯಾಂಡ್ಲರ್? ಹೌದು, ನಿಖರವಾಗಿ. ಅದಕ್ಕೆ ಸಂಬಂಧಿಸಿದ ಕೋಡ್ ಇಲ್ಲಿದೆ:

**Python:** ನೋಡಿ [ಕರೆ ಹ್ಯಾಂಡ್ಲರ್](#-4--handle-calling-a-tool) ಅಭ್ಯಾಸದಲ್ಲಿ.
ಇದು ಹೆಸರಿಸಲಾದ ಟೂಲ್ ಅನ್ನು ಆಯ್ಕೆಮಾಡಿ, ಅದರ ಆರ್ಗ್ಯುಮೆಂಟ್‌ಗಳನ್ನು ಪರಿಶೀಲಿಸಿ, ಟೂಲ್ ಫಲಿತಾಂಶವನ್ನು ಹಿಂತಿರುಗಿಸುತ್ತದೆ.

ಇದರಲ್ಲಿ [TypeScript ಉದಾಹರಣೆ](#-3--handle-tool-listing) ಎರಡೂ ಹ್ಯಾಂಡ್ಲರ್‌ಗಳಿವೆ: ಅದು
ಹೆಸರಿಸಲಾದ ಟೂಲ್ ಅನ್ನು ಹುಡುಕಿ, ಆರ್ಗ್ಯುಮೆಂಟ್‌ಗಳನ್ನು ಪರಿಶೀಲಿಸಿ, ಅದರ ಕಾಲ್‌ಬ್ಯಾಕ್ ಅನ್ನು ಕರೆಯುತ್ತದೆ.

## ಪರಿಶೀಲನೆಯೊಂದಿಗೆ ವಿಧಾನವನ್ನು ಸುಧಾರಿಸುವುದು

ಟೂಲ್ ಹ್ಯಾಂಡ್ಲರ್‌ಗಳು ತಾವು ಸ್ವೀಕರಿಸುವ ಆರ್ಗ್ಯುಮೆಂಟ್‌ಗಳನ್ನೂ ಪರಿಶೀಲಿಸಬೇಕು. Python ಈ ಉದಾಹರಣೆಯಲ್ಲಿ
Pydantic ಅನ್ನು ಬಳಸುತ್ತದೆ ಮತ್ತು TypeScript Zod ಅನ್ನು ಬಳಸುತ್ತದೆ. ಇದರ ಉದ್ದೇಶ:

- ವೈಶಿಷ್ಟ್ಯ ರಚಿಸುವ ತರ್ಕವನ್ನು (ಟೂಲ್, ಸಂಪನ್ಮೂಲ ಅಥವಾ ಪ್ರಾಂಪ್ಟ್) ಅದಕ್ಕಾಗಿಯೇ ಮೀಸಲಾದ ಫೋಲ್ಡರ್‌ಗೆ ಸರಿಸುವುದು.
- ಉದಾಹರಣೆಗೆ, ಟೂಲ್ ಕರೆಯಲು ಕೇಳುವ ಒಳಬರುವ ವಿನಂತಿಯನ್ನು ಪರಿಶೀಲಿಸುವ ವಿಧಾನವನ್ನು ಸೇರಿಸುವುದು.

### ವೈಶಿಷ್ಟ್ಯವನ್ನು ರಚಿಸಿ

ವೈಶಿಷ್ಟ್ಯಗಳಿಗೆ ಬೇರೆ ಬೇರೆ ಅಗತ್ಯ ಕ್ಷೇತ್ರಗಳಿರುತ್ತವೆ. ಈ [ಟೂಲ್ ಅಭ್ಯಾಸವು](#-2--creating-a-tool)
ಒಂದು `add` ಟೂಲ್ ಮತ್ತು ಅದರ ಇನ್‌ಪುಟ್ ಸ್ಕೀಮಾವನ್ನು ವ್ಯಾಖ್ಯಾನಿಸುತ್ತದೆ. Python ಹ್ಯಾಂಡ್ಲರ್ ಅದರ
ಆರ್ಗ್ಯುಮೆಂಟ್‌ಗಳನ್ನು Pydantic ಬಳಸಿ ಪರಿಶೀಲಿಸುತ್ತದೆ; ಪರಿಶೀಲನಾ ದೋಷವನ್ನು ಕ್ಲೈಂಟ್‌ಗೆ
ಕರೆ ಹ್ಯಾಂಡ್ಲರ್ ವರದಿ ಮಾಡುತ್ತದೆ.

**TypeScript**

```typescript
// tools/tool.ts
import { z } from 'zod';
import type { CallToolResult } from "@modelcontextprotocol/server";
import { MathInputSchema } from "./schema.js";

export interface Tool {
    name: string;
    inputSchema: z.core.JSONSchema.JSONSchema;
    rawSchema: typeof MathInputSchema;
    callback: (args: z.infer<typeof MathInputSchema>) => Promise<CallToolResult>;
}
```

ಇದು [TypeScript ಕರೆ ಹ್ಯಾಂಡ್ಲರ್](#-3--handle-tool-listing) ಒಳಬರುವ ಆರ್ಗ್ಯುಮೆಂಟ್‌ಗಳನ್ನು ಟೂಲ್‌ನ Zod ಸ್ಕೀಮಾದೊಂದಿಗೆ ಪಾರ್ಸ್ ಮಾಡುತ್ತದೆ; ನಂತರ ಅದರ ಕಾಲ್‌ಬ್ಯಾಕ್ ಅನ್ನು ಕರೆಯುತ್ತದೆ. ಇದರಿಂದ
ಪರಿಶೀಲನೆ ಮತ್ತು ಟೂಲ್ ತರ್ಕವು ಸರ್ವರ್‌ನ ವಿನಂತಿ ಹ್ಯಾಂಡ್ಲರ್‌ಗಳಿಂದ ಪ್ರತ್ಯೇಕವಾಗಿರುತ್ತದೆ.
ಇದು ಪರಿಶೀಲನೆ ಮತ್ತು ಟೂಲ್ ತರ್ಕವನ್ನು ಸರ್ವರ್‌ನ ವಿನಂತಿ ಹ್ಯಾಂಡ್ಲರ್‌ಗಳಿಂದ ಪ್ರತ್ಯೇಕಿಸುತ್ತದೆ.

## ಅಭ್ಯಾಸ: ಕೆಳಮಟ್ಟದ ಸರ್ವರ್ ರಚಿಸುವುದು

ಈ ಅಭ್ಯಾಸದಲ್ಲಿ, ನಾವು ಈ ಕೆಳಗಿನವುಗಳನ್ನು ಮಾಡುತ್ತೇವೆ:

1. ಟೂಲ್‌ಗಳನ್ನು ಪಟ್ಟಿ ಮಾಡುವುದು ಮತ್ತು ಟೂಲ್‌ಗಳನ್ನು ಕರೆಯುವುದನ್ನು ನಿರ್ವಹಿಸುವ ಕೆಳಮಟ್ಟದ ಸರ್ವರ್ ರಚಿಸಿ.
1. ಮುಂದೆ ವಿಸ್ತರಿಸಬಹುದಾದ ಆರ್ಕಿಟೆಕ್ಚರ್ ಅನುಷ್ಠಾನಗೊಳಿಸಿ.
1. ನಿಮ್ಮ ಟೂಲ್ ಕರೆಗಳನ್ನು ಸರಿಯಾಗಿ ಪರಿಶೀಲಿಸಲಾಗಿದೆಯೆಂದು ಖಚಿತಪಡಿಸಲು ಪರಿಶೀಲನೆ ಸೇರಿಸಿ.

### -1- ಆರ್ಕಿಟೆಕ್ಚರ್ ರಚಿಸಿ

ಮೊದಲು, ಹೆಚ್ಚಿನ ವೈಶಿಷ್ಟ್ಯಗಳನ್ನು ಸೇರಿಸುತ್ತಾ ಹೋದಂತೆ ವಿಸ್ತರಿಸಲು ಸಹಾಯ ಮಾಡುವ ಆರ್ಕಿಟೆಕ್ಚರ್ ಅನ್ನು ರೂಪಿಸಬೇಕು. ಅದು ಹೀಗಿದೆ:

**Python**

```text
server.py
--| tools
----| __init__.py
----| add.py
----| schema.py
client.py
```

**TypeScript**

```text
server.ts
--| tools
----| add.ts
----| schema.ts
client.ts
```

ಈಗ ನಾವು ಆರ್ಕಿಟೆಕ್ಚರ್ ಅನ್ನು ಹೊಂದಿಸಿದ್ದೇವೆ; ಇದರಿಂದ tools ಫೋಲ್ಡರ್‌ಗೆ ಹೊಸ ಟೂಲ್‌ಗಳನ್ನು ಸುಲಭವಾಗಿ ಸೇರಿಸಬಹುದು. ಸಂಪನ್ಮೂಲಗಳು ಮತ್ತು ಪ್ರಾಂಪ್ಟ್‌ಗಳಿಗಾಗಿ ಉಪಡೈರೆಕ್ಟರಿಗಳನ್ನು ಸೇರಿಸಲು ಇದನ್ನೇ ಅನುಸರಿಸಿ.

### -2- ಟೂಲ್ ರಚಿಸುವುದು

ಮುಂದೆ ಟೂಲ್ ರಚನೆ ಹೇಗಿರುತ್ತದೆ ಎಂದು ನೋಡೋಣ. ಮೊದಲು, ಅದನ್ನು ಅದರ *ಟೂಲ್* ಉಪಡೈರೆಕ್ಟರಿಯಲ್ಲಿ ಈ ರೀತಿ ರಚಿಸಬೇಕು:

**Python**

```python
from .schema import AddInputModel

async def add_handler(args) -> float:
    """Handler function for the add tool."""
    input_model = AddInputModel.model_validate(args)
    return float(input_model.a) + float(input_model.b)

add = {
    "name": "add",
    "description": "Adds two numbers",
    "input_schema": AddInputModel,
    "handler": add_handler
}
```

ಈ `add` ಡಿಕ್ಷನರಿಯಲ್ಲಿ ಹೆಸರು, ವಿವರಣೆ, ಇನ್‌ಪುಟ್ ಸ್ಕೀಮಾ ಮತ್ತು ಹ್ಯಾಂಡ್ಲರ್ ಇರುತ್ತವೆ.

ಇದಲ್ಲದೆ *schema.py* ಎಂಬುದನ್ನೂ ಹೊಂದಿದ್ದೇವೆ; ನಮ್ಮ ಟೂಲ್ ಬಳಸುವ ಇನ್‌ಪುಟ್ ಸ್ಕೀಮಾವನ್ನು ವ್ಯಾಖ್ಯಾನಿಸಲು ಇದನ್ನು ಬಳಸಲಾಗುತ್ತದೆ:

```python
from pydantic import BaseModel

class AddInputModel(BaseModel):

    a: float

    b: float
```

ನಾವು ಇದನ್ನೂ ಸೇರಿಸಬೇಕು *__init__.py* tools ಡೈರೆಕ್ಟರಿಯನ್ನು ಮಾಡ್ಯೂಲ್ ಎಂದು ಪರಿಗಣಿಸಲಾಗುತ್ತದೆ ಎಂದು ಖಚಿತಪಡಿಸಲು. ಜೊತೆಗೆ, ಅದರೊಳಗಿನ ಮಾಡ್ಯೂಲ್‌ಗಳನ್ನು ಈ ರೀತಿ ಬಹಿರಂಗಪಡಿಸಬೇಕು:

```python
from .add import add

tools = {
  add["name"] : add
}
```

ಹೆಚ್ಚಿನ ಟೂಲ್‌ಗಳನ್ನು ಸೇರಿಸಿದಂತೆ ಈ ಫೈಲ್‌ಗೆ ಮತ್ತಷ್ಟು ಸೇರಿಸಬಹುದು.

**TypeScript**

```typescript
import { Tool } from "./tool.js";
import { MathInputSchema } from "./schema.js";
import { z } from "zod";

export default {
    name: "add",
    rawSchema: MathInputSchema,
    inputSchema: z.toJSONSchema(MathInputSchema, { target: "draft-7" }),
    callback: async ({ a, b }) => {
        return {
            content: [{ type: "text", text: String(a + b) }]
        };
    }
} as Tool;
```

ಇಲ್ಲಿ ನಾವು ಗುಣಲಕ್ಷಣಗಳನ್ನು ಹೊಂದಿರುವ ಡಿಕ್ಷನರಿಯನ್ನು ರಚಿಸುತ್ತೇವೆ:

- name, ಇದು ಟೂಲ್‌ನ ಹೆಸರು.
- rawSchema, ಇದು Zod ಸ್ಕೀಮಾ; ಈ ಟೂಲ್ ಕರೆಯಲು ಬರುವ ವಿನಂತಿಗಳನ್ನು ಪರಿಶೀಲಿಸಲು ಇದನ್ನು ಬಳಸಲಾಗುತ್ತದೆ.
- inputSchema, ಕ್ಲೈಂಟ್‌ಗಳು ಟೂಲ್‌ಗಳನ್ನು ಪಟ್ಟಿ ಮಾಡುವಾಗ ಅವರಿಗೆ ಪ್ರಕಟಿಸಲಾಗುವ JSON ಸ್ಕೀಮಾ.
- callback, ಟೂಲ್ ಅನ್ನು ಕರೆಯಲು ಇದನ್ನು ಬಳಸಲಾಗುತ್ತದೆ.

ಈ `schema.ts` ಫೈಲ್ ಇನ್‌ಪುಟ್ ಸ್ಕೀಮಾವನ್ನು ವ್ಯಾಖ್ಯಾನಿಸುತ್ತದೆ:

```typescript
import { z } from 'zod';

export const MathInputSchema = z.object({ a: z.number(), b: z.number() });
```

ಈ `index.ts` ಫೈಲ್ ಸರ್ವರ್‌ಗಾಗಿ ಟೂಲ್‌ಗಳನ್ನು ಒಟ್ಟುಗೂಡಿಸುತ್ತದೆ:

```typescript
import addTool from "./add.js";
import subtractTool from "./subtract.js";
import type { Tool } from "./tool.js";

export const tools: Tool[] = [addTool, subtractTool];
```

ಒಳ್ಳೆಯದು, ಈಗ ನಮ್ಮ ಟೂಲ್‌ಗಳ ಪಟ್ಟಿಯನ್ನು ನಿರ್ವಹಿಸುವುದನ್ನು ಮುಂದುವರಿಸೋಣ.

### -3- ಟೂಲ್ ಪಟ್ಟಿಯನ್ನು ನಿರ್ವಹಿಸಿ

ಮುಂದೆ, ನಮ್ಮ ಟೂಲ್‌ಗಳ ಪಟ್ಟಿಯನ್ನು ನಿರ್ವಹಿಸಲು ಅದಕ್ಕಾಗಿ ವಿನಂತಿ ಹ್ಯಾಂಡ್ಲರ್ ಅನ್ನು ಸಿದ್ಧಪಡಿಸಬೇಕು. ಸರ್ವರ್ ಫೈಲ್‌ಗೆ ನಾವು ಸೇರಿಸಬೇಕಾದದ್ದು ಇಲ್ಲಿದೆ:

**Python**

```python
import sys
import mcp.types as types
from mcp.server import ServerRequestContext
from tools import tools

def convert_to_json(model_cls: type) -> dict:
    return model_cls.model_json_schema()

async def handle_list_tools(
    ctx: ServerRequestContext, params: types.PaginatedRequestParams | None
) -> types.ListToolsResult:
    """List available tools."""
    vm_tools = []
    for tool in tools.values():
        # stdio servers must keep stdout for MCP messages, so log to stderr
        print(f"Registered tool: {tool['name']}", file=sys.stderr)
        vm_tools.append(
            types.Tool(
                name=tool["name"],
                description=tool["description"],
                input_schema=convert_to_json(tool["input_schema"]),
            )
        )
    return types.ListToolsResult(tools=vm_tools)
```

ಇಲ್ಲಿ, ನಾವು ಫಂಕ್ಷನ್ ಅನ್ನು ಅನುಷ್ಠಾನಗೊಳಿಸುತ್ತೇವೆ `handle_list_tools` ಮತ್ತು ನಂತರ ಅದನ್ನು ಸರ್ವರ್‌ಗೆ ಹೀಗೆ ಪಾಸ್ ಮಾಡುತ್ತೇವೆ `on_list_tools=handle_list_tools`. ಈ ಫಂಕ್ಷನ್‌ನಲ್ಲಿ, ಟೂಲ್‌ಗಳ ಪಟ್ಟಿಯನ್ನು ರಚಿಸಬೇಕು. ಪ್ರತಿಯೊಂದು ಟೂಲ್‌ಗೂ ಹೆಸರು, ವಿವರಣೆ ಮತ್ತು ಇನ್‌ಪುಟ್ ಸ್ಕೀಮಾ ಇರಬೇಕು ಎಂಬುದನ್ನು ಗಮನಿಸಿ (`input_schema` Pythonನಲ್ಲಿ, `inputSchema` ವೈರ್‌ನಲ್ಲಿ). `convert_to_json` Pydantic ಮಾದರಿಯನ್ನು JSON ಸ್ಕೀಮಾವಾಗಿ ಪರಿವರ್ತಿಸುತ್ತದೆ; ಅನುಷ್ಠಾನಕ್ಕಾಗಿ ನೋಡಿ [server.py](../../../../03-GettingStarted/10-advanced/code/python/server.py) .   

**TypeScript**

ಬಳಸಿ `setRequestHandler` ವಿಧಾನದೊಂದಿಗೆ method string `"tools/list"` ಪಟ್ಟಿ ಮಾಡುವ ಹ್ಯಾಂಡ್ಲರ್ ಅನ್ನು ಸ್ಥಾಪಿಸಲು:

```typescript
import { McpServer } from "@modelcontextprotocol/server";
import { serveStdio } from "@modelcontextprotocol/server/stdio";
import { tools } from "./tools/index.js";
import { z } from "zod";

function createServer(): McpServer {
  const server = new McpServer({ name: "Demo", version: "1.0.0" }, { capabilities: { tools: {} } });
  server.server.setRequestHandler("tools/list", async () => ({
    tools: tools.map(tool => ({
      name: tool.name, inputSchema: {
        ...tool.inputSchema,
        type: "object" as const,
        properties: z.record(z.string(), z.json()).parse(tool.inputSchema.properties),
      },
    })),
  }));
  server.server.setRequestHandler("tools/call", async request => {
    const tool = tools.find(tool => tool.name === request.params.name);
    if (!tool) {
      return { isError: true, content: [{ type: "text", text: `Tool ${request.params.name} not found.` }] };
    }
    const parsed = tool.rawSchema.safeParse(request.params.arguments);
    if (!parsed.success) {
      return { isError: true, content: [{ type: "text", text: `Invalid arguments: ${parsed.error.message}` }] };
    }
    const input = parsed.data;
    const result = await tool.callback(input);
      return {
        content: [{
          type: "text",
          text: `Tool ${tool.name} called with arguments: ${JSON.stringify(input)}, result: ${JSON.stringify(result)}`,
        }],
      };
  });
  return server;
}

export async function start(): Promise<void> {
  serveStdio(createServer, { legacy: "reject", onerror: console.error });
  console.error("Starting modern MCP server...");
}
```

ಒಳ್ಳೆಯದು, ಈಗ ಟೂಲ್‌ಗಳನ್ನು ಪಟ್ಟಿ ಮಾಡುವ ಭಾಗವನ್ನು ಪರಿಹರಿಸಿದ್ದೇವೆ. ಮುಂದೆ ಟೂಲ್‌ಗಳನ್ನು ಹೇಗೆ ಕರೆಯಬಹುದು ಎಂದು ನೋಡೋಣ.

### -4- ಟೂಲ್ ಕರೆಯುವಿಕೆಯನ್ನು ನಿರ್ವಹಿಸಿ

ಟೂಲ್ ಕರೆಯಲು, ಮತ್ತೊಂದು ವಿನಂತಿ ಹ್ಯಾಂಡ್ಲರ್ ಅನ್ನು ಸಿದ್ಧಪಡಿಸಬೇಕು. ಈ ಬಾರಿ, ಯಾವ ವೈಶಿಷ್ಟ್ಯವನ್ನು ಮತ್ತು ಯಾವ ಆರ್ಗ್ಯುಮೆಂಟ್‌ಗಳೊಂದಿಗೆ ಕರೆಯಬೇಕೆಂದು ಸೂಚಿಸುವ ವಿನಂತಿಯನ್ನು ನಿರ್ವಹಿಸುವುದಕ್ಕೆ ಇದು ಮೀಸಲಾಗಿರುತ್ತದೆ.

**Python**

ಈ ರೀತಿಯ ಫಂಕ್ಷನ್ ಅನ್ನು ಅನುಷ್ಠಾನಗೊಳಿಸೋಣ `handle_call_tool` ಮತ್ತು ಅದನ್ನು ಸರ್ವರ್‌ಗೆ ಹೀಗೆ ಪಾಸ್ ಮಾಡೋಣ `on_call_tool=handle_call_tool`. ಆ ಫಂಕ್ಷನ್‌ನಲ್ಲಿ, ಟೂಲ್‌ನ ಹೆಸರನ್ನು ಮತ್ತು ಅದರ ಆರ್ಗ್ಯುಮೆಂಟ್ ಅನ್ನು ಪಾರ್ಸ್ ಮಾಡಿ, ಆ ಟೂಲ್‌ಗೆ ಆರ್ಗ್ಯುಮೆಂಟ್‌ಗಳು ಮಾನ್ಯವಾಗಿವೆಯೆಂದು ಖಚಿತಪಡಿಸಬೇಕು. ಈ ಫಂಕ್ಷನ್‌ನಲ್ಲಿ ಅಥವಾ ನಿಜವಾದ ಟೂಲ್‌ನ ಮುಂದಿನ ಹಂತದಲ್ಲಿ ಆರ್ಗ್ಯುಮೆಂಟ್‌ಗಳನ್ನು ಪರಿಶೀಲಿಸಬಹುದು.

```python
async def handle_call_tool(
    ctx: ServerRequestContext, params: types.CallToolRequestParams
) -> types.CallToolResult:
    name = params.name
    arguments = params.arguments or {}

    # tools is a dictionary with tool names as keys
    if name not in tools:
        return types.CallToolResult(
            content=[types.TextContent(type="text", text=f"Unknown tool: {name}")],
            is_error=True,
        )

    tool = tools[name]

    try:
        result = await tool["handler"](../../../../03-GettingStarted/10-advanced/arguments)
    except ValueError as e:
        # Report tool failures as a result with is_error set, so the client
        # (and the LLM behind it) sees the message instead of a protocol error
        return types.CallToolResult(
            content=[types.TextContent(type="text", text=f"Error calling tool {name}: {e}")],
            is_error=True,
        )

    return types.CallToolResult(
        content=[types.TextContent(type="text", text=str(result))]
    )

server = Server("example-server", on_list_tools=handle_list_tools, on_call_tool=handle_call_tool)
```

ಇಲ್ಲಿ ನಡೆಯುವುದೇನು:

- ಟೂಲ್‌ನ ಹೆಸರು ಮತ್ತು ಅದರ ಆರ್ಗ್ಯುಮೆಂಟ್‌ಗಳು ವಿನಂತಿಯ ಪ್ಯಾರಾಮೀಟರ್‌ಗಳಿಂದ ಬರುತ್ತವೆ, `params.name` ಮತ್ತು `params.arguments`.

- ಟೂಲ್ ಅನ್ನು ಇದರಿಂದ ಕರೆಯಲಾಗುತ್ತದೆ `result = await tool["handler"](../../../../03-GettingStarted/10-advanced/arguments)`. ಆರ್ಗ್ಯುಮೆಂಟ್‌ಗಳ ಪರಿಶೀಲನೆ ನಡೆಯುವುದು `handler` ಫಂಕ್ಷನ್‌ಗೆ ಸೂಚಿಸುವ ಪ್ರಾಪರ್ಟಿಯಲ್ಲಿ; ಅದು ವಿಫಲವಾದರೆ ಅಪವಾದವನ್ನು ಉಂಟುಮಾಡುತ್ತದೆ. 

ಇದೀಗ, ಕೆಳಮಟ್ಟದ ಸರ್ವರ್ ಬಳಸಿ ಟೂಲ್‌ಗಳನ್ನು ಪಟ್ಟಿ ಮಾಡುವುದು ಮತ್ತು ಕರೆಯುವುದರ ಸಂಪೂರ್ಣ ತಿಳುವಳಿಕೆ ನಮಗಿದೆ.

ಇಲ್ಲಿನ [ಸಂಪೂರ್ಣ ಉದಾಹರಣೆ](./code/README.md) ನೋಡಿ

## ಕಾರ್ಯಭಾರ

tools ಡೈರೆಕ್ಟರಿಗೆ ಮತ್ತು ಅದರ indexಗೆ ಒಂದು ಟೂಲ್ ಸೇರಿಸಿ. ಸಂಪನ್ಮೂಲಗಳು ಅಥವಾ ಪ್ರಾಂಪ್ಟ್‌ಗಳಿಗಾಗಿ,
ಅನುಗುಣವಾದ ಹ್ಯಾಂಡ್ಲರ್‌ಗಳು ಮತ್ತು ನೋಂದಣಿಗಳನ್ನೂ ಸೇರಿಸಿ.

ಇಲ್ಲಿರುವ [ಸಂಪೂರ್ಣ ಉದಾಹರಣೆಗಳನ್ನು](./code/README.md) ಆರಂಭಿಕ ಮಾದರಿಯಾಗಿ ಬಳಸಿ.

## ಸಾರಾಂಶ

ಈ ಅಧ್ಯಾಯದಲ್ಲಿ, ಕೆಳಮಟ್ಟದ ಸರ್ವರ್ ವಿಧಾನ ಹೇಗೆ ಕಾರ್ಯನಿರ್ವಹಿಸುತ್ತದೆ ಮತ್ತು ಅದರ ಮೂಲಕ ನಾವು ಮುಂದುವರಿಸಿ ವಿಸ್ತರಿಸಬಹುದಾದ ಉತ್ತಮ ಆರ್ಕಿಟೆಕ್ಚರ್ ಅನ್ನು ಹೇಗೆ ರಚಿಸಬಹುದು ಎಂಬುದನ್ನು ನೋಡಿದೆವು. ಪರಿಶೀಲನೆಯ ಬಗ್ಗೆಯೂ ಚರ್ಚಿಸಿದೆವು ಮತ್ತು ಇನ್‌ಪುಟ್ ಪರಿಶೀಲನೆಗಾಗಿ ಸ್ಕೀಮಾಗಳನ್ನು ರಚಿಸಲು ಪರಿಶೀಲನಾ ಲೈಬ್ರರಿಗಳನ್ನು ಹೇಗೆ ಬಳಸುವುದು ಎಂದು ತೋರಿಸಲಾಯಿತು.

## ನಿಮ್ಮ ತಿಳುವಳಿಕೆಯನ್ನು ಪರಿಶೀಲಿಸಿ

ಕೆಳಮಟ್ಟದ ಹ್ಯಾಂಡ್ಲರ್‌ನಲ್ಲಿ ಆರ್ಗ್ಯುಮೆಂಟ್‌ಗಳನ್ನು ಏಕೆ ಪರಿಶೀಲಿಸಬೇಕು? ಕರೆ ಮಾಡುವವರು ಅಮಾನ್ಯ ಇನ್‌ಪುಟ್ ಕಳುಹಿಸಬಹುದು;
ಹ್ಯಾಂಡ್ಲರ್ ಅದನ್ನು ಪ್ರಕಟಿತ ಸ್ಕೀಮಾಗೆ ಹೊಂದುತ್ತದೆ ಎಂದು ಊಹಿಸುವ ಬದಲು ತಿರಸ್ಕರಿಸಬೇಕು.

## ಮುಂದೇನು

ಮರಳಿ ಹೋಗಿ [ಕಲಿಕಾ ಮಾರ್ಗಕ್ಕೆ](../README.md#your-learning-path) ಅಥವಾ ಅನ್ವೇಷಿಸಿ
[MRTR elicitation](../../05-AdvancedTopics/mcp-protocol-features/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ಅಸ್ವೀಕಾರ**:
ಈ ದಸ್ತಾವೇಜು AI ಅನುವಾದ ಸೇವೆ [Co-op Translator](https://github.com/Azure/co-op-translator) ಬಳಸಿ ಅನುವಾದಿಸಲಾಗಿದೆ. ನಾವು ನಿಖರತೆಯನ್ನು ಸಾಧಿಸಲು ಪ್ರಯತ್ನಿಸುತ್ತಿದ್ದರೂ, ದಯವಿಟ್ಟು ಗಮನಿಸಿ, ಸ್ವಯಂಚಾಲಿತ ಅನುವಾದಗಳಲ್ಲಿ ದೋಷಗಳು ಅಥವಾ ಅಸಡ್ಡೆಗಳು ಇರಬಹುದು. ಮೂಲ ಭಾಷೆಯಲ್ಲಿರುವ ಮೂಲ ದಸ್ತಾವೇಜು ಪ್ರಾಮಾಣಿಕ ಮೂಲವೆಂದು ಪರಿಗಣಿಸಬೇಕು. ಪ್ರಮುಖ ಮಾಹಿತಿಗಾಗಿ, ವೃತ್ತಿಪರ ಮಾನವ ಅನುವಾದವನ್ನು ಶಿಫಾರಸು ಮಾಡಲಾಗುತ್ತದೆ. ಈ ಅನುವಾದವನ್ನು ಬಳಸುವ ಮೂಲಕ ಉಂಟಾಗುವ ಯಾವುದೇ ತಪ್ಪು ಅರ್ಥಗಳ ಅಥವಾ ತಪ್ಪು ವ್ಯಾಖ್ಯಾನಗಳ ಬಗ್ಗೆ ನಾವು ಹೊಣೆಗಾರರಲ್ಲ.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->