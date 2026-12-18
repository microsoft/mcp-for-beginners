# MCP Server na may stdio Transport

Tinatarget ng araling ito ang [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Antas:** Baguhan. **Tinatayang tagal:** 45–90 minuto, hindi kasama ang pag-setup.
**Kinakailangan:** [Ang una mong server](../01-first-server/README.md).

**Paglalakbay:** [Nakaraan: VS Code](../04-vscode/README.md) |
[Susunod: Streamable HTTP](../06-http-streaming/README.md).

Gamitin ang **stdio** kapag naglulunsad ang isang client ng lokal na proseso ng server. Gamitin ang
**Streamable HTTP** para sa server na naka-host nang hiwalay, na may authentication
at mga kontrol sa seguridad ng HTTP. Walang transport na laging mas ligtas
o mas mabilis; pumili batay sa hangganan ng iyong deployment.

Nagdadala ang stdio transport ng mga MCP message sa pamamagitan ng standard
input at output ng child process. Hindi na ginagamit ang legacy na HTTP+SSE transport; hindi nito
ibig sabihing hindi na ginagamit ang mga SSE response sa kasalukuyang Streamable HTTP.

## Pangkalahatang-ideya

Saklaw ng araling ito kung paano bumuo at gumamit ng mga MCP Server gamit ang stdio transport.

## Mga Layunin sa Pagkatuto

Sa pagtatapos ng araling ito, magagawa mong:

- Bumuo ng MCP Server gamit ang stdio transport.
- Mag-debug ng MCP Server gamit ang Inspector.
- Gumamit ng MCP Server sa Visual Studio Code.
- Piliin ang stdio para sa lokal na prosesong pinamamahalaan ng client at HTTP para sa naka-host na server.


## stdio Transport - Paano Ito Gumagana

Ang stdio transport ay isa sa dalawang karaniwang transport sa MCP Specification
`2026-07-28`. Ganito ito gumagana:

- **Payak na Komunikasyon**: Nagbabasa ang server ng mga JSON-RPC message mula sa standard input (`stdin`) at nagpapadala ng mga message sa standard output (`stdout`).
- **Batay sa Proseso**: Inilulunsad ng client ang MCP server bilang subprocess.
- **Format ng Message**: Mga indibidwal na JSON-RPC request, notification, o response ang mga message, na pinaghihiwalay ng mga newline.
- **Pag-log**: MAAARING magsulat ang server ng mga UTF-8 string sa standard error (`stderr`) para sa pag-log.

### Mahahalagang Kinakailangan:
- DAPAT paghiwalayin ng mga newline ang mga message at HINDI DAPAT maglaman ang mga ito ng mga naka-embed na newline
- HINDI DAPAT magsulat ang server ng anuman sa `stdout` na hindi wastong MCP message
- HINDI DAPAT magsulat ang client ng anuman sa `stdin` ng server na hindi wastong MCP message

### TypeScript

Ginagamit ng [halimbawa sa TypeScript](#typescript-stdio-server-example) ang makabagong
entry sa paghatid sa halip na legacy na koneksiyong handshake.

### Python

Ginagawa ng [Python lab](#step-1-create-a-basic-stdio-server) ang isang `MCPServer`
(na tinatawag na `FastMCP` sa SDK 1.x), nagpaparehistro ng mga tool gamit ang mga decorator at sinisimulan ang
stdio transport gamit ang `server.run(transport="stdio")`.

### .NET

Kino-configure ng bahaging ito ang transport; tinutukoy din ng kumpletong halimbawa sa ibaba ang
klase na `Tools` .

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

Hindi tulad ng mga server na gumagamit ng legacy na HTTP+SSE transport, ang mga stdio server ay:

- Hindi nangangailangan ng pag-setup ng web server o mga HTTP endpoint
- Inilulunsad ng client bilang mga subprocess
- Nakikipag-ugnayan sa pamamagitan ng mga stream na stdin/at stdout
- Mas madaling ipatupad at i-debug

## Ehersisyo: Paglikha ng stdio Server

Para magawa ang server natin, kailangan nating tandaan ang dalawang bagay:

- Inilulunsad ng client ang server bilang subprocess at nakikipag-ugnayan dito sa pamamagitan ng stdin/at stdout, kaya hindi kailangan ng web server o mga HTTP endpoint.
- Nakalaan ang stdout para sa mga JSON-RPC message, kaya sa stderr dapat mapunta ang lahat ng pag-log.

## Lab: Paglikha ng simpleng MCP stdio server

Sa lab na ito, lumikha ng lokal na stdio server na may mga tool na matatawagan ng MCP client.

### Mga Kinakailangan

- Python 3.10 o mas bago
- MCP Python SDK: `pip install "mcp[cli]>=2.3.0,<3"`
- Pangunahing pag-unawa sa async programming

## Mahahalagang pagkakaiba sa hindi na ginagamit na SSE na paraan

Dito, ang hindi na ginagamit na paraan ay tumutukoy sa legacy na HTTP+SSE transport, hindi sa
format ng SSE response na ginagamit ng Streamable HTTP.

**Stdio Transport (Kasalukuyang Pamantayan):**

- Simpleng subprocess model - inilulunsad ng client ang server bilang child process
- Komunikasyon sa pamamagitan ng stdin/at stdout gamit ang mga JSON-RPC message
- Hindi kailangan ang pag-setup ng HTTP server
- Walang network listener para sa lokal na proseso ng server
- Mas madaling mag-debug at mag-develop

**HTTP+SSE transport** (hindi na ginagamit mula noong
[MCP 2025-03-26](https://modelcontextprotocol.io/specification/2025-03-26/basic/transports#backwards-compatibility)):

- Nangangailangan ng HTTP server na may mga SSE endpoint
- Mas komplikadong pag-setup na may imprastraktura ng web server
- Mga karagdagang konsiderasyon sa seguridad para sa mga HTTP endpoint
- Pinalitan na ito ng Streamable HTTP para sa mga sitwasyong gumagamit ng web

### Paglikha ng server gamit ang stdio transport

Para magawa ang stdio server natin, kailangan nating:

1. **I-import ang mga kinakailangang library** - Kailangan natin ang mga bahagi ng MCP server at stdio transport
2. **Gumawa ng instance ng server** - Itakda ang mga kakayahan ng server
3. **Tukuyin ang mga tool** - Idagdag ang mga pagpapaandar na gusto nating ilantad
4. **I-set up ang transport** - I-configure ang komunikasyon sa stdio
5. **Patakbuhin ang server** - Simulan ang server at pangasiwaan ang mga message

Buuin natin ito nang paisa-isang hakbang:

### Hakbang 1: Gumawa ng pangunahing stdio server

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

### Hakbang 2: Magdagdag ng iba pang tool

Idagdag ang mga function na ito sa `server.py` bago ang `if __name__ == "__main__"`
block. Kung hindi, magsisimula ang server bago mairehistro ang mga ito.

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

### Hakbang 3: Pagpapatakbo ng server

I-save ang code bilang `server.py` at patakbuhin ito mula sa command line:

```bash
python server.py
```

Magsisimula ang server at maghihintay ng input mula sa stdin. Nakikipag-ugnayan ito gamit ang mga JSON-RPC message sa stdio transport.

### Hakbang 4: Pagsubok gamit ang Inspector

Maaari mong subukan ang server mo gamit ang MCP Inspector:

1. Simulan ang Inspector: `npx @modelcontextprotocol/inspector@2.18.0 python server.py`
2. Piliin ang **makabagong** panahon ng protocol at kumonekta sa server mo
3. Subukan ang mga tool na ginawa mo

## Pag-debug sa stdio server mo

### Paggamit sa MCP Inspector

Mahalagang tool ang MCP Inspector para sa pag-debug at pagsubok ng mga MCP server. Ganito ito gamitin sa stdio server mo:

1. **Patakbuhin ang Inspector**:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0 python server.py
   ```

2. **Piliin ang makabagong protocol mode at kumonekta**, pagkatapos ay subukan ang server mo:
   - Tingnan ang mga kakayahan ng server
   - Subukan ang mga tool gamit ang iba't ibang parameter
   - Subaybayan ang mga JSON-RPC message
   - I-debug ang mga problema sa koneksiyon

Kung hindi ibinibigay ng npm registry mo ang Inspector 2.18.0, tingnan ang
[alternatibong pagbuo mula sa CLI source](../13-mcp-inspector/README.md#installation).

### Paggamit sa VS Code

Inilulunsad ng Inspector ang sarili nitong proseso ng server. Nagsisimula ang hiwalay na VS Code debug launch ng ibang proseso, kaya hindi mamamasdan ng mga breakpoint nito ang server ng Inspector. Gumamit ng mga stderr log o mag-attach ng debugger sa prosesong inilunsad ng
client.
Gumamit ng mga stderr log o mag-attach ng debugger sa prosesong inilunsad ng
client.

### Mga karaniwang tip sa pag-debug

- Gamitin ang `stderr` para sa pag-log - huwag kailanman magsulat sa `stdout` dahil nakalaan ito para sa mga MCP message
- Tiyaking pinaghihiwalay ng newline ang lahat ng JSON-RPC message
- Subukan muna ang mga simpleng tool bago magdagdag ng masalimuot na functionality
- Gamitin ang Inspector para tiyakin ang mga format ng message

<!-- markdownlint-disable-next-line MD033 -->
<a id="consuming-your-stdio-server-in-vs-code"></a>

## Ikonekta ang stdio server mo sa Claude Desktop

Kapag nagawa mo na ang MCP stdio server mo, maaari mo itong ikonekta sa Claude Desktop
bilang hiwalay na host kung sinusuportahan ng MCP client nito ang bersiyon ng protocol ng server.
Para sa VS Code na may Copilot, sundin ang
[aralin sa VS Code](../04-vscode/README.md) sa halip.

### Configuration

1. **Magdagdag ng entry ng MCP server** sa `%APPDATA%\Claude\claude_desktop_config.json`
   (Windows) o `~/Library/Application Support/Claude/claude_desktop_config.json`
   (Mac). Gawin ang file kung wala pa ito, at panatilihin ang mga kasalukuyang entry.
   Palitan ang halimbawang path ng ganap na path papunta sa server mo:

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

   Itakda ang `command` sa Python executable sa environment kung saan mo
   in-install ang mga dependency ng server. I-escape ang mga backslash sa mga Windows path
   bilang `\\` sa JSON.

2. **I-restart ang Claude**: Isara at buksan muli ang Claude para mai-load ang bagong configuration ng server.

3. **Subukan ang koneksiyon**: Magsimula ng pakikipag-usap kay Claude at subukang gamitin ang mga tool ng server mo:
   - "Maaari mo ba akong batiin gamit ang greeting tool?"
   - "Kuwentahin ang suma ng 15 at 27"
   - "Ano ang impormasyon ng server?"

### Halimbawa ng TypeScript stdio server

Ipinapatupad ng naka-check in na [solusyon sa TypeScript](solution/typescript/README.md) ang apat na tool na ito. Narito ang kumpletong entry point nito:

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

### Halimbawa ng .NET stdio server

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

## Buod

Sa na-update na araling ito, natutuhan mo kung paano:

- Bumuo ng mga lokal na MCP server gamit ang kasalukuyang **stdio transport**
- Ihiwalay ang hindi na ginagamit na HTTP+SSE transport sa stdio at Streamable HTTP
- Gumawa ng mga tool na matatawagan ng mga MCP client
- I-debug ang server mo gamit ang MCP Inspector
- Isama ang stdio server mo sa VS Code at Claude

Iniiwasan ng Stdio ang pagbubukas ng HTTP listener para sa lokal na child process. Hindi nito
pinapalitan ang authorization, ligtas na disenyo ng tool, o ang makabagong HTTP transport para sa
mga remote deployment.


## Ehersisyo: Pagsubok sa stdio server mo

Ngayong nagawa mo na ang stdio server mo, subukan natin ito para matiyak na gumagana ito nang tama.

### Mga Kinakailangan

1. Tiyaking may Node.js at npm ka para sa Inspector 2.18.0.
2. I-save ang code ng server mo bilang `server.py`.

### Pagsubok gamit ang Inspector

1. **Simulan ang Inspector kasama ang server mo**:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0 python server.py
   ```

2. **Buksan ang web interface**, piliin ang makabagong protocol mode, at kumonekta.

3. **Subukan ang mga tool**: 
   - Subukan ang `get_greeting` tool gamit ang iba't ibang pangalan
   - Subukan ang `calculate_sum` tool gamit ang iba't ibang numero
   - Tawagin ang `get_server_info` tool para makita ang metadata ng server

4. **Subaybayan ang komunikasyon**: Ipinapakita ng Inspector ang mga JSON-RPC message na ipinagpapalitan ng client at server.

### Mga dapat mong makita

Kapag tama ang pagsisimula ng server mo, dapat mong makita ang:
- Mga kakayahan ng server na nakalista sa Inspector
- Mga tool na magagamit para subukan
- Matagumpay na pagpapalitan ng mga JSON-RPC message
- Mga response ng tool na ipinapakita sa interface

### Mga karaniwang problema at solusyon

**Hindi nagsisimula ang server:**
- Tiyaking naka-install ang lahat ng dependency: `pip install "mcp[cli]>=2.3.0,<3"`
- Tiyakin ang syntax at indentation ng Python
- Hanapin ang mga mensahe ng error sa console

**Hindi lumalabas ang mga tool:**
- Tiyaking naroon ang mga `@server.tool()` decorator
- Tiyaking natukoy ang mga function ng tool bago ang `main()`
- Tiyaking wastong naka-configure ang server

**Mga problema sa koneksiyon:**
- Tiyaking ginagamit nang tama ng server ang stdio transport
- Tiyaking walang ibang prosesong nakikialam
- Tiyakin ang syntax ng command ng Inspector

## Takdang-aralin

Magdagdag ng lokal na tool sa server mo at subukan ito gamit ang ilang input. Kung
pipiliin mong tumawag sa panlabas na API, iwasang magpadala ng sensitibong data at ituring na hindi pinagkakatiwalaan ang
tugon nito.
## Solusyon

[Solusyon](./solution/README.md) Narito ang isang posibleng solusyon na may gumaganang code.

## Mahahalagang Punto

Ang mga sumusunod ang mahahalagang puntong dapat tandaan mula sa kabanatang ito:

- Ang stdio transport ang inirerekomendang mekanismo para sa mga lokal na MCP server.
- Nagbibigay-daan ang stdio transport sa tuluy-tuloy na komunikasyon ng mga MCP server at client gamit ang mga stream ng standard input at output.
- Maaari mong gamitin ang Inspector at Visual Studio Code para direktang gumamit ng mga stdio server, kaya madali ang pag-debug at integrasyon.

## Suriin ang iyong pag-unawa

Saan dapat magsulat ng mga diagnostic log ang stdio server? Gamitin ang stderr; nagdadala ang stdout ng
mga MCP message papunta sa client.

## Mga Halimbawa 

- [Java Calculator](../samples/java/calculator/README.md)
- [.NET Calculator](../../../../03-GettingStarted/samples/csharp)
- [JavaScript Calculator](../samples/javascript/README.md)
- [TypeScript Calculator](../samples/typescript/README.md)
- [Python Calculator](../../../../03-GettingStarted/samples/python) 

## Ano ang susunod

Ngayong natutuhan mo na kung paano bumuo ng mga MCP server gamit ang stdio transport, maaari mong pag-aralan ang mas masasalimuot na paksa:

- **Susunod**: [HTTP Streaming gamit ang MCP (Streamable HTTP)](../06-http-streaming/README.md) - Alamin ang isa pang sinusuportahang mekanismo ng transport para sa mga remote server
- **Mas Abante**: [Mga Pinakamahusay na Kasanayan sa Seguridad ng MCP](../../02-Security/README.md) - Magpatupad ng seguridad sa mga MCP server mo
- **Production**: [Mga Estratehiya sa Deployment](../09-deployment/README.md) - I-deploy ang mga server mo para magamit sa production

## Mga Karagdagang Mapagkukunan

- [SSE](https://developer.mozilla.org/en-US/docs/Web/API/Server-sent_events)
- [MCP Specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/) - Kasalukuyang specification
- [Dokumentasyon ng MCP SDK](https://github.com/modelcontextprotocol) - Mga sanggunian sa SDK para sa lahat ng wika
- [Mga Halimbawa ng Komunidad](../../06-CommunityContributions/README.md) - Higit pang halimbawa ng server mula sa komunidad

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->