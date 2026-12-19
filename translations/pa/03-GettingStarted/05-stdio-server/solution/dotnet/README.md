# MCP stdio ਸਰਵਰ - .NET ਹੱਲ

ਇਹ ਪਾਠ ਨਿਸ਼ਾਨਾ ਬਣਾਉਂਦਾ ਹੈ [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) ਅਧਿਕਾਰਤ C# SDK 2.4.1।

## ਸੰਖੇਪ ਜਾਣਕਾਰੀ

ਇਹ ਹੱਲ HTTP ਲਿਸਨਰ ਖੋਲ੍ਹਣ ਦੀ ਬਜਾਏ ਮਿਆਰੀ ਇਨਪੁੱਟ ਅਤੇ ਆਉਟਪੁੱਟ ਰਾਹੀਂ ਸੰਚਾਰ ਕਰਦਾ ਹੈ। SDK ਖੋਜ, ਹਰ ਬੇਨਤੀ ਲਈ ਵਰਜਨ ਅਤੇ ਸਮਰੱਥਾ ਮੈਟਾਡੇਟਾ, ਅਤੇ `resultType` ਫੀਲਡ ਲਾਗੂ ਕਰਦਾ ਹੈ।

## ਤੁਸੀਂ ਕੀ ਸਿੱਖੋਗੇ

stdio ਸਰਵਰ ਸ਼ੁਰੂ ਕਰੋ ਅਤੇ ਇਸਦੇ ਚਾਰ ਟੂਲਾਂ ਦੀ ਜਾਂਚ ਕਰੋ।

## ਪੂਰਵ-ਲੋੜਾਂ

- [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (ਰਨਟਾਈਮ 10.0.15)
- [Node.js 26.14.0 LTS](https://nodejs.org/) Inspector 2.18.0 ਲਈ
- .NET ਡਿਪੈਂਡੈਂਸੀ ਇੰਜੈਕਸ਼ਨ ਦੀ ਮੁੱਢਲੀ ਸਮਝ
- ਸਮੀਖਿਆ ਕਰੋ [stdio ਪਾਠ](../../README.md).

## ਸੈੱਟਅੱਪ ਹਦਾਇਤਾਂ

ਇਸ ਡਾਇਰੈਕਟਰੀ ਤੋਂ ਇਹ ਕਮਾਂਡਾਂ ਚਲਾਓ।

### ਕਦਮ 1: ਡਿਪੈਂਡੈਂਸੀਆਂ ਰੀਸਟੋਰ ਕਰੋ

```bash
dotnet restore
```

### ਕਦਮ 2: ਪ੍ਰੋਜੈਕਟ ਬਿਲਡ ਕਰੋ

```bash
dotnet build
```

## ਸਰਵਰ ਚਲਾਉਣਾ

stdio ਸਰਵਰ ਪੁਰਾਣੇ HTTP-ਅਧਾਰਿਤ ਸਰਵਰ ਨਾਲੋਂ ਵੱਖਰੇ ਢੰਗ ਨਾਲ ਚੱਲਦਾ ਹੈ। ਵੈੱਬ ਸਰਵਰ ਸ਼ੁਰੂ ਕਰਨ ਦੀ ਬਜਾਏ, ਇਹ stdin ਰਾਹੀਂ/stdout ਨਾਲ ਸੰਚਾਰ ਕਰਦਾ ਹੈ:

```bash
dotnet run
```

**ਮਹੱਤਵਪੂਰਨ**: ਸਰਵਰ ਅਟਕਿਆ ਹੋਇਆ ਦਿਸੇਗਾ—ਇਹ ਆਮ ਗੱਲ ਹੈ! ਇਹ stdin ਤੋਂ JSON-RPC ਸੁਨੇਹਿਆਂ ਦੀ ਉਡੀਕ ਕਰ ਰਿਹਾ ਹੈ।
ਸਰਵਰ ਦਿੱਤੇ ਗਏ ਨਾਂ ਅਤੇ ਨੰਬਰ stderr ਵਿੱਚ ਲੌਗ ਕਰਦਾ ਹੈ। ਗੈਰ-ਸੰਵੇਦਨਸ਼ੀਲ
ਉਦਾਹਰਨਾਂ ਵਰਤੋ ਅਤੇ ਲੌਗ ਸਾਂਝੇ ਕਰਨ ਤੋਂ ਪਹਿਲਾਂ ਉਨ੍ਹਾਂ ਦੀ ਸਮੀਖਿਆ ਕਰੋ।

## ਸਰਵਰ ਦੀ ਜਾਂਚ ਕਰਨਾ

ਸਵੈਚਾਲਿਤ ਜਾਂਚਾਂ ਲਈ, ਪੂਰੇ ਰਿਪੋਜ਼ਟਰੀ ਕਲੋਨ ਤੋਂ [.NET ਟੈਸਟ ਹਦਾਇਤਾਂ](../../../tests/dotnet/README.md) ਦੀ ਪਾਲਣਾ ਕਰੋ। ਇਹ ਪ੍ਰੋਟੋਕੋਲ ਵਰਜਨ ਨੂੰ ਨਿਰਧਾਰਤ ਕਰਦੀਆਂ ਹਨ `2026-07-28` ਅਤੇ ਖੋਜ ਤੇ ਸਾਰੇ ਚਾਰ ਟੂਲਾਂ ਦੀ ਜਾਂਚ ਕਰਦੀਆਂ ਹਨ।

### ਤਰੀਕਾ 1: MCP Inspector ਦੀ ਵਰਤੋਂ ਕਰਕੇ (ਸਿਫ਼ਾਰਸ਼ੀ)

```powershell
npx @modelcontextprotocol/inspector@2.18.0 dotnet .\bin\Debug\net10.0\mcp-stdio-server.dll
```

ਇਹ ਕੰਮ ਕਰੇਗਾ:
1. ਤੁਹਾਡੇ ਸਰਵਰ ਨੂੰ ਸਬਪ੍ਰੋਸੈੱਸ ਵਜੋਂ ਸ਼ੁਰੂ ਕਰੇਗਾ
2. ਜਾਂਚ ਲਈ ਇੱਕ ਵੈੱਬ ਇੰਟਰਫੇਸ ਖੋਲ੍ਹੇਗਾ
3. ਤੁਹਾਨੂੰ ਸਰਵਰ ਦੇ ਸਾਰੇ ਟੂਲਾਂ ਦੀ ਇੰਟਰਐਕਟਿਵ ਜਾਂਚ ਕਰਨ ਦੇਵੇਗਾ

### ਤਰੀਕਾ 2: ਕਮਾਂਡ ਲਾਈਨ ਰਾਹੀਂ ਸਿੱਧੀ ਜਾਂਚ

ਇੰਟਰਐਕਟਿਵ UI ਖੋਲ੍ਹੇ ਬਿਨਾਂ ਟੂਲਾਂ ਦੀ ਸੂਚੀ ਵੇਖੋ:

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli dotnet .\bin\Debug\net10.0\mcp-stdio-server.dll --method tools/list --protocol-era modern
```

ਜੇ ਤੁਹਾਡੀ npm ਰਜਿਸਟਰੀ ਵਿੱਚ ਨਿਰਧਾਰਤ Inspector ਰਿਲੀਜ਼ ਮੌਜੂਦ ਨਹੀਂ ਹੈ, ਤਾਂ
[.NET ਟੈਸਟ ਹਦਾਇਤਾਂ](../../../tests/dotnet/README.md) ਦੱਸਦੀਆਂ ਹਨ ਕਿ ਇਸਨੂੰ ਕਿਵੇਂ
ਸਰੋਤ ਕੋਡ ਤੋਂ ਬਿਲਡ ਕਰਨਾ ਹੈ। `--protocol-era modern` CLI ਦੇ ਪੁਰਾਣੇ
ਡਿਫ਼ਾਲਟ ਤੋਂ ਬਚਣ ਲਈ ਇਸਨੂੰ ਵਰਤੋ।

### ਉਪਲਬਧ ਟੂਲ

ਸਰਵਰ ਇਹ ਟੂਲ ਮੁਹੱਈਆ ਕਰਦਾ ਹੈ:

- **add_numbers(a, b)**: ਦੋ ਨੰਬਰਾਂ ਨੂੰ ਜੋੜੋ
- **multiply_numbers(a, b)**: ਦੋ ਨੰਬਰਾਂ ਨੂੰ ਗੁਣਾ ਕਰੋ
- **get_greeting(name)**: ਵਿਅਕਤੀਗਤ ਸ਼ੁਭਕਾਮਨਾ ਬਣਾਓ
- **get_server_info()**: ਸਰਵਰ ਬਾਰੇ ਜਾਣਕਾਰੀ ਪ੍ਰਾਪਤ ਕਰੋ

C# ਵਿਧੀਆਂ ਨੂੰ ਕਿਹਾ ਜਾਂਦਾ ਹੈ `AddNumbers`, `MultiplyNumbers`, ਆਦਿ; MCP C# snake_case snake_case, ਇਸ ਲਈ ਟੂਲਾਂ ਨੂੰ ਕਾਲ ਕਰਦੇ ਸਮੇਂ ਇਹ ਨਾਂ ਵਰਤੋ।

### Claude Desktop ਨਾਲ ਜਾਂਚ

ਇਸ ਸਰਵਰ ਨੂੰ Claude Desktop ਨਾਲ ਵਰਤਣ ਲਈ, ਇਹ ਸੰਰਚਨਾ ਆਪਣੇ `claude_desktop_config.json`:

```json
{
  "mcpServers": {
    "example-stdio-server": {
      "command": "dotnet",
      "args": ["/absolute/path/to/mcp-stdio-server.dll"]
    }
  }
}
```

ਪਹਿਲਾਂ ਬਿਲਡ ਕਰੋ ਅਤੇ ਕੰਪਾਇਲ ਕੀਤੀ DLL ਦਾ ਪੂਰਾ ਪਾਥ ਵਰਤੋ, ਕਿਉਂਕਿ Claude
Desktop ਸਰਵਰ ਨੂੰ ਇਸ ਫੋਲਡਰ ਤੋਂ ਸ਼ੁਰੂ ਨਹੀਂ ਕਰਦਾ। ਇਸ ਨਾਲ ਬਿਲਡ ਆਉਟਪੁੱਟ ਵੀ
stdio ਪ੍ਰੋਟੋਕੋਲ ਸਟ੍ਰੀਮ ਤੋਂ ਬਾਹਰ ਰਹਿੰਦੀ ਹੈ।

## ਪ੍ਰੋਜੈਕਟ ਦੀ ਬਣਤਰ

```text
dotnet/
├── Program.cs           # Main server setup and configuration
├── Tools.cs            # Tool implementations
├── server.csproj       # Project file with dependencies
├── server.sln         # Solution file
└── README.md          # This file
```

## ਟ੍ਰਾਂਸਪੋਰਟ ਦੀ ਚੋਣ

ਇਹ ਕਨਸੋਲ ਐਪਲੀਕੇਸ਼ਨ ਵਰਤਦੀ ਹੈ `Host.CreateApplicationBuilder()` ਅਤੇ `WithStdioServerTransport()`। ਨੈੱਟਵਰਕ ਸੇਵਾ ਲਈ, ਵੱਖਰਾ [Streamable HTTP ਨਮੂਨਾ](../../../06-http-streaming/solution/dotnet/README.md)ਵਰਤੋ, ਜੋ ASP.NET Core ਅਤੇ `app.MapMcp()`.

**ਪੁਰਾਣੇ ਸੰਸਕਰਣ ਬਾਰੇ ਨੋਟ:** HTTP+SSE ਨੂੰ ਅਪ੍ਰਚਲਿਤ ਘੋਸ਼ਿਤ ਕੀਤਾ ਗਿਆ ਹੈ। Streamable HTTP ਹਾਲੇ ਵੀ ਸਮਰਥਿਤ ਹੈ; ਇਹ ਅਪ੍ਰਚਲਿਤ HTTP+SSE ਤਰੀਕੇ ਵਾਲਾ ਟ੍ਰਾਂਸਪੋਰਟ ਨਹੀਂ ਹੈ।

## ਵਿਕਾਸ ਵਿਸ਼ੇਸ਼ਤਾਵਾਂ

- **ਡਿਪੈਂਡੈਂਸੀ ਇੰਜੈਕਸ਼ਨ**: ਸੇਵਾਵਾਂ ਅਤੇ ਲੌਗਿੰਗ ਲਈ ਪੂਰਾ DI ਸਮਰਥਨ
- **ਸੰਰਚਿਤ ਲੌਗਿੰਗ**: ਇਸਦੀ ਵਰਤੋਂ ਕਰਕੇ stderr ਵਿੱਚ ਢੰਗ ਨਾਲ ਲੌਗਿੰਗ `ILogger<T>`
- **ਟੂਲ ਐਟ੍ਰਿਬਿਊਟ**: ਇਸਦੀ ਵਰਤੋਂ ਕਰਕੇ ਸਾਫ਼-ਸੁਥਰੀ ਟੂਲ ਪਰਿਭਾਸ਼ਾ `[McpServerTool]` ਐਟ੍ਰਿਬਿਊਟਾਂ ਨਾਲ
- **Async ਸਮਰਥਨ**: ਸਾਰੇ ਟੂਲ async ਕਾਰਵਾਈਆਂ ਦਾ ਸਮਰਥਨ ਕਰਦੇ ਹਨ
- **ਗਲਤੀ ਸੰਭਾਲ**: ਨਰਮਾਈ ਨਾਲ ਗਲਤੀਆਂ ਸੰਭਾਲਣਾ ਅਤੇ ਲੌਗ ਕਰਨਾ

## ਵਿਕਾਸ ਲਈ ਸੁਝਾਅ

- ਵਰਤੋ `ILogger` ਲੌਗਿੰਗ ਲਈ (stdout ਵਿੱਚ ਕਦੇ ਵੀ ਸਿੱਧਾ ਨਾ ਲਿਖੋ)
- ਇਸ ਨਾਲ ਬਿਲਡ ਕਰੋ `dotnet build` ਜਾਂਚ ਕਰਨ ਤੋਂ ਪਹਿਲਾਂ
- ਦ੍ਰਿਸ਼ਮਾਨ ਡੀਬੱਗਿੰਗ ਲਈ Inspector ਨਾਲ ਜਾਂਚ ਕਰੋ
- ਸਾਰੀ ਲੌਗਿੰਗ stderr ਵਿੱਚ ਜਾਂਦੀ ਹੈ: `Program.cs` ਸੈੱਟ ਕਰਦਾ ਹੈ `LogToStandardErrorThreshold = LogLevel.Trace` ਕਨਸੋਲ ਲੌਗਰ ਉੱਤੇ, ਜਿਸਦਾ ਡਿਫ਼ਾਲਟ ਟੀਚਾ stdout ਹੈ
- ਸਰਵਰ ਬੰਦ ਕਰਨ ਦੇ ਸੰਕੇਤਾਂ ਨੂੰ ਸੁਚੱਜੇ ਢੰਗ ਨਾਲ ਸੰਭਾਲਦਾ ਹੈ

ਇਹ ਹੱਲ .NET ਅਤੇ ਮੌਜੂਦਾ MCP specification ਦੀ ਵਰਤੋਂ ਕਰਕੇ stdio ਟ੍ਰਾਂਸਪੋਰਟ ਦਿਖਾਉਂਦਾ ਹੈ
।

## ਸਮੱਸਿਆ-ਨਿਵਾਰਣ

ਜੇ Inspector ਸਰਵਰ ਸ਼ੁਰੂ ਨਹੀਂ ਕਰ ਸਕਦਾ, ਤਾਂ ਜਾਂਚੋ ਕਿ `dotnet build` ਪੂਰਾ ਹੋ ਗਿਆ ਹੈ ਅਤੇ
ਕੰਪਾਇਲ ਕੀਤੀ DLL ਉੱਪਰ ਦਿਖਾਏ ਪਾਥ ਉੱਤੇ ਮੌਜੂਦ ਹੈ।

## ਆਪਣੀ ਸਮਝ ਦੀ ਜਾਂਚ ਕਰੋ

ਸਰਵਰ ਦੇ ਲੌਗ stderr ਵਿੱਚ ਕਿਉਂ ਜਾਣੇ ਚਾਹੀਦੇ ਹਨ? stdout ਕਲਾਇੰਟ ਨੂੰ MCP ਸੁਨੇਹੇ ਭੇਜਦਾ ਹੈ।

## ਸਾਰ

ਸਰਵਰ HTTP ਪੋਰਟ ਖੋਲ੍ਹੇ ਬਿਨਾਂ stdio ਰਾਹੀਂ ਟੂਲ ਕਾਲਾਂ ਸੰਭਾਲਦਾ ਹੈ।

## ਅੱਗੇ ਕੀ

ਅੱਗੇ ਜਾਰੀ ਰੱਖੋ [Streamable HTTP](../../../06-http-streaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->