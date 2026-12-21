# MCP-server stdio-edastusega

See õppetund käsitleb [MCP spetsifikatsiooni 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Tase:** Algaja. **Eeldatav kestus:** 45–90 minutit, seadistusaeg välja arvatud.
**Eeltingimus:** [Sinu esimene server](../01-first-server/README.md).

**Teekond:** [Eelmine: VS Code](../04-vscode/README.md) |
[Järgmine: Streamable HTTP](../06-http-streaming/README.md).

Kasuta **stdio-t** kui klient käivitab kohaliku serveriprotsessi. Kasuta
**Streamable HTTP-d** eraldi majutatud serveri korral koos autentimise
ja HTTP turvakontrollidega. Kumbki edastusviis pole alati turvalisem
ega kiirem; vali see vastavalt oma juurutuspiirile.

stdio-edastus kannab MCP-sõnumeid alamprotsessi standardse
sisendi ja väljundi kaudu. Pärand-HTTP+SSE-edastus on aegunud; see ei tähenda, et
aegunud oleks SSE-vastuste kasutamine praeguses Streamable HTTP-s.

## Ülevaade

Selles õppetunnis käsitletakse stdio-edastusega MCP-serverite loomist ja kasutamist.

## Õpieesmärgid

Selle õppetunni lõpuks oskad:

- luua MCP-serveri stdio-edastusega.
- siluda MCP-serverit Inspectori abil.
- kasutada MCP-serverit Visual Studio Code'is.
- valida stdio kliendi hallatava kohaliku protsessi jaoks ja HTTP majutatud serveri jaoks.


## stdio-edastus – kuidas see töötab

stdio-edastus on üks kahest MCP spetsifikatsioonis määratletud standardsest edastusviisist
`2026-07-28`. See toimib järgmiselt:

- **Lihtne side**: Server loeb JSON-RPC-sõnumeid standardsisendist (`stdin`) ja saadab sõnumid standardväljundisse (`stdout`).
- **Protsessipõhine**: Klient käivitab MCP-serveri alamprotsessina.
- **Sõnumivorming**: Sõnumid on üksikud JSON-RPC päringud, teavitused või vastused, mis on eraldatud reavahetustega.
- **Logimine**: Server VÕIB kirjutada UTF-8 stringe standardveaväljundisse (`stderr`) logimiseks.

### Põhinõuded:
- Sõnumid PEAVAD olema eraldatud reavahetustega ega TOHI sisaldada reavahetusi sõnumi sees
- Server EI TOHI kirjutada midagi `stdout` mis pole kehtiv MCP-sõnum
- Klient EI TOHI serverisse kirjutada midagi `stdin` mis pole kehtiv MCP-sõnum

### TypeScript

See [TypeScripti näide](#typescript-stdio-server-example) kasutab tänapäevast
teenindamise sisendpunkti, mitte pärandkäepigistuse ühendust.

### Python

See [Pythoni laboritöö](#step-1-create-a-basic-stdio-server) loob ühe `MCPServer`
(nimega `FastMCP` SDK 1.x-is), registreerib tööriistad dekoraatoritega ja käivitab
stdio-edastuse kasutades `server.run(transport="stdio")`.

### .NET

See fragment seadistab edastusviisi; allolev täielik näide määratleb ka
klassi `Tools` .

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

Erinevalt serveritest, mis kasutavad pärand-HTTP+SSE-edastust, stdio-serverid:

- ei vaja veebiserveri seadistamist ega HTTP-lõpp-punkte
- käivitatakse kliendi poolt alamprotsessidena
- suhtlevad stdin-/ja stdout-voogude kaudu
- on lihtsamini teostatavad ja silutavad

## Harjutus: stdio-serveri loomine

Serveri loomiseks peame silmas pidama kahte asja:

- Klient käivitab serveri alamprotsessina ja suhtleb sellega stdin-i/ja stdout-i kaudu, seega pole veebiserverit ega HTTP-lõpp-punkte vaja.
- stdout on reserveeritud JSON-RPC-sõnumitele, seega tuleb kogu logimine suunata stderr-i.

## Laboritöö: lihtsa MCP stdio-serveri loomine

Selles laboritöös loo kohalik stdio-server tööriistadega, mida MCP-klient saab kasutada.

### Eeltingimused

- Python 3.10 või uuem
- MCP Pythoni SDK: `pip install "mcp[cli]>=2.3.0,<3"`
- Asünkroonse programmeerimise põhiteadmised

## Peamised erinevused aegunud SSE-lahendusest

Siin tähendab aegunud lahendus pärand-HTTP+SSE-edastust, mitte
SSE-vastuse vormingut, mida kasutab Streamable HTTP.

**stdio-edastus (Praegune standard):**

- Lihtne alamprotsessimudel – klient käivitab serveri alamprotsessina
- Side stdin-i/ja stdout-i kaudu JSON-RPC-sõnumitega
- HTTP-serveri seadistamine pole vajalik
- kohalik serveriprotsess ei ava võrguühenduste kuulajat
- silumine ja arendus on lihtsamad

**HTTP+SSE-edastus** (aegunud alates versioonist
[MCP 2025-03-26](https://modelcontextprotocol.io/specification/2025-03-26/basic/transports#backwards-compatibility)):

- Vajalik on HTTP-server koos SSE-lõpp-punktidega
- Veebiserveri taristuga keerukam seadistus
- HTTP-lõpp-punktidega kaasnevad täiendavad turvakaalutlused
- Veebipõhiste stsenaariumide puhul on selle nüüd asendanud Streamable HTTP

### stdio-edastusega serveri loomine

stdio-serveri loomiseks peame:

1. **importima vajalikud teegid** – vajame MCP-serveri komponente ja stdio-edastust
2. **looma serveri eksemplari** – määratlema serveri võimalused
3. **määratlema tööriistad** – lisama funktsionaalsuse, mida soovime avaldada
4. **seadistama edastusviisi** – konfigureerima stdio-side
5. **käivitama serveri** – käivitama serveri ja töötlema sõnumeid

Koostame selle sammhaaval:

### 1. samm: lihtsa stdio-serveri loomine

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

### 2. samm: tööriistade lisamine

Lisa need funktsioonid faili `server.py` enne `if __name__ == "__main__"`
plokki. Muidu käivitub server enne nende registreerimist.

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

### 3. samm: serveri käivitamine

Salvesta kood nimega `server.py` ja käivita see käsurealt:

```bash
python server.py
```

Server käivitub ja jääb stdin-ist sisendit ootama. Side toimub JSON-RPC-sõnumitega stdio-edastuse kaudu.

### 4. samm: testimine Inspectoriga

Saad oma serverit testida MCP Inspectoriga:

1. Käivita Inspector: `npx @modelcontextprotocol/inspector@2.18.0 python server.py`
2. Vali **tänapäevane** protokolliajastu ja loo ühendus serveriga
3. Testi loodud tööriistu

## stdio-serveri silumine

### MCP Inspectori kasutamine

MCP Inspector on väärtuslik tööriist MCP-serverite silumiseks ja testimiseks. Stdio-serveriga saad seda kasutada järgmiselt:

1. **Käivita Inspector**:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0 python server.py
   ```

2. **Vali tänapäevane protokollirežiim ja loo ühendus**, seejärel testi serverit:
   - Vaata serveri võimalusi
   - Testi tööriistu erinevate parameetritega
   - Jälgi JSON-RPC-sõnumeid
   - Siluge ühendusprobleeme

Kui sinu npm-i registris pole Inspector 2.18.0 saadaval, vaata
[alternatiivi, milleks on lähtekoodi koostamine CLI abil](../13-mcp-inspector/README.md#installation).

### VS Code'i kasutamine

Inspector käivitab oma serveriprotsessi. VS Code'i eraldi silumiskäivitus
käivitab teise protsessi, mistõttu selle katkestuspunktid ei jälgi Inspectori
serverit. Kasuta stderr-logisid või lisa silur protsessi külge, mille käivitab
klient.

### Levinud silumisnõuanded

- Kasuta logimiseks `stderr` – ära kunagi kirjuta `stdout` sinna, sest see on reserveeritud MCP-sõnumitele
- Veendu, et kõik JSON-RPC-sõnumid oleksid reavahetustega eraldatud
- Enne keeruka funktsionaalsuse lisamist testi esmalt lihtsate tööriistadega
- Kasuta sõnumivormingute kontrollimiseks Inspectorit

<!-- markdownlint-disable-next-line MD033 -->
<a id="consuming-your-stdio-server-in-vs-code"></a>

## Ühenda stdio-server Claude Desktopiga

Kui oled MCP stdio-serveri valmis ehitanud, saad ühendada selle Claude Desktopiga
eraldi hostina, kui selle MCP-klient toetab serveri protokolliversiooni.
VS Code'i ja Copiloti puhul järgi
[VS Code'i õppetundi](../04-vscode/README.md) selle asemel.

### Konfigureerimine

1. **Lisa MCP-serveri kirje** faili `%APPDATA%\Claude\claude_desktop_config.json`
   (Windowsis) või `~/Library/Application Support/Claude/claude_desktop_config.json`
   (Macis). Loo fail, kui seda pole olemas, ja säilita olemasolevad kirjed.
   Asenda näidistee serveri absoluutse teega:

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

   Määra `command` Pythoni käivitatava faili teeks keskkonna, kuhu
   serveri sõltuvused paigaldasid. Windowsi teedes paomärgi kurakaldkriipsud
   nii `\\` nagu JSON-is.

2. **Taaskäivita Claude**: Uue serverikonfiguratsiooni laadimiseks sulge Claude ja ava see uuesti.

3. **Ühenduse testimine**: Alusta Claude'iga vestlust ja proovi kasutada serveri tööriistu:
   - „Kas saad mind tervitada tervitustööriista abil?“
   - „Arvuta 15 ja 27 summa“
   - „Mis on serveri teave?“

### TypeScripti stdio-serveri näide

Versioonihalduses olev [TypeScripti lahendus](solution/typescript/README.md) rakendab need neli tööriista. Selle täielik sisendpunkt on järgmine:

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

### .NET-i stdio-serveri näide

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

## Kokkuvõte

Selles ajakohastatud õppetunnis õppisid, kuidas:

- luua kohalikke MCP-servereid praeguse **stdio-edastuse abil**
- eristada aegunud HTTP+SSE-edastust stdio- ja Streamable HTTP-edastusest
- luua tööriistu, mida MCP-kliendid saavad kasutada
- siluda serverit MCP Inspectori abil
- integreerida stdio-serverit VS Code'i ja Claude'iga

Stdio väldib kohaliku alamprotsessi jaoks HTTP-ühenduste kuulaja avamist. See ei
asenda autoriseerimist, tööriistade turvalist kujundamist ega tänapäevast HTTP-edastust
kaugrakenduste jaoks.


## Harjutus: stdio-serveri testimine

Nüüd, kui oled stdio-serveri valmis ehitanud, testime, kas see töötab õigesti.

### Eeltingimused

1. Inspector 2.18.0 jaoks peab Node.js ja npm olema saadaval.
2. Salvesta serveri kood nimega `server.py`.

### Testimine Inspectoriga

1. **Käivita Inspector koos oma serveriga**:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0 python server.py
   ```

2. **Ava veebiliides**, vali tänapäevane protokollirežiim ja loo ühendus.

3. **Testi tööriistu**: 
   - Proovi `get_greeting` tööriista erinevate nimedega
   - Testi `calculate_sum` tööriista eri arvudega
   - Kutsu `get_server_info` tööriista serveri metaandmete vaatamiseks

4. **Jälgi sidet**: Inspector kuvab kliendi ja serveri vahel vahetatavad JSON-RPC-sõnumid.

### Mida peaksid nägema

Kui server käivitub õigesti, peaksid nägema järgmist:
- Inspectoris loetletud serveri võimalused
- Testimiseks saadaval olevad tööriistad
- Edukas JSON-RPC-sõnumivahetus
- Liideses kuvatavad tööriistade vastused

### Levinud probleemid ja lahendused

**Server ei käivitu:**
- Kontrolli, kas kõik sõltuvused on installitud: `pip install "mcp[cli]>=2.3.0,<3"`
- Kontrolli Pythoni süntaksit ja taanet
- Otsi konsoolist veateateid

**Tööriistu ei kuvata:**
- Veendu, et olemas oleksid `@server.tool()` dekoraatorid
- Kontrolli, et tööriistafunktsioonid oleksid määratletud enne `main()`
- Veendu, et server oleks õigesti konfigureeritud

**Ühendusprobleemid:**
- Veendu, et server kasutaks õigesti stdio-edastust
- Kontrolli, et teised protsessid ei segaks tööd
- Kontrolli Inspectori käsu süntaksit

## Ülesanne

Lisa serverisse kohalik tööriist ja testi seda mitme sisendiga. Kui otsustad
kutsuda välist API-t, väldi tundlike andmete saatmist ja käsitle selle
vastust ebausaldusväärsena.
## Lahendus

[Lahendus](./solution/README.md) Siin on üks võimalik lahendus töötava koodiga.

## Põhipunktid

Selle peatüki peamised õppetunnid on järgmised:

- stdio-edastus on kohalike MCP-serverite jaoks soovitatav lahendus.
- stdio-edastus võimaldab MCP-serverite ja klientide vahel sujuvat suhtlust standardsete sisend- ja väljundvoogude kaudu.
- stdio-servereid saab vahetult kasutada nii Inspectori kui ka Visual Studio Code'iga, mis muudab silumise ja integreerimise lihtsaks.

## Kontrolli oma teadmisi

Kuhu peaks stdio-server kirjutama diagnostikalogid? Kasuta stderr-i; stdout edastab
MCP-sõnumid kliendile.

## Näited 

- [Java kalkulaator](../samples/java/calculator/README.md)
- [.NET-i kalkulaator](../../../../03-GettingStarted/samples/csharp)
- [JavaScripti kalkulaator](../samples/javascript/README.md)
- [TypeScripti kalkulaator](../samples/typescript/README.md)
- [Pythoni kalkulaator](../../../../03-GettingStarted/samples/python) 

## Mis järgmiseks

Nüüd, kui oled õppinud looma MCP-servereid stdio-edastusega, saad tutvuda keerukamate teemadega:

- **Järgmine**: [HTTP-voogedastus MCP-ga (Streamable HTTP)](../06-http-streaming/README.md) – tutvu muu toetatud edastusviisiga kaugserverite jaoks
- **Edasijõudnutele**: [MCP turvalisuse parimad tavad](../../02-Security/README.md) – rakenda oma MCP-serverites turvameetmeid
- **Tootmiskeskkond**: [Juurutusstrateegiad](../09-deployment/README.md) – juuruta serverid tootmiskasutuseks

## Lisaressursid

- [SSE](https://developer.mozilla.org/en-US/docs/Web/API/Server-sent_events)
- [MCP spetsifikatsioon 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/) – kehtiv spetsifikatsioon
- [MCP SDK dokumentatsioon](https://github.com/modelcontextprotocol) – kõigi keelte SDK-viited
- [Kogukonna näited](../../06-CommunityContributions/README.md) – kogukonna täiendavad serverinäited

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->