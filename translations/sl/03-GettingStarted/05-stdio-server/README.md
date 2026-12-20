# MCP strežnik s prenosom stdio

Ta lekcija je namenjena [specifikaciji MCP 2026&#45;07&#45;28](https://modelcontextprotocol.io/specification/2026-07-28).

**Raven:** Začetna&#46; **Predvideni čas:** 45–90 minut, brez časa za pripravo&#46;
**Predpogoj:** [Vaš prvi strežnik](../01-first-server/README.md).

**Pot:** [Prejšnja&#58; VS Code](../04-vscode/README.md) |
[Naslednja&#58; Streamable HTTP](../06-http-streaming/README.md).

Uporabite **stdio** ko odjemalec zažene lokalni strežniški proces&#46; Uporabite
**Streamable HTTP** za ločeno gostovani strežnik z avtentikacijo
in varnostnimi kontrolami HTTP&#46; Noben prenos ni vedno varnejši
ali hitrejši; izberite glede na mejo svoje uvedbe&#46;

Prenos stdio prenaša sporočila MCP prek standardnega
vhoda in izhoda podrejenega procesa&#46; Zastareli prenos HTTP&#43;SSE je opuščen; to pa ne pomeni, da je opuščen tudi SSE kot oblika
odgovorov v sodobnem prenosu Streamable HTTP&#46;

## Pregled

V tej lekciji boste izvedeli, kako zgraditi in uporabljati strežnike MCP s prenosom stdio&#46;

## Cilji učenja

Ob koncu te lekcije boste znali&#58;

- Zgraditi strežnik MCP s prenosom stdio&#46;
- Odpravljati napake v strežniku MCP z orodjem Inspector&#46;
- Uporabljati strežnik MCP z Visual Studio Code&#46;
- Izbrati stdio za lokalni proces, ki ga upravlja odjemalec, in HTTP za gostovani strežnik&#46;


## Prenos stdio – kako deluje

Prenos stdio je eden od dveh standardnih prenosov v specifikaciji MCP
`2026-07-28`&#46; Deluje tako&#58;

- **Preprosta komunikacija**: Strežnik bere sporočila JSON&#45;RPC iz standardnega vhoda (`stdin`) in jih pošilja na standardni izhod (`stdout`).
- **Na osnovi procesov**: Odjemalec zažene strežnik MCP kot podrejeni proces&#46;
- **Oblika sporočil**: Sporočila so posamezne zahteve, obvestila ali odgovori JSON&#45;RPC, ločeni z znaki za novo vrstico&#46;
- **Beleženje**: Strežnik LAHKO zapisuje nize UTF&#45;8 na standardni izhod za napake (`stderr`) za namene beleženja&#46;

### Ključne zahteve&#58;
- Sporočila MORAJO biti ločena z znaki za novo vrstico in NE SMEJO vsebovati vdelanih znakov za novo vrstico
- Strežnik NE SME zapisovati ničesar na `stdout` kar ni veljavno sporočilo MCP
- Odjemalec NE SME zapisovati ničesar na strežnikov `stdin` ki ni veljavno sporočilo MCP

### TypeScript

Primer za [TypeScript](#typescript-stdio-server-example) uporablja sodobno vstopno točko za strežbo namesto zastarele povezave rokovanja&#46;
Python

### Primer za

Python [ustvari](#step-1-create-a-basic-stdio-server) v SDK&#45;ju 1&#46;x imenovan `MCPServer`
(ter registrira orodja z dekoratorji in zažene prenos `FastMCP` stdio)z uporabo
Prenos &#46;NET `server.run(transport="stdio")`.

### Ta delček konfigurira prenos; celoten spodnji primer določa tudi

razred&#46;
Za razliko od strežnikov, ki uporabljajo zastareli prenos HTTP&#43;SSE, strežniki stdio&#58; `Tools` Ne potrebujejo nastavitve spletnega strežnika ali končnih točk HTTP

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

Odjemalec jih zažene kot podrejene procese

- Komunicirajo prek tokov stdin
- in stdout
- Lažje jih je implementirati in razhroščevati/Vaja&#58; ustvarjanje strežnika stdio
- Pri ustvarjanju strežnika moramo upoštevati dve stvari&#58;

## Odjemalec zažene strežnik kot podrejeni proces in komunicira z njim prek stdin

in stdout, zato spletni strežnik ali končne točke HTTP niso potrebne&#46;

- stdout je namenjen sporočilom JSON&#45;RPC, zato je treba vse beleženje izvajati v stderr&#46;/Laboratorijska vaja&#58; ustvarjanje preprostega strežnika MCP stdio
- V tej laboratorijski vaji ustvarite lokalni strežnik stdio z orodji, ki jih lahko pokliče odjemalec MCP&#46;

## Predpogoji

Python 3&#46;10 ali novejši

### MCP Python SDK&#58;

- Osnovno razumevanje asinhronega programiranja
- Ključne razlike v primerjavi z opuščenim pristopom SSE `pip install "mcp[cli]>=2.3.0,<3"`
- Opuščeni pristop tukaj pomeni zastareli prenos HTTP&#43;SSE, ne pa

## oblike odgovora SSE, ki jo uporablja Streamable HTTP&#46;

Prenos stdio
Trenutni standard

**Preprost model podprocesa – odjemalec zažene strežnik kot podrejeni proces (Komunikacija prek stdin):**

- in stdout s sporočili JSON&#45;RPC
- Nastavitev strežnika HTTP ni potrebna/Za lokalni strežniški proces ni omrežnega poslušalnika
- Preprostejše odpravljanje napak in razvoj
- Prenos HTTP&#43;SSE
- opuščen od različice

**MCP 2025&#45;03&#45;26** (Zahteval je strežnik HTTP s končnimi točkami SSE
[Zahtevnejša nastavitev s spletno strežniško infrastrukturo](https://modelcontextprotocol.io/specification/2025-03-26/basic/transports#backwards-compatibility)):

- Dodatni varnostni vidiki za končne točke HTTP
- Za spletne scenarije ga je zdaj nadomestil Streamable HTTP
- Ustvarjanje strežnika s prenosom stdio
- Za ustvarjanje strežnika stdio moramo&#58;

### Uvoziti zahtevane knjižnice

– Potrebujemo komponente strežnika MCP in prenos stdio

1. **Ustvariti primerek strežnika** – Določiti strežnik in njegove zmogljivosti
2. **Določiti orodja** – Dodati funkcionalnosti, ki jih želimo ponuditi
3. **Nastaviti prenos** – Konfigurirati komunikacijo stdio
4. **Zagnati strežnik** – Zagnati strežnik in obravnavati sporočila
5. **Izdelajmo ga po korakih&#58;** 1&#46; korak&#58; ustvarjanje osnovnega strežnika stdio

2&#46; korak&#58; dodajanje orodij

### Te funkcije dodajte v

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

### pred blokom

&#46; V nasprotnem primeru se strežnik zažene, preden so registrirane&#46; `server.py` 3&#46; korak&#58; zagon strežnika `if __name__ == "__main__"`
Kodo shranite kot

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

### in jo zaženite v ukazni vrstici&#58;

Strežnik se bo zagnal in čakal na vnos iz stdin&#46; Komunicira s sporočili JSON&#45;RPC prek prenosa stdio&#46; `server.py` 4&#46; korak&#58; preizkus z orodjem Inspector

```bash
python server.py
```

Strežnik lahko preizkusite z orodjem MCP Inspector&#58;

### Zaženite Inspector&#58;

Izberite

1. sodobno `npx @modelcontextprotocol/inspector@2.18.0 python server.py`
2. generacijo protokola in vzpostavite povezavo s strežnikom **Preizkusite ustvarjena orodja** Odpravljanje napak v strežniku stdio
3. Uporaba orodja MCP Inspector

## MCP Inspector je dragoceno orodje za odpravljanje napak in preizkušanje strežnikov MCP&#46; Tukaj je opisano, kako ga uporabite s strežnikom stdio&#58;

### Zaženite Inspector

Izberite sodobni način protokola in vzpostavite povezavo

1. **ter preizkusite strežnik&#58;**:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0 python server.py
   ```

2. **Oglejte si zmogljivosti strežnika**, Preizkusite orodja z različnimi parametri
   - Spremljajte sporočila JSON&#45;RPC
   - Odpravljajte težave s povezavo
   - Če vaš register npm ne ponuja Inspector 2&#46;18&#46;0, si oglejte
   - alternativo z gradnjo izvorne kode CLI

Uporaba VS Code
[Inspector zažene svoj strežniški proces&#46; Ločen zagon za razhroščevanje v VS Code](../13-mcp-inspector/README.md#installation).

### zažene drug proces, zato njegove prekinitvene točke ne bodo zaznale strežnika Inspector&#46; Uporabite dnevnike stderr ali razhroščevalnik priključite procesu, ki ga je zagnal

odjemalec&#46;
Pogosti nasveti za odpravljanje napak
Za beleženje uporabite
– nikoli ne zapisujte v

### ker je ta rezerviran za sporočila MCP

- Zagotovite, da so vsa sporočila JSON&#45;RPC ločena z znaki za novo vrstico `stderr` Pred dodajanjem zahtevnejših funkcionalnosti najprej preizkusite preprosta orodja `stdout` Z orodjem Inspector preverite oblike sporočil
- Povežite strežnik stdio s Claude Desktop
- Ko zgradite strežnik MCP stdio, ga lahko povežete s Claude Desktop
- kot ločenim gostiteljem, če njegov odjemalec MCP podpira različico protokola strežnika&#46;

<!-- markdownlint-disable-next-line MD033 -->
<a id="consuming-your-stdio-server-in-vs-code"></a>

## Za VS Code s Copilotom upoštevajte lekcijo

VS Code
namesto tega&#46;
Konfiguracija
[Dodajte vnos za strežnik MCP](../04-vscode/README.md) v

### Windows

1. **ali** Mac `%APPDATA%\Claude\claude_desktop_config.json`
   (&#46; Če datoteka ne obstaja, jo ustvarite in ohranite obstoječe vnose&#46;) Primer poti zamenjajte z absolutno potjo do strežnika&#58; `~/Library/Application Support/Claude/claude_desktop_config.json`
   (Nastavite)na izvršno datoteko Python v okolju, v katerem ste
   namestili odvisnosti strežnika&#46; V poteh Windows ubežite poševnice nazaj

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

   kot `command` v JSON&#45;u&#46;
   Znova zaženite Claude
   Zaprite Claude in ga znova odprite, da naložite novo konfiguracijo strežnika&#46; `\\` Preizkusite povezavo

2. **Začnite pogovor s Claude in poskusite uporabiti orodja strežnika&#58;**: »Me lahko pozdraviš z orodjem za pozdravljanje?«

3. **»Izračunaj vsoto 15 in 27«**: »Kakšne so informacije o strežniku?«
   - Primer strežnika TypeScript stdio
   - Preverjena rešitev TypeScript
   - implementira ta štiri orodja&#46; Njegova celotna vstopna točka je&#58;

### Primer strežnika &#46;NET stdio

Povzetek [V tej posodobljeni lekciji ste se naučili&#58;](solution/typescript/README.md) Zgraditi lokalne strežnike MCP z uporabo trenutnega prenosa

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

### stdio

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

## Razlikovati zastareli prenos HTTP&#43;SSE od prenosov stdio in Streamable HTTP

Ustvariti orodja, ki jih lahko pokličejo odjemalci MCP

- Odpravljati napake v strežniku z orodjem MCP Inspector **Povezati strežnik stdio z VS Code in Claude**
- Stdio prepreči odpiranje poslušalnika HTTP za lokalni podrejeni proces&#46; Ne
- nadomešča avtorizacije, varne zasnove orodij ali sodobnega prenosa HTTP za
- oddaljene uvedbe&#46;
- Vaja&#58; preizkušanje strežnika stdio

Zdaj, ko ste zgradili strežnik stdio, ga preizkusimo in preverimo, ali deluje pravilno&#46;
Predpogoji
Za Inspector 2&#46;18&#46;0 morata biti na voljo Node&#46;js in npm&#46;


## Kodo strežnika shranite kot

Preizkušanje z orodjem Inspector

### Zaženite Inspector s svojim strežnikom

1. Odprite spletni vmesnik
2. izberite sodobni način protokola in vzpostavite povezavo&#46; `server.py`.

### Preizkusite orodja

1. **Preizkusite orodje**:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0 python server.py
   ```

2. **z različnimi imeni**, Preizkusite orodje

3. **z različnimi števili**: 
   - Pokličite orodje `get_greeting` za prikaz metapodatkov strežnika
   - Spremljajte komunikacijo `calculate_sum` Inspector prikazuje sporočila JSON&#45;RPC, izmenjana med odjemalcem in strežnikom&#46;
   - Kaj bi morali videti `get_server_info` Ob pravilnem zagonu strežnika bi morali videti&#58;

4. **Zmogljivosti strežnika, prikazane v Inspectorju**: Orodja, ki so na voljo za preizkušanje

### Uspešno izmenjavo sporočil JSON&#45;RPC

Odgovore orodij, prikazane v vmesniku
- Pogoste težave in rešitve
- Strežnik se ne zažene
- Preverite, ali so nameščene vse odvisnosti&#58;
- Preverite sintakso in zamike v Pythonu

### V konzoli poiščite sporočila o napakah

**Orodja niso prikazana:**
- Prepričajte se, da so prisotni dekoratorji `pip install "mcp[cli]>=2.3.0,<3"`
- Preverite, ali so funkcije orodij določene pred
- Preverite, ali je strežnik pravilno konfiguriran

**Težave s povezavo:**
- Prepričajte se, da strežnik pravilno uporablja prenos stdio `@server.tool()` Preverite, ali prihaja do motenj drugih procesov
- Preverite sintakso ukaza Inspector `main()`
- Naloga

**Strežniku dodajte lokalno orodje in ga preizkusite z več različnimi vnosi&#46; Če se odločite za klic zunanjega API&#45;ja, ne pošiljajte občutljivih podatkov in njegov odgovor obravnavajte kot nezaupanja vreden&#46;:**
- Rešitev
- Rešitev
- Tukaj je možna rešitev z delujočo kodo&#46;

## Ključne ugotovitve

Ključne ugotovitve tega poglavja so&#58;
Prenos stdio je priporočeni mehanizem za lokalne strežnike MCP&#46;
Prenos stdio omogoča nemoteno komunikacijo med strežniki MCP in odjemalci prek standardnih vhodnih in izhodnih tokov&#46;
## Za neposredno uporabo strežnikov stdio lahko uporabite tako Inspector kot Visual Studio Code, kar poenostavi odpravljanje napak in integracijo&#46;

[Preverite svoje razumevanje](./solution/README.md) Kam naj strežnik stdio zapisuje diagnostične dnevnike? Uporabite stderr; stdout prenaša

## sporočila MCP do odjemalca&#46;

Primeri

- Kalkulator v Javi
- Kalkulator v &#46;NET
- Kalkulator v JavaScriptu

## Kalkulator v TypeScriptu

Kalkulator v Pythonu
Kaj sledi

## Zdaj, ko ste se naučili graditi strežnike MCP s prenosom stdio, lahko raziščete naprednejše teme&#58; 

- [Naslednje](../samples/java/calculator/README.md)
- [Pretakanje HTTP z MCP](../../../../03-GettingStarted/samples/csharp)
- [Streamable HTTP](../samples/javascript/README.md)
- [– Spoznajte drugi podprti prenosni mehanizem za oddaljene strežnike](../samples/typescript/README.md)
- [Napredno](../../../../03-GettingStarted/samples/python) 

## Najboljše prakse za varnost MCP

– Uvedite varnostne ukrepe v svoje strežnike MCP

- **Produkcija**: [Strategije uvedbe (– Uvedite strežnike za produkcijsko uporabo)](../06-http-streaming/README.md) Dodatni viri
- **SSE**: [Specifikacija MCP 2026&#45;07&#45;28](../../02-Security/README.md) – Trenutna specifikacija
- **Dokumentacija MCP SDK**: [– Reference SDK za vse jezike](../09-deployment/README.md) Primeri skupnosti

## – Več primerov strežnikov iz skupnosti

- [Dodatni viri](https://developer.mozilla.org/en-US/docs/Web/API/Server-sent_events)
- [SSE](https://modelcontextprotocol.io/specification/2026-07-28/) Specifikacija MCP 2026&#45;07&#45;28
- [– Trenutna specifikacija](https://github.com/modelcontextprotocol) Dokumentacija MCP SDK
- [– Reference SDK za vse jezike](../../06-CommunityContributions/README.md) – Več primerov strežnikov iz skupnosti

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->