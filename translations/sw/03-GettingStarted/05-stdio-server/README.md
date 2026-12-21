# Seva ya MCP yenye Usafirishaji wa stdio

Somo hili linahusu [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Kiwango:** Mwanzo. **Makadirio ya muda:** Dakika 45–90, bila kujumuisha usanidi.
**Sharti la awali:** [Seva yako ya kwanza](../01-first-server/README.md).

**Mfululizo:** [Iliyotangulia: VS Code](../04-vscode/README.md) |
[Inayofuata: Streamable HTTP](../06-http-streaming/README.md).

Tumia **stdio** mteja anapozindua mchakato wa seva ya ndani. Tumia
**Streamable HTTP** kwa seva inayopangishwa kando, yenye uthibitishaji
na vidhibiti vya usalama vya HTTP. Hakuna usafirishaji wowote ulio salama zaidi
au wa haraka zaidi kila mahali; chagua kulingana na mpaka wa upelekaji wako.

Usafirishaji wa stdio hubeba ujumbe wa MCP kupitia ingizo na matokeo ya kawaida
ya mchakato tanzu. Usafirishaji wa zamani wa HTTP+SSE umepitwa na wakati; hilo halimaanishi kuwa
majibu ya SSE ndani ya Streamable HTTP ya sasa yamepitwa na wakati.

## Muhtasari

Somo hili linaeleza jinsi ya kuunda na kutumia Seva za MCP kwa usafirishaji wa stdio.

## Malengo ya Kujifunza

Mwisho wa somo hili, utaweza:

- Kuunda Seva ya MCP kwa kutumia usafirishaji wa stdio.
- Kutafuta hitilafu katika Seva ya MCP kwa kutumia Inspector.
- Kutumia Seva ya MCP kupitia Visual Studio Code.
- Kuchagua stdio kwa mchakato wa ndani unaosimamiwa na mteja, na HTTP kwa seva inayopangishwa.


## Usafirishaji wa stdio - Jinsi Unavyofanya Kazi

Usafirishaji wa stdio ni mojawapo ya usafirishaji miwili ya kawaida katika MCP Specification
`2026-07-28`. Hivi ndivyo unavyofanya kazi:

- **Mawasiliano Rahisi**: Seva husoma ujumbe wa JSON-RPC kutoka kwa ingizo la kawaida (`stdin`) na hutuma ujumbe kupitia matokeo ya kawaida (`stdout`).
- **Unaotegemea Mchakato**: Mteja huzindua seva ya MCP kama mchakato tanzu.
- **Muundo wa Ujumbe**: Ujumbe ni maombi, arifa au majibu mahususi ya JSON-RPC, yaliyotenganishwa kwa mistari mipya.
- **Uwekaji wa kumbukumbu**: Seva INAWEZA kuandika mifuatano ya UTF-8 kwenye kosa la kawaida (`stderr`) kwa madhumuni ya uwekaji wa kumbukumbu.

### Mahitaji Muhimu:
- Ujumbe LAZIMA utenganishwe kwa mistari mipya na LAZIMA USIWE na mistari mipya iliyopachikwa
- Seva HAIRUHUSIWI kuandika chochote kwenye `stdout` ambacho si ujumbe halali wa MCP
- Mteja HAIRUHUSIWI kuandika chochote kwenye `stdin` ya seva ambacho si ujumbe halali wa MCP

### TypeScript

Mfano wa [TypeScript](#typescript-stdio-server-example) unatumia njia ya kisasa ya
kuhudumia badala ya muunganisho wa zamani wa kupeana salamu.

### Python

Maabara ya [Python](#step-1-create-a-basic-stdio-server) huunda `MCPServer`
(inayoitwa `FastMCP` katika SDK 1.x), husajili zana kwa kutumia mapambo ya msimbo na kuanzisha
usafirishaji wa stdio kwa kutumia `server.run(transport="stdio")`.

### .NET

Kipande hiki husanidi usafirishaji; mfano kamili ulio hapa chini pia
hufafanua darasa la `Tools` .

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

Tofauti na seva zinazotumia usafirishaji wa zamani wa HTTP+SSE, seva za stdio:

- Hazihitaji usanidi wa seva ya wavuti wala vituo vya mwisho vya HTTP
- Huzinduliwa kama michakato tanzu na mteja
- Huwasiliana kupitia mitiririko ya stdin/na stdout
- Ni rahisi zaidi kutekeleza na kutafuta hitilafu zake

## Zoezi: Kuunda Seva ya stdio

Ili kuunda seva yetu, tunahitaji kuzingatia mambo mawili:

- Mteja huzindua seva kama mchakato tanzu na huwasiliana nayo kupitia stdin/na stdout, kwa hiyo seva ya wavuti au vituo vya mwisho vya HTTP havihitajiki.
- stdout imetengwa kwa ajili ya ujumbe wa JSON-RPC, kwa hiyo kumbukumbu zote lazima ziandikwe kwenye stderr.

## Maabara: Kuunda seva rahisi ya MCP ya stdio

Katika maabara hii, unda seva ya ndani ya stdio yenye zana ambazo mteja wa MCP anaweza kuita.

### Masharti ya Awali

- Python 3.10 au toleo jipya zaidi
- MCP Python SDK: `pip install "mcp[cli]>=2.3.0,<3"`
- Uelewa wa msingi wa upangaji programu wa async

## Tofauti Muhimu na Mbinu ya SSE Iliyopitwa na Wakati

Hapa, mbinu iliyopitwa na wakati inamaanisha usafirishaji wa zamani wa HTTP+SSE, wala si
muundo wa majibu ya SSE unaotumiwa na Streamable HTTP.

**Usafirishaji wa stdio (Kiwango cha Sasa):**

- Muundo rahisi wa mchakato tanzu - mteja huzindua seva kama mchakato tanzu
- Mawasiliano kupitia stdin/na stdout kwa kutumia ujumbe wa JSON-RPC
- Hakuna haja ya kusanidi seva ya HTTP
- Hakuna kisikilizaji cha mtandao kwa mchakato wa seva ya ndani
- Utatuzi na uundaji rahisi zaidi

**Usafirishaji wa HTTP+SSE** (umepitwa na wakati tangu
[MCP 2025-03-26](https://modelcontextprotocol.io/specification/2025-03-26/basic/transports#backwards-compatibility)):

- Ulilazimisha seva ya HTTP yenye vituo vya mwisho vya SSE
- Usanidi changamano zaidi wenye miundombinu ya seva ya wavuti
- Mazingatio ya ziada ya usalama kwa vituo vya mwisho vya HTTP
- Sasa umebadilishwa na Streamable HTTP kwa hali za matumizi ya wavuti

### Kuunda seva yenye usafirishaji wa stdio

Ili kuunda seva yetu ya stdio, tunahitaji:

1. **Kuingiza maktaba zinazohitajika** - Tunahitaji vipengele vya seva ya MCP na usafirishaji wa stdio
2. **Kuunda mfano wa seva** - Kufafanua seva pamoja na uwezo wake
3. **Kufafanua zana** - Kuongeza utendakazi tunaotaka kufichua
4. **Kusanidi usafirishaji** - Kusanidi mawasiliano ya stdio
5. **Kuendesha seva** - Kuanzisha seva na kushughulikia ujumbe

Hebu tujenge hatua kwa hatua:

### Hatua ya 1: Kuunda seva ya msingi ya stdio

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

### Hatua ya 2: Kuongeza zana zaidi

Ongeza vitendaji hivi kwenye `server.py` kabla ya kizuizi cha `if __name__ == "__main__"`
. Vinginevyo seva itaanza kabla havijasajiliwa.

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

### Hatua ya 3: Kuendesha seva

Hifadhi msimbo kama `server.py` na uiendeshe kutoka kwenye mstari wa amri:

```bash
python server.py
```

Seva itaanza na kusubiri ingizo kutoka kwa stdin. Huwasiliana kwa kutumia ujumbe wa JSON-RPC kupitia usafirishaji wa stdio.

### Hatua ya 4: Kujaribu kwa kutumia Inspector

Unaweza kujaribu seva yako kwa kutumia MCP Inspector:

1. Anzisha Inspector: `npx @modelcontextprotocol/inspector@2.18.0 python server.py`
2. Chagua enzi ya itifaki ya **kisasa** na uunganishe kwenye seva yako
3. Jaribu zana ulizounda

## Kutafuta hitilafu katika seva yako ya stdio

### Kutumia MCP Inspector

MCP Inspector ni zana muhimu ya kutafuta hitilafu na kujaribu seva za MCP. Hivi ndivyo ya kuitumia na seva yako ya stdio:

1. **Endesha Inspector**:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0 python server.py
   ```

2. **Chagua hali ya itifaki ya kisasa na uunganishe**, kisha ujaribu seva yako:
   - Tazama uwezo wa seva
   - Jaribu zana kwa kutumia vigezo tofauti
   - Fuatilia ujumbe wa JSON-RPC
   - Tafuta matatizo ya muunganisho

Ikiwa sajili yako ya npm haitoi Inspector 2.18.0, angalia
[mbadala wa kuunda kutoka chanzo kwa CLI](../13-mcp-inspector/README.md#installation).

### Kutumia VS Code

Inspector huzindua mchakato wake wa seva. Uzinduzi tofauti wa utatuzi wa VS Code
huanzisha mchakato mwingine, kwa hiyo sehemu za kusimamisha utekelezaji hazitaona seva ya
Inspector. Tumia kumbukumbu za stderr au ambatisha kitatuzi kwenye mchakato ulioanzishwa na
mteja.

### Vidokezo vya kawaida vya kutafuta hitilafu

- Tumia `stderr` kwa uwekaji wa kumbukumbu - usiandike kamwe kwenye `stdout` kwa kuwa imetengwa kwa ajili ya ujumbe wa MCP
- Hakikisha ujumbe wote wa JSON-RPC umetenganishwa kwa mistari mipya
- Jaribu kwanza kwa zana rahisi kabla ya kuongeza utendakazi changamano
- Tumia Inspector kuthibitisha miundo ya ujumbe

<!-- markdownlint-disable-next-line MD033 -->
<a id="consuming-your-stdio-server-in-vs-code"></a>

## Unganisha seva yako ya stdio na Claude Desktop

Baada ya kuunda seva yako ya MCP ya stdio, unaweza kuiunganisha na Claude Desktop
kama seva pangishi tofauti ikiwa mteja wake wa MCP unaunga mkono toleo la itifaki la seva.
Kwa VS Code yenye Copilot, fuata
[somo la VS Code](../04-vscode/README.md) badala yake.

### Usanidi

1. **Ongeza ingizo la seva ya MCP** kwenye `%APPDATA%\Claude\claude_desktop_config.json`
   (Windows) au `~/Library/Application Support/Claude/claude_desktop_config.json`
   (Mac). Unda faili ikiwa haipo, na uhifadhi ingizo zilizopo.
   Badilisha njia ya mfano iwe njia kamili ya seva yako:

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

   Weka `command` iwe kitekelezi cha Python katika mazingira ambamo
   ulisakinisha vitegemezi vya seva. Tumia alama za kurudi nyuma zilizoepushwa katika njia za Windows
   kama `\\` katika JSON.

2. **Washa upya Claude**: Funga na ufungue tena Claude ili kupakia usanidi mpya wa seva.

3. **Jaribu muunganisho**: Anzisha mazungumzo na Claude na ujaribu kutumia zana za seva yako:
   - "Je, unaweza kunisalimu kwa kutumia zana ya salamu?"
   - "Hesabu jumla ya 15 na 27"
   - "Taarifa za seva ni zipi?"

### Mfano wa seva ya TypeScript ya stdio

Suluhisho la [TypeScript](solution/typescript/README.md) lililowekwa kwenye hifadhi hutekeleza zana hizi nne. Sehemu yake kamili ya kuanzia ni:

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

### Mfano wa seva ya .NET ya stdio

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

## Muhtasari

Katika somo hili lililosasishwa, umejifunza jinsi ya:

- Kuunda seva za ndani za MCP kwa kutumia usafirishaji wa sasa wa **stdio**
- Kutofautisha usafirishaji wa HTTP+SSE uliopitwa na wakati na stdio na Streamable HTTP
- Kuunda zana zinazoweza kuitwa na wateja wa MCP
- Kutafuta hitilafu kwenye seva yako kwa kutumia MCP Inspector
- Kuunganisha seva yako ya stdio na VS Code na Claude

stdio huepusha kufungua kisikilizaji cha HTTP kwa mchakato tanzu wa ndani. Hii
haibadilishi uidhinishaji, usanifu salama wa zana, au usafirishaji wa kisasa wa HTTP kwa
upelekaji wa mbali.


## Zoezi: Kujaribu seva yako ya stdio

Kwa kuwa sasa umeunda seva yako ya stdio, hebu tuijaribu ili kuhakikisha inafanya kazi ipasavyo.

### Masharti ya Awali

1. Hakikisha Node.js na npm zinapatikana kwa Inspector 2.18.0.
2. Hifadhi msimbo wa seva yako kama `server.py`.

### Kujaribu kwa kutumia Inspector

1. **Anzisha Inspector pamoja na seva yako**:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0 python server.py
   ```

2. **Fungua kiolesura cha wavuti**, chagua hali ya itifaki ya kisasa, kisha uunganishe.

3. **Jaribu zana**: 
   - Jaribu zana ya `get_greeting` kwa majina tofauti
   - Jaribu zana ya `calculate_sum` kwa nambari mbalimbali
   - Ite zana ya `get_server_info` ili kuona metadata ya seva

4. **Fuatilia mawasiliano**: Inspector huonyesha ujumbe wa JSON-RPC unaobadilishana kati ya mteja na seva.

### Unachopaswa kuona

Seva yako inapoanza ipasavyo, unapaswa kuona:
- Uwezo wa seva umeorodheshwa katika Inspector
- Zana zinazopatikana za kujaribu
- Mabadilishano ya ujumbe wa JSON-RPC yaliyofaulu
- Majibu ya zana yakionyeshwa kwenye kiolesura

### Matatizo ya Kawaida na Suluhisho

**Seva haianzi:**
- Hakikisha vitegemezi vyote vimesakinishwa: `pip install "mcp[cli]>=2.3.0,<3"`
- Thibitisha sintaksia na ujongezaji wa Python
- Tafuta ujumbe wa hitilafu kwenye koni

**Zana hazionekani:**
- Hakikisha mapambo ya msimbo ya `@server.tool()` yapo
- Hakikisha vitendaji vya zana vimefafanuliwa kabla ya `main()`
- Thibitisha kuwa seva imesanidiwa ipasavyo

**Matatizo ya muunganisho:**
- Hakikisha seva inatumia usafirishaji wa stdio ipasavyo
- Hakikisha hakuna michakato mingine inayoingilia
- Thibitisha sintaksia ya amri ya Inspector

## Kazi

Ongeza zana ya ndani kwenye seva yako na uijaribu kwa ingizo kadhaa. Ukiamua
kuita API ya nje, epuka kutuma data nyeti na ichukulie
majibu yake kuwa yasiyoaminika.
## Suluhisho

[Suluhisho](./solution/README.md) Hili hapa suluhisho linalowezekana lenye msimbo unaofanya kazi.

## Mambo Muhimu ya Kukumbuka

Mambo muhimu ya kukumbuka kutoka kwenye sura hii ni haya:

- Usafirishaji wa stdio ndiyo njia inayopendekezwa kwa seva za ndani za MCP.
- Usafirishaji wa stdio huwezesha mawasiliano rahisi kati ya seva na wateja wa MCP kwa kutumia mitiririko ya kawaida ya ingizo na matokeo.
- Unaweza kutumia Inspector na Visual Studio Code kutumia seva za stdio moja kwa moja, hivyo kurahisisha utatuzi na ujumuishaji.

## Kagua uelewa wako

Seva ya stdio inapaswa kuandika kumbukumbu za uchunguzi wapi? Tumia stderr; stdout hubeba
ujumbe wa MCP kwenda kwa mteja.

## Mifano 

- [Kikokotoo cha Java](../samples/java/calculator/README.md)
- [Kikokotoo cha .NET](../../../../03-GettingStarted/samples/csharp)
- [Kikokotoo cha JavaScript](../samples/javascript/README.md)
- [Kikokotoo cha TypeScript](../samples/typescript/README.md)
- [Kikokotoo cha Python](../../../../03-GettingStarted/samples/python) 

## Kinachofuata

Kwa kuwa sasa umejifunza jinsi ya kuunda seva za MCP kwa usafirishaji wa stdio, unaweza kuchunguza mada za kina zaidi:

- **Inayofuata**: [Utiririshaji wa HTTP kwa MCP (Streamable HTTP)](../06-http-streaming/README.md) - Jifunze kuhusu utaratibu mwingine wa usafirishaji unaoungwa mkono kwa seva za mbali
- **Ya Kina**: [Mbinu Bora za Usalama wa MCP](../../02-Security/README.md) - Tekeleza usalama katika seva zako za MCP
- **Uzalishaji**: [Mikakati ya Upelekaji](../09-deployment/README.md) - Peleka seva zako kwa matumizi ya uzalishaji

## Nyenzo za Ziada

- [SSE](https://developer.mozilla.org/en-US/docs/Web/API/Server-sent_events)
- [MCP Specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/) - Specification ya sasa
- [Nyaraka za MCP SDK](https://github.com/modelcontextprotocol) - Marejeo ya SDK kwa lugha zote
- [Mifano ya Jumuiya](../../06-CommunityContributions/README.md) - Mifano zaidi ya seva kutoka kwa jumuiya

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->