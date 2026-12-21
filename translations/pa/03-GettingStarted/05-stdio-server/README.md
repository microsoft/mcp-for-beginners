# stdio ਟ੍ਰਾਂਸਪੋਰਟ ਵਾਲਾ MCP ਸਰਵਰ

ਇਹ ਪਾਠ ਨਿਸ਼ਾਨਾ ਬਣਾਉਂਦਾ ਹੈ [MCP ਨਿਰਧਾਰਨ 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**ਪੱਧਰ:** ਸ਼ੁਰੂਆਤੀ। **ਯੋਜਨਾ ਅਨੁਮਾਨ:** 45–90 ਮਿੰਟ, ਸੈੱਟਅੱਪ ਦਾ ਸਮਾਂ ਛੱਡ ਕੇ।
**ਪੂਰਵ-ਲੋੜ:** [ਤੁਹਾਡਾ ਪਹਿਲਾ ਸਰਵਰ](../01-first-server/README.md).

**ਸਿੱਖਣ ਦਾ ਕ੍ਰਮ:** [ਪਿਛਲਾ: VS Code](../04-vscode/README.md) |
[ਅਗਲਾ: Streamable HTTP](../06-http-streaming/README.md).

ਵਰਤੋ **stdio** ਜਦੋਂ ਕੋਈ ਕਲਾਇੰਟ ਸਥਾਨਕ ਸਰਵਰ ਪ੍ਰਕਿਰਿਆ ਸ਼ੁਰੂ ਕਰਦਾ ਹੈ। ਵਰਤੋ
**Streamable HTTP** ਪ੍ਰਮਾਣੀਕਰਨ ਵਾਲੇ ਵੱਖਰੇ ਤੌਰ 'ਤੇ ਹੋਸਟ ਕੀਤੇ ਸਰਵਰ ਲਈ
ਅਤੇ HTTP ਸੁਰੱਖਿਆ ਨਿਯੰਤਰਣ। ਕੋਈ ਵੀ ਟ੍ਰਾਂਸਪੋਰਟ ਹਰ ਹਾਲਤ ਵਿੱਚ ਵਧੇਰੇ ਸੁਰੱਖਿਅਤ
ਜਾਂ ਤੇਜ਼ ਨਹੀਂ ਹੁੰਦਾ; ਆਪਣੀ ਡਿਪਲੌਇਮੈਂਟ ਸੀਮਾ ਮੁਤਾਬਕ ਚੁਣੋ।

stdio ਟ੍ਰਾਂਸਪੋਰਟ MCP ਸੁਨੇਹਿਆਂ ਨੂੰ ਚਾਈਲਡ ਪ੍ਰਕਿਰਿਆ ਦੇ ਮਿਆਰੀ
ਇਨਪੁੱਟ ਅਤੇ ਆਉਟਪੁੱਟ ਰਾਹੀਂ ਲਿਜਾਂਦਾ ਹੈ। ਪੁਰਾਣਾ HTTP+SSE ਟ੍ਰਾਂਸਪੋਰਟ ਅਪ੍ਰਚਲਿਤ ਹੈ; ਇਸ ਨਾਲ ਮੌਜੂਦਾ Streamable HTTP ਵਿੱਚ
SSE ਜਵਾਬ ਅਪ੍ਰਚਲਿਤ ਨਹੀਂ ਹੁੰਦੇ।

## ਸੰਖੇਪ ਜਾਣਕਾਰੀ

ਇਸ ਪਾਠ ਵਿੱਚ stdio ਟ੍ਰਾਂਸਪੋਰਟ ਦੀ ਵਰਤੋਂ ਕਰਕੇ MCP ਸਰਵਰ ਬਣਾਉਣ ਅਤੇ ਵਰਤਣ ਦਾ ਤਰੀਕਾ ਦੱਸਿਆ ਗਿਆ ਹੈ।

## ਸਿੱਖਣ ਦੇ ਉਦੇਸ਼

ਇਸ ਪਾਠ ਦੇ ਅੰਤ ਤੱਕ, ਤੁਸੀਂ ਇਹ ਕਰ ਸਕੋਗੇ:

- stdio ਟ੍ਰਾਂਸਪੋਰਟ ਦੀ ਵਰਤੋਂ ਕਰਕੇ MCP ਸਰਵਰ ਬਣਾਉਣਾ।
- Inspector ਦੀ ਵਰਤੋਂ ਕਰਕੇ MCP ਸਰਵਰ ਡੀਬੱਗ ਕਰਨਾ।
- Visual Studio Code ਦੀ ਵਰਤੋਂ ਕਰਕੇ MCP ਸਰਵਰ ਵਰਤਣਾ।
- ਕਲਾਇੰਟ ਵੱਲੋਂ ਪ੍ਰਬੰਧਿਤ ਸਥਾਨਕ ਪ੍ਰਕਿਰਿਆ ਲਈ stdio ਅਤੇ ਹੋਸਟ ਕੀਤੇ ਸਰਵਰ ਲਈ HTTP ਚੁਣਨਾ।


## stdio ਟ੍ਰਾਂਸਪੋਰਟ - ਇਹ ਕਿਵੇਂ ਕੰਮ ਕਰਦਾ ਹੈ

stdio ਟ੍ਰਾਂਸਪੋਰਟ MCP ਨਿਰਧਾਰਨ ਵਿੱਚ ਦੋ ਮਿਆਰੀ ਟ੍ਰਾਂਸਪੋਰਟਾਂ ਵਿੱਚੋਂ ਇੱਕ ਹੈ
`2026-07-28`। ਇਹ ਇਸ ਤਰ੍ਹਾਂ ਕੰਮ ਕਰਦਾ ਹੈ:

- **ਸਧਾਰਨ ਸੰਚਾਰ**: ਸਰਵਰ ਮਿਆਰੀ ਇਨਪੁੱਟ ਤੋਂ JSON-RPC ਸੁਨੇਹੇ ਪੜ੍ਹਦਾ ਹੈ (`stdin`) ਅਤੇ ਮਿਆਰੀ ਆਉਟਪੁੱਟ ਵੱਲ ਸੁਨੇਹੇ ਭੇਜਦਾ ਹੈ (`stdout`).
- **ਪ੍ਰਕਿਰਿਆ-ਆਧਾਰਿਤ**: ਕਲਾਇੰਟ MCP ਸਰਵਰ ਨੂੰ ਸਬਪ੍ਰਕਿਰਿਆ ਵਜੋਂ ਸ਼ੁਰੂ ਕਰਦਾ ਹੈ।
- **ਸੁਨੇਹੇ ਦਾ ਫਾਰਮੈਟ**: ਸੁਨੇਹੇ ਵੱਖ-ਵੱਖ JSON-RPC ਬੇਨਤੀਆਂ, ਸੂਚਨਾਵਾਂ ਜਾਂ ਜਵਾਬ ਹੁੰਦੇ ਹਨ, ਜਿਨ੍ਹਾਂ ਨੂੰ ਨਵੀਂ ਲਾਈਨ ਨਾਲ ਵੱਖ ਕੀਤਾ ਜਾਂਦਾ ਹੈ।
- **ਲੌਗਿੰਗ**: ਸਰਵਰ ਮਿਆਰੀ ਗਲਤੀ ਸਟ੍ਰੀਮ 'ਤੇ UTF-8 ਸਤਰਾਂ ਲਿਖ ਸਕਦਾ ਹੈ (`stderr`) ਲੌਗਿੰਗ ਦੇ ਉਦੇਸ਼ਾਂ ਲਈ।

### ਮੁੱਖ ਲੋੜਾਂ:
- ਸੁਨੇਹੇ ਨਵੀਂਆਂ ਲਾਈਨਾਂ ਨਾਲ ਵੱਖ ਕੀਤੇ ਹੋਣੇ ਲਾਜ਼ਮੀ ਹਨ ਅਤੇ ਉਨ੍ਹਾਂ ਵਿੱਚ ਨਵੀਂਆਂ ਲਾਈਨਾਂ ਸ਼ਾਮਲ ਨਹੀਂ ਹੋਣੀਆਂ ਚਾਹੀਦੀਆਂ
- ਸਰਵਰ ਨੂੰ ਇਸ 'ਤੇ ਕੁਝ ਵੀ ਨਹੀਂ ਲਿਖਣਾ ਚਾਹੀਦਾ `stdout` ਜੋ ਵੈਧ MCP ਸੁਨੇਹਾ ਨਾ ਹੋਵੇ
- ਕਲਾਇੰਟ ਨੂੰ ਸਰਵਰ ਦੇ `stdin` 'ਤੇ ਅਜਿਹਾ ਕੁਝ ਨਹੀਂ ਲਿਖਣਾ ਚਾਹੀਦਾ ਜੋ ਵੈਧ MCP ਸੁਨੇਹਾ ਨਾ ਹੋਵੇ

### TypeScript

ਇਹ [TypeScript ਉਦਾਹਰਨ](#typescript-stdio-server-example) ਆਧੁਨਿਕ
ਵਿਰਾਸਤੀ ਹੈਂਡਸ਼ੇਕ ਕਨੈਕਸ਼ਨ ਦੀ ਬਜਾਏ ਸਰਵਿੰਗ ਐਂਟਰੀ ਵਰਤਦੀ ਹੈ।

### Python

ਇਹ [Python ਅਭਿਆਸ](#step-1-create-a-basic-stdio-server) ਇੱਕ `MCPServer`
(ਬਣਾਉਂਦਾ ਹੈ, ਜਿਸਨੂੰ ਕਿਹਾ ਜਾਂਦਾ ਹੈ `FastMCP` SDK 1.x ਵਿੱਚ)ਡੈਕੋਰੇਟਰਾਂ ਨਾਲ ਟੂਲ ਰਜਿਸਟਰ ਕਰਦਾ ਹੈ ਅਤੇ ਸ਼ੁਰੂ ਕਰਦਾ ਹੈ
stdio ਟ੍ਰਾਂਸਪੋਰਟ ਨੂੰ `server.run(transport="stdio")`.

### .NET

ਇਹ ਟੁਕੜਾ ਟ੍ਰਾਂਸਪੋਰਟ ਕੌਂਫਿਗਰ ਕਰਦਾ ਹੈ; ਹੇਠਾਂ ਦਿੱਤੀ ਪੂਰੀ ਉਦਾਹਰਨ
ਕਲਾਸ ਨੂੰ ਵੀ `Tools` ਪਰਿਭਾਸ਼ਿਤ ਕਰਦੀ ਹੈ।

```csharp
using Microsoft.Extensions.DependencyInjection;
using Microsoft.Extensions.Hosting;
using Microsoft.Extensions.Logging;
using ModelContextProtocol.Server;

var builder = Host.CreateApplicationBuilder(args);

builder.Services
    .AddMcpServer()
    .WithStdioServerTransport()
    .WithTools<Tools>();

// The console logger writes to stdout by default; stdout carries the JSON-RPC
// messages, so send all log output to stderr instead
builder.Logging.AddConsole(options => options.LogToStandardErrorThreshold = LogLevel.Trace);

var app = builder.Build();
await app.RunAsync();
```

ਵਿਰਾਸਤੀ HTTP+SSE ਟ੍ਰਾਂਸਪੋਰਟ ਵਰਤਣ ਵਾਲੇ ਸਰਵਰਾਂ ਤੋਂ ਉਲਟ, stdio ਸਰਵਰ:

- ਵੈੱਬ ਸਰਵਰ ਸੈੱਟਅੱਪ ਜਾਂ HTTP ਐਂਡਪੌਇੰਟਾਂ ਦੀ ਲੋੜ ਨਹੀਂ ਰੱਖਦੇ
- ਕਲਾਇੰਟ ਵੱਲੋਂ ਸਬਪ੍ਰਕਿਰਿਆਵਾਂ ਵਜੋਂ ਸ਼ੁਰੂ ਕੀਤੇ ਜਾਂਦੇ ਹਨ
- stdin/stdout ਸਟ੍ਰੀਮਾਂ ਰਾਹੀਂ ਸੰਚਾਰ ਕਰਦੇ ਹਨ
- ਲਾਗੂ ਕਰਨ ਅਤੇ ਡੀਬੱਗ ਕਰਨ ਵਿੱਚ ਸੌਖੇ ਹੁੰਦੇ ਹਨ

## ਅਭਿਆਸ: stdio ਸਰਵਰ ਬਣਾਉਣਾ

ਆਪਣਾ ਸਰਵਰ ਬਣਾਉਣ ਲਈ, ਸਾਨੂੰ ਦੋ ਗੱਲਾਂ ਧਿਆਨ ਵਿੱਚ ਰੱਖਣੀਆਂ ਚਾਹੀਦੀਆਂ ਹਨ:

- ਕਲਾਇੰਟ ਸਰਵਰ ਨੂੰ ਸਬਪ੍ਰਕਿਰਿਆ ਵਜੋਂ ਸ਼ੁਰੂ ਕਰਦਾ ਹੈ ਅਤੇ stdin/stdout ਰਾਹੀਂ ਇਸ ਨਾਲ ਗੱਲ ਕਰਦਾ ਹੈ, ਇਸ ਲਈ ਵੈੱਬ ਸਰਵਰ ਜਾਂ HTTP ਐਂਡਪੌਇੰਟਾਂ ਦੀ ਲੋੜ ਨਹੀਂ ਹੈ।
- stdout ਸਿਰਫ਼ JSON-RPC ਸੁਨੇਹਿਆਂ ਲਈ ਹੈ, ਇਸ ਲਈ ਸਾਰੀ ਲੌਗਿੰਗ stderr 'ਤੇ ਹੋਣੀ ਚਾਹੀਦੀ ਹੈ।

## ਪ੍ਰਯੋਗਸ਼ਾਲਾ: ਸਧਾਰਨ MCP stdio ਸਰਵਰ ਬਣਾਉਣਾ

ਇਸ ਪ੍ਰਯੋਗਸ਼ਾਲਾ ਵਿੱਚ, ਟੂਲਾਂ ਵਾਲਾ ਸਥਾਨਕ stdio ਸਰਵਰ ਬਣਾਓ, ਜਿਨ੍ਹਾਂ ਨੂੰ MCP ਕਲਾਇੰਟ ਕਾਲ ਕਰ ਸਕਦਾ ਹੈ।

### ਪੂਰਵ-ਲੋੜਾਂ

- Python 3.10 ਜਾਂ ਇਸ ਤੋਂ ਬਾਅਦ ਦਾ ਸੰਸਕਰਣ
- MCP Python SDK: `pip install "mcp[cli]>=2.3.0,<3"`
- ਅਸਿੰਕ੍ਰੋਨਸ ਪ੍ਰੋਗਰਾਮਿੰਗ ਦੀ ਮੁੱਢਲੀ ਸਮਝ

## ਅਪ੍ਰਚਲਿਤ SSE ਤਰੀਕੇ ਨਾਲ ਮੁੱਖ ਅੰਤਰ

ਇੱਥੇ, ਅਪ੍ਰਚਲਿਤ ਤਰੀਕੇ ਦਾ ਮਤਲਬ ਵਿਰਾਸਤੀ HTTP+SSE ਟ੍ਰਾਂਸਪੋਰਟ ਹੈ, ਨਾ ਕਿ
Streamable HTTP ਵੱਲੋਂ ਵਰਤਿਆ ਜਾਣ ਵਾਲਾ SSE ਜਵਾਬ ਫਾਰਮੈਟ।

**stdio ਟ੍ਰਾਂਸਪੋਰਟ (ਮੌਜੂਦਾ ਮਿਆਰ):**

- ਸਧਾਰਨ ਸਬਪ੍ਰਕਿਰਿਆ ਮਾਡਲ - ਕਲਾਇੰਟ ਸਰਵਰ ਨੂੰ ਚਾਈਲਡ ਪ੍ਰਕਿਰਿਆ ਵਜੋਂ ਸ਼ੁਰੂ ਕਰਦਾ ਹੈ
- stdin/stdout ਰਾਹੀਂ JSON-RPC ਸੁਨੇਹਿਆਂ ਨਾਲ ਸੰਚਾਰ
- HTTP ਸਰਵਰ ਸੈੱਟਅੱਪ ਦੀ ਲੋੜ ਨਹੀਂ
- ਸਥਾਨਕ ਸਰਵਰ ਪ੍ਰਕਿਰਿਆ ਲਈ ਨੈੱਟਵਰਕ ਲਿਸਨਰ ਦੀ ਲੋੜ ਨਹੀਂ
- ਡੀਬੱਗਿੰਗ ਅਤੇ ਵਿਕਾਸ ਆਸਾਨ

**HTTP+SSE ਟ੍ਰਾਂਸਪੋਰਟ** (ਤੋਂ ਅਪ੍ਰਚਲਿਤ
[MCP 2025-03-26](https://modelcontextprotocol.io/specification/2025-03-26/basic/transports#backwards-compatibility)):

- SSE ਐਂਡਪੌਇੰਟਾਂ ਵਾਲਾ HTTP ਸਰਵਰ ਲਾਜ਼ਮੀ
- ਵੈੱਬ ਸਰਵਰ ਢਾਂਚੇ ਨਾਲ ਵਧੇਰੇ ਗੁੰਝਲਦਾਰ ਸੈੱਟਅੱਪ
- HTTP ਐਂਡਪੌਇੰਟਾਂ ਲਈ ਵਾਧੂ ਸੁਰੱਖਿਆ ਵਿਚਾਰ
- ਹੁਣ ਵੈੱਬ-ਆਧਾਰਿਤ ਹਾਲਤਾਂ ਲਈ Streamable HTTP ਨੇ ਇਸਦੀ ਥਾਂ ਲੈ ਲਈ ਹੈ

### stdio ਟ੍ਰਾਂਸਪੋਰਟ ਨਾਲ ਸਰਵਰ ਬਣਾਉਣਾ

ਆਪਣਾ stdio ਸਰਵਰ ਬਣਾਉਣ ਲਈ, ਸਾਨੂੰ ਇਹ ਕਰਨਾ ਹੋਵੇਗਾ:

1. **ਲੋੜੀਂਦੀਆਂ ਲਾਇਬ੍ਰੇਰੀਆਂ ਇੰਪੋਰਟ ਕਰੋ** - ਸਾਨੂੰ MCP ਸਰਵਰ ਦੇ ਹਿੱਸਿਆਂ ਅਤੇ stdio ਟ੍ਰਾਂਸਪੋਰਟ ਦੀ ਲੋੜ ਹੈ
2. **ਸਰਵਰ ਦੀ ਇੱਕ ਇੰਸਟੈਂਸ ਬਣਾਓ** - ਸਰਵਰ ਦੀਆਂ ਸਮਰੱਥਾਵਾਂ ਪਰਿਭਾਸ਼ਿਤ ਕਰੋ
3. **ਟੂਲ ਪਰਿਭਾਸ਼ਿਤ ਕਰੋ** - ਉਹ ਕਾਰਜਸ਼ੀਲਤਾ ਸ਼ਾਮਲ ਕਰੋ ਜਿਸਨੂੰ ਅਸੀਂ ਉਪਲਬਧ ਕਰਵਾਉਣਾ ਚਾਹੁੰਦੇ ਹਾਂ
4. **ਟ੍ਰਾਂਸਪੋਰਟ ਸੈੱਟ ਅੱਪ ਕਰੋ** - stdio ਸੰਚਾਰ ਕੌਂਫਿਗਰ ਕਰੋ
5. **ਸਰਵਰ ਚਲਾਓ** - ਸਰਵਰ ਸ਼ੁਰੂ ਕਰੋ ਅਤੇ ਸੁਨੇਹਿਆਂ ਨੂੰ ਸੰਭਾਲੋ

ਆਓ ਇਸਨੂੰ ਕਦਮ-ਦਰ-ਕਦਮ ਬਣਾਈਏ:

### ਕਦਮ 1: ਮੁੱਢਲਾ stdio ਸਰਵਰ ਬਣਾਓ

```python
import logging

from mcp.server import MCPServer

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Create the server
server = MCPServer("example-stdio-server")

@server.tool()
def get_greeting(name: str) -> str:
    """Generate a personalized greeting"""
    return f"Hello, {name}! Welcome to MCP stdio server."

if __name__ == "__main__":
    # Run the server over the stdio transport
    server.run(transport="stdio")
```

### ਕਦਮ 2: ਹੋਰ ਟੂਲ ਸ਼ਾਮਲ ਕਰੋ

ਇਹ ਫੰਕਸ਼ਨ ਇਸ ਵਿੱਚ `server.py` ਇਸ ਤੋਂ ਪਹਿਲਾਂ ਸ਼ਾਮਲ ਕਰੋ `if __name__ == "__main__"`
ਬਲਾਕ। ਨਹੀਂ ਤਾਂ ਸਰਵਰ ਉਨ੍ਹਾਂ ਦੇ ਰਜਿਸਟਰ ਹੋਣ ਤੋਂ ਪਹਿਲਾਂ ਸ਼ੁਰੂ ਹੋ ਜਾਂਦਾ ਹੈ।

```python
@server.tool()
def calculate_sum(a: int, b: int) -> int:
    """Calculate the sum of two numbers"""
    return a + b

@server.tool()
def calculate_product(a: int, b: int) -> int:
    """Calculate the product of two numbers"""
    return a * b

@server.tool()
def get_server_info() -> dict:
    """Get information about this MCP server"""
    return {
        "server_name": "example-stdio-server",
        "version": "1.0.0",
        "transport": "stdio",
        "capabilities": ["tools"]
    }
```

### ਕਦਮ 3: ਸਰਵਰ ਚਲਾਉਣਾ

ਕੋਡ ਨੂੰ ਇਸ ਤਰ੍ਹਾਂ ਸੇਵ ਕਰੋ `server.py` ਅਤੇ ਇਸਨੂੰ ਕਮਾਂਡ ਲਾਈਨ ਤੋਂ ਚਲਾਓ:

```bash
python server.py
```

ਸਰਵਰ ਸ਼ੁਰੂ ਹੋਵੇਗਾ ਅਤੇ stdin ਤੋਂ ਇਨਪੁੱਟ ਦੀ ਉਡੀਕ ਕਰੇਗਾ। ਇਹ stdio ਟ੍ਰਾਂਸਪੋਰਟ ਰਾਹੀਂ JSON-RPC ਸੁਨੇਹਿਆਂ ਨਾਲ ਸੰਚਾਰ ਕਰਦਾ ਹੈ।

### ਕਦਮ 4: Inspector ਨਾਲ ਜਾਂਚ

ਤੁਸੀਂ MCP Inspector ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਆਪਣੇ ਸਰਵਰ ਦੀ ਜਾਂਚ ਕਰ ਸਕਦੇ ਹੋ:

1. Inspector ਸ਼ੁਰੂ ਕਰੋ: `npx @modelcontextprotocol/inspector@2.18.0 python server.py`
2. ਚੁਣੋ **ਆਧੁਨਿਕ** ਪ੍ਰੋਟੋਕੋਲ ਯੁੱਗ ਅਤੇ ਆਪਣੇ ਸਰਵਰ ਨਾਲ ਕਨੈਕਟ ਕਰੋ
3. ਤੁਹਾਡੇ ਬਣਾਏ ਟੂਲਾਂ ਦੀ ਜਾਂਚ ਕਰੋ

## ਆਪਣੇ stdio ਸਰਵਰ ਦੀ ਡੀਬੱਗਿੰਗ

### MCP Inspector ਦੀ ਵਰਤੋਂ ਕਰਨਾ

MCP Inspector, MCP ਸਰਵਰਾਂ ਦੀ ਡੀਬੱਗਿੰਗ ਅਤੇ ਜਾਂਚ ਲਈ ਇੱਕ ਲਾਭਦਾਇਕ ਟੂਲ ਹੈ। ਆਪਣੇ stdio ਸਰਵਰ ਨਾਲ ਇਸਨੂੰ ਵਰਤਣ ਦਾ ਤਰੀਕਾ ਇਹ ਹੈ:

1. **Inspector ਚਲਾਓ**:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0 python server.py
   ```

2. **ਆਧੁਨਿਕ ਪ੍ਰੋਟੋਕੋਲ ਮੋਡ ਚੁਣੋ ਅਤੇ ਕਨੈਕਟ ਕਰੋ**, ਫਿਰ ਆਪਣੇ ਸਰਵਰ ਦੀ ਜਾਂਚ ਕਰੋ:
   - ਸਰਵਰ ਦੀਆਂ ਸਮਰੱਥਾਵਾਂ ਵੇਖੋ
   - ਵੱਖ-ਵੱਖ ਪੈਰਾਮੀਟਰਾਂ ਨਾਲ ਟੂਲਾਂ ਦੀ ਜਾਂਚ ਕਰੋ
   - JSON-RPC ਸੁਨੇਹਿਆਂ ਦੀ ਨਿਗਰਾਨੀ ਕਰੋ
   - ਕਨੈਕਸ਼ਨ ਦੀਆਂ ਸਮੱਸਿਆਵਾਂ ਡੀਬੱਗ ਕਰੋ

ਜੇ ਤੁਹਾਡੀ npm ਰਜਿਸਟਰੀ ਵਿੱਚ Inspector 2.18.0 ਉਪਲਬਧ ਨਹੀਂ ਹੈ, ਤਾਂ ਵੇਖੋ
[CLI ਸਰੋਤ-ਬਿਲਡ ਵਿਕਲਪ](../13-mcp-inspector/README.md#installation).

### VS Code ਦੀ ਵਰਤੋਂ ਕਰਨਾ

Inspector ਆਪਣੀ ਸਰਵਰ ਪ੍ਰਕਿਰਿਆ ਸ਼ੁਰੂ ਕਰਦਾ ਹੈ। VS Code ਦੀ ਵੱਖਰੀ ਡੀਬੱਗ ਲਾਂਚ
ਇੱਕ ਹੋਰ ਪ੍ਰਕਿਰਿਆ ਸ਼ੁਰੂ ਕਰਦੀ ਹੈ, ਇਸ ਲਈ ਉਸਦੇ ਬ੍ਰੇਕਪੌਇੰਟ Inspector ਦੇ
ਸਰਵਰ ਨੂੰ ਨਹੀਂ ਦੇਖ ਸਕਣਗੇ। stderr ਲੌਗ ਵਰਤੋ ਜਾਂ ਕਲਾਇੰਟ ਵੱਲੋਂ ਸ਼ੁਰੂ ਕੀਤੀ
ਪ੍ਰਕਿਰਿਆ ਨਾਲ ਡੀਬੱਗਰ ਜੋੜੋ।

### ਡੀਬੱਗਿੰਗ ਲਈ ਆਮ ਸੁਝਾਅ

- ਵਰਤੋ `stderr` ਲੌਗਿੰਗ ਲਈ - ਕਦੇ ਵੀ `stdout` 'ਤੇ ਨਾ ਲਿਖੋ, ਕਿਉਂਕਿ ਇਹ MCP ਸੁਨੇਹਿਆਂ ਲਈ ਰਾਖਵਾਂ ਹੈ
- ਯਕੀਨੀ ਬਣਾਓ ਕਿ ਸਾਰੇ JSON-RPC ਸੁਨੇਹੇ ਨਵੀਂ ਲਾਈਨ ਨਾਲ ਵੱਖ ਕੀਤੇ ਹੋਣ
- ਗੁੰਝਲਦਾਰ ਕਾਰਜਸ਼ੀਲਤਾ ਜੋੜਨ ਤੋਂ ਪਹਿਲਾਂ ਸਧਾਰਨ ਟੂਲਾਂ ਨਾਲ ਜਾਂਚ ਕਰੋ
- ਸੁਨੇਹਿਆਂ ਦੇ ਫਾਰਮੈਟ ਦੀ ਪੁਸ਼ਟੀ ਕਰਨ ਲਈ Inspector ਵਰਤੋ

<!-- markdownlint-disable-next-line MD033 -->
<a id="consuming-your-stdio-server-in-vs-code"></a>

## ਆਪਣੇ stdio ਸਰਵਰ ਨੂੰ Claude Desktop ਨਾਲ ਜੋੜੋ

ਜਦੋਂ ਤੁਸੀਂ ਆਪਣਾ MCP stdio ਸਰਵਰ ਬਣਾ ਲਓ, ਤਾਂ ਤੁਸੀਂ ਇਸਨੂੰ Claude Desktop ਨਾਲ
ਵੱਖਰੇ ਹੋਸਟ ਵਜੋਂ ਜੋੜ ਸਕਦੇ ਹੋ, ਜੇ ਇਸਦਾ MCP ਕਲਾਇੰਟ ਸਰਵਰ ਦੇ ਪ੍ਰੋਟੋਕੋਲ ਸੰਸਕਰਣ ਦਾ ਸਮਰਥਨ ਕਰਦਾ ਹੋਵੇ।
Copilot ਵਾਲੇ VS Code ਲਈ, ਇਹ ਪਾਠ ਵੇਖੋ
[VS Code ਪਾਠ](../04-vscode/README.md) ਇਸ ਦੀ ਬਜਾਏ।

### ਕੌਂਫਿਗਰੇਸ਼ਨ

1. **ਇੱਕ MCP ਸਰਵਰ ਐਂਟਰੀ ਸ਼ਾਮਲ ਕਰੋ** ਵਿੱਚ `%APPDATA%\Claude\claude_desktop_config.json`
   (Windows) ਜਾਂ `~/Library/Application Support/Claude/claude_desktop_config.json`
   (Mac). ਜੇ ਫ਼ਾਈਲ ਮੌਜੂਦ ਨਹੀਂ ਹੈ ਤਾਂ ਇਸਨੂੰ ਬਣਾਓ, ਅਤੇ ਮੌਜੂਦਾ ਐਂਟਰੀਆਂ ਨੂੰ ਜਿਉਂ ਦਾ ਤਿਉਂ ਰੱਖੋ।
   ਉਦਾਹਰਨ ਵਾਲੇ ਪਾਥ ਦੀ ਥਾਂ ਆਪਣੇ ਸਰਵਰ ਦਾ ਪੂਰਾ ਪਾਥ ਦਿਓ:

   ```json
   {
     "mcpServers": {
       "example-stdio-server": {
         "command": "python",
         "args": ["path/to/your/server.py"]
       }
     }
   }
   ```

   ਸੈੱਟ ਕਰੋ `command` ਉਸ ਵਾਤਾਵਰਣ ਦੇ Python ਐਗਜ਼ਿਕਿਊਟੇਬਲ ਵੱਲ, ਜਿੱਥੇ ਤੁਸੀਂ
   ਸਰਵਰ ਦੀਆਂ ਨਿਰਭਰਤਾਵਾਂ ਇੰਸਟਾਲ ਕੀਤੀਆਂ ਹਨ। Windows ਪਾਥਾਂ ਵਿੱਚ ਬੈਕਸਲੈਸ਼ਾਂ ਨੂੰ
   ਵਜੋਂ `\\` JSON ਵਿੱਚ ਐਸਕੇਪ ਕਰੋ।

2. **Claude ਮੁੜ ਚਾਲੂ ਕਰੋ**: ਨਵੀਂ ਸਰਵਰ ਕੌਂਫਿਗਰੇਸ਼ਨ ਲੋਡ ਕਰਨ ਲਈ Claude ਨੂੰ ਬੰਦ ਕਰਕੇ ਮੁੜ ਖੋਲ੍ਹੋ।

3. **ਕਨੈਕਸ਼ਨ ਦੀ ਜਾਂਚ ਕਰੋ**: Claude ਨਾਲ ਗੱਲਬਾਤ ਸ਼ੁਰੂ ਕਰੋ ਅਤੇ ਆਪਣੇ ਸਰਵਰ ਦੇ ਟੂਲ ਵਰਤ ਕੇ ਵੇਖੋ:
   - "ਕੀ ਤੁਸੀਂ greeting ਟੂਲ ਨਾਲ ਮੇਰਾ ਸਵਾਗਤ ਕਰ ਸਕਦੇ ਹੋ?"
   - "15 ਅਤੇ 27 ਦਾ ਜੋੜ ਕੱਢੋ"
   - "ਸਰਵਰ ਦੀ ਜਾਣਕਾਰੀ ਕੀ ਹੈ?"

### TypeScript stdio ਸਰਵਰ ਦੀ ਉਦਾਹਰਨ

ਰਿਪੋਜ਼ਟਰੀ ਵਿੱਚ ਸ਼ਾਮਲ [TypeScript ਹੱਲ](solution/typescript/README.md) ਇਹ ਚਾਰ ਟੂਲ ਲਾਗੂ ਕਰਦਾ ਹੈ। ਇਸਦਾ ਪੂਰਾ ਐਂਟਰੀ ਪੁਆਇੰਟ ਇਹ ਹੈ:

```typescript
#!/usr/bin/env node
import { McpServer } from "@modelcontextprotocol/server";
import { serveStdio } from "@modelcontextprotocol/server/stdio";
import { z } from "zod";

function createServer(): McpServer {
  const server = new McpServer({ name: "example-stdio-server", version: "1.0.0" });
  const numbers = z.object({
    a: z.number().describe("First number"),
    b: z.number().describe("Second number"),
  });
  server.registerTool("add", { description: "Add two numbers", inputSchema: numbers },
    async ({ a, b }) => ({ content: [{ type: "text", text: `${a} + ${b} = ${a + b}` }] }));
  server.registerTool("multiply", { description: "Multiply two numbers", inputSchema: numbers },
    async ({ a, b }) => ({ content: [{ type: "text", text: `${a} * ${b} = ${a * b}` }] }));
  server.registerTool("get_greeting", {
    description: "Generate a personalized greeting",
    inputSchema: z.object({ name: z.string() }),
  }, async ({ name }) => ({
    content: [{ type: "text", text: `Hello, ${name}! Welcome to the MCP stdio server.` }],
  }));
  server.registerTool("get_server_info", { description: "Get information about this server" }, async () => ({
    content: [{ type: "text", text: JSON.stringify({
      server_name: "example-stdio-server",
      version: "1.0.0",
      transport: "stdio",
      protocol: "2026-07-28",
    }) }],
  }));
  return server;
}

serveStdio(createServer, { legacy: "reject", onerror: console.error });
console.error("MCP server serving modern stdio (2026-07-28)");
```

### .NET stdio ਸਰਵਰ ਦੀ ਉਦਾਹਰਨ

```csharp
using Microsoft.Extensions.DependencyInjection;
using Microsoft.Extensions.Hosting;
using Microsoft.Extensions.Logging;
using ModelContextProtocol.Server;
using System.ComponentModel;

var builder = Host.CreateApplicationBuilder(args);

builder.Logging.AddConsole(options => options.LogToStandardErrorThreshold = LogLevel.Trace);

builder.Services
    .AddMcpServer()
    .WithStdioServerTransport()
    .WithTools<Tools>();

var app = builder.Build();
await app.RunAsync();

[McpServerToolType]
public class Tools
{
    [McpServerTool, Description("Get a personalized greeting")]
    public string GetGreeting(string name)
    {
        return $"Hello, {name}! Welcome to MCP stdio server.";
    }

    [McpServerTool, Description("Calculate the sum of two numbers")]
    public int CalculateSum(int a, int b)
    {
        return a + b;
    }
}
```

## ਸਾਰ

ਇਸ ਅੱਪਡੇਟ ਕੀਤੇ ਪਾਠ ਵਿੱਚ, ਤੁਸੀਂ ਇਹ ਸਿੱਖਿਆ:

- ਮੌਜੂਦਾ **stdio ਟ੍ਰਾਂਸਪੋਰਟ**
- ਅਪ੍ਰਚਲਿਤ HTTP+SSE ਟ੍ਰਾਂਸਪੋਰਟ ਨੂੰ stdio ਅਤੇ Streamable HTTP ਤੋਂ ਵੱਖ ਪਛਾਣਨਾ
- MCP ਕਲਾਇੰਟਾਂ ਵੱਲੋਂ ਕਾਲ ਕੀਤੇ ਜਾ ਸਕਣ ਵਾਲੇ ਟੂਲ ਬਣਾਉਣਾ
- MCP Inspector ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਆਪਣੇ ਸਰਵਰ ਦੀ ਡੀਬੱਗਿੰਗ ਕਰਨਾ
- ਆਪਣੇ stdio ਸਰਵਰ ਨੂੰ VS Code ਅਤੇ Claude ਨਾਲ ਜੋੜਨਾ

stdio ਸਥਾਨਕ ਚਾਈਲਡ ਪ੍ਰਕਿਰਿਆ ਲਈ HTTP ਲਿਸਨਰ ਖੋਲ੍ਹਣ ਤੋਂ ਬਚਾਉਂਦਾ ਹੈ। ਇਹ
ਅਧਿਕਾਰ-ਨਿਯੰਤਰਣ, ਸੁਰੱਖਿਅਤ ਟੂਲ ਡਿਜ਼ਾਈਨ ਜਾਂ ਰਿਮੋਟ ਡਿਪਲੌਇਮੈਂਟਾਂ ਲਈ ਆਧੁਨਿਕ HTTP ਟ੍ਰਾਂਸਪੋਰਟ ਦੀ
ਥਾਂ ਨਹੀਂ ਲੈਂਦਾ।


## ਅਭਿਆਸ: ਆਪਣੇ stdio ਸਰਵਰ ਦੀ ਜਾਂਚ

ਹੁਣ ਜਦੋਂ ਤੁਸੀਂ ਆਪਣਾ stdio ਸਰਵਰ ਬਣਾ ਲਿਆ ਹੈ, ਆਓ ਜਾਂਚੀਏ ਕਿ ਇਹ ਠੀਕ ਤਰ੍ਹਾਂ ਕੰਮ ਕਰਦਾ ਹੈ।

### ਪੂਰਵ-ਲੋੜਾਂ

1. Inspector 2.18.0 ਲਈ Node.js ਅਤੇ npm ਉਪਲਬਧ ਹੋਣ।
2. ਆਪਣੇ ਸਰਵਰ ਕੋਡ ਨੂੰ ਇਸ ਤਰ੍ਹਾਂ ਸੇਵ ਕਰੋ `server.py`.

### Inspector ਨਾਲ ਜਾਂਚ

1. **ਆਪਣੇ ਸਰਵਰ ਨਾਲ Inspector ਸ਼ੁਰੂ ਕਰੋ**:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0 python server.py
   ```

2. **ਵੈੱਬ ਇੰਟਰਫੇਸ ਖੋਲ੍ਹੋ**, ਆਧੁਨਿਕ ਪ੍ਰੋਟੋਕੋਲ ਮੋਡ ਚੁਣੋ ਅਤੇ ਕਨੈਕਟ ਕਰੋ।

3. **ਟੂਲਾਂ ਦੀ ਜਾਂਚ ਕਰੋ**: 
   - ਇਹ ਅਜ਼ਮਾਓ `get_greeting` ਵੱਖ-ਵੱਖ ਨਾਵਾਂ ਵਾਲਾ ਟੂਲ
   - ਇਸ ਦੀ ਜਾਂਚ ਕਰੋ `calculate_sum` ਵੱਖ-ਵੱਖ ਅੰਕਾਂ ਵਾਲਾ ਟੂਲ
   - ਕਾਲ ਕਰੋ `get_server_info` ਸਰਵਰ ਦਾ ਮੈਟਾਡਾਟਾ ਵੇਖਣ ਲਈ ਟੂਲ

4. **ਸੰਚਾਰ ਦੀ ਨਿਗਰਾਨੀ ਕਰੋ**: Inspector ਕਲਾਇੰਟ ਅਤੇ ਸਰਵਰ ਵਿਚਕਾਰ ਅਦਾਨ-ਪ੍ਰਦਾਨ ਹੋਣ ਵਾਲੇ JSON-RPC ਸੁਨੇਹੇ ਦਿਖਾਉਂਦਾ ਹੈ।

### ਤੁਹਾਨੂੰ ਕੀ ਦਿਖਣਾ ਚਾਹੀਦਾ ਹੈ

ਜਦੋਂ ਤੁਹਾਡਾ ਸਰਵਰ ਠੀਕ ਤਰ੍ਹਾਂ ਸ਼ੁਰੂ ਹੁੰਦਾ ਹੈ, ਤਾਂ ਤੁਹਾਨੂੰ ਇਹ ਦਿਖਣਾ ਚਾਹੀਦਾ ਹੈ:
- Inspector ਵਿੱਚ ਸਰਵਰ ਦੀਆਂ ਸਮਰੱਥਾਵਾਂ ਦੀ ਸੂਚੀ
- ਜਾਂਚ ਲਈ ਉਪਲਬਧ ਟੂਲ
- ਸਫਲ JSON-RPC ਸੁਨੇਹਾ ਅਦਾਨ-ਪ੍ਰਦਾਨ
- ਇੰਟਰਫੇਸ ਵਿੱਚ ਦਿਖਾਏ ਟੂਲ ਜਵਾਬ

### ਆਮ ਸਮੱਸਿਆਵਾਂ ਅਤੇ ਹੱਲ

**ਸਰਵਰ ਸ਼ੁਰੂ ਨਹੀਂ ਹੁੰਦਾ:**
- ਜਾਂਚੋ ਕਿ ਸਾਰੀਆਂ ਨਿਰਭਰਤਾਵਾਂ ਇੰਸਟਾਲ ਹਨ: `pip install "mcp[cli]>=2.3.0,<3"`
- Python ਸਿੰਟੈਕਸ ਅਤੇ ਇੰਡੈਂਟੇਸ਼ਨ ਦੀ ਪੁਸ਼ਟੀ ਕਰੋ
- ਕਨਸੋਲ ਵਿੱਚ ਗਲਤੀ ਸੁਨੇਹੇ ਵੇਖੋ

**ਟੂਲ ਦਿਖਾਈ ਨਹੀਂ ਦੇ ਰਹੇ:**
- ਯਕੀਨੀ ਬਣਾਓ ਕਿ `@server.tool()` ਡੈਕੋਰੇਟਰ ਮੌਜੂਦ ਹਨ
- ਜਾਂਚੋ ਕਿ ਟੂਲ ਫੰਕਸ਼ਨ ਇਸ ਤੋਂ ਪਹਿਲਾਂ ਪਰਿਭਾਸ਼ਿਤ ਹਨ `main()`
- ਪੁਸ਼ਟੀ ਕਰੋ ਕਿ ਸਰਵਰ ਠੀਕ ਤਰ੍ਹਾਂ ਕੌਂਫਿਗਰ ਕੀਤਾ ਗਿਆ ਹੈ

**ਕਨੈਕਸ਼ਨ ਸਮੱਸਿਆਵਾਂ:**
- ਯਕੀਨੀ ਬਣਾਓ ਕਿ ਸਰਵਰ stdio ਟ੍ਰਾਂਸਪੋਰਟ ਠੀਕ ਤਰ੍ਹਾਂ ਵਰਤ ਰਿਹਾ ਹੈ
- ਜਾਂਚੋ ਕਿ ਕੋਈ ਹੋਰ ਪ੍ਰਕਿਰਿਆ ਦਖ਼ਲ ਨਹੀਂ ਦੇ ਰਹੀ
- Inspector ਕਮਾਂਡ ਦੇ ਸਿੰਟੈਕਸ ਦੀ ਪੁਸ਼ਟੀ ਕਰੋ

## ਅਸਾਈਨਮੈਂਟ

ਆਪਣੇ ਸਰਵਰ ਵਿੱਚ ਇੱਕ ਸਥਾਨਕ ਟੂਲ ਸ਼ਾਮਲ ਕਰੋ ਅਤੇ ਕਈ ਇਨਪੁੱਟਾਂ ਨਾਲ ਇਸਦੀ ਜਾਂਚ ਕਰੋ। ਜੇ ਤੁਸੀਂ
ਕਿਸੇ ਬਾਹਰੀ API ਨੂੰ ਕਾਲ ਕਰਨਾ ਚੁਣਦੇ ਹੋ, ਤਾਂ ਸੰਵੇਦਨਸ਼ੀਲ ਡਾਟਾ ਭੇਜਣ ਤੋਂ ਬਚੋ ਅਤੇ ਉਸਦੇ
ਜਵਾਬ ਨੂੰ ਅਭਰੋਸੇਯੋਗ ਮੰਨੋ।
## ਹੱਲ

[ਹੱਲ](./solution/README.md) ਇੱਥੇ ਚੱਲਦੇ ਕੋਡ ਵਾਲਾ ਇੱਕ ਸੰਭਾਵੀ ਹੱਲ ਦਿੱਤਾ ਗਿਆ ਹੈ।

## ਮੁੱਖ ਸਿੱਖਿਆਵਾਂ

ਇਸ ਅਧਿਆਇ ਦੀਆਂ ਮੁੱਖ ਸਿੱਖਿਆਵਾਂ ਇਹ ਹਨ:

- ਸਥਾਨਕ MCP ਸਰਵਰਾਂ ਲਈ stdio ਟ੍ਰਾਂਸਪੋਰਟ ਸਿਫ਼ਾਰਸ਼ ਕੀਤਾ ਤਰੀਕਾ ਹੈ।
- stdio ਟ੍ਰਾਂਸਪੋਰਟ ਮਿਆਰੀ ਇਨਪੁੱਟ ਅਤੇ ਆਉਟਪੁੱਟ ਸਟ੍ਰੀਮਾਂ ਦੀ ਵਰਤੋਂ ਕਰਕੇ MCP ਸਰਵਰਾਂ ਅਤੇ ਕਲਾਇੰਟਾਂ ਵਿਚਕਾਰ ਨਿਰਵਿਘਨ ਸੰਚਾਰ ਯਕੀਨੀ ਬਣਾਉਂਦਾ ਹੈ।
- ਤੁਸੀਂ stdio ਸਰਵਰਾਂ ਨੂੰ ਸਿੱਧੇ ਵਰਤਣ ਲਈ Inspector ਅਤੇ Visual Studio Code ਦੋਵੇਂ ਵਰਤ ਸਕਦੇ ਹੋ, ਜਿਸ ਨਾਲ ਡੀਬੱਗਿੰਗ ਅਤੇ ਏਕੀਕਰਨ ਆਸਾਨ ਹੁੰਦਾ ਹੈ।

## ਆਪਣੀ ਸਮਝ ਦੀ ਜਾਂਚ ਕਰੋ

stdio ਸਰਵਰ ਨੂੰ ਜਾਂਚ-ਸਬੰਧੀ ਲੌਗ ਕਿੱਥੇ ਲਿਖਣੇ ਚਾਹੀਦੇ ਹਨ? stderr ਵਰਤੋ; stdout ਵਿੱਚ
ਕਲਾਇੰਟ ਲਈ MCP ਸੁਨੇਹੇ ਹੁੰਦੇ ਹਨ।

## ਨਮੂਨੇ 

- [Java ਕੈਲਕੁਲੇਟਰ](../samples/java/calculator/README.md)
- [.NET ਕੈਲਕੁਲੇਟਰ](../../../../03-GettingStarted/samples/csharp)
- [JavaScript ਕੈਲਕੁਲੇਟਰ](../samples/javascript/README.md)
- [TypeScript ਕੈਲਕੁਲੇਟਰ](../samples/typescript/README.md)
- [Python ਕੈਲਕੁਲੇਟਰ](../../../../03-GettingStarted/samples/python) 

## ਅੱਗੇ ਕੀ

ਹੁਣ ਜਦੋਂ ਤੁਸੀਂ stdio ਟ੍ਰਾਂਸਪੋਰਟ ਨਾਲ MCP ਸਰਵਰ ਬਣਾਉਣਾ ਸਿੱਖ ਲਿਆ ਹੈ, ਤਾਂ ਤੁਸੀਂ ਹੋਰ ਉੱਨਤ ਵਿਸ਼ਿਆਂ ਦੀ ਪੜਚੋਲ ਕਰ ਸਕਦੇ ਹੋ:

- **ਅਗਲਾ**: [MCP ਨਾਲ HTTP ਸਟ੍ਰੀਮਿੰਗ (Streamable HTTP)](../06-http-streaming/README.md) - ਰਿਮੋਟ ਸਰਵਰਾਂ ਲਈ ਸਮਰਥਿਤ ਹੋਰ ਟ੍ਰਾਂਸਪੋਰਟ ਤਰੀਕੇ ਬਾਰੇ ਜਾਣੋ
- **ਉੱਨਤ**: [MCP ਸੁਰੱਖਿਆ ਦੇ ਸਰਵੋਤਮ ਅਮਲ](../../02-Security/README.md) - ਆਪਣੇ MCP ਸਰਵਰਾਂ ਵਿੱਚ ਸੁਰੱਖਿਆ ਲਾਗੂ ਕਰੋ
- **ਉਤਪਾਦਨ**: [ਡਿਪਲੌਇਮੈਂਟ ਰਣਨੀਤੀਆਂ](../09-deployment/README.md) - ਆਪਣੇ ਸਰਵਰਾਂ ਨੂੰ ਉਤਪਾਦਨ ਵਰਤੋਂ ਲਈ ਡਿਪਲੌਇ ਕਰੋ

## ਵਾਧੂ ਸਰੋਤ

- [SSE](https://developer.mozilla.org/en-US/docs/Web/API/Server-sent_events)
- [MCP ਨਿਰਧਾਰਨ 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/) - ਮੌਜੂਦਾ ਨਿਰਧਾਰਨ
- [MCP SDK ਦਸਤਾਵੇਜ਼](https://github.com/modelcontextprotocol) - ਸਾਰੀਆਂ ਭਾਸ਼ਾਵਾਂ ਲਈ SDK ਹਵਾਲੇ
- [ਕਮਿਊਨਿਟੀ ਉਦਾਹਰਨਾਂ](../../06-CommunityContributions/README.md) - ਕਮਿਊਨਿਟੀ ਵੱਲੋਂ ਹੋਰ ਸਰਵਰ ਉਦਾਹਰਨਾਂ

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->