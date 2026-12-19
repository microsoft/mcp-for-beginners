# ਕਲਾਇੰਟ ਬਣਾਉਣਾ

ਇਹ ਪਾਠ ਨਿਸ਼ਾਨਾ ਬਣਾਉਂਦਾ ਹੈ [MCP ਵਿਸ਼ੇਸ਼ਣ 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**ਪੱਧਰ:** ਸ਼ੁਰੂਆਤੀ। **ਅੰਦਾਜ਼ਨ ਸਮਾਂ:** ਸੈਟਅੱਪ ਨੂੰ ਛੱਡ ਕੇ 45–90 ਮਿੰਟ।
**ਪੂਰਵ-ਲੋੜ:** [ਤੁਹਾਡਾ ਪਹਿਲਾ ਸਰਵਰ](../01-first-server/README.md).

**ਯਾਤਰਾ:** [ਪਿਛਲਾ: ਪਹਿਲਾ ਸਰਵਰ](../01-first-server/README.md) |
[ਅਗਲਾ: LLM ਵਾਲਾ ਕਲਾਇੰਟ](../03-llm-client/README.md).

ਕਲਾਇੰਟ ਕਸਟਮ ਐਪਲੀਕੇਸ਼ਨਾਂ ਜਾਂ ਸਕ੍ਰਿਪਟਾਂ ਹੁੰਦੇ ਹਨ, ਜੋ ਸਰੋਤਾਂ, ਟੂਲਾਂ ਅਤੇ ਪ੍ਰੌਂਪਟਾਂ ਦੀ ਬੇਨਤੀ ਕਰਨ ਲਈ MCP ਸਰਵਰ ਨਾਲ ਸਿੱਧਾ ਸੰਚਾਰ ਕਰਦੇ ਹਨ। ਇੰਸਪੈਕਟਰ ਟੂਲ ਦੀ ਵਰਤੋਂ ਤੋਂ ਵੱਖਰਾ, ਜੋ ਸਰਵਰ ਨਾਲ ਗੱਲਬਾਤ ਲਈ ਗ੍ਰਾਫ਼ਿਕਲ ਇੰਟਰਫੇਸ ਦਿੰਦਾ ਹੈ, ਆਪਣਾ ਕਲਾਇੰਟ ਲਿਖਣ ਨਾਲ ਪ੍ਰੋਗਰਾਮੇਟਿਕ ਅਤੇ ਆਟੋਮੇਟਿਡ ਤਰੀਕੇ ਨਾਲ ਗੱਲਬਾਤ ਕੀਤੀ ਜਾ ਸਕਦੀ ਹੈ। ਇਸ ਨਾਲ ਡਿਵੈਲਪਰ MCP ਦੀਆਂ ਸਮਰੱਥਾਵਾਂ ਨੂੰ ਆਪਣੇ ਵਰਕਫ਼ਲੋ ਵਿੱਚ ਜੋੜ ਸਕਦੇ ਹਨ, ਕੰਮਾਂ ਨੂੰ ਸਵੈਚਾਲਿਤ ਕਰ ਸਕਦੇ ਹਨ ਅਤੇ ਖਾਸ ਲੋੜਾਂ ਮੁਤਾਬਕ ਕਸਟਮ ਹੱਲ ਬਣਾ ਸਕਦੇ ਹਨ।

## ਸੰਖੇਪ ਜਾਣਕਾਰੀ

ਇਹ ਪਾਠ ਮਾਡਲ ਕਾਂਟੈਕਸਟ ਪ੍ਰੋਟੋਕੋਲ (MCP) ਇਕੋਸਿਸਟਮ ਵਿੱਚ ਕਲਾਇੰਟਾਂ ਦੀ ਧਾਰਨਾ ਪੇਸ਼ ਕਰਦਾ ਹੈ। ਤੁਸੀਂ ਸਿੱਖੋਗੇ ਕਿ ਆਪਣਾ ਕਲਾਇੰਟ ਕਿਵੇਂ ਲਿਖਣਾ ਹੈ ਅਤੇ ਇਸਨੂੰ MCP ਸਰਵਰ ਨਾਲ ਕਿਵੇਂ ਜੋੜਨਾ ਹੈ।

## ਸਿੱਖਣ ਦੇ ਉਦੇਸ਼

ਇਸ ਪਾਠ ਦੇ ਅੰਤ ਤੱਕ, ਤੁਸੀਂ ਇਹ ਕਰ ਸਕੋਗੇ:

- ਸਮਝੋ ਕਿ ਕਲਾਇੰਟ ਕੀ ਕਰ ਸਕਦਾ ਹੈ।
- ਆਪਣਾ ਕਲਾਇੰਟ ਲਿਖੋ।
- ਕਲਾਇੰਟ ਨੂੰ MCP ਸਰਵਰ ਨਾਲ ਜੋੜੋ ਅਤੇ ਜਾਂਚੋ ਕਿ ਸਰਵਰ ਉਮੀਦ ਅਨੁਸਾਰ ਕੰਮ ਕਰਦਾ ਹੈ।

## ਕਲਾਇੰਟ ਲਿਖਣ ਲਈ ਕੀ ਕੁਝ ਲੋੜੀਂਦਾ ਹੈ?

ਕਲਾਇੰਟ ਲਿਖਣ ਲਈ, ਤੁਹਾਨੂੰ ਇਹ ਕਰਨ ਦੀ ਲੋੜ ਹੋਵੇਗੀ:

- **ਸਹੀ ਲਾਇਬ੍ਰੇਰੀਆਂ ਇੰਪੋਰਟ ਕਰੋ**. ਤੁਸੀਂ ਪਹਿਲਾਂ ਵਾਲੀ ਹੀ ਲਾਇਬ੍ਰੇਰੀ ਵਰਤੋਗੇ, ਸਿਰਫ਼ ਵੱਖਰੇ ਕੰਸਟਰਕਟਾਂ ਨਾਲ।
- **ਕਲਾਇੰਟ ਦੀ ਇੰਸਟੈਂਸ ਬਣਾਓ**. ਇਸ ਵਿੱਚ ਕਲਾਇੰਟ ਦੀ ਇੰਸਟੈਂਸ ਬਣਾਉਣਾ ਅਤੇ ਇਸਨੂੰ ਚੁਣੇ ਹੋਏ ਟ੍ਰਾਂਸਪੋਰਟ ਢੰਗ ਨਾਲ ਜੋੜਨਾ ਸ਼ਾਮਲ ਹੈ।
- **ਫ਼ੈਸਲਾ ਕਰੋ ਕਿ ਕਿਹੜੇ ਸਰੋਤਾਂ ਦੀ ਸੂਚੀ ਬਣਾਉਣੀ ਹੈ**. ਤੁਹਾਡੇ MCP ਸਰਵਰ ਵਿੱਚ ਸਰੋਤ, ਟੂਲ ਅਤੇ ਪ੍ਰੌਂਪਟ ਹਨ; ਤੁਹਾਨੂੰ ਫ਼ੈਸਲਾ ਕਰਨਾ ਹੈ ਕਿ ਇਨ੍ਹਾਂ ਵਿੱਚੋਂ ਕਿਸ ਦੀ ਸੂਚੀ ਬਣਾਉਣੀ ਹੈ।
- **ਕਲਾਇੰਟ ਨੂੰ ਹੋਸਟ ਐਪਲੀਕੇਸ਼ਨ ਨਾਲ ਜੋੜੋ**. ਜਦੋਂ ਤੁਹਾਨੂੰ ਸਰਵਰ ਦੀਆਂ ਸਮਰੱਥਾਵਾਂ ਪਤਾ ਲੱਗ ਜਾਣ, ਤਾਂ ਤੁਹਾਨੂੰ ਇਸਨੂੰ ਆਪਣੀ ਹੋਸਟ ਐਪਲੀਕੇਸ਼ਨ ਨਾਲ ਜੋੜਨਾ ਚਾਹੀਦਾ ਹੈ, ਤਾਂ ਜੋ ਵਰਤੋਂਕਾਰ ਵੱਲੋਂ ਪ੍ਰੌਂਪਟ ਜਾਂ ਹੋਰ ਕਮਾਂਡ ਲਿਖਣ 'ਤੇ ਸਰਵਰ ਦੀ ਸੰਬੰਧਿਤ ਵਿਸ਼ੇਸ਼ਤਾ ਚੱਲੇ।

ਹੁਣ ਜਦੋਂ ਸਾਨੂੰ ਉੱਚ ਪੱਧਰ 'ਤੇ ਪਤਾ ਹੈ ਕਿ ਅਸੀਂ ਕੀ ਕਰਨ ਜਾ ਰਹੇ ਹਾਂ, ਤਾਂ ਆਓ ਅਗਲੀ ਉਦਾਹਰਨ ਵੇਖੀਏ।

### ਸਭ ਤੋਂ ਪਹਿਲਾਂ ਕਿਹੜੀ ਬੇਨਤੀ ਆਉਂਦੀ ਹੈ?

ਵਿੱਚ `2026-07-28` ਕੋਈ `initialize` ਹੈਂਡਸ਼ੇਕ ਨਹੀਂ ਹੁੰਦਾ ਅਤੇ ਨਾ ਹੀ ਪਹਿਲੀ ਕਾਲ ਲਾਜ਼ਮੀ ਹੁੰਦੀ ਹੈ।
ਹਰ ਬੇਨਤੀ ਵਿੱਚ ਇਸਦਾ ਪ੍ਰੋਟੋਕੋਲ ਵਰਜਨ ਅਤੇ ਕਲਾਇੰਟ ਦੀਆਂ ਸਮਰੱਥਾਵਾਂ ਹੁੰਦੀਆਂ ਹਨ `_meta`,
ਇਸ ਲਈ ਇਹ ਦੋਵੇਂ ਪਹਿਲੀਆਂ ਬੇਨਤੀਆਂ ਵਜੋਂ ਠੀਕ ਹਨ:

| ਪਹਿਲੀ ਬੇਨਤੀ | ਕਲਾਇੰਟ ਇਸਨੂੰ ਕਦੋਂ ਚੁਣਦਾ ਹੈ | ਸਰਵਰ ਕੀ ਵਾਪਸ ਕਰਦਾ ਹੈ |
| --- | --- | --- |
| `server/discover` | ਇਸਨੂੰ ਹੋਰ ਕੁਝ ਕਰਨ ਤੋਂ ਪਹਿਲਾਂ ਸਮਰਥਿਤ ਵਰਜਨਾਂ ਅਤੇ ਸਰਵਰ ਦੀਆਂ ਸਮਰੱਥਾਵਾਂ ਦੀ ਲੋੜ ਹੁੰਦੀ ਹੈ। | `supportedVersions`, ਸਮਰੱਥਾਵਾਂ ਅਤੇ ਸਰਵਰ ਦੀ ਜਾਣਕਾਰੀ। |
| `tools/list` (ਜਾਂ ਕੋਈ ਹੋਰ ਆਮ ਬੇਨਤੀ) | ਇਸਨੂੰ ਪਹਿਲਾਂ ਹੀ ਪਤਾ ਹੁੰਦਾ ਹੈ ਕਿ ਇਸਨੂੰ ਕਿਹੜਾ ਵਰਜਨ ਚਾਹੀਦਾ ਹੈ। | ਆਮ ਨਤੀਜਾ, ਜਾਂ `-32022` ਜੇ ਵਰਜਨ ਗ਼ਲਤ ਹੋਵੇ ਤਾਂ ਸਮਰਥਿਤ ਵਰਜਨਾਂ ਵਾਲਾ ਜਵਾਬ। |

ਸਰਵਰਾਂ ਲਈ ਲਾਗੂ ਕਰਨਾ ਲਾਜ਼ਮੀ ਹੈ `server/discover`; ਕਲਾਇੰਟ ਇਸਨੂੰ ਕਾਲ ਕਰ ਸਕਦੇ ਹਨ। ਹੇਠਾਂ ਦਿੱਤੀਆਂ ਕਈ
ਉਦਾਹਰਨਾਂ ਪਹਿਲਾਂ ਖੋਜ ਕਰਦੀਆਂ ਹਨ; ਇਹ ਉਨ੍ਹਾਂ ਕਲਾਇੰਟਾਂ ਦੀ ਆਪਣੀ ਚੋਣ ਹੈ,
ਪ੍ਰੋਟੋਕੋਲ ਦਾ ਨਿਯਮ ਨਹੀਂ। `first-request-without-discovery` ਵਿੱਚਲਾ ਕਦਮ
[3.17 ਵਾਇਰ ਟ੍ਰਾਂਸਕ੍ਰਿਪਟ](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) ਇਹ ਸਾਬਤ ਕਰਦਾ ਹੈ ਕਿ
ਦੂਜਾ ਕ੍ਰਮ ਅਸਲੀ ਸਰਵਰ ਨਾਲ ਵੀ ਕੰਮ ਕਰਦਾ ਹੈ।

ਸਥਾਨਕ ਕੋਡ ਅਤੇ ਪ੍ਰਕਿਰਿਆ ਅਧਿਕਾਰਾਂ ਨਾਲ ਵਿਕਲਪੀ ਅਭਿਆਸ ਲਈ, ਇਹ ਕਰੋ:
[Python stdio ਕੋਡ-ਲੁੱਕਅੱਪ ਅਭਿਆਸ](./solution/python/code-lookup/README.md).
ਇਹ ਅਸਥਾਈ ਰਿਪੋਜ਼ਟਰੀ ਵਰਤਦਾ ਹੈ ਅਤੇ ਇਸ ਲਈ ਮਾਡਲ ਜਾਂ ਕਲਾਉਡ ਖਾਤੇ ਦੀ ਲੋੜ ਨਹੀਂ ਹੈ।

### ਇੱਕ ਉਦਾਹਰਨ ਕਲਾਇੰਟ

ਆਓ ਇਸ ਉਦਾਹਰਨ ਕਲਾਇੰਟ ਨੂੰ ਵੇਖੀਏ:

### TypeScript

ਇਹ ਪੂਰਾ ਕਲਾਇੰਟ ਇੱਥੋਂ ਚੱਲਦਾ ਹੈ `solution/typescript` ਤੋਂ ਬਾਅਦ `npm ci` ਅਤੇ `npm run build`:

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

ਰਿਪੋਜ਼ਟਰੀ ਵਿੱਚ ਮੌਜੂਦ ਕਲਾਇੰਟ ਦਾ `for...in` ਲੂਪ ਸਰੋਤਾਂ ਦੇ ਇੰਡੈਕਸ ਪ੍ਰਿੰਟ ਕਰਦਾ ਹੈ, ਸਰੋਤਾਂ ਦੇ
ਨਾਂ ਨਹੀਂ। ਜੇ ਸਰਵਰ ਕੋਈ ਠੋਸ
ਸਰੋਤ ਸੂਚੀਬੱਧ ਨਾ ਕਰੇ, ਤਾਂ ਇਹ ਕੋਈ ਸਰੋਤ ਇੰਡੈਕਸ ਪ੍ਰਿੰਟ ਨਹੀਂ ਕਰਦਾ; ਟੈਂਪਲੇਟ ਵੱਖਰੇ ਸੂਚੀਬੱਧ ਹੁੰਦੇ ਹਨ।

## ਅਭਿਆਸ: ਕਲਾਇੰਟ ਲਿਖਣਾ

ਜਿਵੇਂ ਉੱਪਰ ਕਿਹਾ ਗਿਆ ਹੈ, ਆਓ ਕੋਡ ਨੂੰ ਸਮਝਾਉਣ ਲਈ ਸਮਾਂ ਕੱਢੀਏ; ਜੇ ਚਾਹੋ ਤਾਂ ਨਾਲ-ਨਾਲ ਕੋਡ ਵੀ ਲਿਖੋ।
ਇੱਕ ਭਾਸ਼ਾ ਚੁਣੋ। ਅੱਗੇ ਦਿੱਤੇ ਸਨਿੱਪਟ ਇੱਕ-ਦੂਜੇ 'ਤੇ ਆਧਾਰਿਤ ਹਨ; Python ਲਈ,
ਸੂਚੀ ਅਤੇ ਇਨਵੋਕੇਸ਼ਨ ਵਾਲੇ ਸਨਿੱਪਟਾਂ ਨੂੰ ਜੁੜੇ ਹੋਏ `async with`
ਬਲਾਕ ਦੇ ਅੰਦਰ, ਇਸਦੇ ਬੰਦ ਹੋਣ ਤੋਂ ਪਹਿਲਾਂ ਰੱਖੋ। ਲਿੰਕ ਕੀਤੇ ਹੱਲਾਂ ਵਿੱਚ ਪੂਰੀਆਂ ਫ਼ਾਈਲਾਂ ਹਨ।

### -1- ਲਾਇਬ੍ਰੇਰੀਆਂ ਇੰਪੋਰਟ ਕਰੋ

ਕਲਾਇੰਟ ਅਤੇ ਟ੍ਰਾਂਸਪੋਰਟ ਲਾਇਬ੍ਰੇਰੀਆਂ ਇੰਪੋਰਟ ਕਰੋ। **stdio**, ਵਿੱਚ, ਕਲਾਇੰਟ ਇੱਕ
ਸਥਾਨਕ ਸਰਵਰ ਚਲਾਉਂਦਾ ਹੈ ਅਤੇ ਇਸਦੇ ਮਿਆਰੀ ਇਨਪੁੱਟ ਅਤੇ ਆਉਟਪੁੱਟ ਰਾਹੀਂ ਸੁਨੇਹਿਆਂ ਦਾ ਲੈਣ-ਦੇਣ ਕਰਦਾ ਹੈ।
ਵੱਖਰੇ ਤੌਰ 'ਤੇ ਹੋਸਟ ਕੀਤੇ ਸਰਵਰ ਲਈ ਵੇਖੋ
[Streamable HTTP](../06-http-streaming/README.md). ਪੁਰਾਣਾ HTTP+SSE
ਟ੍ਰਾਂਸਪੋਰਟ ਪੁਰਾਣਾ ਹੋ ਚੁੱਕਾ ਹੈ; ਨਵੀਆਂ ਲਾਗੂਕਰਨਾਂ ਲਈ ਇਸਦੀ ਵਰਤੋਂ ਨਾ ਕਰੋ।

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

Java ਲਈ, ਤੁਸੀਂ ਇੱਕ ਅਜਿਹਾ ਕਲਾਇੰਟ ਬਣਾਓਗੇ ਜੋ ਪਿਛਲੇ ਅਭਿਆਸ ਦੇ MCP ਸਰਵਰ ਨਾਲ ਜੁੜਦਾ ਹੈ। ਉਸੇ Java Spring Boot ਪ੍ਰੋਜੈਕਟ ਢਾਂਚੇ ਦੀ ਵਰਤੋਂ ਕਰਦਿਆਂ [MCP ਸਰਵਰ ਨਾਲ ਸ਼ੁਰੂਆਤ](../../../../03-GettingStarted/01-first-server/solution/java)ਤੋਂ, ਇੱਕ ਨਵੀਂ Java ਕਲਾਸ ਬਣਾਓ ਜਿਸਦਾ ਨਾਂ `SDKClient` ਹੋਵੇ `src/main/java/com/microsoft/mcp/sample/client/` ਫੋਲਡਰ ਵਿੱਚ, ਅਤੇ ਹੇਠਾਂ ਦਿੱਤੇ ਇੰਪੋਰਟ ਸ਼ਾਮਲ ਕਰੋ:

```java
import java.util.Map;
import io.modelcontextprotocol.modern.client.McpClient;
import io.modelcontextprotocol.modern.client.transport.HttpClientMcpTransport;
import io.modelcontextprotocol.modern.client.transport.McpClientTransport;
import io.modelcontextprotocol.modern.McpSchema.CallToolResult;
import io.modelcontextprotocol.modern.McpSchema.ListToolsResult;
```

#### Rust

ਤੁਹਾਨੂੰ ਆਪਣੇ `Cargo.toml` ਫ਼ਾਈਲ ਵਿੱਚ ਹੇਠ ਲਿਖੀਆਂ ਡਿਪੈਂਡੈਂਸੀਆਂ ਸ਼ਾਮਲ ਕਰਨੀਆਂ ਪੈਣਗੀਆਂ।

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

ਇਸ ਤੋਂ ਬਾਅਦ, ਤੁਸੀਂ ਆਪਣੇ ਕਲਾਇੰਟ ਕੋਡ ਵਿੱਚ ਲੋੜੀਂਦੀਆਂ ਲਾਇਬ੍ਰੇਰੀਆਂ ਇੰਪੋਰਟ ਕਰ ਸਕਦੇ ਹੋ।

```rust
use rmcp::{
    RmcpError,
    model::{CallToolRequestParams, ClientConfig, ProtocolVersion},
    service::{ClientLifecycleMode, ClientServiceExt},
    transport::{ConfigureCommandExt, TokioChildProcess},
};
use tokio::process::Command;
```

ਹੁਣ ਇੰਸਟੈਂਸ਼ੀਏਸ਼ਨ ਵੱਲ ਚੱਲੀਏ।

### -2- ਕਲਾਇੰਟ ਅਤੇ ਟ੍ਰਾਂਸਪੋਰਟ ਦੀ ਇੰਸਟੈਂਸ ਬਣਾਉਣਾ

ਸਾਨੂੰ ਟ੍ਰਾਂਸਪੋਰਟ ਅਤੇ ਕਲਾਇੰਟ ਦੀਆਂ ਇੰਸਟੈਂਸਾਂ ਬਣਾਉਣੀਆਂ ਪੈਣਗੀਆਂ:

#### TypeScript

ਰਿਵਿਜ਼ਨ ਨੂੰ ਸਪਸ਼ਟ ਤੌਰ 'ਤੇ ਨਿਰਧਾਰਤ ਕਰੋ। `connect()` ਇਹ ਕਰਦਾ ਹੈ `server/discover`; ਜੇ ਸਰਵਰ ਇਹ ਵਰਜਨ ਪੇਸ਼ ਨਹੀਂ ਕਰਦਾ, ਤਾਂ ਚੁੱਪਚਾਪ ਹੇਠਲੇ ਵਰਜਨ 'ਤੇ ਜਾਣ ਦੀ ਬਜਾਏ ਕਾਰਵਾਈ ਅਸਫਲ ਹੋ ਜਾਂਦੀ ਹੈ।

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

ਇਸ ਉਦਾਹਰਨ ਵਿੱਚ, `StdioServerParameters` ਸਰਵਰ ਪ੍ਰਕਿਰਿਆ ਦੀ ਪਛਾਣ ਕਰਦਾ ਹੈ।
`main` ਕਲਾਇੰਟ ਨੂੰ ਜੋੜਦਾ ਹੈ, ਖੋਜ ਬੇਨਤੀ ਭੇਜਦਾ ਹੈ, ਜਵਾਬ ਦੀ ਪੁਸ਼ਟੀ ਕਰਦਾ ਹੈ,
ਅਤੇ ਸਰਵਰ ਵੱਲੋਂ ਦੱਸੀਆਂ ਸਮਰੱਥਾਵਾਂ ਅਪਣਾਉਂਦਾ ਹੈ। ਐਂਟਰੀ ਪੁਆਇੰਟ ਚੱਲਦਾ ਹੈ `main`
ਨਾਲ `asyncio.run`.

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

ਉੱਪਰਲੇ ਕੋਡ ਵਿੱਚ ਅਸੀਂ:

- ਲੋੜੀਂਦੀਆਂ ਲਾਇਬ੍ਰੇਰੀਆਂ ਇੰਪੋਰਟ ਕੀਤੀਆਂ।
- stdio ਟ੍ਰਾਂਸਪੋਰਟ ਬਣਾਇਆ ਅਤੇ ਕਲਾਇੰਟ `mcpClient`ਬਣਾਇਆ। ਇਸਦੀ ਵਰਤੋਂ ਅਸੀਂ MCP ਸਰਵਰ ਦੀਆਂ ਵਿਸ਼ੇਸ਼ਤਾਵਾਂ ਦੀ ਸੂਚੀ ਬਣਾਉਣ ਅਤੇ ਉਨ੍ਹਾਂ ਨੂੰ ਚਲਾਉਣ ਲਈ ਕਰਾਂਗੇ।

ਆਰਗੂਮੈਂਟ ਇੱਕ ਕੰਪਾਇਲ ਕੀਤੀ ਸਰਵਰ DLL ਵੱਲ ਇਸ਼ਾਰਾ ਕਰਦਾ ਹੈ। ਇਸ ਕਲਾਇੰਟ ਨੂੰ ਚਲਾਉਣ ਤੋਂ ਪਹਿਲਾਂ ਨਾਲ ਵਾਲਾ
[ਸਰਵਰ ਪ੍ਰੋਜੈਕਟ](./solution/server/README.md) ਬਿਲਡ ਕਰੋ।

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

ਉੱਪਰਲੇ ਕੋਡ ਵਿੱਚ ਅਸੀਂ:

- ਇੱਕ main ਵਿਧੀ ਬਣਾਈ ਜੋ Streamable HTTP ਟ੍ਰਾਂਸਪੋਰਟ ਸੈੱਟ ਕਰਦੀ ਹੈ ਅਤੇ ਇਸਨੂੰ `http://localhost:8080`ਵੱਲ ਨਿਰਦੇਸ਼ਿਤ ਕਰਦੀ ਹੈ; ਇਹ ਸਰਵਰ ਦੇ ਡਿਫ਼ਾਲਟ MCP ਐਂਡਪੌਇੰਟ ਨਾਲ ਗੱਲ ਕਰਦੀ ਹੈ, `/mcp`.
- ਇੱਕ ਕਲਾਇੰਟ ਕਲਾਸ ਬਣਾਈ ਜੋ ਟ੍ਰਾਂਸਪੋਰਟ ਨੂੰ ਕੰਸਟਰਕਟਰ ਪੈਰਾਮੀਟਰ ਵਜੋਂ ਲੈਂਦੀ ਹੈ।
- ਅਧਿਕਾਰਤ SDK ਦੇ `io.modelcontextprotocol.modern` ਪੈਕੇਜ ਤੋਂ ਸਿੰਕ੍ਰੋਨਸ ਕਲਾਇੰਟ ਬਣਾਓ ਅਤੇ ਖੋਜ ਕਰੋ `2026-07-28`.
- ਵਰਤੋ `HttpClientMcpTransport` ਹਰ ਬੇਨਤੀ ਲਈ Streamable HTTP ਵਾਸਤੇ, ਬਿਨਾਂ ਪੁਰਾਣੀ ਸ਼ੁਰੂਆਤ ਜਾਂ ਪ੍ਰੋਟੋਕੋਲ ਸੈਸ਼ਨਾਂ ਦੇ।

#### Rust

ਰਿਪੋਜ਼ਟਰੀ ਵਿੱਚ ਮੌਜੂਦ Rust ਕਲਾਇੰਟ ਸਰਵਰ ਨੂੰ ਇੱਥੋਂ ਸ਼ੁਰੂ ਕਰਦਾ ਹੈ `03-GettingStarted/01-first-server/solution/rust`. ਇਹ ਖੋਜ ਲਈ `2026-07-28` ਨੂੰ ਆਪਣੇ ਇਕੱਲੇ ਪਸੰਦੀਦਾ ਵਰਜਨ ਵਜੋਂ ਵਰਤਦਾ ਹੈ।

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

### -3- ਸਰਵਰ ਦੀਆਂ ਵਿਸ਼ੇਸ਼ਤਾਵਾਂ ਦੀ ਸੂਚੀ ਬਣਾਉਣਾ

ਹੁਣ ਸਾਡੇ ਕੋਲ ਇੱਕ ਕਲਾਇੰਟ ਹੈ ਜੋ ਪ੍ਰੋਗਰਾਮ ਚਲਾਏ ਜਾਣ 'ਤੇ ਜੁੜ ਸਕਦਾ ਹੈ। ਪਰ ਇਹ ਅਸਲ ਵਿੱਚ ਇਸ ਦੀਆਂ ਵਿਸ਼ੇਸ਼ਤਾਵਾਂ ਦੀ ਸੂਚੀ ਨਹੀਂ ਬਣਾਉਂਦਾ, ਤਾਂ ਆਓ ਹੁਣ ਇਹ ਕਰੀਏ:

#### TypeScript

ਸਰਵਰ ਵੱਲੋਂ ਦੱਸੀਆਂ ਵਿਸ਼ੇਸ਼ਤਾਵਾਂ ਦੀ ਜਾਂਚ ਕਰੋ:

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

ਇੱਥੇ ਅਸੀਂ ਉਪਲਬਧ ਸਰੋਤਾਂ ਦੀ ਸੂਚੀ ਬਣਾਉਂਦੇ ਹਾਂ, `list_resources()` ਅਤੇ ਟੂਲਾਂ ਦੀ, `list_tools` ਅਤੇ ਉਨ੍ਹਾਂ ਨੂੰ ਪ੍ਰਿੰਟ ਕਰਦੇ ਹਾਂ।

#### .NET

```csharp
Console.WriteLine("Listing tools");
var tools = await mcpClient.ListToolsAsync();
foreach (var tool in tools)
{
    Console.WriteLine($"Connected to server with tools: {tool.Name}");
}
```

ਉੱਪਰ ਦਿੱਤੀ ਉਦਾਹਰਨ ਦਿਖਾਉਂਦੀ ਹੈ ਕਿ ਸਰਵਰ ਦੇ ਟੂਲਾਂ ਦੀ ਸੂਚੀ ਕਿਵੇਂ ਬਣਾਈ ਜਾ ਸਕਦੀ ਹੈ। ਫਿਰ ਹਰ ਟੂਲ ਲਈ ਅਸੀਂ ਉਸਦਾ ਨਾਂ ਪ੍ਰਿੰਟ ਕਰਦੇ ਹਾਂ।

#### Java

```java
// List and demonstrate tools
ListToolsResult toolsList = client.tools().list();
System.out.println("Available Tools = " + toolsList);
```

ਉੱਪਰਲੇ ਕੋਡ ਵਿੱਚ ਅਸੀਂ:

- ਕਾਲ ਕੀਤਾ `client.tools().list()` ਸਰਵਰ ਦੇ ਟੂਲ ਪ੍ਰਾਪਤ ਕਰਨ ਲਈ।
- ਪ੍ਰਾਪਤ ਕੀਤਾ ਇੱਕ `ListToolsResult` ਜਿਸ ਵਿੱਚ ਸਾਰੇ ਟੂਲਾਂ ਬਾਰੇ ਜਾਣਕਾਰੀ ਹੁੰਦੀ ਹੈ, ਜਿਵੇਂ ਉਨ੍ਹਾਂ ਦੇ ਨਾਂ, ਵਰਣਨ ਅਤੇ ਇਨਪੁੱਟ ਸਕੀਮਾਵਾਂ।

ਪ੍ਰੋਟੋਕੋਲ ਹੁਣ ਪਰਿਭਾਸ਼ਿਤ ਨਹੀਂ ਕਰਦਾ `ping`. ਜਦੋਂ ਤੁਹਾਨੂੰ ਵਰਜਨ ਸਮਰਥਨ ਜਾਂ ਸਮਰੱਥਾਵਾਂ ਦੀ ਜਾਂਚ ਕਰਨੀ ਹੋਵੇ, ਤਾਂ ਕਾਲ ਕਰੋ `server/discover`.

ਵਧੀਆ, ਹੁਣ ਅਸੀਂ ਸਾਰੀਆਂ ਵਿਸ਼ੇਸ਼ਤਾਵਾਂ ਹਾਸਲ ਕਰ ਲਈਆਂ ਹਨ। ਹੁਣ ਸਵਾਲ ਇਹ ਹੈ ਕਿ ਅਸੀਂ ਇਨ੍ਹਾਂ ਦੀ ਵਰਤੋਂ ਕਦੋਂ ਕਰੀਏ? ਖ਼ੈਰ, ਇਹ ਕਲਾਇੰਟ ਕਾਫ਼ੀ ਸਧਾਰਨ ਹੈ—ਇਸ ਮਤਲਬ ਵਿੱਚ ਕਿ ਜਦੋਂ ਅਸੀਂ ਵਿਸ਼ੇਸ਼ਤਾਵਾਂ ਚਾਹੀਏ, ਤਾਂ ਸਾਨੂੰ ਉਨ੍ਹਾਂ ਨੂੰ ਸਪਸ਼ਟ ਤੌਰ 'ਤੇ ਕਾਲ ਕਰਨਾ ਪਵੇਗਾ। ਅਗਲੇ ਅਧਿਆਇ ਵਿੱਚ, ਅਸੀਂ ਇੱਕ ਹੋਰ ਉੱਨਤ ਕਲਾਇੰਟ ਬਣਾਵਾਂਗੇ ਜਿਸ ਕੋਲ ਆਪਣਾ ਵੱਡਾ ਭਾਸ਼ਾ ਮਾਡਲ, LLM ਹੋਵੇਗਾ। ਫ਼ਿਲਹਾਲ, ਆਓ ਵੇਖੀਏ ਕਿ ਸਰਵਰ ਦੀਆਂ ਵਿਸ਼ੇਸ਼ਤਾਵਾਂ ਨੂੰ ਕਿਵੇਂ ਚਲਾਇਆ ਜਾ ਸਕਦਾ ਹੈ:

#### Rust

ਵਿੱਚ `main` ਫੰਕਸ਼ਨ ਵਿੱਚ, ਕਲਾਇੰਟ ਨਾਲ ਜੁੜਨ ਤੋਂ ਬਾਅਦ ਸਰਵਰ ਦੀ ਜਾਣਕਾਰੀ ਪੜ੍ਹੋ ਅਤੇ ਇਸ ਦੀਆਂ ਕੁਝ ਵਿਸ਼ੇਸ਼ਤਾਵਾਂ ਦੀ ਸੂਚੀ ਬਣਾਓ। ਕੋਈ `initialize` ਹੈਂਡਸ਼ੇਕ ਨਹੀਂ ਹੁੰਦਾ; ਹਰ ਬੇਨਤੀ ਆਪਣਾ ਪ੍ਰੋਟੋਕੋਲ ਮੈਟਾਡਾਟਾ ਨਾਲ ਲੈ ਕੇ ਜਾਂਦੀ ਹੈ।

```rust
let server_info = client.peer_info();
println!("Server info: {:?}", server_info);

// List tools
let tools = client.list_tools(Default::default()).await?;
println!("Available tools: {:?}", tools);
```

### -4- ਵਿਸ਼ੇਸ਼ਤਾਵਾਂ ਚਲਾਉਣਾ

ਵਿਸ਼ੇਸ਼ਤਾਵਾਂ ਚਲਾਉਣ ਲਈ ਸਾਨੂੰ ਇਹ ਯਕੀਨੀ ਬਣਾਉਣਾ ਪਵੇਗਾ ਕਿ ਸਹੀ ਆਰਗੂਮੈਂਟ ਦਿੱਤੇ ਜਾਣ ਅਤੇ ਕੁਝ ਮਾਮਲਿਆਂ ਵਿੱਚ ਉਸ ਚੀਜ਼ ਦਾ ਨਾਂ ਵੀ ਦਿੱਤਾ ਜਾਵੇ ਜਿਸਨੂੰ ਅਸੀਂ ਚਲਾਉਣਾ ਚਾਹੁੰਦੇ ਹਾਂ।

#### TypeScript

ਸੁਆਗਤ ਸੁਨੇਹਾ ਪੜ੍ਹੋ, ਸਮੀਖਿਆ ਪ੍ਰੌਂਪਟ ਲਵੋ ਅਤੇ ਜੋੜ ਕਰੋ:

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

ਉੱਪਰਲੇ ਕੋਡ ਵਿੱਚ ਅਸੀਂ:

- ਇੱਕ ਸਰੋਤ ਕਾਲ ਕੀਤਾ ਜਿਸਦਾ ਨਾਂ ਹੈ `greeting` ਦੀ ਵਰਤੋਂ ਕਰਕੇ `read_resource`.
- ਇੱਕ ਟੂਲ ਚਲਾਇਆ ਜਿਸਦਾ ਨਾਂ ਹੈ `add` ਦੀ ਵਰਤੋਂ ਕਰਕੇ `call_tool`.

#### .NET

1. ਟੂਲ ਕਾਲ ਕਰਨ ਲਈ ਕੁਝ ਕੋਡ ਜੋੜੀਏ:

  ```csharp
  var result = await mcpClient.CallToolAsync(
      "add",
      new Dictionary<string, object?>() { ["a"] = 1, ["b"] = 3  },
      cancellationToken:CancellationToken.None);
  ```

1. ਨਤੀਜਾ ਪ੍ਰਿੰਟ ਕਰਨ ਲਈ, ਇਸਨੂੰ ਸੰਭਾਲਣ ਵਾਲਾ ਕੋਡ ਇਹ ਹੈ:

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

ਉੱਪਰਲੇ ਕੋਡ ਵਿੱਚ ਅਸੀਂ:

- ਆਧੁਨਿਕ SDK ਦੇ `client.tool(...).arguments(...).call()` ਬਿਲਡਰ ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੈਲਕੁਲੇਟਰ ਟੂਲ ਕਾਲ ਕੀਤੇ।
- ਹਰ ਟੂਲ ਕਾਲ ਵਿੱਚ ਟੂਲ ਦਾ ਨਾਂ ਅਤੇ ਇੱਕ `Map` ਉਸ ਟੂਲ ਲਈ ਲੋੜੀਂਦੇ ਆਰਗੂਮੈਂਟਾਂ ਦਾ
- ਨਿਰਧਾਰਤ ਕੀਤਾ ਜਾਂਦਾ ਹੈ। ਸਰਵਰ ਦੇ ਟੂਲ ਖਾਸ ਪੈਰਾਮੀਟਰ ਨਾਂ ਦੀ ਉਮੀਦ ਕਰਦੇ ਹਨ (ਜਿਵੇਂ ਗਣਿਤੀ ਕਾਰਵਾਈਆਂ ਲਈ "a", "b").
- ਨਤੀਜੇ ਵਾਪਸ `CallToolResult` ਆਬਜੈਕਟਾਂ ਵਜੋਂ ਮਿਲਦੇ ਹਨ, ਜਿਨ੍ਹਾਂ ਵਿੱਚ ਸਰਵਰ ਦਾ ਜਵਾਬ ਹੁੰਦਾ ਹੈ।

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

### -5- ਕਲਾਇੰਟ ਚਲਾਉਣਾ

ਕਲਾਇੰਟ ਚਲਾਉਣ ਲਈ, ਟਰਮੀਨਲ ਵਿੱਚ ਇਹ ਕਮਾਂਡ ਲਿਖੋ:

#### TypeScript

ਤੋਂ `solution/typescript`, ਚਲਾਓ:

```sh
npm ci
npm run build
npm run client
```

ਕਲਾਇੰਟ ਆਪਣੇ ਨਾਲ ਵਾਲਾ `build/index.js` ਸਰਵਰ ਸ਼ੁਰੂ ਕਰਦਾ ਹੈ; ਸਰਵਰ ਲਈ ਵੱਖਰਾ ਟਰਮੀਨਲ ਲੋੜੀਂਦਾ ਨਹੀਂ ਹੈ।

#### Python

ਤੋਂ `solution/python`, ਇਸ ਦੀਆਂ
[ਸੈਟਅੱਪ ਹਦਾਇਤਾਂ](./solution/python/README.md)ਦੀ ਪਾਲਣਾ ਕਰੋ, ਫਿਰ ਚਲਾਓ:

```sh
python client.py
```

#### .NET

ਨਾਲ ਵਾਲਾ [ਸਰਵਰ ਪ੍ਰੋਜੈਕਟ](./solution/server/README.md)ਬਿਲਡ ਕਰੋ, ਫਿਰ ਚਲਾਓ
ਕਲਾਇੰਟ ਨੂੰ ਇੱਥੋਂ `solution/dotnet`:

```sh
dotnet run
```

#### Java

ਪਹਿਲਾਂ ਯਕੀਨੀ ਬਣਾਓ ਕਿ ਤੁਹਾਡਾ MCP ਸਰਵਰ ਇਸ ਪਤੇ 'ਤੇ ਚੱਲ ਰਿਹਾ ਹੈ `http://localhost:8080`. ਫਿਰ ਕਲਾਇੰਟ ਚਲਾਓ:

```bash
# Build you project
./mvnw clean compile

# Run the client
./mvnw exec:java -Dexec.mainClass="com.microsoft.mcp.sample.client.SDKClient"
```

ਇਸਦੇ ਵਿਕਲਪ ਵਜੋਂ, ਤੁਸੀਂ ਹੱਲ ਫੋਲਡਰ ਵਿੱਚ ਦਿੱਤਾ ਪੂਰਾ ਕਲਾਇੰਟ ਪ੍ਰੋਜੈਕਟ ਚਲਾ ਸਕਦੇ ਹੋ `03-GettingStarted\02-client\solution\java`:

```bash
# Navigate to the solution directory
cd 03-GettingStarted/02-client/solution/java

# Build and run the JAR
./mvnw clean package
java -jar target/calculator-client-0.0.1-SNAPSHOT.jar
```

#### Rust

ਤੋਂ `solution/rust`,
[Rust ਸੈਟਅੱਪ ਗਾਈਡ](./solution/rust/README.md)ਦੀ ਪਾਲਣਾ ਕਰੋ, ਫਿਰ ਚਲਾਓ:

```bash
cargo fmt
cargo run
```

## ਅਸਾਈਨਮੈਂਟ

ਇਸ ਅਸਾਈਨਮੈਂਟ ਵਿੱਚ, ਤੁਸੀਂ ਕਲਾਇੰਟ ਬਣਾਉਣ ਬਾਰੇ ਸਿੱਖੀ ਗੱਲ ਵਰਤੋਗੇ, ਪਰ ਆਪਣਾ ਕਲਾਇੰਟ ਬਣਾਓਗੇ।

ਇੱਥੇ ਇੱਕ ਸਰਵਰ ਹੈ ਜਿਸਨੂੰ ਤੁਸੀਂ ਆਪਣੇ ਕਲਾਇੰਟ ਕੋਡ ਰਾਹੀਂ ਕਾਲ ਕਰ ਸਕਦੇ ਹੋ। ਵੇਖੋ ਕਿ ਕੀ ਤੁਸੀਂ ਇਸਨੂੰ ਹੋਰ ਦਿਲਚਸਪ ਬਣਾਉਣ ਲਈ ਸਰਵਰ ਵਿੱਚ ਵਾਧੂ ਵਿਸ਼ੇਸ਼ਤਾਵਾਂ ਜੋੜ ਸਕਦੇ ਹੋ।

### TypeScript

ਅਸਾਈਨਮੈਂਟ ਲਈ ਇਸ ਮੌਜੂਦਾ ਸਰਵਰ ਦੀ ਵਰਤੋਂ ਕਰੋ। ਇੱਕ ਹੋਰ ਟੂਲ ਜੋੜੋ, ਫਿਰ ਪਿੰਨ ਕੀਤੇ ਕਲਾਇੰਟ ਨੂੰ ਇਸਨੂੰ ਕਾਲ ਕਰਨ ਲਈ ਵਧਾਓ:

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

ਜੋੜਨ ਲਈ ਅਧਿਕਾਰਤ ਉਦਾਹਰਨਾਂ ਵੇਖੋ [ਪ੍ਰੌਂਪਟ](https://github.com/modelcontextprotocol/csharp-sdk/tree/main/samples/EverythingServer.Core/Prompts) ਅਤੇ [ਸਰੋਤ](https://github.com/modelcontextprotocol/csharp-sdk/tree/main/samples/EverythingServer.Core/Resources).

ਨਾਲ ਹੀ, ਇਸ ਲਿੰਕ ਨੂੰ ਵੇਖੋ ਕਿ ਕਿਵੇਂ ਚਲਾਉਣਾ ਹੈ [ਪ੍ਰੌਂਪਟ ਅਤੇ ਸਰੋਤ](https://github.com/modelcontextprotocol/csharp-sdk/tree/main/src/ModelContextProtocol.Core/Client).

### Rust

ਵਿੱਚ [ਪਿਛਲੇ ਭਾਗ](../../../../03-GettingStarted/01-first-server), ਤੁਸੀਂ ਸਿੱਖਿਆ ਸੀ ਕਿ Rust ਨਾਲ ਇੱਕ ਸਧਾਰਨ MCP ਸਰਵਰ ਕਿਵੇਂ ਬਣਾਉਣਾ ਹੈ। ਤੁਸੀਂ ਉਸਨੂੰ ਅੱਗੇ ਵਧਾ ਸਕਦੇ ਹੋ ਜਾਂ Rust-ਆਧਾਰਿਤ MCP ਸਰਵਰਾਂ ਦੀਆਂ ਹੋਰ ਉਦਾਹਰਨਾਂ ਲਈ ਇਹ ਲਿੰਕ ਵੇਖ ਸਕਦੇ ਹੋ: [MCP ਸਰਵਰ ਦੀਆਂ ਉਦਾਹਰਨਾਂ](https://github.com/modelcontextprotocol/rust-sdk/tree/main/examples/servers)

## ਹੱਲ

ਵਿੱਚ **ਹੱਲ ਫੋਲਡਰ** ਵੱਖ-ਵੱਖ ਭਾਸ਼ਾਵਾਂ ਲਈ ਕਲਾਇੰਟ ਹਨ। ਕੁਝ
ਸਥਾਨਕ ਸਰਵਰ ਚਲਾਉਂਦੇ ਹਨ, ਜਦਕਿ Java ਕਲਾਇੰਟ ਵੱਖਰੇ ਤੌਰ 'ਤੇ ਚੱਲ ਰਹੇ ਸਰਵਰ ਨਾਲ ਜੁੜਦਾ ਹੈ।
ਸਮਰੱਥਾਵਾਂ ਅਤੇ ਸੈਟਅੱਪ ਵੱਖਰੇ ਹਨ; ਆਪਣੀ ਭਾਸ਼ਾ ਲਈ README ਦੀ ਪਾਲਣਾ ਕਰੋ।

### 📁 ਹੱਲ ਦਾ ਢਾਂਚਾ

ਵਿੱਚੋਂ ਕੋਈ ਭਾਸ਼ਾ ਚੁਣੋ [ਹੱਲਾਂ ਦੀ ਸੂਚੀ](./solution/README.md). ਹਰ ਹੱਲ ਵਿੱਚ
ਆਪਣੀਆਂ ਪ੍ਰੋਜੈਕਟ ਫ਼ਾਈਲਾਂ ਅਤੇ ਸੈਟਅੱਪ ਗਾਈਡ ਹੁੰਦੀ ਹੈ। `solution/server` ਡਾਇਰੈਕਟਰੀ
ਵਿੱਚ ਇੱਕ ਵਾਧੂ .NET ਸਰਵਰ ਹੈ।

### 🚀 ਹਰ ਹੱਲ ਵਿੱਚ ਕੀ ਸ਼ਾਮਲ ਹੈ

ਹਰ ਭਾਸ਼ਾ-ਵਿਸ਼ੇਸ਼ ਹੱਲ ਵਿੱਚ ਇੱਕ ਪ੍ਰੋਜੈਕਟ ਜਾਂ ਸਕ੍ਰਿਪਟ ਅਤੇ ਇੱਕ README ਸ਼ਾਮਲ ਹੁੰਦਾ ਹੈ
ਜਿਸ ਵਿੱਚ ਸੈਟਅੱਪ ਅਤੇ ਚਲਾਉਣ ਦੀਆਂ ਹਦਾਇਤਾਂ ਹੁੰਦੀਆਂ ਹਨ।

### 📖 ਹੱਲਾਂ ਦੀ ਵਰਤੋਂ

ਡਿਪੈਂਡੈਂਸੀਆਂ ਇੰਸਟਾਲ ਕਰਨ, ਬਿਲਡ ਕਰਨ ਅਤੇ ਚਲਾਉਣ ਲਈ ਚੁਣੀ ਹੋਈ ਭਾਸ਼ਾ ਦੀ README ਦੀ ਪਾਲਣਾ ਕਰੋ
ਕਲਾਇੰਟ ਨੂੰ। **TypeScript ਆਉਟਪੁੱਟ ਦੀ ਉਦਾਹਰਨ** ਵਿੱਚ ਇੱਕ ਪ੍ਰੌਂਪਟ ਆਬਜੈਕਟ ਅਤੇ ਸੁਆਗਤ ਸੁਨੇਹਾ ਸ਼ਾਮਲ ਹੈ
ਟੈਂਪਲੇਟ, ਸਰੋਤ ਟੈਕਸਟ ਅਤੇ ਇੱਕ ਟੂਲ ਨਤੀਜਾ। ਉਦਾਹਰਨ ਲਈ:

```text
Prompt:  { type: 'text', text: 'Please review this code:\n\nconsole.log("hello");' }
Resource template:  greeting
Resource:  Hello, hello!
Tool result:  { _meta: ..., content: [ { type: 'text', text: '9' } ] }
```

ਪੂਰੇ ਦਸਤਾਵੇਜ਼ਾਂ ਅਤੇ ਕਦਮ-ਦਰ-ਕਦਮ ਹਦਾਇਤਾਂ ਲਈ, ਵੇਖੋ: **[📖 ਹੱਲ ਦਸਤਾਵੇਜ਼](./solution/README.md)**

## 🎯 ਪੂਰੀਆਂ ਉਦਾਹਰਨਾਂ

ਇਹ ਸੁਤੰਤਰ ਉਦਾਹਰਨਾਂ ਵੱਖ-ਵੱਖ ਕਲਾਇੰਟ ਕਾਰਵਾਈਆਂ ਦਰਸਾਉਂਦੀਆਂ ਹਨ। ਇਹ
ਸਾਰੀਆਂ ਇੱਕੋ ਜਿਹੀਆਂ ਵਿਸ਼ੇਸ਼ਤਾਵਾਂ ਲਾਗੂ ਨਹੀਂ ਕਰਦੀਆਂ ਜਾਂ ਇੱਕੋ ਟ੍ਰਾਂਸਪੋਰਟ ਨਹੀਂ ਵਰਤਦੀਆਂ।

### ਉਪਲਬਧ ਪੂਰੀਆਂ ਉਦਾਹਰਨਾਂ

| ਭਾਸ਼ਾ | ਫ਼ਾਈਲ | ਵੇਰਵਾ |
|----------|------|-------------|
| **Java** | [`client_example_java.java`](../../../../03-GettingStarted/02-client/client_example_java.java) | Streamable HTTP ਵਰਤਣ ਵਾਲਾ Java ਕਲਾਇੰਟ |
| **C#** | [`client_example_csharp.cs`](../../../../03-GettingStarted/02-client/client_example_csharp.cs) | ਪੂਰਾ C# stdio ਟ੍ਰਾਂਸਪੋਰਟ ਵਰਤਣ ਵਾਲਾ ਕਲਾਇੰਟ, ਜਿਸ ਵਿੱਚ ਸਰਵਰ ਆਪਣੇ ਆਪ ਸ਼ੁਰੂ ਹੁੰਦਾ ਹੈ |
| **TypeScript** | [`client_example_typescript.ts`](../../../../03-GettingStarted/02-client/client_example_typescript.ts) | ਟੂਲਾਂ, ਸਰੋਤ ਅਤੇ ਪ੍ਰੌਂਪਟ ਦਾ ਪ੍ਰਦਰਸ਼ਨ ਕਰਨ ਵਾਲਾ TypeScript ਕਲਾਇੰਟ |
| **Python** | [`client_example_python.py`](../../../../03-GettingStarted/02-client/client_example_python.py) | ਸਾਰੇ ਉਪਲਬਧ ਟੂਲ ਸੂਚੀਬੱਧ ਕਰਨ ਲਈ ਪੇਜੀਨੇਸ਼ਨ ਕਰਸਰਾਂ ਦੀ ਪਾਲਣਾ ਕਰਨ ਵਾਲਾ Async Python ਕਲਾਇੰਟ |
| **Rust** | [`solution/rust/README.md`](./solution/rust/README.md) | Async ਕਾਰਵਾਈਆਂ ਲਈ Tokio ਵਰਤਣ ਵਾਲਾ ਮੌਜੂਦਾ Rust ਕਲਾਇੰਟ |

**ਇਸ ਦੀ ਥਾਂ ਕੀ ਆਇਆ:** ਦੁਹਰਾਈ ਗਈ Rust ਸੂਚੀ ਹਟਾ ਦਿੱਤੀ ਗਈ, ਕਿਉਂਕਿ ਇਹ
ਪੁਰਾਣਾ ਲਾਈਫ਼ਸਾਈਕਲ ਅਤੇ ਇੱਕ ਗ਼ੈਰ-ਮੌਜੂਦ ਨਾਲ ਲੱਗਦਾ ਸਰਵਰ ਪਾਥ ਵਰਤਦੀ ਸੀ। ਚੱਲਣਯੋਗ
[Rust ਹੱਲ](./solution/rust/README.md), ਵਰਤੋ, ਜੋ ਆਧੁਨਿਕ ਖੋਜ ਚੁਣਦਾ ਹੈ।
ਹਟਾਏ ਗਏ ਹੈਂਡਸ਼ੇਕ ਲਈ [2026-07-28 ਤਬਦੀਲੀ-ਸੂਚੀ](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
ਵੇਖੋ।

### ਪੂਰੀਆਂ ਉਦਾਹਰਨਾਂ ਨਾਲ ਸ਼ੁਰੂਆਤ

1. **ਆਪਣੀ ਪਸੰਦੀਦਾ ਭਾਸ਼ਾ ਚੁਣੋ** ਉਪਰੋਕਤ ਸਾਰਣੀ ਵਿੱਚੋਂ
2. **ਪੂਰੀ ਉਦਾਹਰਨ ਫ਼ਾਈਲ ਦੀ ਸਮੀਖਿਆ ਕਰੋ** ਪੂਰੀ ਲਾਗੂਕਰਨ ਨੂੰ ਸਮਝਣ ਲਈ
3. **ਉਦਾਹਰਨ ਚਲਾਓ** ਦੀ ਵਰਤੋਂ ਕਰਕੇ [`complete_examples.md`](./complete_examples.md)
   ਜਾਂ Rust ਹੱਲ ਗਾਈਡ ਦੀ ਵਰਤੋਂ ਕਰੋ
4. **ਸੋਧੋ ਅਤੇ ਵਧਾਓ** ਆਪਣੀ ਖ਼ਾਸ ਲੋੜ ਮੁਤਾਬਕ ਉਦਾਹਰਨ ਨੂੰ

ਇਨ੍ਹਾਂ ਉਦਾਹਰਨਾਂ ਨੂੰ ਚਲਾਉਣ ਅਤੇ ਆਪਣੀ ਲੋੜ ਮੁਤਾਬਕ ਬਣਾਉਣ ਬਾਰੇ ਵਿਸਤ੍ਰਿਤ ਦਸਤਾਵੇਜ਼ਾਂ ਲਈ, ਵੇਖੋ: **[📖 ਪੂਰੀਆਂ ਉਦਾਹਰਨਾਂ ਦੇ ਦਸਤਾਵੇਜ਼](./complete_examples.md)**

### 💡 ਹੱਲ ਬਨਾਮ ਪੂਰੀਆਂ ਉਦਾਹਰਨਾਂ

| **ਹੱਲ ਫੋਲਡਰ** | **ਪੂਰੀਆਂ ਉਦਾਹਰਨਾਂ** |
|--------------------|--------------------- |
| ਬਿਲਡ ਫ਼ਾਈਲਾਂ ਸਮੇਤ ਪੂਰਾ ਪ੍ਰੋਜੈਕਟ ਢਾਂਚਾ | ਇੱਕੋ ਫ਼ਾਈਲ ਵਿੱਚ ਲਾਗੂਕਰਨ |
| ਨਿਰਭਰਤਾਵਾਂ ਸਮੇਤ ਚਲਾਉਣ ਲਈ ਤਿਆਰ | ਕੇਂਦ੍ਰਿਤ ਕੋਡ ਉਦਾਹਰਨਾਂ |
| ਭਾਸ਼ਾ-ਵਿਸ਼ੇਸ਼ ਪ੍ਰੋਜੈਕਟ | ਸਿੱਖਿਆਦਾਇਕ ਹਵਾਲਾ |
| ਭਾਸ਼ਾ-ਵਿਸ਼ੇਸ਼ ਟੂਲਿੰਗ | ਵੱਖ-ਵੱਖ ਭਾਸ਼ਾਵਾਂ ਦੀ ਤੁਲਨਾ |

ਦੋਵੇਂ ਤਰੀਕੇ ਲਾਭਦਾਇਕ ਹਨ—ਵਰਤੋ **ਹੱਲ ਫੋਲਡਰ** ਪੂਰੇ ਪ੍ਰੋਜੈਕਟਾਂ ਲਈ ਅਤੇ **ਪੂਰੀਆਂ ਉਦਾਹਰਨਾਂ** ਸਿੱਖਣ ਅਤੇ ਹਵਾਲੇ ਲਈ।

## ਮੁੱਖ ਸਿੱਖਿਆਵਾਂ

ਇਸ ਅਧਿਆਇ ਵਿੱਚ ਕਲਾਇੰਟਾਂ ਬਾਰੇ ਮੁੱਖ ਸਿੱਖਿਆਵਾਂ ਇਹ ਹਨ:

- ਸਰਵਰ ਦੀਆਂ ਵਿਸ਼ੇਸ਼ਤਾਵਾਂ ਖੋਜਣ ਅਤੇ ਉਨ੍ਹਾਂ ਨੂੰ ਵਰਤਣ, ਦੋਹਾਂ ਲਈ ਵਰਤੇ ਜਾ ਸਕਦੇ ਹਨ।
- ਆਪਣੇ ਆਪ ਸ਼ੁਰੂ ਹੋਣ ਦੇ ਨਾਲ ਹੀ ਸਰਵਰ ਵੀ ਸ਼ੁਰੂ ਕਰ ਸਕਦੇ ਹਨ (ਜਿਵੇਂ ਇਸ ਅਧਿਆਇ ਵਿੱਚ) ਪਰ ਕਲਾਇੰਟ ਚੱਲ ਰਹੇ ਸਰਵਰਾਂ ਨਾਲ ਵੀ ਜੁੜ ਸਕਦੇ ਹਨ।
- ਪਿਛਲੇ ਅਧਿਆਇ ਵਿੱਚ ਦੱਸੇ Inspector ਵਰਗੇ ਵਿਕਲਪਾਂ ਦੇ ਨਾਲ-ਨਾਲ ਸਰਵਰ ਦੀਆਂ ਸਮਰੱਥਾਵਾਂ ਦੀ ਜਾਂਚ ਕਰਨ ਦਾ ਇਹ ਇੱਕ ਵਧੀਆ ਤਰੀਕਾ ਹੈ।

## ਆਪਣੀ ਸਮਝ ਦੀ ਜਾਂਚ ਕਰੋ

ਕਿਸੇ ਟੂਲ ਨੂੰ ਕਾਲ ਕਰਨ ਤੋਂ ਪਹਿਲਾਂ ਟੂਲਾਂ ਦੀ ਸੂਚੀ ਕਿਉਂ ਬਣਾਈਏ? ਸੂਚੀ ਕਲਾਇੰਟ ਨੂੰ ਦੱਸਦੀ ਹੈ ਕਿ ਕਿਹੜੇ ਟੂਲ
ਉਪਲਬਧ ਹਨ ਅਤੇ ਹਰ ਟੂਲ ਨੂੰ ਕਿਹੜੀ ਇਨਪੁੱਟ ਦੀ ਲੋੜ ਹੈ।

## ਵਾਧੂ ਸਰੋਤ

- [MCP ਵਿੱਚ ਕਲਾਇੰਟ ਬਣਾਉਣਾ](https://modelcontextprotocol.io/quickstart/client)

## ਨਮੂਨੇ

- [Java ਕੈਲਕੁਲੇਟਰ](../samples/java/calculator/README.md)
- [.NET ਕੈਲਕੁਲੇਟਰ](../../../../03-GettingStarted/samples/csharp)
- [JavaScript ਕੈਲਕੁਲੇਟਰ](../samples/javascript/README.md)
- [TypeScript ਕੈਲਕੁਲੇਟਰ](../samples/typescript/README.md)
- [Python ਕੈਲਕੁਲੇਟਰ](../../../../03-GettingStarted/samples/python)
- [Rust ਕੈਲਕੁਲੇਟਰ](../../../../03-GettingStarted/samples/rust)

## ਅੱਗੇ ਕੀ

- ਅਗਲਾ: [LLM ਨਾਲ ਕਲਾਇੰਟ ਬਣਾਉਣਾ](../03-llm-client/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->