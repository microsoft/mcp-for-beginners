# ਉੱਨਤ ਸਰਵਰ ਵਰਤੋਂ

ਇਹ ਪਾਠ ਇਸ ਲਈ ਹੈ [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**ਪੱਧਰ:** ਉੱਨਤ; ਵਿਕਲਪਿਕ। **ਅੰਦਾਜ਼ਨ ਸਮਾਂ:** 60–120 ਮਿੰਟ, ਇਸ ਨੂੰ ਛੱਡ ਕੇ
ਸੈੱਟਅੱਪ। **ਪੂਰਵ-ਲੋੜ:** ਵਿੱਚ ਸਰਵਰ ਬਣਾਓ ਅਤੇ ਜਾਂਚੋ
[ਮੁੱਖ ਸਿੱਖਣ ਮਾਰਗ](../README.md#your-learning-path).

**ਵਿਕਲਪਿਕ ਮਾਰਗ:** ਇਸ ਤੋਂ [ਸਿੱਖਣ ਮਾਰਗ](../README.md#your-learning-path);
ਫਿਰ ਇਸ ’ਤੇ ਵਾਪਸ ਆਓ ਜਾਂ ਖੋਜੋ
[MRTR elicitation](../../05-AdvancedTopics/mcp-protocol-features/README.md).

## ਤੁਸੀਂ ਕੀ ਸਿੱਖੋਗੇ

ਉੱਚ-ਪੱਧਰੀ ਰਜਿਸਟ੍ਰੇਸ਼ਨ ਦੀ ਤੁਲਨਾ ਲੋ-ਲੇਵਲ ਹੈਂਡਲਰਾਂ ਨਾਲ ਕਰੋ ਅਤੇ ਟੂਲ ਦੇ
ਆਰਗੂਮੈਂਟਾਂ ਦੀ Pydantic ਜਾਂ Zod ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਜਾਂਚ ਕਰੋ।

ਹੇਠਾਂ ਦਿੱਤੇ ਕੋਡ ਦੇ ਟੁਕੜੇ ਲਾਗੂਕਰਨ ਦੇ ਵੱਖ-ਵੱਖ ਹਿੱਸਿਆਂ ਨੂੰ ਦਰਸਾਉਂਦੇ ਹਨ।
ਪੂਰੇ ਸੈੱਟਅੱਪ ਅਤੇ ਚਲਾਉਣਯੋਗ ਉਦਾਹਰਨਾਂ ਲਈ, ਚੁਣੋ
[Python ਜਾਂ TypeScript ਗਾਈਡ](./code/README.md).

MCP SDK ਵਿੱਚ ਦੋ ਵੱਖ-ਵੱਖ ਕਿਸਮਾਂ ਦੇ ਸਰਵਰ ਉਪਲਬਧ ਹਨ: ਤੁਹਾਡਾ ਆਮ ਸਰਵਰ ਅਤੇ ਲੋ-ਲੇਵਲ ਸਰਵਰ। ਆਮ ਤੌਰ ’ਤੇ, ਤੁਸੀਂ ਇਸ ਵਿੱਚ ਵਿਸ਼ੇਸ਼ਤਾਵਾਂ ਜੋੜਨ ਲਈ ਨਿਯਮਤ ਸਰਵਰ ਵਰਤੋਗੇ। ਹਾਲਾਂਕਿ, ਕੁਝ ਮਾਮਲਿਆਂ ਵਿੱਚ ਤੁਸੀਂ ਲੋ-ਲੇਵਲ ਸਰਵਰ ’ਤੇ ਨਿਰਭਰ ਕਰਨਾ ਚਾਹੋਗੇ, ਜਿਵੇਂ ਕਿ:

- ਬਿਹਤਰ ਆਰਕੀਟੈਕਚਰ। ਨਿਯਮਤ ਸਰਵਰ ਅਤੇ ਲੋ-ਲੇਵਲ ਸਰਵਰ ਦੋਵਾਂ ਨਾਲ ਇੱਕ ਸਾਫ਼-ਸੁਥਰਾ ਆਰਕੀਟੈਕਚਰ ਬਣਾਉਣਾ ਸੰਭਵ ਹੈ, ਪਰ ਇਹ ਦਲੀਲ ਦਿੱਤੀ ਜਾ ਸਕਦੀ ਹੈ ਕਿ ਲੋ-ਲੇਵਲ ਸਰਵਰ ਨਾਲ ਇਹ ਥੋੜ੍ਹਾ ਆਸਾਨ ਹੈ।
- ਪ੍ਰੋਟੋਕੋਲ ’ਤੇ ਨਿਯੰਤਰਣ। ਲੋ-ਲੇਵਲ ਸਰਵਰ ਟਾਈਪ ਕੀਤੇ ਬੇਨਤੀ ਹੈਂਡਲਰਾਂ ਨੂੰ
  ਸਿੱਧੇ ਉਪਲਬਧ ਕਰਵਾਉਂਦਾ ਹੈ। ਕਲਾਇੰਟ ਦੀ ਮਾਲਕੀ ਵਾਲੀਆਂ ਮਾਡਲ ਕਾਲਾਂ ਲਈ, ਵਰਤੋ
  [direct-provider LLM clients](../03-llm-client/README.md), ਨਾ ਕਿ ਪੁਰਾਣੇ ਹੋ ਚੁੱਕੇ
  ਸੈਂਪਲਿੰਗ। ਗੈਰ-ਸੰਵੇਦਨਸ਼ੀਲ ਉਪਭੋਗਤਾ ਇਨਪੁੱਟ ਲਈ, ਵਰਤੋ
  [MRTR elicitation](../../05-AdvancedTopics/mcp-protocol-features/README.md).

## ਨਿਯਮਤ ਸਰਵਰ ਬਨਾਮ ਲੋ-ਲੇਵਲ ਸਰਵਰ

ਨਿਯਮਤ ਸਰਵਰ ਨਾਲ MCP ਸਰਵਰ ਬਣਾਉਣਾ ਇਸ ਤਰ੍ਹਾਂ ਦਿਖਾਈ ਦਿੰਦਾ ਹੈ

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

ਮੁੱਖ ਗੱਲ ਇਹ ਹੈ ਕਿ ਤੁਸੀਂ ਸਪਸ਼ਟ ਤੌਰ ’ਤੇ ਹਰੇਕ ਟੂਲ, ਸਰੋਤ ਜਾਂ ਪ੍ਰੌਂਪਟ ਜੋੜਦੇ ਹੋ ਜੋ ਤੁਸੀਂ ਸਰਵਰ ਵਿੱਚ ਚਾਹੁੰਦੇ ਹੋ। ਇਸ ਵਿੱਚ ਕੋਈ ਬੁਰਾਈ ਨਹੀਂ ਹੈ।  

### ਲੋ-ਲੇਵਲ ਸਰਵਰ ਪਹੁੰਚ

ਲੋ-ਲੇਵਲ ਪਹੁੰਚ ਨਾਲ, ਤੁਸੀਂ ਪ੍ਰੋਟੋਕੋਲ ਵਿਧੀਆਂ ਨੂੰ ਸਿੱਧੇ ਸੰਭਾਲਦੇ ਹੋ। ਇਸ ਉਦਾਹਰਨ ਦੇ
ਟੂਲਾਂ ਲਈ, ਦੋ ਹੈਂਡਲਰ ਪਰਿਭਾਸ਼ਿਤ ਕਰੋ:

- ਸਾਰੇ ਟੂਲਾਂ ਦੀ ਸੂਚੀ ਬਣਾਉਣਾ। ਇੱਕ ਫੰਕਸ਼ਨ ਸਾਰੇ ਟੂਲਾਂ ਦੀ ਸੂਚੀ ਮੰਗਣ ਦੀਆਂ ਕੋਸ਼ਿਸ਼ਾਂ ਲਈ ਜ਼ਿੰਮੇਵਾਰ ਹੋਵੇਗਾ।
- ਸਾਰੇ ਟੂਲਾਂ ਨੂੰ ਕਾਲ ਕਰਨਾ ਸੰਭਾਲੋ। ਇੱਥੇ ਵੀ, ਟੂਲ ਨੂੰ ਕਾਲ ਕਰਨ ਦੀਆਂ ਬੇਨਤੀਆਂ ਸਿਰਫ਼ ਇੱਕ ਫੰਕਸ਼ਨ ਸੰਭਾਲਦਾ ਹੈ

ਇਹ ਸੁਣਨ ਵਿੱਚ ਸੰਭਵ ਤੌਰ ’ਤੇ ਘੱਟ ਕੰਮ ਲੱਗਦਾ ਹੈ, ਹੈ ਨਾ? ਤਾਂ ਟੂਲ ਰਜਿਸਟਰ ਕਰਨ ਦੀ ਬਜਾਏ, ਮੈਨੂੰ ਸਿਰਫ਼ ਇਹ ਯਕੀਨੀ ਬਣਾਉਣਾ ਹੈ ਕਿ ਸਾਰੇ ਟੂਲਾਂ ਦੀ ਸੂਚੀ ਬਣਾਉਂਦੇ ਸਮੇਂ ਇਹ ਟੂਲ ਸੂਚੀਬੱਧ ਹੋਵੇ ਅਤੇ ਟੂਲ ਕਾਲ ਕਰਨ ਦੀ ਬੇਨਤੀ ਆਉਣ ’ਤੇ ਇਸ ਨੂੰ ਕਾਲ ਕੀਤਾ ਜਾਵੇ। 

ਆਓ ਵੇਖੀਏ ਕਿ ਹੁਣ ਕੋਡ ਕਿਹੋ ਜਿਹਾ ਦਿਖਦਾ ਹੈ:

**Python:** SDK 2.x ਵਿੱਚ (`mcp>=2.3.0,<3`), async ਹੈਂਡਲਰਾਂ ਨੂੰ
`Server` ਕਨਸਟਰਕਟਰ ਵਿੱਚ ਦਿਓ। ਹਰ ਇੱਕ ਨੂੰ ਬੇਨਤੀ ਸੰਦਰਭ ਅਤੇ ਟਾਈਪ ਕੀਤੇ ਪੈਰਾਮੀਟਰ ਮਿਲਦੇ ਹਨ
ਅਤੇ ਇੱਕ ਪੂਰਾ ਨਤੀਜਾ ਆਬਜੈਕਟ ਵਾਪਸ ਕਰਦਾ ਹੈ। ਅਭਿਆਸ ਵਿੱਚ ਦਿਖਾਇਆ ਗਿਆ ਹੈ
[ਸੂਚੀਬੱਧ ਕਰਨ ਵਾਲਾ ਹੈਂਡਲਰ](#-3--handle-tool-listing).

ਇਹ [TypeScript ਸੂਚੀਬੱਧ ਕਰਨ ਵਾਲਾ ਹੈਂਡਲਰ](#-3--handle-tool-listing) ਉਸੇ
ਅਭਿਆਸ ਵਿੱਚ ਆਉਂਦਾ ਹੈ।

ਇਹ ਹੈਂਡਲਰ ਟੂਲ ਪਰਿਭਾਸ਼ਾਵਾਂ ਵਾਪਸ ਕਰਦੇ ਹਨ। ਹਰ ਟੂਲ ਦਾ ਇੱਕ ਨਾਮ ਅਤੇ ਇਨਪੁੱਟ
ਸਕੀਮਾ ਹੁੰਦਾ ਹੈ; Python ਅਭਿਆਸ ਵਿੱਚ ਵੇਰਵਾ ਵੀ ਸ਼ਾਮਲ ਹੈ। ਪਰਿਭਾਸ਼ਾਵਾਂ ਨੂੰ
ਵੱਖਰੇ ਫੋਲਡਰ ਵਿੱਚ ਰੱਖਿਆ ਜਾ ਸਕਦਾ ਹੈ, ਉਦਾਹਰਨ ਲਈ:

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

ਬਹੁਤ ਵਧੀਆ, ਸਾਡਾ ਆਰਕੀਟੈਕਚਰ ਕਾਫ਼ੀ ਸਾਫ਼-ਸੁਥਰਾ ਬਣਾਇਆ ਜਾ ਸਕਦਾ ਹੈ।

ਟੂਲਾਂ ਨੂੰ ਕਾਲ ਕਰਨ ਬਾਰੇ ਕੀ? ਕੀ ਵਿਚਾਰ ਉਹੀ ਹੈ, ਇੱਕ ਹੈਂਡਲਰ ਨਾਲ ਕਿਸੇ ਵੀ ਟੂਲ ਨੂੰ ਕਾਲ ਕਰਨਾ? ਹਾਂ, ਬਿਲਕੁਲ। ਇਸ ਲਈ ਇਹ ਕੋਡ ਹੈ:

**Python:** ਵੇਖੋ [ਕਾਲ ਕਰਨ ਵਾਲਾ ਹੈਂਡਲਰ](#-4--handle-calling-a-tool) ਅਭਿਆਸ ਵਿੱਚ।
ਇਹ ਨਾਮਿਤ ਟੂਲ ਚੁਣਦਾ ਹੈ, ਇਸ ਦੇ ਆਰਗੂਮੈਂਟਾਂ ਦੀ ਜਾਂਚ ਕਰਦਾ ਹੈ ਅਤੇ ਟੂਲ ਦਾ ਨਤੀਜਾ ਵਾਪਸ ਕਰਦਾ ਹੈ।

ਇਹ [TypeScript ਉਦਾਹਰਨ](#-3--handle-tool-listing) ਦੋਵੇਂ ਹੈਂਡਲਰ ਸ਼ਾਮਲ ਕਰਦੀ ਹੈ: ਇਹ
ਨਾਮਿਤ ਟੂਲ ਲੱਭਦੀ ਹੈ, ਆਰਗੂਮੈਂਟਾਂ ਦੀ ਜਾਂਚ ਕਰਦੀ ਹੈ ਅਤੇ ਇਸ ਦੇ ਕਾਲਬੈਕ ਨੂੰ ਚਲਾਉਂਦੀ ਹੈ।

## ਜਾਂਚ ਨਾਲ ਪਹੁੰਚ ਨੂੰ ਬਿਹਤਰ ਬਣਾਉਣਾ

ਟੂਲ ਹੈਂਡਲਰਾਂ ਨੂੰ ਮਿਲਣ ਵਾਲੇ ਆਰਗੂਮੈਂਟਾਂ ਦੀ ਜਾਂਚ ਵੀ ਕਰਨੀ ਚਾਹੀਦੀ ਹੈ। Python ਇਸ ਉਦਾਹਰਨ ਵਿੱਚ
Pydantic ਵਰਤਦਾ ਹੈ ਅਤੇ TypeScript Zod ਵਰਤਦਾ ਹੈ। ਵਿਚਾਰ ਇਹ ਹੈ ਕਿ:

- ਵਿਸ਼ੇਸ਼ਤਾ ਬਣਾਉਣ ਵਾਲੀ ਤਰਕ-ਵਿਧੀ ਨੂੰ (ਟੂਲ, ਸਰੋਤ ਜਾਂ ਪ੍ਰੌਂਪਟ) ਦੇ ਸਮਰਪਿਤ ਫੋਲਡਰ ਵਿੱਚ ਰੱਖੋ।
- ਆਉਣ ਵਾਲੀ ਬੇਨਤੀ ਦੀ ਜਾਂਚ ਕਰਨ ਦਾ ਤਰੀਕਾ ਜੋੜੋ, ਮਿਸਾਲ ਵਜੋਂ ਟੂਲ ਕਾਲ ਕਰਨ ਦੀ ਬੇਨਤੀ।

### ਇੱਕ ਵਿਸ਼ੇਸ਼ਤਾ ਬਣਾਓ

ਵਿਸ਼ੇਸ਼ਤਾਵਾਂ ਲਈ ਵੱਖ-ਵੱਖ ਲੋੜੀਂਦੇ ਖੇਤਰ ਹੁੰਦੇ ਹਨ। [ਟੂਲ ਅਭਿਆਸ](#-2--creating-a-tool)
ਇੱਕ `add` ਟੂਲ ਅਤੇ ਇਸ ਦਾ ਇਨਪੁੱਟ ਸਕੀਮਾ ਪਰਿਭਾਸ਼ਿਤ ਕਰਦਾ ਹੈ। Python ਹੈਂਡਲਰ ਇਸ ਦੇ
ਆਰਗੂਮੈਂਟਾਂ ਦੀ Pydantic ਨਾਲ ਜਾਂਚ ਕਰਦਾ ਹੈ; ਜਾਂਚ ਦੀ ਗਲਤੀ ਕਲਾਇੰਟ ਨੂੰ
ਕਾਲ ਹੈਂਡਲਰ ਰਾਹੀਂ ਦੱਸੀ ਜਾਂਦੀ ਹੈ।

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

ਇਹ [TypeScript ਕਾਲ ਹੈਂਡਲਰ](#-3--handle-tool-listing) ਆਉਣ ਵਾਲੇ ਆਰਗੂਮੈਂਟਾਂ ਨੂੰ ਟੂਲ ਦੇ Zod ਸਕੀਮਾ ਨਾਲ ਪਾਰਸ ਕਰਦਾ ਹੈ, ਫਿਰ ਇਸ ਦੇ ਕਾਲਬੈਕ ਨੂੰ ਚਲਾਉਂਦਾ ਹੈ। ਇਸ ਨਾਲ
ਜਾਂਚ ਅਤੇ ਟੂਲ ਦੀ ਤਰਕ-ਵਿਧੀ ਸਰਵਰ ਦੇ ਬੇਨਤੀ ਹੈਂਡਲਰਾਂ ਤੋਂ
ਵੱਖ ਹੋ ਜਾਂਦੀ ਹੈ।

## ਅਭਿਆਸ: ਲੋ-ਲੇਵਲ ਸਰਵਰ ਬਣਾਉਣਾ

ਇਸ ਅਭਿਆਸ ਵਿੱਚ, ਅਸੀਂ ਇਹ ਕਰਾਂਗੇ:

1. ਟੂਲਾਂ ਦੀ ਸੂਚੀ ਬਣਾਉਣ ਅਤੇ ਉਨ੍ਹਾਂ ਨੂੰ ਕਾਲ ਕਰਨ ਵਾਲਾ ਲੋ-ਲੇਵਲ ਸਰਵਰ ਬਣਾਓ।
1. ਅਜਿਹਾ ਆਰਕੀਟੈਕਚਰ ਲਾਗੂ ਕਰੋ ਜਿਸ ਨੂੰ ਅੱਗੇ ਵਧਾਇਆ ਜਾ ਸਕੇ।
1. ਇਹ ਯਕੀਨੀ ਬਣਾਉਣ ਲਈ ਜਾਂਚ ਜੋੜੋ ਕਿ ਤੁਹਾਡੀਆਂ ਟੂਲ ਕਾਲਾਂ ਦੀ ਸਹੀ ਤਰ੍ਹਾਂ ਜਾਂਚ ਹੋਵੇ।

### -1- ਇੱਕ ਆਰਕੀਟੈਕਚਰ ਬਣਾਓ

ਸਭ ਤੋਂ ਪਹਿਲਾਂ ਸਾਨੂੰ ਅਜਿਹਾ ਆਰਕੀਟੈਕਚਰ ਬਣਾਉਣਾ ਹੈ ਜੋ ਹੋਰ ਵਿਸ਼ੇਸ਼ਤਾਵਾਂ ਜੋੜਦੇ ਸਮੇਂ ਵਧਾਇਆ ਜਾ ਸਕੇ। ਇਹ ਇਸ ਤਰ੍ਹਾਂ ਦਿਖਦਾ ਹੈ:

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

ਹੁਣ ਅਸੀਂ ਅਜਿਹਾ ਆਰਕੀਟੈਕਚਰ ਸਥਾਪਤ ਕਰ ਲਿਆ ਹੈ ਜੋ tools ਫੋਲਡਰ ਵਿੱਚ ਨਵੇਂ ਟੂਲ ਆਸਾਨੀ ਨਾਲ ਜੋੜਨਾ ਯਕੀਨੀ ਬਣਾਉਂਦਾ ਹੈ। ਸਰੋਤਾਂ ਅਤੇ ਪ੍ਰੌਂਪਟਾਂ ਲਈ ਉਪ-ਡਾਇਰੈਕਟਰੀਆਂ ਜੋੜਨ ਵਾਸਤੇ ਵੀ ਇਸ ਦੀ ਪਾਲਣਾ ਕਰੋ।

### -2- ਇੱਕ ਟੂਲ ਬਣਾਉਣਾ

ਆਓ ਹੁਣ ਵੇਖੀਏ ਕਿ ਟੂਲ ਬਣਾਉਣਾ ਕਿਹੋ ਜਿਹਾ ਹੁੰਦਾ ਹੈ। ਪਹਿਲਾਂ, ਇਸ ਨੂੰ ਇਸ ਦੀ *ਟੂਲ* ਉਪ-ਡਾਇਰੈਕਟਰੀ ਵਿੱਚ ਇਸ ਤਰ੍ਹਾਂ ਬਣਾਉਣਾ ਲੋੜੀਂਦਾ ਹੈ:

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

ਇਹ `add` ਡਿਕਸ਼ਨਰੀ ਵਿੱਚ ਨਾਮ, ਵੇਰਵਾ, ਇਨਪੁੱਟ ਸਕੀਮਾ ਅਤੇ ਹੈਂਡਲਰ ਹੁੰਦੇ ਹਨ।

ਇੱਕ ਹੋਰ ਫਾਈਲ *schema.py* ਹੈ, ਜਿਸ ਦੀ ਵਰਤੋਂ ਸਾਡੇ ਟੂਲ ਵੱਲੋਂ ਵਰਤੇ ਜਾਂਦੇ ਇਨਪੁੱਟ ਸਕੀਮਾ ਨੂੰ ਪਰਿਭਾਸ਼ਿਤ ਕਰਨ ਲਈ ਕੀਤੀ ਜਾਂਦੀ ਹੈ:

```python
from pydantic import BaseModel

class AddInputModel(BaseModel):

    a: float

    b: float
```

ਸਾਨੂੰ *__init__.py* ਨੂੰ ਵੀ ਭਰਨਾ ਪਵੇਗਾ ਤਾਂ ਜੋ tools ਡਾਇਰੈਕਟਰੀ ਨੂੰ ਇੱਕ ਮੋਡੀਊਲ ਮੰਨਿਆ ਜਾਵੇ। ਇਸ ਤੋਂ ਇਲਾਵਾ, ਸਾਨੂੰ ਇਸ ਦੇ ਅੰਦਰਲੇ ਮੋਡੀਊਲ ਇਸ ਤਰ੍ਹਾਂ ਉਪਲਬਧ ਕਰਵਾਉਣੇ ਪੈਣਗੇ:

```python
from .add import add

tools = {
  add["name"] : add
}
```

ਹੋਰ ਟੂਲ ਜੋੜਦੇ ਸਮੇਂ ਅਸੀਂ ਇਸ ਫਾਈਲ ਵਿੱਚ ਹੋਰ ਵੀ ਜੋੜ ਸਕਦੇ ਹਾਂ।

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

ਇੱਥੇ ਅਸੀਂ ਵਿਸ਼ੇਸ਼ਤਾਵਾਂ ਵਾਲੀ ਇੱਕ ਡਿਕਸ਼ਨਰੀ ਬਣਾਉਂਦੇ ਹਾਂ:

- name, ਟੂਲ ਦਾ ਨਾਮ ਹੈ।
- rawSchema, ਇਹ Zod ਸਕੀਮਾ ਹੈ, ਜਿਸ ਦੀ ਵਰਤੋਂ ਇਸ ਟੂਲ ਨੂੰ ਕਾਲ ਕਰਨ ਲਈ ਆਉਣ ਵਾਲੀਆਂ ਬੇਨਤੀਆਂ ਦੀ ਜਾਂਚ ਕਰਨ ਵਾਸਤੇ ਕੀਤੀ ਜਾਵੇਗੀ।
- inputSchema, ਟੂਲਾਂ ਦੀ ਸੂਚੀ ਬਣਾਉਂਦੇ ਸਮੇਂ ਕਲਾਇੰਟਾਂ ਨੂੰ ਦਿਖਾਇਆ ਜਾਣ ਵਾਲਾ JSON ਸਕੀਮਾ ਹੈ।
- callback, ਟੂਲ ਨੂੰ ਚਲਾਉਣ ਲਈ ਵਰਤਿਆ ਜਾਂਦਾ ਹੈ।

ਇਹ `schema.ts` ਫਾਈਲ ਇਨਪੁੱਟ ਸਕੀਮਾ ਪਰਿਭਾਸ਼ਿਤ ਕਰਦੀ ਹੈ:

```typescript
import { z } from 'zod';

export const MathInputSchema = z.object({ a: z.number(), b: z.number() });
```

ਇਹ `index.ts` ਫਾਈਲ ਸਰਵਰ ਲਈ ਟੂਲ ਇਕੱਠੇ ਕਰਦੀ ਹੈ:

```typescript
import addTool from "./add.js";
import subtractTool from "./subtract.js";
import type { Tool } from "./tool.js";

export const tools: Tool[] = [addTool, subtractTool];
```

ਵਧੀਆ, ਆਓ ਅੱਗੇ ਆਪਣੇ ਟੂਲਾਂ ਦੀ ਸੂਚੀ ਬਣਾਉਣ ਦਾ ਕੰਮ ਸੰਭਾਲੀਏ।

### -3- ਟੂਲਾਂ ਦੀ ਸੂਚੀ ਸੰਭਾਲੋ

ਅੱਗੇ, ਆਪਣੇ ਟੂਲਾਂ ਦੀ ਸੂਚੀ ਬਣਾਉਣ ਲਈ ਸਾਨੂੰ ਇੱਕ ਬੇਨਤੀ ਹੈਂਡਲਰ ਸਥਾਪਤ ਕਰਨਾ ਪਵੇਗਾ। ਸਰਵਰ ਫਾਈਲ ਵਿੱਚ ਸਾਨੂੰ ਇਹ ਜੋੜਨਾ ਹੈ:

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

ਇੱਥੇ, ਅਸੀਂ ਫੰਕਸ਼ਨ ਲਾਗੂ ਕਰਦੇ ਹਾਂ `handle_list_tools` ਅਤੇ ਬਾਅਦ ਵਿੱਚ ਇਸ ਨੂੰ ਸਰਵਰ ਵਿੱਚ ਇਸ ਤਰ੍ਹਾਂ ਦਿੰਦੇ ਹਾਂ `on_list_tools=handle_list_tools`. ਇਸ ਫੰਕਸ਼ਨ ਵਿੱਚ, ਸਾਨੂੰ ਟੂਲਾਂ ਦੀ ਇੱਕ ਸੂਚੀ ਤਿਆਰ ਕਰਨੀ ਪਵੇਗੀ। ਧਿਆਨ ਦਿਓ ਕਿ ਹਰੇਕ ਟੂਲ ਦਾ ਨਾਮ, ਵੇਰਵਾ ਅਤੇ ਇਨਪੁੱਟ ਸਕੀਮਾ ਹੋਣਾ ਲੋੜੀਂਦਾ ਹੈ (`input_schema` Python ਵਿੱਚ, `inputSchema` ਵਾਇਰ ’ਤੇ). `convert_to_json` Pydantic ਮਾਡਲ ਨੂੰ JSON ਸਕੀਮਾ ਵਿੱਚ ਬਦਲਦਾ ਹੈ; ਇਸ ਦੇ ਲਾਗੂਕਰਨ ਲਈ ਵੇਖੋ [server.py](../../../../03-GettingStarted/10-advanced/code/python/server.py) .   

**TypeScript**

ਵਰਤੋ `setRequestHandler` ਵਿਧੀ ਸਤਰ ਨਾਲ `"tools/list"` ਸੂਚੀਬੱਧ ਕਰਨ ਵਾਲਾ ਹੈਂਡਲਰ ਸਥਾਪਤ ਕਰਨ ਲਈ:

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

ਵਧੀਆ, ਹੁਣ ਅਸੀਂ ਟੂਲਾਂ ਦੀ ਸੂਚੀ ਬਣਾਉਣ ਵਾਲਾ ਹਿੱਸਾ ਹੱਲ ਕਰ ਲਿਆ ਹੈ। ਆਓ ਅੱਗੇ ਵੇਖੀਏ ਕਿ ਟੂਲਾਂ ਨੂੰ ਕਿਵੇਂ ਕਾਲ ਕੀਤਾ ਜਾ ਸਕਦਾ ਹੈ।

### -4- ਟੂਲ ਕਾਲ ਕਰਨਾ ਸੰਭਾਲੋ

ਟੂਲ ਕਾਲ ਕਰਨ ਲਈ, ਸਾਨੂੰ ਇੱਕ ਹੋਰ ਬੇਨਤੀ ਹੈਂਡਲਰ ਸਥਾਪਤ ਕਰਨਾ ਪਵੇਗਾ। ਇਸ ਵਾਰ ਇਹ ਉਸ ਬੇਨਤੀ ਨੂੰ ਸੰਭਾਲਣ ’ਤੇ ਕੇਂਦਰਿਤ ਹੋਵੇਗਾ ਜੋ ਦੱਸਦੀ ਹੈ ਕਿ ਕਿਹੜੀ ਵਿਸ਼ੇਸ਼ਤਾ ਅਤੇ ਕਿਹੜੇ ਆਰਗੂਮੈਂਟਾਂ ਨਾਲ ਕਾਲ ਕਰਨੀ ਹੈ।

**Python**

ਆਓ ਇਸ ਤਰ੍ਹਾਂ ਦਾ ਫੰਕਸ਼ਨ ਲਾਗੂ ਕਰੀਏ `handle_call_tool` ਅਤੇ ਇਸ ਨੂੰ ਸਰਵਰ ਵਿੱਚ ਇਸ ਤਰ੍ਹਾਂ ਦਈਏ `on_call_tool=handle_call_tool`. ਇਸ ਫੰਕਸ਼ਨ ਦੇ ਅੰਦਰ, ਸਾਨੂੰ ਟੂਲ ਦਾ ਨਾਮ ਅਤੇ ਇਸ ਦਾ ਆਰਗੂਮੈਂਟ ਕੱਢਣਾ ਹੋਵੇਗਾ ਅਤੇ ਯਕੀਨੀ ਬਣਾਉਣਾ ਹੋਵੇਗਾ ਕਿ ਉਸ ਟੂਲ ਲਈ ਆਰਗੂਮੈਂਟ ਵੈਧ ਹਨ। ਅਸੀਂ ਇਸ ਫੰਕਸ਼ਨ ਵਿੱਚ ਜਾਂ ਅਸਲ ਟੂਲ ਵਿੱਚ ਅੱਗੇ ਜਾ ਕੇ ਆਰਗੂਮੈਂਟਾਂ ਦੀ ਜਾਂਚ ਕਰ ਸਕਦੇ ਹਾਂ।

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

ਇੱਥੇ ਕੀ ਹੁੰਦਾ ਹੈ:

- ਟੂਲ ਦਾ ਨਾਮ ਅਤੇ ਇਸ ਦੇ ਆਰਗੂਮੈਂਟ ਬੇਨਤੀ ਪੈਰਾਮੀਟਰਾਂ ਤੋਂ ਮਿਲਦੇ ਹਨ, `params.name` ਅਤੇ `params.arguments`.

- ਟੂਲ ਨੂੰ ਇਸ ਨਾਲ ਕਾਲ ਕੀਤਾ ਜਾਂਦਾ ਹੈ `result = await tool["handler"](../../../../03-GettingStarted/10-advanced/arguments)`. ਆਰਗੂਮੈਂਟਾਂ ਦੀ ਜਾਂਚ `handler` ਵਿਸ਼ੇਸ਼ਤਾ ਵਿੱਚ ਹੁੰਦੀ ਹੈ, ਜੋ ਇੱਕ ਫੰਕਸ਼ਨ ਵੱਲ ਇਸ਼ਾਰਾ ਕਰਦੀ ਹੈ। ਜਾਂਚ ਅਸਫਲ ਹੋਣ ’ਤੇ ਇਹ ਇੱਕ ਅਪਵਾਦ ਪੈਦਾ ਕਰੇਗੀ। 

ਲਓ ਜੀ, ਹੁਣ ਸਾਨੂੰ ਲੋ-ਲੇਵਲ ਸਰਵਰ ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਟੂਲਾਂ ਦੀ ਸੂਚੀ ਬਣਾਉਣ ਅਤੇ ਉਨ੍ਹਾਂ ਨੂੰ ਕਾਲ ਕਰਨ ਦੀ ਪੂਰੀ ਸਮਝ ਹੈ।

ਵੇਖੋ [ਪੂਰੀ ਉਦਾਹਰਨ](./code/README.md) ਇੱਥੇ

## ਅਸਾਈਨਮੈਂਟ

tools ਡਾਇਰੈਕਟਰੀ ਅਤੇ ਇਸ ਦੇ ਇੰਡੈਕਸ ਵਿੱਚ ਇੱਕ ਟੂਲ ਜੋੜੋ। ਸਰੋਤਾਂ ਜਾਂ ਪ੍ਰੌਂਪਟਾਂ ਲਈ,
ਸੰਬੰਧਿਤ ਹੈਂਡਲਰ ਅਤੇ ਰਜਿਸਟ੍ਰੇਸ਼ਨ ਵੀ ਜੋੜੋ।

ਵਰਤੋ [ਪੂਰੀਆਂ ਉਦਾਹਰਨਾਂ](./code/README.md) ਸ਼ੁਰੂਆਤੀ ਬਿੰਦੂ ਵਜੋਂ।

## ਸਾਰ

ਇਸ ਅਧਿਆਇ ਵਿੱਚ, ਅਸੀਂ ਵੇਖਿਆ ਕਿ ਲੋ-ਲੇਵਲ ਸਰਵਰ ਪਹੁੰਚ ਕਿਵੇਂ ਕੰਮ ਕਰਦੀ ਹੈ ਅਤੇ ਇਹ ਇੱਕ ਵਧੀਆ ਆਰਕੀਟੈਕਚਰ ਬਣਾਉਣ ਵਿੱਚ ਕਿਵੇਂ ਮਦਦ ਕਰ ਸਕਦੀ ਹੈ, ਜਿਸ ਨੂੰ ਅਸੀਂ ਅੱਗੇ ਵਧਾ ਸਕਦੇ ਹਾਂ। ਅਸੀਂ ਜਾਂਚ ਬਾਰੇ ਵੀ ਚਰਚਾ ਕੀਤੀ ਅਤੇ ਤੁਹਾਨੂੰ ਇਨਪੁੱਟ ਦੀ ਜਾਂਚ ਲਈ ਸਕੀਮਾ ਬਣਾਉਣ ਵਾਸਤੇ ਜਾਂਚ ਲਾਇਬ੍ਰੇਰੀਆਂ ਨਾਲ ਕੰਮ ਕਰਨਾ ਦਿਖਾਇਆ।

## ਆਪਣੀ ਸਮਝ ਦੀ ਜਾਂਚ ਕਰੋ

ਲੋ-ਲੇਵਲ ਹੈਂਡਲਰ ਵਿੱਚ ਆਰਗੂਮੈਂਟਾਂ ਦੀ ਜਾਂਚ ਕਿਉਂ ਕਰਨੀ ਚਾਹੀਦੀ ਹੈ? ਕਾਲ ਕਰਨ ਵਾਲਾ ਅਵੈਧ ਇਨਪੁੱਟ ਭੇਜ ਸਕਦਾ ਹੈ;
ਹੈਂਡਲਰ ਨੂੰ ਇਹ ਮੰਨਣ ਦੀ ਬਜਾਏ ਕਿ ਇਨਪੁੱਟ ਦੱਸੇ ਗਏ ਸਕੀਮਾ ਨਾਲ ਮੇਲ ਖਾਂਦਾ ਹੈ, ਇਸ ਨੂੰ ਰੱਦ ਕਰਨਾ ਚਾਹੀਦਾ ਹੈ।

## ਅੱਗੇ ਕੀ ਹੈ

ਵਾਪਸ ਜਾਓ [ਸਿੱਖਣ ਮਾਰਗ ’ਤੇ](../README.md#your-learning-path) ਜਾਂ ਖੋਜੋ
[MRTR elicitation](../../05-AdvancedTopics/mcp-protocol-features/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->