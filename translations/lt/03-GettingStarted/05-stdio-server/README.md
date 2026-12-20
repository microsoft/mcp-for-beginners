# MCP serveris su stdio transportu

Ši pamoka skirta [MCP specifikacijai 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Lygis:** Pradedantiesiems. **Numatoma trukmė:** 45–90 minučių, neįskaitant paruošimo.
**Būtina sąlyga:** [Jūsų pirmasis serveris](../01-first-server/README.md).

**Mokymosi seka:** [Ankstesnė: VS Code](../04-vscode/README.md) |
[Kita: Streamable HTTP](../06-http-streaming/README.md).

Naudokite **stdio** kai klientas paleidžia vietinį serverio procesą. Naudokite
**Streamable HTTP** atskirai veikiančiam serveriui su autentifikavimu
ir HTTP saugos valdikliais. Nė vienas transportas nėra visuotinai saugesnis
ar greitesnis; pasirinkite pagal savo diegimo ribas.

stdio transportas perduoda MCP pranešimus per antrinio proceso standartinę
įvestį ir išvestį. Pasenęs HTTP+SSE transportas nebenaudojamas; tai nereiškia, kad
nebenaudojami SSE atsakymai dabartiniame Streamable HTTP.

## Apžvalga

Šioje pamokoje aptariama, kaip kurti ir naudoti MCP serverius su stdio transportu.

## Mokymosi tikslai

Baigę šią pamoką galėsite:

- Sukurti MCP serverį naudodami stdio transportą.
- Derinti MCP serverį naudodami Inspector.
- Naudoti MCP serverį per Visual Studio Code.
- Rinktis stdio kliento valdomam vietiniam procesui, o HTTP – nuotoliniam serveriui.


## stdio transportas – kaip jis veikia

stdio transportas yra vienas iš dviejų standartinių MCP specifikacijoje apibrėžtų transportų
`2026-07-28`. Štai kaip jis veikia:

- **Paprastas ryšys**: Serveris skaito JSON-RPC pranešimus iš standartinės įvesties (`stdin`) ir siunčia pranešimus į standartinę išvestį (`stdout`).
- **Procesais pagrįstas**: Klientas paleidžia MCP serverį kaip antrinį procesą.
- **Pranešimų formatas**: Pranešimai yra atskiros JSON-RPC užklausos, pranešimai arba atsakymai, atskirti naujos eilutės simboliais.
- **Žurnalų rašymas**: Serveris GALI rašyti UTF-8 eilutes į standartinį klaidų srautą (`stderr`) žurnalams rašyti.

### Pagrindiniai reikalavimai:
- Pranešimai PRIVALO būti atskirti naujos eilutės simboliais ir juose NEGALI būti įterptų naujos eilutės simbolių
- Serveris NEGALI rašyti į `stdout` nieko, kas nėra tinkamas MCP pranešimas
- Klientas NEGALI rašyti į serverio `stdin` nieko, kas nėra tinkamas MCP pranešimas

### TypeScript

Šiame [TypeScript pavyzdyje](#typescript-stdio-server-example) naudojamas šiuolaikinis
serverio paleidimo būdas, o ne pasenęs prisijungimo rankos paspaudimo ryšys.

### Python

Šiame [Python laboratoriniame darbe](#step-1-create-a-basic-stdio-server) sukuriamas `MCPServer`
(pavadinimu `FastMCP` SDK 1.x versijoje), įrankiai registruojami dekoratoriais ir paleidžiamas
stdio transportas su `server.run(transport="stdio")`.

### .NET

Šiame fragmente sukonfigūruojamas transportas; toliau pateiktame išsamiame pavyzdyje taip pat
apibrėžiama `Tools` klasė.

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

Skirtingai nei serveriai, naudojantys pasenusį HTTP+SSE transportą, stdio serveriai:

- Nereikalauja žiniatinklio serverio sąrankos ar HTTP galinių punktų
- Kliento paleidžiami kaip antriniai procesai
- Bendrauja per stdin/ir stdout srautus
- Juos paprasčiau įgyvendinti ir derinti

## Praktinė užduotis: stdio serverio kūrimas

Kurdami serverį turime atsižvelgti į du dalykus:

- Klientas paleidžia serverį kaip antrinį procesą ir su juo bendrauja per stdin/ir stdout, todėl nereikia žiniatinklio serverio ar HTTP galinių punktų.
- stdout rezervuotas JSON-RPC pranešimams, todėl visi žurnalai turi būti rašomi į stderr.

## Laboratorinis darbas: paprasto MCP stdio serverio kūrimas

Šiame laboratoriniame darbe sukursite vietinį stdio serverį su įrankiais, kuriuos gali iškviesti MCP klientas.

### Būtinos sąlygos

- Python 3.10 arba naujesnė versija
- MCP Python SDK: `pip install "mcp[cli]>=2.3.0,<3"`
- Pagrindinės asinchroninio programavimo žinios

## Pagrindiniai skirtumai nuo nebenaudojamo SSE metodo

Čia pasenęs metodas reiškia senąjį HTTP+SSE transportą, o ne
SSE atsakymų formatą, naudojamą Streamable HTTP.

**Stdio transportas (Dabartinis standartas):**

- Paprastas antrinių procesų modelis – klientas paleidžia serverį kaip antrinį procesą
- Bendravimas per stdin/ir stdout, naudojant JSON-RPC pranešimus
- Nereikia konfigūruoti HTTP serverio
- Vietinio serverio procesui nereikia tinklo klausyklės
- Lengviau derinti ir kurti

**HTTP+SSE transportas** (nebenaudojamas nuo
[MCP 2025-03-26](https://modelcontextprotocol.io/specification/2025-03-26/basic/transports#backwards-compatibility)):

- Reikalingas HTTP serveris su SSE galiniais punktais
- Sudėtingesnė sąranka su žiniatinklio serverio infrastruktūra
- Papildomi HTTP galinių punktų saugos aspektai
- Dabar žiniatinklio scenarijuose jį pakeitė Streamable HTTP

### Serverio kūrimas naudojant stdio transportą

Norėdami sukurti stdio serverį, turime:

1. **Importuoti reikiamas bibliotekas** – mums reikia MCP serverio komponentų ir stdio transporto
2. **Sukurti serverio egzempliorių** – apibrėžti serverį ir jo galimybes
3. **Apibrėžti įrankius** – pridėti funkcijas, kurias norime pateikti
4. **Nustatyti transportą** – sukonfigūruoti stdio ryšį
5. **Paleisti serverį** – paleisti serverį ir apdoroti pranešimus

Kurkime jį žingsnis po žingsnio:

### 1 veiksmas: sukurkite bazinį stdio serverį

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

### 2 veiksmas: pridėkite daugiau įrankių

Pridėkite šias funkcijas į `server.py` prieš `if __name__ == "__main__"`
bloką. Priešingu atveju serveris bus paleistas dar jų neužregistravus.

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

### 3 veiksmas: paleiskite serverį

Įrašykite kodą kaip `server.py` ir paleiskite jį komandinėje eilutėje:

```bash
python server.py
```

Serveris bus paleistas ir lauks įvesties iš stdin. Jis bendrauja JSON-RPC pranešimais per stdio transportą.

### 4 veiksmas: testavimas naudojant Inspector

Serverį galite išbandyti naudodami MCP Inspector:

1. Paleiskite Inspector: `npx @modelcontextprotocol/inspector@2.18.0 python server.py`
2. Pasirinkite **šiuolaikinės** protokolo eros versiją ir prisijunkite prie serverio
3. Išbandykite sukurtus įrankius

## stdio serverio derinimas

### MCP Inspector naudojimas

MCP Inspector yra naudingas įrankis MCP serveriams derinti ir testuoti. Štai kaip jį naudoti su stdio serveriu:

1. **Paleiskite Inspector**:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0 python server.py
   ```

2. **Pasirinkite šiuolaikinio protokolo režimą ir prisijunkite**, tada išbandykite serverį:
   - Peržiūrėkite serverio galimybes
   - Išbandykite įrankius su skirtingais parametrais
   - Stebėkite JSON-RPC pranešimus
   - Derinkite ryšio problemas

Jei jūsų npm registre nėra Inspector 2.18.0, žr.
[alternatyvų variantą – CLI kūrimą iš šaltinio kodo](../13-mcp-inspector/README.md#installation).

### VS Code naudojimas

Inspector paleidžia atskirą serverio procesą. Atskiras VS Code derinimo paleidimas
paleidžia kitą procesą, todėl jo lūžio taškai nestebės Inspector serverio.
Naudokite stderr žurnalus arba prisijunkite prie kliento paleisto
proceso derintuvu.

### Dažni derinimo patarimai

- Naudokite `stderr` žurnalams rašyti – niekada nerašykite į `stdout` nes šis srautas skirtas MCP pranešimams
- Užtikrinkite, kad visi JSON-RPC pranešimai būtų atskirti naujos eilutės simboliais
- Prieš pridėdami sudėtingų funkcijų, pirmiausia išbandykite paprastus įrankius
- Naudokite Inspector pranešimų formatams patikrinti

<!-- markdownlint-disable-next-line MD033 -->
<a id="consuming-your-stdio-server-in-vs-code"></a>

## Prijunkite stdio serverį prie Claude Desktop

Sukūrę MCP stdio serverį, galite prijungti jį prie Claude Desktop
kaip atskiro pagrindinio kompiuterio, jei jo MCP klientas palaiko serverio protokolo versiją.
Jei naudojate VS Code su Copilot, vadovaukitės
[VS Code pamoka](../04-vscode/README.md) vietoj to.

### Konfigūracija

1. **Pridėkite MCP serverio įrašą** į `%APPDATA%\Claude\claude_desktop_config.json`
   (Windows) arba `~/Library/Application Support/Claude/claude_desktop_config.json`
   (Mac). Jei failo nėra, sukurkite jį ir išsaugokite esamus įrašus.
   Pavyzdyje nurodytą kelią pakeiskite absoliučiuoju keliu iki serverio:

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

   Nustatykite `command` kaip Python vykdomąjį failą aplinkoje, kurioje
   įdiegėte serverio priklausomybes. Windows keliuose pasviruosius brūkšnius
   JSON faile užrašykite kaip `\\` .

2. **Paleiskite Claude iš naujo**: Uždarykite ir vėl atidarykite Claude, kad būtų įkelta nauja serverio konfigūracija.

3. **Patikrinkite ryšį**: Pradėkite pokalbį su Claude ir išbandykite serverio įrankius:
   - „Ar galite pasisveikinti su manimi naudodami pasisveikinimo įrankį?“
   - „Apskaičiuokite 15 ir 27 sumą“
   - „Kokia serverio informacija?“

### TypeScript stdio serverio pavyzdys

Į repozitoriją įtrauktas [TypeScript sprendimas](solution/typescript/README.md) įgyvendina šiuos keturis įrankius. Visas jo įėjimo taškas:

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

### .NET stdio serverio pavyzdys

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

## Santrauka

Šioje atnaujintoje pamokoje sužinojote, kaip:

- Kurti vietinius MCP serverius naudojant dabartinį **stdio transportą**
- Atskirti nebenaudojamą HTTP+SSE transportą nuo stdio ir Streamable HTTP
- Kurti įrankius, kuriuos gali iškviesti MCP klientai
- Derinti serverį naudojant MCP Inspector
- Integruoti stdio serverį su VS Code ir Claude

Stdio leidžia vietiniam antriniam procesui neklausyti HTTP užklausų. Jis
nepakeičia autorizavimo, saugaus įrankių projektavimo ar šiuolaikinio HTTP transporto
nuotoliniams diegimams.


## Praktinė užduotis: stdio serverio testavimas

Dabar, kai sukūrėte stdio serverį, išbandykime, ar jis veikia tinkamai.

### Būtinos sąlygos

1. Turėkite Node.js ir npm, kad galėtumėte naudoti Inspector 2.18.0.
2. Įrašykite serverio kodą kaip `server.py`.

### Testavimas naudojant Inspector

1. **Paleiskite Inspector su savo serveriu**:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0 python server.py
   ```

2. **Atidarykite žiniatinklio sąsają**, pasirinkite šiuolaikinio protokolo režimą ir prisijunkite.

3. **Išbandykite įrankius**: 
   - Išbandykite įrankį `get_greeting` su skirtingais pavadinimais
   - Išbandykite įrankį `calculate_sum` su įvairiais skaičiais
   - Iškvieskite įrankį `get_server_info` ir peržiūrėkite serverio metaduomenis

4. **Stebėkite ryšį**: Inspector rodo tarp kliento ir serverio siunčiamus JSON-RPC pranešimus.

### Ką turėtumėte matyti

Tinkamai paleidus serverį, turėtumėte matyti:
- Inspector pateiktas serverio galimybes
- Testuoti skirtus įrankius
- Sėkmingai apsikeistus JSON-RPC pranešimus
- Sąsajoje rodomus įrankių atsakymus

### Dažnos problemos ir sprendimai

**Serveris nepasileidžia:**
- Patikrinkite, ar įdiegtos visos priklausomybės: `pip install "mcp[cli]>=2.3.0,<3"`
- Patikrinkite Python sintaksę ir įtraukų lygiavimą
- Konsolėje ieškokite klaidų pranešimų

**Įrankiai nerodomi:**
- Įsitikinkite, kad yra `@server.tool()` dekoratoriai
- Patikrinkite, ar įrankių funkcijos apibrėžtos prieš `main()`
- Patikrinkite, ar serveris tinkamai sukonfigūruotas

**Ryšio problemos:**
- Įsitikinkite, kad serveris tinkamai naudoja stdio transportą
- Patikrinkite, ar netrukdo kiti procesai
- Patikrinkite Inspector komandos sintaksę

## Užduotis

Pridėkite prie serverio vietinį įrankį ir išbandykite jį su keliomis įvestimis. Jei
nuspręsite kviesti išorinę API, nesiųskite jautrių duomenų ir laikykite jos
atsakymą nepatikimu.
## Sprendimas

[Sprendimas](./solution/README.md) Štai vienas galimas sprendimas su veikiančiu kodu.

## Svarbiausios išvados

Šiame skyriuje svarbiausios išvados yra šios:

- stdio transportas yra rekomenduojamas būdas vietiniams MCP serveriams.
- Stdio transportas leidžia MCP serveriams ir klientams sklandžiai bendrauti naudojant standartinius įvesties ir išvesties srautus.
- Stdio serverius galima tiesiogiai naudoti tiek su Inspector, tiek su Visual Studio Code, todėl juos paprasta derinti ir integruoti.

## Pasitikrinkite, ką išmokote

Kur stdio serveris turėtų rašyti diagnostikos žurnalus? Naudokite stderr; stdout perduoda
MCP pranešimus klientui.

## Pavyzdžiai 

- [Java skaičiuotuvas](../samples/java/calculator/README.md)
- [.NET skaičiuotuvas](../../../../03-GettingStarted/samples/csharp)
- [JavaScript skaičiuotuvas](../samples/javascript/README.md)
- [TypeScript skaičiuotuvas](../samples/typescript/README.md)
- [Python skaičiuotuvas](../../../../03-GettingStarted/samples/python) 

## Kas toliau

Dabar, kai išmokote kurti MCP serverius su stdio transportu, galite nagrinėti pažangesnes temas:

- **Toliau**: [HTTP srautinis perdavimas su MCP (Streamable HTTP)](../06-http-streaming/README.md) – sužinokite apie kitą palaikomą nuotolinių serverių transporto mechanizmą
- **Pažangiau**: [MCP saugos geriausios praktikos](../../02-Security/README.md) – užtikrinkite MCP serverių saugą
- **Produkcija**: [Diegimo strategijos](../09-deployment/README.md) – paruoškite serverius naudoti produkcinėje aplinkoje

## Papildomi ištekliai

- [SSE](https://developer.mozilla.org/en-US/docs/Web/API/Server-sent_events)
- [MCP specifikacija 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/) – dabartinė specifikacija
- [MCP SDK dokumentacija](https://github.com/modelcontextprotocol) – visų kalbų SDK nuorodos
- [Bendruomenės pavyzdžiai](../../06-CommunityContributions/README.md) – daugiau bendruomenės sukurtų serverių pavyzdžių

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->