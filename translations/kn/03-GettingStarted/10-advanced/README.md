# ಸುಧಾರಿತ ಸರ್ವರ್ ಬಳಕೆ

ಈ ಪಾಠವು [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**ಹಂತ:** ಸುಧಾರಿತ; ಐಚ್ಛಿಕ. **ಯೋಜಿತ ಸಮಯ:** 60–120 ನಿಮಿಷಗಳು, ಇದರಲ್ಲಿ
ಸೆಟಪ್ ಸೇರಿಲ್ಲ. **ಪೂರ್ವಾಪೇಕ್ಷೆ:** ಇದರಲ್ಲಿನ ಸರ್ವರ್ ಅನ್ನು ನಿರ್ಮಿಸಿ ಪರೀಕ್ಷಿಸಿ
[ಮೂಲ ಕಲಿಕಾ ಹಾದಿ](../README.md#your-learning-path).

**ಐಚ್ಛಿಕ ಹಾದಿ:** ಇಲ್ಲಿಂದ [ಕಲಿಕಾ ಹಾದಿಯನ್ನು](../README.md#your-learning-path);
ನಂತರ ಅದಕ್ಕೆ ಹಿಂತಿರುಗಿ ಅಥವಾ ಅನ್ವೇಷಿಸಿ
[MRTR elicitation](../../05-AdvancedTopics/mcp-protocol-features/README.md).

## ನೀವು ಏನು ಕಲಿಯುವಿರಿ

ಉನ್ನತ-ಮಟ್ಟದ ನೋಂದಣಿಯನ್ನು ಕಡಿಮೆ-ಮಟ್ಟದ ಹ್ಯಾಂಡ್ಲರ್‌ಗಳೊಂದಿಗೆ ಹೋಲಿಸಿ, ಉಪಕರಣದ
ಆರ್ಗ್ಯುಮೆಂಟ್‌ಗಳನ್ನು Pydantic ಅಥವಾ Zod ಬಳಸಿ ಪರಿಶೀಲಿಸಿ.

ಕೆಳಗಿನ ಕೋಡ್ ತುಣುಕುಗಳು ಅನುಷ್ಠಾನದ ಪ್ರತ್ಯೇಕ ಭಾಗಗಳನ್ನು ತೋರಿಸುತ್ತವೆ.
ಸಂಪೂರ್ಣ ಸೆಟಪ್ ಮತ್ತು ಕಾರ್ಯಗತಗೊಳಿಸಬಹುದಾದ ಉದಾಹರಣೆಗಳಿಗಾಗಿ, ಆಯ್ಕೆಮಾಡಿ
[Python ಅಥವಾ TypeScript ಮಾರ್ಗದರ್ಶಿಯನ್ನು](./code/README.md).

MCP SDKಯಲ್ಲಿ ಎರಡು ವಿಭಿನ್ನ ರೀತಿಯ ಸರ್ವರ್‌ಗಳಿವೆ: ಸಾಮಾನ್ಯ ಸರ್ವರ್ ಮತ್ತು ಕಡಿಮೆ-ಮಟ್ಟದ ಸರ್ವರ್. ಸಾಮಾನ್ಯವಾಗಿ, ವೈಶಿಷ್ಟ್ಯಗಳನ್ನು ಸೇರಿಸಲು ನಿಯಮಿತ ಸರ್ವರ್ ಅನ್ನು ಬಳಸುತ್ತೀರಿ. ಆದರೆ ಕೆಲವು ಸಂದರ್ಭಗಳಲ್ಲಿ, ಈ ರೀತಿಯ ಕಡಿಮೆ-ಮಟ್ಟದ ಸರ್ವರ್ ಅನ್ನು ಬಳಸಲು ನೀವು ಬಯಸಬಹುದು:

- ಉತ್ತಮ ಆರ್ಕಿಟೆಕ್ಚರ್. ನಿಯಮಿತ ಸರ್ವರ್ ಮತ್ತು ಕಡಿಮೆ-ಮಟ್ಟದ ಸರ್ವರ್ ಎರಡನ್ನೂ ಬಳಸಿಕೊಂಡು ಸ್ವಚ್ಛವಾದ ಆರ್ಕಿಟೆಕ್ಚರ್ ರಚಿಸಲು ಸಾಧ್ಯವಿದೆ; ಆದರೆ ಕಡಿಮೆ-ಮಟ್ಟದ ಸರ್ವರ್‌ನೊಂದಿಗೆ ಇದು ಸ್ವಲ್ಪ ಸುಲಭ ಎಂದು ವಾದಿಸಬಹುದು.
- ಪ್ರೋಟೋಕಾಲ್ ನಿಯಂತ್ರಣ. ಕಡಿಮೆ-ಮಟ್ಟದ ಸರ್ವರ್ ಟೈಪ್ ಮಾಡಲಾದ ವಿನಂತಿ ಹ್ಯಾಂಡ್ಲರ್‌ಗಳನ್ನು
  ನೇರವಾಗಿ ಒದಗಿಸುತ್ತದೆ. ಕ್ಲೈಂಟ್-ಮಾಲೀಕತ್ವದ ಮಾದರಿ ಕರೆಗಳಿಗಾಗಿ, ಬಳಸಿ
  [ನೇರ-ಪ್ರೊವೈಡರ್ LLM ಕ್ಲೈಂಟ್‌ಗಳನ್ನು](../03-llm-client/README.md), ಬಳಕೆಯಿಂದ ತೆಗೆದುಹಾಕಲಾದ
  ಸ್ಯಾಂಪ್ಲಿಂಗ್. ಸೂಕ್ಷ್ಮವಲ್ಲದ ಬಳಕೆದಾರರ ಇನ್‌ಪುಟ್‌ಗಾಗಿ, ಬಳಸಿ
  [MRTR elicitation](../../05-AdvancedTopics/mcp-protocol-features/README.md).

## ನಿಯಮಿತ ಸರ್ವರ್ ವಿರುದ್ಧ ಕಡಿಮೆ-ಮಟ್ಟದ ಸರ್ವರ್

ನಿಯಮಿತ ಸರ್ವರ್ ಬಳಸಿ MCP ಸರ್ವರ್ ರಚಿಸುವುದು ಹೀಗೆ ಕಾಣುತ್ತದೆ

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

ಇಲ್ಲಿ ಮುಖ್ಯ ಅಂಶವೆಂದರೆ, ಸರ್ವರ್‌ನಲ್ಲಿ ಇರಬೇಕೆಂದು ನೀವು ಬಯಸುವ ಪ್ರತಿಯೊಂದು ಉಪಕರಣ, ಸಂಪನ್ಮೂಲ ಅಥವಾ ಪ್ರಾಂಪ್ಟ್ ಅನ್ನು ಸ್ಪಷ್ಟವಾಗಿ ಸೇರಿಸುತ್ತೀರಿ. ಅದರಲ್ಲಿ ಯಾವುದೇ ತಪ್ಪಿಲ್ಲ.  

### ಕಡಿಮೆ-ಮಟ್ಟದ ಸರ್ವರ್ ವಿಧಾನ

ಕಡಿಮೆ-ಮಟ್ಟದ ವಿಧಾನದಲ್ಲಿ, ನೀವು ಪ್ರೋಟೋಕಾಲ್ ವಿಧಾನಗಳನ್ನು ನೇರವಾಗಿ ನಿರ್ವಹಿಸುತ್ತೀರಿ. ಈ ಉದಾಹರಣೆಯಲ್ಲಿನ
ಉಪಕರಣಗಳಿಗಾಗಿ, ಎರಡು ಹ್ಯಾಂಡ್ಲರ್‌ಗಳನ್ನು ವ್ಯಾಖ್ಯಾನಿಸಿ:

- ಎಲ್ಲಾ ಉಪಕರಣಗಳನ್ನು ಪಟ್ಟಿ ಮಾಡುವುದು. ಉಪಕರಣಗಳನ್ನು ಪಟ್ಟಿ ಮಾಡುವ ಎಲ್ಲಾ ಪ್ರಯತ್ನಗಳಿಗೆ ಒಂದು ಫಂಕ್ಷನ್ ಜವಾಬ್ದಾರಿಯಾಗಿರುತ್ತದೆ.
- ಎಲ್ಲಾ ಉಪಕರಣಗಳನ್ನು ಕರೆಯುವುದು. ಇಲ್ಲಿಯೂ, ಉಪಕರಣಕ್ಕೆ ಮಾಡುವ ಕರೆಗಳನ್ನು ಒಂದೇ ಫಂಕ್ಷನ್ ನಿರ್ವಹಿಸುತ್ತದೆ

ಇದರಿಂದ ಕಡಿಮೆ ಕೆಲಸವಾಗಬಹುದು ಎಂದು ತೋರುತ್ತಿದೆಯೇ? ಹಾಗಾದರೆ, ಉಪಕರಣವನ್ನು ನೋಂದಾಯಿಸುವ ಬದಲು, ಎಲ್ಲಾ ಉಪಕರಣಗಳನ್ನು ಪಟ್ಟಿ ಮಾಡುವಾಗ ಅದನ್ನು ಪಟ್ಟಿಮಾಡಲಾಗಿದೆ ಮತ್ತು ಉಪಕರಣವನ್ನು ಕರೆಯಲು ಬರುವ ವಿನಂತಿಯ ವೇಳೆ ಅದನ್ನು ಕರೆಯಲಾಗಿದೆ ಎಂಬುದನ್ನು ಖಚಿತಪಡಿಸಿಕೊಳ್ಳಬೇಕು. 

ಈಗ ಕೋಡ್ ಹೇಗಿದೆ ಎಂದು ನೋಡೋಣ:

**Python:** SDK 2.xನಲ್ಲಿ (`mcp>=2.3.0,<3`), ಅಸಿಂಕ್ರೊನಸ್ ಹ್ಯಾಂಡ್ಲರ್‌ಗಳನ್ನು ಇದಕ್ಕೆ ರವಾನಿಸಿ
`Server` ಕನ್‌ಸ್ಟ್ರಕ್ಟರ್. ಪ್ರತಿಯೊಂದೂ ವಿನಂತಿಯ ಸಂದರ್ಭ ಮತ್ತು ಟೈಪ್ ಮಾಡಲಾದ ಪ್ಯಾರಾಮೀಟರ್‌ಗಳನ್ನು ಪಡೆಯುತ್ತದೆ
ಮತ್ತು ಪೂರ್ಣ ಫಲಿತಾಂಶದ ಆಬ್ಜೆಕ್ಟ್ ಅನ್ನು ಹಿಂತಿರುಗಿಸುತ್ತದೆ. ಈ ಅಭ್ಯಾಸವು ತೋರಿಸುವುದು
[ಪಟ್ಟಿ ಮಾಡುವ ಹ್ಯಾಂಡ್ಲರ್](#-3--handle-tool-listing).

ದಿ [TypeScript ಪಟ್ಟಿ ಮಾಡುವ ಹ್ಯಾಂಡ್ಲರ್](#-3--handle-tool-listing) ಅದೇ
ಅಭ್ಯಾಸದಲ್ಲಿ ಕಾಣಿಸಿಕೊಳ್ಳುತ್ತದೆ.

ಈ ಹ್ಯಾಂಡ್ಲರ್‌ಗಳು ಉಪಕರಣದ ವ್ಯಾಖ್ಯಾನಗಳನ್ನು ಹಿಂತಿರುಗಿಸುತ್ತವೆ. ಪ್ರತಿಯೊಂದು ಉಪಕರಣಕ್ಕೂ ಹೆಸರು ಮತ್ತು ಇನ್‌ಪುಟ್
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

ಉಪಕರಣಗಳನ್ನು ಕರೆಯುವುದಕ್ಕೂ ಇದೇ ವಿಧಾನವೇ—ಯಾವುದೇ ಉಪಕರಣವನ್ನು ಕರೆಯಲು ಒಂದೇ ಹ್ಯಾಂಡ್ಲರ್ ಇದೆಯೇ? ಹೌದು, ನಿಖರವಾಗಿ. ಅದಕ್ಕೆ ಬೇಕಾದ ಕೋಡ್ ಇಲ್ಲಿದೆ:

**Python:** ನೋಡಿ [ಕರೆ ಮಾಡುವ ಹ್ಯಾಂಡ್ಲರ್ ಅನ್ನು](#-4--handle-calling-a-tool) ಅಭ್ಯಾಸದಲ್ಲಿ.
ಇದು ಹೆಸರಿಸಲಾದ ಉಪಕರಣವನ್ನು ಆಯ್ಕೆಮಾಡಿ, ಅದರ ಆರ್ಗ್ಯುಮೆಂಟ್‌ಗಳನ್ನು ಪರಿಶೀಲಿಸಿ, ಉಪಕರಣದ ಫಲಿತಾಂಶವನ್ನು ಹಿಂತಿರುಗಿಸುತ್ತದೆ.

ದಿ [TypeScript ಉದಾಹರಣೆಯಲ್ಲಿ](#-3--handle-tool-listing) ಎರಡೂ ಹ್ಯಾಂಡ್ಲರ್‌ಗಳಿವೆ: ಅದು
ಹೆಸರಿಸಲಾದ ಉಪಕರಣವನ್ನು ಹುಡುಕಿ, ಆರ್ಗ್ಯುಮೆಂಟ್‌ಗಳನ್ನು ಪರಿಶೀಲಿಸಿ, ಅದರ callback ಅನ್ನು ಕರೆಯುತ್ತದೆ.

## ಪರಿಶೀಲನೆಯೊಂದಿಗೆ ವಿಧಾನವನ್ನು ಸುಧಾರಿಸುವುದು

ಉಪಕರಣದ ಹ್ಯಾಂಡ್ಲರ್‌ಗಳು ತಮಗೆ ಸಿಗುವ ಆರ್ಗ್ಯುಮೆಂಟ್‌ಗಳನ್ನು ಪರಿಶೀಲಿಸಬೇಕು. ಈ ಉದಾಹರಣೆಯಲ್ಲಿ Python
Pydantic ಅನ್ನು ಮತ್ತು TypeScript Zod ಅನ್ನು ಬಳಸುತ್ತದೆ. ಇದರ ಉದ್ದೇಶ:

- ವೈಶಿಷ್ಟ್ಯವನ್ನು ರಚಿಸುವ ಲಾಜಿಕ್ ಅನ್ನು (ಉಪಕರಣ, ಸಂಪನ್ಮೂಲ ಅಥವಾ ಪ್ರಾಂಪ್ಟ್) ಅದರ ಮೀಸಲಾದ ಫೋಲ್ಡರ್‌ಗೆ ಸ್ಥಳಾಂತರಿಸುವುದು.
- ಉದಾಹರಣೆಗೆ, ಉಪಕರಣವನ್ನು ಕರೆಯಲು ಕೇಳುವ ಒಳಬರುವ ವಿನಂತಿಯನ್ನು ಪರಿಶೀಲಿಸುವ ವಿಧಾನವನ್ನು ಸೇರಿಸುವುದು.

### ವೈಶಿಷ್ಟ್ಯವನ್ನು ರಚಿಸಿ

ವೈಶಿಷ್ಟ್ಯಗಳಿಗೆ ಬೇರೆಬೇರೆ ಅಗತ್ಯ ಕ್ಷೇತ್ರಗಳಿರುತ್ತವೆ. ಈ [ಉಪಕರಣದ ಅಭ್ಯಾಸವು](#-2--creating-a-tool)
ಒಂದು `add` ಉಪಕರಣ ಮತ್ತು ಅದರ ಇನ್‌ಪುಟ್ ಸ್ಕೀಮಾವನ್ನು ವ್ಯಾಖ್ಯಾನಿಸುತ್ತದೆ. Python ಹ್ಯಾಂಡ್ಲರ್ ಅದರ
ಆರ್ಗ್ಯುಮೆಂಟ್‌ಗಳನ್ನು Pydantic ಮೂಲಕ ಪರಿಶೀಲಿಸುತ್ತದೆ; ಪರಿಶೀಲನಾ ದೋಷವನ್ನು ಕ್ಲೈಂಟ್‌ಗೆ
ಕರೆ ಮಾಡುವ ಹ್ಯಾಂಡ್ಲರ್ ವರದಿ ಮಾಡುತ್ತದೆ.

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

ದಿ [TypeScript ಕರೆ ಮಾಡುವ ಹ್ಯಾಂಡ್ಲರ್](#-3--handle-tool-listing) ಒಳಬರುವ ಆರ್ಗ್ಯುಮೆಂಟ್‌ಗಳನ್ನು ಅದರ
callback ಅನ್ನು ಕರೆಯುವ ಮೊದಲು ಉಪಕರಣದ Zod ಸ್ಕೀಮಾದೊಂದಿಗೆ ಪಾರ್ಸ್ ಮಾಡುತ್ತದೆ. ಇದರಿಂದ ಪರಿಶೀಲನೆ ಮತ್ತು ಉಪಕರಣದ ಲಾಜಿಕ್ ಸರ್ವರ್‌ನ ವಿನಂತಿ ಹ್ಯಾಂಡ್ಲರ್‌ಗಳಿಂದ ಪ್ರತ್ಯೇಕವಾಗುತ್ತವೆ.
ಇದು ಪರಿಶೀಲನೆ ಮತ್ತು ಉಪಕರಣದ ಲಾಜಿಕ್ ಅನ್ನು ಸರ್ವರ್‌ನ ವಿನಂತಿ ಹ್ಯಾಂಡ್ಲರ್‌ಗಳಿಂದ ಪ್ರತ್ಯೇಕಿಸುತ್ತದೆ.

## ಅಭ್ಯಾಸ: ಕಡಿಮೆ-ಮಟ್ಟದ ಸರ್ವರ್ ರಚಿಸುವುದು

ಈ ಅಭ್ಯಾಸದಲ್ಲಿ ನಾವು ಈ ಕೆಳಗಿನವುಗಳನ್ನು ಮಾಡುತ್ತೇವೆ:

1. ಉಪಕರಣಗಳ ಪಟ್ಟಿ ಮಾಡುವುದನ್ನೂ ಅವುಗಳನ್ನು ಕರೆಯುವುದನ್ನೂ ನಿರ್ವಹಿಸುವ ಕಡಿಮೆ-ಮಟ್ಟದ ಸರ್ವರ್ ರಚಿಸಿ.
1. ಮುಂದೆ ವಿಸ್ತರಿಸಬಹುದಾದ ಆರ್ಕಿಟೆಕ್ಚರ್ ಅನ್ನು ಅನುಷ್ಠಾನಗೊಳಿಸಿ.
1. ಉಪಕರಣದ ಕರೆಗಳನ್ನು ಸರಿಯಾಗಿ ಪರಿಶೀಲಿಸಲಾಗಿದೆಯೆಂದು ಖಚಿತಪಡಿಸಲು ಪರಿಶೀಲನೆಯನ್ನು ಸೇರಿಸಿ.

### -1- ಆರ್ಕಿಟೆಕ್ಚರ್ ರಚಿಸಿ

ಮೊದಲು, ಹೆಚ್ಚಿನ ವೈಶಿಷ್ಟ್ಯಗಳನ್ನು ಸೇರಿಸಿದಂತೆ ವಿಸ್ತರಿಸಲು ನೆರವಾಗುವ ಆರ್ಕಿಟೆಕ್ಚರ್ ಅನ್ನು ರೂಪಿಸಬೇಕು. ಅದು ಹೀಗಿದೆ:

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

ಈಗ ನಾವು ಆರ್ಕಿಟೆಕ್ಚರ್ ಅನ್ನು ಹೊಂದಿಸಿದ್ದೇವೆ; ಇದರಿಂದ tools ಫೋಲ್ಡರ್‌ಗೆ ಹೊಸ ಉಪಕರಣಗಳನ್ನು ಸುಲಭವಾಗಿ ಸೇರಿಸಬಹುದು. ಸಂಪನ್ಮೂಲಗಳು ಮತ್ತು ಪ್ರಾಂಪ್ಟ್‌ಗಳಿಗಾಗಿ ಉಪಡೈರೆಕ್ಟರಿಗಳನ್ನು ಸೇರಿಸಲು ಇದನ್ನು ಅನುಸರಿಸಬಹುದು.

### -2- ಉಪಕರಣವನ್ನು ರಚಿಸುವುದು

ಮುಂದೆ ಉಪಕರಣವನ್ನು ಹೇಗೆ ರಚಿಸುತ್ತೇವೆಂದು ನೋಡೋಣ. ಮೊದಲು, ಅದನ್ನು ಅದರ *tool* ಉಪಡೈರೆಕ್ಟರಿಯಲ್ಲಿ ಹೀಗೆ ರಚಿಸಬೇಕು:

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

ದಿ `add` ಡಿಕ್ಷನರಿಯಲ್ಲಿ ಹೆಸರು, ವಿವರಣೆ, ಇನ್‌ಪುಟ್ ಸ್ಕೀಮಾ ಮತ್ತು ಹ್ಯಾಂಡ್ಲರ್ ಇರುತ್ತವೆ.

ಇದೂ ಇದೆ *schema.py* ಇದನ್ನು ನಮ್ಮ ಉಪಕರಣ ಬಳಸುವ ಇನ್‌ಪುಟ್ ಸ್ಕೀಮಾವನ್ನು ವ್ಯಾಖ್ಯಾನಿಸಲು ಬಳಸಲಾಗುತ್ತದೆ:

```python
from pydantic import BaseModel

class AddInputModel(BaseModel):

    a: float

    b: float
```

ನಾವು ಇದನ್ನೂ ಭರ್ತಿ ಮಾಡಬೇಕು *__init__.py* ಉಪಕರಣಗಳ ಡೈರೆಕ್ಟರಿಯನ್ನು ಮಾಡ್ಯೂಲ್ ಎಂದು ಪರಿಗಣಿಸಲಾಗುವುದನ್ನು ಖಚಿತಪಡಿಸಲು. ಜೊತೆಗೆ, ಅದರೊಳಗಿನ ಮಾಡ್ಯೂಲ್‌ಗಳನ್ನು ಹೀಗೆ ಲಭ್ಯಗೊಳಿಸಬೇಕು:

```python
from .add import add

tools = {
  add["name"] : add
}
```

ಹೆಚ್ಚಿನ ಉಪಕರಣಗಳನ್ನು ಸೇರಿಸುವಂತೆ ಈ ಫೈಲ್‌ಗೆ ಇನ್ನಷ್ಟು ವಿಷಯಗಳನ್ನು ಸೇರಿಸಬಹುದು.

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

- name, ಇದು ಉಪಕರಣದ ಹೆಸರು.
- rawSchema, ಇದು Zod ಸ್ಕೀಮಾ; ಈ ಉಪಕರಣವನ್ನು ಕರೆಯಲು ಬರುವ ವಿನಂತಿಗಳನ್ನು ಪರಿಶೀಲಿಸಲು ಇದನ್ನು ಬಳಸಲಾಗುತ್ತದೆ.
- inputSchema, ಕ್ಲೈಂಟ್‌ಗಳು ಉಪಕರಣಗಳನ್ನು ಪಟ್ಟಿ ಮಾಡುವಾಗ ಅವರಿಗೆ ತೋರಿಸಲಾಗುವ JSON ಸ್ಕೀಮಾ.
- callback, ಉಪಕರಣವನ್ನು ಕಾರ್ಯಗತಗೊಳಿಸಲು ಇದನ್ನು ಬಳಸಲಾಗುತ್ತದೆ.

ದಿ `schema.ts` ಫೈಲ್ ಇನ್‌ಪುಟ್ ಸ್ಕೀಮಾವನ್ನು ವ್ಯಾಖ್ಯಾನಿಸುತ್ತದೆ:

```typescript
import { z } from 'zod';

export const MathInputSchema = z.object({ a: z.number(), b: z.number() });
```

ದಿ `index.ts` ಫೈಲ್ ಸರ್ವರ್‌ಗಾಗಿ ಉಪಕರಣಗಳನ್ನು ಒಟ್ಟುಗೂಡಿಸುತ್ತದೆ:

```typescript
import addTool from "./add.js";
import subtractTool from "./subtract.js";
import type { Tool } from "./tool.js";

export const tools: Tool[] = [addTool, subtractTool];
```

ಅದ್ಭುತ, ಈಗ ನಮ್ಮ ಉಪಕರಣಗಳನ್ನು ಪಟ್ಟಿ ಮಾಡುವುದನ್ನು ಮುಂದುವರಿಸೋಣ.

### -3- ಉಪಕರಣಗಳ ಪಟ್ಟಿಯನ್ನು ನಿರ್ವಹಿಸಿ

ಮುಂದೆ, ನಮ್ಮ ಉಪಕರಣಗಳನ್ನು ಪಟ್ಟಿ ಮಾಡುವುದನ್ನು ನಿರ್ವಹಿಸಲು, ಅದಕ್ಕಾಗಿ ವಿನಂತಿ ಹ್ಯಾಂಡ್ಲರ್ ಅನ್ನು ಹೊಂದಿಸಬೇಕು. ನಮ್ಮ ಸರ್ವರ್ ಫೈಲ್‌ಗೆ ಸೇರಿಸಬೇಕಾದದ್ದು ಇಲ್ಲಿದೆ:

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

ಇಲ್ಲಿ, ನಾವು ಫಂಕ್ಷನ್ ಅನ್ನು ಅನುಷ್ಠಾನಗೊಳಿಸುತ್ತೇವೆ `handle_list_tools` ನಂತರ ಅದನ್ನು ಸರ್ವರ್‌ಗೆ ಹೀಗೆ ರವಾನಿಸುತ್ತೇವೆ `on_list_tools=handle_list_tools`. ಈ ಫಂಕ್ಷನ್‌ನಲ್ಲಿ, ನಾವು ಉಪಕರಣಗಳ ಪಟ್ಟಿಯನ್ನು ರಚಿಸಬೇಕು. ಪ್ರತಿಯೊಂದು ಉಪಕರಣಕ್ಕೂ ಹೆಸರು, ವಿವರಣೆ ಮತ್ತು ಇನ್‌ಪುಟ್ ಸ್ಕೀಮಾ ಇರಬೇಕೆಂಬುದನ್ನು ಗಮನಿಸಿ (`input_schema` Pythonನಲ್ಲಿ, `inputSchema` ವೈರ್‌ನಲ್ಲಿ). `convert_to_json` Pydantic ಮಾದರಿಯನ್ನು JSON ಸ್ಕೀಮಾವಾಗಿ ಪರಿವರ್ತಿಸುತ್ತದೆ; ಅದರ ಅನುಷ್ಠಾನಕ್ಕಾಗಿ ನೋಡಿ [server.py](../../../../03-GettingStarted/10-advanced/code/python/server.py) .   

**TypeScript**

ಬಳಸಿ `setRequestHandler` ವಿಧಾನ ಸ್ಟ್ರಿಂಗ್‌ನೊಂದಿಗೆ `"tools/list"` ಪಟ್ಟಿ ಮಾಡುವ ಹ್ಯಾಂಡ್ಲರ್ ಅನ್ನು ಸ್ಥಾಪಿಸಲು:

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

ಅದ್ಭುತ, ಈಗ ಉಪಕರಣಗಳನ್ನು ಪಟ್ಟಿ ಮಾಡುವ ಭಾಗವನ್ನು ಪರಿಹರಿಸಿದ್ದೇವೆ. ಮುಂದೆ ಉಪಕರಣಗಳನ್ನು ಹೇಗೆ ಕರೆಯಬಹುದು ಎಂದು ನೋಡೋಣ.

### -4- ಉಪಕರಣದ ಕರೆಯನ್ನು ನಿರ್ವಹಿಸಿ

ಉಪಕರಣವನ್ನು ಕರೆಯಲು, ಮತ್ತೊಂದು ವಿನಂತಿ ಹ್ಯಾಂಡ್ಲರ್ ಅನ್ನು ಹೊಂದಿಸಬೇಕು. ಈ ಬಾರಿ ಯಾವ ವೈಶಿಷ್ಟ್ಯವನ್ನು, ಯಾವ ಆರ್ಗ್ಯುಮೆಂಟ್‌ಗಳೊಂದಿಗೆ ಕರೆಯಬೇಕೆಂದು ಸೂಚಿಸುವ ವಿನಂತಿಯನ್ನು ನಿರ್ವಹಿಸುವುದಕ್ಕೆ ಇದು ಮೀಸಲಾಗಿರುತ್ತದೆ.

**Python**

ಇದರಂತಿರುವ ಫಂಕ್ಷನ್ ಅನ್ನು ಅನುಷ್ಠಾನಗೊಳಿಸೋಣ `handle_call_tool` ಮತ್ತು ಅದನ್ನು ಸರ್ವರ್‌ಗೆ ಹೀಗೆ ರವಾನಿಸೋಣ `on_call_tool=handle_call_tool`. ಆ ಫಂಕ್ಷನ್‌ನಲ್ಲಿ, ಉಪಕರಣದ ಹೆಸರನ್ನು ಮತ್ತು ಅದರ ಆರ್ಗ್ಯುಮೆಂಟ್‌ಗಳನ್ನು ಹೊರತೆಗೆಯಬೇಕು; ಜೊತೆಗೆ, ಸಂಬಂಧಿತ ಉಪಕರಣಕ್ಕೆ ಆ ಆರ್ಗ್ಯುಮೆಂಟ್‌ಗಳು ಮಾನ್ಯವಾಗಿವೆಯೇ ಎಂದು ಖಚಿತಪಡಿಸಬೇಕು. ಆರ್ಗ್ಯುಮೆಂಟ್‌ಗಳನ್ನು ಈ ಫಂಕ್ಷನ್‌ನಲ್ಲಿ ಅಥವಾ ನಂತರ ನಿಜವಾದ ಉಪಕರಣದಲ್ಲಿಯೇ ಪರಿಶೀಲಿಸಬಹುದು.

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

ಇಲ್ಲಿ ನಡೆಯುವ ಪ್ರಕ್ರಿಯೆ ಹೀಗಿದೆ:

- ಉಪಕರಣದ ಹೆಸರು ಮತ್ತು ಅದರ ಆರ್ಗ್ಯುಮೆಂಟ್‌ಗಳು ವಿನಂತಿಯ ಪ್ಯಾರಾಮೀಟರ್‌ಗಳಿಂದ ಬರುತ್ತವೆ, `params.name` ಮತ್ತು `params.arguments`.

- ಉಪಕರಣವನ್ನು ಇದರ ಮೂಲಕ ಕರೆಯಲಾಗುತ್ತದೆ `result = await tool["handler"](../../../../03-GettingStarted/10-advanced/arguments)`. ಆರ್ಗ್ಯುಮೆಂಟ್‌ಗಳ ಪರಿಶೀಲನೆ ಈ `handler` ಗುಣಲಕ್ಷಣದಲ್ಲಿ ನಡೆಯುತ್ತದೆ; ಇದು ಫಂಕ್ಷನ್‌ಗೆ ಸೂಚಿಸುತ್ತದೆ. ಅದು ವಿಫಲವಾದರೆ, ವಿನಾಯಿತಿ ಎಸೆಯುತ್ತದೆ. 

ಇದೀಗ, ಕಡಿಮೆ-ಮಟ್ಟದ ಸರ್ವರ್ ಬಳಸಿ ಉಪಕರಣಗಳನ್ನು ಪಟ್ಟಿ ಮಾಡುವ ಮತ್ತು ಕರೆಯುವ ಸಂಪೂರ್ಣ ತಿಳುವಳಿಕೆ ನಮಗಿದೆ.

ನೋಡಿ [ಸಂಪೂರ್ಣ ಉದಾಹರಣೆಯನ್ನು](./code/README.md) ಇಲ್ಲಿ

## ಕಾರ್ಯಯೋಜನೆ

tools ಡೈರೆಕ್ಟರಿಗೆ ಮತ್ತು ಅದರ ಇಂಡೆಕ್ಸ್‌ಗೆ ಒಂದು ಉಪಕರಣವನ್ನು ಸೇರಿಸಿ. ಸಂಪನ್ಮೂಲಗಳು ಅಥವಾ ಪ್ರಾಂಪ್ಟ್‌ಗಳಿಗಾಗಿ,
ಅನುಗುಣವಾದ ಹ್ಯಾಂಡ್ಲರ್‌ಗಳು ಮತ್ತು ನೋಂದಣಿಗಳನ್ನೂ ಸೇರಿಸಿ.

ಬಳಸಿ [ಸಂಪೂರ್ಣ ಉದಾಹರಣೆಗಳನ್ನು](./code/README.md) ಆರಂಭಿಕ ಆಧಾರವಾಗಿ.

## ಸಾರಾಂಶ

ಈ ಅಧ್ಯಾಯದಲ್ಲಿ, ಕಡಿಮೆ-ಮಟ್ಟದ ಸರ್ವರ್ ವಿಧಾನ ಹೇಗೆ ಕಾರ್ಯನಿರ್ವಹಿಸುತ್ತದೆ ಮತ್ತು ಮುಂದುವರಿಸಿ ನಿರ್ಮಿಸಬಹುದಾದ ಉತ್ತಮ ಆರ್ಕಿಟೆಕ್ಚರ್ ರಚಿಸಲು ಅದು ಹೇಗೆ ನೆರವಾಗುತ್ತದೆ ಎಂಬುದನ್ನು ನೋಡಿದೆವು. ಪರಿಶೀಲನೆಯ ಬಗ್ಗೆಯೂ ಚರ್ಚಿಸಿ, ಇನ್‌ಪುಟ್ ಪರಿಶೀಲನೆಗಾಗಿ ಸ್ಕೀಮಾಗಳನ್ನು ರಚಿಸಲು ಪರಿಶೀಲನಾ ಲೈಬ್ರರಿಗಳನ್ನು ಹೇಗೆ ಬಳಸಬೇಕೆಂದು ತೋರಿಸಿದೆವು.

## ನಿಮ್ಮ ತಿಳುವಳಿಕೆಯನ್ನು ಪರೀಕ್ಷಿಸಿ

ಕಡಿಮೆ-ಮಟ್ಟದ ಹ್ಯಾಂಡ್ಲರ್‌ನಲ್ಲಿ ಆರ್ಗ್ಯುಮೆಂಟ್‌ಗಳನ್ನು ಏಕೆ ಪರಿಶೀಲಿಸಬೇಕು? ಕರೆ ಮಾಡುವವರು ಅಮಾನ್ಯ ಇನ್‌ಪುಟ್ ಕಳುಹಿಸಬಹುದು;
ಅದು ಜಾಹೀರಾತು ಮಾಡಲಾದ ಸ್ಕೀಮಾಗೆ ಹೊಂದಿಕೆಯಾಗುತ್ತದೆ ಎಂದು ಊಹಿಸುವ ಬದಲು, ಹ್ಯಾಂಡ್ಲರ್ ಅದನ್ನು ತಿರಸ್ಕರಿಸಬೇಕು.

## ಮುಂದೇನು

ಹಿಂತಿರುಗಿ [ಕಲಿಕಾ ಹಾದಿಗೆ](../README.md#your-learning-path) ಅಥವಾ ಅನ್ವೇಷಿಸಿ
[MRTR elicitation](../../05-AdvancedTopics/mcp-protocol-features/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ಅಸ್ವೀಕಾರ**:
ಈ ದಸ್ತಾವೇಜು AI ಅನುವಾದ ಸೇವೆ [Co-op Translator](https://github.com/Azure/co-op-translator) ಬಳಸಿ ಅನುವಾದಿಸಲಾಗಿದೆ. ನಾವು ನಿಖರತೆಯನ್ನು ಸಾಧಿಸಲು ಪ್ರಯತ್ನಿಸುತ್ತಿದ್ದರೂ, ದಯವಿಟ್ಟು ಗಮನಿಸಿ, ಸ್ವಯಂಚಾಲಿತ ಅನುವಾದಗಳಲ್ಲಿ ದೋಷಗಳು ಅಥವಾ ಅಸಡ್ಡೆಗಳು ಇರಬಹುದು. ಮೂಲ ಭಾಷೆಯಲ್ಲಿರುವ ಮೂಲ ದಸ್ತಾವೇಜು ಪ್ರಾಮಾಣಿಕ ಮೂಲವೆಂದು ಪರಿಗಣಿಸಬೇಕು. ಪ್ರಮುಖ ಮಾಹಿತಿಗಾಗಿ, ವೃತ್ತಿಪರ ಮಾನವ ಅನುವಾದವನ್ನು ಶಿಫಾರಸು ಮಾಡಲಾಗುತ್ತದೆ. ಈ ಅನುವಾದವನ್ನು ಬಳಸುವ ಮೂಲಕ ಉಂಟಾಗುವ ಯಾವುದೇ ತಪ್ಪು ಅರ್ಥಗಳ ಅಥವಾ ತಪ್ಪು ವ್ಯಾಖ್ಯಾನಗಳ ಬಗ್ಗೆ ನಾವು ಹೊಣೆಗಾರರಲ್ಲ.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->