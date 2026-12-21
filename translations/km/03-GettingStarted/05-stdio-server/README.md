# ម៉ាស៊ីនមេ MCP ដែលប្រើការដឹកជញ្ជូន stdio

មេរៀននេះផ្អែកលើ [លក្ខណៈបច្ចេកទេស MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**កម្រិត:** អ្នកចាប់ផ្តើម។ **ការប៉ាន់ប្រមាណពេលវេលា:** ៤៥–៩០ នាទី ដោយមិនរាប់បញ្ចូលការដំឡើង។
**តម្រូវការជាមុន:** [ម៉ាស៊ីនមេដំបូងរបស់អ្នក](../01-first-server/README.md).

**ដំណើរមេរៀន:** [មុន៖ VS Code](../04-vscode/README.md) |
[បន្ទាប់៖ Streamable HTTP](../06-http-streaming/README.md).

ប្រើ **stdio** នៅពេលម៉ាស៊ីនភ្ញៀវចាប់ផ្តើមដំណើរការម៉ាស៊ីនមេមូលដ្ឋាន។ ប្រើ
**Streamable HTTP** សម្រាប់ម៉ាស៊ីនមេដែលបង្ហោះដាច់ដោយឡែក និងមានការផ្ទៀងផ្ទាត់
និងវិធានការគ្រប់គ្រងសុវត្ថិភាព HTTP។ ការដឹកជញ្ជូនទាំងពីរមិនមានមួយណាដែលមានសុវត្ថិភាពជាង
ឬលឿនជាងគ្រប់ករណីនោះទេ; ជ្រើសរើសឱ្យសមនឹងព្រំដែននៃការដាក់ឱ្យប្រើប្រាស់របស់អ្នក។

ការដឹកជញ្ជូន stdio បញ្ជូនសាររបស់ MCP តាមរយៈធាតុបញ្ចូល និងទិន្នផលស្តង់ដាររបស់ដំណើរការកូន។
ការដឹកជញ្ជូន HTTP+SSE ចាស់ត្រូវបានលែងប្រើហើយ; ប៉ុន្តែវាមិនមានន័យថា
ការឆ្លើយតប SSE ក្នុង Streamable HTTP បច្ចុប្បន្នត្រូវបានលែងប្រើនោះទេ។

## ទិដ្ឋភាពទូទៅ

មេរៀននេះពន្យល់ពីរបៀបបង្កើត និងប្រើប្រាស់ម៉ាស៊ីនមេ MCP ដោយប្រើការដឹកជញ្ជូន stdio។

## គោលបំណងសិក្សា

នៅចុងបញ្ចប់នៃមេរៀននេះ អ្នកនឹងអាច៖

- បង្កើតម៉ាស៊ីនមេ MCP ដោយប្រើការដឹកជញ្ជូន stdio។
- បំបាត់កំហុសម៉ាស៊ីនមេ MCP ដោយប្រើ Inspector។
- ប្រើប្រាស់ម៉ាស៊ីនមេ MCP ដោយប្រើ Visual Studio Code។
- ជ្រើសរើស stdio សម្រាប់ដំណើរការមូលដ្ឋានដែលម៉ាស៊ីនភ្ញៀវគ្រប់គ្រង និង HTTP សម្រាប់ម៉ាស៊ីនមេដែលបង្ហោះ។


## ការដឹកជញ្ជូន stdio - របៀបដំណើរការ

ការដឹកជញ្ជូន stdio គឺជាការដឹកជញ្ជូនស្តង់ដារមួយក្នុងចំណោមពីររបស់លក្ខណៈបច្ចេកទេស MCP
`2026-07-28`។ នេះជារបៀបដំណើរការរបស់វា៖

- **ការទំនាក់ទំនងសាមញ្ញ**: ម៉ាស៊ីនមេអានសារ JSON-RPC ពីធាតុបញ្ចូលស្តង់ដារ (`stdin`) ហើយបញ្ជូនសារទៅទិន្នផលស្តង់ដារ (`stdout`).
- **ផ្អែកលើដំណើរការ**: ម៉ាស៊ីនភ្ញៀវចាប់ផ្តើមម៉ាស៊ីនមេ MCP ជាដំណើរការរង។
- **ទម្រង់សារ**: សារនីមួយៗជាសំណើ ការជូនដំណឹង ឬការឆ្លើយតប JSON-RPC ដែលបំបែកដោយបន្ទាត់ថ្មី។
- **ការកត់ត្រា**: ម៉ាស៊ីនមេអាចសរសេរខ្សែអក្សរ UTF-8 ទៅកំហុសស្តង់ដារ (`stderr`) សម្រាប់គោលបំណងកត់ត្រា។

### តម្រូវការសំខាន់ៗ៖
- សារត្រូវតែបំបែកដោយបន្ទាត់ថ្មី ហើយមិនត្រូវមានបន្ទាត់ថ្មីនៅខាងក្នុងទេ
- ម៉ាស៊ីនមេមិនត្រូវសរសេរអ្វីទៅ `stdout` ដែលមិនមែនជាសារ MCP ត្រឹមត្រូវទេ
- ម៉ាស៊ីនភ្ញៀវមិនត្រូវសរសេរអ្វីទៅ `stdin` របស់ម៉ាស៊ីនមេ ដែលមិនមែនជាសារ MCP ត្រឹមត្រូវទេ

### TypeScript

ឧទាហរណ៍ [TypeScript](#typescript-stdio-server-example) ប្រើចំណុចចូលបម្រើសេវាទំនើប ជំនួសឱ្យការតភ្ជាប់ចាប់ដៃគ្នាបែបចាស់
។

### Python

លំហាត់អនុវត្ត [Python](#step-1-create-a-basic-stdio-server) បង្កើត `MCPServer`
(ដែលហៅថា `FastMCP` ក្នុង SDK 1.x)ចុះឈ្មោះឧបករណ៍ដោយប្រើ decorator ហើយចាប់ផ្តើម
ការដឹកជញ្ជូន stdio ដោយប្រើ `server.run(transport="stdio")`.

### .NET

ផ្នែកនេះកំណត់រចនាសម្ព័ន្ធការដឹកជញ្ជូន; ឧទាហរណ៍ពេញលេញខាងក្រោមក៏
កំណត់ថ្នាក់ `Tools` ផងដែរ។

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

មិនដូចម៉ាស៊ីនមេដែលប្រើការដឹកជញ្ជូន HTTP+SSE ចាស់ទេ ម៉ាស៊ីនមេ stdio៖

- មិនត្រូវការការរៀបចំម៉ាស៊ីនមេបណ្ដាញ ឬចំណុចបញ្ចប់ HTTP ទេ
- ត្រូវបានម៉ាស៊ីនភ្ញៀវចាប់ផ្តើមជាដំណើរការរង
- ទំនាក់ទំនងតាមរយៈ stdin/និង stdout
- ងាយស្រួលអនុវត្ត និងបំបាត់កំហុសជាង

## លំហាត់៖ បង្កើតម៉ាស៊ីនមេ stdio

ដើម្បីបង្កើតម៉ាស៊ីនមេរបស់យើង យើងត្រូវចងចាំចំណុចពីរយ៉ាង៖

- ម៉ាស៊ីនភ្ញៀវចាប់ផ្តើមម៉ាស៊ីនមេជាដំណើរការរង ហើយទាក់ទងជាមួយវាតាម stdin/និង stdout ដូច្នេះមិនចាំបាច់មានម៉ាស៊ីនមេបណ្ដាញ ឬចំណុចបញ្ចប់ HTTP ទេ។
- stdout សម្រាប់សារ JSON-RPC ប៉ុណ្ណោះ ដូច្នេះកំណត់ហេតុទាំងអស់ត្រូវទៅ stderr។

## លំហាត់អនុវត្ត៖ បង្កើតម៉ាស៊ីនមេ MCP stdio សាមញ្ញ

ក្នុងលំហាត់អនុវត្តនេះ បង្កើតម៉ាស៊ីនមេ stdio មូលដ្ឋាន ដែលមានឧបករណ៍ឱ្យម៉ាស៊ីនភ្ញៀវ MCP ហៅប្រើបាន។

### តម្រូវការជាមុន

- Python 3.10 ឬថ្មីជាងនេះ
- MCP Python SDK៖ `pip install "mcp[cli]>=2.3.0,<3"`
- ការយល់ដឹងមូលដ្ឋានអំពីការសរសេរកម្មវិធី async

## ភាពខុសគ្នាសំខាន់ៗពីវិធីសាស្ត្រ SSE ដែលត្រូវបានលែងប្រើ

នៅទីនេះ វិធីសាស្ត្រដែលត្រូវបានលែងប្រើ សំដៅលើការដឹកជញ្ជូន HTTP+SSE ចាស់ មិនមែន
ទម្រង់ការឆ្លើយតប SSE ដែលប្រើដោយ Streamable HTTP ទេ។

**ការដឹកជញ្ជូន Stdio (ស្តង់ដារបច្ចុប្បន្ន):**

- គំរូដំណើរការរងសាមញ្ញ - ម៉ាស៊ីនភ្ញៀវចាប់ផ្តើមម៉ាស៊ីនមេជាដំណើរការកូន
- ការទំនាក់ទំនងតាម stdin/និង stdout ដោយប្រើសារ JSON-RPC
- មិនត្រូវការការរៀបចំម៉ាស៊ីនមេ HTTP ទេ
- គ្មានឧបករណ៍ស្តាប់បណ្ដាញសម្រាប់ដំណើរការម៉ាស៊ីនមេមូលដ្ឋានទេ
- ងាយស្រួលបំបាត់កំហុស និងអភិវឌ្ឍជាង

**ការដឹកជញ្ជូន HTTP+SSE** (ត្រូវបានលែងប្រើចាប់តាំងពី
[MCP 2025-03-26](https://modelcontextprotocol.io/specification/2025-03-26/basic/transports#backwards-compatibility)):

- តម្រូវឱ្យមានម៉ាស៊ីនមេ HTTP ដែលមានចំណុចបញ្ចប់ SSE
- ការរៀបចំស្មុគស្មាញជាង ដោយមានហេដ្ឋារចនាសម្ព័ន្ធម៉ាស៊ីនមេបណ្ដាញ
- មានការពិចារណាបន្ថែមអំពីសុវត្ថិភាពសម្រាប់ចំណុចបញ្ចប់ HTTP
- ឥឡូវនេះត្រូវបានជំនួសដោយ Streamable HTTP សម្រាប់សេណារីយ៉ូដែលប្រើបណ្ដាញ

### បង្កើតម៉ាស៊ីនមេដោយប្រើការដឹកជញ្ជូន stdio

ដើម្បីបង្កើតម៉ាស៊ីនមេ stdio របស់យើង យើងត្រូវ៖

1. **នាំចូលបណ្ណាល័យដែលត្រូវការ** - យើងត្រូវការសមាសធាតុម៉ាស៊ីនមេ MCP និងការដឹកជញ្ជូន stdio
2. **បង្កើតវត្ថុម៉ាស៊ីនមេ** - កំណត់ម៉ាស៊ីនមេ និងសមត្ថភាពរបស់វា
3. **កំណត់ឧបករណ៍** - បន្ថែមមុខងារដែលយើងចង់បង្ហាញឱ្យប្រើ
4. **រៀបចំការដឹកជញ្ជូន** - កំណត់រចនាសម្ព័ន្ធការទំនាក់ទំនង stdio
5. **ដំណើរការម៉ាស៊ីនមេ** - ចាប់ផ្តើមម៉ាស៊ីនមេ និងដោះស្រាយសារ

តោះសាងសង់វាជាជំហានៗ៖

### ជំហានទី ១៖ បង្កើតម៉ាស៊ីនមេ stdio មូលដ្ឋាន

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

### ជំហានទី ២៖ បន្ថែមឧបករណ៍បន្ថែម

បន្ថែមមុខងារទាំងនេះទៅក្នុង `server.py` មុន `if __name__ == "__main__"`
ប្លុក។ បើមិនដូច្នោះទេ ម៉ាស៊ីនមេនឹងចាប់ផ្តើមមុនពេលចុះឈ្មោះមុខងារទាំងនោះ។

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

### ជំហានទី ៣៖ ដំណើរការម៉ាស៊ីនមេ

រក្សាទុកកូដជា `server.py` ហើយដំណើរការវាពីបន្ទាត់ពាក្យបញ្ជា៖

```bash
python server.py
```

ម៉ាស៊ីនមេនឹងចាប់ផ្តើម ហើយរង់ចាំធាតុបញ្ចូលពី stdin។ វាទាក់ទងគ្នាដោយប្រើសារ JSON-RPC តាមការដឹកជញ្ជូន stdio។

### ជំហានទី ៤៖ សាកល្បងដោយប្រើ Inspector

អ្នកអាចសាកល្បងម៉ាស៊ីនមេរបស់អ្នកដោយប្រើ MCP Inspector៖

1. ចាប់ផ្តើម Inspector៖ `npx @modelcontextprotocol/inspector@2.18.0 python server.py`
2. ជ្រើសរើស **សម័យ** ពិធីការទំនើប ហើយភ្ជាប់ទៅម៉ាស៊ីនមេរបស់អ្នក
3. សាកល្បងឧបករណ៍ដែលអ្នកបានបង្កើត

## បំបាត់កំហុសម៉ាស៊ីនមេ stdio របស់អ្នក

### ប្រើ MCP Inspector

MCP Inspector គឺជាឧបករណ៍ដ៏មានប្រយោជន៍សម្រាប់បំបាត់កំហុស និងសាកល្បងម៉ាស៊ីនមេ MCP។ នេះជារបៀបប្រើវាជាមួយម៉ាស៊ីនមេ stdio របស់អ្នក៖

1. **ដំណើរការ Inspector**:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0 python server.py
   ```

2. **ជ្រើសរើសរបៀបពិធីការទំនើប ហើយភ្ជាប់**, បន្ទាប់មកសាកល្បងម៉ាស៊ីនមេរបស់អ្នក៖
   - មើលសមត្ថភាពរបស់ម៉ាស៊ីនមេ
   - សាកល្បងឧបករណ៍ដោយប្រើប៉ារ៉ាម៉ែត្រផ្សេងៗ
   - តាមដានសារ JSON-RPC
   - បំបាត់កំហុសបញ្ហាការតភ្ជាប់

ប្រសិនបើ registry npm របស់អ្នកមិនផ្តល់ Inspector 2.18.0 ទេ សូមមើលជម្រើស
[បង្កើតពីប្រភពកូដតាម CLI](../13-mcp-inspector/README.md#installation).

### ប្រើ VS Code

Inspector ចាប់ផ្តើមដំណើរការម៉ាស៊ីនមេផ្ទាល់ខ្លួន។ ការចាប់ផ្តើមបំបាត់កំហុសដាច់ដោយឡែករបស់ VS Code
ចាប់ផ្តើមដំណើរការផ្សេង ដូច្នេះ breakpoint របស់វានឹងមិនសង្កេតឃើញម៉ាស៊ីនមេរបស់ Inspector ទេ។
ប្រើកំណត់ហេតុ stderr ឬភ្ជាប់ debugger ទៅដំណើរការដែលចាប់ផ្តើមដោយ
ម៉ាស៊ីនភ្ញៀវ។

### គន្លឹះបំបាត់កំហុសទូទៅ

- ប្រើ `stderr` សម្រាប់ការកត់ត្រា - កុំសរសេរទៅ `stdout` ឡើយ ព្រោះវាសម្រាប់សារ MCP ប៉ុណ្ណោះ
- ធានាថាសារ JSON-RPC ទាំងអស់បំបែកដោយបន្ទាត់ថ្មី
- សាកល្បងឧបករណ៍សាមញ្ញជាមុនសិន មុនពេលបន្ថែមមុខងារស្មុគស្មាញ
- ប្រើ Inspector ដើម្បីផ្ទៀងផ្ទាត់ទម្រង់សារ

<!-- markdownlint-disable-next-line MD033 -->
<a id="consuming-your-stdio-server-in-vs-code"></a>

## ភ្ជាប់ម៉ាស៊ីនមេ stdio របស់អ្នកទៅ Claude Desktop

នៅពេលអ្នកបានបង្កើតម៉ាស៊ីនមេ MCP stdio រួចហើយ អ្នកអាចភ្ជាប់វាទៅ Claude Desktop
ជាម៉ាស៊ីនផ្ទុកដាច់ដោយឡែក ប្រសិនបើម៉ាស៊ីនភ្ញៀវ MCP របស់វាគាំទ្រកំណែពិធីការរបស់ម៉ាស៊ីនមេ។
សម្រាប់ VS Code ជាមួយ Copilot សូមអនុវត្តតាម
[មេរៀន VS Code](../04-vscode/README.md) ជំនួសវិញ។

### ការកំណត់រចនាសម្ព័ន្ធ

1. **បន្ថែមធាតុម៉ាស៊ីនមេ MCP** ទៅ `%APPDATA%\Claude\claude_desktop_config.json`
   (Windows) ឬ `~/Library/Application Support/Claude/claude_desktop_config.json`
   (Mac). បង្កើតឯកសារនេះ ប្រសិនបើវាមិនទាន់មាន ហើយរក្សាធាតុដែលមានស្រាប់។
   ជំនួសផ្លូវឧទាហរណ៍ដោយផ្លូវពេញលេញទៅកាន់ម៉ាស៊ីនមេរបស់អ្នក៖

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

   កំណត់ `command` ទៅកាន់កម្មវិធីប្រតិបត្តិ Python ក្នុងបរិស្ថានដែលអ្នកបាន
   ដំឡើង dependency របស់ម៉ាស៊ីនមេ។ សម្រាប់ផ្លូវ Windows ត្រូវ escape សញ្ញា backslash
   ជា `\\` ក្នុង JSON។

2. **ចាប់ផ្តើម Claude ឡើងវិញ**: បិទ ហើយបើក Claude ឡើងវិញ ដើម្បីផ្ទុកការកំណត់រចនាសម្ព័ន្ធម៉ាស៊ីនមេថ្មី។

3. **សាកល្បងការតភ្ជាប់**: ចាប់ផ្តើមការសន្ទនាជាមួយ Claude ហើយសាកល្បងប្រើឧបករណ៍របស់ម៉ាស៊ីនមេអ្នក៖
   - «តើអ្នកអាចស្វាគមន៍ខ្ញុំដោយប្រើឧបករណ៍ស្វាគមន៍បានទេ?»
   - «គណនាផលបូកនៃ 15 និង 27»
   - «តើព័ត៌មានម៉ាស៊ីនមេមានអ្វីខ្លះ?»

### ឧទាហរណ៍ម៉ាស៊ីនមេ stdio TypeScript

ឯកសារ [ដំណោះស្រាយ TypeScript](solution/typescript/README.md) ដែលបានបញ្ចូលក្នុងឃ្លាំង ក៏អនុវត្តឧបករណ៍ទាំងបួននេះដែរ។ ចំណុចចូលពេញលេញរបស់វាគឺ៖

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

### ឧទាហរណ៍ម៉ាស៊ីនមេ stdio .NET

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

## សេចក្តីសង្ខេប

ក្នុងមេរៀនដែលបានធ្វើបច្ចុប្បន្នភាពនេះ អ្នកបានរៀនពីរបៀប៖

- បង្កើតម៉ាស៊ីនមេ MCP មូលដ្ឋាន ដោយប្រើ **ការដឹកជញ្ជូន stdio**
- បែងចែកការដឹកជញ្ជូន HTTP+SSE ដែលត្រូវបានលែងប្រើ ចេញពី stdio និង Streamable HTTP
- បង្កើតឧបករណ៍ដែលម៉ាស៊ីនភ្ញៀវ MCP អាចហៅប្រើបាន
- បំបាត់កំហុសម៉ាស៊ីនមេរបស់អ្នកដោយប្រើ MCP Inspector
- បញ្ចូលម៉ាស៊ីនមេ stdio របស់អ្នកជាមួយ VS Code និង Claude

Stdio ជៀសវាងការបើកឧបករណ៍ស្តាប់ HTTP សម្រាប់ដំណើរការកូនមូលដ្ឋាន។ វាមិន
ជំនួសការអនុញ្ញាត ការរចនាឧបករណ៍ប្រកបដោយសុវត្ថិភាព ឬការដឹកជញ្ជូន HTTP ទំនើបសម្រាប់
ការដាក់ឱ្យប្រើប្រាស់ពីចម្ងាយឡើយ។


## លំហាត់៖ សាកល្បងម៉ាស៊ីនមេ stdio របស់អ្នក

ឥឡូវនេះអ្នកបានបង្កើតម៉ាស៊ីនមេ stdio របស់អ្នកហើយ តោះសាកល្បងវា ដើម្បីប្រាកដថាវាដំណើរការត្រឹមត្រូវ។

### តម្រូវការជាមុន

1. ត្រូវមាន Node.js និង npm សម្រាប់ Inspector 2.18.0។
2. រក្សាទុកកូដម៉ាស៊ីនមេរបស់អ្នកជា `server.py`.

### សាកល្បងដោយប្រើ Inspector

1. **ចាប់ផ្តើម Inspector ជាមួយម៉ាស៊ីនមេរបស់អ្នក**:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0 python server.py
   ```

2. **បើកចំណុចប្រទាក់បណ្ដាញ**, ជ្រើសរើសរបៀបពិធីការទំនើប ហើយភ្ជាប់។

3. **សាកល្បងឧបករណ៍**: 
   - សាកល្បងឧបករណ៍ `get_greeting` ដោយប្រើឈ្មោះផ្សេងៗ
   - សាកល្បងឧបករណ៍ `calculate_sum` ដោយប្រើលេខផ្សេងៗ
   - ហៅឧបករណ៍ `get_server_info` ដើម្បីមើលទិន្នន័យមេតារបស់ម៉ាស៊ីនមេ

4. **តាមដានការទំនាក់ទំនង**: Inspector បង្ហាញសារ JSON-RPC ដែលត្រូវបានផ្លាស់ប្តូររវាងម៉ាស៊ីនភ្ញៀវ និងម៉ាស៊ីនមេ។

### អ្វីដែលអ្នកគួរឃើញ

នៅពេលម៉ាស៊ីនមេរបស់អ្នកចាប់ផ្តើមបានត្រឹមត្រូវ អ្នកគួរឃើញ៖
- សមត្ថភាពម៉ាស៊ីនមេដែលបានរាយក្នុង Inspector
- ឧបករណ៍ដែលអាចសាកល្បងបាន
- ការផ្លាស់ប្តូរសារ JSON-RPC ប្រកបដោយជោគជ័យ
- ការឆ្លើយតបរបស់ឧបករណ៍ដែលបង្ហាញក្នុងចំណុចប្រទាក់

### បញ្ហាទូទៅ និងដំណោះស្រាយ

**ម៉ាស៊ីនមេមិនចាប់ផ្តើម:**
- ពិនិត្យថាបានដំឡើង dependency ទាំងអស់ហើយឬនៅ៖ `pip install "mcp[cli]>=2.3.0,<3"`
- ផ្ទៀងផ្ទាត់វាក្យសម្ព័ន្ធ និងការដាក់ចន្លោះ Python
- ពិនិត្យរកសារកំហុសក្នុងកុងសូល

**ឧបករណ៍មិនបង្ហាញ:**
- ធានាថាមាន `@server.tool()` decorator នៅទីនោះ
- ពិនិត្យថាមុខងារឧបករណ៍ត្រូវបានកំណត់មុន `main()`
- ផ្ទៀងផ្ទាត់ថាម៉ាស៊ីនមេត្រូវបានកំណត់រចនាសម្ព័ន្ធត្រឹមត្រូវ

**បញ្ហាការតភ្ជាប់:**
- ធានាថាម៉ាស៊ីនមេប្រើការដឹកជញ្ជូន stdio ត្រឹមត្រូវ
- ពិនិត្យថាគ្មានដំណើរការផ្សេងមករំខាន
- ផ្ទៀងផ្ទាត់វាក្យសម្ព័ន្ធពាក្យបញ្ជា Inspector

## កិច្ចការអនុវត្ត

បន្ថែមឧបករណ៍មូលដ្ឋានមួយទៅម៉ាស៊ីនមេរបស់អ្នក ហើយសាកល្បងវាជាមួយធាតុបញ្ចូលជាច្រើន។ ប្រសិនបើអ្នក
ជ្រើសរើសហៅ API ខាងក្រៅ សូមជៀសវាងការផ្ញើទិន្នន័យរសើប ហើយចាត់ទុកការឆ្លើយតបរបស់វា
ថាមិនគួរឱ្យទុកចិត្ត។
## ដំណោះស្រាយ

[ដំណោះស្រាយ](./solution/README.md) នេះជាដំណោះស្រាយដែលអាចធ្វើទៅបាន ជាមួយកូដដែលដំណើរការបាន។

## ចំណុចសំខាន់ៗ

ចំណុចសំខាន់ៗពីជំពូកនេះមានដូចខាងក្រោម៖

- ការដឹកជញ្ជូន stdio គឺជាវិធីសាស្ត្រដែលបានណែនាំសម្រាប់ម៉ាស៊ីនមេ MCP មូលដ្ឋាន។
- ការដឹកជញ្ជូន Stdio អនុញ្ញាតឱ្យម៉ាស៊ីនមេ និងម៉ាស៊ីនភ្ញៀវ MCP ទាក់ទងគ្នាយ៉ាងរលូន ដោយប្រើចរន្តធាតុបញ្ចូល និងទិន្នផលស្តង់ដារ។
- អ្នកអាចប្រើទាំង Inspector និង Visual Studio Code ដើម្បីប្រើម៉ាស៊ីនមេ stdio ដោយផ្ទាល់ ដែលធ្វើឱ្យការបំបាត់កំហុស និងការរួមបញ្ចូលមានភាពងាយស្រួល។

## ពិនិត្យការយល់ដឹងរបស់អ្នក

តើម៉ាស៊ីនមេ stdio គួរសរសេរកំណត់ហេតុវិនិច្ឆ័យទៅទីណា? ប្រើ stderr; stdout ផ្ទុក
សារ MCP ទៅកាន់ម៉ាស៊ីនភ្ញៀវ។

## គំរូ 

- [ម៉ាស៊ីនគិតលេខ Java](../samples/java/calculator/README.md)
- [ម៉ាស៊ីនគិតលេខ .NET](../../../../03-GettingStarted/samples/csharp)
- [ម៉ាស៊ីនគិតលេខ JavaScript](../samples/javascript/README.md)
- [ម៉ាស៊ីនគិតលេខ TypeScript](../samples/typescript/README.md)
- [ម៉ាស៊ីនគិតលេខ Python](../../../../03-GettingStarted/samples/python) 

## បន្ទាប់ទៅរៀនអ្វីទៀត

ឥឡូវនេះអ្នកបានរៀនពីរបៀបបង្កើតម៉ាស៊ីនមេ MCP ដោយប្រើការដឹកជញ្ជូន stdio ហើយ អ្នកអាចស្វែងយល់ពីប្រធានបទកម្រិតខ្ពស់បន្ថែមទៀត៖

- **បន្ទាប់**: [ការផ្សាយ HTTP ជាមួយ MCP (Streamable HTTP)](../06-http-streaming/README.md) - ស្វែងយល់អំពីយន្តការដឹកជញ្ជូនផ្សេងទៀតដែលគាំទ្រសម្រាប់ម៉ាស៊ីនមេពីចម្ងាយ
- **កម្រិតខ្ពស់**: [ការអនុវត្តល្អបំផុតសម្រាប់សុវត្ថិភាព MCP](../../02-Security/README.md) - អនុវត្តសុវត្ថិភាពក្នុងម៉ាស៊ីនមេ MCP របស់អ្នក
- **ផលិតកម្ម**: [យុទ្ធសាស្ត្រដាក់ឱ្យប្រើប្រាស់](../09-deployment/README.md) - ដាក់ឱ្យប្រើម៉ាស៊ីនមេរបស់អ្នកក្នុងបរិស្ថានផលិតកម្ម

## ធនធានបន្ថែម

- [SSE](https://developer.mozilla.org/en-US/docs/Web/API/Server-sent_events)
- [លក្ខណៈបច្ចេកទេស MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/) - លក្ខណៈបច្ចេកទេសបច្ចុប្បន្ន
- [ឯកសារយោង MCP SDK](https://github.com/modelcontextprotocol) - ឯកសារយោង SDK សម្រាប់គ្រប់ភាសា
- [ឧទាហរណ៍ពីសហគមន៍](../../06-CommunityContributions/README.md) - ឧទាហរណ៍ម៉ាស៊ីនមេបន្ថែមពីសហគមន៍

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ការបដិសេធ**:
ឯកសារនេះត្រូវបានបម្លែងភាសា ដោយប្រើសេវាបម្លែងភាសា AI [Co-op Translator](https://github.com/Azure/co-op-translator)។ ទោះយើងខ្ញុំមានក្តីប្រាថ្នាឱ្យបានច្បាស់លាស់ តែសូមយល់ដឹងថាការបម្លែងដោយស្វ័យប្រវត្តិក៏អាចមានកំហុសឬភាពមិនត្រឹមត្រូវ។ ឯកសារដើមជាភាសាទីតាំងគួរត្រូវបានគេប្រើជាប្រភពច្បាស់លាស់។ សម្រាប់ព័ត៌មានសំខាន់ៗ សូមណែនាំឱ្យប្រើប្រាស់ការប្រែដោយមនុស្សជំនាញ។ យើងខ្ញុំមិនទទួលខុសត្រូវចំពោះការយល់ច្រឡំ ឬការបកស្រាយខុសបន្ទាប់ពីការប្រើប្រាស់ការបម្លែងនេះនោះទេ។
<!-- CO-OP TRANSLATOR DISCLAIMER END -->