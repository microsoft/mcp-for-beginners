# stdio ట్రాన్స్‌పోర్ట్‌తో MCP సర్వర్

ఈ పాఠం లక్ష్యంగా పెట్టుకున్నది [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**స్థాయి:** ప్రారంభ స్థాయి. **అంచనా సమయం:** సెటప్ సమయం మినహాయించి 45–90 నిమిషాలు.
**ముందస్తు అవసరం:** [మీ మొదటి సర్వర్](../01-first-server/README.md).

**క్రమం:** [మునుపటి: VS Code](../04-vscode/README.md) |
[తదుపరి: Streamable HTTP](../06-http-streaming/README.md).

ఒక క్లయింట్ స్థానిక సర్వర్ ప్రాసెస్‌ను ప్రారంభించినప్పుడు **stdio** ను ఉపయోగించండి. విడిగా హోస్ట్ చేసిన సర్వర్‌కు, ప్రామాణీకరణతో
**Streamable HTTP** ను ఉపయోగించండి
మరియు HTTP భద్రతా నియంత్రణలు. ఏ ట్రాన్స్‌పోర్ట్ కూడా అన్ని సందర్భాల్లో మరొకదానికంటే సురక్షితమైనది
లేదా వేగవంతమైనది కాదు; మీ డిప్లాయ్‌మెంట్ పరిమితులకు తగినదాన్ని ఎంచుకోండి.

stdio ట్రాన్స్‌పోర్ట్, చైల్డ్ ప్రాసెస్ యొక్క ప్రామాణిక
ఇన్‌పుట్ మరియు అవుట్‌పుట్ ద్వారా MCP సందేశాలను తీసుకెళ్తుంది. పాత HTTP+SSE ట్రాన్స్‌పోర్ట్ నిలిపివేయబడింది; అయితే ప్రస్తుత Streamable HTTPలోని
SSE ప్రతిస్పందనలు నిలిపివేయబడలేదు.

## సారాంశం

ఈ పాఠంలో stdio ట్రాన్స్‌పోర్ట్‌ను ఉపయోగించి MCP సర్వర్‌లను నిర్మించడం మరియు వాటిని వినియోగించడం గురించి తెలుసుకుంటారు.

## అభ్యాస లక్ష్యాలు

ఈ పాఠం ముగిసే సమయానికి, మీరు చేయగలిగేవి:

- stdio ట్రాన్స్‌పోర్ట్‌ను ఉపయోగించి MCP సర్వర్‌ను నిర్మించడం.
- Inspector ఉపయోగించి MCP సర్వర్‌ను డీబగ్ చేయడం.
- Visual Studio Code ఉపయోగించి MCP సర్వర్‌ను వినియోగించడం.
- క్లయింట్ నిర్వహించే స్థానిక ప్రాసెస్‌కు stdioను, హోస్ట్ చేసిన సర్వర్‌కు HTTPను ఎంచుకోవడం.


## stdio ట్రాన్స్‌పోర్ట్ - ఇది ఎలా పనిచేస్తుంది

stdio ట్రాన్స్‌పోర్ట్ అనేది MCP Specificationలోని రెండు ప్రామాణిక ట్రాన్స్‌పోర్ట్‌లలో ఒకటి
`2026-07-28`. ఇది ఇలా పనిచేస్తుంది:

- **సరళమైన కమ్యూనికేషన్**: సర్వర్ ప్రామాణిక ఇన్‌పుట్ నుంచి JSON-RPC సందేశాలను చదువుతుంది (`stdin`) మరియు ప్రామాణిక అవుట్‌పుట్‌కు సందేశాలను పంపుతుంది (`stdout`).
- **ప్రాసెస్ ఆధారితం**: క్లయింట్ MCP సర్వర్‌ను ఉపప్రాసెస్‌గా ప్రారంభిస్తుంది.
- **సందేశాల ఫార్మాట్**: సందేశాలు ఒక్కొక్కటిగా ఉండే JSON-RPC అభ్యర్థనలు, నోటిఫికేషన్‌లు లేదా ప్రతిస్పందనలు; వీటిని కొత్త లైన్లు వేరు చేస్తాయి.
- **లాగింగ్**: సర్వర్ UTF-8 స్ట్రింగ్‌లను ప్రామాణిక ఎర్రర్‌కు రాయవచ్చు (`stderr`) లాగింగ్ కోసం.

### ముఖ్యమైన అవసరాలు:
- సందేశాలను తప్పనిసరిగా కొత్త లైన్లతో వేరు చేయాలి; వాటిలో పొందుపరిచిన కొత్త లైన్లు ఉండకూడదు
- సర్వర్ దేనికీ రాయకూడదు `stdout` అది చెల్లుబాటు అయ్యే MCP సందేశం కాకపోతే
- క్లయింట్ సర్వర్ యొక్క దేనికీ రాయకూడదు `stdin` అది చెల్లుబాటు అయ్యే MCP సందేశం కాకపోతే

### TypeScript

ఈ [TypeScript ఉదాహరణ](#typescript-stdio-server-example) ఆధునిక
సర్వింగ్ ఎంట్రీని ఉపయోగిస్తుంది; పాత హ్యాండ్‌షేక్ కనెక్షన్‌ను కాదు.

### Python

ఈ [Python ల్యాబ్](#step-1-create-a-basic-stdio-server) ఒక `MCPServer`
(అని పిలువబడే దాన్ని సృష్టిస్తుంది `FastMCP` SDK 1.xలో)డెకరేటర్‌లతో టూల్‌లను నమోదు చేసి,
stdio ట్రాన్స్‌పోర్ట్‌ను ప్రారంభిస్తుంది `server.run(transport="stdio")`.

### .NET

ఈ భాగం ట్రాన్స్‌పోర్ట్‌ను కాన్ఫిగర్ చేస్తుంది; దిగువన ఉన్న పూర్తి ఉదాహరణలో
క్లాస్‌ను కూడా `Tools` నిర్వచిస్తుంది.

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

- వెబ్ సర్వర్ సెటప్ లేదా HTTP ఎండ్‌పాయింట్లు అవసరం లేదు
- క్లయింట్ ఉపప్రాసెస్‌లుగా ప్రారంభిస్తాయి
- stdin/stdout స్ట్రీమ్‌ల ద్వారా కమ్యూనికేట్ చేస్తాయి
- అమలు చేయడానికి, డీబగ్ చేయడానికి సులభంగా ఉంటాయి

## అభ్యాసం: stdio సర్వర్‌ను సృష్టించడం

మన సర్వర్‌ను సృష్టించడానికి, రెండు విషయాలను గుర్తుంచుకోవాలి:

- క్లయింట్ సర్వర్‌ను ఉపప్రాసెస్‌గా ప్రారంభించి, దానితో stdin/మరియు stdout ద్వారా మాట్లాడుతుంది; అందువల్ల వెబ్ సర్వర్ లేదా HTTP ఎండ్‌పాయింట్లు అవసరం లేదు.
- stdoutను JSON-RPC సందేశాల కోసం మాత్రమే కేటాయించాలి; అందువల్ల అన్ని లాగ్‌లను stderrకు రాయాలి.

## ల్యాబ్: సరళమైన MCP stdio సర్వర్‌ను సృష్టించడం

ఈ ల్యాబ్‌లో, MCP క్లయింట్ పిలవగల టూల్‌లతో స్థానిక stdio సర్వర్‌ను సృష్టించండి.

### ముందస్తు అవసరాలు

- Python 3.10 లేదా తదుపరిది
- MCP Python SDK: `pip install "mcp[cli]>=2.3.0,<3"`
- అసింక్ ప్రోగ్రామింగ్‌పై ప్రాథమిక అవగాహన

## నిలిపివేసిన SSE విధానంతో ప్రధాన తేడాలు

ఇక్కడ నిలిపివేసిన విధానం అంటే పాత HTTP+SSE ట్రాన్స్‌పోర్ట్;
Streamable HTTP ఉపయోగించే SSE ప్రతిస్పందన ఫార్మాట్ కాదు.

**stdio ట్రాన్స్‌పోర్ట్ (ప్రస్తుత ప్రామాణిక విధానం):**

- ಸರళమైన ఉపప్రాసెస్ నమూనా - క్లయింట్ సర్వర్‌ను చైల్డ్ ప్రాసెస్‌గా ప్రారంభిస్తుంది
- stdin/stdout ద్వారా JSON-RPC సందేశాలతో కమ్యూనికేషన్
- HTTP సర్వర్ సెటప్ అవసరం లేదు
- స్థానిక సర్వర్ ప్రాసెస్ కోసం నెట్‌వర్క్ లిసనర్ అవసరం లేదు
- డీబగ్ చేయడం, అభివృద్ధి చేయడం సులభం

**HTTP+SSE ట్రాన్స్‌పోర్ట్** (నిలిపివేయబడింది
[MCP 2025-03-26 నుంచి](https://modelcontextprotocol.io/specification/2025-03-26/basic/transports#backwards-compatibility)):

- SSE ఎండ్‌పాయింట్లతో HTTP సర్వర్ అవసరం
- వెబ్ సర్వర్ మౌలిక సదుపాయాలతో మరింత క్లిష్టమైన సెటప్
- HTTP ఎండ్‌పాయింట్ల కోసం అదనపు భద్రతా అంశాలు
- వెబ్ ఆధారిత సందర్భాల్లో ఇప్పుడు దీని స్థానంలో Streamable HTTP ఉపయోగిస్తున్నారు

### stdio ట్రాన్స్‌పోర్ట్‌తో సర్వర్‌ను సృష్టించడం

మన stdio సర్వర్‌ను సృష్టించడానికి, మనం చేయాల్సింది:

1. **అవసరమైన లైబ్రరీలను దిగుమతి చేసుకోవడం** - మనకు MCP సర్వర్ భాగాలు, stdio ట్రాన్స్‌పోర్ట్ అవసరం
2. **సర్వర్ ఇన్‌స్టాన్స్‌ను సృష్టించడం** - దాని సామర్థ్యాలతో సర్వర్‌ను నిర్వచించడం
3. **టూల్‌లను నిర్వచించడం** - మనం అందించాలనుకునే కార్యాచరణను జోడించడం
4. **ట్రాన్స్‌పోర్ట్‌ను సెటప్ చేయడం** - stdio కమ్యూనికేషన్‌ను కాన్ఫిగర్ చేయడం
5. **సర్వర్‌ను అమలు చేయడం** - సర్వర్‌ను ప్రారంభించి, సందేశాలను నిర్వహించడం

దీన్ని దశలవారీగా నిర్మిద్దాం:

### దశ 1: ప్రాథమిక stdio సర్వర్‌ను సృష్టించడం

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

### దశ 2: మరిన్ని టూల్‌లను జోడించడం

ఈ ఫంక్షన్‌లను `server.py` లో, `if __name__ == "__main__"`
బ్లాక్‌కు ముందు జోడించండి. లేకపోతే అవి నమోదు కాకముందే సర్వర్ ప్రారంభమవుతుంది.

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

### దశ 3: సర్వర్‌ను అమలు చేయడం

కోడ్‌ను ఇలా సేవ్ చేయండి `server.py` మరియు కమాండ్ లైన్ నుంచి అమలు చేయండి:

```bash
python server.py
```

సర్వర్ ప్రారంభమై stdin నుంచి ఇన్‌పుట్ కోసం వేచి ఉంటుంది. ఇది stdio ట్రాన్స్‌పోర్ట్ ద్వారా JSON-RPC సందేశాలను ఉపయోగించి కమ్యూనికేట్ చేస్తుంది.

### దశ 4: Inspectorతో పరీక్షించడం

MCP Inspector ఉపయోగించి మీ సర్వర్‌ను పరీక్షించవచ్చు:

1. Inspectorను ప్రారంభించండి: `npx @modelcontextprotocol/inspector@2.18.0 python server.py`
2. ఎంచుకోండి **ఆధునిక** ప్రోటోకాల్ యుగాన్ని, మీ సర్వర్‌కు కనెక్ట్ చేయండి
3. మీరు సృష్టించిన టూల్‌లను పరీక్షించండి

## మీ stdio సర్వర్‌ను డీబగ్ చేయడం

### MCP Inspector ఉపయోగించడం

MCP సర్వర్‌లను డీబగ్ చేయడానికి, పరీక్షించడానికి MCP Inspector ఉపయోగకరమైన సాధనం. మీ stdio సర్వర్‌తో దీన్ని ఎలా ఉపయోగించాలో ఇక్కడ ఉంది:

1. **Inspectorను అమలు చేయండి**:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0 python server.py
   ```

2. **ఆధునిక ప్రోటోకాల్ మోడ్‌ను ఎంచుకుని, కనెక్ట్ చేయండి**, ఆపై మీ సర్వర్‌ను పరీక్షించండి:
   - సర్వర్ సామర్థ్యాలను చూడండి
   - వేర్వేరు పారామీటర్‌లతో టూల్‌లను పరీక్షించండి
   - JSON-RPC సందేశాలను పర్యవేక్షించండి
   - కనెక్షన్ సమస్యలను డీబగ్ చేయండి

మీ npm రిజిస్ట్రీలో Inspector 2.18.0 అందుబాటులో లేకపోతే,
[CLI సోర్స్-బిల్డ్ ప్రత్యామ్నాయాన్ని చూడండి](../13-mcp-inspector/README.md#installation).

### VS Code ఉపయోగించడం

Inspector తన సొంత సర్వర్ ప్రాసెస్‌ను ప్రారంభిస్తుంది. విడిగా VS Code డీబగ్ లాంచ్
మరో ప్రాసెస్‌ను ప్రారంభిస్తుంది; అందువల్ల దాని బ్రేక్‌పాయింట్లు Inspector సర్వర్‌ను
గమనించవు. stderr లాగ్‌లను ఉపయోగించండి లేదా క్లయింట్ ప్రారంభించిన ప్రాసెస్‌కు
డీబగ్గర్‌ను జోడించండి.

### సాధారణ డీబగ్గింగ్ చిట్కాలు

- లాగింగ్ కోసం `stderr` ను ఉపయోగించండి - `stdout` MCP సందేశాల కోసం కేటాయించినందున దానికి ఎప్పుడూ రాయకండి
- అన్ని JSON-RPC సందేశాలను కొత్త లైన్లతో వేరు చేసినట్లు నిర్ధారించుకోండి
- సంక్లిష్ట కార్యాచరణను జోడించడానికి ముందు సాధారణ టూల్‌లతో పరీక్షించండి
- సందేశ ఫార్మాట్‌లను నిర్ధారించడానికి Inspectorను ఉపయోగించండి

<!-- markdownlint-disable-next-line MD033 -->
<a id="consuming-your-stdio-server-in-vs-code"></a>

## మీ stdio సర్వర్‌ను Claude Desktopకు కనెక్ట్ చేయండి

మీ MCP stdio సర్వర్‌ను నిర్మించిన తర్వాత, Claude Desktopను వేరే హోస్ట్‌గా
దానికి కనెక్ట్ చేయవచ్చు; అయితే దాని MCP క్లయింట్ సర్వర్ ప్రోటోకాల్ వెర్షన్‌కు మద్దతు ఇవ్వాలి.
Copilotతో VS Code కోసం,
[VS Code పాఠాన్ని](../04-vscode/README.md) అనుసరించండి.

### కాన్ఫిగరేషన్

1. **ఒక MCP సర్వర్ ఎంట్రీని జోడించండి** లో `%APPDATA%\Claude\claude_desktop_config.json`
   (Windows) లేదా `~/Library/Application Support/Claude/claude_desktop_config.json`
   (Mac)లో. ఫైల్ లేకపోతే సృష్టించండి, ఇప్పటికే ఉన్న ఎంట్రీలను అలాగే ఉంచండి.
   ఉదాహరణ మార్గం స్థానంలో మీ సర్వర్‌కు సంబంధించిన సంపూర్ణ మార్గాన్ని ఉంచండి:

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

   విలువను `command` మీరు సర్వర్ డిపెండెన్సీలను ఇన్‌స్టాల్ చేసిన వాతావరణంలోని Python ఎక్జిక్యూటబుల్‌కు
   సెట్ చేయండి. Windows మార్గాల్లోని బ్యాక్‌స్లాష్‌లను
   గా `\\` JSONలో ఎస్కేప్ చేయండి.

2. **Claudeను పునఃప్రారంభించండి**: కొత్త సర్వర్ కాన్ఫిగరేషన్‌ను లోడ్ చేయడానికి Claudeను మూసి, మళ్లీ తెరవండి.

3. **కనెక్షన్‌ను పరీక్షించండి**: Claudeతో సంభాషణ ప్రారంభించి, మీ సర్వర్ టూల్‌లను ఉపయోగించి చూడండి:
   - "గ్రీటింగ్ టూల్‌ను ఉపయోగించి నాకు శుభాకాంక్షలు చెప్పగలరా?"
   - "15 మరియు 27 మొత్తాన్ని లెక్కించండి"
   - "సర్వర్ సమాచారం ఏమిటి?"

### TypeScript stdio సర్వర్ ఉదాహరణ

చెక్-ఇన్ చేసిన [TypeScript పరిష్కారం](solution/typescript/README.md) ఈ నాలుగు టూల్‌లను అమలు చేస్తుంది. దాని పూర్తి ఎంట్రీ పాయింట్ ఇదిగో:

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
- MCP క్లయింట్లు పిలవగల టూల్‌లను సృష్టించడం
- MCP Inspector ఉపయోగించి మీ సర్వర్‌ను డీబగ్ చేయడం
- మీ stdio సర్వర్‌ను VS Code, Claudeతో అనుసంధానించడం

స్థానిక చైల్డ్ ప్రాసెస్‌కు HTTP లిసనర్ తెరవకుండా stdio సహాయపడుతుంది. ఇది
అనుమతీకరణకు, సురక్షిత టూల్ రూపకల్పనకు లేదా రిమోట్ డిప్లాయ్‌మెంట్‌లకు ఆధునిక HTTP ట్రాన్స్‌పోర్ట్‌కు
ప్రత్యామ్నాయం కాదు.


## అభ్యాసం: మీ stdio సర్వర్‌ను పరీక్షించడం

ఇప్పుడు మీరు మీ stdio సర్వర్‌ను నిర్మించారు; అది సరిగ్గా పనిచేస్తుందో లేదో పరీక్షిద్దాం.

### ముందస్తు అవసరాలు

1. Inspector 2.18.0 కోసం Node.js, npm అందుబాటులో ఉండాలి.
2. మీ సర్వర్ కోడ్‌ను ఇలా సేవ్ చేయండి `server.py`.

### Inspectorతో పరీక్షించడం

1. **మీ సర్వర్‌తో Inspectorను ప్రారంభించండి**:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0 python server.py
   ```

2. **వెబ్ ఇంటర్‌ఫేస్‌ను తెరిచి**, ఆధునిక ప్రోటోకాల్ మోడ్‌ను ఎంచుకుని, కనెక్ట్ చేయండి.

3. **టూల్‌లను పరీక్షించండి**: 
   - వేర్వేరు పేర్లతో `get_greeting` టూల్‌ను ప్రయత్నించండి
   - వివిధ సంఖ్యలతో `calculate_sum` టూల్‌ను పరీక్షించండి
   - సర్వర్ మెటాడేటాను చూడటానికి `get_server_info` టూల్‌ను పిలవండి

4. **కమ్యూనికేషన్‌ను పర్యవేక్షించండి**: క్లయింట్, సర్వర్ మధ్య మార్పిడి అయ్యే JSON-RPC సందేశాలను Inspector చూపిస్తుంది.

### మీరు చూడాల్సినవి

మీ సర్వర్ సరిగ్గా ప్రారంభమైనప్పుడు, మీరు చూడాల్సినవి:
- Inspectorలో చూపిన సర్వర్ సామర్థ్యాలు
- పరీక్షించడానికి అందుబాటులో ఉన్న టూల్‌లు
- విజయవంతమైన JSON-RPC సందేశ మార్పిడులు
- ఇంటర్‌ఫేస్‌లో చూపిన టూల్ ప్రతిస్పందనలు

### సాధారణ సమస్యలు, పరిష్కారాలు

**సర్వర్ ప్రారంభం కావడం లేదు:**
- అన్ని డిపెండెన్సీలు ఇన్‌స్టాల్ అయ్యాయో లేదో తనిఖీ చేయండి: `pip install "mcp[cli]>=2.3.0,<3"`
- Python సింటాక్స్, ఇండెంటేషన్‌ను నిర్ధారించండి
- కన్సోల్‌లో దోష సందేశాల కోసం చూడండి

**టూల్‌లు కనిపించడం లేదు:**
- డెకరేటర్‌లు ఉన్నాయని నిర్ధారించుకోండి `@server.tool()` ఉన్నాయి
- టూల్ ఫంక్షన్‌లు `main()`
- ముందు నిర్వచించబడ్డాయో తనిఖీ చేయండి

**సర్వర్ సరిగ్గా కాన్ఫిగర్ అయ్యిందో నిర్ధారించుకోండి:**
- కనెక్షన్ సమస్యలు
- సర్వర్ stdio ట్రాన్స్‌పోర్ట్‌ను సరిగ్గా ఉపయోగిస్తోందని నిర్ధారించుకోండి
- ఇతర ప్రాసెస్‌లు అంతరాయం కలిగించడం లేదని తనిఖీ చేయండి

## Inspector కమాండ్ సింటాక్స్‌ను నిర్ధారించండి

మీ సర్వర్‌కు స్థానిక టూల్‌ను జోడించి, అనేక ఇన్‌పుట్‌లతో పరీక్షించండి. మీరు
బాహ్య APIని పిలవాలని ఎంచుకుంటే, సున్నితమైన డేటాను పంపకండి; దాని
ప్రతిస్పందనను నమ్మదగనిదిగా పరిగణించండి.
## పరిష్కారం

[పరిష్కారం](./solution/README.md) పనిచేసే కోడ్‌తో కూడిన ఒక సాధ్యమైన పరిష్కారం ఇదిగో.

## ముఖ్యాంశాలు

ఈ అధ్యాయంలోని ముఖ్యాంశాలు ఇవి:

- స్థానిక MCP సర్వర్‌లకు stdio ట్రాన్స్‌పోర్ట్ సిఫార్సు చేయబడిన విధానం.
- ప్రామాణిక ఇన్‌పుట్, అవుట్‌పుట్ స్ట్రీమ్‌లను ఉపయోగించి MCP సర్వర్‌లు, క్లయింట్ల మధ్య సులభమైన కమ్యూనికేషన్‌కు stdio ట్రాన్స్‌పోర్ట్ వీలు కల్పిస్తుంది.
- stdio సర్వర్‌లను నేరుగా వినియోగించడానికి Inspector, Visual Studio Code రెండింటినీ ఉపయోగించవచ్చు; అందువల్ల డీబగ్గింగ్, ఇంటిగ్రేషన్ సులభమవుతాయి.

## మీ అవగాహనను తనిఖీ చేసుకోండి

stdio సర్వర్ నిర్ధారణ లాగ్‌లను ఎక్కడ రాయాలి? stderrను ఉపయోగించండి; stdout
క్లయింట్‌కు MCP సందేశాలను తీసుకెళ్తుంది.

## ఉదాహరణలు 

- [Java కాలిక్యులేటర్](../samples/java/calculator/README.md)
- [.NET కాలిక్యులేటర్](../../../../03-GettingStarted/samples/csharp)
- [JavaScript కాలిక్యులేటర్](../samples/javascript/README.md)
- [TypeScript కాలిక్యులేటర్](../samples/typescript/README.md)
- [Python కాలిక్యులేటర్](../../../../03-GettingStarted/samples/python) 

## తదుపరి ఏమిటి

stdio ట్రాన్స్‌పోర్ట్‌తో MCP సర్వర్‌లను ఎలా నిర్మించాలో నేర్చుకున్నందున, ఇప్పుడు మరింత అధునాతన అంశాలను పరిశీలించవచ్చు:

- **తదుపరి**: [MCPతో HTTP స్ట్రీమింగ్ (Streamable HTTP)](../06-http-streaming/README.md) - రిమోట్ సర్వర్‌లకు మద్దతు ఉన్న ఇతర ట్రాన్స్‌పోర్ట్ విధానం గురించి తెలుసుకోండి
- **అధునాతనం**: [MCP భద్రతకు సంబంధించిన ఉత్తమ పద్ధతులు](../../02-Security/README.md) - మీ MCP సర్వర్‌లలో భద్రతను అమలు చేయండి
- **ప్రొడక్షన్**: [డిప్లాయ్‌మెంట్ వ్యూహాలు](../09-deployment/README.md) - ప్రొడక్షన్ వినియోగం కోసం మీ సర్వర్‌లను డిప్లాయ్ చేయండి

## అదనపు వనరులు

- [SSE](https://developer.mozilla.org/en-US/docs/Web/API/Server-sent_events)
- [MCP Specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/) - ప్రస్తుత specification
- [MCP SDK డాక్యుమెంటేషన్](https://github.com/modelcontextprotocol) - అన్ని భాషల SDK సూచనలు
- [కమ్యూనిటీ ఉదాహరణలు](../../06-CommunityContributions/README.md) - కమ్యూనిటీ నుంచి మరిన్ని సర్వర్ ఉదాహరణలు

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->