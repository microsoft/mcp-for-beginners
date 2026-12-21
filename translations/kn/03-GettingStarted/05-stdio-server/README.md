# stdio ಸಾರಿಗೆಯೊಂದಿಗೆ MCP ಸರ್ವರ್

ಈ ಪಾಠವು ಗುರಿಯಾಗಿರಿಸುವುದು [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**ಮಟ್ಟ:** ಆರಂಭಿಕ. **ಅಂದಾಜು ಸಮಯ:** ಸೆಟಪ್ ಹೊರತುಪಡಿಸಿ 45–90 ನಿಮಿಷಗಳು.
**ಪೂರ್ವಾಪೇಕ್ಷೆ:** [ನಿಮ್ಮ ಮೊದಲ ಸರ್ವರ್](../01-first-server/README.md).

**ಪ್ರಯಾಣ:** [ಹಿಂದಿನದು: VS Code](../04-vscode/README.md) |
[ಮುಂದಿನದು: Streamable HTTP](../06-http-streaming/README.md).

ಸ್ಥಳೀಯ ಸರ್ವರ್ ಪ್ರಕ್ರಿಯೆಯನ್ನು ಕ್ಲೈಂಟ್ ಪ್ರಾರಂಭಿಸುವಾಗ **stdio** ಅನ್ನು ಬಳಸಿ. ಪ್ರತ್ಯೇಕವಾಗಿ ಹೋಸ್ಟ್ ಮಾಡಲಾದ ಸರ್ವರ್‌ಗಾಗಿ ದೃಢೀಕರಣದೊಂದಿಗೆ
**Streamable HTTP** ಅನ್ನು ಬಳಸಿ
ಮತ್ತು HTTP ಭದ್ರತಾ ನಿಯಂತ್ರಣಗಳನ್ನು ಅಳವಡಿಸಿ. ಎರಡರಲ್ಲಿ ಯಾವುದೂ ಎಲ್ಲ ಸಂದರ್ಭಗಳಲ್ಲೂ ಹೆಚ್ಚು ಸುರಕ್ಷಿತವೂ
ಅಥವಾ ವೇಗವಾದದ್ದೂ ಅಲ್ಲ; ನಿಮ್ಮ ನಿಯೋಜನೆಯ ಗಡಿಗೆ ಅನುಗುಣವಾಗಿ ಆಯ್ಕೆಮಾಡಿ.

stdio ಸಾರಿಗೆಯು MCP ಸಂದೇಶಗಳನ್ನು ಚೈಲ್ಡ್ ಪ್ರಕ್ರಿಯೆಯ ಪ್ರಮಾಣಿತ ಇನ್‌ಪುಟ್ ಮತ್ತು
ಔಟ್‌ಪುಟ್ ಮೂಲಕ ಸಾಗಿಸುತ್ತದೆ. ಪರಂಪರೆಯ HTTP+SSE ಸಾರಿಗೆಯನ್ನು ಬಳಕೆಯಿಂದ ತೆಗೆದುಹಾಕಲಾಗಿದೆ; ಇದರಿಂದ
ಪ್ರಸ್ತುತ Streamable HTTPಯಲ್ಲಿನ SSE ಪ್ರತಿಕ್ರಿಯೆಗಳು ಬಳಕೆಯಿಂದ ತೆಗೆದುಹಾಕಲ್ಪಟ್ಟಿವೆ ಎಂದರ್ಥವಲ್ಲ.

## ಅವಲೋಕನ

ಈ ಪಾಠದಲ್ಲಿ stdio ಸಾರಿಗೆಯನ್ನು ಬಳಸಿಕೊಂಡು MCP ಸರ್ವರ್‌ಗಳನ್ನು ನಿರ್ಮಿಸುವುದು ಮತ್ತು ಬಳಸುವುದನ್ನು ಕಲಿಯುತ್ತೀರಿ.

## ಕಲಿಕೆಯ ಉದ್ದೇಶಗಳು

ಈ ಪಾಠದ ಅಂತ್ಯಕ್ಕೆ, ನೀವು ಇವುಗಳನ್ನು ಮಾಡಲು ಸಾಧ್ಯವಾಗುತ್ತದೆ:

- stdio ಸಾರಿಗೆಯನ್ನು ಬಳಸಿಕೊಂಡು MCP ಸರ್ವರ್ ನಿರ್ಮಿಸುವುದು.
- Inspector ಬಳಸಿ MCP ಸರ್ವರ್ ಡೀಬಗ್ ಮಾಡುವುದು.
- Visual Studio Code ಬಳಸಿ MCP ಸರ್ವರ್ ಬಳಸುವುದು.
- ಕ್ಲೈಂಟ್ ನಿರ್ವಹಿಸುವ ಸ್ಥಳೀಯ ಪ್ರಕ್ರಿಯೆಗೆ stdio ಆಯ್ಕೆಮಾಡಿ; ಹೋಸ್ಟ್ ಮಾಡಲಾದ ಸರ್ವರ್‌ಗೆ HTTP ಬಳಸಿ.


## stdio ಸಾರಿಗೆ - ಇದು ಹೇಗೆ ಕಾರ್ಯನಿರ್ವಹಿಸುತ್ತದೆ

stdio ಸಾರಿಗೆಯು MCP Specificationನಲ್ಲಿನ ಎರಡು ಪ್ರಮಾಣಿತ ಸಾರಿಗೆಗಳಲ್ಲಿ ಒಂದಾಗಿದೆ
`2026-07-28`. ಇದು ಹೀಗೆ ಕಾರ್ಯನಿರ್ವಹಿಸುತ್ತದೆ:

- **ಸರಳ ಸಂವಹನ**: ಸರ್ವರ್ ಪ್ರಮಾಣಿತ ಇನ್‌ಪುಟ್‌ನಿಂದ JSON-RPC ಸಂದೇಶಗಳನ್ನು ಓದುತ್ತದೆ (`stdin`) ಮತ್ತು ಪ್ರಮಾಣಿತ ಔಟ್‌ಪುಟ್‌ಗೆ ಸಂದೇಶಗಳನ್ನು ಕಳುಹಿಸುತ್ತದೆ (`stdout`).
- **ಪ್ರಕ್ರಿಯೆ ಆಧಾರಿತ**: ಕ್ಲೈಂಟ್ MCP ಸರ್ವರ್ ಅನ್ನು ಉಪಪ್ರಕ್ರಿಯೆಯಾಗಿ ಪ್ರಾರಂಭಿಸುತ್ತದೆ.
- **ಸಂದೇಶದ ಸ್ವರೂಪ**: ಸಂದೇಶಗಳು ಹೊಸ ಸಾಲುಗಳಿಂದ ಬೇರ್ಪಡಿಸಲಾದ ಪ್ರತ್ಯೇಕ JSON-RPC ವಿನಂತಿಗಳು, ಅಧಿಸೂಚನೆಗಳು ಅಥವಾ ಪ್ರತಿಕ್ರಿಯೆಗಳಾಗಿರುತ್ತವೆ.
- **ಲಾಗಿಂಗ್**: ಸರ್ವರ್ UTF-8 ಪಠ್ಯವನ್ನು ಪ್ರಮಾಣಿತ ದೋಷ ಔಟ್‌ಪುಟ್‌ಗೆ ಬರೆಯಬಹುದು (`stderr`) ಲಾಗಿಂಗ್ ಉದ್ದೇಶಗಳಿಗಾಗಿ.

### ಪ್ರಮುಖ ಅವಶ್ಯಕತೆಗಳು:
- ಸಂದೇಶಗಳನ್ನು ಹೊಸ ಸಾಲುಗಳಿಂದ ಬೇರ್ಪಡಿಸಬೇಕು ಮತ್ತು ಅವುಗಳೊಳಗೆ ಹೊಸ ಸಾಲುಗಳು ಇರಬಾರದು
- ಸರ್ವರ್ ಇದಕ್ಕೆ ಯಾವುದೇ ವಿಷಯವನ್ನು ಬರೆಯಬಾರದು `stdout` ಅದು ಮಾನ್ಯ MCP ಸಂದೇಶವಾಗಿರದಿದ್ದರೆ
- ಕ್ಲೈಂಟ್ ಸರ್ವರ್‌ನ ಇದಕ್ಕೆ ಏನನ್ನೂ ಬರೆಯಬಾರದು `stdin` ಅದು ಮಾನ್ಯ MCP ಸಂದೇಶವಾಗಿರದಿದ್ದರೆ

### TypeScript

ಈ [TypeScript ಉದಾಹರಣೆ](#typescript-stdio-server-example) ಆಧುನಿಕ
ಸೇವೆಯ ಪ್ರವೇಶಬಿಂದುವನ್ನು ಬಳಸುತ್ತದೆ; ಹಳೆಯ ಹ್ಯಾಂಡ್‌ಶೇಕ್ ಸಂಪರ್ಕವನ್ನಲ್ಲ.

### Python

ಈ [Python ಪ್ರಯೋಗಾಲಯ](#step-1-create-a-basic-stdio-server) ಒಂದು `MCPServer`
(ಎಂಬ ಹೆಸರಿನದನ್ನು ರಚಿಸುತ್ತದೆ `FastMCP` SDK 1.xನಲ್ಲಿ)ಡೆಕೋರೇಟರ್‌ಗಳೊಂದಿಗೆ ಟೂಲ್‌ಗಳನ್ನು ನೋಂದಾಯಿಸಿ, ನಂತರ
stdio ಸಾರಿಗೆಯನ್ನು ಪ್ರಾರಂಭಿಸುತ್ತದೆ `server.run(transport="stdio")`.

### .NET

ಈ ತುಣುಕು ಸಾರಿಗೆಯನ್ನು ಕಾನ್ಫಿಗರ್ ಮಾಡುತ್ತದೆ; ಕೆಳಗಿನ ಸಂಪೂರ್ಣ ಉದಾಹರಣೆಯು
ವರ್ಗವನ್ನೂ `Tools` ವ್ಯಾಖ್ಯಾನಿಸುತ್ತದೆ.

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

ಹಳೆಯ HTTP+SSE ಸಾರಿಗೆಯನ್ನು ಬಳಸುವ ಸರ್ವರ್‌ಗಳಿಗಿಂತ ಭಿನ್ನವಾಗಿ, stdio ಸರ್ವರ್‌ಗಳು:

- ವೆಬ್ ಸರ್ವರ್ ಸೆಟಪ್ ಅಥವಾ HTTP ಎಂಡ್‌ಪಾಯಿಂಟ್‌ಗಳ ಅಗತ್ಯವಿಲ್ಲ
- ಕ್ಲೈಂಟ್ ಉಪಪ್ರಕ್ರಿಯೆಗಳಾಗಿ ಪ್ರಾರಂಭಿಸುತ್ತದೆ
- stdin ಮತ್ತು/stdout ಸ್ಟ್ರೀಮ್‌ಗಳ ಮೂಲಕ ಸಂವಹನ ನಡೆಸುತ್ತವೆ
- ಅಳವಡಿಸಲು ಮತ್ತು ಡೀಬಗ್ ಮಾಡಲು ಸರಳವಾಗಿವೆ

## ಅಭ್ಯಾಸ: stdio ಸರ್ವರ್ ರಚಿಸುವುದು

ನಮ್ಮ ಸರ್ವರ್ ರಚಿಸಲು, ಎರಡು ವಿಷಯಗಳನ್ನು ಗಮನದಲ್ಲಿಡಬೇಕು:

- ಕ್ಲೈಂಟ್ ಸರ್ವರ್ ಅನ್ನು ಉಪಪ್ರಕ್ರಿಯೆಯಾಗಿ ಪ್ರಾರಂಭಿಸಿ, ಅದರೊಂದಿಗೆ stdin ಮತ್ತು/stdout ಮೂಲಕ ಸಂವಹನ ನಡೆಸುತ್ತದೆ; ಆದ್ದರಿಂದ ವೆಬ್ ಸರ್ವರ್ ಅಥವಾ HTTP ಎಂಡ್‌ಪಾಯಿಂಟ್‌ಗಳ ಅಗತ್ಯವಿಲ್ಲ.
- stdout ಅನ್ನು JSON-RPC ಸಂದೇಶಗಳಿಗೆ ಮೀಸಲಿಡಲಾಗಿದೆ; ಆದ್ದರಿಂದ ಎಲ್ಲಾ ಲಾಗಿಂಗ್ stderrಗೆ ಹೋಗಬೇಕು.

## ಪ್ರಯೋಗಾಲಯ: ಸರಳ MCP stdio ಸರ್ವರ್ ರಚಿಸುವುದು

ಈ ಪ್ರಯೋಗಾಲಯದಲ್ಲಿ, MCP ಕ್ಲೈಂಟ್ ಕರೆ ಮಾಡಬಹುದಾದ ಟೂಲ್‌ಗಳನ್ನು ಹೊಂದಿರುವ ಸ್ಥಳೀಯ stdio ಸರ್ವರ್ ರಚಿಸಿ.

### ಪೂರ್ವಾಪೇಕ್ಷೆಗಳು

- Python 3.10 ಅಥವಾ ನಂತರದ ಆವೃತ್ತಿ
- MCP Python SDK: `pip install "mcp[cli]>=2.3.0,<3"`
- ಅಸಿಂಕ್ ಪ್ರೋಗ್ರಾಮಿಂಗ್‌ನ ಮೂಲಭೂತ ತಿಳುವಳಿಕೆ

## ಬಳಕೆಯಿಂದ ತೆಗೆದುಹಾಕಲಾದ SSE ವಿಧಾನಕ್ಕಿಂತ ಇರುವ ಪ್ರಮುಖ ವ್ಯತ್ಯಾಸಗಳು

ಇಲ್ಲಿ, ಬಳಕೆಯಿಂದ ತೆಗೆದುಹಾಕಲಾದ ವಿಧಾನ ಎಂದರೆ ಹಳೆಯ HTTP+SSE ಸಾರಿಗೆ;
Streamable HTTP ಬಳಸುವ SSE ಪ್ರತಿಕ್ರಿಯೆ ಸ್ವರೂಪವಲ್ಲ.

**stdio ಸಾರಿಗೆ (ಪ್ರಸ್ತುತ ಪ್ರಮಾಣಿತ ವಿಧಾನ):**

- ಸರಳ ಉಪಪ್ರಕ್ರಿಯೆ ಮಾದರಿ - ಕ್ಲೈಂಟ್ ಸರ್ವರ್ ಅನ್ನು ಚೈಲ್ಡ್ ಪ್ರಕ್ರಿಯೆಯಾಗಿ ಪ್ರಾರಂಭಿಸುತ್ತದೆ
- stdin ಮೂಲಕ ಸಂವಹನ/JSON-RPC ಸಂದೇಶಗಳೊಂದಿಗೆ stdout
- HTTP ಸರ್ವರ್ ಸೆಟಪ್ ಅಗತ್ಯವಿಲ್ಲ
- ಸ್ಥಳೀಯ ಸರ್ವರ್ ಪ್ರಕ್ರಿಯೆಗೆ ನೆಟ್‌ವರ್ಕ್ ಲಿಸನರ್ ಅಗತ್ಯವಿಲ್ಲ
- ಡೀಬಗ್ ಮತ್ತು ಅಭಿವೃದ್ಧಿ ಸುಲಭ

**HTTP+SSE ಸಾರಿಗೆ** (ಇದನ್ನು ಬಳಕೆಯಿಂದ ತೆಗೆದುಹಾಕಿದ್ದು
[MCP 2025-03-26ರಿಂದ](https://modelcontextprotocol.io/specification/2025-03-26/basic/transports#backwards-compatibility)):

- SSE ಎಂಡ್‌ಪಾಯಿಂಟ್‌ಗಳಿರುವ HTTP ಸರ್ವರ್ ಅಗತ್ಯವಿತ್ತು
- ವೆಬ್ ಸರ್ವರ್ ಮೂಲಸೌಕರ್ಯದೊಂದಿಗೆ ಹೆಚ್ಚು ಸಂಕೀರ್ಣ ಸೆಟಪ್
- HTTP ಎಂಡ್‌ಪಾಯಿಂಟ್‌ಗಳಿಗೆ ಸಂಬಂಧಿಸಿದ ಹೆಚ್ಚುವರಿ ಭದ್ರತಾ ಪರಿಗಣನೆಗಳು
- ವೆಬ್ ಆಧಾರಿತ ಸನ್ನಿವೇಶಗಳಿಗಾಗಿ ಈಗ ಇದಕ್ಕೆ ಬದಲಾಗಿ Streamable HTTP ಬಳಸಲಾಗುತ್ತದೆ

### stdio ಸಾರಿಗೆಯೊಂದಿಗೆ ಸರ್ವರ್ ರಚಿಸುವುದು

ನಮ್ಮ stdio ಸರ್ವರ್ ರಚಿಸಲು, ನಾವು ಹೀಗೆ ಮಾಡಬೇಕು:

1. **ಅಗತ್ಯವಿರುವ ಲೈಬ್ರರಿಗಳನ್ನು ಆಮದು ಮಾಡಿಕೊಳ್ಳಿ** - ನಮಗೆ MCP ಸರ್ವರ್ ಘಟಕಗಳು ಮತ್ತು stdio ಸಾರಿಗೆ ಅಗತ್ಯವಿದೆ
2. **ಸರ್ವರ್ ಇನ್‌ಸ್ಟನ್ಸ್ ರಚಿಸಿ** - ಅದರ ಸಾಮರ್ಥ್ಯಗಳೊಂದಿಗೆ ಸರ್ವರ್ ಅನ್ನು ವ್ಯಾಖ್ಯಾನಿಸಿ
3. **ಟೂಲ್‌ಗಳನ್ನು ವ್ಯಾಖ್ಯಾನಿಸಿ** - ನಾವು ಬಹಿರಂಗಪಡಿಸಲು ಬಯಸುವ ಕಾರ್ಯಸಾಮರ್ಥ್ಯವನ್ನು ಸೇರಿಸಿ
4. **ಸಾರಿಗೆಯನ್ನು ಹೊಂದಿಸಿ** - stdio ಸಂವಹನವನ್ನು ಕಾನ್ಫಿಗರ್ ಮಾಡಿ
5. **ಸರ್ವರ್ ಅನ್ನು ಚಲಾಯಿಸಿ** - ಸರ್ವರ್ ಪ್ರಾರಂಭಿಸಿ ಸಂದೇಶಗಳನ್ನು ನಿರ್ವಹಿಸಿ

ಇದನ್ನು ಹಂತ ಹಂತವಾಗಿ ನಿರ್ಮಿಸೋಣ:

### ಹಂತ 1: ಮೂಲಭೂತ stdio ಸರ್ವರ್ ರಚಿಸಿ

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

### ಹಂತ 2: ಇನ್ನಷ್ಟು ಟೂಲ್‌ಗಳನ್ನು ಸೇರಿಸಿ

ಈ ಕಾರ್ಯಗಳನ್ನು `server.py` ಗೆ `if __name__ == "__main__"`
ಬ್ಲಾಕ್‌ಗೆ ಮೊದಲು ಸೇರಿಸಿ. ಇಲ್ಲದಿದ್ದರೆ ನೋಂದಣಿಯಾಗುವ ಮೊದಲು ಸರ್ವರ್ ಪ್ರಾರಂಭವಾಗುತ್ತದೆ.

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

### ಹಂತ 3: ಸರ್ವರ್ ಅನ್ನು ಚಲಾಯಿಸುವುದು

ಕೋಡ್ ಅನ್ನು ಹೀಗೆ ಉಳಿಸಿ `server.py` ಮತ್ತು ಕಮಾಂಡ್ ಲೈನ್‌ನಿಂದ ಚಲಾಯಿಸಿ:

```bash
python server.py
```

ಸರ್ವರ್ ಪ್ರಾರಂಭವಾಗಿ stdinನಿಂದ ಇನ್‌ಪುಟ್‌ಗಾಗಿ ಕಾಯುತ್ತದೆ. ಇದು stdio ಸಾರಿಗೆಯ ಮೂಲಕ JSON-RPC ಸಂದೇಶಗಳನ್ನು ಬಳಸಿ ಸಂವಹನ ನಡೆಸುತ್ತದೆ.

### ಹಂತ 4: Inspector ಬಳಸಿ ಪರೀಕ್ಷಿಸುವುದು

MCP Inspector ಬಳಸಿ ನಿಮ್ಮ ಸರ್ವರ್ ಅನ್ನು ಪರೀಕ್ಷಿಸಬಹುದು:

1. Inspector ಪ್ರಾರಂಭಿಸಿ: `npx @modelcontextprotocol/inspector@2.18.0 python server.py`
2. ಆಯ್ಕೆಮಾಡಿ **ಆಧುನಿಕ** ಪ್ರೋಟೋಕಾಲ್ ಯುಗವನ್ನು ಮತ್ತು ನಿಮ್ಮ ಸರ್ವರ್‌ಗೆ ಸಂಪರ್ಕಿಸಿ
3. ನೀವು ರಚಿಸಿದ ಟೂಲ್‌ಗಳನ್ನು ಪರೀಕ್ಷಿಸಿ

## ನಿಮ್ಮ stdio ಸರ್ವರ್ ಅನ್ನು ಡೀಬಗ್ ಮಾಡುವುದು

### MCP Inspector ಬಳಸುವುದು

MCP ಸರ್ವರ್‌ಗಳನ್ನು ಡೀಬಗ್ ಮಾಡಲು ಮತ್ತು ಪರೀಕ್ಷಿಸಲು MCP Inspector ಒಂದು ಉಪಯುಕ್ತ ಸಾಧನವಾಗಿದೆ. ನಿಮ್ಮ stdio ಸರ್ವರ್‌ನೊಂದಿಗೆ ಇದನ್ನು ಹೀಗೆ ಬಳಸಿ:

1. **Inspector ಚಲಾಯಿಸಿ**:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0 python server.py
   ```

2. **ಆಧುನಿಕ ಪ್ರೋಟೋಕಾಲ್ ಮೋಡ್ ಆಯ್ಕೆಮಾಡಿ ಮತ್ತು ಸಂಪರ್ಕಿಸಿ**, ನಂತರ ನಿಮ್ಮ ಸರ್ವರ್ ಅನ್ನು ಪರೀಕ್ಷಿಸಿ:
   - ಸರ್ವರ್ ಸಾಮರ್ಥ್ಯಗಳನ್ನು ವೀಕ್ಷಿಸಿ
   - ವಿಭಿನ್ನ ಪ್ಯಾರಾಮೀಟರ್‌ಗಳೊಂದಿಗೆ ಟೂಲ್‌ಗಳನ್ನು ಪರೀಕ್ಷಿಸಿ
   - JSON-RPC ಸಂದೇಶಗಳನ್ನು ಮೇಲ್ವಿಚಾರಣೆ ಮಾಡಿ
   - ಸಂಪರ್ಕದ ಸಮಸ್ಯೆಗಳನ್ನು ಡೀಬಗ್ ಮಾಡಿ

ನಿಮ್ಮ npm ರಿಜಿಸ್ಟ್ರಿಯಲ್ಲಿ Inspector 2.18.0 ಇಲ್ಲದಿದ್ದರೆ, ನೋಡಿ
[CLI ಮೂಲ-ಬಿಲ್ಡ್ ಪರ್ಯಾಯ](../13-mcp-inspector/README.md#installation).

### VS Code ಬಳಸುವುದು

Inspector ತನ್ನದೇ ಆದ ಸರ್ವರ್ ಪ್ರಕ್ರಿಯೆಯನ್ನು ಪ್ರಾರಂಭಿಸುತ್ತದೆ. ಪ್ರತ್ಯೇಕ VS Code ಡೀಬಗ್ ಲಾಂಚ್
ಬೇರೆ ಪ್ರಕ್ರಿಯೆಯನ್ನು ಪ್ರಾರಂಭಿಸುವುದರಿಂದ, ಅದರ ಬ್ರೇಕ್‌ಪಾಯಿಂಟ್‌ಗಳು Inspectorನ
ಸರ್ವರ್ ಅನ್ನು ಗಮನಿಸುವುದಿಲ್ಲ. stderr ಲಾಗ್‌ಗಳನ್ನು ಬಳಸಿ ಅಥವಾ ಕ್ಲೈಂಟ್ ಪ್ರಾರಂಭಿಸಿದ
ಪ್ರಕ್ರಿಯೆಗೆ ಡೀಬಗರ್ ಅನ್ನು ಜೋಡಿಸಿ.

### ಸಾಮಾನ್ಯ ಡೀಬಗಿಂಗ್ ಸಲಹೆಗಳು

- ಲಾಗಿಂಗ್‌ಗಾಗಿ `stderr` ಬಳಸಿ - ಎಂದಿಗೂ `stdout` ಗೆ ಬರೆಯಬೇಡಿ; ಅದು MCP ಸಂದೇಶಗಳಿಗೆ ಮೀಸಲಾಗಿದೆ
- ಎಲ್ಲಾ JSON-RPC ಸಂದೇಶಗಳು ಹೊಸ ಸಾಲುಗಳಿಂದ ಬೇರ್ಪಟ್ಟಿರುವುದನ್ನು ಖಚಿತಪಡಿಸಿಕೊಳ್ಳಿ
- ಸಂಕೀರ್ಣ ಕಾರ್ಯಸಾಮರ್ಥ್ಯ ಸೇರಿಸುವ ಮೊದಲು ಸರಳ ಟೂಲ್‌ಗಳಿಂದ ಪರೀಕ್ಷಿಸಿ
- ಸಂದೇಶ ಸ್ವರೂಪಗಳನ್ನು ಪರಿಶೀಲಿಸಲು Inspector ಬಳಸಿ

<!-- markdownlint-disable-next-line MD033 -->
<a id="consuming-your-stdio-server-in-vs-code"></a>

## ನಿಮ್ಮ stdio ಸರ್ವರ್ ಅನ್ನು Claude Desktopಗೆ ಸಂಪರ್ಕಿಸಿ

ನಿಮ್ಮ MCP stdio ಸರ್ವರ್ ನಿರ್ಮಿಸಿದ ನಂತರ, ಅದನ್ನು ಪ್ರತ್ಯೇಕ ಹೋಸ್ಟ್ ಆಗಿ Claude Desktopಗೆ ಸಂಪರ್ಕಿಸಬಹುದು
ಅದರ MCP ಕ್ಲೈಂಟ್ ಸರ್ವರ್‌ನ ಪ್ರೋಟೋಕಾಲ್ ಆವೃತ್ತಿಯನ್ನು ಬೆಂಬಲಿಸಿದರೆ.
Copilot ಹೊಂದಿರುವ VS Codeಗಾಗಿ,
[VS Code ಪಾಠ](../04-vscode/README.md) ಅನ್ನು ಅನುಸರಿಸಿ.

### ಕಾನ್ಫಿಗರೇಶನ್

1. **MCP ಸರ್ವರ್ ನಮೂದನ್ನು ಸೇರಿಸಿ** ಗೆ `%APPDATA%\Claude\claude_desktop_config.json`
   (Windows) ಅಥವಾ `~/Library/Application Support/Claude/claude_desktop_config.json`
   (Mac)ನಲ್ಲಿ. ಫೈಲ್ ಇಲ್ಲದಿದ್ದರೆ ಅದನ್ನು ರಚಿಸಿ; ಈಗಿರುವ ನಮೂದುಗಳನ್ನು ಹಾಗೆಯೇ ಉಳಿಸಿ.
   ಉದಾಹರಣೆಯಲ್ಲಿರುವ ಪಥದ ಬದಲಿಗೆ ನಿಮ್ಮ ಸರ್ವರ್‌ನ ಸಂಪೂರ್ಣ ಪಥವನ್ನು ಬಳಸಿ:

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

   ಇದನ್ನು `command` ಗೆ, ಸರ್ವರ್‌ನ ಅವಲಂಬನೆಗಳನ್ನು ನೀವು ಸ್ಥಾಪಿಸಿದ ಪರಿಸರದಲ್ಲಿರುವ Python ಕಾರ್ಯಗತಗೊಳಿಸಬಹುದಾದ ಫೈಲ್‌ಗೆ ಹೊಂದಿಸಿ
   . Windows ಪಥಗಳಲ್ಲಿನ ಬ್ಯಾಕ್‌ಸ್ಲ್ಯಾಶ್‌ಗಳನ್ನು ಎಸ್ಕೇಪ್ ಮಾಡಿ
   ಹೀಗೆ `\\` JSONನಲ್ಲಿ.

2. **Claude ಅನ್ನು ಮರುಪ್ರಾರಂಭಿಸಿ**: ಹೊಸ ಸರ್ವರ್ ಕಾನ್ಫಿಗರೇಶನ್ ಲೋಡ್ ಮಾಡಲು Claude ಅನ್ನು ಮುಚ್ಚಿ ಮತ್ತೆ ತೆರೆಯಿರಿ.

3. **ಸಂಪರ್ಕವನ್ನು ಪರೀಕ್ಷಿಸಿ**: Claude ಜೊತೆ ಸಂಭಾಷಣೆ ಪ್ರಾರಂಭಿಸಿ, ನಿಮ್ಮ ಸರ್ವರ್‌ನ ಟೂಲ್‌ಗಳನ್ನು ಬಳಸಿ ನೋಡಿ:
   - "greeting ಟೂಲ್ ಬಳಸಿ ನನಗೆ ಶುಭಾಶಯ ಹೇಳಬಹುದೇ?"
   - "15 ಮತ್ತು 27ರ ಮೊತ್ತವನ್ನು ಲೆಕ್ಕಿಸಿ"
   - "ಸರ್ವರ್ ಮಾಹಿತಿ ಏನು?"

### TypeScript stdio ಸರ್ವರ್ ಉದಾಹರಣೆ

ರೆಪೊಸಿಟರಿಯಲ್ಲಿ ಸೇರಿಸಿರುವ [TypeScript ಪರಿಹಾರವು](solution/typescript/README.md) ಈ ನಾಲ್ಕು ಟೂಲ್‌ಗಳನ್ನು ಅಳವಡಿಸುತ್ತದೆ. ಅದರ ಸಂಪೂರ್ಣ ಎಂಟ್ರಿ ಪಾಯಿಂಟ್ ಹೀಗಿದೆ:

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

### .NET stdio ಸರ್ವರ್ ಉದಾಹರಣೆ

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

## ಸಾರಾಂಶ

ಈ ನವೀಕರಿಸಿದ ಪಾಠದಲ್ಲಿ, ನೀವು ಇವುಗಳನ್ನು ಕಲಿತಿದ್ದೀರಿ:

- ಪ್ರಸ್ತುತ **stdio ಸಾರಿಗೆಯನ್ನು ಬಳಸಿಕೊಂಡು ಸ್ಥಳೀಯ MCP ಸರ್ವರ್‌ಗಳನ್ನು ನಿರ್ಮಿಸುವುದು**
- ಬಳಕೆಯಿಂದ ತೆಗೆದುಹಾಕಲಾದ HTTP+SSE ಸಾರಿಗೆಯನ್ನು stdio ಮತ್ತು Streamable HTTPಯಿಂದ ಪ್ರತ್ಯೇಕಿಸುವುದು
- MCP ಕ್ಲೈಂಟ್‌ಗಳು ಕರೆ ಮಾಡಬಹುದಾದ ಟೂಲ್‌ಗಳನ್ನು ರಚಿಸುವುದು
- MCP Inspector ಬಳಸಿ ನಿಮ್ಮ ಸರ್ವರ್ ಅನ್ನು ಡೀಬಗ್ ಮಾಡುವುದು
- ನಿಮ್ಮ stdio ಸರ್ವರ್ ಅನ್ನು VS Code ಮತ್ತು Claude ಜೊತೆಗೆ ಸಂಯೋಜಿಸುವುದು

stdio ಸ್ಥಳೀಯ ಚೈಲ್ಡ್ ಪ್ರಕ್ರಿಯೆಗಾಗಿ HTTP ಲಿಸನರ್ ತೆರೆಯುವುದನ್ನು ತಪ್ಪಿಸುತ್ತದೆ. ಆದರೆ ಅದು
ದೂರಸ್ಥ ನಿಯೋಜನೆಗಳಿಗಾಗಿ ದೃಢೀಕರಣ, ಸುರಕ್ಷಿತ ಟೂಲ್ ವಿನ್ಯಾಸ ಅಥವಾ ಆಧುನಿಕ HTTP ಸಾರಿಗೆಗೆ
ಪರ್ಯಾಯವಲ್ಲ.


## ಅಭ್ಯಾಸ: ನಿಮ್ಮ stdio ಸರ್ವರ್ ಅನ್ನು ಪರೀಕ್ಷಿಸುವುದು

ಈಗ ನಿಮ್ಮ stdio ಸರ್ವರ್ ನಿರ್ಮಿಸಿದ್ದೀರಿ; ಅದು ಸರಿಯಾಗಿ ಕಾರ್ಯನಿರ್ವಹಿಸುತ್ತಿದೆಯೇ ಎಂದು ಪರೀಕ್ಷಿಸೋಣ.

### ಪೂರ್ವಾಪೇಕ್ಷೆಗಳು

1. Inspector 2.18.0ಗಾಗಿ Node.js ಮತ್ತು npm ಲಭ್ಯವಿರಲಿ.
2. ನಿಮ್ಮ ಸರ್ವರ್ ಕೋಡ್ ಅನ್ನು ಹೀಗೆ ಉಳಿಸಿ `server.py`.

### Inspector ಬಳಸಿ ಪರೀಕ್ಷಿಸುವುದು

1. **ನಿಮ್ಮ ಸರ್ವರ್‌ನೊಂದಿಗೆ Inspector ಪ್ರಾರಂಭಿಸಿ**:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0 python server.py
   ```

2. **ವೆಬ್ ಇಂಟರ್‌ಫೇಸ್ ತೆರೆಯಿರಿ**, ಆಧುನಿಕ ಪ್ರೋಟೋಕಾಲ್ ಮೋಡ್ ಆಯ್ಕೆಮಾಡಿ ಮತ್ತು ಸಂಪರ್ಕಿಸಿ.

3. **ಟೂಲ್‌ಗಳನ್ನು ಪರೀಕ್ಷಿಸಿ**: 
   - ವಿಭಿನ್ನ ಹೆಸರುಗಳೊಂದಿಗೆ `get_greeting` ಟೂಲ್ ಪ್ರಯತ್ನಿಸಿ
   - ವಿವಿಧ ಸಂಖ್ಯೆಗಳೊಂದಿಗೆ `calculate_sum` ಟೂಲ್ ಅನ್ನು ಪರೀಕ್ಷಿಸಿ
   - ಸರ್ವರ್‌ನ ಮೆಟಾಡೇಟಾ ನೋಡಲು `get_server_info` ಟೂಲ್‌ಗೆ ಕರೆ ಮಾಡಿ

4. **ಸಂವಹನವನ್ನು ಮೇಲ್ವಿಚಾರಣೆ ಮಾಡಿ**: ಕ್ಲೈಂಟ್ ಮತ್ತು ಸರ್ವರ್ ನಡುವೆ ವಿನಿಮಯವಾಗುವ JSON-RPC ಸಂದೇಶಗಳನ್ನು Inspector ತೋರಿಸುತ್ತದೆ.

### ನೀವು ಏನನ್ನು ನೋಡಬೇಕು

ನಿಮ್ಮ ಸರ್ವರ್ ಸರಿಯಾಗಿ ಪ್ರಾರಂಭವಾದಾಗ, ನೀವು ಇವುಗಳನ್ನು ನೋಡಬೇಕು:
- Inspectorನಲ್ಲಿ ಪಟ್ಟಿ ಮಾಡಲಾದ ಸರ್ವರ್ ಸಾಮರ್ಥ್ಯಗಳು
- ಪರೀಕ್ಷೆಗೆ ಲಭ್ಯವಿರುವ ಟೂಲ್‌ಗಳು
- ಯಶಸ್ವಿ JSON-RPC ಸಂದೇಶ ವಿನಿಮಯಗಳು
- ಇಂಟರ್‌ಫೇಸ್‌ನಲ್ಲಿ ತೋರಿಸಲಾದ ಟೂಲ್ ಪ್ರತಿಕ್ರಿಯೆಗಳು

### ಸಾಮಾನ್ಯ ಸಮಸ್ಯೆಗಳು ಮತ್ತು ಪರಿಹಾರಗಳು

**ಸರ್ವರ್ ಪ್ರಾರಂಭವಾಗುವುದಿಲ್ಲ:**
- ಎಲ್ಲಾ ಅವಲಂಬನೆಗಳು ಸ್ಥಾಪಿತವಾಗಿವೆ ಎಂದು ಪರಿಶೀಲಿಸಿ: `pip install "mcp[cli]>=2.3.0,<3"`
- Python ಸಿಂಟ್ಯಾಕ್ಸ್ ಮತ್ತು ಇಂಡೆಂಟೇಶನ್ ಪರಿಶೀಲಿಸಿ
- ಕನ್ಸೋಲ್‌ನಲ್ಲಿ ದೋಷ ಸಂದೇಶಗಳಿವೆಯೇ ನೋಡಿ

**ಟೂಲ್‌ಗಳು ಕಾಣಿಸುತ್ತಿಲ್ಲ:**
- ಡೆಕೋರೇಟರ್‌ಗಳು ಇರುವುದನ್ನು ಖಚಿತಪಡಿಸಿ `@server.tool()` ಡೆಕೋರೇಟರ್‌ಗಳು ಸರಿಯಾಗಿ ಸೇರಿವೆ
- ಟೂಲ್ ಕಾರ್ಯಗಳನ್ನು ಇದಕ್ಕೂ ಮೊದಲು ವ್ಯಾಖ್ಯಾನಿಸಿರುವುದನ್ನು ಪರಿಶೀಲಿಸಿ `main()`
- ಸರ್ವರ್ ಸರಿಯಾಗಿ ಕಾನ್ಫಿಗರ್ ಆಗಿದೆಯೇ ಪರಿಶೀಲಿಸಿ

**ಸಂಪರ್ಕದ ಸಮಸ್ಯೆಗಳು:**
- ಸರ್ವರ್ stdio ಸಾರಿಗೆಯನ್ನು ಸರಿಯಾಗಿ ಬಳಸುತ್ತಿದೆ ಎಂದು ಖಚಿತಪಡಿಸಿಕೊಳ್ಳಿ
- ಇತರ ಪ್ರಕ್ರಿಯೆಗಳು ಅಡ್ಡಿಪಡಿಸುತ್ತಿಲ್ಲವೇ ಪರಿಶೀಲಿಸಿ
- Inspector ಕಮಾಂಡ್ ಸಿಂಟ್ಯಾಕ್ಸ್ ಪರಿಶೀಲಿಸಿ

## ನಿಯೋಜನೆ

ನಿಮ್ಮ ಸರ್ವರ್‌ಗೆ ಸ್ಥಳೀಯ ಟೂಲ್ ಸೇರಿಸಿ ಮತ್ತು ಹಲವು ಇನ್‌ಪುಟ್‌ಗಳೊಂದಿಗೆ ಅದನ್ನು ಪರೀಕ್ಷಿಸಿ. ನೀವು
ಬಾಹ್ಯ APIಗೆ ಕರೆ ಮಾಡಲು ಆಯ್ಕೆಮಾಡಿದರೆ, ಸೂಕ್ಷ್ಮ ಡೇಟಾ ಕಳುಹಿಸುವುದನ್ನು ತಪ್ಪಿಸಿ; ಅದರ
ಪ್ರತಿಕ್ರಿಯೆಯನ್ನು ನಂಬಲಾಗದದ್ದೆಂದು ಪರಿಗಣಿಸಿ.
## ಪರಿಹಾರ

[ಪರಿಹಾರ](./solution/README.md) ಕಾರ್ಯನಿರ್ವಹಿಸುವ ಕೋಡ್‌ನೊಂದಿಗೆ ಒಂದು ಸಂಭವನೀಯ ಪರಿಹಾರ ಇಲ್ಲಿದೆ.

## ಮುಖ್ಯ ಅಂಶಗಳು

ಈ ಅಧ್ಯಾಯದ ಮುಖ್ಯ ಅಂಶಗಳು ಹೀಗಿವೆ:

- ಸ್ಥಳೀಯ MCP ಸರ್ವರ್‌ಗಳಿಗೆ stdio ಸಾರಿಗೆಯೇ ಶಿಫಾರಸು ಮಾಡಲಾದ ವಿಧಾನ.
- ಪ್ರಮಾಣಿತ ಇನ್‌ಪುಟ್ ಮತ್ತು ಔಟ್‌ಪುಟ್ ಸ್ಟ್ರೀಮ್‌ಗಳನ್ನು ಬಳಸಿಕೊಂಡು MCP ಸರ್ವರ್‌ಗಳು ಮತ್ತು ಕ್ಲೈಂಟ್‌ಗಳ ನಡುವೆ stdio ಸಾರಿಗೆ ಸುಗಮ ಸಂವಹನವನ್ನು ಸಾಧ್ಯವಾಗಿಸುತ್ತದೆ.
- stdio ಸರ್ವರ್‌ಗಳನ್ನು ನೇರವಾಗಿ ಬಳಸಲು Inspector ಮತ್ತು Visual Studio Code ಎರಡನ್ನೂ ಬಳಸಬಹುದು; ಇದರಿಂದ ಡೀಬಗಿಂಗ್ ಮತ್ತು ಸಂಯೋಜನೆ ಸರಳವಾಗುತ್ತದೆ.

## ನಿಮ್ಮ ತಿಳುವಳಿಕೆಯನ್ನು ಪರಿಶೀಲಿಸಿ

stdio ಸರ್ವರ್ ರೋಗನಿರ್ಣಯ ಲಾಗ್‌ಗಳನ್ನು ಎಲ್ಲಿಗೆ ಬರೆಯಬೇಕು? stderr ಬಳಸಿ; stdout
ಕ್ಲೈಂಟ್‌ಗೆ MCP ಸಂದೇಶಗಳನ್ನು ಸಾಗಿಸುತ್ತದೆ.

## ಉದಾಹರಣೆಗಳು 

- [Java ಕ್ಯಾಲ್ಕುಲೇಟರ್](../samples/java/calculator/README.md)
- [.NET ಕ್ಯಾಲ್ಕುಲೇಟರ್](../../../../03-GettingStarted/samples/csharp)
- [JavaScript ಕ್ಯಾಲ್ಕುಲೇಟರ್](../samples/javascript/README.md)
- [TypeScript ಕ್ಯಾಲ್ಕುಲೇಟರ್](../samples/typescript/README.md)
- [Python ಕ್ಯಾಲ್ಕುಲೇಟರ್](../../../../03-GettingStarted/samples/python) 

## ಮುಂದೇನು

stdio ಸಾರಿಗೆಯೊಂದಿಗೆ MCP ಸರ್ವರ್‌ಗಳನ್ನು ಹೇಗೆ ನಿರ್ಮಿಸುವುದೆಂದು ಕಲಿತಿರುವಿರಿ; ಈಗ ಇನ್ನಷ್ಟು ಮುಂದುವರಿದ ವಿಷಯಗಳನ್ನು ಅನ್ವೇಷಿಸಬಹುದು:

- **ಮುಂದಿನದು**: [MCPಯೊಂದಿಗೆ HTTP ಸ್ಟ್ರೀಮಿಂಗ್ (Streamable HTTP)](../06-http-streaming/README.md) - ದೂರಸ್ಥ ಸರ್ವರ್‌ಗಳಿಗಾಗಿ ಬೆಂಬಲಿತವಾದ ಇನ್ನೊಂದು ಸಾರಿಗೆ ವಿಧಾನವನ್ನು ತಿಳಿಯಿರಿ
- **ಮುಂದುವರಿದ**: [MCP ಭದ್ರತೆಯ ಉತ್ತಮ ಅಭ್ಯಾಸಗಳು](../../02-Security/README.md) - ನಿಮ್ಮ MCP ಸರ್ವರ್‌ಗಳಲ್ಲಿ ಭದ್ರತೆಯನ್ನು ಅಳವಡಿಸಿ
- **ಉತ್ಪಾದನಾ ಬಳಕೆ**: [ನಿಯೋಜನಾ ಕಾರ್ಯತಂತ್ರಗಳು](../09-deployment/README.md) - ಉತ್ಪಾದನಾ ಬಳಕೆಗಾಗಿ ನಿಮ್ಮ ಸರ್ವರ್‌ಗಳನ್ನು ನಿಯೋಜಿಸಿ

## ಹೆಚ್ಚುವರಿ ಸಂಪನ್ಮೂಲಗಳು

- [SSE](https://developer.mozilla.org/en-US/docs/Web/API/Server-sent_events)
- [MCP Specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/) - ಪ್ರಸ್ತುತ specification
- [MCP SDK ದಸ್ತಾವೇಜುಗಳು](https://github.com/modelcontextprotocol) - ಎಲ್ಲಾ ಭಾಷೆಗಳ SDK ಉಲ್ಲೇಖಗಳು
- [ಸಮುದಾಯದ ಉದಾಹರಣೆಗಳು](../../06-CommunityContributions/README.md) - ಸಮುದಾಯದ ಇನ್ನಷ್ಟು ಸರ್ವರ್ ಉದಾಹರಣೆಗಳು

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ಅಸ್ವೀಕಾರ**:
ಈ ದಸ್ತಾವೇಜು AI ಅನುವಾದ ಸೇವೆ [Co-op Translator](https://github.com/Azure/co-op-translator) ಬಳಸಿ ಅನುವಾದಿಸಲಾಗಿದೆ. ನಾವು ನಿಖರತೆಯನ್ನು ಸಾಧಿಸಲು ಪ್ರಯತ್ನಿಸುತ್ತಿದ್ದರೂ, ದಯವಿಟ್ಟು ಗಮನಿಸಿ, ಸ್ವಯಂಚಾಲಿತ ಅನುವಾದಗಳಲ್ಲಿ ದೋಷಗಳು ಅಥವಾ ಅಸಡ್ಡೆಗಳು ಇರಬಹುದು. ಮೂಲ ಭಾಷೆಯಲ್ಲಿರುವ ಮೂಲ ದಸ್ತಾವೇಜು ಪ್ರಾಮಾಣಿಕ ಮೂಲವೆಂದು ಪರಿಗಣಿಸಬೇಕು. ಪ್ರಮುಖ ಮಾಹಿತಿಗಾಗಿ, ವೃತ್ತಿಪರ ಮಾನವ ಅನುವಾದವನ್ನು ಶಿಫಾರಸು ಮಾಡಲಾಗುತ್ತದೆ. ಈ ಅನುವಾದವನ್ನು ಬಳಸುವ ಮೂಲಕ ಉಂಟಾಗುವ ಯಾವುದೇ ತಪ್ಪು ಅರ್ಥಗಳ ಅಥವಾ ತಪ್ಪು ವ್ಯಾಖ್ಯಾನಗಳ ಬಗ್ಗೆ ನಾವು ಹೊಣೆಗಾರರಲ್ಲ.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->