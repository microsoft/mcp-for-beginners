# MCP ਨਾਲ ਸ਼ੁਰੂਆਤ

ਇਹ ਪਾਠ ਇਸ ਲਈ ਹੈ [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**ਪੱਧਰ:** ਸ਼ੁਰੂਆਤੀ। **ਅਨੁਮਾਨਿਤ ਸਮਾਂ:** ਸੈੱਟਅੱਪ ਦੇ ਸਮੇਂ ਤੋਂ ਬਿਨਾਂ 45–90 ਮਿੰਟ।
**ਪੂਰਵ-ਲੋੜ:** [ਮੁੱਖ ਧਾਰਨਾਵਾਂ](../../01-CoreConcepts/README.md) ਅਤੇ ਮੁੱਢਲੀ
ਆਪਣੀ ਚੁਣੀ ਹੋਈ ਭਾਸ਼ਾ ਵਿੱਚ ਪ੍ਰੋਗਰਾਮਿੰਗ।

**ਸਿੱਖਣ ਦਾ ਸਫ਼ਰ:** [ਪਿਛਲਾ: ਮੁੱਖ ਧਾਰਨਾਵਾਂ](../../01-CoreConcepts/README.md) |
[ਅਗਲਾ: ਕਲਾਇੰਟ ਬਣਾਓ](../02-client/README.md).

Model Context Protocol ਨਾਲ ਆਪਣੇ ਪਹਿਲੇ ਕਦਮਾਂ ਵਿੱਚ ਤੁਹਾਡਾ ਸੁਆਗਤ ਹੈ (MCP)! ਭਾਵੇਂ ਤੁਸੀਂ MCP ਲਈ ਨਵੇਂ ਹੋ ਜਾਂ ਆਪਣੀ ਸਮਝ ਨੂੰ ਹੋਰ ਡੂੰਘਾ ਕਰਨਾ ਚਾਹੁੰਦੇ ਹੋ, ਇਹ ਗਾਈਡ ਤੁਹਾਨੂੰ ਸੈੱਟਅੱਪ ਅਤੇ ਵਿਕਾਸ ਦੀ ਜ਼ਰੂਰੀ ਪ੍ਰਕਿਰਿਆ ਵਿੱਚੋਂ ਲੰਘਾਏਗੀ। ਤੁਸੀਂ ਜਾਣੋਗੇ ਕਿ MCP AI ਮਾਡਲਾਂ ਅਤੇ ਐਪਲੀਕੇਸ਼ਨਾਂ ਵਿਚਕਾਰ ਨਿਰਵਿਘਨ ਏਕੀਕਰਨ ਕਿਵੇਂ ਸੰਭਵ ਕਰਦਾ ਹੈ, ਅਤੇ MCP-ਆਧਾਰਿਤ ਹੱਲ ਬਣਾਉਣ ਅਤੇ ਪਰਖਣ ਲਈ ਆਪਣਾ ਵਾਤਾਵਰਣ ਜਲਦੀ ਕਿਵੇਂ ਤਿਆਰ ਕਰਨਾ ਹੈ।

> ਸੰਖੇਪ; ਜੇ ਤੁਸੀਂ AI ਐਪਾਂ ਬਣਾਉਂਦੇ ਹੋ, ਤਾਂ ਤੁਹਾਨੂੰ ਪਤਾ ਹੋਵੇਗਾ ਕਿ ਤੁਸੀਂ ਆਪਣੇ LLM ਵਿੱਚ ਟੂਲ ਅਤੇ ਹੋਰ ਸਰੋਤ ਜੋੜ ਸਕਦੇ ਹੋ (ਵੱਡਾ ਭਾਸ਼ਾਈ ਮਾਡਲ)ਤਾਂ ਜੋ LLM ਨੂੰ ਹੋਰ ਜਾਣਕਾਰੀ ਮਿਲੇ। ਪਰ ਜੇ ਤੁਸੀਂ ਉਹ ਟੂਲ ਅਤੇ ਸਰੋਤ ਕਿਸੇ ਸਰਵਰ 'ਤੇ ਰੱਖਦੇ ਹੋ, ਤਾਂ ਐਪ ਅਤੇ ਸਰਵਰ ਦੀਆਂ ਸਮਰੱਥਾਵਾਂ ਕਿਸੇ ਵੀ ਅਜਿਹੇ ਕਲਾਇੰਟ ਵੱਲੋਂ ਵਰਤੀਆਂ ਜਾ ਸਕਦੀਆਂ ਹਨ/LLM ਤੋਂ ਬਿਨਾਂ।

## ਜਾਣ-ਪਛਾਣ

ਇਹ ਪਾਠ ਤੁਹਾਨੂੰ ਇੱਕ ਬੁਨਿਆਦੀ MCP ਸਰਵਰ ਬਣਾਉਣ ਅਤੇ ਪਰਖਣ ਬਾਰੇ ਦੱਸਦਾ ਹੈ।
ਅਗਲੇ ਪਾਠ ਵਿੱਚ ਇਸ ਨਾਲ ਜੁੜਨ ਵਾਲਾ ਕਲਾਇੰਟ ਪੇਸ਼ ਕੀਤਾ ਗਿਆ ਹੈ।

Model Context Protocol (MCP) ਇੱਕ ਖੁੱਲ੍ਹਾ ਪ੍ਰੋਟੋਕੋਲ ਹੈ ਜੋ ਮਿਆਰੀ ਬਣਾਉਂਦਾ ਹੈ ਕਿ ਐਪਲੀਕੇਸ਼ਨਾਂ LLMs ਨੂੰ ਸੰਦਰਭ ਕਿਵੇਂ ਦਿੰਦੀਆਂ ਹਨ। MCP ਨੂੰ AI ਐਪਲੀਕੇਸ਼ਨਾਂ ਲਈ USB-C ਪੋਰਟ ਵਾਂਗ ਸਮਝੋ—ਇਹ AI ਮਾਡਲਾਂ ਨੂੰ ਵੱਖ-ਵੱਖ ਡਾਟਾ ਸਰੋਤਾਂ ਅਤੇ ਟੂਲਾਂ ਨਾਲ ਜੋੜਨ ਦਾ ਇੱਕ ਮਿਆਰੀ ਤਰੀਕਾ ਦਿੰਦਾ ਹੈ।

## ਸਿੱਖਣ ਦੇ ਉਦੇਸ਼

ਇਸ ਪਾਠ ਦੇ ਅੰਤ ਤੱਕ, ਤੁਸੀਂ ਇਹ ਕਰ ਸਕੋਗੇ:

- C ਵਿੱਚ MCP ਲਈ ਵਿਕਾਸ ਵਾਤਾਵਰਣ ਸੈੱਟ ਅੱਪ ਕਰਨਾ#, Java, Python, TypeScript ਅਤੇ Rust
- ਭਾਸ਼ਾ-ਵਿਸ਼ੇਸ਼ ਟੂਲਾਂ ਅਤੇ ਸਰੋਤਾਂ ਵਾਲਾ ਸਥਾਨਕ MCP ਸਰਵਰ ਬਣਾਉਣਾ
- ਸਰਵਰ ਦੀ ਜਾਂਚ ਕਰਨਾ ਅਤੇ ਸੈੱਟਅੱਪ ਦੀਆਂ ਆਮ ਸਮੱਸਿਆਵਾਂ ਹੱਲ ਕਰਨਾ

## ਆਪਣਾ MCP ਵਾਤਾਵਰਣ ਸੈੱਟ ਅੱਪ ਕਰਨਾ

MCP ਨਾਲ ਕੰਮ ਸ਼ੁਰੂ ਕਰਨ ਤੋਂ ਪਹਿਲਾਂ, ਆਪਣਾ ਵਿਕਾਸ ਵਾਤਾਵਰਣ ਤਿਆਰ ਕਰਨਾ ਅਤੇ ਬੁਨਿਆਦੀ ਕਾਰਜ-ਪ੍ਰਵਾਹ ਸਮਝਣਾ ਮਹੱਤਵਪੂਰਨ ਹੈ। ਇਹ ਭਾਗ ਤੁਹਾਨੂੰ ਸ਼ੁਰੂਆਤੀ ਸੈੱਟਅੱਪ ਦੇ ਕਦਮਾਂ ਵਿੱਚੋਂ ਲੰਘਾਏਗਾ, ਤਾਂ ਜੋ MCP ਨਾਲ ਤੁਹਾਡੀ ਸ਼ੁਰੂਆਤ ਸੁਚਾਰੂ ਹੋਵੇ।

### ਪੂਰਵ-ਲੋੜਾਂ

MCP ਵਿਕਾਸ ਵਿੱਚ ਕਦਮ ਰੱਖਣ ਤੋਂ ਪਹਿਲਾਂ, ਯਕੀਨੀ ਬਣਾਓ ਕਿ ਤੁਹਾਡੇ ਕੋਲ ਇਹ ਹਨ:

- **ਵਿਕਾਸ ਵਾਤਾਵਰਣ**: ਆਪਣੀ ਚੁਣੀ ਹੋਈ ਭਾਸ਼ਾ ਲਈ (C#, Java, Python, TypeScript ਜਾਂ Rust)
- **IDE/ਐਡੀਟਰ**: Visual Studio, Visual Studio Code, IntelliJ, Eclipse, PyCharm ਜਾਂ ਕੋਈ ਵੀ ਆਧੁਨਿਕ ਕੋਡ ਐਡੀਟਰ
- **ਪੈਕੇਜ ਮੈਨੇਜਰ**: NuGet, Maven/Gradle, pip, npm/yarn ਜਾਂ Cargo
- **API ਕੁੰਜੀਆਂ**: ਸਥਾਨਕ ਸਰਵਰ ਲਈ ਲੋੜੀਂਦੀਆਂ ਨਹੀਂ। AI ਸੇਵਾ ਨੂੰ ਕਾਲ ਕਰਨ ਵਾਲੀਆਂ ਉਦਾਹਰਣਾਂ ਲਈ ਕੁੰਜੀ ਦੀ ਲੋੜ ਹੋ ਸਕਦੀ ਹੈ; ਇਸਨੂੰ ਕਦੇ ਵੀ ਸਰੋਤ ਕੋਡ ਕੰਟਰੋਲ ਵਿੱਚ ਕਮਿਟ ਨਾ ਕਰੋ।
  ਸੇਵਾ ਨੂੰ ਕਾਲ ਕਰਨ ਵਾਲੀਆਂ ਉਦਾਹਰਣਾਂ ਲਈ ਕੁੰਜੀ ਦੀ ਲੋੜ ਹੋ ਸਕਦੀ ਹੈ; ਇਸਨੂੰ ਕਦੇ ਵੀ ਸਰੋਤ ਕੋਡ ਕੰਟਰੋਲ ਵਿੱਚ ਕਮਿਟ ਨਾ ਕਰੋ।

## ਬੁਨਿਆਦੀ MCP ਸਰਵਰ ਦੀ ਬਣਤਰ

ਇੱਕ MCP ਸਰਵਰ ਵਿੱਚ ਆਮ ਤੌਰ 'ਤੇ ਇਹ ਸ਼ਾਮਲ ਹੁੰਦਾ ਹੈ:

- **ਸਰਵਰ ਕੌਂਫਿਗਰੇਸ਼ਨ**: ਪੋਰਟ, ਪ੍ਰਮਾਣੀਕਰਨ ਅਤੇ ਹੋਰ ਸੈਟਿੰਗਾਂ ਸੈੱਟ ਕਰੋ
- **ਸਰੋਤ**: LLMs ਲਈ ਉਪਲਬਧ ਕਰਵਾਇਆ ਡਾਟਾ ਅਤੇ ਸੰਦਰਭ
- **ਟੂਲ**: ਉਹ ਕਾਰਜਸ਼ੀਲਤਾ ਜਿਸਨੂੰ ਮਾਡਲ ਵਰਤ ਸਕਦੇ ਹਨ
- **ਪ੍ਰੋਂਪਟ**: ਟੈਕਸਟ ਤਿਆਰ ਕਰਨ ਜਾਂ ਬਣਤਰ ਦੇਣ ਲਈ ਟੈਂਪਲੇਟ

ਅਭਿਆਸ ਵਿੱਚ, ਤੁਸੀਂ ਸਰਵਰ ਬਣਾਓਗੇ, ਇੱਕ ਟੂਲ ਰਜਿਸਟਰ ਕਰੋਗੇ ਅਤੇ ਇਸਨੂੰ ਸ਼ੁਰੂ ਕਰੋਗੇ ਤਾਂ ਜੋ ਇਹ
ਬੇਨਤੀਆਂ ਸੰਭਾਲ ਸਕੇ। TypeScript ਉਦਾਹਰਣ ਇੱਕ greeting ਸਰੋਤ ਵੀ ਰਜਿਸਟਰ ਕਰਦੀ ਹੈ
ਅਤੇ ਇੱਕ ਕੋਡ-ਸਮੀਖਿਆ ਪ੍ਰੋਂਪਟ।

### ਇੱਕ ਬੇਨਤੀ ਅਤੇ ਜਵਾਬ ਕਿਹੋ ਜਿਹੇ ਦਿਸਦੇ ਹਨ

SDK ਤੁਹਾਡੇ ਲਈ JSON-RPC envelope ਬਣਾਉਂਦਾ ਹੈ, ਪਰ ਲੌਗ ਜਾਂ Inspector traces ਪੜ੍ਹਦੇ ਸਮੇਂ ਇਸਨੂੰ ਪਛਾਣਨਾ
ਮਦਦਗਾਰ ਹੁੰਦਾ ਹੈ। ਇੱਥੇ ਇੱਕ `tools/call` ਉਸ
`add` ਟੂਲ ਦੀ ਬੇਨਤੀ ਹੈ ਜਿਸਨੂੰ ਤੁਸੀਂ ਬਣਾਓਗੇ, ਜਿਸ ਤੋਂ ਬਾਅਦ ਇਸਦਾ ਨਤੀਜਾ ਹੈ। ਇਸਦੀ ਬਣਤਰ
ਕੋਰਸ ਦੇ [ਸਾਂਝੇ wire transcript ਨਾਲ ਮੇਲ ਖਾਂਦੀ ਹੈ](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json).

```json
{
  "jsonrpc": "2.0",
  "id": 4,
  "method": "tools/call",
  "params": {
    "name": "add",
    "arguments": { "a": 5, "b": 3 },
    "_meta": {
      "io.modelcontextprotocol/protocolVersion": "2026-07-28",
      "io.modelcontextprotocol/clientCapabilities": {},
      "io.modelcontextprotocol/clientInfo": { "name": "my-client", "version": "1.0.0" }
    }
  }
}
```

```json
{
  "jsonrpc": "2.0",
  "id": 4,
  "result": {
    "resultType": "complete",
    "content": [{ "type": "text", "text": "8" }],
    "_meta": {
      "io.modelcontextprotocol/serverInfo": { "name": "Demo", "version": "1.0.0" }
    }
  }
}
```

| ਫੀਲਡ | ਇਸਦਾ ਅਰਥ |
| --- | --- |
| `jsonrpc`, `id` | JSON-RPC 2.0 framing। ਜਵਾਬ ਬੇਨਤੀ ਦੇ `id` ਨੂੰ ਦੁਹਰਾਉਂਦਾ ਹੈ ਤਾਂ ਜੋ ਕਲਾਇੰਟ ਉਹਨਾਂ ਦਾ ਮੇਲ ਕਰ ਸਕੇ। ਮੁੜ ਕੋਸ਼ਿਸ਼ ਵਿੱਚ ਨਵਾਂ `id`. |
| `method`, `params.name`, `params.arguments` | ਕੀ ਕਰਨਾ ਹੈ: ਇਸ `add` ਟੂਲ ਨੂੰ ਇਹਨਾਂ ਆਰਗੂਮੈਂਟਾਂ ਨਾਲ ਕਾਲ ਕਰੋ। |
| `_meta` › `protocolVersion` | ਹਰ ਬੇਨਤੀ ਲਈ ਲਾਜ਼ਮੀ। ਜੇ ਸਰਵਰ ਇਸ ਵਰਜਨ ਦਾ ਸਮਰਥਨ ਨਹੀਂ ਕਰਦਾ, ਤਾਂ ਇਹ ਜਵਾਬ ਦਿੰਦਾ ਹੈ `-32022` । |
| `_meta` › `clientCapabilities` | ਹਰ ਬੇਨਤੀ ਲਈ ਲਾਜ਼ਮੀ, ਭਾਵੇਂ ਖਾਲੀ ਹੋਵੇ। ਸਰਵਰਾਂ ਨੂੰ ਪਹਿਲਾਂ ਦੀਆਂ ਬੇਨਤੀਆਂ ਦੇ ਆਧਾਰ 'ਤੇ ਸਮਰੱਥਾਵਾਂ ਦਾ ਅਨੁਮਾਨ ਨਹੀਂ ਲਗਾਉਣਾ ਚਾਹੀਦਾ। |
| `_meta` › `clientInfo` | ਵਿਕਲਪਿਕ। ਕਲਾਇੰਟਾਂ ਨੂੰ ਇਹ ਭੇਜਣਾ ਚਾਹੀਦਾ ਹੈ। ਇਹ ਆਪਣੀ ਦੱਸੀ ਹੋਈ ਜਾਣਕਾਰੀ ਹੈ ਅਤੇ ਇਸਦੀ ਪੁਸ਼ਟੀ ਨਹੀਂ ਕੀਤੀ ਜਾਂਦੀ, ਇਸ ਲਈ ਸਰਵਰਾਂ ਨੂੰ ਇਸਨੂੰ ਸੁਰੱਖਿਆ ਫ਼ੈਸਲਿਆਂ ਲਈ ਨਹੀਂ ਵਰਤਣਾ ਚਾਹੀਦਾ। ਪ੍ਰਮਾਣ-ਪੱਤਰ ਇੱਥੇ ਨਹੀਂ, ਸਗੋਂ HTTP ਵਰਗੇ ਟ੍ਰਾਂਸਪੋਰਟ ਵਿੱਚ ਭੇਜੇ ਜਾਂਦੇ ਹਨ `Authorization` header ਵਿੱਚ। |
| `result.resultType` | 2026-07-28 ਦੇ ਨਤੀਜਿਆਂ ਵਿੱਚ ਲਾਜ਼ਮੀ। `complete` ਦਾ ਮਤਲਬ ਹੈ ਕਿ ਇਹ ਅੰਤਿਮ ਜਵਾਬ ਹੈ। |
| `result.content` | ਟੂਲ ਦਾ ਆਉਟਪੁੱਟ। ਅਸਫਲ ਟੂਲ ਕਾਲ ਵੀ ਨਤੀਜਾ ਹੁੰਦੀ ਹੈ, ਜਿਸ ਵਿੱਚ `isError: true`. |
| `result._meta` › `serverInfo` | ਵਿਕਲਪਿਕ। ਸਰਵਰਾਂ ਨੂੰ ਇਹ ਭੇਜਣਾ ਚਾਹੀਦਾ ਹੈ; ਇਹ ਆਪਣੀ ਦੱਸੀ ਹੋਈ ਜਾਣਕਾਰੀ ਹੈ, ਜਿਵੇਂ `clientInfo`. |

ਇਸ ਬੇਨਤੀ ਤੋਂ ਪਹਿਲਾਂ ਕੋਈ `initialize` handshake ਨਹੀਂ ਹੁੰਦਾ ਅਤੇ ਕੋਈ session ID ਨਹੀਂ ਹੁੰਦੀ: ਹਰ
ਬੇਨਤੀ ਆਪਣਾ ਵਰਜਨ ਅਤੇ ਸਮਰੱਥਾਵਾਂ ਨਾਲ ਲਿਆਉਂਦੀ ਹੈ। HTTP ਉੱਤੇ ਇਹੋ ਮੁੱਲ
ਵਿੱਚ ਵੀ ਦਰਸਾਏ ਜਾਂਦੇ ਹਨ `Mcp-Method`, `Mcp-Name`, ਅਤੇ `MCP-Protocol-Version`
headers, ਜਿਨ੍ਹਾਂ ਬਾਰੇ ਤੁਸੀਂ [HTTP streaming](../06-http-streaming/README.md).
ਪ੍ਰਤੀ-ਬੇਨਤੀ ਫੀਲਡਾਂ ਦੀ ਪੂਰੀ ਸੂਚੀ ਲਈ ਵੇਖੋ
[ਆਮ ਫੀਲਡ: `_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta).

## ਜਾਂਚ ਅਤੇ ਡੀਬੱਗਿੰਗ

ਆਪਣੇ MCP ਸਰਵਰ ਦੀ ਜਾਂਚ ਸ਼ੁਰੂ ਕਰਨ ਤੋਂ ਪਹਿਲਾਂ, ਉਪਲਬਧ ਟੂਲਾਂ ਅਤੇ ਡੀਬੱਗਿੰਗ ਦੇ ਸਭ ਤੋਂ ਵਧੀਆ ਤਰੀਕਿਆਂ ਨੂੰ ਸਮਝਣਾ ਮਹੱਤਵਪੂਰਨ ਹੈ। ਪ੍ਰਭਾਵਸ਼ਾਲੀ ਜਾਂਚ ਯਕੀਨੀ ਬਣਾਉਂਦੀ ਹੈ ਕਿ ਤੁਹਾਡਾ ਸਰਵਰ ਉਮੀਦ ਮੁਤਾਬਕ ਕੰਮ ਕਰੇ ਅਤੇ ਸਮੱਸਿਆਵਾਂ ਨੂੰ ਜਲਦੀ ਪਛਾਣਨ ਤੇ ਹੱਲ ਕਰਨ ਵਿੱਚ ਮਦਦ ਕਰਦੀ ਹੈ। ਅਗਲਾ ਭਾਗ ਤੁਹਾਡੇ MCP ਲਾਗੂਕਰਨ ਦੀ ਪੁਸ਼ਟੀ ਕਰਨ ਲਈ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੇ ਤਰੀਕੇ ਦੱਸਦਾ ਹੈ।

MCP ਤੁਹਾਡੇ ਸਰਵਰਾਂ ਦੀ ਜਾਂਚ ਅਤੇ ਡੀਬੱਗ ਕਰਨ ਲਈ ਇਹ ਟੂਲ ਦਿੰਦਾ ਹੈ:

- **Inspector ਟੂਲ**, ਇਹ ਗ੍ਰਾਫ਼ਿਕਲ ਇੰਟਰਫੇਸ ਤੁਹਾਨੂੰ ਆਪਣੇ ਸਰਵਰ ਨਾਲ ਜੁੜਨ ਅਤੇ ਆਪਣੇ ਟੂਲਾਂ, ਪ੍ਰੋਂਪਟਾਂ ਤੇ ਸਰੋਤਾਂ ਦੀ ਜਾਂਚ ਕਰਨ ਦਿੰਦਾ ਹੈ।
- **curl**, ਤੁਸੀਂ curl ਵਰਗੇ ਕਮਾਂਡ-ਲਾਈਨ ਟੂਲ ਜਾਂ HTTP ਕਮਾਂਡਾਂ ਬਣਾਉਣ ਅਤੇ ਚਲਾਉਣ ਦੇ ਯੋਗ ਹੋਰ ਕਲਾਇੰਟਾਂ ਰਾਹੀਂ ਵੀ ਆਪਣੇ ਸਰਵਰ ਨਾਲ ਜੁੜ ਸਕਦੇ ਹੋ।

### MCP Inspector ਦੀ ਵਰਤੋਂ

ਇਹ [MCP Inspector](https://github.com/modelcontextprotocol/inspector) ਇੱਕ ਵਿਜ਼ੂਅਲ ਜਾਂਚ ਟੂਲ ਹੈ ਜੋ ਤੁਹਾਡੀ ਮਦਦ ਕਰਦਾ ਹੈ:

1. **ਸਰਵਰ ਦੀਆਂ ਸਮਰੱਥਾਵਾਂ ਖੋਜੋ**: ਉਪਲਬਧ ਸਰੋਤਾਂ, ਟੂਲਾਂ ਅਤੇ ਪ੍ਰੋਂਪਟਾਂ ਨੂੰ ਆਪਣੇ ਆਪ ਖੋਜੋ
2. **ਟੂਲ ਦੇ ਚੱਲਣ ਦੀ ਜਾਂਚ ਕਰੋ**: ਵੱਖ-ਵੱਖ ਪੈਰਾਮੀਟਰ ਅਜ਼ਮਾਓ ਅਤੇ ਜਵਾਬ ਅਸਲ ਸਮੇਂ ਵਿੱਚ ਵੇਖੋ
3. **ਸਰਵਰ ਦਾ ਮੈਟਾਡਾਟਾ ਵੇਖੋ**: ਸਰਵਰ ਦੀ ਜਾਣਕਾਰੀ, ਸਕੀਮਾਂ ਅਤੇ ਕੌਂਫਿਗਰੇਸ਼ਨਾਂ ਦੀ ਜਾਂਚ ਕਰੋ

```bash
# ex TypeScript, installing and running MCP Inspector
npx @modelcontextprotocol/inspector@2.18.0 node build/index.js
```

ਤਿਆਰ ਕੀਤੇ [TypeScript ਹੱਲ](./solution/typescript/README.md).
Inspector ਵਿੱਚ ਆਧੁਨਿਕ ਪ੍ਰੋਟੋਕੋਲ ਯੁੱਗ ਚੁਣੋ, ਫਿਰ ਸਰਵਰ ਨਾਲ ਜੁੜੋ ਅਤੇ
ਇਸਦੇ ਟੂਲਾਂ ਦੀ ਸੂਚੀ ਵੇਖੋ। ਜੇ ਤੁਹਾਡੀ npm registry ਵਿੱਚ ਵਰਜਨ 2.18.0 ਉਪਲਬਧ ਨਹੀਂ ਹੈ, ਤਾਂ ਵੇਖੋ
ਇਸ [Inspector ਪਾਠ](../13-mcp-inspector/README.md#installation) ਵਿੱਚ ਦਿੱਤਾ
ਅਧਿਕਾਰਤ ਰਿਲੀਜ਼ ਵਾਲਾ ਵਿਕਲਪ।

ਇਹ ਪੁਰਾਣਾ Inspector 0.8.0 ਸਕ੍ਰੀਨਸ਼ਾਟ ਜੁੜੇ ਹੋਏ stdio ਸਰਵਰ ਨੂੰ ਦਿਖਾਉਂਦਾ ਹੈ:
ਹਰਾ **ਜੁੜਿਆ ਹੋਇਆ** ਸੂਚਕ ਦਿਸ ਰਿਹਾ ਹੈ। ਇਸਦਾ ਲੇਆਉਟ ਅਤੇ ਟੈਬਾਂ
Inspector 2.18.0 ਲਈ ਹਵਾਲਾ ਨਹੀਂ ਹਨ।

![Inspector 0.8.0 ਵਿੱਚ ਜੁੜਿਆ ਹੋਇਆ stdio ਸਰਵਰ ਅਤੇ ਹਰਾ ਜੁੜਿਆ ਹੋਇਆ ਸੂਚਕ ਦਿਖਾਇਆ ਗਿਆ ਹੈ।](../../../../translated_images/pa/connected.73d1e042c24075d3.webp)

## ਸੈੱਟਅੱਪ ਦੀਆਂ ਆਮ ਸਮੱਸਿਆਵਾਂ ਅਤੇ ਹੱਲ

| ਸਮੱਸਿਆ | ਸੰਭਾਵੀ ਹੱਲ |
|-------|-------------------|
| ਕਨੈਕਸ਼ਨ ਰੱਦ ਹੋਇਆ | ਜਾਂਚੋ ਕਿ ਸਰਵਰ ਚੱਲ ਰਿਹਾ ਹੈ ਅਤੇ ਪੋਰਟ ਸਹੀ ਹੈ |
| ਟੂਲ ਚਲਾਉਣ ਦੀਆਂ ਗਲਤੀਆਂ | ਪੈਰਾਮੀਟਰ ਦੀ ਪੁਸ਼ਟੀ ਅਤੇ ਗਲਤੀ ਸੰਭਾਲ ਦੀ ਸਮੀਖਿਆ ਕਰੋ |
| ਪ੍ਰਮਾਣੀਕਰਨ ਅਸਫਲਤਾਵਾਂ | API ਕੁੰਜੀਆਂ ਅਤੇ ਅਨੁਮਤੀਆਂ ਦੀ ਪੁਸ਼ਟੀ ਕਰੋ |
| ਸਕੀਮਾ ਦੀ ਪੁਸ਼ਟੀ ਦੀਆਂ ਗਲਤੀਆਂ | ਯਕੀਨੀ ਬਣਾਓ ਕਿ ਪੈਰਾਮੀਟਰ ਪਰਿਭਾਸ਼ਿਤ ਸਕੀਮਾ ਨਾਲ ਮੇਲ ਖਾਂਦੇ ਹਨ |
| ਸਰਵਰ ਸ਼ੁਰੂ ਨਹੀਂ ਹੋ ਰਿਹਾ | ਪੋਰਟਾਂ ਦੇ ਟਕਰਾਅ ਜਾਂ ਗੁੰਮ ਨਿਰਭਰਤਾਵਾਂ ਦੀ ਜਾਂਚ ਕਰੋ |
| CORS ਗਲਤੀਆਂ | ਵੱਖ-ਵੱਖ ਮੂਲਾਂ ਤੋਂ ਆਉਣ ਵਾਲੀਆਂ ਬੇਨਤੀਆਂ ਲਈ ਢੁਕਵੇਂ CORS headers ਕੌਂਫਿਗਰ ਕਰੋ |
| ਪ੍ਰਮਾਣੀਕਰਨ ਸੰਬੰਧੀ ਸਮੱਸਿਆਵਾਂ | ਟੋਕਨ ਦੀ ਵੈਧਤਾ ਅਤੇ ਅਨੁਮਤੀਆਂ ਦੀ ਪੁਸ਼ਟੀ ਕਰੋ |

## ਸਥਾਨਕ ਵਿਕਾਸ

ਸਥਾਨਕ ਵਿਕਾਸ ਲਈ, ਕਲਾਇੰਟ ਸਰਵਰ ਨੂੰ subprocess ਵਜੋਂ ਸ਼ੁਰੂ ਕਰ ਸਕਦਾ ਹੈ ਅਤੇ
ਮਿਆਰੀ ਇਨਪੁੱਟ ਅਤੇ ਆਉਟਪੁੱਟ ਰਾਹੀਂ ਸੁਨੇਹਿਆਂ ਦਾ ਲੈਣ-ਦੇਣ ਕਰ ਸਕਦਾ ਹੈ (stdio)।
[TypeScript ਹੱਲ](./solution/typescript/README.md) ਇਸਨੂੰ ਬਣਾਉਣ ਦਾ ਤਰੀਕਾ ਸਮਝਾਉਂਦਾ ਹੈ
ਅਤੇ ਚਲਾਉਣਾ। ਇਹ stdin ਉੱਤੇ MCP ਸੁਨੇਹਿਆਂ ਦੀ ਉਡੀਕ ਕਰਦਾ ਹੈ ਅਤੇ HTTP ਪੋਰਟ ਨਹੀਂ ਖੋਲ੍ਹਦਾ;
ਇਸ ਨਾਲ ਬ੍ਰਾਊਜ਼ਰ URL ਰਾਹੀਂ ਜੁੜਨ ਦੀ ਕੋਸ਼ਿਸ਼ ਨਾ ਕਰੋ।

## ਆਪਣਾ ਪਹਿਲਾ MCP ਸਰਵਰ ਬਣਾਉਣਾ

ਅਸੀਂ [ਮੁੱਖ ਧਾਰਨਾਵਾਂ](../../01-CoreConcepts/README.md) ਪਿਛਲੇ ਪਾਠ ਵਿੱਚ ਸਿੱਖੀਆਂ ਹਨ; ਹੁਣ ਉਸ ਗਿਆਨ ਨੂੰ ਅਮਲ ਵਿੱਚ ਲਿਆਉਣ ਦਾ ਸਮਾਂ ਹੈ।

### ਸਰਵਰ ਕੀ ਕਰ ਸਕਦਾ ਹੈ

ਕੋਡ ਲਿਖਣਾ ਸ਼ੁਰੂ ਕਰਨ ਤੋਂ ਪਹਿਲਾਂ, ਆਓ ਯਾਦ ਕਰੀਏ ਕਿ ਸਰਵਰ ਕੀ ਕਰ ਸਕਦਾ ਹੈ:

ਉਦਾਹਰਨ ਲਈ, MCP ਸਰਵਰ ਇਹ ਕਰ ਸਕਦਾ ਹੈ:

- ਸਥਾਨਕ ਫ਼ਾਈਲਾਂ ਅਤੇ ਡਾਟਾਬੇਸ ਤੱਕ ਪਹੁੰਚ
- ਦੂਰਲੇ API ਨਾਲ ਜੁੜਨਾ
- ਗਣਨਾਵਾਂ ਕਰਨਾ
- ਹੋਰ ਟੂਲਾਂ ਅਤੇ ਸੇਵਾਵਾਂ ਨਾਲ ਏਕੀਕਰਨ
- ਗੱਲਬਾਤ ਲਈ ਯੂਜ਼ਰ ਇੰਟਰਫੇਸ ਦੇਣਾ

ਵਧੀਆ, ਹੁਣ ਜਦੋਂ ਸਾਨੂੰ ਪਤਾ ਹੈ ਕਿ ਅਸੀਂ ਇਸ ਤੋਂ ਕੀ ਕਰਵਾ ਸਕਦੇ ਹਾਂ, ਤਾਂ ਆਓ ਕੋਡ ਲਿਖਣਾ ਸ਼ੁਰੂ ਕਰੀਏ।

## ਅਭਿਆਸ: ਸਰਵਰ ਬਣਾਉਣਾ

ਇੱਕ ਭਾਸ਼ਾ ਚੁਣੋ ਅਤੇ ਹਰ ਪੜਾਅ ਵਿੱਚ ਉਸਦੇ ਭਾਗ ਦੀ ਪਾਲਣਾ ਕਰੋ। ਸਰਵਰ ਬਣਾਉਣ ਲਈ:

- MCP SDK ਇੰਸਟਾਲ ਕਰੋ।
- ਪ੍ਰੋਜੈਕਟ ਬਣਾਓ ਅਤੇ ਇਸਦੀ ਬਣਤਰ ਸੈੱਟ ਅੱਪ ਕਰੋ।
- ਸਰਵਰ ਕੋਡ ਲਿਖੋ।
- ਸਰਵਰ ਦੀ ਜਾਂਚ ਕਰੋ।

### -1- ਪ੍ਰੋਜੈਕਟ ਬਣਾਓ

#### TypeScript

ਰਿਪੋਜ਼ਟਰੀ ਵਿੱਚ ਸ਼ਾਮਲ [TypeScript ਹੱਲ](solution/typescript/README.md)ਦੀ ਵਰਤੋਂ ਕਰੋ, ਜਾਂ ਨਵਾਂ ES module ਪ੍ਰੋਜੈਕਟ ਬਣਾਓ:

```sh
mkdir mcp-server
cd mcp-server
npm init -y
npm pkg set type=module
npm pkg set "scripts.build=tsc" "scripts.start=node build/index.js"
```

#### Python

```sh
# Create project dir
mkdir calculator-server
cd calculator-server
# Open the folder in Visual Studio Code - Skip this if you are using a different IDE
code .
```

#### .NET

```sh
dotnet new console -n McpCalculatorServer --framework net10.0
cd McpCalculatorServer
```

#### Java

Java ਲਈ, Spring Boot ਪ੍ਰੋਜੈਕਟ ਬਣਾਓ:

```bash
curl https://start.spring.io/starter.zip \
  -d dependencies=web \
  -d javaVersion=25 \
  -d type=maven-project \
  -d groupId=com.example \
  -d artifactId=calculator-server \
  -d name=McpServer \
  -d packageName=com.microsoft.mcp.sample.server \
  -o calculator-server.zip
```

zip ਫ਼ਾਈਲ ਕੱਢੋ:

```bash
unzip calculator-server.zip -d calculator-server
cd calculator-server
```

ਹੇਠਾਂ ਦਿੱਤੀ ਪੂਰੀ ਕੌਂਫਿਗਰੇਸ਼ਨ ਆਪਣੀ *pom.xml* ਫ਼ਾਈਲ ਵਿੱਚ ਸ਼ਾਮਲ ਕਰੋ:

```xml
<?xml version="1.0" encoding="UTF-8"?>
<project xmlns="http://maven.apache.org/POM/4.0.0"
    xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"
    xsi:schemaLocation="http://maven.apache.org/POM/4.0.0 http://maven.apache.org/xsd/maven-4.0.0.xsd">
    <modelVersion>4.0.0</modelVersion>
    
    <!-- Spring Boot parent for dependency management -->
    <parent>
        <groupId>org.springframework.boot</groupId>
        <artifactId>spring-boot-starter-parent</artifactId>
        <version>4.1.2</version>
        <relativePath />
    </parent>

    <!-- Project coordinates -->
    <groupId>com.example</groupId>
    <artifactId>calculator-server</artifactId>
    <version>0.0.1-SNAPSHOT</version>
    <name>Calculator Server</name>
    <description>Basic calculator MCP service for beginners</description>

    <!-- Properties -->
    <properties>
        <java.version>25</java.version>
        <maven.compiler.source>25</maven.compiler.source>
        <maven.compiler.target>25</maven.compiler.target>
    </properties>

    <!-- Spring AI BOM for version management -->
    <dependencyManagement>
        <dependencies>
            <dependency>
                <groupId>org.springframework.ai</groupId>
                <artifactId>spring-ai-bom</artifactId>
                <version>2.1.0</version>
                <type>pom</type>
                <scope>import</scope>
            </dependency>
        </dependencies>
    </dependencyManagement>

    <!-- Dependencies -->
    <dependencies>
        <dependency>
            <groupId>org.springframework.ai</groupId>
            <artifactId>spring-ai-starter-mcp-server-webflux</artifactId>
        </dependency>
        <dependency>
            <groupId>org.springframework.boot</groupId>
            <artifactId>spring-boot-starter-actuator</artifactId>
        </dependency>
        <dependency>
         <groupId>org.springframework.boot</groupId>
         <artifactId>spring-boot-starter-test</artifactId>
         <scope>test</scope>
      </dependency>
    </dependencies>

    <!-- Build configuration -->
    <build>
        <plugins>
            <plugin>
                <groupId>org.springframework.boot</groupId>
                <artifactId>spring-boot-maven-plugin</artifactId>
            </plugin>
            <plugin>
                <groupId>org.apache.maven.plugins</groupId>
                <artifactId>maven-compiler-plugin</artifactId>
                <configuration>
                    <release>25</release>
                </configuration>
            </plugin>
        </plugins>
    </build>
</project>
```

ਰਿਪੋਜ਼ਟਰੀ ਵਿੱਚ ਸ਼ਾਮਲ ਨਮੂਨਾ Spring Boot 4.1.2, Spring AI 2.1.0, MCP Java SDK
2.2.0 ਅਤੇ Java 25 ਵਰਤਦਾ ਹੈ। Snapshot ਜਾਂ milestone repositories ਦੀ ਲੋੜ ਨਹੀਂ ਹੈ।

ਸਵੈ-ਨਿਰਭਰ ਆਧੁਨਿਕ ਪ੍ਰੋਟੋਕੋਲ ਚੁਣੋ, ਜੋ ਇੱਥੇ ਸਰਵ ਕੀਤਾ ਜਾਂਦਾ ਹੈ `/mcp`,
*src/main/resources/application.properties*. ਕਿਸੇ transport ਦੇ
ਮੂਲ ਮੁੱਲ 'ਤੇ ਭਰੋਸਾ ਨਾ ਕਰੋ ਅਤੇ ਪੁਰਾਣੇ session-ਆਧਾਰਿਤ Streamable HTTP ਮੋਡ ਨੂੰ ਇਸਦੀ ਥਾਂ ਨਾ ਵਰਤੋ:

```properties
spring.application.name=calculator-server
server.address=127.0.0.1

# Serve MCP over the Streamable HTTP transport at http://localhost:8080/mcp
spring.ai.mcp.server.name=calculator-server
spring.ai.mcp.server.version=1.0.0
spring.ai.mcp.server.protocol=MODERN
```

ਸਥਾਨਕ HTTP ਸਰਵਰ ਲਈ, ਰਿਪੋਜ਼ਟਰੀ ਵਿੱਚ ਸ਼ਾਮਲ
[`TransportSecurityConfig.java`](../../../../03-GettingStarted/01-first-server/solution/java/src/main/java/com/microsoft/mcp/sample/server/config/TransportSecurityConfig.java)
ਨੂੰ ਆਪਣੇ ਪ੍ਰੋਜੈਕਟ ਦੇ ਉਸੇ ਪੈਕੇਜ ਮਾਰਗ ਵਿੱਚ ਕਾਪੀ ਕਰੋ। ਇਹ loopback ਪਹੁੰਚ ਲਈ Host ਅਤੇ Origin headers ਦੀ ਪੁਸ਼ਟੀ ਕਰਦਾ ਹੈ।
ਸਰਵਰ ਇੱਕ ਸਥਾਨਕ ਉਦਾਹਰਣ ਹੈ, ਸੁਰੱਖਿਅਤ ਦੂਰਲੀ
ਤੈਨਾਤੀ ਨਹੀਂ।

#### Rust

```sh
mkdir calculator-server
cd calculator-server
cargo init
```

### -2- ਨਿਰਭਰਤਾਵਾਂ ਸ਼ਾਮਲ ਕਰੋ

ਹੁਣ ਜਦੋਂ ਤੁਸੀਂ ਆਪਣਾ ਪ੍ਰੋਜੈਕਟ ਬਣਾ ਲਿਆ ਹੈ, ਆਓ ਅਗਲਾ ਕਦਮ ਨਿਰਭਰਤਾਵਾਂ ਸ਼ਾਮਲ ਕਰਨਾ ਕਰੀਏ:

#### TypeScript

Node.js 26.14.0 LTS ਵਰਤੋ। ਵੰਡਿਆ ਹੋਇਆ SDK ਇੰਸਟਾਲ ਕਰੋ, ਪੁਰਾਣਾ ਇਕੱਠਾ ਪੈਕੇਜ ਨਹੀਂ:

```sh
npm install @modelcontextprotocol/server@2.4.0 zod@^4.6.7
npm install --save-dev typescript @types/node
```

#### Python

```sh
# Create a virtual env and install dependencies
python -m venv venv
venv\Scripts\activate
pip install "mcp[cli]>=2.3.0,<3"
```

macOS ਜਾਂ Linux ਉੱਤੇ, ਵਾਤਾਵਰਣ ਨੂੰ ਇਸ ਨਾਲ ਸਰਗਰਮ ਕਰੋ `source venv/bin/activate`
ਇਸਦੀ ਬਜਾਏ।

#### Java

```bash
./mvnw clean install -DskipTests
```

#### Rust

```sh
cargo add rmcp@3.12.1 --features server,transport-io
cargo add serde
cargo add tokio --features rt-multi-thread
```

### -3- ਪ੍ਰੋਜੈਕਟ ਫ਼ਾਈਲਾਂ ਬਣਾਓ

#### TypeScript

ਇਹ [ਹੱਲ ਪੈਕੇਜ](../../../../03-GettingStarted/01-first-server/solution/typescript/package.json) ਦੁਹਰਾਏ ਜਾ ਸਕਣ ਵਾਲੀ lockfile ਅਤੇ build scripts ਸ਼ਾਮਲ ਕਰਦਾ ਹੈ। ਇਸਦੇ `tsconfig.json`ਦੀ ਵਰਤੋਂ ਕਰੋ, `src/index.ts`ਬਣਾਓ ਅਤੇ build ਕਰੋ `npm run build`.

#### Python

ਆਪਣੇ ਐਡੀਟਰ ਵਿੱਚ *server.py* ਨਾਮ ਦੀ ਫ਼ਾਈਲ ਬਣਾਓ।

#### .NET

ਲੋੜੀਂਦੇ NuGet ਪੈਕੇਜ ਇੰਸਟਾਲ ਕਰੋ (ਇਹ ਪਾਠ .NET 10 SDK ਵਰਤਦਾ ਹੈ):

```sh
dotnet add package ModelContextProtocol --version 2.4.1
dotnet add package Microsoft.Extensions.Hosting --version 10.0.15
```

#### Java

Java Spring Boot ਪ੍ਰੋਜੈਕਟਾਂ ਲਈ, ਪ੍ਰੋਜੈਕਟ ਦੀ ਬਣਤਰ ਆਪਣੇ ਆਪ ਬਣ ਜਾਂਦੀ ਹੈ।

#### Rust

Rust ਲਈ, ਇੱਕ *src/main.rs* ਫ਼ਾਈਲ ਮੂਲ ਰੂਪ ਵਿੱਚ ਬਣ ਜਾਂਦੀ ਹੈ ਜਦੋਂ ਤੁਸੀਂ ਚਲਾਉਂਦੇ ਹੋ `cargo init`। ਫ਼ਾਈਲ ਖੋਲ੍ਹੋ ਅਤੇ ਮੂਲ ਕੋਡ ਮਿਟਾਓ।

### -4- ਸਰਵਰ ਕੋਡ ਬਣਾਓ

#### TypeScript

ਆਧੁਨਿਕ ਸਰਵਰ ਅਤੇ serving entry ਇੰਪੋਰਟ ਕਰੋ। ਰਜਿਸਟ੍ਰੇਸ਼ਨਾਂ ਨੂੰ ਇੱਕ factory ਵਿੱਚ ਰੱਖੋ; serving entry ਖੋਜ, ਪ੍ਰਤੀ-ਬੇਨਤੀ ਮੈਟਾਡਾਟਾ ਅਤੇ wire ਨਤੀਜਾ ਫੀਲਡਾਂ ਜੋੜਦੀ ਹੈ।

```typescript
import { McpServer, ResourceTemplate } from "@modelcontextprotocol/server";
import { serveStdio } from "@modelcontextprotocol/server/stdio";
import { z } from "zod";

function createServer(): McpServer {
  const server = new McpServer({ name: "Demo", version: "1.0.0" });
  // Add the registrations from the next step here.
  return server;
}
```

#### Python

```python
# server.py

from mcp.server import MCPServer

# Create an MCP server
mcp = MCPServer("Demo")
```

#### .NET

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

// add features
```

#### Java

Java ਲਈ, ਸਰਵਰ ਦੇ ਮੁੱਖ ਹਿੱਸੇ ਬਣਾਓ। ਪਹਿਲਾਂ, ਮੁੱਖ ਐਪਲੀਕੇਸ਼ਨ ਕਲਾਸ ਵਿੱਚ ਸੋਧ ਕਰੋ:

*src/main/java/com/microsoft/mcp/sample/server/McpServerApplication.java*:

```java
package com.microsoft.mcp.sample.server;

import org.springframework.ai.tool.ToolCallbackProvider;
import org.springframework.ai.tool.method.MethodToolCallbackProvider;
import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.SpringBootApplication;
import org.springframework.context.annotation.Bean;
import com.microsoft.mcp.sample.server.service.CalculatorService;

@SpringBootApplication
public class McpServerApplication {

    public static void main(String[] args) {
        SpringApplication.run(McpServerApplication.class, args);
    }
    
    @Bean
    public ToolCallbackProvider calculatorTools(CalculatorService calculator) {
        return MethodToolCallbackProvider.builder().toolObjects(calculator).build();
    }
}
```

ਕੈਲਕੁਲੇਟਰ ਸੇਵਾ ਬਣਾਓ *src/main/java/com/microsoft/mcp/sample/server/service/CalculatorService.java*:

```java
package com.microsoft.mcp.sample.server.service;

import org.springframework.ai.tool.annotation.Tool;
import org.springframework.stereotype.Service;

/**
 * Service for basic calculator operations.
 * This service provides simple calculator functionality through MCP.
 */
@Service
public class CalculatorService {

    /**
     * Add two numbers
     * @param a The first number
     * @param b The second number
     * @return The sum of the two numbers
     */
    @Tool(description = "Add two numbers together")
    public String add(double a, double b) {
        double result = a + b;
        return formatResult(a, "+", b, result);
    }

    /**
     * Subtract one number from another
     * @param a The number to subtract from
     * @param b The number to subtract
     * @return The result of the subtraction
     */
    @Tool(description = "Subtract the second number from the first number")
    public String subtract(double a, double b) {
        double result = a - b;
        return formatResult(a, "-", b, result);
    }

    /**
     * Multiply two numbers
     * @param a The first number
     * @param b The second number
     * @return The product of the two numbers
     */
    @Tool(description = "Multiply two numbers together")
    public String multiply(double a, double b) {
        double result = a * b;
        return formatResult(a, "*", b, result);
    }

    /**
     * Divide one number by another
     * @param a The numerator
     * @param b The denominator
     * @return The result of the division
     */
    @Tool(description = "Divide the first number by the second number")
    public String divide(double a, double b) {
        if (b == 0) {
            return "Error: Cannot divide by zero";
        }
        double result = a / b;
        return formatResult(a, "/", b, result);
    }

    /**
     * Calculate the power of a number
     * @param base The base number
     * @param exponent The exponent
     * @return The result of raising the base to the exponent
     */
    @Tool(description = "Calculate the power of a number (base raised to an exponent)")
    public String power(double base, double exponent) {
        double result = Math.pow(base, exponent);
        return formatResult(base, "^", exponent, result);
    }

    /**
     * Calculate the square root of a number
     * @param number The number to find the square root of
     * @return The square root of the number
     */
    @Tool(description = "Calculate the square root of a number")
    public String squareRoot(double number) {
        if (number < 0) {
            return "Error: Cannot calculate square root of a negative number";
        }
        double result = Math.sqrt(number);
        return String.format("√%.2f = %.2f", number, result);
    }

    /**
     * Calculate the modulus (remainder) of division
     * @param a The dividend
     * @param b The divisor
     * @return The remainder of the division
     */
    @Tool(description = "Calculate the remainder when one number is divided by another")
    public String modulus(double a, double b) {
        if (b == 0) {
            return "Error: Cannot divide by zero";
        }
        double result = a % b;
        return formatResult(a, "%", b, result);
    }

    /**
     * Calculate the absolute value of a number
     * @param number The number to find the absolute value of
     * @return The absolute value of the number
     */
    @Tool(description = "Calculate the absolute value of a number")
    public String absolute(double number) {
        double result = Math.abs(number);
        return String.format("|%.2f| = %.2f", number, result);
    }

    /**
     * Get help about available calculator operations
     * @return Information about available operations
     */
    @Tool(description = "Get help about available calculator operations")
    public String help() {
        return "Basic Calculator MCP Service\n\n" +
               "Available operations:\n" +
               "1. add(a, b) - Adds two numbers\n" +
               "2. subtract(a, b) - Subtracts the second number from the first\n" +
               "3. multiply(a, b) - Multiplies two numbers\n" +
               "4. divide(a, b) - Divides the first number by the second\n" +
               "5. power(base, exponent) - Raises a number to a power\n" +
               "6. squareRoot(number) - Calculates the square root\n" + 
               "7. modulus(a, b) - Calculates the remainder of division\n" +
               "8. absolute(number) - Calculates the absolute value\n\n" +
               "Example usage: add(5, 3) will return 5 + 3 = 8";
    }

    /**
     * Format the result of a calculation
     */
    private String formatResult(double a, String operator, double b, double result) {
        return String.format("%.2f %s %.2f = %.2f", a, operator, b, result);
    }
}
```

<details>
<summary>ਵਿਕਲਪਿਕ Java ਡਾਇਗਨੌਸਟਿਕ ਹਿੱਸੇ</summary>

ਇਹ ਵਾਧੂ ਚੀਜ਼ਾਂ ਸਰਵਰ ਨੂੰ
ਉਤਪਾਦਨ ਲਈ ਸੁਰੱਖਿਅਤ ਨਹੀਂ ਕਰਦੀਆਂ; ਦੂਰਲੀ ਤੈਨਾਤੀ ਲਈ ਵਾਧੂ ਨਿਯੰਤਰਣ ਲੋੜੀਂਦੇ ਹਨ।

ਸਟਾਰਟਅੱਪ ਕੌਂਫਿਗਰੇਸ਼ਨ ਬਣਾਓ *src/main/java/com/microsoft/mcp/sample/server/config/StartupConfig.java*:

```java
package com.microsoft.mcp.sample.server.config;

import org.springframework.boot.CommandLineRunner;
import org.springframework.context.annotation.Bean;
import org.springframework.context.annotation.Configuration;

@Configuration
public class StartupConfig {
    
    @Bean
    public CommandLineRunner startupInfo() {
        return args -> {
            System.out.println("\n" + "=".repeat(60));
            System.out.println("Calculator MCP Server is starting...");
            System.out.println("MCP endpoint (Streamable HTTP): http://localhost:8080/mcp");
            System.out.println("Health check: http://localhost:8080/actuator/health");
            System.out.println("=".repeat(60) + "\n");
        };
    }
}
```

ਸਿਹਤ ਕੰਟਰੋਲਰ ਬਣਾਓ *src/main/java/com/microsoft/mcp/sample/server/controller/HealthController.java*:

```java
package com.microsoft.mcp.sample.server.controller;

import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.RestController;
import java.time.LocalDateTime;
import java.util.HashMap;
import java.util.Map;

@RestController
public class HealthController {
    
    @GetMapping("/health")
    public ResponseEntity<Map<String, Object>> healthCheck() {
        Map<String, Object> response = new HashMap<>();
        response.put("status", "UP");
        response.put("timestamp", LocalDateTime.now().toString());
        response.put("service", "Calculator MCP Server");
        return ResponseEntity.ok(response);
    }
}
```

ਅਪਵਾਦ ਹੈਂਡਲਰ ਬਣਾਓ *src/main/java/com/microsoft/mcp/sample/server/exception/GlobalExceptionHandler.java*:

```java
package com.microsoft.mcp.sample.server.exception;

import org.springframework.http.HttpStatus;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.ExceptionHandler;
import org.springframework.web.bind.annotation.RestControllerAdvice;

@RestControllerAdvice
public class GlobalExceptionHandler {

    @ExceptionHandler(IllegalArgumentException.class)
    public ResponseEntity<ErrorResponse> handleIllegalArgumentException(IllegalArgumentException ex) {
        ErrorResponse error = new ErrorResponse(
            "Invalid_Input", 
            "Invalid input parameter: " + ex.getMessage());
        return new ResponseEntity<>(error, HttpStatus.BAD_REQUEST);
    }

    public static class ErrorResponse {
        private String code;
        private String message;

        public ErrorResponse(String code, String message) {
            this.code = code;
            this.message = message;
        }

        // Getters
        public String getCode() { return code; }
        public String getMessage() { return message; }
    }
}
```

ਕਸਟਮ ਬੈਨਰ ਬਣਾਓ *src/main/resources/banner.txt*:

```text
_____      _            _       _             
 / ____|    | |          | |     | |            
| |     __ _| | ___ _   _| | __ _| |_ ___  _ __ 
| |    / _` | |/ __| | | | |/ _` | __/ _ \| '__|
| |___| (_| | | (__| |_| | | (_| | || (_) | |   
 \_____\__,_|_|\___|\__,_|_|\__,_|\__\___/|_|   
                                                
Calculator MCP Server v1.0
Spring Boot MCP Application
```

</details>

#### Rust

ਹੇਠਾਂ ਦਿੱਤਾ ਕੋਡ ਇਸ ਦੇ ਸਿਖਰ 'ਤੇ ਜੋੜੋ *src/main.rs* ਫ਼ਾਈਲ ਵਿੱਚ। ਇਹ ਤੁਹਾਡੇ MCP ਸਰਵਰ ਲਈ ਲੋੜੀਂਦੀਆਂ ਲਾਇਬ੍ਰੇਰੀਆਂ ਅਤੇ ਮੋਡੀਊਲ ਇੰਪੋਰਟ ਕਰਦਾ ਹੈ।

```rust
use rmcp::{
    handler::server::{router::tool::ToolRouter, wrapper::Parameters},
    model::{ProtocolVersion, ServerCapabilities, ServerConfig},
    schemars, tool, tool_handler, tool_router,
    transport::stdio,
    ServerHandler, ServiceExt,
};
use std::error::Error;
```

ਕੈਲਕੁਲੇਟਰ ਸਰਵਰ ਇੱਕ ਸਧਾਰਨ ਸਰਵਰ ਹੋਵੇਗਾ ਜੋ ਦੋ ਨੰਬਰਾਂ ਨੂੰ ਜੋੜ ਸਕਦਾ ਹੈ। ਆਓ, ਕੈਲਕੁਲੇਟਰ ਬੇਨਤੀ ਨੂੰ ਦਰਸਾਉਣ ਲਈ ਇੱਕ struct ਬਣਾਈਏ।

```rust
#[derive(Debug, serde::Deserialize, schemars::JsonSchema)]
pub struct CalculatorRequest {
    pub a: f64,
    pub b: f64,
}
```

ਅੱਗੇ, ਕੈਲਕੁਲੇਟਰ ਸਰਵਰ ਨੂੰ ਦਰਸਾਉਣ ਲਈ ਇੱਕ struct ਬਣਾਓ। ਇਸ struct ਵਿੱਚ ਟੂਲ ਰਾਊਟਰ ਹੋਵੇਗਾ, ਜਿਸਦੀ ਵਰਤੋਂ ਟੂਲ ਰਜਿਸਟਰ ਕਰਨ ਲਈ ਕੀਤੀ ਜਾਂਦੀ ਹੈ।

```rust
#[derive(Debug, Clone)]
pub struct Calculator {
    tool_router: ToolRouter<Self>,
}
```

ਹੁਣ ਅਸੀਂ `Calculator` struct ਲਾਗੂ ਕਰ ਸਕਦੇ ਹਾਂ ਤਾਂ ਜੋ ਸਰਵਰ ਦੀ ਨਵੀਂ ਇਕਾਈ ਬਣਾਈ ਜਾ ਸਕੇ, ਅਤੇ ਸਰਵਰ ਬਾਰੇ ਜਾਣਕਾਰੀ ਦੇਣ ਲਈ ਸਰਵਰ ਹੈਂਡਲਰ ਲਾਗੂ ਕਰ ਸਕਦੇ ਹਾਂ।

```rust
#[tool_router]
impl Calculator {
    pub fn new() -> Self {
        Self {
            tool_router: Self::tool_router(),
        }
    }
}

#[tool_handler(router = self.tool_router)]
impl ServerHandler for Calculator {
    fn get_info(&self) -> ServerConfig {
        ServerConfig::new(ServerCapabilities::builder().enable_tools().build())
            .with_protocol_version(ProtocolVersion::V_2026_07_28)
            .with_instructions("A simple calculator tool")
    }

    fn supported_protocol_versions(&self) -> std::borrow::Cow<'static, [ProtocolVersion]> {
        std::borrow::Cow::Borrowed(&[ProtocolVersion::V_2026_07_28])
    }
}
```

ਅੰਤ ਵਿੱਚ, ਸਰਵਰ ਸ਼ੁਰੂ ਕਰਨ ਲਈ ਸਾਨੂੰ main ਫੰਕਸ਼ਨ ਲਾਗੂ ਕਰਨਾ ਪਵੇਗਾ। ਇਹ ਫੰਕਸ਼ਨ `Calculator` struct ਦੀ ਇਕਾਈ ਬਣਾਏਗਾ ਅਤੇ ਇਸਨੂੰ ਮਿਆਰੀ ਇਨਪੁੱਟ/ਆਉਟਪੁੱਟ ਰਾਹੀਂ ਸੇਵਾ ਦੇਵੇਗਾ।

```rust
#[tokio::main]
async fn main() -> Result<(), Box<dyn Error>> {
    let service = Calculator::new().serve(stdio()).await?;
    service.waiting().await?;
    Ok(())
}
```

ਸਰਵਰ ਹੁਣ ਆਪਣੇ ਬਾਰੇ ਮੁੱਢਲੀ ਜਾਣਕਾਰੀ ਦੇਣ ਲਈ ਤਿਆਰ ਹੈ। ਅੱਗੇ, ਅਸੀਂ ਜੋੜ ਕਰਨ ਵਾਲਾ ਇੱਕ ਟੂਲ ਸ਼ਾਮਲ ਕਰਾਂਗੇ।

### -5- ਇੱਕ ਟੂਲ ਅਤੇ ਸਰੋਤ ਸ਼ਾਮਲ ਕਰਨਾ

ਹੇਠਾਂ ਦਿੱਤਾ ਕੋਡ ਜੋੜ ਕੇ ਇੱਕ ਟੂਲ ਅਤੇ ਸਰੋਤ ਸ਼ਾਮਲ ਕਰੋ:

#### TypeScript

ਫੈਕਟਰੀ ਦੇ ਅੰਦਰ, ਪੂਰੀ ਸਕੀਮਾ ਵਾਲਾ ਇੱਕ ਟੂਲ ਅਤੇ ਸਰੋਤ ਟੈਂਪਲੇਟ ਰਜਿਸਟਰ ਕਰੋ:

```typescript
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
```

ਟੂਲ ਦੇ ਨਤੀਜਿਆਂ ਵਿੱਚ `content`ਹੁੰਦੇ ਹਨ; ਸਰੋਤ ਦੇ ਨਤੀਜਿਆਂ ਵਿੱਚ `contents`ਹੁੰਦੇ ਹਨ। SDK `resultType: "complete"` ਨੈੱਟਵਰਕ ਦੀ ਹੱਦ 'ਤੇ ਜੋੜਦਾ ਹੈ।

#### Python

```python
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
```

ਉਪਰੋਕਤ ਕੋਡ ਵਿੱਚ ਅਸੀਂ:

- ਇੱਕ ਟੂਲ ਪਰਿਭਾਸ਼ਿਤ ਕੀਤਾ `add` ਜੋ ਪੈਰਾਮੀਟਰ ਲੈਂਦਾ ਹੈ `a` ਅਤੇ `b`ਦੋਵੇਂ ਪੂਰਨ ਅੰਕ ਹਨ।
- ਨਾਮ ਦਾ ਇੱਕ ਸਰੋਤ ਬਣਾਇਆ `greeting` ਜੋ ਪੈਰਾਮੀਟਰ ਲੈਂਦਾ ਹੈ `name`.

#### .NET

ਇਸਨੂੰ ਆਪਣੀ Program.cs ਫ਼ਾਈਲ ਵਿੱਚ ਸ਼ਾਮਲ ਕਰੋ:

```csharp
[McpServerToolType]
public static class CalculatorTool
{
    [McpServerTool, Description("Adds two numbers")]
    public static string Add(int a, int b) => $"Sum {a + b}";
}
```

#### Java

ਟੂਲ ਪਿਛਲੇ ਪੜਾਅ ਵਿੱਚ ਪਹਿਲਾਂ ਹੀ ਬਣਾਏ ਜਾ ਚੁੱਕੇ ਹਨ।

#### Rust

ਇਸ ਦੇ ਅੰਦਰ ਇੱਕ ਨਵਾਂ ਟੂਲ ਸ਼ਾਮਲ ਕਰੋ `impl Calculator` ਬਲਾਕ:

```rust
#[tool(description = "Adds a and b")]
async fn add(
    &self,
    Parameters(CalculatorRequest { a, b }): Parameters<CalculatorRequest>,
) -> String {
    (a + b).to_string()
}
```

### -6- ਅੰਤਿਮ ਕੋਡ

ਆਓ, ਸਰਵਰ ਸ਼ੁਰੂ ਕਰਨ ਲਈ ਲੋੜੀਂਦਾ ਆਖ਼ਰੀ ਕੋਡ ਜੋੜੀਏ:

#### TypeScript

ਪੁਰਾਣੇ ਕਨੈਕਸ਼ਨ ਨੂੰ ਹੱਥੀਂ ਜੋੜਨ ਦੀ ਬਜਾਏ ਫੈਕਟਰੀ ਨੂੰ ਸੇਵਾ ਦਿਓ। ਪੂਰਾ ਕਰੋ `src/index.ts`:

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

#### Python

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

@mcp.tool()
def subtract(a: int, b: int) -> int:
    """Subtract two numbers"""
    return a - b

# Add a dynamic greeting resource
@mcp.resource("greeting://{name}")
def get_greeting(name: str) -> str:
    """Get a personalized greeting"""
    return f"Hello, {name}!"


# Main execution block - this is required to run the server
if __name__ == "__main__":
    mcp.run()
```

#### .NET

ਹੇਠਾਂ ਦਿੱਤੀ ਸਮੱਗਰੀ ਵਾਲੀ Program.cs ਫ਼ਾਈਲ ਬਣਾਓ:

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

#### Java

ਤੁਹਾਡੀ ਪੂਰੀ ਮੁੱਖ ਐਪਲੀਕੇਸ਼ਨ ਕਲਾਸ ਇਸ ਤਰ੍ਹਾਂ ਦਿਸਣੀ ਚਾਹੀਦੀ ਹੈ:

```java
// McpServerApplication.java
package com.microsoft.mcp.sample.server;

import org.springframework.ai.tool.ToolCallbackProvider;
import org.springframework.ai.tool.method.MethodToolCallbackProvider;
import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.SpringBootApplication;
import org.springframework.context.annotation.Bean;
import com.microsoft.mcp.sample.server.service.CalculatorService;

@SpringBootApplication
public class McpServerApplication {

    public static void main(String[] args) {
        SpringApplication.run(McpServerApplication.class, args);
    }
    
    @Bean
    public ToolCallbackProvider calculatorTools(CalculatorService calculator) {
        return MethodToolCallbackProvider.builder().toolObjects(calculator).build();
    }
}
```

#### Rust

Rust ਸਰਵਰ ਦਾ ਅੰਤਿਮ ਕੋਡ ਇਸ ਤਰ੍ਹਾਂ ਦਿਸਣਾ ਚਾਹੀਦਾ ਹੈ:

```rust
use rmcp::{
    ServerHandler, ServiceExt,
    handler::server::{router::tool::ToolRouter, wrapper::Parameters},
    model::{ProtocolVersion, ServerCapabilities, ServerConfig},
    schemars, tool, tool_handler, tool_router,
    transport::stdio,
};
use std::error::Error;

#[derive(Debug, Clone)]
pub struct Calculator {
    tool_router: ToolRouter<Self>,
}

#[derive(Debug, serde::Deserialize, schemars::JsonSchema)]
pub struct CalculatorRequest {
    pub a: f64,
    pub b: f64,
}

impl Default for Calculator {
    fn default() -> Self {
        Self::new()
    }
}

#[tool_router]
impl Calculator {
    pub fn new() -> Self {
        Self {
            tool_router: Self::tool_router(),
        }
    }

    #[tool(description = "Adds a and b")]
    async fn add(
        &self,
        Parameters(CalculatorRequest { a, b }): Parameters<CalculatorRequest>,
    ) -> String {
        (a + b).to_string()
    }
}

#[tool_handler(router = self.tool_router)]
impl ServerHandler for Calculator {
    fn get_info(&self) -> ServerConfig {
        ServerConfig::new(ServerCapabilities::builder().enable_tools().build())
            .with_protocol_version(ProtocolVersion::V_2026_07_28)
            .with_instructions("A simple calculator tool")
    }

    fn supported_protocol_versions(&self) -> std::borrow::Cow<'static, [ProtocolVersion]> {
        std::borrow::Cow::Borrowed(&[ProtocolVersion::V_2026_07_28])
    }
}

#[tokio::main]
async fn main() -> Result<(), Box<dyn Error>> {
    let service = Calculator::new().serve(stdio()).await?;
    service.waiting().await?;
    Ok(())
}
```

### -7- ਸਰਵਰ ਦੀ ਜਾਂਚ ਕਰਨਾ

ਹੇਠਾਂ ਦਿੱਤੀ ਕਮਾਂਡ ਨਾਲ ਸਰਵਰ ਸ਼ੁਰੂ ਕਰੋ:

#### TypeScript

ਕਲਾਇੰਟ ਨਾਲ ਕਨੈਕਟ ਕਰਨ ਤੋਂ ਪਹਿਲਾਂ ਬਿਲਡ ਕਰੋ:

```sh
npm run build
```

`npm start` stdin 'ਤੇ JSON-RPC ਦੀ ਉਡੀਕ ਕਰਦਾ ਹੈ। ਕਲਾਇੰਟ ਜਾਂ Inspector ਆਮ ਤੌਰ 'ਤੇ ਇਸ ਪ੍ਰਕਿਰਿਆ ਨੂੰ ਖ਼ੁਦ ਸ਼ੁਰੂ ਕਰਦਾ ਹੈ।

#### Python

```sh
mcp run server.py
```

ਸਰਵਰ stdio ਰਾਹੀਂ ਕਲਾਇੰਟ ਦੀ ਉਡੀਕ ਕਰਦਾ ਹੈ। ਇਸਨੂੰ Ctrl+C ਨਾਲ ਰੋਕੋ, ਫਿਰ ਸ਼ੁਰੂ ਕਰੋ
Inspector, ਜੋ ਆਪਣੀ ਸਰਵਰ ਪ੍ਰਕਿਰਿਆ ਸ਼ੁਰੂ ਕਰਦਾ ਹੈ।

#### .NET

ਪ੍ਰੋਜੈਕਟ ਡਾਇਰੈਕਟਰੀ ਤੋਂ:

```sh
dotnet run
```

#### Java

```bash
./mvnw clean install -DskipTests
java -jar target/calculator-server-0.0.1-SNAPSHOT.jar
```

#### Rust

ਸਰਵਰ ਨੂੰ ਫਾਰਮੈਟ ਕਰਨ ਅਤੇ ਚਲਾਉਣ ਲਈ ਹੇਠਾਂ ਦਿੱਤੀਆਂ ਕਮਾਂਡਾਂ ਚਲਾਓ:

```sh
cargo fmt
cargo run
```

### -8- Inspector ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਚਲਾਉਣਾ

Inspector ਇੱਕ ਵਧੀਆ ਟੂਲ ਹੈ ਜੋ ਤੁਹਾਡਾ ਸਰਵਰ ਸ਼ੁਰੂ ਕਰ ਸਕਦਾ ਹੈ ਅਤੇ ਤੁਹਾਨੂੰ ਇਸ ਨਾਲ ਸੰਪਰਕ ਕਰਨ ਦਿੰਦਾ ਹੈ, ਤਾਂ ਜੋ ਤੁਸੀਂ ਜਾਂਚ ਸਕੋ ਕਿ ਇਹ ਕੰਮ ਕਰਦਾ ਹੈ। ਆਓ, ਇਸਨੂੰ ਸ਼ੁਰੂ ਕਰੀਏ:

> [!NOTE]
> "command" ਖੇਤਰ ਵਿੱਚ ਇਹ ਵੱਖਰਾ ਦਿਸ ਸਕਦਾ ਹੈ, ਕਿਉਂਕਿ ਇਸ ਵਿੱਚ ਤੁਹਾਡੇ ਖ਼ਾਸ ਰਨਟਾਈਮ ਨਾਲ ਸਰਵਰ ਚਲਾਉਣ ਦੀ ਕਮਾਂਡ ਹੁੰਦੀ ਹੈ/

#### TypeScript

ਆਧੁਨਿਕ ਖੋਜ ਚਾਲੂ ਕਰਕੇ Inspector 2.18.0 ਚਲਾਓ:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/index.js --protocol-era modern --method tools/list
```

ਪ੍ਰੋਟੋਕੋਲ ਯੁੱਗ ਚੁਣੋ **modern** Inspector UI ਵਿੱਚ ਵੀ। ਕਲਾਇੰਟ ਨੂੰ ਪਿੰਨ ਕਰਨਾ ਲਾਜ਼ਮੀ ਹੈ `2026-07-28`; SDK ਕਲਾਇੰਟ ਦੀ ਮੂਲ ਸੈਟਿੰਗ legacy ਹੈ।

#### Python

ਉਸ ਡਾਇਰੈਕਟਰੀ ਤੋਂ ਜਿਸ ਵਿੱਚ `server.py`ਮੌਜੂਦ ਹੈ, ਪਿੰਨ ਕੀਤਾ Inspector ਸ਼ੁਰੂ ਕਰੋ:

```sh
npx @modelcontextprotocol/inspector@2.18.0 mcp run server.py
```

ਜੇ ਤੁਸੀਂ ਕੋਈ ਅਜਿਹਾ ਟੂਲ ਜਾਂ IDE ਵਰਤ ਰਹੇ ਹੋ ਜੋ ਸਕ੍ਰਿਪਟਾਂ ਚਲਾਉਣ ਲਈ ਕਮਾਂਡਾਂ ਅਤੇ ਆਰਗੂਮੈਂਟਾਂ ਦੀ ਸੰਰਚਨਾ ਕਰਨ ਦਿੰਦਾ ਹੈ, 
ਤਾਂ ਇਹ ਸੈੱਟ ਕਰਨਾ `python` ਖੇਤਰ ਵਿੱਚ `Command` ਅਤੇ `server.py` ਇਸ ਤਰ੍ਹਾਂ `Arguments`ਯਕੀਨੀ ਬਣਾਉਂਦਾ ਹੈ ਕਿ ਸਕ੍ਰਿਪਟ ਸਹੀ ਢੰਗ ਨਾਲ ਚੱਲੇ।

#### .NET

ਪ੍ਰੋਜੈਕਟ ਡਾਇਰੈਕਟਰੀ ਤੋਂ:

```sh
npx @modelcontextprotocol/inspector@2.18.0 dotnet run
```

#### Java

ਯਕੀਨੀ ਬਣਾਓ ਕਿ ਤੁਹਾਡਾ ਕੈਲਕੁਲੇਟਰ ਸਰਵਰ ਚੱਲ ਰਿਹਾ ਹੈ, ਫਿਰ Inspector ਸ਼ੁਰੂ ਕਰੋ:

```cmd
npx @modelcontextprotocol/inspector@2.18.0
```

Inspector ਦੇ ਵੈੱਬ ਇੰਟਰਫੇਸ ਵਿੱਚ:

1. ਟ੍ਰਾਂਸਪੋਰਟ ਕਿਸਮ ਵਜੋਂ "Streamable HTTP" ਚੁਣੋ
2. URL ਇਹ ਸੈੱਟ ਕਰੋ: `http://127.0.0.1:8080/mcp`
3. "Connect" 'ਤੇ ਕਲਿੱਕ ਕਰੋ

ਹੇਠਾਂ ਦਿੱਤਾ ਪੁਰਾਣਾ Inspector 0.10.2 ਸਕ੍ਰੀਨਸ਼ਾਟ ਟੂਲ ਦਾ ਨਤੀਜਾ ਦਿਖਾਉਂਦਾ ਹੈ। ਇਹ
ਮੌਜੂਦਾ Java ਸੈਟਅੱਪ ਦੀ ਬਜਾਏ, ਹੁਣ ਪੁਰਾਣਾ ਹੋ ਚੁੱਕਿਆ HTTP+SSE ਟ੍ਰਾਂਸਪੋਰਟ ਦਿਖਾਉਂਦਾ ਹੈ।

![Inspector 0.10.2 ਵਿੱਚ ਪੁਰਾਣੇ HTTP+SSE ਰਾਹੀਂ ਭਾਗ ਦੇਣ ਦਾ ਨਤੀਜਾ ਦਿਖਾਇਆ ਗਿਆ ਹੈ।](../../../../translated_images/pa/tool.163d33e3ee307e20.webp)

ਅੱਗੇ, ਸਰਵਰ ਨਾਲ ਸੰਪਰਕ ਕਰੋ।

ਅਗਲੇ ਦੋ ਸਕ੍ਰੀਨਸ਼ਾਟ ਇੱਕ ਵੱਖਰੇ stdio ਸਰਵਰ ਨਾਲ Inspector 0.8.0 ਦਿਖਾਉਂਦੇ ਹਨ।
ਇਹ ਸਿਰਫ਼ ਕਨੈਕਸ਼ਨ ਦੀ ਸਥਿਤੀ ਦਿਖਾਉਂਦੇ ਹਨ, Java ਸੰਰਚਨਾ ਜਾਂ
ਮੌਜੂਦਾ Inspector ਲੇਆਉਟ ਨਹੀਂ।

![Inspector 0.8.0 ਵਿੱਚ ਡਿਸਕਨੈਕਟ ਹੋਇਆ stdio ਸਰਵਰ ਅਤੇ Connect ਬਟਨ ਦਿਖਾਇਆ ਗਿਆ ਹੈ।](../../../../translated_images/pa/connect.141db0b2bd05f096.webp)

1. ਸਰਵਰ ਨਾਲ ਕਨੈਕਟ ਕਰੋ। ਹੇਠਾਂ ਦਿੱਤਾ ਪੁਰਾਣਾ ਸਕ੍ਰੀਨਸ਼ਾਟ ਹਰਾ
   **ਕਨੈਕਟ ਹੋਇਆ** ਸੂਚਕ ਦਿਖਾਉਂਦਾ ਹੈ।

   ![Inspector 0.8.0 ਵਿੱਚ ਕਨੈਕਟ ਹੋਇਆ stdio ਸਰਵਰ ਅਤੇ ਹਰਾ Connected ਸੂਚਕ ਦਿਖਾਇਆ ਗਿਆ ਹੈ।](../../../../translated_images/pa/connected.73d1e042c24075d3.webp)

1. ਚੁਣੋ **Tools**, ਟੂਲਾਂ ਦੀ ਸੂਚੀ ਦਿਖਾਉਣ ਲਈ, ਚੁਣੋ `add`, ਅਤੇ ਪੈਰਾਮੀਟਰ ਮੁੱਲ ਭਰੋ।

   ਹੇਠਾਂ ਦਿੱਤਾ ਪੁਰਾਣਾ stdio ਸਕ੍ਰੀਨਸ਼ਾਟ ਇੱਕ `add` ਨਤੀਜਾ ਦਿਖਾਉਂਦਾ ਹੈ:

   ![Inspector 0.8.0 ਵਿੱਚ 7 ਅਤੇ 9 ਇਨਪੁੱਟ ਜੋੜਨ ਅਤੇ 16 ਨਤੀਜਾ ਦਿਖਾਇਆ ਗਿਆ ਹੈ।](../../../../translated_images/pa/ran-tool.a5a6ee878c1369ec.webp)

ਵਧਾਈਆਂ, ਤੁਸੀਂ ਆਪਣਾ ਪਹਿਲਾ ਸਰਵਰ ਬਣਾਉਣ ਅਤੇ ਚਲਾਉਣ ਵਿੱਚ ਕਾਮਯਾਬ ਹੋ ਗਏ ਹੋ!

#### Rust

MCP Inspector CLI ਨਾਲ Rust ਸਰਵਰ ਚਲਾਉਣ ਲਈ, ਹੇਠਾਂ ਦਿੱਤੀ ਕਮਾਂਡ ਵਰਤੋ:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli cargo run --protocol-era modern --method tools/call --tool-name add --tool-arg a=1 b=2
```

### ਅਧਿਕਾਰਤ SDK

MCP ਕਈ ਭਾਸ਼ਾਵਾਂ ਲਈ ਅਧਿਕਾਰਤ SDK ਦਿੰਦਾ ਹੈ:

- [C# SDK](https://github.com/modelcontextprotocol/csharp-sdk) - Microsoft ਦੇ ਸਹਿਯੋਗ ਨਾਲ ਸੰਭਾਲਿਆ ਜਾਂਦਾ ਹੈ
- [Java SDK](https://github.com/modelcontextprotocol/java-sdk) - Spring AI ਦੇ ਸਹਿਯੋਗ ਨਾਲ ਸੰਭਾਲਿਆ ਜਾਂਦਾ ਹੈ
- [TypeScript SDK](https://github.com/modelcontextprotocol/typescript-sdk) - ਅਧਿਕਾਰਤ TypeScript ਲਾਗੂਕਰਨ
- [Python SDK](https://github.com/modelcontextprotocol/python-sdk) - ਅਧਿਕਾਰਤ Python ਲਾਗੂਕਰਨ
- [Kotlin SDK](https://github.com/modelcontextprotocol/kotlin-sdk) - ਅਧਿਕਾਰਤ Kotlin ਲਾਗੂਕਰਨ
- [Swift SDK](https://github.com/modelcontextprotocol/swift-sdk) - Loopwork AI ਦੇ ਸਹਿਯੋਗ ਨਾਲ ਸੰਭਾਲਿਆ ਜਾਂਦਾ ਹੈ
- [Rust SDK](https://github.com/modelcontextprotocol/rust-sdk) - ਅਧਿਕਾਰਤ Rust ਲਾਗੂਕਰਨ

## ਮੁੱਖ ਸਿੱਖਿਆਵਾਂ

- ਭਾਸ਼ਾ-ਵਿਸ਼ੇਸ਼ SDK ਨਾਲ MCP ਵਿਕਾਸ ਵਾਤਾਵਰਣ ਸੈੱਟ ਕਰਨਾ ਸੌਖਾ ਹੈ
- MCP ਸਰਵਰ ਬਣਾਉਣ ਵਿੱਚ ਸਪਸ਼ਟ ਸਕੀਮਾਵਾਂ ਵਾਲੇ ਟੂਲ ਬਣਾਉਣਾ ਅਤੇ ਰਜਿਸਟਰ ਕਰਨਾ ਸ਼ਾਮਲ ਹੈ
- ਭਰੋਸੇਯੋਗ MCP ਲਾਗੂਕਰਨਾਂ ਲਈ ਜਾਂਚ ਅਤੇ ਡੀਬੱਗਿੰਗ ਲਾਜ਼ਮੀ ਹਨ

## ਆਪਣੀ ਸਮਝ ਦੀ ਜਾਂਚ ਕਰੋ

ਜਦੋਂ ਕੋਈ ਕਲਾਇੰਟ ਸਰਵਰ ਟੂਲ ਨੂੰ ਕਾਲ ਕਰਦਾ ਹੈ ਤਾਂ ਕੀ ਹੁੰਦਾ ਹੈ? ਸਰਵਰ ਟੂਲ
ਹੈਂਡਲਰ ਚਲਾਉਂਦਾ ਹੈ ਅਤੇ ਇਸਦਾ ਨਤੀਜਾ ਕਲਾਇੰਟ ਨੂੰ ਵਾਪਸ ਕਰਦਾ ਹੈ। ਇੱਕ ਸੁਰੱਖਿਅਤ ਹੈਂਡਲਰ ਨੂੰ
ਇਸਦੇ ਇਨਪੁੱਟਾਂ ਦੀ ਜਾਂਚ ਕਰਨੀ ਲਾਜ਼ਮੀ ਹੈ।

## ਨਮੂਨੇ

- [Java ਕੈਲਕੁਲੇਟਰ](../samples/java/calculator/README.md)
- [.NET ਕੈਲਕੁਲੇਟਰ](../../../../03-GettingStarted/samples/csharp)
- [JavaScript ਕੈਲਕੁਲੇਟਰ](../samples/javascript/README.md)
- [TypeScript ਕੈਲਕੁਲੇਟਰ](../samples/typescript/README.md)
- [Python ਕੈਲਕੁਲੇਟਰ](../../../../03-GettingStarted/samples/python)
- [Rust ਕੈਲਕੁਲੇਟਰ](../../../../03-GettingStarted/samples/rust)

## ਅਸਾਈਨਮੈਂਟ

ਆਪਣੀ ਪਸੰਦ ਦੇ ਟੂਲ ਨਾਲ ਇੱਕ ਸਧਾਰਨ MCP ਸਰਵਰ ਬਣਾਓ:

1. ਆਪਣੀ ਪਸੰਦੀਦਾ ਭਾਸ਼ਾ ਵਿੱਚ ਟੂਲ ਲਾਗੂ ਕਰੋ (.NET, Java, Python, TypeScript, ਜਾਂ Rust).
2. ਇਨਪੁੱਟ ਪੈਰਾਮੀਟਰ ਅਤੇ ਵਾਪਸੀ ਮੁੱਲ ਪਰਿਭਾਸ਼ਿਤ ਕਰੋ।
3. ਸਰਵਰ ਦੇ ਇਰਾਦੇ ਮੁਤਾਬਕ ਕੰਮ ਕਰਨ ਦੀ ਪੁਸ਼ਟੀ ਲਈ Inspector ਟੂਲ ਚਲਾਓ।
4. ਵੱਖ-ਵੱਖ ਇਨਪੁੱਟਾਂ ਨਾਲ ਲਾਗੂਕਰਨ ਦੀ ਜਾਂਚ ਕਰੋ।

## ਹੱਲ

[ਹੱਲ](./solution/README.md)

## ਵਾਧੂ ਸਰੋਤ

- [Azure 'ਤੇ Model Context Protocol ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਏਜੰਟ ਬਣਾਓ](https://learn.microsoft.com/azure/developer/ai/intro-agents-mcp)

## ਅੱਗੇ ਕੀ ਹੈ

ਅੱਗੇ: [MCP ਕਲਾਇੰਟਾਂ ਨਾਲ ਸ਼ੁਰੂਆਤ](../02-client/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->