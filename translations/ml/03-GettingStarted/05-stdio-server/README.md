# stdio ട്രാൻസ്‌പോർട്ടുള്ള MCP സെർവർ

ഈ പാഠം ലക്ഷ്യമിടുന്നത് [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**നില:** തുടക്കക്കാർ. **ആസൂത്രിത സമയം:** സജ്ജീകരണ സമയം ഒഴികെ 45–90 മിനിറ്റ്.
**മുൻവ്യവസ്ഥ:** [നിങ്ങളുടെ ആദ്യ സെർവർ](../01-first-server/README.md).

**പഠനയാത്ര:** [മുൻപത്തേത്: VS Code](../04-vscode/README.md) |
[അടുത്തത്: Streamable HTTP](../06-http-streaming/README.md).

ഉപയോഗിക്കുക **stdio** ഒരു ക്ലയന്റ് പ്രാദേശിക സെർവർ പ്രോസസ് ആരംഭിക്കുമ്പോൾ. ഒരു
**Streamable HTTP** ആധികാരികീകരണത്തോടെ, പ്രത്യേകം ഹോസ്റ്റ് ചെയ്ത സെർവറിനായി ഉപയോഗിക്കുക
കൂടാതെ HTTP സുരക്ഷാ നിയന്ത്രണങ്ങളും. ഈ രണ്ട് ട്രാൻസ്‌പോർട്ടുകളിലൊന്നും എല്ലായ്പ്പോഴും കൂടുതൽ സുരക്ഷിതമോ
വേഗതയേറിയതോ അല്ല; നിങ്ങളുടെ വിന്യാസപരിധിക്ക് അനുയോജ്യമായത് തിരഞ്ഞെടുക്കുക.

stdio ട്രാൻസ്‌പോർട്ട്, ചൈൽഡ് പ്രോസസിന്റെ സ്റ്റാൻഡേർഡ് ഇൻപുട്ടിലൂടെയും
ഔട്ട്‌പുട്ടിലൂടെയും MCP സന്ദേശങ്ങൾ കൈമാറുന്നു. ലെഗസി HTTP+SSE ട്രാൻസ്‌പോർട്ട് ഒഴിവാക്കിയതാണ്; അതുകൊണ്ട്
നിലവിലെ Streamable HTTP-യിലെ SSE പ്രതികരണങ്ങൾ ഒഴിവാക്കിയെന്നർത്ഥമില്ല.

## അവലോകനം

stdio ട്രാൻസ്‌പോർട്ട് ഉപയോഗിച്ച് MCP സെർവറുകൾ നിർമിക്കുന്നതും ഉപയോഗിക്കുന്നതും ഈ പാഠം വിശദീകരിക്കുന്നു.

## പഠനലക്ഷ്യങ്ങൾ

ഈ പാഠത്തിന്റെ അവസാനം, നിങ്ങൾക്ക് ചെയ്യാനാകുക:

- stdio ട്രാൻസ്‌പോർട്ട് ഉപയോഗിച്ച് MCP സെർവർ നിർമിക്കുക.
- Inspector ഉപയോഗിച്ച് MCP സെർവർ ഡീബഗ് ചെയ്യുക.
- Visual Studio Code ഉപയോഗിച്ച് MCP സെർവർ ഉപയോഗിക്കുക.
- ക്ലയന്റ് നിയന്ത്രിക്കുന്ന പ്രാദേശിക പ്രോസസിന് stdio-യും ഹോസ്റ്റ് ചെയ്ത സെർവറിന് HTTP-യും തിരഞ്ഞെടുക്കുക.


## stdio ട്രാൻസ്‌പോർട്ട് - പ്രവർത്തനരീതി

MCP Specification-ലെ രണ്ട് സ്റ്റാൻഡേർഡ് ട്രാൻസ്‌പോർട്ടുകളിൽ ഒന്നാണ് stdio ട്രാൻസ്‌പോർട്ട്
`2026-07-28`. ഇത് ഇങ്ങനെയാണ് പ്രവർത്തിക്കുന്നത്:

- **ലളിതമായ ആശയവിനിമയം**: സെർവർ സ്റ്റാൻഡേർഡ് ഇൻപുട്ടിൽ നിന്ന് JSON-RPC സന്ദേശങ്ങൾ വായിക്കുന്നു (`stdin`) കൂടാതെ സ്റ്റാൻഡേർഡ് ഔട്ട്‌പുട്ടിലേക്ക് സന്ദേശങ്ങൾ അയയ്ക്കുന്നു (`stdout`).
- **പ്രോസസ് അധിഷ്ഠിതം**: ക്ലയന്റ് MCP സെർവറിനെ ഒരു ഉപപ്രോസസായി ആരംഭിക്കുന്നു.
- **സന്ദേശ ഫോർമാറ്റ്**: സന്ദേശങ്ങൾ ഓരോന്നും JSON-RPC അഭ്യർത്ഥനകളോ അറിയിപ്പുകളോ പ്രതികരണങ്ങളോ ആണ്; അവ ന്യൂലൈൻ ഉപയോഗിച്ച് വേർതിരിച്ചിരിക്കുന്നു.
- **ലോഗിംഗ്**: സെർവറിന് UTF-8 സ്ട്രിങ്ങുകൾ സ്റ്റാൻഡേർഡ് പിശക് സ്ട്രീമിലേക്ക് എഴുതാം (`stderr`) ലോഗിംഗിനായി.

### പ്രധാന ആവശ്യകതകൾ:
- സന്ദേശങ്ങൾ ന്യൂലൈൻ ഉപയോഗിച്ച് വേർതിരിച്ചിരിക്കണം; അവയിൽ ഉൾച്ചേർത്ത ന്യൂലൈനുകൾ ഉണ്ടാകരുത്
- സെർവർ ഇതിലേക്ക് സാധുവായ MCP സന്ദേശമല്ലാത്ത ഒന്നും എഴുതരുത് `stdout` സാധുവായ MCP സന്ദേശമല്ലാത്തത്
- ക്ലയന്റ് സെർവറിന്റെ ഇതിലേക്ക് സാധുവായ MCP സന്ദേശമല്ലാത്ത ഒന്നും എഴുതരുത് `stdin` സാധുവായ MCP സന്ദേശമല്ലാത്തത്

### TypeScript

ഈ [TypeScript ഉദാഹരണം](#typescript-stdio-server-example) പഴയ ഹാൻഡ്‌ഷേക്ക് കണക്ഷനു പകരം ആധുനിക
സർവിംഗ് എൻട്രി ഉപയോഗിക്കുന്നു.

### Python

ഈ [Python ലാബ്](#step-1-create-a-basic-stdio-server) ഒരു `MCPServer`
(എന്ന് വിളിക്കുന്നതിനെ സൃഷ്ടിക്കുന്നു `FastMCP` SDK 1.x-ൽ)ഡെക്കറേറ്ററുകൾ ഉപയോഗിച്ച് ടൂളുകൾ രജിസ്റ്റർ ചെയ്യുകയും
stdio ട്രാൻസ്‌പോർട്ട് ഉപയോഗിച്ച് ആരംഭിക്കുകയും ചെയ്യുന്നു `server.run(transport="stdio")`.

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

ലെഗസി HTTP+SSE ട്രാൻസ്‌പോർട്ട് ഉപയോഗിക്കുന്ന സെർവറുകളിൽ നിന്ന് വ്യത്യസ്തമായി, stdio സെർവറുകൾ:

- വെബ് സെർവർ സജ്ജീകരണമോ HTTP എൻഡ്‌പോയിന്റുകളോ ആവശ്യമില്ല
- ക്ലയന്റ് ഉപപ്രോസസുകളായി ആരംഭിക്കുന്നു
- stdin/stdout സ്ട്രീമുകളിലൂടെ ആശയവിനിമയം നടത്തുന്നു
- നിർമിക്കാനും ഡീബഗ് ചെയ്യാനും എളുപ്പമാണ്

## പരിശീലനം: stdio സെർവർ സൃഷ്ടിക്കൽ

ഞങ്ങളുടെ സെർവർ സൃഷ്ടിക്കുമ്പോൾ, രണ്ട് കാര്യങ്ങൾ മനസ്സിൽ സൂക്ഷിക്കണം:

- ക്ലയന്റ് സെർവറിനെ ഉപപ്രോസസായി ആരംഭിച്ച് stdin വഴിയാണ് അതുമായി ആശയവിനിമയം നടത്തുന്നത്/stdout വഴിയും; അതിനാൽ വെബ് സെർവറോ HTTP എൻഡ്‌പോയിന്റുകളോ വേണ്ട.
- stdout JSON-RPC സന്ദേശങ്ങൾക്കായി മാത്രം മാറ്റിവച്ചിരിക്കുന്നു; അതിനാൽ എല്ലാ ലോഗിംഗും stderr-ലേക്ക് പോകണം.

## ലാബ്: ലളിതമായ MCP stdio സെർവർ സൃഷ്ടിക്കൽ

ഈ ലാബിൽ, ഒരു MCP ക്ലയന്റിന് വിളിക്കാവുന്ന ടൂളുകളുള്ള ഒരു പ്രാദേശിക stdio സെർവർ സൃഷ്ടിക്കുക.

### മുൻവ്യവസ്ഥകൾ

- Python 3.10 അല്ലെങ്കിൽ അതിന് ശേഷമുള്ള പതിപ്പ്
- MCP Python SDK: `pip install "mcp[cli]>=2.3.0,<3"`
- അസിങ്ക് പ്രോഗ്രാമിംഗിനെക്കുറിച്ചുള്ള അടിസ്ഥാന ധാരണ

## ഒഴിവാക്കിയ SSE സമീപനത്തിൽ നിന്നുള്ള പ്രധാന വ്യത്യാസങ്ങൾ

ഇവിടെ, ഒഴിവാക്കിയ സമീപനം എന്നത് ലെഗസി HTTP+SSE ട്രാൻസ്‌പോർട്ടിനെയാണ് സൂചിപ്പിക്കുന്നത്;
Streamable HTTP ഉപയോഗിക്കുന്ന SSE പ്രതികരണ ഫോർമാറ്റിനെയല്ല.

**stdio ട്രാൻസ്‌പോർട്ട് (നിലവിലെ സ്റ്റാൻഡേർഡ്):**

- ലളിതമായ ഉപപ്രോസസ് മാതൃക - ക്ലയന്റ് സെർവറിനെ ചൈൽഡ് പ്രോസസായി ആരംഭിക്കുന്നു
- stdin/stdout വഴി JSON-RPC സന്ദേശങ്ങൾ ഉപയോഗിച്ചുള്ള ആശയവിനിമയം
- HTTP സെർവർ സജ്ജീകരണം ആവശ്യമില്ല
- പ്രാദേശിക സെർവർ പ്രോസസിനായി നെറ്റ്‌വർക്ക് ലിസണർ വേണ്ട
- ഡീബഗിംഗും വികസനവും എളുപ്പം

**HTTP+SSE ട്രാൻസ്‌പോർട്ട്** (ഒഴിവാക്കിയത്
[MCP 2025-03-26 മുതൽ](https://modelcontextprotocol.io/specification/2025-03-26/basic/transports#backwards-compatibility)):

- SSE എൻഡ്‌പോയിന്റുകളുള്ള HTTP സെർവർ ആവശ്യമായിരുന്നു
- വെബ് സെർവർ ഇൻഫ്രാസ്ട്രക്ചറോടുകൂടിയ കൂടുതൽ സങ്കീർണ്ണമായ സജ്ജീകരണം
- HTTP എൻഡ്‌പോയിന്റുകൾക്കായുള്ള അധിക സുരക്ഷാ പരിഗണനകൾ
- വെബ് അധിഷ്ഠിത സാഹചര്യങ്ങളിൽ ഇപ്പോൾ Streamable HTTP ഇതിന് പകരമായി

### stdio ട്രാൻസ്‌പോർട്ടുള്ള സെർവർ സൃഷ്ടിക്കൽ

ഞങ്ങളുടെ stdio സെർവർ സൃഷ്ടിക്കാൻ, ചെയ്യേണ്ടത്:

1. **ആവശ്യമായ ലൈബ്രറികൾ ഇറക്കുമതി ചെയ്യുക** - MCP സെർവർ ഘടകങ്ങളും stdio ട്രാൻസ്‌പോർട്ടും ആവശ്യമാണ്
2. **ഒരു സെർവർ ഇൻസ്റ്റൻസ് സൃഷ്ടിക്കുക** - അതിന്റെ ശേഷികൾ ഉൾപ്പെടുത്തി സെർവർ നിർവചിക്കുക
3. **ടൂളുകൾ നിർവചിക്കുക** - പുറത്തേക്ക് ലഭ്യമാക്കേണ്ട പ്രവർത്തനങ്ങൾ ചേർക്കുക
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

ഈ ഫംഗ്ഷനുകൾ ചേർക്കുക `server.py` ന് മുമ്പ് `if __name__ == "__main__"`
ബ്ലോക്കിലേക്ക്. അല്ലാത്തപക്ഷം, അവ രജിസ്റ്റർ ചെയ്യുന്നതിന് മുമ്പ് സെർവർ ആരംഭിക്കും.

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

കോഡ് ഇങ്ങനെ സംരക്ഷിക്കുക `server.py` എന്ന്; തുടർന്ന് കമാൻഡ് ലൈനിൽ നിന്ന് പ്രവർത്തിപ്പിക്കുക:

```bash
python server.py
```

സെർവർ ആരംഭിച്ച് stdin-ൽ നിന്നുള്ള ഇൻപുട്ടിനായി കാത്തിരിക്കും. stdio ട്രാൻസ്‌പോർട്ടിലൂടെ JSON-RPC സന്ദേശങ്ങൾ ഉപയോഗിച്ചാണ് അത് ആശയവിനിമയം നടത്തുന്നത്.

### ഘട്ടം 4: Inspector ഉപയോഗിച്ച് പരീക്ഷിക്കൽ

MCP Inspector ഉപയോഗിച്ച് നിങ്ങളുടെ സെർവർ പരീക്ഷിക്കാം:

1. Inspector ആരംഭിക്കുക: `npx @modelcontextprotocol/inspector@2.18.0 python server.py`
2. തിരഞ്ഞെടുക്കുക **ആധുനിക** പ്രോട്ടോക്കോൾ കാലഘട്ടം; തുടർന്ന് നിങ്ങളുടെ സെർവറുമായി ബന്ധിപ്പിക്കുക
3. നിങ്ങൾ സൃഷ്ടിച്ച ടൂളുകൾ പരീക്ഷിക്കുക

## നിങ്ങളുടെ stdio സെർവർ ഡീബഗ് ചെയ്യൽ

### MCP Inspector ഉപയോഗിച്ച്

MCP സെർവറുകൾ ഡീബഗ് ചെയ്യാനും പരീക്ഷിക്കാനും MCP Inspector ഒരു പ്രയോജനകരമായ ടൂളാണ്. നിങ്ങളുടെ stdio സെർവറിനൊപ്പം ഇത് ഉപയോഗിക്കേണ്ടത് ഇങ്ങനെയാണ്:

1. **Inspector പ്രവർത്തിപ്പിക്കുക**:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0 python server.py
   ```

2. **ആധുനിക പ്രോട്ടോക്കോൾ മോഡ് തിരഞ്ഞെടുത്ത് ബന്ധിപ്പിക്കുക**, തുടർന്ന് നിങ്ങളുടെ സെർവർ പരീക്ഷിക്കുക:
   - സെർവർ ശേഷികൾ കാണുക
   - വ്യത്യസ്ത പാരാമീറ്ററുകളോടെ ടൂളുകൾ പരീക്ഷിക്കുക
   - JSON-RPC സന്ദേശങ്ങൾ നിരീക്ഷിക്കുക
   - കണക്ഷൻ പ്രശ്നങ്ങൾ ഡീബഗ് ചെയ്യുക

നിങ്ങളുടെ npm രജിസ്ട്രിയിൽ Inspector 2.18.0 ലഭ്യമല്ലെങ്കിൽ, കാണുക
[CLI സോഴ്‌സ്-ബിൽഡ് പകരമാർഗം](../13-mcp-inspector/README.md#installation).

### VS Code ഉപയോഗിച്ച്

Inspector സ്വന്തം സെർവർ പ്രോസസ് ആരംഭിക്കുന്നു. VS Code-ൽ നിന്നുള്ള വേറിട്ട ഡീബഗ് ലോഞ്ച്
മറ്റൊരു പ്രോസസ് ആരംഭിക്കുന്നതിനാൽ, അതിലെ ബ്രേക്ക്‌പോയിന്റുകൾ Inspector-ന്റെ
സെർവറിനെ നിരീക്ഷിക്കില്ല. stderr ലോഗുകൾ ഉപയോഗിക്കുകയോ ക്ലയന്റ് ആരംഭിച്ച
പ്രോസസിലേക്ക് ഡീബഗർ അറ്റാച്ച് ചെയ്യുകയോ ചെയ്യുക.

### സാധാരണ ഡീബഗിംഗ് നുറുങ്ങുകൾ

- ലോഗിംഗിനായി ഉപയോഗിക്കുക `stderr` ; MCP സന്ദേശങ്ങൾക്കായി മാറ്റിവച്ചിരിക്കുന്നതിനാൽ ഒരിക്കലും ഇതിലേക്ക് എഴുതരുത് `stdout` എന്ന് ഓർക്കുക
- എല്ലാ JSON-RPC സന്ദേശങ്ങളും ന്യൂലൈൻ ഉപയോഗിച്ച് വേർതിരിച്ചിട്ടുണ്ടെന്ന് ഉറപ്പാക്കുക
- സങ്കീർണ്ണമായ പ്രവർത്തനങ്ങൾ ചേർക്കുന്നതിന് മുമ്പ് ലളിതമായ ടൂളുകൾ ഉപയോഗിച്ച് പരീക്ഷിക്കുക
- സന്ദേശ ഫോർമാറ്റുകൾ പരിശോധിക്കാൻ Inspector ഉപയോഗിക്കുക

<!-- markdownlint-disable-next-line MD033 -->
<a id="consuming-your-stdio-server-in-vs-code"></a>

## നിങ്ങളുടെ stdio സെർവറിനെ Claude Desktop-ലേക്ക് ബന്ധിപ്പിക്കുക

നിങ്ങളുടെ MCP stdio സെർവർ നിർമ്മിച്ചുകഴിഞ്ഞാൽ, Claude Desktop-നെ
ഒരു പ്രത്യേക ഹോസ്റ്റായി ബന്ധിപ്പിക്കാം; അതിന്റെ MCP ക്ലയന്റ് സെർവറിന്റെ പ്രോട്ടോക്കോൾ പതിപ്പിനെ പിന്തുണയ്ക്കുന്നുവെങ്കിൽ.
Copilot ഉള്ള VS Code-നായി, പിന്തുടരുക
[VS Code പാഠം](../04-vscode/README.md) പകരം.

### ക്രമീകരണം

1. **ഒരു MCP സെർവർ എൻട്രി ചേർക്കുക** ഇതിലേക്ക് `%APPDATA%\Claude\claude_desktop_config.json`
   (Windows) അല്ലെങ്കിൽ `~/Library/Application Support/Claude/claude_desktop_config.json`
   (Mac)ൽ. ഫയൽ ഇല്ലെങ്കിൽ സൃഷ്ടിക്കുക; നിലവിലുള്ള എൻട്രികൾ നിലനിർത്തുക.
   ഉദാഹരണ പാതയ്ക്ക് പകരം നിങ്ങളുടെ സെർവറിലേക്കുള്ള സമ്പൂർണ്ണ പാത നൽകുക:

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

   സജ്ജമാക്കുക `command` നിങ്ങൾ സെർവറിന്റെ ഡിപൻഡൻസികൾ ഇൻസ്റ്റാൾ ചെയ്തിട്ടുള്ള പരിതസ്ഥിതിയിലെ Python എക്സിക്യൂട്ടബിളിലേക്ക്
   എന്ന്. Windows പാതകളിലെ ബാക്ക്‌സ്ലാഷുകൾ എസ്കേപ്പ് ചെയ്യുക
   ഇങ്ങനെ `\\` JSON-ൽ.

2. **Claude പുനരാരംഭിക്കുക**: പുതിയ സെർവർ ക്രമീകരണം ലോഡ് ചെയ്യാൻ Claude അടച്ച് വീണ്ടും തുറക്കുക.

3. **കണക്ഷൻ പരീക്ഷിക്കുക**: Claude-നൊപ്പം ഒരു സംഭാഷണം ആരംഭിച്ച് നിങ്ങളുടെ സെർവറിന്റെ ടൂളുകൾ ഉപയോഗിച്ച് നോക്കുക:
   - "greeting ടൂൾ ഉപയോഗിച്ച് എന്നെ അഭിവാദ്യം ചെയ്യാമോ?"
   - "15-ന്റെയും 27-ന്റെയും തുക കണക്കാക്കൂ"
   - "സെർവറിന്റെ വിവരം എന്താണ്?"

### TypeScript stdio സെർവർ ഉദാഹരണം

റിപ്പോസിറ്ററിയിൽ ഉൾപ്പെടുത്തിയിട്ടുള്ള [TypeScript പരിഹാരം](solution/typescript/README.md) ഈ നാല് ടൂളുകളും നടപ്പാക്കുന്നു. അതിന്റെ പൂർണ്ണ എൻട്രി പോയിന്റ് ഇതാണ്:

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
- നിങ്ങളുടെ stdio സെർവറിനെ VS Code, Claude എന്നിവയുമായി സംയോജിപ്പിക്കുക

ഒരു പ്രാദേശിക ചൈൽഡ് പ്രോസസിനായി HTTP ലിസണർ തുറക്കുന്നത് stdio ഒഴിവാക്കുന്നു. ഇത്
അംഗീകാരം, സുരക്ഷിതമായ ടൂൾ രൂപകൽപ്പന, അല്ലെങ്കിൽ
ദൂരസ്ഥ വിന്യാസങ്ങൾക്കുള്ള ആധുനിക HTTP ട്രാൻസ്‌പോർട്ട് എന്നിവയ്ക്ക് പകരമാകുന്നില്ല.


## പരിശീലനം: നിങ്ങളുടെ stdio സെർവർ പരീക്ഷിക്കൽ

നിങ്ങളുടെ stdio സെർവർ നിർമ്മിച്ചുകഴിഞ്ഞു; അത് ശരിയായി പ്രവർത്തിക്കുന്നുണ്ടെന്ന് ഉറപ്പാക്കാൻ ഇനി പരീക്ഷിക്കാം.

### മുൻവ്യവസ്ഥകൾ

1. Inspector 2.18.0-നായി Node.js-ഉം npm-ഉം ലഭ്യമാണെന്ന് ഉറപ്പാക്കുക.
2. നിങ്ങളുടെ സെർവർ കോഡ് ഇങ്ങനെ സംരക്ഷിക്കുക `server.py`.

### Inspector ഉപയോഗിച്ച് പരീക്ഷിക്കൽ

1. **നിങ്ങളുടെ സെർവറിനൊപ്പം Inspector ആരംഭിക്കുക**:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0 python server.py
   ```

2. **വെബ് ഇന്റർഫേസ് തുറക്കുക**, ആധുനിക പ്രോട്ടോക്കോൾ മോഡ് തിരഞ്ഞെടുത്ത് ബന്ധിപ്പിക്കുക.

3. **ടൂളുകൾ പരീക്ഷിക്കുക**: 
   - ഇത് പരീക്ഷിക്കുക `get_greeting` വ്യത്യസ്ത പേരുകളുള്ള ടൂൾ
   - ഇത് പരീക്ഷിക്കുക `calculate_sum` വിവിധ സംഖ്യകളുള്ള ടൂൾ
   - ഇത് വിളിക്കുക `get_server_info` സെർവർ മെറ്റാഡാറ്റ കാണാൻ ടൂൾ

4. **ആശയവിനിമയം നിരീക്ഷിക്കുക**: ക്ലയന്റിനും സെർവറിനുമിടയിൽ കൈമാറുന്ന JSON-RPC സന്ദേശങ്ങൾ Inspector കാണിക്കുന്നു.

### നിങ്ങൾ കാണേണ്ടത്

നിങ്ങളുടെ സെർവർ ശരിയായി ആരംഭിക്കുമ്പോൾ, നിങ്ങൾക്ക് കാണാനാകുക:
- Inspector-ൽ പട്ടികപ്പെടുത്തിയിരിക്കുന്ന സെർവർ ശേഷികൾ
- പരീക്ഷിക്കാനായി ലഭ്യമായ ടൂളുകൾ
- വിജയകരമായ JSON-RPC സന്ദേശ കൈമാറ്റങ്ങൾ
- ഇന്റർഫേസിൽ പ്രദർശിപ്പിക്കുന്ന ടൂൾ പ്രതികരണങ്ങൾ

### സാധാരണ പ്രശ്നങ്ങളും പരിഹാരങ്ങളും

**സെർവർ ആരംഭിക്കുന്നില്ല:**
- എല്ലാ ഡിപൻഡൻസികളും ഇൻസ്റ്റാൾ ചെയ്തിട്ടുണ്ടെന്ന് ഉറപ്പാക്കുക: `pip install "mcp[cli]>=2.3.0,<3"`
- Python സിന്റാക്സും ഇൻഡന്റേഷനും ശരിയാണെന്ന് പരിശോധിക്കുക
- കൺസോളിൽ പിശക് സന്ദേശങ്ങളുണ്ടോയെന്ന് നോക്കുക

**ടൂളുകൾ കാണുന്നില്ല:**
- ഡെക്കറേറ്ററുകൾ ഉണ്ടെന്ന് ഉറപ്പാക്കുക `@server.tool()` ഡെക്കറേറ്ററുകൾ നിലവിലുണ്ടെന്ന്
- ടൂൾ ഫംഗ്ഷനുകൾ ഇതിന് മുമ്പ് നിർവചിച്ചിട്ടുണ്ടോയെന്ന് പരിശോധിക്കുക `main()`
- സെർവർ ശരിയായി ക്രമീകരിച്ചിട്ടുണ്ടെന്ന് ഉറപ്പാക്കുക

**കണക്ഷൻ പ്രശ്നങ്ങൾ:**
- സെർവർ stdio ട്രാൻസ്‌പോർട്ട് ശരിയായി ഉപയോഗിക്കുന്നുണ്ടെന്ന് ഉറപ്പാക്കുക
- മറ്റ് പ്രോസസുകളൊന്നും തടസ്സപ്പെടുത്തുന്നില്ലെന്ന് പരിശോധിക്കുക
- Inspector കമാൻഡ് സിന്റാക്സ് ശരിയാണെന്ന് ഉറപ്പാക്കുക

## അസൈൻമെന്റ്

നിങ്ങളുടെ സെർവറിലേക്ക് ഒരു പ്രാദേശിക ടൂൾ ചേർത്ത് പല ഇൻപുട്ടുകൾ നൽകി പരീക്ഷിക്കുക. നിങ്ങൾ
ബാഹ്യ API വിളിക്കാൻ തീരുമാനിക്കുന്നുവെങ്കിൽ, സെൻസിറ്റീവ് ഡാറ്റ അയയ്ക്കുന്നത് ഒഴിവാക്കുകയും അതിന്റെ
പ്രതികരണം വിശ്വാസമില്ലാത്തതായി കണക്കാക്കുകയും ചെയ്യുക.
## പരിഹാരം

[പരിഹാരം](./solution/README.md) പ്രവർത്തിക്കുന്ന കോഡോടുകൂടിയ ഒരു സാധ്യമായ പരിഹാരം ഇതാ.

## പ്രധാന കാര്യങ്ങൾ

ഈ അധ്യായത്തിൽ നിന്നുള്ള പ്രധാന കാര്യങ്ങൾ ഇവയാണ്:

- പ്രാദേശിക MCP സെർവറുകൾക്കായി ശുപാർശ ചെയ്യുന്ന സംവിധാനമാണ് stdio ട്രാൻസ്‌പോർട്ട്.
- സ്റ്റാൻഡേർഡ് ഇൻപുട്ട്, ഔട്ട്‌പുട്ട് സ്ട്രീമുകൾ ഉപയോഗിച്ച് MCP സെർവറുകളും ക്ലയന്റുകളും തമ്മിൽ സുഗമമായ ആശയവിനിമയം stdio ട്രാൻസ്‌പോർട്ട് സാധ്യമാക്കുന്നു.
- stdio സെർവറുകൾ നേരിട്ട് ഉപയോഗിക്കാൻ Inspector-ഉം Visual Studio Code-ഉം ഉപയോഗിക്കാം; അതിനാൽ ഡീബഗിംഗും സംയോജനവും ലളിതമാണ്.

## നിങ്ങളുടെ അറിവ് പരിശോധിക്കുക

stdio സെർവർ ഡയഗ്നോസ്റ്റിക് ലോഗുകൾ എവിടെയാണ് എഴുതേണ്ടത്? stderr ഉപയോഗിക്കുക; stdout-ൽ
ക്ലയന്റിലേക്കുള്ള MCP സന്ദേശങ്ങളാണ് പോകുന്നത്.

## സാമ്പിളുകൾ 

- [Java കാൽക്കുലേറ്റർ](../samples/java/calculator/README.md)
- [.NET കാൽക്കുലേറ്റർ](../../../../03-GettingStarted/samples/csharp)
- [JavaScript കാൽക്കുലേറ്റർ](../samples/javascript/README.md)
- [TypeScript കാൽക്കുലേറ്റർ](../samples/typescript/README.md)
- [Python കാൽക്കുലേറ്റർ](../../../../03-GettingStarted/samples/python) 

## അടുത്തത് എന്ത്

stdio ട്രാൻസ്‌പോർട്ട് ഉപയോഗിച്ച് MCP സെർവറുകൾ നിർമ്മിക്കുന്നത് നിങ്ങൾ പഠിച്ചുകഴിഞ്ഞു; ഇനി കൂടുതൽ പുരോഗമിച്ച വിഷയങ്ങൾ പരിശോധിക്കാം:

- **അടുത്തത്**: [MCP-യോടുകൂടിയ HTTP സ്ട്രീമിംഗ് (Streamable HTTP)](../06-http-streaming/README.md) - ദൂരസ്ഥ സെർവറുകൾക്കായി പിന്തുണയ്ക്കുന്ന മറ്റൊരു ട്രാൻസ്‌പോർട്ട് സംവിധാനത്തെക്കുറിച്ച് പഠിക്കുക
- **പുരോഗമിച്ചവ**: [MCP സുരക്ഷയ്ക്കുള്ള മികച്ച രീതികൾ](../../02-Security/README.md) - നിങ്ങളുടെ MCP സെർവറുകളിൽ സുരക്ഷ നടപ്പാക്കുക
- **പ്രൊഡക്ഷൻ**: [വിന്യാസ തന്ത്രങ്ങൾ](../09-deployment/README.md) - പ്രൊഡക്ഷൻ ഉപയോഗത്തിനായി നിങ്ങളുടെ സെർവറുകൾ വിന്യസിക്കുക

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