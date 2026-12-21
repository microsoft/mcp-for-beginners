# VS Code ਸੰਰਚਨਾ ਦੀ ਉਦਾਹਰਨ

ਇਹ ਪਾਠ ਨਿਸ਼ਾਨਾ ਬਣਾਉਂਦਾ ਹੈ [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

VS Code ਵਿੱਚ Copilot ਲਈ ਇੱਕ ਸਥਾਨਕ ਸਰਵਰ ਸੰਰਚਿਤ ਕਰੋ, ਫਿਰ ਪੁਰਾਣੇ
ਐਡੀਟਰ-ਪ੍ਰਬੰਧਿਤ ਸੰਰਚਨਾ ਫਾਰਮੈਟ ਨਾਲ ਤੁਲਨਾ ਕਰੋ।

## ਤੁਸੀਂ ਕੀ ਸਿੱਖੋਗੇ

ਇੱਕ stdio ਸਰਵਰ ਸ਼ਾਮਲ ਕਰੋ ਅਤੇ ਟੂਲ ਕਾਲ ਦਾ ਨਤੀਜਾ ਜਾਂਚੋ।

## ਲੋੜਾਂ

Copilot ਵਾਲਾ VS Code ਅਤੇ [TypeScript ਦਾ ਪਹਿਲਾ ਸਰਵਰ](../../01-first-server/solution/typescript/README.md)
ਜੋ ਪੂਰੇ ਰਿਪੋਜ਼ਟਰੀ ਕਲੋਨ ਵਿੱਚ ਬਣਾਇਆ ਗਿਆ ਸੀ।

## ਮੌਜੂਦਾ Copilot ਸੈੱਟਅੱਪ

ਬਣਾਓ [TypeScript ਦਾ ਪਹਿਲਾ ਸਰਵਰ](../../01-first-server/solution/typescript/README.md).
Copilot ਸੈਸ਼ਨ ਵਿੱਚ, ਚਲਾਓ **MCP: Add Server**, ਚੁਣੋ **Command (stdio)**,
ਅਤੇ ਦਿਓ `node` ਇਸ ਤੋਂ ਬਾਅਦ ਬਣਾਈ ਗਈ ਫ਼ਾਈਲ ਦਾ ਪੂਰਾ ਪਾਥ ਦਿਓ `build/index.js`.
ਇਸਦਾ ਨਾਮ ਰੱਖੋ `hello-mcp` ਅਤੇ ਚੁਣੋ **Global** > **Copilot Global**. Copilot ਨੂੰ ਕਹੋ
ਕਿ ਇਹ ਆਪਣਾ `add` ਟੂਲ ਵਰਤੇ ਅਤੇ ਟੂਲ ਦਾ ਨਤੀਜਾ ਜਾਂਚੇ। ਪੂਰੇ ਕਦਮਾਂ ਲਈ ਵੇਖੋ [ਪਾਠ](../README.md)
।

## ਪੁਰਾਣੀ ਸੰਰਚਨਾ ਦੀ ਉਦਾਹਰਨ

ਹੇਠਾਂ ਦਿੱਤੀ ਸੰਰਚਨਾ ਪੁਰਾਣੀ ਐਡੀਟਰ-ਪ੍ਰਬੰਧਿਤ ਉਦਾਹਰਨ ਹੈ, ਜੋ ਅਪ੍ਰਚਲਿਤ
Local harness ਲਈ ਹੈ। ਯੋਗ ਐਂਟਰੀਆਂ Copilot ਨੂੰ ਭੇਜੀਆਂ ਜਾ ਸਕਦੀਆਂ ਹਨ, ਪਰ
.NET ਉਦਾਹਰਨ ਵਿੱਚ Local-ਵਿਸ਼ੇਸ਼ ਇਨਪੁੱਟ ਪ੍ਰੌਂਪਟ ਨਹੀਂ ਭੇਜਿਆ ਜਾ ਸਕਦਾ। ਵੇਖੋ
[ਸੰਰਚਨਾ ਸੰਦਰਭ](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
ਇਸਨੂੰ ਮੁੜ ਵਰਤਣ ਤੋਂ ਪਹਿਲਾਂ।

### ਪੁਰਾਣਾ ਐਡੀਟਰ-ਪ੍ਰਬੰਧਿਤ mcp.json

ਹਵਾਲੇ ਲਈ ਵਰਤੀ ਜਾਣ ਵਾਲੀ ਇਹ ਫ਼ਾਈਲ ਹੈ, [mcp.json](../../../../../03-GettingStarted/04-vscode/solution/mcp.json)। ਇਸਨੂੰ ਕਾਪੀ ਕਰਕੇ `.vscode` ਉਸ ਫੋਲਡਰ ਵਿੱਚ ਰੱਖੋ ਜੋ ਤੁਸੀਂ VS Code ਵਿੱਚ ਖੋਲ੍ਹਦੇ ਹੋ।

ਆਪਣੇ ਸਰਵਰ ਵੱਲ ਇਸ਼ਾਰਾ ਕਰਨ ਲਈ ਸਰਵਰ ਐਂਟਰੀ ਨੂੰ ਲੋੜ ਅਨੁਸਾਰ ਬਦਲੋ, ਇਸ ਵਿੱਚ ਇਸਨੂੰ ਚਲਾਉਣ ਲਈ ਪੂਰੀ ਕਮਾਂਡ ਵੀ ਸ਼ਾਮਲ ਕਰੋ। ਪੂਰਾ ਪਾਥ ਜਾਂ `${workspaceFolder}`ਵਰਤੋ: ਇਸ ਤਰ੍ਹਾਂ ਦਾ ਇੱਕ ਸਾਪੇਖਿਕ ਪਾਥ `build/index.js` ਸਿਰਫ਼ ਉਦੋਂ ਕੰਮ ਕਰਦਾ ਹੈ ਜਦੋਂ ਖੋਲ੍ਹਿਆ ਹੋਇਆ ਵਰਕਸਪੇਸ ਸਰਵਰ ਦਾ ਆਪਣਾ ਫੋਲਡਰ ਹੋਵੇ।

ਉੱਪਰ ਦੱਸੀ ਉਦਾਹਰਨ ਫ਼ਾਈਲ ਵਿੱਚ ਸਰਵਰ ਐਂਟਰੀ ਇਸ ਤਰ੍ਹਾਂ ਦਿਖਦੀ ਹੈ। ਇਹ ਮੰਨਦੀ ਹੈ ਕਿ ਤੁਸੀਂ ਇਸ ਰਿਪੋਜ਼ਟਰੀ ਨੂੰ ਵਰਕਸਪੇਸ ਵਜੋਂ ਖੋਲ੍ਹਿਆ ਹੈ ਅਤੇ TypeScript ਸਰਵਰ ਨੂੰ [01-first-server](../../../../../03-GettingStarted/01-first-server/solution/typescript)ਤੋਂ ਸ਼ੁਰੂ ਕਰਦੀ ਹੈ, ਇਸ ਲਈ ਪਹਿਲਾਂ ਉਹ ਸਰਵਰ ਬਣਾਓ:

```bash
cd 03-GettingStarted/01-first-server/solution/typescript
npm install
npm run build
```

<details>
<summary>node.js</summary>

```json
{
    "servers": {
        "hello-mcp": {
            "type": "stdio",
            "command": "node",
            "args": [
                "${workspaceFolder}/03-GettingStarted/01-first-server/solution/typescript/build/index.js"
            ]
        }
    }
}
```

</details>

<details>
<summary>.NET</summary>

ਤੁਹਾਨੂੰ GitHub ਰਿਪੋਜ਼ਟਰੀ ਦਾ ਰੂਟ ਦਰਜ ਕਰਨਾ ਪੈ ਸਕਦਾ ਹੈ, ਜੋ ਕਮਾਂਡ ਰਾਹੀਂ ਪ੍ਰਾਪਤ ਕੀਤਾ ਜਾ ਸਕਦਾ ਹੈ, `git rev-parse --show-toplevel`.

```jsonc
{
  "inputs": [
    {
      "type": "promptString",
      "id": "repository-root",
      "description": "The absolute path to the repository root"
    }
  ],
  "servers": {
    "calculator-mcp-dotnet": {
      "type": "stdio",
      "command": "dotnet",
      "args": [
        "run",
        "--project",
        "${input:repository-root}/03-GettingStarted/02-client/solution/server/server.csproj"
      ]
    }
  }
}
```

</details>

node.js ਐਂਟਰੀ ਇਸਨੂੰ ਚਲਾਉਣ ਦੇ ਬਰਾਬਰ ਹੈ `node <repository-root>/03-GettingStarted/01-first-server/solution/typescript/build/index.js`। .NET ਐਂਟਰੀ ਵੀ ਕੰਮ ਕਰਦੀ ਹੈ `${workspaceFolder}` ਦੀ ਥਾਂ `${input:repository-root}` ਜਦੋਂ ਤੁਸੀਂ ਰਿਪੋਜ਼ਟਰੀ ਨੂੰ ਵਰਕਸਪੇਸ ਵਜੋਂ ਖੋਲ੍ਹਿਆ ਹੋਵੇ।

- ਇਸ ਸਰਵਰ ਐਂਟਰੀ ਨੂੰ ਆਪਣੇ ਸਰਵਰ ਦੀ ਫ਼ਾਈਲ ਦੀ ਥਾਂ ਜਾਂ ਆਪਣੇ ਚੁਣੇ ਰਨਟਾਈਮ ਅਤੇ ਸਰਵਰ ਦੀ ਥਾਂ ਮੁਤਾਬਕ ਸਰਵਰ ਸ਼ੁਰੂ ਕਰਨ ਲਈ ਲੋੜੀਂਦੀ ਵਿਧੀ ਅਨੁਸਾਰ ਬਦਲੋ।

## ਪੁਰਾਣੇ ਸਰਵਰ ਦੀਆਂ ਵਿਸ਼ੇਸ਼ਤਾਵਾਂ ਵਰਤੋ

- ਆਈਕਨ 'ਤੇ ਕਲਿੱਕ ਕਰੋ, `play` ਜਦੋਂ ਤੁਸੀਂ ਸ਼ਾਮਲ ਕਰ ਲਿਆ ਹੋਵੇ *mcp.json* ਨੂੰ *.vscode* ਫੋਲਡਰ ਵਿੱਚ,

    ਵੇਖੋ ਕਿ ਉਪਲਬਧ ਟੂਲਾਂ ਦੀ ਗਿਣਤੀ ਵਧਣ ਨਾਲ ਟੂਲਿੰਗ ਆਈਕਨ ਬਦਲਦਾ ਹੈ। ਟੂਲਿੰਗ ਆਈਕਨ GitHub Copilot ਵਿੱਚ ਚੈਟ ਖੇਤਰ ਦੇ ਬਿਲਕੁਲ ਉੱਪਰ ਹੁੰਦਾ ਹੈ।

## ਪੁਰਾਣੇ ਇੰਟਰਫੇਸ ਵਿੱਚ ਟੂਲ ਚਲਾਓ

- ਆਪਣੀ ਚੈਟ ਵਿੰਡੋ ਵਿੱਚ ਅਜਿਹਾ ਪ੍ਰੌਂਪਟ ਲਿਖੋ ਜੋ ਤੁਹਾਡੇ ਟੂਲ ਦੇ ਵੇਰਵੇ ਨਾਲ ਮੇਲ ਖਾਂਦਾ ਹੋਵੇ। ਉਦਾਹਰਨ ਲਈ, ਟੂਲ ਚਲਾਉਣ ਲਈ `add` "add 3 to 20" ਵਰਗਾ ਕੁਝ ਲਿਖੋ।

    ਤੁਹਾਨੂੰ ਚੈਟ ਟੈਕਸਟ ਬਾਕਸ ਦੇ ਉੱਪਰ ਇੱਕ ਟੂਲ ਦਿਖਾਈ ਦੇਣਾ ਚਾਹੀਦਾ ਹੈ, ਜਿਸਨੂੰ ਤੁਸੀਂ ਇਸ ਦ੍ਰਿਸ਼ ਵਾਂਗ ਚਲਾਉਣ ਲਈ ਚੁਣ ਸਕਦੇ ਹੋ:

    ![ਪਹਿਲਾਂ ਵਾਲਾ ਚੈਟ ਇੰਟਰਫੇਸ, ਜਿਸ ਵਿੱਚ add ਟੂਲ ਚਲਾਉਣ ਦੀ ਮਨਜ਼ੂਰੀ ਮੰਗੀ ਗਈ ਹੈ।](../../../../../translated_images/pa/vscode-agent.d5a0e0b897331060.webp)

    ਟੂਲ ਚੁਣਨ ਨਾਲ ਅੰਕੀ ਨਤੀਜਾ "23" ਆਉਣਾ ਚਾਹੀਦਾ ਹੈ, ਜੇ ਤੁਹਾਡਾ ਪ੍ਰੌਂਪਟ ਪਹਿਲਾਂ ਦੱਸੇ ਵਾਂਗ ਸੀ।

## ਸਮੱਸਿਆ-ਨਿਵਾਰਣ

ਜੇ Copilot ਸਰਵਰ ਸ਼ੁਰੂ ਨਹੀਂ ਕਰ ਸਕਦਾ, ਤਾਂ ਜਾਂਚੋ ਕਿ ਸਰਵਰ ਬਣਾਇਆ ਗਿਆ ਹੈ ਅਤੇ
ਸੰਰਚਿਤ ਪੂਰਾ ਪਾਥ ਇਸ ਵੱਲ ਇਸ਼ਾਰਾ ਕਰਦਾ ਹੈ `build/index.js`.

## ਆਪਣੀ ਸਮਝ ਦੀ ਜਾਂਚ ਕਰੋ

ਕੀ `${workspaceFolder}` ਐਡੀਟਰ-ਪ੍ਰਬੰਧਿਤ ਉਦਾਹਰਨ ਵਿੱਚ ਦਰਸਾਉਂਦਾ ਹੈ? ਇਹ ਉਹ
ਫੋਲਡਰ ਹੈ ਜੋ ਤੁਸੀਂ VS Code ਵਿੱਚ ਖੋਲ੍ਹਿਆ ਸੀ, ਇਸ ਲਈ ਸਰਵਰ ਦਾ ਪਾਥ ਉਸ
ਫੋਲਡਰ ਦੇ ਮੁਕਾਬਲੇ ਸਾਪੇਖਿਕ ਹੋਣਾ ਲਾਜ਼ਮੀ ਹੈ। Copilot ਦੀ ਮੂਲ ਸੰਰਚਨਾ ਇੱਕ ਵੱਖਰਾ ਫਾਰਮੈਟ ਵਰਤਦੀ ਹੈ।

## ਸਾਰ

ਮੌਜੂਦਾ Copilot ਸੈੱਟਅੱਪ ਅਤੇ ਪੁਰਾਣੀ ਐਡੀਟਰ-ਪ੍ਰਬੰਧਿਤ ਸੰਰਚਨਾ ਸਰਵਰ ਰਜਿਸਟਰ ਕਰਨ ਲਈ ਵੱਖਰੇ
ਫਾਰਮੈਟ ਵਰਤਦੇ ਹਨ।

## ਅੱਗੇ ਕੀ

ਜਾਰੀ ਰੱਖੋ [stdio ਟ੍ਰਾਂਸਪੋਰਟ](../../05-stdio-server/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->