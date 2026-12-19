# MCP Inspector ਨਾਲ ਡੀਬੱਗਿੰਗ

ਇਹ ਪਾਠ ਇਸਨੂੰ ਨਿਸ਼ਾਨਾ ਬਣਾਉਂਦਾ ਹੈ [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**ਪੱਧਰ:** ਸ਼ੁਰੂਆਤੀ। **ਅੰਦਾਜ਼ਨ ਸਮਾਂ:** ਸੈੱਟਅੱਪ ਤੋਂ ਬਿਨਾਂ 30–45 ਮਿੰਟ।
**ਪੂਰਵ-ਲੋੜ:** [ਤੁਹਾਡਾ ਪਹਿਲਾ ਸਰਵਰ](../01-first-server/README.md) ਅਤੇ
[Streamable HTTP](../06-http-streaming/README.md).

**ਸਿੱਖਣ ਦਾ ਕ੍ਰਮ:** [ਪਿਛਲਾ: Streamable HTTP](../06-http-streaming/README.md) |
[ਅਗਲਾ: MCP ਸੁਰੱਖਿਆ](../../02-Security/README.md).

> [!NOTE]
> ਇਸ ਗਾਈਡ ਵਿੱਚ ਨੈੱਟਵਰਕ ਦੀਆਂ ਉਦਾਹਰਨਾਂ **Streamable HTTP** ਟ੍ਰਾਂਸਪੋਰਟ
> (`--transport http`) ਅਤੇ ਸਰਵਰ ਦੇ `/mcp` ਐਂਡਪੌਇੰਟ ਦੀ ਵਰਤੋਂ ਕਰਦੀਆਂ ਹਨ। ਪੁਰਾਣਾ HTTP+SSE
> ਟ੍ਰਾਂਸਪੋਰਟ (`/sse` ਐਂਡਪੌਇੰਟ) MCP ਸਪੈਸ ਵਿੱਚ ਅਪ੍ਰਚਲਿਤ ਘੋਸ਼ਿਤ ਕੀਤਾ ਗਿਆ ਸੀ `2025-03-26`; ਇਸਦੀ ਵਰਤੋਂ
> `--transport sse` ਸਿਰਫ਼ ਉਨ੍ਹਾਂ ਪੁਰਾਣੇ ਸਰਵਰਾਂ ਦੀ ਜਾਂਚ ਲਈ ਕਰੋ ਜੋ ਹਾਲੇ ਮਾਈਗ੍ਰੇਟ ਨਹੀਂ ਹੋਏ।

ਇਹ **MCP Inspector** ਇੱਕ ਲਾਜ਼ਮੀ ਡੀਬੱਗਿੰਗ ਟੂਲ ਹੈ, ਜੋ ਤੁਹਾਨੂੰ ਕਿਸੇ ਪੂਰੀ AI ਹੋਸਟ ਐਪਲੀਕੇਸ਼ਨ ਦੀ ਲੋੜ ਤੋਂ ਬਿਨਾਂ ਆਪਣੇ MCP ਸਰਵਰਾਂ ਨਾਲ ਇੰਟਰਐਕਟ ਕਰਕੇ ਉਨ੍ਹਾਂ ਦੀ ਜਾਂਚ ਅਤੇ ਸਮੱਸਿਆ-ਨਿਵਾਰਣ ਕਰਨ ਦਿੰਦਾ ਹੈ। ਇਸਨੂੰ “MCP ਲਈ Postman” ਸਮਝੋ—ਇਹ ਬੇਨਤੀਆਂ ਭੇਜਣ, ਜਵਾਬ ਦੇਖਣ ਅਤੇ ਇਹ ਸਮਝਣ ਲਈ ਦ੍ਰਿਸ਼ਮਾਨ ਇੰਟਰਫੇਸ ਦਿੰਦਾ ਹੈ ਕਿ ਤੁਹਾਡਾ ਸਰਵਰ ਕਿਵੇਂ ਵਰਤਾਅ ਕਰਦਾ ਹੈ।

## ਤੁਸੀਂ ਕੀ ਸਿੱਖੋਗੇ

Inspector ਨੂੰ ਸਰਵਰ ਨਾਲ ਜੋੜਨਾ, ਇਸਦੇ ਟੂਲਾਂ ਅਤੇ ਜਵਾਬਾਂ ਦੀ ਜਾਂਚ ਕਰਨਾ, ਅਤੇ ਗਲਤੀ ਦੇ
ਵੇਰਵਿਆਂ ਨਾਲ ਬੇਨਤੀ ਦੀ ਸਮੱਸਿਆ ਦਾ ਨਿਵਾਰਣ ਕਰਨਾ।

## MCP Inspector ਕਿਉਂ ਵਰਤਣਾ ਹੈ?

MCP ਸਰਵਰ ਬਣਾਉਂਦੇ ਸਮੇਂ, ਤੁਹਾਨੂੰ ਅਕਸਰ ਇਨ੍ਹਾਂ ਚੁਣੌਤੀਆਂ ਦਾ ਸਾਹਮਣਾ ਕਰਨਾ ਪਵੇਗਾ:

- **"ਕੀ ਮੇਰਾ ਸਰਵਰ ਚੱਲ ਵੀ ਰਿਹਾ ਹੈ?"** - Inspector ਕਨੈਕਸ਼ਨ ਦੀ ਸਥਿਤੀ ਦਿਖਾਉਂਦਾ ਹੈ
- **"ਕੀ ਮੇਰੇ ਟੂਲ ਠੀਕ ਤਰ੍ਹਾਂ ਰਜਿਸਟਰ ਹੋਏ ਹਨ?"** - Inspector ਸਾਰੇ ਉਪਲਬਧ ਟੂਲਾਂ ਦੀ ਸੂਚੀ ਦਿੰਦਾ ਹੈ
- **"ਜਵਾਬ ਦਾ ਫਾਰਮੈਟ ਕੀ ਹੈ?"** - Inspector ਪੂਰੇ JSON ਜਵਾਬ ਦਿਖਾਉਂਦਾ ਹੈ
- **"ਇਹ ਟੂਲ ਕੰਮ ਕਿਉਂ ਨਹੀਂ ਕਰ ਰਿਹਾ?"** - Inspector ਗਲਤੀ ਦੇ ਵਿਸਤ੍ਰਿਤ ਸੁਨੇਹੇ ਦਿਖਾਉਂਦਾ ਹੈ

## ਪੂਰਵ-ਲੋੜਾਂ

- Node.js 26.14.0 LTS (ਕਮਾਂਡ-ਲਾਈਨ ਜਾਂਚਾਂ ਲਈ ਵਰਤਿਆ ਜਾਂਦਾ ਹੈ)
- npm (Node.js ਨਾਲ ਆਉਂਦਾ ਹੈ)
- ਜਾਂਚਣ ਲਈ ਇੱਕ MCP ਸਰਵਰ (ਵੇਖੋ [ਮੋਡੀਊਲ 3.1 - ਪਹਿਲਾ ਸਰਵਰ](../01-first-server/README.md))

## ਇੰਸਟਾਲੇਸ਼ਨ

Inspector 2.17.0 ਇੱਕ [ਅੱਪਸਟ੍ਰੀਮ ਸੁਰੱਖਿਆ ਸਲਾਹ](https://github.com/modelcontextprotocol/inspector/security/advisories/GHSA-2mr9-588x-f57x).
ਤੋਂ ਪ੍ਰਭਾਵਿਤ ਹੈ। ਇਸਦੀ ਥਾਂ ਪੈਚ ਕੀਤਾ ਹੋਇਆ 2.18.0 ਰਿਲੀਜ਼ ਵਰਤੋ।

ਇਨ੍ਹਾਂ ਕਮਾਂਡਾਂ ਲਈ Inspector 2.18.0 ਤੁਹਾਡੀ npm ਰਜਿਸਟਰੀ ਤੋਂ ਉਪਲਬਧ ਹੋਣਾ ਲਾਜ਼ਮੀ ਹੈ।
ਜੇ ਰਜਿਸਟਰੀ ਨੂੰ ਉਹ ਵਰਜਨ ਨਹੀਂ ਮਿਲਦਾ, ਤਾਂ ਇਸਦੀ ਥਾਂ ਪੁਰਾਣਾ ਵਰਜਨ ਵਰਤਣ ਦੀ ਬਜਾਏ
[ਸਰੋਤ ਤੋਂ ਬਿਲਡ ਕਰਨ ਦੀਆਂ ਹਦਾਇਤਾਂ](../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
ਦੀ ਵਰਤੋਂ CLI-ਮਾਤਰ ਵਿਕਲਪ ਵਜੋਂ ਕਰੋ।

### ਵਿਕਲਪ 1: npx ਨਾਲ ਚਲਾਓ (ਤੇਜ਼ ਜਾਂਚ ਲਈ ਸਿਫ਼ਾਰਸ਼ੀ)

```bash
npx @modelcontextprotocol/inspector@2.18.0
```

### ਵਿਕਲਪ 2: ਗਲੋਬਲ ਤੌਰ 'ਤੇ ਇੰਸਟਾਲ ਕਰੋ

```bash
npm install -g @modelcontextprotocol/inspector@2.18.0
mcp-inspector
```

### ਵਿਕਲਪ 3: ਆਪਣੇ ਪ੍ਰੋਜੈਕਟ ਵਿੱਚ ਸ਼ਾਮਲ ਕਰੋ

```bash
cd your-mcp-server-project
npm install --save-dev @modelcontextprotocol/inspector@2.18.0
```

ਇਸ ਵਿੱਚ ਸ਼ਾਮਲ ਕਰੋ `package.json`:
```json
{
  "scripts": {
    "inspector": "mcp-inspector"
  }
}
```

---

## ਆਪਣੇ ਸਰਵਰ ਨਾਲ ਕਨੈਕਟ ਕਰਨਾ

ਪ੍ਰੋਟੋਕੋਲ ਦਾ ਯੁੱਗ ਚੁਣੋ **ਆਧੁਨਿਕ** UI ਵਿੱਚ। CLI ਕਮਾਂਡਾਂ ਵਿੱਚ ਇਹ ਸ਼ਾਮਲ ਹੋਣਾ ਲਾਜ਼ਮੀ ਹੈ
`--protocol-era modern`; ਕਿਸੇ ਅਸਥਾਈ ਟਾਰਗੇਟ ਲਈ ਡਿਫ਼ਾਲਟ ਪੁਰਾਣਾ ਹੋ ਸਕਦਾ ਹੈ।
ਉੱਪਰ ਦਿੱਤਾ ਸਰੋਤ-ਬਿਲਡ ਵਿਕਲਪ CLI ਲਈ ਹੈ, ਵੈੱਬ UI ਲਈ ਨਹੀਂ।

ਪੂਰੀ ਸਥਾਨਕ ਉਦਾਹਰਨ ਲਈ, ਇਸ ਗਾਈਡ ਦੀ ਪਾਲਣਾ ਕਰੋ
[TypeScript ਦੀ ਪਹਿਲੇ ਸਰਵਰ ਵਾਲੀ ਗਾਈਡ](../01-first-server/solution/typescript/README.md):
ਇਸਨੂੰ ਇੰਸਟਾਲ ਅਤੇ ਬਿਲਡ ਕਰੋ, ਫਿਰ ਇਸਦੇ Inspector CLI ਕਮਾਂਡ ਨਾਲ `add`
ਟੂਲ ਦੀ ਸੂਚੀ ਬਣਾਓ। ਹੇਠਾਂ ਦਿੱਤੀਆਂ ਕਮਾਂਡਾਂ ਵਿੱਚ ਸਰਵਰ ਦੇ ਪਲੇਸਹੋਲਡਰ ਪਾਥ ਹਨ; ਇਨ੍ਹਾਂ ਨੂੰ ਆਪਣੇ
ਸਰਵਰ ਦੇ ਪਾਥਾਂ ਨਾਲ ਬਦਲੋ।

### stdio ਸਰਵਰ (ਸਥਾਨਕ ਪ੍ਰਕਿਰਿਆ)

ਉਨ੍ਹਾਂ ਸਰਵਰਾਂ ਲਈ ਜੋ ਸਟੈਂਡਰਡ ਇਨਪੁੱਟ ਰਾਹੀਂ ਸੰਚਾਰ ਕਰਦੇ ਹਨ/ਅਤੇ ਆਉਟਪੁੱਟ:

Inspector ਸਰਵਰ ਨੂੰ ਘੱਟੋ-ਘੱਟ ਵਾਤਾਵਰਨ ਨਾਲ ਸ਼ੁਰੂ ਕਰਦਾ ਹੈ, ਇਸ ਲਈ ਸ਼ੈੱਲ ਵੇਰੀਏਬਲ
ਆਪਣੇ ਆਪ ਅੱਗੇ ਨਹੀਂ ਭੇਜੇ ਜਾਂਦੇ। ਵਰਤੋ `-e` ਸਿਰਫ਼ ਗੈਰ-ਸੰਵੇਦਨਸ਼ੀਲ ਮੁੱਲਾਂ ਲਈ।
ਜਿਨ੍ਹਾਂ ਸਰਵਰਾਂ ਨੂੰ ਪ੍ਰਮਾਣ-ਪੱਤਰਾਂ ਦੀ ਲੋੜ ਹੁੰਦੀ ਹੈ, ਉਨ੍ਹਾਂ ਲਈ ਆਪਣੇ ਵਾਤਾਵਰਨ ਮੁਤਾਬਕ ਸੁਰੱਖਿਅਤ ਪ੍ਰਮਾਣ-ਪੱਤਰ ਪ੍ਰਣਾਲੀ ਵਰਤੋ
ਨਾ ਕਿ ਆਰਗੂਮੈਂਟਾਂ ਵਿੱਚ ਗੁਪਤ ਜਾਣਕਾਰੀ ਪਾਓ।

```bash
# Python server
npx @modelcontextprotocol/inspector@2.18.0 python -m your_server_module

# Node.js server
npx @modelcontextprotocol/inspector@2.18.0 node ./build/index.js

# With a non-sensitive environment variable for the server (-e is repeatable)
npx @modelcontextprotocol/inspector@2.18.0 -e LOG_LEVEL=info python server.py
```

ਕਮਾਂਡ ਆਰਗੂਮੈਂਟ ਪ੍ਰਕਿਰਿਆਵਾਂ ਦੀਆਂ ਸੂਚੀਆਂ ਅਤੇ ਸ਼ੈੱਲ ਇਤਿਹਾਸ ਵਿੱਚ ਦਿਖਾਈ ਦੇ ਸਕਦੇ ਹਨ।
ਅਸਲ ਪ੍ਰਮਾਣ-ਪੱਤਰ ਕਮਾਂਡ ਲਾਈਨ 'ਤੇ ਨਾ ਪਾਓ।

### Streamable HTTP ਸਰਵਰ (ਨੈੱਟਵਰਕ)

HTTP ਸੇਵਾਵਾਂ ਵਜੋਂ ਚੱਲ ਰਹੇ ਸਰਵਰਾਂ ਲਈ:

1. ਪਹਿਲਾਂ ਆਪਣਾ ਸਰਵਰ ਸ਼ੁਰੂ ਕਰੋ:
   ```bash
   python server.py  # Streamable HTTP endpoint at http://localhost:8080/mcp
   ```

2. Inspector ਚਲਾਓ ਅਤੇ ਕਨੈਕਟ ਕਰੋ:
   ```bash
   # Streamable HTTP server
   npx @modelcontextprotocol/inspector@2.18.0 --transport http --server-url http://localhost:8080/mcp

   # Legacy HTTP+SSE server (only exposes /sse)
   npx @modelcontextprotocol/inspector@2.18.0 --transport sse --server-url http://localhost:8080/sse
   ```

---

## Inspector ਇੰਟਰਫੇਸ ਦੀ ਜਾਣ-ਪਛਾਣ

ਹੇਠਾਂ ਦਿੱਤਾ ਧਾਰਨਾਤਮਕ ਚਿੱਤਰ Inspector ਸੈਸ਼ਨ ਦਰਸਾਉਂਦਾ ਹੈ; ਇਹ
ਮੌਜੂਦਾ UI ਦਾ ਸਹੀ ਸਕ੍ਰੀਨਸ਼ਾਟ ਨਹੀਂ ਹੈ:

```
┌─────────────────────────────────────────────────────────────┐
│  MCP Inspector                              [Connected ✅]   │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐         │
│  │   🔧 Tools  │  │ 📄 Resources│  │ 💬 Prompts  │         │
│  │    (3)      │  │    (2)      │  │    (1)      │         │
│  └─────────────┘  └─────────────┘  └─────────────┘         │
│                                                             │
│  ┌───────────────────────────────────────────────────────┐ │
│  │  📋 Message Log (example ordering)                    │ │
│  │  ─────────────────────────────────────────────────── │ │
│  │  → server/discover                                    │ │
│  │  ← supported versions and capabilities                │ │
│  │  → tools/list                                         │ │
│  │  ← tools (3 tools)                                    │ │
│  └───────────────────────────────────────────────────────┘ │
│                                                             │
└─────────────────────────────────────────────────────────────┘
```

---

## ਟੂਲਾਂ ਦੀ ਜਾਂਚ

### ਉਪਲਬਧ ਟੂਲਾਂ ਦੀ ਸੂਚੀ ਦੇਖਣਾ

ਇਨਪੁੱਟ ਸਕੀਮਾ ਉਹ ਪੈਰਾਮੀਟਰ ਦਰਸਾਉਂਦੀ ਹੈ ਜੋ ਕੋਈ ਟੂਲ ਸਵੀਕਾਰ ਕਰਦਾ ਹੈ।

1. ਕਲਿੱਕ ਕਰੋ **Tools** ਟੈਬ
2. Inspector ਆਪਣੇ ਆਪ ਕਾਲ ਕਰਦਾ ਹੈ `tools/list`
3. ਤੁਹਾਨੂੰ ਸਾਰੇ ਰਜਿਸਟਰ ਕੀਤੇ ਟੂਲ ਇਹਨਾਂ ਸਮੇਤ ਦਿਖਾਈ ਦੇਣਗੇ:
   - ਟੂਲ ਦਾ ਨਾਮ
   - ਵੇਰਵਾ
   - ਇਨਪੁੱਟ ਸਕੀਮਾ (ਪੈਰਾਮੀਟਰ)

### ਟੂਲ ਚਲਾਉਣਾ

1. ਸੂਚੀ ਵਿੱਚੋਂ ਕੋਈ ਟੂਲ ਚੁਣੋ
2. ਫਾਰਮ ਵਿੱਚ ਲੋੜੀਂਦੇ ਪੈਰਾਮੀਟਰ ਭਰੋ
3. ਕਲਿੱਕ ਕਰੋ **Run Tool**
4. ਨਤੀਜਿਆਂ ਵਾਲੇ ਪੈਨਲ ਵਿੱਚ ਜਵਾਬ ਦੇਖੋ

**ਉਦਾਹਰਨ: ਕੈਲਕੁਲੇਟਰ ਟੂਲ ਦੀ ਜਾਂਚ**

ਇਹ ਸਿਰਫ਼ ਸਮਝਾਉਣ ਲਈ ਦਿੱਤਾ ਨਤੀਜਾ ਹੈ; ਸਹੀ ਲਿਖਤ ਸਰਵਰ 'ਤੇ ਨਿਰਭਰ ਕਰਦੀ ਹੈ।

```
Tool: add
Parameters:
  a: 25
  b: 17

Response:
{
  "content": [
    {
      "type": "text",
      "text": "42"
    }
  ]
}
```

### ਟੂਲ ਦੀਆਂ ਗਲਤੀਆਂ ਡੀਬੱਗ ਕਰਨਾ

ਜਦੋਂ ਕੋਈ ਟੂਲ ਅਸਫਲ ਹੁੰਦਾ ਹੈ, Inspector ਇਹ ਦਿਖਾਉਂਦਾ ਹੈ:

ਹੇਠਾਂ ਸਿਰਫ਼ ਸਮਝਾਉਣ ਲਈ ਦਿੱਤੀ ਪ੍ਰੋਟੋਕੋਲ ਗਲਤੀ ਹੈ। ਕੁਝ ਟੂਲ ਅਸਫਲਤਾਵਾਂ ਇਸਦੀ ਬਜਾਏ
ਇਸ ਵਾਲਾ ਟੂਲ ਨਤੀਜਾ ਵਾਪਸ ਕਰਦੀਆਂ ਹਨ `isError: true`.

```
Error Response:
{
  "error": {
    "code": -32602,
    "message": "Invalid params: 'b' is required"
  }
}
```

ਆਮ ਗਲਤੀ ਕੋਡ:
| ਕੋਡ | ਅਰਥ |
|------|---------|
| -32700 | ਪਾਰਸ ਗਲਤੀ (ਅਵੈਧ JSON) |
| -32600 | ਅਵੈਧ ਬੇਨਤੀ |
| -32601 | ਵਿਧੀ ਨਹੀਂ ਮਿਲੀ |
| -32602 | ਅਵੈਧ ਪੈਰਾਮੀਟਰ |
| -32603 | ਅੰਦਰੂਨੀ ਗਲਤੀ |

---

## ਸਰੋਤਾਂ ਦੀ ਜਾਂਚ

### ਸਰੋਤਾਂ ਦੀ ਸੂਚੀ ਦੇਖਣਾ

URI ਕਿਸੇ ਸਰੋਤ ਦੀ ਪਛਾਣ ਕਰਦਾ ਹੈ; ਇਸਦੀ MIME ਕਿਸਮ ਸਮੱਗਰੀ ਦੀ ਕਿਸਮ ਦੱਸਦੀ ਹੈ ਜੋ ਇਹ
ਵਾਪਸ ਕਰਦਾ ਹੈ, ਜਿਵੇਂ ਕਿ `application/json`.

1. ਕਲਿੱਕ ਕਰੋ **Resources** ਟੈਬ
2. Inspector ਕਾਲ ਕਰਦਾ ਹੈ `resources/list`
3. ਤੁਹਾਨੂੰ ਇਹ ਦਿਖਾਈ ਦੇਵੇਗਾ:
   - ਸਰੋਤ URI
   - ਨਾਮ ਅਤੇ ਵੇਰਵੇ
   - MIME ਕਿਸਮਾਂ

### ਸਰੋਤ ਪੜ੍ਹਨਾ

1. ਕੋਈ ਸਰੋਤ ਚੁਣੋ
2. ਕਲਿੱਕ ਕਰੋ **Read Resource**
3. ਵਾਪਸ ਕੀਤੀ ਸਮੱਗਰੀ ਦੇਖੋ

**ਸਮਝਾਉਣ ਲਈ ਦਿੱਤਾ ਆਉਟਪੁੱਟ:** ਤੁਹਾਡੇ ਸਰਵਰ ਦਾ ਸਰੋਤ ਅਤੇ ਸਮੱਗਰੀ ਵੱਖਰੇ ਹੋਣਗੇ।

```
Resource: file:///config/settings.json
Content-Type: application/json

{
  "config": {
    "debug": true,
    "maxConnections": 10
  }
}
```

---

## ਪ੍ਰੌਂਪਟਾਂ ਦੀ ਜਾਂਚ

### ਪ੍ਰੌਂਪਟਾਂ ਦੀ ਸੂਚੀ ਦੇਖਣਾ

1. ਕਲਿੱਕ ਕਰੋ **Prompts** ਟੈਬ
2. Inspector ਕਾਲ ਕਰਦਾ ਹੈ `prompts/list`
3. ਉਪਲਬਧ ਪ੍ਰੌਂਪਟ ਟੈਂਪਲੇਟ ਵੇਖੋ

### ਪ੍ਰੌਂਪਟ ਪ੍ਰਾਪਤ ਕਰਨਾ

1. ਕੋਈ ਪ੍ਰੌਂਪਟ ਚੁਣੋ
2. ਲੋੜੀਂਦੀਆਂ ਦਲੀਲਾਂ ਭਰੋ
3. ਕਲਿੱਕ ਕਰੋ **Get Prompt**
4. ਰੈਂਡਰ ਕੀਤੇ ਪ੍ਰੌਂਪਟ ਸੁਨੇਹੇ ਵੇਖੋ

---

## ਸੁਨੇਹਾ ਲੌਗ ਦਾ ਵਿਸ਼ਲੇਸ਼ਣ

ਸੁਨੇਹਾ ਲੌਗ MCP ਪ੍ਰੋਟੋਕੋਲ ਸੁਨੇਹੇ ਦਿਖਾਉਂਦਾ ਹੈ। `2026-07-28` ਵਿੱਚ ਕੋਈ
`initialize` ਹੈਂਡਸ਼ੇਕ ਨਹੀਂ ਹੁੰਦਾ, ਅਤੇ ਇਸ ਤੋਂ ਪਹਿਲਾਂ ਕੋਈ ਬੇਨਤੀ ਲਾਜ਼ਮੀ ਨਹੀਂ। ਹਰ ਸਰਵਰ ਲਈ ਇਹ ਲਾਗੂ ਕਰਨਾ ਲਾਜ਼ਮੀ ਹੈ
ਲਾਗੂ ਕਰੋ `server/discover`; ਕਲਾਇੰਟ ਇਸਨੂੰ ਕਾਲ ਕਰ ਸਕਦਾ ਹੈ, ਜਾਂ ਇਸਦੀ ਬਜਾਏ ਆਮ
ਬੇਨਤੀ ਪਹਿਲਾਂ ਭੇਜ ਸਕਦਾ ਹੈ, ਕਿਉਂਕਿ ਹਰ ਬੇਨਤੀ ਵਿੱਚ ਆਪਣਾ ਵਰਜਨ ਅਤੇ ਸਮਰੱਥਾਵਾਂ ਹੁੰਦੀਆਂ ਹਨ
ਵਿੱਚ `_meta`.

ਹੇਠਾਂ ਦਿੱਤੇ ਦੋ ਟ੍ਰਾਂਸਕ੍ਰਿਪਟ **ਦੋ ਵੈਧ ਕ੍ਰਮਾਂ ਦੀਆਂ ਉਦਾਹਰਨਾਂ ਹਨ**, ਕੋਈ ਨਿਯਮ ਨਹੀਂ
ਜਿਸਦੀ Inspector ਜਾਂ ਕੋਈ ਹੋਰ ਕਲਾਇੰਟ ਪਾਲਣਾ ਕਰਦਾ ਹੋਵੇ। ਪੜ੍ਹਨਯੋਗਤਾ ਲਈ ਇਹ ਸੰਖੇਪ ਹਨ: ਇਨ੍ਹਾਂ ਵਿੱਚ
ਲਾਜ਼ਮੀ ਬੇਨਤੀ ਮੈਟਾਡੇਟਾ ਅਤੇ ਸਮੱਗਰੀ ਛੱਡੀ ਗਈ ਹੈ। ਪੂਰੀਆਂ ਬੇਨਤੀਆਂ ਲਈ
[ਮੈਨੁਅਲ HTTP ਉਦਾਹਰਨ](../08-testing/README.md#manual-testing) ਵਰਤੋ।

**ਉਦਾਹਰਨ A: ਇਹ ਕਲਾਇੰਟ ਪਹਿਲਾਂ ਖੋਜ ਕਰਦਾ ਹੈ.**

```
14:32:01 → {"jsonrpc":"2.0","id":1,"method":"server/discover",...}
14:32:01 ← {"jsonrpc":"2.0","id":1,"result":{"resultType":"complete","supportedVersions":["2026-07-28"],...}}
14:32:02 → {"jsonrpc":"2.0","id":2,"method":"tools/list",...}
14:32:02 ← {"jsonrpc":"2.0","id":2,"result":{"resultType":"complete","tools":[...],...}}
14:32:05 → {"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"add",...}}
14:32:05 ← {"jsonrpc":"2.0","id":3,"result":{"resultType":"complete","content":[...]}}
```

**ਉਦਾਹਰਨ B: ਇਹ ਕਲਾਇੰਟ ਖੋਜ ਛੱਡ ਦਿੰਦਾ ਹੈ.** `tools/list` ਪਹਿਲੀ ਆਧੁਨਿਕ
ਬੇਨਤੀ ਹੈ, ਅਤੇ ਸਫਲ ਹੁੰਦੀ ਹੈ:

```text
14:40:10 → {"jsonrpc":"2.0","id":1,"method":"tools/list","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28","io.modelcontextprotocol/clientCapabilities":{}}}}
14:40:10 ← {"jsonrpc":"2.0","id":1,"result":{"resultType":"complete","tools":[...]}}
```

ਸਾਂਝੇ `first-request-without-discovery` ਕਦਮ ਦੀ
[3.17 ਵਾਇਰ ਟ੍ਰਾਂਸਕ੍ਰਿਪਟ](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) ਜਾਂਚ
ਅਸਲ ਸਰਵਰ ਦੇ ਮੁਕਾਬਲੇ ਉਦਾਹਰਨ B ਦੀ। ਇਸਨੂੰ
`python 03-GettingStarted/17-stateless-core/test_transcript.py -- python 03-GettingStarted/17-stateless-core/solution/python/server.py`.

### ਕੀ ਵੇਖਣਾ ਹੈ

- **ਬੇਨਤੀ/ਜਵਾਬ ਦੇ ਜੋੜੇ**: ਹਰੇਕ `→` ਦਾ ਮੇਲ ਖਾਂਦਾ ਜਵਾਬ ਹੋਣਾ ਚਾਹੀਦਾ ਹੈ `←`
- **ਗਲਤੀ ਸੁਨੇਹੇ**: ਲੱਭੋ `"error"` ਜਵਾਬਾਂ ਵਿੱਚ
- **ਸਮਾਂ**: ਵੱਡੇ ਅੰਤਰ ਕਾਰਗੁਜ਼ਾਰੀ ਦੀਆਂ ਸਮੱਸਿਆਵਾਂ ਦਰਸਾ ਸਕਦੇ ਹਨ
- **ਪ੍ਰੋਟੋਕੋਲ ਵਰਜਨ**: ਹਰ ਬੇਨਤੀ ਦਾ `_meta` ਸਰਵਰ ਦੇ `supportedVersions`ਵਿੱਚੋਂ ਇੱਕ ਵਰਜਨ ਦਰਜ ਕਰਦਾ ਹੈ; ਅਸਮਰਥਿਤ ਵਰਜਨ ਨਾਲ ਗਲਤੀ ਆਉਂਦੀ ਹੈ `-32022`

---

## VS Code ਇੰਟੀਗ੍ਰੇਸ਼ਨ

ਤੁਸੀਂ Inspector ਨੂੰ ਸਿੱਧਾ VS Code ਤੋਂ ਚਲਾ ਸਕਦੇ ਹੋ:

### launch.json ਦੀ ਵਰਤੋਂ

ਬਿਲਡ ਕੀਤਾ ਹੋਇਆ ਖੋਲ੍ਹੋ [TypeScript ਦਾ ਪਹਿਲਾ-ਸਰਵਰ ਨਮੂਨਾ](../01-first-server/solution/typescript/README.md)
VS Code ਵਰਕਸਪੇਸ ਵਜੋਂ। ਹੇਠਾਂ ਦਿੱਤੀਆਂ ਸੰਰਚਨਾਵਾਂ ਇਸਦਾ
`build/index.js`ਵਰਤੋਂ ਕਰਦੀਆਂ ਹਨ; ਪਹਿਲਾਂ ਨਮੂਨਾ ਬਿਲਡ ਕਰੋ।

ਪਹਿਲਾਂ ਇੱਕ ਨਵਾਂ ਬੇਤਰਤੀਬ `MCP_INSPECTOR_API_TOKEN` ਵਾਤਾਵਰਨ ਵਿੱਚ ਬਣਾਓ
ਜੋ VS Code ਸ਼ੁਰੂ ਕਰਨ ਲਈ ਵਰਤਿਆ ਜਾਂਦਾ ਹੈ। ਉਦਾਹਰਨ ਲਈ, Node.js ਉਪਲਬਧ ਵਾਲੇ ਸ਼ੈੱਲ ਵਿੱਚ:

```sh
export MCP_INSPECTOR_API_TOKEN="$(node -e 'console.log(require("crypto").randomBytes(32).toString("hex"))')"
```

ਉਸੇ ਵਾਤਾਵਰਨ ਤੋਂ VS Code ਸ਼ੁਰੂ ਕਰੋ ਤਾਂ ਜੋ ਇਸਦੇ ਟਾਸਕ ਅਤੇ ਲਾਂਚ ਸੰਰਚਨਾ
ਉਹੀ ਮੁੱਲ ਪ੍ਰਾਪਤ ਕਰਨ। ਟੋਕਨ ਸਾਂਝਾ ਨਾ ਕਰੋ।

ਇਸ ਵਿੱਚ ਸ਼ਾਮਲ ਕਰੋ `.vscode/launch.json`:

```json
{
  "version": "0.2.0",
  "configurations": [
    {
      "name": "Debug with MCP Inspector",
      "type": "node",
      "request": "launch",
      "runtimeExecutable": "npx",
      "runtimeArgs": [
        "@modelcontextprotocol/inspector@2.18.0",
        "node",
        "${workspaceFolder}/build/index.js"
      ],
      "console": "integratedTerminal"
    },
    {
      "name": "Open MCP Inspector",
      "type": "chrome",
      "request": "launch",
      "url": "http://localhost:6274/?MCP_INSPECTOR_API_TOKEN=${env:MCP_INSPECTOR_API_TOKEN}",
      "preLaunchTask": "Start MCP Inspector"
    }
  ]
}
```

### ਟਾਸਕਾਂ ਦੀ ਵਰਤੋਂ

ਇਸ ਵਿੱਚ ਸ਼ਾਮਲ ਕਰੋ `.vscode/tasks.json`:

```json
{
  "version": "2.0.0",
  "tasks": [
    {
      "label": "Start MCP Inspector",
      "type": "shell",
      "command": "npx @modelcontextprotocol/inspector@2.18.0 node ${workspaceFolder}/build/index.js",
      "options": {
        "env": {
          "MCP_INSPECTOR_API_TOKEN": "${env:MCP_INSPECTOR_API_TOKEN}",
          "MCP_AUTO_OPEN_ENABLED": "false"
        }
      },
      "isBackground": true,
      "problemMatcher": {
        "pattern": {
          "regexp": "^$"
        },
        "background": {
          "activeOnStart": true,
          "beginsPattern": "Starting MCP inspector",
          "endsPattern": "is up and running"
        }
      }
    }
  ]
}
```

ਟਾਸਕ ਅਤੇ ਬ੍ਰਾਊਜ਼ਰ ਵਾਤਾਵਰਨ ਤੋਂ ਮਿਲਿਆ ਉਹੀ ਟੋਕਨ ਵਰਤਦੇ ਹਨ। ਟਾਸਕ
Inspector ਦੀ ਆਪਣੀ ਬ੍ਰਾਊਜ਼ਰ ਵਿੰਡੋ ਬੰਦ ਕਰਦਾ ਹੈ; ਇਸਦਾ `endsPattern` ਵੈੱਬ ਸੇਵਾ ਦੇ ਤਿਆਰ ਹੋਣ ਵਾਲੇ ਸੁਨੇਹੇ ਦੀ
ਉਡੀਕ ਕਰਦਾ ਹੈ। ਟੋਕਨ ਅਤੇ ਸਥਾਨਕ URL ਨੂੰ ਨਿੱਜੀ ਰੱਖੋ।

---

## ਆਮ ਡੀਬੱਗਿੰਗ ਸਥਿਤੀਆਂ

### ਸਥਿਤੀ 1: ਸਰਵਰ ਕਨੈਕਟ ਨਹੀਂ ਹੁੰਦਾ

**ਲੱਛਣ:** Inspector “ਡਿਸਕਨੈਕਟ ਕੀਤਾ” ਦਿਖਾਉਂਦਾ ਹੈ ਜਾਂ “ਕਨੈਕਟ ਹੋ ਰਿਹਾ ਹੈ...” 'ਤੇ ਅਟਕ ਜਾਂਦਾ ਹੈ

**ਜਾਂਚ-ਸੂਚੀ:**
1. ✅ ਕੀ ਸਰਵਰ ਕਮਾਂਡ ਸਹੀ ਹੈ?
2. ✅ ਕੀ ਸਾਰੀਆਂ ਨਿਰਭਰਤਾਵਾਂ ਇੰਸਟਾਲ ਹਨ?
3. ✅ ਕੀ ਸਰਵਰ ਪਾਥ ਪੂਰਾ ਹੈ ਜਾਂ ਮੌਜੂਦਾ ਡਾਇਰੈਕਟਰੀ ਦੇ ਮੁਕਾਬਲੇ ਹੈ?
4. ✅ ਕੀ ਲੋੜੀਂਦੇ ਵਾਤਾਵਰਨ ਵੇਰੀਏਬਲ ਸੈੱਟ ਹਨ?

**ਡੀਬੱਗ ਕਰਨ ਦੇ ਕਦਮ:**
```bash
# Test server manually first
python -c "import your_server_module; print('OK')"

# Start the server and check for import errors; stop it with Ctrl+C
python -m your_server_module

# Verify MCP SDK is installed
pip show mcp
```

### ਸਥਿਤੀ 2: ਟੂਲ ਦਿਖਾਈ ਨਹੀਂ ਦੇ ਰਹੇ

**ਲੱਛਣ:** Tools ਟੈਬ ਵਿੱਚ ਖਾਲੀ ਸੂਚੀ ਦਿਖਦੀ ਹੈ

**ਸੰਭਾਵੀ ਕਾਰਨ:**
1. ਸਰਵਰ ਸ਼ੁਰੂ ਹੋਣ ਵੇਲੇ ਟੂਲ ਰਜਿਸਟਰ ਨਹੀਂ ਹੋਏ
2. ਸ਼ੁਰੂ ਹੋਣ ਤੋਂ ਬਾਅਦ ਸਰਵਰ ਕਰੈਸ਼ ਹੋ ਗਿਆ
3. `tools/list` ਹੈਂਡਲਰ ਖਾਲੀ ਐਰੇ ਵਾਪਸ ਕਰ ਰਿਹਾ ਹੈ

**ਡੀਬੱਗ ਕਰਨ ਦੇ ਕਦਮ:**
1. ਸੁਨੇਹਾ ਲੌਗ ਵਿੱਚ ਜਾਂਚੋ `tools/list` ਜਵਾਬ
2. ਆਪਣੇ ਟੂਲ ਰਜਿਸਟ੍ਰੇਸ਼ਨ ਕੋਡ ਵਿੱਚ ਲੌਗਿੰਗ ਸ਼ਾਮਲ ਕਰੋ
3. ਪੱਕਾ ਕਰੋ ਕਿ `@mcp.tool()` ਡੈਕੋਰੇਟਰ ਮੌਜੂਦ ਹਨ (Python)

### ਸਥਿਤੀ 3: ਟੂਲ ਗਲਤੀ ਵਾਪਸ ਕਰਦਾ ਹੈ

**ਲੱਛਣ:** ਟੂਲ ਕਾਲ ਗਲਤੀ ਵਾਲਾ ਜਵਾਬ ਦਿੰਦੀ ਹੈ

**ਡੀਬੱਗ ਕਰਨ ਦਾ ਤਰੀਕਾ:**
1. ਗਲਤੀ ਸੁਨੇਹਾ ਧਿਆਨ ਨਾਲ ਪੜ੍ਹੋ
2. ਜਾਂਚੋ ਕਿ ਪੈਰਾਮੀਟਰ ਕਿਸਮਾਂ ਸਕੀਮਾ ਨਾਲ ਮੇਲ ਖਾਂਦੀਆਂ ਹਨ
3. ਸ਼ਾਮਲ ਕਰੋ: try/ਗਲਤੀ ਦੇ ਵਿਸਤ੍ਰਿਤ ਸੁਨੇਹਿਆਂ ਵਾਲਾ catch
4. ਸਟੈਕ ਟ੍ਰੇਸ ਲਈ ਸਰਵਰ ਲੌਗ ਜਾਂਚੋ

**ਸੁਧਰੇ ਹੋਏ ਗਲਤੀ ਪ੍ਰਬੰਧਨ ਦੀ ਉਦਾਹਰਨ:**

```python
from mcp.server.mcpserver.exceptions import ToolError

@mcp.tool()
def divide(a: float, b: float) -> float:
    if b == 0:
        raise ToolError("Cannot divide by zero")
    return a / b
```

### ਸਥਿਤੀ 4: ਸਰੋਤ ਦੀ ਸਮੱਗਰੀ ਖਾਲੀ ਹੈ

**ਲੱਛਣ:** ਸਰੋਤ ਵਾਪਸ ਆਉਂਦਾ ਹੈ ਪਰ ਸਮੱਗਰੀ ਖਾਲੀ ਜਾਂ null ਹੁੰਦੀ ਹੈ

**ਜਾਂਚ-ਸੂਚੀ:**
1. ✅ ਫ਼ਾਈਲ ਪਾਥ ਜਾਂ URI ਸਹੀ ਹੈ
2. ✅ ਸਰਵਰ ਕੋਲ ਸਰੋਤ ਪੜ੍ਹਨ ਦੀ ਇਜਾਜ਼ਤ ਹੈ
3. ✅ ਸਰੋਤ ਦੀ ਸਮੱਗਰੀ ਸਹੀ ਤਰ੍ਹਾਂ ਵਾਪਸ ਕੀਤੀ ਜਾ ਰਹੀ ਹੈ

---

## Inspector ਦੀਆਂ ਉੱਨਤ ਵਿਸ਼ੇਸ਼ਤਾਵਾਂ

### ਕਸਟਮ ਹੈਡਰ (HTTP ਅਤੇ SSE)

ਇਨ੍ਹਾਂ ਕਮਾਂਡਾਂ ਵਿੱਚ ਪਲੇਸਹੋਲਡਰ ਟੋਕਨ ਵਰਤਿਆ ਗਿਆ ਹੈ। ਅਸਲ ਪ੍ਰਮਾਣ-ਪੱਤਰ ਕਮਾਂਡ
ਲਾਈਨ 'ਤੇ ਨਾ ਦਿਓ, ਜਿੱਥੇ ਹੋਰ ਪ੍ਰਕਿਰਿਆਵਾਂ ਜਾਂ ਸ਼ੈੱਲ ਇਤਿਹਾਸ ਉਨ੍ਹਾਂ ਨੂੰ ਬੇਨਕਾਬ ਕਰ ਸਕਦੇ ਹਨ।

```bash
# Web UI, preconfigured for an SSE server
npx @modelcontextprotocol/inspector@2.18.0 \
  --transport sse \
  --server-url http://localhost:8080/sse \
  --header "Authorization: Bearer your-token"

# CLI mode against a Streamable HTTP server
npx @modelcontextprotocol/inspector@2.18.0 --cli http://localhost:8080/mcp \
  --transport http \
  --header "Authorization: Bearer your-token" \
  --protocol-era modern \
  --method tools/list
```

### Inspector ਦੀਆਂ ਗਲਤੀਆਂ ਲਈ ਸਟੈਕ ਟ੍ਰੇਸ

```bash
MCP_DEBUG=1 npx @modelcontextprotocol/inspector@2.18.0 python server.py
```

`MCP_DEBUG` (ਜਾਂ `DEBUG`) ਨਾਲ Inspector ਅਸਫਲ ਹੋਣ 'ਤੇ ਪੂਰੇ ਸਟੈਕ ਟ੍ਰੇਸ ਛਾਪਦਾ ਹੈ। ਇਹ ਵੇਖਣ ਲਈ ਕਿ ਤੁਹਾਡਾ ਸਰਵਰ ਕੀ ਕਰ ਰਿਹਾ ਹੈ, ਇਸਦੇ stderr ਆਉਟਪੁੱਟ ਨੂੰ ਵੇਖੋ, ਜੋ Inspector ਵੈੱਬ UI ਵਿੱਚ ਦਿਖਾਉਂਦਾ ਹੈ, ਅਤੇ ਇਤਿਹਾਸ ਪੈਨਲ ਦੇ ਸੁਨੇਹਿਆਂ ਨੂੰ ਵੀ।

### ਸੈਸ਼ਨ ਰਿਕਾਰਡ ਕਰਨਾ

Inspector ਬਾਅਦ ਵਿੱਚ ਵਿਸ਼ਲੇਸ਼ਣ ਲਈ ਸੁਨੇਹਾ ਲੌਗ ਨਿਰਯਾਤ ਕਰ ਸਕਦਾ ਹੈ:
1. ਕਲਿੱਕ ਕਰੋ **Export Log** ਸੁਨੇਹਾ ਪੈਨਲ ਵਿੱਚ
2. JSON ਫ਼ਾਈਲ ਸੰਭਾਲੋ
3. ਸਾਂਝਾ ਕਰਨ ਤੋਂ ਪਹਿਲਾਂ ਲੌਗ ਵਿੱਚੋਂ ਪ੍ਰਮਾਣ-ਪੱਤਰ, ਟੋਕਨ, ਨਿੱਜੀ ਡੇਟਾ ਅਤੇ ਹੋਰ
   ਸੰਵੇਦਨਸ਼ੀਲ ਜਾਣਕਾਰੀ ਹਟਾਓ।

---

## ਵਧੀਆ ਅਮਲ

1. **ਜਲਦੀ ਅਤੇ ਅਕਸਰ ਜਾਂਚੋ** - ਸਿਰਫ਼ ਸਮੱਸਿਆ ਆਉਣ 'ਤੇ ਨਹੀਂ, ਵਿਕਾਸ ਦੌਰਾਨ ਵੀ Inspector ਵਰਤੋ
2. **ਸੌਖਾ ਸ਼ੁਰੂ ਕਰੋ** - ਗੁੰਝਲਦਾਰ ਟੂਲ ਕਾਲਾਂ ਤੋਂ ਪਹਿਲਾਂ ਮੁੱਢਲੀ ਕਨੈਕਟੀਵਿਟੀ ਜਾਂਚੋ
3. **ਸਕੀਮਾ ਜਾਂਚੋ** - ਕਈ ਗਲਤੀਆਂ ਪੈਰਾਮੀਟਰ ਕਿਸਮਾਂ ਦੇ ਨਾ ਮਿਲਣ ਕਰਕੇ ਹੁੰਦੀਆਂ ਹਨ
4. **ਗਲਤੀ ਸੁਨੇਹੇ ਪੜ੍ਹੋ** - MCP ਦੀਆਂ ਗਲਤੀਆਂ ਆਮ ਤੌਰ 'ਤੇ ਸਪਸ਼ਟ ਹੁੰਦੀਆਂ ਹਨ
5. **Inspector ਖੁੱਲ੍ਹਾ ਰੱਖੋ** - ਵਿਕਾਸ ਦੌਰਾਨ ਸਮੱਸਿਆਵਾਂ ਫੜਨ ਵਿੱਚ ਇਹ ਮਦਦ ਕਰਦਾ ਹੈ

---

## ਸੰਖੇਪ

Inspector ਸਰਵਰ ਦੀਆਂ ਵਿਸ਼ੇਸ਼ਤਾਵਾਂ ਖੋਜਣ ਅਤੇ ਕਾਲ ਕਰਨ, ਅਤੇ
ਜਵਾਬਾਂ ਦੀ ਜਾਂਚ ਕਰਨ ਵਿੱਚ ਮਦਦ ਕਰਦਾ ਹੈ। ਇਸ ਪਾਠ ਦੀਆਂ ਉਦਾਹਰਨਾਂ ਲਈ ਆਧੁਨਿਕ ਪ੍ਰੋਟੋਕੋਲ ਮੋਡ ਵਰਤੋ।

## ਆਪਣੀ ਸਮਝ ਪਰਖੋ

1. ਟੂਲਾਂ ਦੀ ਸੂਚੀ ਬਣਾਉਣ 'ਤੇ Inspector ਕੀ ਦਿਖਾਉਂਦਾ ਹੈ?
2. ਕੀ ਸਫਲ ਸਥਾਨਕ ਟੂਲ ਕਾਲ ਇਹ ਸਾਬਤ ਕਰਦੀ ਹੈ ਕਿ ਰਿਮੋਟ ਡਿਪਲੌਇਮੈਂਟ ਸੁਰੱਖਿਅਤ ਹੈ?

ਟੂਲਾਂ ਦੀ ਸੂਚੀ ਸਰਵਰ ਦੇ ਉਪਲਬਧ ਟੂਲ ਦਰਸਾਉਂਦੀ ਹੈ। ਸਫਲ ਕਾਲ ਨਾਲ
ਵਰਤਾਅ ਦੀ ਜਾਂਚ ਕਰਨ ਵਿੱਚ ਮਦਦ ਮਿਲਦੀ ਹੈ, ਪਰ ਇਸ ਨਾਲ ਰਿਮੋਟ ਡਿਪਲੌਇਮੈਂਟ ਦੀ ਸੁਰੱਖਿਆ ਸਾਬਤ ਨਹੀਂ ਹੁੰਦੀ।

## ਅੱਗੇ ਕੀ ਹੈ

ਅੱਗੇ ਜਾਰੀ ਰੱਖੋ [MCP ਸੁਰੱਖਿਆ](../../02-Security/README.md). ਫਿਰ ਇਨ੍ਹਾਂ ਬਾਰੇ ਅਧਿਐਨ ਕਰੋ
[ਸਰਲ ਪ੍ਰਮਾਣੀਕਰਨ](../11-simple-auth/README.md),
[OAuth](../../05-AdvancedTopics/mcp-oauth2-demo/README.md), ਅਤੇ
[Microsoft Entra ਸੁਰੱਖਿਆ](../../05-AdvancedTopics/mcp-security-entra/README.md).
ਉਸ ਤੋਂ ਬਾਅਦ, ਵਾਪਸ ਆਓ [ਜਾਂਚ](../08-testing/README.md) ਅਤੇ
[ਡਿਪਲੌਇਮੈਂਟ](../09-deployment/README.md).

---

## ਵਾਧੂ ਸਰੋਤ

- [MCP Inspector GitHub ਰਿਪੋਜ਼ਟਰੀ](https://github.com/modelcontextprotocol/inspector)
- [MCP Specification - ਪ੍ਰੋਟੋਕੋਲ ਸੁਨੇਹੇ](https://modelcontextprotocol.io/specification/2026-07-28/)
- [JSON-RPC 2.0 Specification](https://www.jsonrpc.org/specification)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->