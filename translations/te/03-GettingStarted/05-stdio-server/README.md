# stdio ట్రాన్స్‌పోర్ట్‌తో MCP సర్వర్

ఈ పాఠం లక్ష్యంగా చేసుకున్నది [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**స్థాయి:** ప్రారంభ స్థాయి. **అంచనా సమయం:** సెటప్ సమయం మినహాయించి 45–90 నిమిషాలు.
**ముందస్తు అవసరం:** [మీ మొదటి సర్వర్](../01-first-server/README.md).

**నేర్చుకునే క్రమం:** [మునుపటి: VS Code](../04-vscode/README.md) |
[తదుపరి: Streamable HTTP](../06-http-streaming/README.md).

ఒక క్లయింట్ స్థానిక సర్వర్ ప్రాసెస్‌ను ప్రారంభించినప్పుడు **stdio** ను ఉపయోగించండి. విడిగా హోస్ట్ చేసిన సర్వర్‌కు ప్రామాణీకరణతో పాటు
**Streamable HTTP** ను ఉపయోగించండి
మరియు HTTP భద్రతా నియంత్రణలు. ఈ రెండు ట్రాన్స్‌పోర్ట్‌లలో ఏదీ అన్ని సందర్భాల్లో మరింత సురక్షితమైనది
లేదా వేగవంతమైనది కాదు; మీ డిప్లాయ్‌మెంట్ పరిధికి తగినదాన్ని ఎంచుకోండి.

stdio ట్రాన్స్‌పోర్ట్ MCP సందేశాలను చైల్డ్ ప్రాసెస్ యొక్క ప్రామాణిక
ఇన్‌పుట్, అవుట్‌పుట్ ద్వారా పంపిస్తుంది. పాత HTTP+SSE ట్రాన్స్‌పోర్ట్ నిలిపివేయబడింది; అయితే దాని వల్ల
ప్రస్తుత Streamable HTTPలోని SSE ప్రతిస్పందనలు నిలిపివేయబడవు.

## సారాంశం

stdio ట్రాన్స్‌పోర్ట్‌ను ఉపయోగించి MCP సర్వర్‌లను ఎలా నిర్మించాలో, ఎలా వినియోగించాలో ఈ పాఠంలో తెలుసుకుంటారు.

## నేర్చుకునే లక్ష్యాలు

ఈ పాఠం ముగిసే సమయానికి, మీరు చేయగలిగేవి:

- stdio ట్రాన్స్‌పోర్ట్‌ను ఉపయోగించి MCP సర్వర్‌ను నిర్మించడం.
- Inspectorను ఉపయోగించి MCP సర్వర్‌ను డీబగ్ చేయడం.
- Visual Studio Codeను ఉపయోగించి MCP సర్వర్‌ను వినియోగించడం.
- క్లయింట్ నిర్వహించే స్థానిక ప్రాసెస్‌కు stdioను, హోస్ట్ చేసిన సర్వర్‌కు HTTPను ఎంచుకోవడం.


## stdio ట్రాన్స్‌పోర్ట్ - ఇది ఎలా పనిచేస్తుంది

MCP Specificationలోని రెండు ప్రామాణిక ట్రాన్స్‌పోర్ట్‌లలో stdio ట్రాన్స్‌పోర్ట్ ఒకటి
`2026-07-28`. ఇది ఇలా పనిచేస్తుంది:

- **సరళమైన కమ్యూనికేషన్**: సర్వర్ ప్రామాణిక ఇన్‌పుట్ నుండి JSON-RPC సందేశాలను చదువుతుంది (`stdin`) మరియు ప్రామాణిక అవుట్‌పుట్‌కు సందేశాలను పంపుతుంది (`stdout`).
- **ప్రాసెస్ ఆధారితం**: క్లయింట్ MCP సర్వర్‌ను సబ్‌ప్రాసెస్‌గా ప్రారంభిస్తుంది.
- **సందేశాల ఆకృతి**: సందేశాలు ఒక్కొక్క JSON-RPC అభ్యర్థన, నోటిఫికేషన్ లేదా ప్రతిస్పందనగా ఉంటాయి; అవి కొత్త పంక్తులతో వేరు చేయబడతాయి.
- **లాగింగ్**: సర్వర్ UTF-8 స్ట్రింగ్‌లను ప్రామాణిక ఎర్రర్‌కు రాయవచ్చు (`stderr`) లాగింగ్ అవసరాల కోసం.

### ముఖ్యమైన అవసరాలు:
- సందేశాలు కొత్త పంక్తులతో వేరు చేయబడాలి; వాటిలో అంతర్గత కొత్త పంక్తులు ఉండకూడదు
- చెల్లుబాటు అయ్యే MCP సందేశం కానిదాన్ని సర్వర్ `stdout` కు రాయకూడదు
- చెల్లుబాటు అయ్యే MCP సందేశం కానిదాన్ని క్లయింట్ సర్వర్ యొక్క `stdin` కు రాయకూడదు

### TypeScript

ఈ [TypeScript ఉదాహరణ](#typescript-stdio-server-example) పాత హ్యాండ్‌షేక్ కనెక్షన్‌కు బదులుగా ఆధునిక
సర్వింగ్ ఎంట్రీని ఉపయోగిస్తుంది.

### Python

ఈ [Python ల్యాబ్](#step-1-create-a-basic-stdio-server) ను సృష్టించి `MCPServer`
(అనే దాన్ని `FastMCP` SDK 1.xలో)గా నమోదు చేస్తుంది; డెకరేటర్‌లతో టూల్స్‌ను నమోదు చేసి,
stdio ట్రాన్స్‌పోర్ట్‌ను ప్రారంభిస్తుంది `server.run(transport="stdio")`.

### .NET

ఈ భాగం ట్రాన్స్‌పోర్ట్‌ను కాన్ఫిగర్ చేస్తుంది; దిగువన ఉన్న పూర్తి ఉదాహరణలో
క్లాస్‌ను కూడా `Tools` నిర్వచించారు.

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

పాత HTTP+SSE ట్రాన్స్‌పోర్ట్‌ను ఉపయోగించే సర్వర్‌లకు భిన్నంగా, stdio సర్వర్‌లు:

- వెబ్ సర్వర్ సెటప్ లేదా HTTP ఎండ్‌పాయింట్‌లు అవసరం ఉండవు
- క్లయింట్ ద్వారా సబ్‌ప్రాసెస్‌లుగా ప్రారంభించబడతాయి
- stdin/stdout స్ట్రీమ్‌ల ద్వారా కమ్యూనికేట్ చేస్తాయి
- అమలు చేయడం, డీబగ్ చేయడం సులభం

## అభ్యాసం: stdio సర్వర్‌ను సృష్టించడం

మన సర్వర్‌ను సృష్టించడానికి, రెండు విషయాలను గుర్తుంచుకోవాలి:

- క్లయింట్ సర్వర్‌ను సబ్‌ప్రాసెస్‌గా ప్రారంభించి, stdin/stdout ద్వారా దానితో కమ్యూనికేట్ చేస్తుంది; అందువల్ల వెబ్ సర్వర్ లేదా HTTP ఎండ్‌పాయింట్‌లు అవసరం లేదు.
- stdoutను JSON-RPC సందేశాల కోసం మాత్రమే ఉపయోగించాలి; కాబట్టి అన్ని లాగ్‌లను stderrకు రాయాలి.

## ల్యాబ్: సరళమైన MCP stdio సర్వర్‌ను సృష్టించడం

ఈ ల్యాబ్‌లో, MCP క్లయింట్ పిలవగల టూల్స్‌తో స్థానిక stdio సర్వర్‌ను సృష్టించండి.

### ముందస్తు అవసరాలు

- Python 3.10 లేదా తదుపరి వెర్షన్
- MCP Python SDK: `pip install "mcp[cli]>=2.3.0,<3"`
- అసింక్ ప్రోగ్రామింగ్‌పై ప్రాథమిక అవగాహన

## నిలిపివేసిన SSE విధానంతో పోలిస్తే ముఖ్యమైన తేడాలు

ఇక్కడ నిలిపివేసిన విధానం అంటే పాత HTTP+SSE ట్రాన్స్‌పోర్ట్;
Streamable HTTP ఉపయోగించే SSE ప్రతిస్పందన ఆకృతి కాదు.

**stdio ట్రాన్స్‌పోర్ట్ (ప్రస్తుత ప్రామాణికం):**

- సరళమైన సబ్‌ప్రాసెస్ నమూనా - క్లయింట్ సర్వర్‌ను చైల్డ్ ప్రాసెస్‌గా ప్రారంభిస్తుంది
- stdin/stdout ద్వారా JSON-RPC సందేశాలతో కమ్యూనికేషన్
- HTTP సర్వర్ సెటప్ అవసరం లేదు
- స్థానిక సర్వర్ ప్రాసెస్ కోసం నెట్‌వర్క్ లిసెనర్ అవసరం లేదు
- డీబగ్గింగ్, అభివృద్ధి సులభం

**HTTP+SSE ట్రాన్స్‌పోర్ట్** (దీన్ని నిలిపివేసినది
[MCP 2025-03-26 నుంచి](https://modelcontextprotocol.io/specification/2025-03-26/basic/transports#backwards-compatibility)):

- SSE ఎండ్‌పాయింట్‌లతో HTTP సర్వర్ అవసరం
- వెబ్ సర్వర్ మౌలిక సదుపాయాలతో మరింత క్లిష్టమైన సెటప్
- HTTP ఎండ్‌పాయింట్‌ల కోసం అదనపు భద్రతా అంశాలు
- వెబ్ ఆధారిత సందర్భాల్లో ఇప్పుడు దీని స్థానంలో Streamable HTTP ఉంది

### stdio ట్రాన్స్‌పోర్ట్‌తో సర్వర్‌ను సృష్టించడం

మన stdio సర్వర్‌ను సృష్టించడానికి, మనం చేయాల్సినవి:

1. **అవసరమైన లైబ్రరీలను దిగుమతి చేయండి** - మనకు MCP సర్వర్ భాగాలు, stdio ట్రాన్స్‌పోర్ట్ అవసరం
2. **సర్వర్ ఇన్‌స్టెన్స్‌ను సృష్టించండి** - సర్వర్ సామర్థ్యాలను నిర్వచించండి
3. **టూల్స్‌ను నిర్వచించండి** - అందుబాటులో ఉంచాలనుకునే కార్యాచరణను జోడించండి
4. **ట్రాన్స్‌పోర్ట్‌ను సెటప్ చేయండి** - stdio కమ్యూనికేషన్‌ను కాన్ఫిగర్ చేయండి
5. **సర్వర్‌ను నడపండి** - సర్వర్‌ను ప్రారంభించి సందేశాలను నిర్వహించండి

దీన్ని దశలవారీగా నిర్మిద్దాం:

### దశ 1: ప్రాథమిక stdio సర్వర్‌ను సృష్టించండి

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

### దశ 2: మరిన్ని టూల్స్‌ను జోడించండి

ఈ ఫంక్షన్‌లను `server.py` కు ముందు `if __name__ == "__main__"`
బ్లాక్‌లో జోడించండి. లేకపోతే, అవి నమోదు కాకముందే సర్వర్ ప్రారంభమవుతుంది.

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

### దశ 3: సర్వర్‌ను నడపడం

కోడ్‌ను `server.py` గా సేవ్ చేసి, కమాండ్ లైన్ నుంచి నడపండి:

```bash
python server.py
```

సర్వర్ ప్రారంభమై stdin నుంచి ఇన్‌పుట్ కోసం వేచి ఉంటుంది. ఇది stdio ట్రాన్స్‌పోర్ట్ ద్వారా JSON-RPC సందేశాలను ఉపయోగించి కమ్యూనికేట్ చేస్తుంది.

### దశ 4: Inspectorతో పరీక్షించడం

MCP Inspectorను ఉపయోగించి మీ సర్వర్‌ను పరీక్షించవచ్చు:

1. Inspectorను ప్రారంభించండి: `npx @modelcontextprotocol/inspector@2.18.0 python server.py`
2. ను ఎంచుకోండి **ఆధునిక** ప్రోటోకాల్ దశను ఎంచుకుని, మీ సర్వర్‌కు కనెక్ట్ చేయండి
3. మీరు సృష్టించిన టూల్స్‌ను పరీక్షించండి

## మీ stdio సర్వర్‌ను డీబగ్ చేయడం

### MCP Inspectorను ఉపయోగించడం

MCP సర్వర్‌లను డీబగ్ చేయడానికి, పరీక్షించడానికి MCP Inspector ఒక విలువైన సాధనం. మీ stdio సర్వర్‌తో దీన్ని ఇలా ఉపయోగించండి:

1. **Inspectorను నడపండి**:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0 python server.py
   ```

2. **ఆధునిక ప్రోటోకాల్ మోడ్‌ను ఎంచుకుని కనెక్ట్ చేయండి**, ఆపై మీ సర్వర్‌ను పరీక్షించండి:
   - సర్వర్ సామర్థ్యాలను చూడండి
   - వేర్వేరు పారామీటర్‌లతో టూల్స్‌ను పరీక్షించండి
   - JSON-RPC సందేశాలను పర్యవేక్షించండి
   - కనెక్షన్ సమస్యలను డీబగ్ చేయండి

మీ npm రిజిస్ట్రీలో Inspector 2.18.0 అందుబాటులో లేకపోతే,
[CLI సోర్స్-బిల్డ్ ప్రత్యామ్నాయాన్ని](../13-mcp-inspector/README.md#installation).

### చూడండి

Inspector తన సొంత సర్వర్ ప్రాసెస్‌ను ప్రారంభిస్తుంది. VS Codeలో వేరే డీబగ్ లాంచ్
మరో ప్రాసెస్‌ను ప్రారంభిస్తుంది; అందువల్ల దాని బ్రేక్‌పాయింట్‌లు Inspector సర్వర్‌ను
పర్యవేక్షించలేవు. stderr లాగ్‌లను ఉపయోగించండి లేదా క్లయింట్ ప్రారంభించిన
ప్రాసెస్‌కు డీబగ్గర్‌ను అటాచ్ చేయండి.

### సాధారణ డీబగ్గింగ్ చిట్కాలు

- లాగింగ్ కోసం `stderr` ను ఉపయోగించండి - `stdout` MCP సందేశాల కోసం కేటాయించబడినందున దానికి ఎప్పుడూ రాయకండి
- అన్ని JSON-RPC సందేశాలు కొత్త పంక్తులతో వేరు చేయబడ్డాయని నిర్ధారించండి
- సంక్లిష్ట కార్యాచరణను జోడించే ముందు, సరళమైన టూల్స్‌తో పరీక్షించండి
- సందేశాల ఆకృతులను ధృవీకరించడానికి Inspectorను ఉపయోగించండి

<!-- markdownlint-disable-next-line MD033 -->
<a id="consuming-your-stdio-server-in-vs-code"></a>

## మీ stdio సర్వర్‌ను Claude Desktopకు కనెక్ట్ చేయండి

మీ MCP stdio సర్వర్‌ను నిర్మించిన తర్వాత, దాన్ని Claude Desktopకు వేరే హోస్ట్‌గా
కనెక్ట్ చేయవచ్చు; అయితే దాని MCP క్లయింట్ సర్వర్ ప్రోటోకాల్ వెర్షన్‌కు మద్దతు ఇవ్వాలి.
Copilotతో VS Code కోసం,
[VS Code పాఠాన్ని](../04-vscode/README.md) అనుసరించండి.

### కాన్ఫిగరేషన్

1. **MCP సర్వర్ ఎంట్రీని జోడించండి** కు `%APPDATA%\Claude\claude_desktop_config.json`
   (Windows) లేదా `~/Library/Application Support/Claude/claude_desktop_config.json`
   (Mac)లో. ఫైల్ లేకపోతే సృష్టించండి; ఇప్పటికే ఉన్న ఎంట్రీలను అలాగే ఉంచండి.
   ఉదాహరణ మార్గం స్థానంలో మీ సర్వర్‌కు సంపూర్ణ మార్గాన్ని ఇవ్వండి:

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

   ను `command` గా సెట్ చేయండి; ఆ వాతావరణంలోనే మీరు
   సర్వర్ డిపెండెన్సీలను ఇన్‌స్టాల్ చేసి ఉండాలి. Windows మార్గాల్లోని బ్యాక్‌స్లాష్‌లను
   లా ఎస్కేప్ చేయండి `\\` JSONలో.

2. **Claudeను మళ్లీ ప్రారంభించండి**: కొత్త సర్వర్ కాన్ఫిగరేషన్‌ను లోడ్ చేయడానికి Claudeను మూసి మళ్లీ తెరవండి.

3. **కనెక్షన్‌ను పరీక్షించండి**: Claudeతో సంభాషణ ప్రారంభించి, మీ సర్వర్ టూల్స్‌ను ఉపయోగించి చూడండి:
   - "గ్రీటింగ్ టూల్‌ను ఉపయోగించి నాకు శుభాకాంక్షలు చెబుతారా?"
   - "15 మరియు 27 మొత్తాన్ని లెక్కించండి"
   - "సర్వర్ సమాచారం ఏమిటి?"

### TypeScript stdio సర్వర్ ఉదాహరణ

రిపాజిటరీలో ఉన్న [TypeScript పరిష్కారం](solution/typescript/README.md) ఈ నాలుగు టూల్స్‌ను అమలు చేస్తుంది. దాని పూర్తి ఎంట్రీ పాయింట్ ఇలా ఉంది:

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

### .NET stdio సర్వర్ ఉదాహరణ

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

## సారాంశం

ఈ నవీకరించిన పాఠంలో, మీరు నేర్చుకున్నవి:

- ప్రస్తుత **stdio ట్రాన్స్‌పోర్ట్‌ను ఉపయోగించి స్థానిక MCP సర్వర్‌లను నిర్మించడం**
- నిలిపివేసిన HTTP+SSE ట్రాన్స్‌పోర్ట్‌ను stdio, Streamable HTTPల నుంచి వేరు చేయడం
- MCP క్లయింట్లు పిలవగల టూల్స్‌ను సృష్టించడం
- MCP Inspectorను ఉపయోగించి మీ సర్వర్‌ను డీబగ్ చేయడం
- మీ stdio సర్వర్‌ను VS Code, Claudeతో ஒருங்கிணைத்தல்

స్థానిక చైల్డ్ ప్రాసెస్ కోసం HTTP లిసెనర్‌ను తెరవాల్సిన అవసరాన్ని stdio తొలగిస్తుంది. అయితే ఇది
అధీకరణ, సురక్షితమైన టూల్ రూపకల్పన లేదా రిమోట్ డిప్లాయ్‌మెంట్‌ల కోసం ఆధునిక HTTP ట్రాన్స్‌పోర్ట్‌కు
ప్రత్యామ్నాయం కాదు.


## అభ్యాసం: మీ stdio సర్వర్‌ను పరీక్షించడం

ఇప్పుడు మీ stdio సర్వర్‌ను నిర్మించారు కాబట్టి, అది సరిగ్గా పనిచేస్తుందో లేదో పరీక్షిద్దాం.

### ముందస్తు అవసరాలు

1. Inspector 2.18.0 కోసం Node.js, npm అందుబాటులో ఉండాలి.
2. మీ సర్వర్ కోడ్‌ను ఇలా సేవ్ చేయండి `server.py`.

### Inspectorతో పరీక్షించడం

1. **మీ సర్వర్‌తో Inspectorను ప్రారంభించండి**:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0 python server.py
   ```

2. **వెబ్ ఇంటర్‌ఫేస్‌ను తెరిచి**, ఆధునిక ప్రోటోకాల్ మోడ్‌ను ఎంచుకుని కనెక్ట్ చేయండి.

3. **టూల్స్‌ను పరీక్షించండి**: 
   - వేర్వేరు పేర్లతో `get_greeting` టూల్‌ను ప్రయత్నించండి
   - వివిధ సంఖ్యలతో `calculate_sum` టూల్‌ను పరీక్షించండి
   - సర్వర్ మెటాడేటాను చూడటానికి `get_server_info` టూల్‌ను పిలవండి

4. **కమ్యూనికేషన్‌ను పర్యవేక్షించండి**: క్లయింట్, సర్వర్ మధ్య మార్పిడి అవుతున్న JSON-RPC సందేశాలను Inspector చూపిస్తుంది.

### మీరు చూడవలసినవి

మీ సర్వర్ సరిగ్గా ప్రారంభమైనప్పుడు, ఇవి కనిపించాలి:
- Inspectorలో జాబితా చేసిన సర్వర్ సామర్థ్యాలు
- పరీక్షించడానికి అందుబాటులో ఉన్న టూల్స్
- విజయవంతమైన JSON-RPC సందేశ మార్పిడులు
- ఇంటర్‌ఫేస్‌లో చూపించే టూల్ ప్రతిస్పందనలు

### సాధారణ సమస్యలు, పరిష్కారాలు

**సర్వర్ ప్రారంభం కావడం లేదు:**
- అన్ని డిపెండెన్సీలు ఇన్‌స్టాల్ అయ్యాయో లేదో తనిఖీ చేయండి: `pip install "mcp[cli]>=2.3.0,<3"`
- Python సింటాక్స్, ఇండెంటేషన్‌ను ధృవీకరించండి
- కన్సోల్‌లో ఎర్రర్ సందేశాలు ఉన్నాయేమో చూడండి

**టూల్స్ కనిపించడం లేదు:**
- డెకరేటర్‌లు ఉన్నాయో లేదో నిర్ధారించండి `@server.tool()` డెకరేటర్‌లు జోడించబడ్డాయని
- ටూల్ ఫంక్షన్‌లు `main()`
- కు ముందుగా నిర్వచించబడ్డాయో లేదో తనిఖీ చేయండి

**కనెక్షన్ సమస్యలు:**
- సర్వర్ stdio ట్రాన్స్‌పోర్ట్‌ను సరిగ్గా ఉపయోగిస్తోందని నిర్ధారించండి
- ఇతర ప్రాసెస్‌లు జోక్యం చేసుకోవడం లేదని తనిఖీ చేయండి
- Inspector కమాండ్ సింటాక్స్‌ను ధృవీకరించండి

## అసైన్‌మెంట్

మీ సర్వర్‌కు స్థానిక టూల్‌ను జోడించి, అనేక ఇన్‌పుట్‌లతో పరీక్షించండి. మీరు
బాహ్య APIని పిలవాలని ఎంచుకుంటే, సున్నితమైన డేటాను పంపకుండా ఉండండి; దాని
ప్రతిస్పందనను విశ్వసించరానిదిగా పరిగణించండి.
## పరిష్కారం

[పరిష్కారం](./solution/README.md) పనిచేసే కోడ్‌తో కూడిన ఒక సాధ్యమైన పరిష్కారం ఇక్కడ ఉంది.

## ముఖ్యాంశాలు

ఈ అధ్యాయం నుంచి గుర్తుంచుకోవాల్సిన ముఖ్యాంశాలు ఇవి:

- స్థానిక MCP సర్వర్‌ల కోసం stdio ట్రాన్స్‌పోర్ట్ సిఫార్సు చేయబడిన విధానం.
- stdio ట్రాన్స్‌పోర్ట్ ప్రామాణిక ఇన్‌పుట్, అవుట్‌పుట్ స్ట్రీమ్‌లను ఉపయోగించి MCP సర్వర్‌లు, క్లయింట్‌ల మధ్య నిరాటంక కమ్యూనికేషన్‌ను కల్పిస్తుంది.
- stdio సర్వర్‌లను నేరుగా వినియోగించడానికి Inspector, Visual Studio Code రెండింటినీ ఉపయోగించవచ్చు; దీంతో డీబగ్గింగ్, ఇంటిగ్రేషన్ సులభమవుతాయి.

## మీ అవగాహనను తనిఖీ చేసుకోండి

stdio సర్వర్ నిర్ధారణ లాగ్‌లను ఎక్కడ రాయాలి? stderrను ఉపయోగించండి; stdout
క్లయింట్‌కు MCP సందేశాలను పంపిస్తుంది.

## నమూనాలు 

- [Java Calculator](../samples/java/calculator/README.md)
- [.NET Calculator](../../../../03-GettingStarted/samples/csharp)
- [JavaScript Calculator](../samples/javascript/README.md)
- [TypeScript Calculator](../samples/typescript/README.md)
- [Python Calculator](../../../../03-GettingStarted/samples/python) 

## తదుపరి ఏమిటి

stdio ట్రాన్స్‌పోర్ట్‌తో MCP సర్వర్‌లను ఎలా నిర్మించాలో ఇప్పుడు నేర్చుకున్నారు; తదుపరి మరింత అధునాతన అంశాలను పరిశీలించవచ్చు:

- **తదుపరి**: [MCPతో HTTP స్ట్రీమింగ్ (Streamable HTTP)](../06-http-streaming/README.md) - రిమోట్ సర్వర్‌ల కోసం మద్దతు ఉన్న మరో ట్రాన్స్‌పోర్ట్ విధానం గురించి తెలుసుకోండి
- **అధునాతన**: [MCP భద్రతకు ఉత్తమ పద్ధతులు](../../02-Security/README.md) - మీ MCP సర్వర్‌లలో భద్రతను అమలు చేయండి
- **ప్రొడక్షన్**: [డిప్లాయ్‌మెంట్ వ్యూహాలు](../09-deployment/README.md) - మీ సర్వర్‌లను ప్రొడక్షన్ వినియోగం కోసం డిప్లాయ్ చేయండి

## అదనపు వనరులు

- [SSE](https://developer.mozilla.org/en-US/docs/Web/API/Server-sent_events)
- [MCP Specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/) - ప్రస్తుత స్పెసిఫికేషన్
- [MCP SDK డాక్యుమెంటేషన్](https://github.com/modelcontextprotocol) - అన్ని భాషల SDK సూచనలు
- [కమ్యూనిటీ ఉదాహరణలు](../../06-CommunityContributions/README.md) - కమ్యూనిటీ అందించిన మరిన్ని సర్వర్ ఉదాహరణలు

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->