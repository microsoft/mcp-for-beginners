# stdio ട്രാൻസ്‌പോർട്ടുള്ള MCP സെർവർ

ഈ പാഠം ലക്ഷ്യമിടുന്നത് [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**നില:** തുടക്കക്കാർ. **ആസൂത്രിത സമയം:** സജ്ജീകരണം ഒഴികെ 45–90 മിനിറ്റ്.
**മുൻവ്യവസ്ഥ:** [നിങ്ങളുടെ ആദ്യ സെർവർ](../01-first-server/README.md).

**പഠനയാത്ര:** [മുൻപത്തേത്: VS Code](../04-vscode/README.md) |
[അടുത്തത്: Streamable HTTP](../06-http-streaming/README.md).

ഒരു ക്ലയന്റ് പ്രാദേശിക സെർവർ പ്രോസസ് ആരംഭിക്കുമ്പോൾ **stdio** ഉപയോഗിക്കുക. പ്രത്യേകം ഹോസ്റ്റ് ചെയ്ത സെർവറിന്, ഓതന്റിക്കേഷൻ
**Streamable HTTP** ഉം HTTP സുരക്ഷാ നിയന്ത്രണങ്ങളും ഉപയോഗിക്കുക
ഈ രണ്ട് ട്രാൻസ്‌പോർട്ടുകളിലൊന്നും എല്ലായ്പ്പോഴും കൂടുതൽ സുരക്ഷിതമോ
വേഗതയേറിയതോ അല്ല; നിങ്ങളുടെ ഡിപ്ലോയ്‌മെന്റ് അതിരിന് അനുയോജ്യമായത് തിരഞ്ഞെടുക്കുക.

stdio ട്രാൻസ്‌പോർട്ട്, ചൈൽഡ് പ്രോസസിന്റെ സ്റ്റാൻഡേർഡ് ഇൻപുട്ടിലൂടെയും
ഔട്ട്പുട്ടിലൂടെയും MCP സന്ദേശങ്ങൾ കൈമാറുന്നു. പഴയ HTTP+SSE ട്രാൻസ്‌പോർട്ട് ഒഴിവാക്കിയിട്ടുണ്ട്; അതുകൊണ്ട്
നിലവിലെ Streamable HTTP-യിലെ SSE പ്രതികരണങ്ങൾ ഒഴിവാക്കിയെന്ന് അർത്ഥമില്ല.

## അവലോകനം

stdio ട്രാൻസ്‌പോർട്ട് ഉപയോഗിച്ച് MCP സെർവറുകൾ നിർമ്മിക്കുന്നതും ഉപയോഗിക്കുന്നതും ഈ പാഠത്തിൽ ഉൾക്കൊള്ളുന്നു.

## പഠനലക്ഷ്യങ്ങൾ

ഈ പാഠത്തിന്റെ അവസാനം നിങ്ങൾക്ക് ചെയ്യാനാകുക:

- stdio ട്രാൻസ്‌പോർട്ട് ഉപയോഗിച്ച് MCP സെർവർ നിർമ്മിക്കുക.
- Inspector ഉപയോഗിച്ച് MCP സെർവർ ഡീബഗ് ചെയ്യുക.
- Visual Studio Code ഉപയോഗിച്ച് MCP സെർവർ ഉപയോഗിക്കുക.
- ക്ലയന്റ് നിയന്ത്രിക്കുന്ന പ്രാദേശിക പ്രോസസിന് stdioയും ഹോസ്റ്റ് ചെയ്ത സെർവറിന് HTTPയും തിരഞ്ഞെടുക്കുക.


## stdio ട്രാൻസ്‌പോർട്ട് - പ്രവർത്തിക്കുന്ന വിധം

MCP Specification-ലെ രണ്ട് സ്റ്റാൻഡേർഡ് ട്രാൻസ്‌പോർട്ടുകളിൽ ഒന്നാണ് stdio ട്രാൻസ്‌പോർട്ട്
`2026-07-28`. ഇത് ഇങ്ങനെ പ്രവർത്തിക്കുന്നു:

- **ലളിതമായ ആശയവിനിമയം**: സെർവർ സ്റ്റാൻഡേർഡ് ഇൻപുട്ടിൽ നിന്ന് JSON-RPC സന്ദേശങ്ങൾ വായിക്കുന്നു (`stdin`) കൂടാതെ സന്ദേശങ്ങൾ സ്റ്റാൻഡേർഡ് ഔട്ട്പുട്ടിലേക്ക് അയയ്ക്കുന്നു (`stdout`).
- **പ്രോസസ് അധിഷ്ഠിതം**: ക്ലയന്റ് MCP സെർവറിനെ ഒരു സബ്‌പ്രോസസായി ആരംഭിക്കുന്നു.
- **സന്ദേശ ഫോർമാറ്റ്**: സന്ദേശങ്ങൾ ഓരോന്നും ന്യൂലൈൻ ഉപയോഗിച്ച് വേർതിരിച്ച JSON-RPC അഭ്യർത്ഥനകളോ അറിയിപ്പുകളോ പ്രതികരണങ്ങളോ ആണ്.
- **ലോഗിംഗ്**: സെർവർ UTF-8 സ്ട്രിങ്ങുകൾ സ്റ്റാൻഡേർഡ് പിശക് സ്ട്രീമിലേക്ക് എഴുതാം (`stderr`) ലോഗിംഗിനായി.

### പ്രധാന ആവശ്യകതകൾ:
- സന്ദേശങ്ങൾ ന്യൂലൈൻ ഉപയോഗിച്ച് വേർതിരിച്ചിരിക്കണം; അവയിൽ ഉൾച്ചേർത്ത ന്യൂലൈനുകൾ ഉണ്ടാകരുത്
- സെർവർ ഇതിലേക്ക് ഒന്നും എഴുതരുത് `stdout` അത് സാധുവായ MCP സന്ദേശമല്ലെങ്കിൽ
- ക്ലയന്റ് സെർവറിന്റെ ഇതിലേക്ക് ഒന്നും എഴുതരുത് `stdin` അത് സാധുവായ MCP സന്ദേശമല്ലെങ്കിൽ

### TypeScript

ഈ [TypeScript ഉദാഹരണം](#typescript-stdio-server-example) പഴയ ഹാൻഡ്‌ഷേക്ക് കണക്ഷനു പകരം ആധുനിക
സർവിംഗ് എൻട്രിയാണ് ഉപയോഗിക്കുന്നത്.

### Python

ഈ [Python ലാബ്](#step-1-create-a-basic-stdio-server) ഒരു `MCPServer`
(എന്ന് പേരുള്ളത് സൃഷ്ടിക്കുന്നു `FastMCP` SDK 1.x-ൽ)ഡെക്കറേറ്ററുകൾ ഉപയോഗിച്ച് ടൂളുകൾ രജിസ്റ്റർ ചെയ്യുകയും
stdio ട്രാൻസ്‌പോർട്ട് ആരംഭിക്കുകയും ചെയ്യുന്നു `server.run(transport="stdio")`.

### .NET

ഈ ഭാഗം ട്രാൻസ്‌പോർട്ട് ക്രമീകരിക്കുന്നു; താഴെയുള്ള പൂർണ്ണ ഉദാഹരണം
ക്ലാസും `Tools` നിർവചിക്കുന്നു.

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

പഴയ HTTP+SSE ട്രാൻസ്‌പോർട്ട് ഉപയോഗിക്കുന്ന സെർവറുകളിൽ നിന്ന് വ്യത്യസ്തമായി, stdio സെർവറുകൾ:

- വെബ് സെർവർ സജ്ജീകരണമോ HTTP എൻഡ്‌പോയിന്റുകളോ ആവശ്യമില്ല
- ക്ലയന്റ് സബ്‌പ്രോസസുകളായി ആരംഭിക്കുന്നു
- stdin/stdout സ്ട്രീമുകളിലൂടെ ആശയവിനിമയം നടത്തുന്നു
- നിർമ്മിക്കാനും ഡീബഗ് ചെയ്യാനും കൂടുതൽ ലളിതമാണ്

## പരിശീലനം: stdio സെർവർ സൃഷ്ടിക്കൽ

നമ്മുടെ സെർവർ സൃഷ്ടിക്കുമ്പോൾ രണ്ട് കാര്യങ്ങൾ ശ്രദ്ധിക്കണം:

- ക്ലയന്റ് സെർവറിനെ സബ്‌പ്രോസസായി ആരംഭിച്ച് stdin വഴി അതുമായി ആശയവിനിമയം നടത്തുന്നു/stdout; അതിനാൽ വെബ് സെർവറോ HTTP എൻഡ്‌പോയിന്റുകളോ ആവശ്യമില്ല.
- stdout JSON-RPC സന്ദേശങ്ങൾക്കായി നീക്കിവച്ചിരിക്കുന്നു; അതിനാൽ എല്ലാ ലോഗുകളും stderr-ലേക്ക് പോകണം.

## ലാബ്: ലളിതമായ MCP stdio സെർവർ സൃഷ്ടിക്കൽ

ഈ ലാബിൽ, MCP ക്ലയന്റിന് വിളിക്കാവുന്ന ടൂളുകളുള്ള ഒരു പ്രാദേശിക stdio സെർവർ സൃഷ്ടിക്കുക.

### മുൻവ്യവസ്ഥകൾ

- Python 3.10 അല്ലെങ്കിൽ അതിനു ശേഷമുള്ള പതിപ്പ്
- MCP Python SDK: `pip install "mcp[cli]>=2.3.0,<3"`
- അസിങ്ക് പ്രോഗ്രാമിങ്ങിനെക്കുറിച്ചുള്ള അടിസ്ഥാന ധാരണ

## ഒഴിവാക്കിയ SSE സമീപനത്തിൽ നിന്നുള്ള പ്രധാന വ്യത്യാസങ്ങൾ

ഇവിടെ ഒഴിവാക്കിയ സമീപനം എന്നത് പഴയ HTTP+SSE ട്രാൻസ്‌പോർട്ടിനെയാണ് സൂചിപ്പിക്കുന്നത്;
Streamable HTTP ഉപയോഗിക്കുന്ന SSE പ്രതികരണ ഫോർമാറ്റിനെയല്ല.

**stdio ട്രാൻസ്‌പോർട്ട് (നിലവിലെ സ്റ്റാൻഡേർഡ്):**

- ലളിതമായ സബ്‌പ്രോസസ് മാതൃക - ക്ലയന്റ് സെർവറിനെ ചൈൽഡ് പ്രോസസായി ആരംഭിക്കുന്നു
- stdin/stdout വഴി JSON-RPC സന്ദേശങ്ങൾ ഉപയോഗിച്ച് ആശയവിനിമയം
- HTTP സെർവർ സജ്ജീകരണം ആവശ്യമില്ല
- പ്രാദേശിക സെർവർ പ്രോസസിന് നെറ്റ്‌വർക്ക് ലിസണർ ആവശ്യമില്ല
- ഡീബഗ്ഗിങ്ങും വികസനവും എളുപ്പം

**HTTP+SSE ട്രാൻസ്‌പോർട്ട്** (മുതൽ ഒഴിവാക്കിയിരിക്കുന്നു
[MCP 2025-03-26](https://modelcontextprotocol.io/specification/2025-03-26/basic/transports#backwards-compatibility)):

- SSE എൻഡ്‌പോയിന്റുകളുള്ള HTTP സെർവർ ആവശ്യമാണ്
- വെബ് സെർവർ ഇൻഫ്രാസ്ട്രക്ചർ ഉൾപ്പെടുന്നതിനാൽ സജ്ജീകരണം കൂടുതൽ സങ്കീർണം
- HTTP എൻഡ്‌പോയിന്റുകൾക്കായുള്ള അധിക സുരക്ഷാ പരിഗണനകൾ
- വെബ് അധിഷ്ഠിത സാഹചര്യങ്ങളിൽ ഇപ്പോൾ ഇതിനു പകരം Streamable HTTP ഉപയോഗിക്കുന്നു

### stdio ട്രാൻസ്‌പോർട്ടുള്ള സെർവർ സൃഷ്ടിക്കൽ

നമ്മുടെ stdio സെർവർ സൃഷ്ടിക്കാൻ വേണ്ടത്:

1. **ആവശ്യമായ ലൈബ്രറികൾ ഇറക്കുമതി ചെയ്യുക** - MCP സെർവർ ഘടകങ്ങളും stdio ട്രാൻസ്‌പോർട്ടും ആവശ്യമാണ്
2. **ഒരു സെർവർ ഇൻസ്റ്റൻസ് സൃഷ്ടിക്കുക** - സെർവറിന്റെ കഴിവുകൾ നിർവചിക്കുക
3. **ടൂളുകൾ നിർവചിക്കുക** - പുറത്തേക്ക് ലഭ്യമാക്കേണ്ട പ്രവർത്തനക്ഷമത ചേർക്കുക
4. **ട്രാൻസ്‌പോർട്ട് സജ്ജീകരിക്കുക** - stdio ആശയവിനിമയം ക്രമീകരിക്കുക
5. **സെർവർ പ്രവർത്തിപ്പിക്കുക** - സെർവർ ആരംഭിച്ച് സന്ദേശങ്ങൾ കൈകാര്യം ചെയ്യുക

ഇത് ഘട്ടംഘട്ടമായി നിർമ്മിക്കാം:

### ഘട്ടം 1: അടിസ്ഥാന stdio സെർവർ സൃഷ്ടിക്കുക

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

### ഘട്ടം 2: കൂടുതൽ ടൂളുകൾ ചേർക്കുക

ഈ ഫംഗ്ഷനുകൾ `server.py` ന് മുമ്പ് `if __name__ == "__main__"`
ബ്ലോക്കിൽ ചേർക്കുക. അല്ലെങ്കിൽ അവ രജിസ്റ്റർ ചെയ്യുന്നതിന് മുമ്പേ സെർവർ ആരംഭിക്കും.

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

### ഘട്ടം 3: സെർവർ പ്രവർത്തിപ്പിക്കൽ

കോഡ് ഇതായി സേവ് ചെയ്യുക `server.py` കമാൻഡ് ലൈനിൽ നിന്ന് പ്രവർത്തിപ്പിക്കുക:

```bash
python server.py
```

സെർവർ ആരംഭിച്ച് stdin-ൽ നിന്നുള്ള ഇൻപുട്ടിനായി കാത്തിരിക്കും. stdio ട്രാൻസ്‌പോർട്ടിലൂടെ JSON-RPC സന്ദേശങ്ങൾ ഉപയോഗിച്ചാണ് ആശയവിനിമയം നടത്തുന്നത്.

### ഘട്ടം 4: Inspector ഉപയോഗിച്ച് പരിശോധിക്കൽ

MCP Inspector ഉപയോഗിച്ച് നിങ്ങളുടെ സെർവർ പരിശോധിക്കാം:

1. Inspector ആരംഭിക്കുക: `npx @modelcontextprotocol/inspector@2.18.0 python server.py`
2. തിരഞ്ഞെടുക്കുക **ആധുനിക** പ്രോട്ടോക്കോൾ കാലഘട്ടം; തുടർന്ന് നിങ്ങളുടെ സെർവറുമായി ബന്ധിപ്പിക്കുക
3. നിങ്ങൾ സൃഷ്ടിച്ച ടൂളുകൾ പരിശോധിക്കുക

## നിങ്ങളുടെ stdio സെർവർ ഡീബഗ് ചെയ്യൽ

### MCP Inspector ഉപയോഗിച്ച്

MCP സെർവറുകൾ ഡീബഗ് ചെയ്യാനും പരിശോധിക്കാനും MCP Inspector ഉപകാരപ്രദമായ ഒരു ടൂളാണ്. നിങ്ങളുടെ stdio സെർവറിനൊപ്പം ഇത് എങ്ങനെ ഉപയോഗിക്കാമെന്ന് നോക്കാം:

1. **Inspector പ്രവർത്തിപ്പിക്കുക**:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0 python server.py
   ```

2. **ആധുനിക പ്രോട്ടോക്കോൾ മോഡ് തിരഞ്ഞെടുത്ത് ബന്ധിപ്പിക്കുക**, തുടർന്ന് നിങ്ങളുടെ സെർവർ പരിശോധിക്കുക:
   - സെർവർ ശേഷികൾ കാണുക
   - വ്യത്യസ്ത പാരാമീറ്ററുകളുള്ള ടൂളുകൾ പരിശോധിക്കുക
   - JSON-RPC സന്ദേശങ്ങൾ നിരീക്ഷിക്കുക
   - കണക്ഷൻ പ്രശ്നങ്ങൾ ഡീബഗ് ചെയ്യുക

നിങ്ങളുടെ npm രജിസ്ട്രിയിൽ Inspector 2.18.0 ലഭ്യമല്ലെങ്കിൽ, കാണുക
[CLI ഉപയോഗിച്ച് സോഴ്‌സ് ബിൽഡ് ചെയ്യാനുള്ള പകരമാർഗം](../13-mcp-inspector/README.md#installation).

### VS Code ഉപയോഗിച്ച്

Inspector സ്വന്തം സെർവർ പ്രോസസ് ആരംഭിക്കുന്നു. VS Code-ൽ നിന്ന് വേറിട്ട് ഡീബഗ് ആരംഭിച്ചാൽ
മറ്റൊരു പ്രോസസ് ആരംഭിക്കും; അതിനാൽ അതിലെ ബ്രേക്ക്‌പോയിന്റുകൾ Inspector-ന്റെ
സെർവറിനെ നിരീക്ഷിക്കില്ല. stderr ലോഗുകൾ ഉപയോഗിക്കുക, അല്ലെങ്കിൽ
ക്ലയന്റ് ആരംഭിച്ച പ്രോസസിലേക്ക് ഡീബഗർ അറ്റാച്ച് ചെയ്യുക.

### പൊതുവായ ഡീബഗ്ഗിങ് നിർദേശങ്ങൾ

- ലോഗിങ്ങിനായി `stderr` ഉപയോഗിക്കുക - ഒരിക്കലും `stdout` ലേക്ക് എഴുതരുത്; അത് MCP സന്ദേശങ്ങൾക്കായി നീക്കിവച്ചിരിക്കുന്നു
- എല്ലാ JSON-RPC സന്ദേശങ്ങളും ന്യൂലൈൻ ഉപയോഗിച്ച് വേർതിരിച്ചിട്ടുണ്ടെന്ന് ഉറപ്പാക്കുക
- സങ്കീർണമായ പ്രവർത്തനക്ഷമത ചേർക്കുന്നതിന് മുമ്പ് ലളിതമായ ടൂളുകൾ ഉപയോഗിച്ച് പരിശോധിക്കുക
- സന്ദേശ ഫോർമാറ്റുകൾ ശരിയാണെന്ന് ഉറപ്പാക്കാൻ Inspector ഉപയോഗിക്കുക

<!-- markdownlint-disable-next-line MD033 -->
<a id="consuming-your-stdio-server-in-vs-code"></a>

## നിങ്ങളുടെ stdio സെർവറിനെ Claude Desktop-ലേക്ക് ബന്ധിപ്പിക്കുക

MCP stdio സെർവർ നിർമ്മിച്ചുകഴിഞ്ഞാൽ, Claude Desktop-നെ പ്രത്യേകം ഹോസ്റ്റായി ഉപയോഗിച്ച് അതിലേക്ക് ബന്ധിപ്പിക്കാം
അതിലെ MCP ക്ലയന്റ് സെർവറിന്റെ പ്രോട്ടോക്കോൾ പതിപ്പിനെ പിന്തുണയ്ക്കുന്നുവെങ്കിൽ.
Copilot സഹിതമുള്ള VS Code-ന്, പിന്തുടരുക
[VS Code പാഠം](../04-vscode/README.md) പകരം.

### ക്രമീകരണം

1. **ഒരു MCP സെർവർ എൻട്രി ചേർക്കുക** ഇതിലേക്ക് `%APPDATA%\Claude\claude_desktop_config.json`
   (Windows-ൽ) അല്ലെങ്കിൽ `~/Library/Application Support/Claude/claude_desktop_config.json`
   (Mac-ൽ). ഫയൽ നിലവിലില്ലെങ്കിൽ സൃഷ്ടിക്കുക; നിലവിലുള്ള എൻട്രികൾ നിലനിർത്തുക.
   ഉദാഹരണ പാതയ്ക്ക് പകരം നിങ്ങളുടെ സെർവറിന്റെ സമ്പൂർണ്ണ പാത നൽകുക:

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

   സജ്ജമാക്കുക `command` നിങ്ങൾ ഉള്ള പരിതസ്ഥിതിയിലെ Python എക്സിക്യൂട്ടബിളിലേക്ക്
   ഇൻസ്റ്റാൾ ചെയ്ത സെർവർ ഡിപെൻഡൻസികൾ. Windows പാതകളിലെ ബാക്ക്‌സ്ലാഷുകൾ
   ഇങ്ങനെ `\\` JSON-ൽ എസ്കേപ്പ് ചെയ്യുക.

2. **Claude പുനരാരംഭിക്കുക**: പുതിയ സെർവർ ക്രമീകരണം ലോഡ് ചെയ്യാൻ Claude അടച്ച് വീണ്ടും തുറക്കുക.

3. **കണക്ഷൻ പരിശോധിക്കുക**: Claude-യുമായി സംഭാഷണം ആരംഭിച്ച് നിങ്ങളുടെ സെർവറിന്റെ ടൂളുകൾ ഉപയോഗിക്കാൻ ശ്രമിക്കുക:
   - "ഗ്രീറ്റിങ് ടൂൾ ഉപയോഗിച്ച് എന്നെ അഭിവാദ്യം ചെയ്യാമോ?"
   - "15-ഉം 27-ഉം ചേർക്കുക"
   - "സെർവർ വിവരങ്ങൾ എന്താണ്?"

### TypeScript stdio സെർവർ ഉദാഹരണം

റിപ്പോസിറ്ററിയിൽ ഉൾപ്പെടുത്തിയിരിക്കുന്ന [TypeScript പരിഹാരം](solution/typescript/README.md) ഈ നാല് ടൂളുകൾ നടപ്പാക്കുന്നു. അതിന്റെ പൂർണ്ണ എൻട്രി പോയിന്റ് ഇതാണ്:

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

### .NET stdio സെർവർ ഉദാഹരണം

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

## സംഗ്രഹം

ഈ പുതുക്കിയ പാഠത്തിൽ, നിങ്ങൾ പഠിച്ചത്:

- നിലവിലെ **stdio ട്രാൻസ്‌പോർട്ട് ഉപയോഗിച്ച് പ്രാദേശിക MCP സെർവറുകൾ നിർമ്മിക്കുക**
- ഒഴിവാക്കിയ HTTP+SSE ട്രാൻസ്‌പോർട്ടിനെ stdio, Streamable HTTP എന്നിവയിൽ നിന്ന് വേർതിരിച്ചറിയുക
- MCP ക്ലയന്റുകൾക്ക് വിളിക്കാവുന്ന ടൂളുകൾ സൃഷ്ടിക്കുക
- MCP Inspector ഉപയോഗിച്ച് നിങ്ങളുടെ സെർവർ ഡീബഗ് ചെയ്യുക
- നിങ്ങളുടെ stdio സെർവറിനെ VS Code-ലും Claude-ലും സംയോജിപ്പിക്കുക

പ്രാദേശിക ചൈൽഡ് പ്രോസസിനായി HTTP ലിസണർ തുറക്കേണ്ടതില്ലാത്തതാക്കുന്നു stdio. ഇത്
ഓതറൈസേഷൻ, സുരക്ഷിതമായ ടൂൾ രൂപകൽപ്പന, അല്ലെങ്കിൽ
റിമോട്ട് ഡിപ്ലോയ്‌മെന്റുകൾക്കുള്ള ആധുനിക HTTP ട്രാൻസ്‌പോർട്ട് എന്നിവയ്ക്ക് പകരമല്ല.


## പരിശീലനം: നിങ്ങളുടെ stdio സെർവർ പരിശോധിക്കൽ

നിങ്ങളുടെ stdio സെർവർ നിർമ്മിച്ചുകഴിഞ്ഞു; അത് ശരിയായി പ്രവർത്തിക്കുന്നുവെന്ന് പരിശോധിക്കാം.

### മുൻവ്യവസ്ഥകൾ

1. Inspector 2.18.0-നായി Node.js-ഉം npm-ഉം ലഭ്യമാക്കുക.
2. നിങ്ങളുടെ സെർവർ കോഡ് ഇതായി സേവ് ചെയ്യുക `server.py`.

### Inspector ഉപയോഗിച്ച് പരിശോധിക്കൽ

1. **നിങ്ങളുടെ സെർവറിനൊപ്പം Inspector ആരംഭിക്കുക**:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0 python server.py
   ```

2. **വെബ് ഇന്റർഫേസ് തുറക്കുക**, ആധുനിക പ്രോട്ടോക്കോൾ മോഡ് തിരഞ്ഞെടുത്ത് ബന്ധിപ്പിക്കുക.

3. **ടൂളുകൾ പരിശോധിക്കുക**: 
   - ഇത് പരീക്ഷിക്കുക `get_greeting` വ്യത്യസ്ത പേരുകളുള്ള ടൂൾ
   - ഇത് പരിശോധിക്കുക `calculate_sum` വിവിധ സംഖ്യകളുള്ള ടൂൾ
   - ഇത് വിളിക്കുക `get_server_info` സെർവർ മെറ്റാഡാറ്റ കാണാനുള്ള ടൂൾ

4. **ആശയവിനിമയം നിരീക്ഷിക്കുക**: ക്ലയന്റിനും സെർവറിനുമിടയിൽ കൈമാറുന്ന JSON-RPC സന്ദേശങ്ങൾ Inspector കാണിക്കുന്നു.

### നിങ്ങൾ കാണേണ്ടത്

നിങ്ങളുടെ സെർവർ ശരിയായി ആരംഭിക്കുമ്പോൾ, കാണേണ്ടത്:
- Inspector-ൽ പട്ടികപ്പെടുത്തിയ സെർവർ ശേഷികൾ
- പരിശോധിക്കാനായി ലഭ്യമായ ടൂളുകൾ
- വിജയകരമായ JSON-RPC സന്ദേശ കൈമാറ്റങ്ങൾ
- ഇന്റർഫേസിൽ പ്രദർശിപ്പിക്കുന്ന ടൂൾ പ്രതികരണങ്ങൾ

### പൊതുവായ പ്രശ്നങ്ങളും പരിഹാരങ്ങളും

**സെർവർ ആരംഭിക്കുന്നില്ല:**
- എല്ലാ ഡിപെൻഡൻസികളും ഇൻസ്റ്റാൾ ചെയ്തിട്ടുണ്ടെന്ന് ഉറപ്പാക്കുക: `pip install "mcp[cli]>=2.3.0,<3"`
- Python സിന്റാക്സും ഇൻഡന്റേഷനും ശരിയാണെന്ന് പരിശോധിക്കുക
- കൺസോളിലെ പിശക് സന്ദേശങ്ങൾ പരിശോധിക്കുക

**ടൂളുകൾ കാണുന്നില്ല:**
- ഉറപ്പാക്കുക `@server.tool()` ഡെക്കറേറ്ററുകൾ ചേർത്തിട്ടുണ്ടെന്ന്
- ടൂൾ ഫംഗ്ഷനുകൾ ഇതിന് മുമ്പ് നിർവചിച്ചിട്ടുണ്ടോയെന്ന് പരിശോധിക്കുക `main()`
- സെർവർ ശരിയായി ക്രമീകരിച്ചിട്ടുണ്ടെന്ന് ഉറപ്പാക്കുക

**കണക്ഷൻ പ്രശ്നങ്ങൾ:**
- സെർവർ stdio ട്രാൻസ്‌പോർട്ട് ശരിയായി ഉപയോഗിക്കുന്നുണ്ടെന്ന് ഉറപ്പാക്കുക
- മറ്റ് പ്രോസസുകളൊന്നും തടസ്സം സൃഷ്ടിക്കുന്നില്ലെന്ന് പരിശോധിക്കുക
- Inspector കമാൻഡ് സിന്റാക്സ് ശരിയാണെന്ന് ഉറപ്പാക്കുക

## അസൈൻമെന്റ്

നിങ്ങളുടെ സെർവറിലേക്ക് ഒരു പ്രാദേശിക ടൂൾ ചേർത്ത് പല ഇൻപുട്ടുകൾ ഉപയോഗിച്ച് പരിശോധിക്കുക. നിങ്ങൾ
ബാഹ്യ API വിളിക്കാൻ തീരുമാനിച്ചാൽ, സെൻസിറ്റീവ് ഡാറ്റ അയക്കുന്നത് ഒഴിവാക്കുകയും അതിന്റെ
പ്രതികരണത്തെ വിശ്വസിക്കാനാകാത്തതായി കണക്കാക്കുകയും ചെയ്യുക.
## പരിഹാരം

[പരിഹാരം](./solution/README.md) പ്രവർത്തിക്കുന്ന കോഡോടുകൂടിയ ഒരു സാധ്യതയുള്ള പരിഹാരം ഇതാ.

## പ്രധാന കാര്യങ്ങൾ

ഈ അധ്യായത്തിലെ പ്രധാന കാര്യങ്ങൾ ഇവയാണ്:

- പ്രാദേശിക MCP സെർവറുകൾക്ക് ശുപാർശ ചെയ്യുന്ന സംവിധാനമാണ് stdio ട്രാൻസ്‌പോർട്ട്.
- സ്റ്റാൻഡേർഡ് ഇൻപുട്ട്, ഔട്ട്പുട്ട് സ്ട്രീമുകൾ ഉപയോഗിച്ച് MCP സെർവറുകൾക്കും ക്ലയന്റുകൾക്കും ഇടയിൽ സുഗമമായ ആശയവിനിമയം stdio ട്രാൻസ്‌പോർട്ട് സാധ്യമാക്കുന്നു.
- stdio സെർവറുകൾ നേരിട്ട് ഉപയോഗിക്കാൻ Inspector-ഉം Visual Studio Code-ഉം ഉപയോഗിക്കാം; അതിനാൽ ഡീബഗ്ഗിങ്ങും സംയോജനവും ലളിതമാണ്.

## നിങ്ങളുടെ ധാരണ പരിശോധിക്കുക

stdio സെർവർ ഡയഗ്നോസ്റ്റിക് ലോഗുകൾ എവിടെയാണ് എഴുതേണ്ടത്? stderr ഉപയോഗിക്കുക; stdout
ക്ലയന്റിലേക്കുള്ള MCP സന്ദേശങ്ങൾ വഹിക്കുന്നു.

## ഉദാഹരണങ്ങൾ 

- [Java കാൽക്കുലേറ്റർ](../samples/java/calculator/README.md)
- [.NET കാൽക്കുലേറ്റർ](../../../../03-GettingStarted/samples/csharp)
- [JavaScript കാൽക്കുലേറ്റർ](../samples/javascript/README.md)
- [TypeScript കാൽക്കുലേറ്റർ](../samples/typescript/README.md)
- [Python കാൽക്കുലേറ്റർ](../../../../03-GettingStarted/samples/python) 

## അടുത്തത്

stdio ട്രാൻസ്‌പോർട്ടുള്ള MCP സെർവറുകൾ നിർമ്മിക്കാൻ പഠിച്ചുകഴിഞ്ഞാൽ, കൂടുതൽ വിപുലമായ വിഷയങ്ങൾ പരിശോധിക്കാം:

- **അടുത്തത്**: [MCP-യോടുകൂടിയ HTTP സ്ട്രീമിങ് (Streamable HTTP)](../06-http-streaming/README.md) - റിമോട്ട് സെർവറുകൾക്കുള്ള മറ്റൊരു പിന്തുണയുള്ള ട്രാൻസ്‌പോർട്ട് സംവിധാനത്തെക്കുറിച്ച് പഠിക്കുക
- **വിപുലമായത്**: [MCP സുരക്ഷാ മികച്ച രീതികൾ](../../02-Security/README.md) - നിങ്ങളുടെ MCP സെർവറുകളിൽ സുരക്ഷ നടപ്പാക്കുക
- **പ്രൊഡക്ഷൻ**: [ഡിപ്ലോയ്‌മെന്റ് തന്ത്രങ്ങൾ](../09-deployment/README.md) - പ്രൊഡക്ഷൻ ഉപയോഗത്തിനായി നിങ്ങളുടെ സെർവറുകൾ ഡിപ്ലോയ് ചെയ്യുക

## കൂടുതൽ വിഭവങ്ങൾ

- [SSE](https://developer.mozilla.org/en-US/docs/Web/API/Server-sent_events)
- [MCP Specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/) - നിലവിലെ സ്പെസിഫിക്കേഷൻ
- [MCP SDK ഡോക്യുമെന്റേഷൻ](https://github.com/modelcontextprotocol) - എല്ലാ ഭാഷകൾക്കുമുള്ള SDK റഫറൻസുകൾ
- [കമ്മ്യൂണിറ്റി ഉദാഹരണങ്ങൾ](../../06-CommunityContributions/README.md) - കമ്മ്യൂണിറ്റിയിൽ നിന്നുള്ള കൂടുതൽ സെർവർ ഉദാഹരണങ്ങൾ

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**അറിയിപ്പ്**:
ഈ രേഖ AI പരിഭാഷാ സേവനം [Co-op Translator](https://github.com/Azure/co-op-translator) ഉപയോഗിച്ച് പരിഭാഷപ്പെടുത്തിയതാണ്. ഞങ്ങൾ കൃത്യതയ്ക്കായി ശ്രമിക്കുന്നുവെങ്കിലും, ഓട്ടോമേറ്റഡ് പരിഭാഷകളിൽ പിഴവുകൾ അല്ലെങ്കിൽ തെറ്റായ വിവരങ്ങൾ ഉണ്ടാകാൻ സാധ്യതയുണ്ട്. അതിന്റെ സ്വാഭാവിക ഭാഷയിലുള്ള അസൽ രേഖയാണ് പ്രാമാണികമായ ഉറവിടമായി പരിഗണിക്കേണ്ടത്. നിർണായകമായ വിവരങ്ങൾക്ക്, പ്രൊഫഷണൽ മനുഷ്യ പരിഭാഷ ശുപാർശ ചെയ്യുന്നു. ഈ പരിഭാഷ ഉപയോഗിച്ച് ഉണ്ടാകുന്ന തെറ്റിദ്ധാരണകൾ അല്ലെങ്കിൽ തെറ്റായ വ്യാഖ്യാനങ്ങൾക്കായി ഞങ്ങൾ ഉത്തരവാദികളല്ല.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->