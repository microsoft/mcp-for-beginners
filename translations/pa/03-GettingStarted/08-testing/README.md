# ਟੈਸਟਿੰਗ ਅਤੇ ਡੀਬੱਗਿੰਗ

ਇਹ ਪਾਠ ਇਸ ਨੂੰ ਨਿਸ਼ਾਨਾ ਬਣਾਉਂਦਾ ਹੈ [MCP ਨਿਰਧਾਰਨ 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**ਪੱਧਰ:** ਦਰਮਿਆਨਾ। **ਸਮੇਂ ਦਾ ਅੰਦਾਜ਼ਾ:** ਸੈੱਟਅੱਪ ਨੂੰ ਛੱਡ ਕੇ 45–90 ਮਿੰਟ।
**ਪੂਰਵ-ਲੋੜ:** [Inspector](../13-mcp-inspector/README.md) ਅਤੇ ਸੁਰੱਖਿਆ
ਵਿੱਚ ਵਰਣਿਤ ਪੜਾਅ [ਸਿੱਖਣ ਦੇ ਮਾਰਗ](../README.md#your-learning-path).

**ਯਾਤਰਾ:**
[ਪਿਛਲਾ: Entra](../../05-AdvancedTopics/mcp-security-entra/README.md) |
[ਅਗਲਾ: ਡਿਪਲੌਇਮੈਂਟ](../09-deployment/README.md).

ਆਪਣੇ MCP ਸਰਵਰ ਦੀ ਜਾਂਚ ਸ਼ੁਰੂ ਕਰਨ ਤੋਂ ਪਹਿਲਾਂ, ਡੀਬੱਗਿੰਗ ਲਈ ਉਪਲਬਧ ਟੂਲਾਂ ਅਤੇ ਸਭ ਤੋਂ ਵਧੀਆ ਤਰੀਕਿਆਂ ਨੂੰ ਸਮਝਣਾ ਮਹੱਤਵਪੂਰਨ ਹੈ। ਪ੍ਰਭਾਵਸ਼ਾਲੀ ਟੈਸਟਿੰਗ ਇਹ ਯਕੀਨੀ ਬਣਾਉਂਦੀ ਹੈ ਕਿ ਤੁਹਾਡਾ ਸਰਵਰ ਉਮੀਦ ਮੁਤਾਬਕ ਕੰਮ ਕਰੇ ਅਤੇ ਸਮੱਸਿਆਵਾਂ ਨੂੰ ਜਲਦੀ ਪਛਾਣਨ ਤੇ ਹੱਲ ਕਰਨ ਵਿੱਚ ਤੁਹਾਡੀ ਮਦਦ ਕਰਦੀ ਹੈ। ਅਗਲਾ ਭਾਗ ਤੁਹਾਡੇ MCP ਲਾਗੂਕਰਨ ਦੀ ਪੁਸ਼ਟੀ ਕਰਨ ਲਈ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੇ ਤਰੀਕਿਆਂ ਦੀ ਰੂਪਰੇਖਾ ਦਿੰਦਾ ਹੈ।

## ਜਾਇਜ਼ਾ

ਇਸ ਪਾਠ ਵਿੱਚ ਸਹੀ ਟੈਸਟਿੰਗ ਤਰੀਕਾ ਅਤੇ ਸਭ ਤੋਂ ਪ੍ਰਭਾਵਸ਼ਾਲੀ ਟੈਸਟਿੰਗ ਟੂਲ ਚੁਣਨ ਦਾ ਤਰੀਕਾ ਸ਼ਾਮਲ ਹੈ।

ਇਹ [ਪਿੰਨ ਕੀਤਾ ਅੱਪਸਟ੍ਰੀਮ ਗੇਟ](../../.github/conformance/README.md) ਹੁਣ ਜਾਂਚਦਾ ਹੈ
ਦੋਵੇਂ ਭੂਮਿਕਾਵਾਂ: ਸਰਵਰ ਦੇ 37 ਲਾਜ਼ਮੀ ਦ੍ਰਿਸ਼ ਅਤੇ Python SDK ਕਲਾਇੰਟ ਦੇ 32 ਲਾਜ਼ਮੀ
ਦ੍ਰਿਸ਼, ਨਕਾਰਾਤਮਕ ਨਿਯੰਤਰਣਾਂ ਅਤੇ ਸੰਭਾਲੇ ਹੋਏ ਵਾਇਰ ਸਬੂਤਾਂ ਸਮੇਤ। ਪਾਸ ਹੋਣ ਵਾਲੀ
ਬੇਸਲਾਈਨ-ਅਧਾਰਿਤ ਸਰਵਰ ਜੌਬ ਫਿਰ ਵੀ ਆਪਣੀਆਂ ਜਾਣੀਆਂ-ਪਛਾਣੀਆਂ ਅਸਫਲਤਾਵਾਂ ਦੱਸਦੀ ਹੈ; ਇਹ ਸਾਫ਼
ਅਨੁਕੂਲਤਾ ਪਾਸ ਨਹੀਂ ਹੈ। ਕਲਾਇੰਟ ਗੇਟ ਦੀ ਕੋਈ ਅਸਫਲਤਾ ਬੇਸਲਾਈਨ ਨਹੀਂ ਹੈ, ਅਤੇ ਇਸ ਵਿੱਚ ਦਰਜ
ਪੁਰਾਣੇ ਮੌਕ ਵਾਲੀ ਛੋਟ ਜੁਲਾਈ ਦਾ ਵਾਇਰ ਸਬੂਤ ਨਹੀਂ ਹੈ।

## ਸਿੱਖਣ ਦੇ ਉਦੇਸ਼

ਇਸ ਪਾਠ ਦੇ ਅੰਤ ਤੱਕ, ਤੁਸੀਂ ਇਹ ਕਰ ਸਕੋਗੇ:

- ਟੈਸਟਿੰਗ ਦੇ ਵੱਖ-ਵੱਖ ਤਰੀਕਿਆਂ ਦਾ ਵਰਣਨ ਕਰਨਾ।
- ਆਪਣੇ ਕੋਡ ਦੀ ਪ੍ਰਭਾਵਸ਼ਾਲੀ ਜਾਂਚ ਲਈ ਵੱਖ-ਵੱਖ ਟੂਲ ਵਰਤਣਾ।


## MCP ਸਰਵਰਾਂ ਦੀ ਟੈਸਟਿੰਗ

MCP ਤੁਹਾਡੇ ਸਰਵਰਾਂ ਦੀ ਜਾਂਚ ਅਤੇ ਡੀਬੱਗਿੰਗ ਵਿੱਚ ਮਦਦ ਲਈ ਟੂਲ ਦਿੰਦਾ ਹੈ:

- **MCP Inspector**: ਇੱਕ ਕਮਾਂਡ-ਲਾਈਨ ਟੂਲ, ਜਿਸਨੂੰ CLI ਟੂਲ ਅਤੇ ਵਿਜ਼ੂਅਲ ਟੂਲ ਦੋਵਾਂ ਵਜੋਂ ਚਲਾਇਆ ਜਾ ਸਕਦਾ ਹੈ।
- **ਦਸਤੀ ਟੈਸਟਿੰਗ**: ਤੁਸੀਂ ਵੈੱਬ ਬੇਨਤੀਆਂ ਭੇਜਣ ਲਈ curl ਵਰਗਾ ਟੂਲ ਵਰਤ ਸਕਦੇ ਹੋ, ਪਰ HTTP ਚਲਾਉਣ ਦੇ ਯੋਗ ਕੋਈ ਵੀ ਟੂਲ ਕੰਮ ਕਰੇਗਾ।
- **ਯੂਨਿਟ ਟੈਸਟਿੰਗ**: ਸਰਵਰ ਅਤੇ ਕਲਾਇੰਟ ਦੋਵਾਂ ਦੀਆਂ ਵਿਸ਼ੇਸ਼ਤਾਵਾਂ ਦੀ ਜਾਂਚ ਲਈ ਆਪਣਾ ਪਸੰਦੀਦਾ ਟੈਸਟਿੰਗ ਫਰੇਮਵਰਕ ਵਰਤਿਆ ਜਾ ਸਕਦਾ ਹੈ।

### MCP Inspector ਦੀ ਵਰਤੋਂ

Inspector Node.js ਨਾਲ ਬਣਾਇਆ ਗਿਆ ਹੈ। `npx` ਕਮਾਂਡ ਇੱਕ ਪੈਕੇਜ ਡਾਊਨਲੋਡ ਕਰ ਸਕਦੀ ਹੈ
ਜੇਕਰ ਇਹ ਪਹਿਲਾਂ ਤੋਂ ਸਥਾਨਕ ਤੌਰ 'ਤੇ ਉਪਲਬਧ ਨਾ ਹੋਵੇ; npm ਡਾਊਨਲੋਡ ਕੀਤੇ ਪੈਕੇਜ ਨੂੰ ਕੈਸ਼ ਕਰ ਸਕਦਾ ਹੈ।

ਇਹ [MCP Inspector](https://github.com/modelcontextprotocol/inspector) ਤੁਹਾਡੀ ਇਨ੍ਹਾਂ ਕੰਮਾਂ ਵਿੱਚ ਮਦਦ ਕਰਦਾ ਹੈ:

- **ਸਰਵਰ ਦੀਆਂ ਸਮਰੱਥਾਵਾਂ ਖੋਜੋ**: ਉਪਲਬਧ ਸਰੋਤਾਂ, ਟੂਲਾਂ ਅਤੇ ਪ੍ਰੌਂਪਟਾਂ ਨੂੰ ਆਪਣੇ ਆਪ ਪਛਾਣੋ
- **ਟੂਲ ਚਲਾਉਣ ਦੀ ਜਾਂਚ ਕਰੋ**: ਵੱਖ-ਵੱਖ ਪੈਰਾਮੀਟਰ ਅਜ਼ਮਾਓ ਅਤੇ ਜਵਾਬ ਤੁਰੰਤ ਵੇਖੋ
- **ਸਰਵਰ ਮੈਟਾਡੇਟਾ ਵੇਖੋ**: ਸਰਵਰ ਦੀ ਜਾਣਕਾਰੀ, ਸਕੀਮਾਂ ਅਤੇ ਸੰਰਚਨਾਵਾਂ ਦੀ ਜਾਂਚ ਕਰੋ

ਬਣਾਓ [ਪਹਿਲਾ TypeScript ਸਰਵਰ](../01-first-server/solution/typescript/README.md)
ਅਤੇ ਇਸ ਦੀ ਡਾਇਰੈਕਟਰੀ ਤੋਂ ਹੇਠ ਲਿਖੀ ਕਮਾਂਡ ਚਲਾਓ:

```bash
npx @modelcontextprotocol/inspector@2.18.0 node build/index.js
```

ਇਹ ਕਮਾਂਡ Inspector ਅਤੇ ਚੁਣੇ ਹੋਏ ਸਥਾਨਕ ਸਰਵਰ ਨੂੰ ਸ਼ੁਰੂ ਕਰਦੀ ਹੈ।
ਵੈੱਬ ਇੰਟਰਫੇਸ ਲਈ ਦਿਖਾਇਆ ਗਿਆ ਲਿੰਕ ਖੋਲ੍ਹੋ, ਆਧੁਨਿਕ ਪ੍ਰੋਟੋਕੋਲ ਯੁੱਗ ਚੁਣੋ, ਅਤੇ
ਸਰਵਰ ਦੇ ਟੂਲਾਂ, ਸਰੋਤਾਂ ਅਤੇ ਪ੍ਰੌਂਪਟਾਂ ਦੀ ਜਾਂਚ ਕਰਨ ਲਈ ਕਨੈਕਟ ਕਰੋ।

ਹੇਠਾਂ ਦਿੱਤੀ ਤਸਵੀਰ ਸਥਾਨਕ ਸਰਵਰ ਨਾਲ ਕਨੈਕਟ ਕਰਨ ਤੋਂ ਪਹਿਲਾਂ Inspector 0.10.2 ਦਿਖਾਉਂਦੀ ਹੈ;
ਮੌਜੂਦਾ ਇੰਟਰਫੇਸ ਵੱਖਰਾ ਹੋ ਸਕਦਾ ਹੈ।

![ਕਨੈਕਟ ਨਾ ਹੋਏ Node stdio ਸਰਵਰ ਨੂੰ ਦਿਖਾਉਂਦਾ ਪੁਰਾਣਾ Inspector।](../../../../translated_images/pa/connect.141db0b2bd05f096.webp)

ਤੁਸੀਂ ਇਸ ਟੂਲ ਨੂੰ CLI ਮੋਡ ਵਿੱਚ ਵੀ ਚਲਾ ਸਕਦੇ ਹੋ; ਇਸ ਮਾਮਲੇ ਵਿੱਚ ਤੁਸੀਂ ਜੋੜਦੇ ਹੋ `--cli` ਐਟ੍ਰਿਬਿਊਟ। ਇੱਥੇ ਟੂਲ ਨੂੰ "CLI" ਮੋਡ ਵਿੱਚ ਚਲਾਉਣ ਦੀ ਮਿਸਾਲ ਹੈ, ਜੋ ਸਰਵਰ ਦੇ ਸਾਰੇ ਟੂਲਾਂ ਦੀ ਸੂਚੀ ਦਿਖਾਉਂਦੀ ਹੈ:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/index.js --protocol-era modern --method tools/list
```

ਜੇਕਰ ਤੁਹਾਡੀ npm ਰਜਿਸਟਰੀ ਨੂੰ Inspector 2.18.0 ਨਾ ਮਿਲੇ, ਤਾਂ ਵਰਤੋ
[ਸਰੋਤ-ਬਿਲਡ ਕਰਨ ਦੀਆਂ ਹਦਾਇਤਾਂ](../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
CLI-ਮਾਤਰ ਵਿਕਲਪ ਲਈ।

### ਦਸਤੀ ਟੈਸਟਿੰਗ

ਸਰਵਰ ਦੀਆਂ ਸਮਰੱਥਾਵਾਂ ਦੀ ਜਾਂਚ ਲਈ Inspector ਟੂਲ ਚਲਾਉਣ ਤੋਂ ਇਲਾਵਾ, ਇੱਕ ਹੋਰ ਮਿਲਦਾ-ਜੁਲਦਾ ਤਰੀਕਾ HTTP ਵਰਤਣ ਦੇ ਯੋਗ ਕਲਾਇੰਟ ਚਲਾਉਣਾ ਹੈ, ਜਿਵੇਂ ਕਿ curl।

ਆਧੁਨਿਕ HTTP ਬੇਨਤੀਆਂ ਸੁਤੰਤਰ ਹੁੰਦੀਆਂ ਹਨ। ਕੋਈ ਸ਼ੁਰੂਆਤੀ ਹੈਂਡਸ਼ੇਕ ਜਾਂ
ਪ੍ਰੋਟੋਕੋਲ ਸੈਸ਼ਨ ID ਨਹੀਂ ਹੁੰਦੀ। ਸ਼ੁਰੂ ਕਰੋ [ਬੁਨਿਆਦੀ ਪ੍ਰਮਾਣਿਕਤਾ ਵਾਲਾ TypeScript ਸਰਵਰ](../11-simple-auth/code/basic/typescript/README.md)
'ਤੇ `http://127.0.0.1:8000/mcp`ਸੈੱਟ ਕਰਕੇ `MCP_TOKEN` ਦੋਵੇਂ ਸ਼ੈੱਲਾਂ ਵਿੱਚ ਸਥਾਨਕ ਤੌਰ 'ਤੇ ਬਣਾਇਆ ਗਿਆ
ਗੁਪਤ ਮੁੱਲ। ਹੇਠਾਂ ਦਿੱਤੀ Bash ਮਿਸਾਲ curl ਵਰਤਦੀ ਹੈ; PowerShell ਵਿੱਚ,
ਵਰਤੋ `curl.exe` ਅਤੇ ਇਸ ਨਾਲ ਮੇਲ ਖਾਂਦਾ ਵਾਤਾਵਰਣ-ਵੇਰੀਏਬਲ ਸਿੰਟੈਕਸ।

```bash
# Discovery, including the mandatory per-request metadata.
curl --fail-with-body http://127.0.0.1:8000/mcp \
  -H "Authorization: Bearer $MCP_TOKEN" \
  -H "Content-Type: application/json" \
  -H "Accept: application/json, text/event-stream" \
  -H "MCP-Protocol-Version: 2026-07-28" \
  -H "Mcp-Method: server/discover" \
  -d '{"jsonrpc":"2.0","id":1,"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28","io.modelcontextprotocol/clientCapabilities":{},"io.modelcontextprotocol/clientInfo":{"name":"curl","version":"1.0.0"}}}}'

curl --fail-with-body http://127.0.0.1:8000/mcp \
  -H "Authorization: Bearer $MCP_TOKEN" \
  -H "Content-Type: application/json" \
  -H "Accept: application/json, text/event-stream" \
  -H "MCP-Protocol-Version: 2026-07-28" \
  -H "Mcp-Method: tools/list" \
  -d '{"jsonrpc":"2.0","id":2,"method":"tools/list","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28","io.modelcontextprotocol/clientCapabilities":{},"io.modelcontextprotocol/clientInfo":{"name":"curl","version":"1.0.0"}}}}'

curl --fail-with-body http://127.0.0.1:8000/mcp \
  -H "Authorization: Bearer $MCP_TOKEN" \
  -H "Content-Type: application/json" \
  -H "Accept: application/json, text/event-stream" \
  -H "MCP-Protocol-Version: 2026-07-28" \
  -H "Mcp-Method: tools/call" \
  -H "Mcp-Name: get-current-time" \
  -d '{"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"get-current-time","arguments":{},"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28","io.modelcontextprotocol/clientCapabilities":{},"io.modelcontextprotocol/clientInfo":{"name":"curl","version":"1.0.0"}}}}'
```

ਸਫਲ ਵਾਇਰ ਨਤੀਜਿਆਂ ਵਿੱਚ ਇਹ ਸ਼ਾਮਲ ਹੁੰਦਾ ਹੈ `resultType: "complete"`। ਖੋਜ ਅਤੇ ਸੂਚੀਆਂ
ਵਿੱਚ ਕੈਸ਼ ਮੈਟਾਡੇਟਾ ਵੀ ਹੁੰਦਾ ਹੈ, ਜਿਵੇਂ ਕਿ `ttlMs` ਅਤੇ `cacheScope`। Inspector ਅਤੇ SDK ਦੇ
ਸਹੂਲਤ ਵਾਲੇ ਤਰੀਕੇ ਇਨ੍ਹਾਂ ਫੀਲਡਾਂ ਨੂੰ ਹਟਾ ਸਕਦੇ ਹਨ: ਵਾਇਰ ਇਕਰਾਰਨਾਮੇ ਦੀ ਪੁਸ਼ਟੀ ਕਰਦੇ ਸਮੇਂ
ਕੱਚੇ ਜਵਾਬਾਂ ਦੀ ਜਾਂਚ ਕਰੋ। ਅਸਮਰਥਿਤ ਰਿਵਿਜ਼ਨਾਂ ਦੇ ਜਵਾਬ ਵਿੱਚ ਗਲਤੀ
`-32022`ਮਿਲਦੀ ਹੈ। ਪ੍ਰਮਾਣ-ਪੱਤਰ ਨਾ ਹੋਣ 'ਤੇ HTTP 401 ਮਿਲਦਾ ਹੈ; ਰੱਦ ਕੀਤੇ Hosts ਅਤੇ Origins
ਦੇ ਜਵਾਬ ਵਿੱਚ 403 ਮਿਲਦਾ ਹੈ। ਇਹ ਨਮੂਨਾ ਵੱਖਰੇ GET ਸਟ੍ਰੀਮ ਨੂੰ ਉਪਲਬਧ ਨਹੀਂ ਕਰਵਾਉਂਦਾ।

ਵਰਤੋ [ਆਟੋਮੇਟਿਡ JS/TS ਪ੍ਰੋਟੋਕੋਲ ਸੂਟ](../tests/javascript/README.md) ਇਨ੍ਹਾਂ ਦੀ
ਕਲਾਉਡ ਪ੍ਰਮਾਣ-ਪੱਤਰਾਂ ਤੋਂ ਬਿਨਾਂ ਦੁਹਰਾਏ ਜਾ ਸਕਣ ਵਾਲੇ ਢੰਗ ਨਾਲ ਜਾਂਚ ਕਰਨ ਲਈ।

### ਯੂਨਿਟ ਟੈਸਟਿੰਗ

ਇਹ ਯਕੀਨੀ ਬਣਾਉਣ ਲਈ ਆਪਣੇ ਟੂਲਾਂ ਅਤੇ ਸਰੋਤਾਂ ਲਈ ਯੂਨਿਟ ਟੈਸਟ ਬਣਾਓ ਕਿ ਉਹ ਉਮੀਦ ਮੁਤਾਬਕ ਕੰਮ ਕਰਦੇ ਹਨ। ਹੇਠਾਂ ਟੈਸਟਿੰਗ ਕੋਡ ਦੀ ਇੱਕ ਮਿਸਾਲ ਹੈ।
ਇੰਸਟਾਲ ਕਰੋ [ਸਾਂਝੀਆਂ Python ਟੈਸਟ ਲੋੜਾਂ](../tests/python/README.md),
ਇਸ ਮਿਸਾਲ ਨੂੰ ਇਸ ਨਾਮ ਨਾਲ ਸੰਭਾਲੋ `test_example.py`ਅਤੇ ਇਸਨੂੰ ਉਸੇ ਵਾਤਾਵਰਣ ਵਿੱਚ ਚਲਾਓ:

```sh
python -m pytest -q test_example.py
```

ਸਫਲ ਚਲਾਉਣ 'ਤੇ ਇੱਕ ਟੈਸਟ ਦੀ ਰਿਪੋਰਟ ਆਉਂਦੀ ਹੈ।

```python
from mcp.types import DiscoverResult
import pytest
from mcp import Client
from mcp.server import MCPServer

@pytest.fixture
def anyio_backend():
    return "asyncio"

@pytest.mark.anyio
async def test_modern_tools():
    server = MCPServer("test")

    @server.tool()
    def add(a: int, b: int) -> int:
        return a + b

    async with Client(server, mode="2026-07-28") as client:
        discovery = DiscoverResult.model_validate(await client.session.send_discover("2026-07-28"))
        client.session.adopt(discovery)
        assert "2026-07-28" in discovery.supported_versions
        first = await client.list_tools()
        second = await client.list_tools()
        assert [tool.name for tool in first.tools] == ["add"]
        assert first.model_dump() == second.model_dump()
        result = await client.call_tool("add", {"a": 2, "b": 3})
        assert not result.is_error
        assert result.structured_content == {"result": 5}
        assert (await client.call_tool("add", {"a": "invalid", "b": 3})).is_error
```

ਉੱਪਰ ਦਿੱਤਾ ਕੋਡ ਇਹ ਕੰਮ ਕਰਦਾ ਹੈ:

- pytest ਫਰੇਮਵਰਕ ਦੀ ਵਰਤੋਂ ਕਰਦਾ ਹੈ, ਜਿਸ ਨਾਲ ਤੁਸੀਂ ਫੰਕਸ਼ਨਾਂ ਵਜੋਂ ਟੈਸਟ ਬਣਾ ਸਕਦੇ ਹੋ ਅਤੇ assert ਸਟੇਟਮੈਂਟਾਂ ਵਰਤ ਸਕਦੇ ਹੋ।
- ਇੱਕ MCP ਸਰਵਰ ਬਣਾਉਂਦਾ ਹੈ, ਜਿਸ ਵਿੱਚ ਇੱਕ `add` ਟੂਲ ਹੈ।
- ਵਰਤਦਾ ਹੈ `assert` ਸਟੇਟਮੈਂਟ, ਇਹ ਜਾਂਚਣ ਲਈ ਕਿ ਕੁਝ ਸ਼ਰਤਾਂ ਪੂਰੀਆਂ ਹੁੰਦੀਆਂ ਹਨ।

ਹੋਰ ਮਿਸਾਲਾਂ ਲਈ ਵੇਖੋ [Python SDK ਦੇ ਲਿਸਟ-ਮੈਥਡ ਟੈਸਟ](https://github.com/modelcontextprotocol/python-sdk/blob/main/tests/client/test_list_methods_cursor.py).

ਉੱਪਰ ਦਿੱਤੀ ਫ਼ਾਈਲ ਦੇ ਆਧਾਰ 'ਤੇ, ਤੁਸੀਂ ਆਪਣੇ ਸਰਵਰ ਦੀ ਜਾਂਚ ਕਰ ਸਕਦੇ ਹੋ ਤਾਂ ਜੋ ਇਹ ਯਕੀਨੀ ਬਣੇ ਕਿ ਸਮਰੱਥਾਵਾਂ ਉਮੀਦ ਮੁਤਾਬਕ ਬਣਦੀਆਂ ਹਨ।

ਸਾਰੇ ਪ੍ਰਮੁੱਖ SDK ਵਿੱਚ ਇਸੇ ਤਰ੍ਹਾਂ ਦੇ ਟੈਸਟਿੰਗ ਭਾਗ ਹਨ, ਇਸ ਲਈ ਤੁਸੀਂ ਇਨ੍ਹਾਂ ਨੂੰ ਆਪਣੇ ਚੁਣੇ ਹੋਏ ਰਨਟਾਈਮ ਮੁਤਾਬਕ ਢਾਲ ਸਕਦੇ ਹੋ।

### ਤਿੰਨ ਟੂਲ, ਤਿੰਨ ਸਵਾਲ

ਇੱਕ ਟੂਲ ਦਾ ਸਫਲ ਨਤੀਜਾ ਕਿਸੇ ਹੋਰ ਟੂਲ ਦੇ ਸਵਾਲ ਦਾ ਜਵਾਬ ਨਹੀਂ ਦਿੰਦਾ:

| ਸਬੂਤ | ਇਹ ਕਿਹੜੇ ਸਵਾਲ ਦਾ ਜਵਾਬ ਦਿੰਦਾ ਹੈ | ਇਹ ਕੀ ਸਾਬਤ ਨਹੀਂ ਕਰਦਾ |
| --- | --- | --- |
| Inspector 2.18.0 ਵਿੱਚ ਇੱਕ ਸਫਲ ਕਾਲ | ਕੀ ਇਹ ਕਲਾਇੰਟ ਇਸ ਸਰਵਰ ਤੱਕ ਪਹੁੰਚ ਕੇ ਇੱਕ ਵਾਰ ਨਤੀਜਾ ਪ੍ਰਾਪਤ ਕਰ ਸਕਦਾ ਹੈ? | ਕਿਹੜਾ ਪ੍ਰੋਟੋਕੋਲ ਰਿਵਿਜ਼ਨ ਚੱਲਿਆ, ਜਾਂ ਸਰਵਰ ਗਲਤ ਇਨਪੁੱਟ ਨੂੰ ਕਿਵੇਂ ਸੰਭਾਲਦਾ ਹੈ |
| ਇੱਕ ਪੈਕੇਜ ਰੀਸਟੋਰ | ਕੀ ਪਿੰਨ ਕੀਤਾ SDK ਵਰਜਨ ਇੰਸਟਾਲ ਹੋਇਆ? | ਇਹ ਕਿ ਕੋਡ ਆਧੁਨਿਕ API ਵਰਤਦਾ ਹੈ ਜਾਂ ਗੱਲਬਾਤ ਕਰਕੇ ਸਹਿਮਤ ਹੁੰਦਾ ਹੈ `2026-07-28` |
| ਇੱਕ ਸਫਲ ਅੱਪਸਟ੍ਰੀਮ ਅਨੁਕੂਲਤਾ ਦ੍ਰਿਸ਼ | ਕੀ ਸਰਵਰ ਨਿਰਧਾਰਨ ਦੀ ਇੱਕ ਨਾਮਜ਼ਦ ਲੋੜ ਪੂਰੀ ਕਰਦਾ ਹੈ? | ਇਹ ਕਿ ਤੁਹਾਡੇ ਟੂਲ ਸਹੀ ਹਨ, ਜਾਂ ਉਹ ਦ੍ਰਿਸ਼ ਪਾਸ ਹੁੰਦੇ ਹਨ ਜਿਨ੍ਹਾਂ ਨੂੰ ਤੁਸੀਂ ਨਹੀਂ ਚਲਾਇਆ |

ਇਹ ਰਿਪੋਜ਼ਟਰੀ CI ਵਿੱਚ ਪਿੰਨ ਕੀਤਾ ਅੱਪਸਟ੍ਰੀਮ ਅਨੁਕੂਲਤਾ ਗੇਟ ਚਲਾਉਂਦੀ ਹੈ।
[ਅਨੁਕੂਲਤਾ ਗੇਟ ਗਾਈਡ](../../.github/conformance/README.md) ਸਪਸ਼ਟ ਤੌਰ 'ਤੇ ਦੱਸਦੀ ਹੈ
ਪੈਕੇਜ ਵਰਜਨ, ਕਮਿਟ ਅਤੇ ਦ੍ਰਿਸ਼, ਅਤੇ ਇਸ ਵਿੱਚ ਜਾਣ-ਬੁੱਝ ਕੇ ਖ਼ਰਾਬ ਕੀਤਾ ਗਿਆ
ਸਰਵਰ ਸ਼ਾਮਲ ਹੈ, ਜਿਸ ਕਾਰਨ ਜੌਬ ਲਾਜ਼ਮੀ ਤੌਰ 'ਤੇ ਅਸਫਲ ਹੋਣੀ ਚਾਹੀਦੀ ਹੈ। ਇਸਨੂੰ ਆਪਣੀ CI ਲਈ ਨਮੂਨੇ ਵਜੋਂ ਵਰਤੋ:
ਸੂਟ ਨੂੰ ਪਿੰਨ ਕਰੋ, ਦਰਜ ਕਰੋ ਕਿ ਕਿਹੜੇ ਦ੍ਰਿਸ਼ ਚੱਲੇ, ਅਤੇ ਇੱਕ ਨਕਾਰਾਤਮਕ ਫਿਕਸਚਰ ਰੱਖੋ।

## ਆਪਣੀ ਸਮਝ ਦੀ ਜਾਂਚ ਕਰੋ

ਗਲਤ ਟੂਲ ਆਰਗੂਮੈਂਟ ਦੀ ਜਾਂਚ ਕਿਉਂ ਕਰੀਏ? ਇਸ ਨਾਲ ਪਤਾ ਲੱਗਦਾ ਹੈ ਕਿ ਗਲਤ ਇਨਪੁੱਟ ਇੱਕ
ਗਲਤੀ ਪੈਦਾ ਕਰਦਾ ਹੈ, ਨਾ ਕਿ ਉਸਨੂੰ ਸਫਲ ਨਤੀਜਾ ਸਮਝ ਲਿਆ ਜਾਂਦਾ ਹੈ।

## ਸਾਰ

ਇੰਟਰਐਕਟਿਵ ਖੋਜ ਲਈ Inspector, ਵਾਇਰ ਦੇ ਵੇਰਵਿਆਂ ਲਈ ਕੱਚਾ HTTP ਅਤੇ ਦੁਹਰਾਈ ਜਾ ਸਕਣ ਵਾਲੀਆਂ ਜਾਂਚਾਂ ਲਈ
ਆਟੋਮੇਟਿਡ ਟੈਸਟ ਵਰਤੋ।

## ਨਮੂਨੇ 

- [Java ਕੈਲਕੁਲੇਟਰ](../samples/java/calculator/README.md)
- [.NET ਕੈਲਕੁਲੇਟਰ](../samples/csharp/README.md)
- [JavaScript ਕੈਲਕੁਲੇਟਰ](../samples/javascript/README.md)
- [TypeScript ਕੈਲਕੁਲੇਟਰ](../samples/typescript/README.md)
- [Python ਕੈਲਕੁਲੇਟਰ](../samples/python/README.md)

## ਵਾਧੂ ਸਰੋਤ

- [Python SDK](https://github.com/modelcontextprotocol/python-sdk)

## ਅੱਗੇ ਕੀ

- ਅਗਲਾ: [ਡਿਪਲੌਇਮੈਂਟ](../09-deployment/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->