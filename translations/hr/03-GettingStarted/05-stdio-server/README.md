# MCP poslužitelj s prijenosom stdio

Ova je lekcija namijenjena [specifikaciji MCP-a 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Razina:** Početna. **Procijenjeno trajanje:** 45–90 minuta, bez vremena potrebnog za postavljanje.
**Preduvjet:** [Vaš prvi poslužitelj](../01-first-server/README.md).

**Put:** [Prethodno: VS Code](../04-vscode/README.md) |
[Sljedeće: Streamable HTTP](../06-http-streaming/README.md).

Upotrijebite **stdio** kada klijent pokreće lokalni proces poslužitelja. Upotrijebite
**Streamable HTTP** za zasebno hostirani poslužitelj uz autentifikaciju
i HTTP sigurnosne kontrole. Nijedan prijenos nije univerzalno sigurniji
ni brži; odaberite ga prema granici svoje implementacije.

Prijenos stdio prenosi MCP poruke putem standardnog
ulaza i izlaza podređenog procesa. Zastarjeli prijenos HTTP+SSE je obustavljen; to ne znači da su obustavljeni
SSE odgovori u sklopu aktualnog prijenosa Streamable HTTP.

## Pregled

Ova lekcija obrađuje izradu i korištenje MCP poslužitelja pomoću prijenosa stdio.

## Ciljevi učenja

Do kraja ove lekcije moći ćete:

- Izraditi MCP poslužitelj pomoću prijenosa stdio.
- Otklanjati pogreške u MCP poslužitelju pomoću Inspectora.
- Koristiti MCP poslužitelj putem Visual Studio Codea.
- Odabrati stdio za lokalni proces kojim upravlja klijent, a HTTP za hostirani poslužitelj.


## Prijenos stdio – kako funkcionira

Prijenos stdio jedan je od dvaju standardnih prijenosa u specifikaciji MCP-a
`2026-07-28`. Evo kako funkcionira:

- **Jednostavna komunikacija**: Poslužitelj čita JSON-RPC poruke sa standardnog ulaza (`stdin`) i šalje poruke na standardni izlaz (`stdout`).
- **Temeljen na procesu**: Klijent pokreće MCP poslužitelj kao podproces.
- **Format poruka**: Poruke su pojedinačni JSON-RPC zahtjevi, obavijesti ili odgovori, razdvojeni novim redovima.
- **Zapisivanje**: Poslužitelj SMIJE zapisivati UTF-8 nizove u standardni izlaz za pogreške (`stderr`) u svrhu zapisivanja.

### Ključni zahtjevi:
- Poruke MORAJU biti razdvojene novim redovima i NE SMIJU sadržavati ugrađene nove redove
- Poslužitelj NE SMIJE zapisivati ništa u `stdout` što nije valjana MCP poruka
- Klijent NE SMIJE zapisivati ništa u `stdin` što nije valjana MCP poruka

### TypeScript

Primjer za [TypeScript](#typescript-stdio-server-example) koristi suvremeni
način posluživanja umjesto zastarjele veze rukovanja.

### Python

Praktična vježba za [Python](#step-1-create-a-basic-stdio-server) stvara `MCPServer`
(koji se zove `FastMCP` u SDK-u 1.x), registrira alate pomoću dekoratora i pokreće
prijenos stdio pomoću `server.run(transport="stdio")`.

### .NET

Ovaj isječak konfigurira prijenos; cjeloviti primjer u nastavku također
definira klasu `Tools` .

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

Za razliku od poslužitelja koji koriste zastarjeli prijenos HTTP+SSE, poslužitelji stdio:

- Ne zahtijevaju postavljanje web-poslužitelja ni HTTP krajnje točke
- Klijent ih pokreće kao podprocese
- Komuniciraju putem tokova stdin/i stdout
- Jednostavniji su za implementaciju i otklanjanje pogrešaka

## Vježba: izrada poslužitelja stdio

Pri izradi našeg poslužitelja trebamo imati na umu dvije stvari:

- Klijent pokreće poslužitelj kao podproces i komunicira s njim putem stdin/i stdout, pa web-poslužitelj ni HTTP krajnje točke nisu potrebni.
- stdout je namijenjen JSON-RPC porukama, pa se svi zapisi moraju slati na stderr.

## Praktična vježba: izrada jednostavnog MCP poslužitelja stdio

U ovoj praktičnoj vježbi izradite lokalni poslužitelj stdio s alatima koje MCP klijent može pozivati.

### Preduvjeti

- Python 3.10 ili noviji
- Python SDK za MCP: `pip install "mcp[cli]>=2.3.0,<3"`
- Osnovno razumijevanje asinkronog programiranja

## Ključne razlike u odnosu na zastarjeli pristup SSE

Ovdje se zastarjeli pristup odnosi na naslijeđeni prijenos HTTP+SSE, a ne na
format SSE odgovora koji upotrebljava Streamable HTTP.

**Prijenos stdio (Trenutačni standard):**

- Jednostavan model podprocesa – klijent pokreće poslužitelj kao podređeni proces
- Komunikacija putem stdin/i stdout pomoću JSON-RPC poruka
- Nije potrebno postavljanje HTTP poslužitelja
- Nema mrežnog slušača za lokalni proces poslužitelja
- Jednostavnije otklanjanje pogrešaka i razvoj

**Prijenos HTTP+SSE** (obustavljen od verzije
[MCP 2025-03-26](https://modelcontextprotocol.io/specification/2025-03-26/basic/transports#backwards-compatibility)):

- Potreban je HTTP poslužitelj s krajnjim točkama SSE
- Složenije postavljanje s infrastrukturom web-poslužitelja
- Dodatna sigurnosna pitanja za HTTP krajnje točke
- Sada ga za web-scenarije zamjenjuje Streamable HTTP

### Izrada poslužitelja s prijenosom stdio

Da bismo izradili poslužitelj stdio, trebamo:

1. **Uvesti potrebne biblioteke** – Potrebne su nam komponente MCP poslužitelja i prijenos stdio
2. **Izraditi instancu poslužitelja** – Definirati poslužitelj s njegovim mogućnostima
3. **Definirati alate** – Dodati funkcionalnost koju želimo izložiti
4. **Postaviti prijenos** – Konfigurirati komunikaciju stdio
5. **Pokrenuti poslužitelj** – Pokrenuti poslužitelj i obraditi poruke

Izradimo ga korak po korak:

### 1. korak: izrada osnovnog poslužitelja stdio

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

### 2. korak: dodavanje još alata

Dodajte ove funkcije u `server.py` prije bloka `if __name__ == "__main__"`
. U suprotnom će se poslužitelj pokrenuti prije nego što ih registrirate.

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

### 3. korak: pokretanje poslužitelja

Spremite kod kao `server.py` i pokrenite ga iz naredbenog retka:

```bash
python server.py
```

Poslužitelj će se pokrenuti i čekati ulaz sa stdin. Komunicira pomoću JSON-RPC poruka putem prijenosa stdio.

### 4. korak: testiranje pomoću Inspectora

Poslužitelj možete testirati pomoću MCP Inspectora:

1. Pokrenite Inspector: `npx @modelcontextprotocol/inspector@2.18.0 python server.py`
2. Odaberite **suvremeno** razdoblje protokola i povežite se s poslužiteljem
3. Testirajte alate koje ste izradili

## Otklanjanje pogrešaka u poslužitelju stdio

### Upotreba MCP Inspectora

MCP Inspector vrijedan je alat za otklanjanje pogrešaka i testiranje MCP poslužitelja. Evo kako ga upotrijebiti s poslužiteljem stdio:

1. **Pokrenite Inspector**:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0 python server.py
   ```

2. **Odaberite suvremeni način protokola i povežite se**, pa testirajte poslužitelj:
   - Pregledajte mogućnosti poslužitelja
   - Testirajte alate s različitim parametrima
   - Pratite JSON-RPC poruke
   - Otklanjajte probleme s vezom

Ako vaš npm registar ne nudi Inspector 2.18.0, pogledajte
[alternativu izgradnje iz izvornog koda CLI-ja](../13-mcp-inspector/README.md#installation).

### Upotreba VS Codea

Inspector pokreće vlastiti proces poslužitelja. Zasebno pokretanje otklanjanja pogrešaka u VS Codeu
pokreće drugi proces, pa njegove točke prekida neće pratiti poslužitelj Inspectora.
Upotrijebite zapise stderr ili priključite program za otklanjanje pogrešaka procesu koji pokreće
klijent.

### Uobičajeni savjeti za otklanjanje pogrešaka

- Upotrijebite `stderr` za zapisivanje – nikada ne zapisujte u `stdout` jer je namijenjen MCP porukama
- Provjerite jesu li sve JSON-RPC poruke razdvojene novim redovima
- Najprije testirajte jednostavne alate, a tek potom dodajte složenu funkcionalnost
- Pomoću Inspectora provjerite formate poruka

<!-- markdownlint-disable-next-line MD033 -->
<a id="consuming-your-stdio-server-in-vs-code"></a>

## Povežite poslužitelj stdio s Claude Desktopom

Nakon što izradite MCP poslužitelj stdio, možete ga povezati s Claude Desktopom
kao zasebnim hostom ako njegov MCP klijent podržava verziju protokola poslužitelja.
Za VS Code s Copilotom slijedite lekciju
[za VS Code](../04-vscode/README.md) umjesto toga.

### Konfiguracija

1. **Dodajte unos MCP poslužitelja** u `%APPDATA%\Claude\claude_desktop_config.json`
   (Windowsu) ili `~/Library/Application Support/Claude/claude_desktop_config.json`
   (Macu). Izradite datoteku ako ne postoji i sačuvajte postojeće unose.
   Zamijenite primjer putanje apsolutnom putanjom do poslužitelja:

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

   Postavite `command` na izvršnu datoteku Pythona u okruženju u kojem ste
   instalirali ovisnosti poslužitelja. U putanjama za Windows udvostručite obrnute kose crte
   kao `\\` u JSON-u.

2. **Ponovno pokrenite Claude**: Zatvorite i ponovno otvorite Claude da bi se učitala nova konfiguracija poslužitelja.

3. **Testirajte vezu**: Započnite razgovor s Claudeom i pokušajte upotrijebiti alate poslužitelja:
   - „Možeš li me pozdraviti pomoću alata za pozdravljanje?”
   - „Izračunaj zbroj brojeva 15 i 27”
   - „Koje su informacije o poslužitelju?”

### Primjer poslužitelja stdio u TypeScriptu

Prijavljeno rješenje za [TypeScript](solution/typescript/README.md) implementira ova četiri alata. Njegova cjelovita ulazna točka glasi:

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

### Primjer poslužitelja stdio za .NET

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

## Sažetak

U ovoj ažuriranoj lekciji naučili ste kako:

- Izraditi lokalne MCP poslužitelje pomoću aktualnog prijenosa **stdio**
- Razlikovati zastarjeli prijenos HTTP+SSE od prijenosa stdio i Streamable HTTP
- Izraditi alate koje MCP klijenti mogu pozivati
- Otklanjati pogreške u poslužitelju pomoću MCP Inspectora
- Integrirati poslužitelj stdio s VS Codeom i Claudeom

Stdio izbjegava otvaranje HTTP slušača za lokalni podređeni proces. Ne
zamjenjuje autorizaciju, siguran dizajn alata ni suvremeni HTTP prijenos za
udaljene implementacije.


## Vježba: testiranje poslužitelja stdio

Sada kada ste izradili poslužitelj stdio, testirajmo radi li ispravno.

### Preduvjeti

1. Dostupni su Node.js i npm za Inspector 2.18.0.
2. Spremite kod poslužitelja kao `server.py`.

### Testiranje pomoću Inspectora

1. **Pokrenite Inspector sa svojim poslužiteljem**:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0 python server.py
   ```

2. **Otvorite web-sučelje**, odaberite suvremeni način protokola i povežite se.

3. **Testirajte alate**: 
   - Isprobajte alat `get_greeting` s različitim imenima
   - Testirajte alat `calculate_sum` s različitim brojevima
   - Pozovite alat `get_server_info` da biste vidjeli metapodatke poslužitelja

4. **Pratite komunikaciju**: Inspector prikazuje JSON-RPC poruke koje se razmjenjuju između klijenta i poslužitelja.

### Što biste trebali vidjeti

Kada se poslužitelj ispravno pokrene, trebali biste vidjeti:
- Mogućnosti poslužitelja navedene u Inspectoru
- Alate dostupne za testiranje
- Uspješnu razmjenu JSON-RPC poruka
- Odgovore alata prikazane u sučelju

### Uobičajeni problemi i rješenja

**Poslužitelj se ne pokreće:**
- Provjerite jesu li instalirane sve ovisnosti: `pip install "mcp[cli]>=2.3.0,<3"`
- Provjerite sintaksu i uvlake u Pythonu
- Potražite poruke o pogreškama u konzoli

**Alati se ne prikazuju:**
- Provjerite postoje li `@server.tool()` dekoratori
- Provjerite jesu li funkcije alata definirane prije `main()`
- Provjerite je li poslužitelj pravilno konfiguriran

**Problemi s vezom:**
- Provjerite upotrebljava li poslužitelj ispravno prijenos stdio
- Provjerite ometaju li drugi procesi rad
- Provjerite sintaksu naredbe za Inspector

## Zadatak

Dodajte lokalni alat na poslužitelj i testirajte ga s nekoliko ulaza. Ako
odlučite pozvati vanjski API, nemojte slati osjetljive podatke i tretirajte njegov
odgovor kao nepouzdan.
## Rješenje

[Rješenje](./solution/README.md) Evo mogućeg rješenja s funkcionalnim kodom.

## Ključne napomene

Ključne napomene iz ovog poglavlja su sljedeće:

- Prijenos stdio preporučeni je mehanizam za lokalne MCP poslužitelje.
- Prijenos stdio omogućuje jednostavnu komunikaciju između MCP poslužitelja i klijenata putem standardnih ulaznih i izlaznih tokova.
- Za izravno korištenje poslužitelja stdio možete upotrijebiti Inspector i Visual Studio Code, što pojednostavnjuje otklanjanje pogrešaka i integraciju.

## Provjerite svoje razumijevanje

Gdje poslužitelj stdio treba zapisivati dijagnostičke zapise? Upotrijebite stderr; stdout prenosi
MCP poruke klijentu.

## Primjeri 

- [Java kalkulator](../samples/java/calculator/README.md)
- [.NET kalkulator](../../../../03-GettingStarted/samples/csharp)
- [JavaScript kalkulator](../samples/javascript/README.md)
- [TypeScript kalkulator](../samples/typescript/README.md)
- [Python kalkulator](../../../../03-GettingStarted/samples/python) 

## Što slijedi

Sada kada ste naučili izrađivati MCP poslužitelje s prijenosom stdio, možete istražiti naprednije teme:

- **Sljedeće**: [HTTP streaming s MCP-om (Streamable HTTP)](../06-http-streaming/README.md) – Saznajte više o drugom podržanom mehanizmu prijenosa za udaljene poslužitelje
- **Napredno**: [Najbolje prakse za sigurnost MCP-a](../../02-Security/README.md) – Implementirajte sigurnost u MCP poslužiteljima
- **Produkcija**: [Strategije implementacije](../09-deployment/README.md) – Implementirajte poslužitelje za produkcijsku upotrebu

## Dodatni resursi

- [SSE](https://developer.mozilla.org/en-US/docs/Web/API/Server-sent_events)
- [Specifikacija MCP-a 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/) – Aktualna specifikacija
- [Dokumentacija za MCP SDK](https://github.com/modelcontextprotocol) – Reference za SDK-ove za sve jezike
- [Primjeri zajednice](../../06-CommunityContributions/README.md) – Još primjera poslužitelja iz zajednice

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->