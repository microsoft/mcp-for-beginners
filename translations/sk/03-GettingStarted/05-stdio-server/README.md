# Server MCP s prenosom stdio

Táto lekcia vychádza zo špecifikácie [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Úroveň:** Začiatočník. **Odhadovaný čas:** 45–90 minút bez času na prípravu.
**Predpokladané znalosti:** [Váš prvý server](../01-first-server/README.md).

**Postupnosť:** [Predchádzajúce: VS Code](../04-vscode/README.md) |
[Nasledujúce: Streamable HTTP](../06-http-streaming/README.md).

Použite **stdio** keď klient spúšťa lokálny proces servera. Použite
**Streamable HTTP** pre samostatne hostovaný server s autentifikáciou
a bezpečnostnými opatreniami HTTP. Ani jeden prenos nie je všeobecne bezpečnejší
ani rýchlejší; vyberajte podľa hraníc svojho nasadenia.

Prenos stdio prenáša správy MCP cez štandardný vstup
a výstup podriadeného procesu. Zastaralý prenos HTTP+SSE je ukončený; to však neznamená, že sa
ukončujú aj odpovede SSE v rámci súčasného prenosu Streamable HTTP.

## Prehľad

Táto lekcia vysvetľuje, ako vytvárať a používať servery MCP pomocou prenosu stdio.

## Ciele vzdelávania

Na konci tejto lekcie budete vedieť:

- Vytvoriť server MCP s prenosom stdio.
- Ladiť server MCP pomocou nástroja Inspector.
- Používať server MCP vo Visual Studio Code.
- Vybrať stdio pre lokálny proces spravovaný klientom a HTTP pre hostovaný server.


## Prenos stdio – ako funguje

Prenos stdio je jedným z dvoch štandardných prenosov v špecifikácii
`2026-07-28`. Funguje takto:

- **Jednoduchá komunikácia**: Server číta správy JSON-RPC zo štandardného vstupu (`stdin`) a odosiela správy na štandardný výstup (`stdout`).
- **Založený na procesoch**: Klient spúšťa server MCP ako podproces.
- **Formát správ**: Správy sú samostatné požiadavky, oznámenia alebo odpovede JSON-RPC oddelené znakmi nového riadka.
- **Zaznamenávanie**: Server MÔŽE zapisovať reťazce UTF-8 na štandardný chybový výstup (`stderr`) na účely zaznamenávania.

### Kľúčové požiadavky:
- Správy MUSIA byť oddelené znakmi nového riadka a NESMÚ obsahovať vnorené znaky nového riadka
- Server NESMIE zapisovať nič na `stdout` čo nie je platná správa MCP
- Klient NESMIE zapisovať na `stdin` servera nič, čo nie je platná správa MCP

### TypeScript

Ukážka v jazyku [TypeScript](#typescript-stdio-server-example) používa moderný vstupný bod na poskytovanie služieb namiesto zastaraného pripojenia pomocou nadviazania spojenia.
namiesto zastaraného pripojenia pomocou nadviazania spojenia.

### Python

Laboratórne cvičenie v jazyku [Python](#step-1-create-a-basic-stdio-server) vytvára objekt `MCPServer`
(s názvom `FastMCP` v SDK 1.x), registruje nástroje pomocou dekorátorov a spúšťa prenos
stdio pomocou `server.run(transport="stdio")`.

### .NET

Tento úryvok konfiguruje prenos; úplný príklad nižšie tiež
definuje triedu `Tools` .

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

Na rozdiel od serverov používajúcich zastaraný prenos HTTP+SSE, servery stdio:

- Nepotrebujú nastaviť webový server ani koncové body HTTP
- Klient ich spúšťa ako podprocesy
- Komunikujú cez prúdy stdin/a stdout
- Ľahšie sa implementujú a ladia

## Cvičenie: Vytvorenie servera stdio

Pri vytváraní servera musíme mať na pamäti dve veci:

- Klient spúšťa server ako podproces a komunikuje s ním cez stdin/a stdout, takže nie je potrebný webový server ani koncové body HTTP.
- stdout je vyhradený pre správy JSON-RPC, preto sa všetky záznamy musia zapisovať do stderr.

## Laboratórne cvičenie: Vytvorenie jednoduchého servera MCP stdio

V tomto cvičení vytvorte lokálny server stdio s nástrojmi, ktoré môže volať klient MCP.

### Predpoklady

- Python 3.10 alebo novší
- Python SDK pre MCP: `pip install "mcp[cli]>=2.3.0,<3"`
- Základné znalosti asynchrónneho programovania

## Kľúčové rozdiely oproti zastaranému prístupu SSE

Zastaraným prístupom sa tu myslí starý prenos HTTP+SSE, nie
formát odpovedí SSE používaný prenosom Streamable HTTP.

**Prenos stdio (Súčasný štandard):**

- Jednoduchý model podprocesov – klient spúšťa server ako podriadený proces
- Komunikácia cez stdin/a stdout pomocou správ JSON-RPC
- Nie je potrebné nastavovať server HTTP
- Lokálny proces servera nevyžaduje sieťový prijímač
- Jednoduchšie ladenie a vývoj

**Prenos HTTP+SSE** (zastaraný od verzie
[MCP 2025-03-26](https://modelcontextprotocol.io/specification/2025-03-26/basic/transports#backwards-compatibility)):

- Vyžadoval server HTTP s koncovými bodmi SSE
- Zložitejšie nastavenie s infraštruktúrou webového servera
- Dodatočné bezpečnostné hľadiská pre koncové body HTTP
- V scenároch založených na webe ho teraz nahrádza Streamable HTTP

### Vytvorenie servera s prenosom stdio

Pri vytváraní servera stdio musíme:

1. **Importovať potrebné knižnice** – Potrebujeme komponenty servera MCP a prenos stdio
2. **Vytvoriť inštanciu servera** – Definovať server a jeho funkcie
3. **Definovať nástroje** – Pridať funkcie, ktoré chceme sprístupniť
4. **Nastaviť prenos** – Nakonfigurovať komunikáciu stdio
5. **Spustiť server** – Spustiť server a spracovávať správy

Postupujme krok za krokom:

### Krok 1: Vytvorenie základného servera stdio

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

### Krok 2: Pridanie ďalších nástrojov

Pridajte tieto funkcie do `server.py` pred blok `if __name__ == "__main__"`
. V opačnom prípade sa server spustí skôr, než ich zaregistrujete.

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

### Krok 3: Spustenie servera

Uložte kód ako `server.py` a spustite ho z príkazového riadka:

```bash
python server.py
```

Server sa spustí a bude čakať na vstup zo stdin. Komunikuje pomocou správ JSON-RPC cez prenos stdio.

### Krok 4: Testovanie pomocou nástroja Inspector

Server môžete otestovať pomocou nástroja MCP Inspector:

1. Spustite Inspector: `npx @modelcontextprotocol/inspector@2.18.0 python server.py`
2. Vyberte **modernú** éru protokolu a pripojte sa k serveru
3. Otestujte vytvorené nástroje

## Ladenie servera stdio

### Používanie nástroja MCP Inspector

MCP Inspector je užitočný nástroj na ladenie a testovanie serverov MCP. Takto ho použijete so serverom stdio:

1. **Spustite Inspector**:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0 python server.py
   ```

2. **Vyberte režim moderného protokolu a pripojte sa**, a potom otestujte server:
   - Zobraziť funkcie servera
   - Otestovať nástroje s rôznymi parametrami
   - Sledovať správy JSON-RPC
   - Ladiť problémy s pripojením

Ak váš register npm neposkytuje Inspector 2.18.0, pozrite si
[alternatívu vytvorenia z kódu zdroja CLI](../13-mcp-inspector/README.md#installation).

### Používanie VS Code

Inspector spúšťa vlastný proces servera. Samostatné spustenie ladenia vo VS Code
spustí iný proces, takže jeho body prerušenia nebudú sledovať server
nástroja Inspector. Použite záznamy stderr alebo pripojte debugger k procesu
spustenému klientom.

### Bežné tipy na ladenie

- Na zaznamenávanie používajte `stderr` – nikdy nezapisujte do `stdout` , pretože tento výstup je vyhradený pre správy MCP
- Uistite sa, že všetky správy JSON-RPC sú oddelené znakmi nového riadka
- Najskôr testujte jednoduché nástroje a až potom pridávajte zložité funkcie
- Pomocou nástroja Inspector overujte formáty správ

<!-- markdownlint-disable-next-line MD033 -->
<a id="consuming-your-stdio-server-in-vs-code"></a>

## Pripojenie servera stdio k aplikácii Claude Desktop

Po vytvorení servera MCP stdio ho môžete pripojiť k aplikácii Claude Desktop
ako samostatnému hostiteľovi, ak jeho klient MCP podporuje verziu protokolu servera.
V prípade VS Code s Copilotom postupujte podľa lekcie
[VS Code](../04-vscode/README.md) namiesto toho.

### Konfigurácia

1. **Pridajte záznam servera MCP** do súboru `%APPDATA%\Claude\claude_desktop_config.json`
   (v systéme Windows) alebo `~/Library/Application Support/Claude/claude_desktop_config.json`
   (Mac). Ak súbor neexistuje, vytvorte ho a zachovajte existujúce záznamy.
   Nahraďte ukážkovú cestu absolútnou cestou k serveru:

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

   Nastavte `command` na spustiteľný súbor Pythonu v prostredí, v ktorom ste
   nainštalovali závislosti servera. V cestách systému Windows escapujte spätné lomky
   ako `\\` v JSON.

2. **Reštartujte Claude**: Zatvorte a znova otvorte aplikáciu Claude, aby sa načítala nová konfigurácia servera.

3. **Otestujte pripojenie**: Začnite konverzáciu s Claudom a skúste použiť nástroje servera:
   - „Môžeš ma pozdraviť pomocou nástroja na pozdravenie?“
   - „Vypočítaj súčet čísel 15 a 27“
   - „Aké sú informácie o serveri?“

### Príklad servera TypeScript stdio

Riešenie v úložisku [TypeScript](solution/typescript/README.md) implementuje tieto štyri nástroje. Jeho úplný vstupný bod je:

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

### Príklad servera .NET stdio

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

## Zhrnutie

V tejto aktualizovanej lekcii ste sa naučili:

- Vytvárať lokálne servery MCP pomocou súčasného prenosu **stdio**
- Rozlišovať zastaraný prenos HTTP+SSE od prenosov stdio a Streamable HTTP
- Vytvárať nástroje, ktoré môžu volať klienti MCP
- Ladiť server pomocou nástroja MCP Inspector
- Integrovať server stdio s VS Code a aplikáciou Claude

Stdio nevyžaduje otvorenie prijímača HTTP pre lokálny podriadený proces. Nenahrádza
autorizáciu, bezpečný návrh nástrojov ani moderný prenos HTTP pre
vzdialené nasadenia.


## Cvičenie: Testovanie servera stdio

Teraz, keď ste vytvorili server stdio, otestujme, či funguje správne.

### Predpoklady

1. Musíte mať k dispozícii Node.js a npm pre Inspector 2.18.0.
2. Uložte kód servera ako `server.py`.

### Testovanie pomocou nástroja Inspector

1. **Spustite Inspector so serverom**:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0 python server.py
   ```

2. **Otvorte webové rozhranie**, vyberte režim moderného protokolu a pripojte sa.

3. **Otestujte nástroje**: 
   - Vyskúšajte nástroj `get_greeting` s rôznymi názvami
   - Otestujte nástroj `calculate_sum` s rôznymi číslami
   - Zavolajte nástroj `get_server_info` a zobrazte metadáta servera

4. **Sledujte komunikáciu**: Inspector zobrazuje správy JSON-RPC vymieňané medzi klientom a serverom.

### Čo by ste mali vidieť

Keď sa server správne spustí, mali by ste vidieť:
- Funkcie servera uvedené v nástroji Inspector
- Nástroje dostupné na testovanie
- Úspešnú výmenu správ JSON-RPC
- Odpovede nástrojov zobrazené v rozhraní

### Bežné problémy a riešenia

**Server sa nespustí:**
- Skontrolujte, či sú nainštalované všetky závislosti: `pip install "mcp[cli]>=2.3.0,<3"`
- Overte syntax Pythonu a odsadenie
- Skontrolujte chybové hlásenia v konzole

**Nástroje sa nezobrazujú:**
- Uistite sa, že sú prítomné `@server.tool()` dekorátory
- Skontrolujte, či sú funkcie nástrojov definované pred `main()`
- Overte, či je server správne nakonfigurovaný

**Problémy s pripojením:**
- Uistite sa, že server správne používa prenos stdio
- Skontrolujte, či komunikáciu nenarúšajú iné procesy
- Overte syntax príkazu Inspector

## Zadanie

Pridajte na server lokálny nástroj a otestujte ho s niekoľkými vstupmi. Ak sa
rozhodnete volať externé rozhranie API, neposielajte citlivé údaje a jeho
odpoveď považujte za nedôveryhodnú.
## Riešenie

[Riešenie](./solution/README.md) Tu je možné riešenie s funkčným kódom.

## Kľúčové poznatky

Kľúčové poznatky z tejto kapitoly sú:

- Prenos stdio je odporúčaným mechanizmom pre lokálne servery MCP.
- Prenos stdio umožňuje bezproblémovú komunikáciu medzi servermi a klientmi MCP pomocou štandardných vstupných a výstupných prúdov.
- Na používanie serverov stdio môžete priamo využiť Inspector aj Visual Studio Code, čo zjednodušuje ladenie a integráciu.

## Overte si svoje znalosti

Kam má server stdio zapisovať diagnostické záznamy? Použite stderr; stdout prenáša
správy MCP klientovi.

## Ukážky 

- [Kalkulačka v Jave](../samples/java/calculator/README.md)
- [Kalkulačka v .NET](../../../../03-GettingStarted/samples/csharp)
- [Kalkulačka v JavaScripte](../samples/javascript/README.md)
- [Kalkulačka v TypeScripte](../samples/typescript/README.md)
- [Kalkulačka v Pythone](../../../../03-GettingStarted/samples/python) 

## Čo ďalej

Teraz, keď ste sa naučili vytvárať servery MCP s prenosom stdio, môžete preskúmať pokročilejšie témy:

- **Ďalej**: [Streamovanie HTTP s MCP (Streamable HTTP)](../06-http-streaming/README.md) – Zoznámte sa s ďalším podporovaným mechanizmom prenosu pre vzdialené servery
- **Pokročilé**: [Osvedčené bezpečnostné postupy pre MCP](../../02-Security/README.md) – Zabezpečte svoje servery MCP
- **Produkčné prostredie**: [Stratégie nasadenia](../09-deployment/README.md) – Nasadzujte servery na produkčné použitie

## Ďalšie zdroje

- [SSE](https://developer.mozilla.org/en-US/docs/Web/API/Server-sent_events)
- [MCP Specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/) – Aktuálna špecifikácia
- [Dokumentácia MCP SDK](https://github.com/modelcontextprotocol) – Referenčné príručky SDK pre všetky jazyky
- [Príklady komunity](../../06-CommunityContributions/README.md) – Ďalšie príklady serverov od komunity

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->