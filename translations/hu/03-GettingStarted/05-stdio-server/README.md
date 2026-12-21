# MCP-kiszolgáló stdio átvitellel

Ez a lecke a következőre vonatkozik: [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Szint:** Kezdő. **Becsült időigény:** 45–90 perc, a beállítás nélkül.
**Előfeltétel:** [Az első kiszolgáló](../01-first-server/README.md).

**Útvonal:** [Előző: VS Code](../04-vscode/README.md) |
[Következő: Streamable HTTP](../06-http-streaming/README.md).

Használj **stdio-t** amikor egy kliens helyi kiszolgálófolyamatot indít. Használj
**Streamable HTTP-t** külön üzemeltetett, hitelesítést használó kiszolgálóhoz,
valamint HTTP-biztonsági vezérlőket. Egyik átviteli mód sem minden esetben biztonságosabb
vagy gyorsabb a másiknál; válassz a telepítési környezetednek megfelelően.

A stdio átviteli mód az MCP-üzeneteket a gyermekfolyamat szabványos bemenetén
és kimenetén továbbítja. Az örökölt HTTP+SSE átviteli mód elavult; ez azonban nem jelenti az
SSE-válaszok elavulását a jelenlegi Streamable HTTP-n belül.

## Áttekintés

Ez a lecke bemutatja, hogyan lehet MCP-kiszolgálókat készíteni és használni a stdio átviteli mód segítségével.

## Tanulási célok

A lecke végére képes leszel:

- MCP-kiszolgálót készíteni stdio átviteli móddal.
- MCP-kiszolgálót hibakeresni az Inspector segítségével.
- MCP-kiszolgálót használni a Visual Studio Code-dal.
- A stdio használatát választani kliens által kezelt helyi folyamathoz, a HTTP-t pedig üzemeltetett kiszolgálóhoz.


## stdio átviteli mód – működés

A stdio átviteli mód az MCP Specification két szabványos átviteli módjának egyike
`2026-07-28`. Így működik:

- **Egyszerű kommunikáció**: A kiszolgáló JSON-RPC-üzeneteket olvas a szabványos bemenetről (`stdin`) és az üzeneteket a szabványos kimenetre küldi (`stdout`).
- **Folyamat-alapú**: A kliens alfolyamatként indítja el az MCP-kiszolgálót.
- **Üzenetformátum**: Az üzenetek egyedi JSON-RPC-kérések, értesítések vagy válaszok, amelyeket újsorok választanak el.
- **Naplózás**: A kiszolgáló UTF-8 karakterláncokat ÍRHAT a szabványos hibakimenetre (`stderr`) naplózási célból.

### Fő követelmények:
- Az üzeneteket újsorokkal KELL elválasztani, és NEM tartalmazhatnak beágyazott újsorokat
- A kiszolgáló SEMMIT sem írhat a `stdout` kimenetre, ami nem érvényes MCP-üzenet
- A kliens SEMMIT sem írhat a kiszolgáló `stdin` bemenetére, ami nem érvényes MCP-üzenet

### TypeScript

A [TypeScript-példa](#typescript-stdio-server-example) a korszerű
kiszolgálási belépési pontot használja az örökölt kézfogási kapcsolat helyett.

### Python

A [Python-gyakorlat](#step-1-create-a-basic-stdio-server) létrehoz egy `MCPServer`
(nevű objektumot `FastMCP` az SDK 1.x verziójában), dekorátorokkal regisztrálja az eszközöket, és elindítja a
stdio átviteli módot a következővel: `server.run(transport="stdio")`.

### .NET

Ez a részlet beállítja az átviteli módot; az alábbi teljes példa emellett
meghatározza a `Tools` osztályt is.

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

Az örökölt HTTP+SSE átviteli módot használó kiszolgálókkal ellentétben a stdio-kiszolgálók:

- Nem igényelnek webszerver-beállítást vagy HTTP-végpontokat
- A kliens alfolyamatként indítja el őket
- A stdin/és stdout adatfolyamokon kommunikálnak
- Egyszerűbb megvalósítani és hibakeresni őket

## Gyakorlat: stdio-kiszolgáló létrehozása

A kiszolgáló létrehozásakor két dolgot kell szem előtt tartanunk:

- A kliens alfolyamatként indítja el a kiszolgálót, és stdin/és stdout használatával kommunikál vele, ezért nincs szükség webszerverre vagy HTTP-végpontokra.
- Az stdout a JSON-RPC-üzenetek számára van fenntartva, ezért minden naplózást a stderr kimenetre kell írni.

## Labor: egyszerű MCP stdio-kiszolgáló létrehozása

Ebben a laborban hozz létre egy helyi stdio-kiszolgálót olyan eszközökkel, amelyeket egy MCP-kliens meghívhat.

### Előfeltételek

- Python 3.10 vagy újabb
- MCP Python SDK: `pip install "mcp[cli]>=2.3.0,<3"`
- Az aszinkron programozás alapvető ismerete

## Fő különbségek az elavult SSE-megközelítéshez képest

Itt az elavult megközelítés az örökölt HTTP+SSE átviteli módot jelenti, nem a
Streamable HTTP által használt SSE-válaszformátumot.

**Stdio átviteli mód (Jelenlegi szabvány):**

- Egyszerű alfolyamat-modell – a kliens gyermekfolyamatként indítja el a kiszolgálót
- Kommunikáció stdin/és stdout használatával, JSON-RPC-üzenetekkel
- Nincs szükség HTTP-kiszolgáló beállítására
- A helyi kiszolgálófolyamat nem figyel hálózati kapcsolatokra
- Egyszerűbb hibakeresés és fejlesztés

**HTTP+SSE átviteli mód** (elavult azóta, hogy a következő verzióban
[MCP 2025-03-26](https://modelcontextprotocol.io/specification/2025-03-26/basic/transports#backwards-compatibility)):

- HTTP-kiszolgálóra volt szükség SSE-végpontokkal
- Bonyolultabb beállítás webkiszolgáló-infrastruktúrával
- További biztonsági szempontok a HTTP-végpontok esetében
- Webes helyzetekben ezt a Streamable HTTP váltotta fel

### Kiszolgáló létrehozása stdio átviteli móddal

A stdio-kiszolgáló létrehozásához a következőket kell tennünk:

1. **Szükséges könyvtárak importálása** - Szükségünk van az MCP-kiszolgáló összetevőire és a stdio átviteli módra
2. **Kiszolgálópéldány létrehozása** - Határozd meg a kiszolgálót a képességeivel együtt
3. **Eszközök meghatározása** - Add hozzá a közzétenni kívánt funkciókat
4. **Az átviteli mód beállítása** - A stdio-kommunikáció konfigurálása
5. **A kiszolgáló futtatása** - Indítsd el a kiszolgálót, és kezeld az üzeneteket

Építsük fel lépésről lépésre:

### 1. lépés: Alapvető stdio-kiszolgáló létrehozása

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

### 2. lépés: További eszközök hozzáadása

Add hozzá ezeket a függvényeket a következőhöz: `server.py` a `if __name__ == "__main__"`
blokk elé. Ellenkező esetben a kiszolgáló a regisztrálásuk előtt elindul.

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

### 3. lépés: A kiszolgáló futtatása

Mentsd a kódot a következő néven: `server.py` és futtasd a parancssorból:

```bash
python server.py
```

A kiszolgáló elindul, és a stdin bemenetre vár. A stdio átviteli módon keresztül, JSON-RPC-üzenetek használatával kommunikál.

### 4. lépés: Tesztelés az Inspectorral

Az MCP Inspector segítségével tesztelheted a kiszolgálót:

1. Indítsd el az Inspectort: `npx @modelcontextprotocol/inspector@2.18.0 python server.py`
2. Válaszd a **modern** protokollkorszakot, majd csatlakozz a kiszolgálóhoz
3. Teszteld a létrehozott eszközöket

## A stdio-kiszolgáló hibakeresése

### Az MCP Inspector használata

Az MCP Inspector hasznos eszköz az MCP-kiszolgálók hibakereséséhez és teszteléséhez. Így használhatod a stdio-kiszolgálóval:

1. **Indítsd el az Inspectort**:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0 python server.py
   ```

2. **Válaszd a modern protokollmódot, és csatlakozz**, majd teszteld a kiszolgálót:
   - A kiszolgáló képességeinek megtekintése
   - Eszközök tesztelése különböző paraméterekkel
   - JSON-RPC-üzenetek figyelése
   - Kapcsolódási problémák hibakeresése

Ha az npm-regisztered nem biztosítja az Inspector 2.18.0 verzióját, lásd a
[CLI-forrásból történő összeállítási alternatívát](../13-mcp-inspector/README.md#installation).

### A VS Code használata

Az Inspector a saját kiszolgálófolyamatát indítja el. Egy külön VS Code-hibakeresési indítás
másik folyamatot indít, ezért annak töréspontjai nem figyelik az Inspector
kiszolgálóját. Használj stderr-naplókat, vagy csatlakoztass hibakeresőt a
kliens által elindított folyamathoz.

### Gyakori hibakeresési tippek

- Használd a `stderr` naplózáshoz – soha ne írj a `stdout` kimenetre, mert az az MCP-üzenetek számára van fenntartva
- Gondoskodj róla, hogy minden JSON-RPC-üzenetet újsor válasszon el
- Először egyszerű eszközökkel tesztelj, mielőtt összetett funkciókat adnál hozzá
- Az Inspectorral ellenőrizd az üzenetformátumokat

<!-- markdownlint-disable-next-line MD033 -->
<a id="consuming-your-stdio-server-in-vs-code"></a>

## stdio-kiszolgáló csatlakoztatása a Claude Desktophoz

Miután elkészítetted az MCP stdio-kiszolgálót, külön gazdagépként csatlakoztathatod a Claude Desktophoz,
ha az MCP-kliense támogatja a kiszolgáló protokollverzióját.
A Copilottal használható VS Code esetében kövesd a
[VS Code-leckét](../04-vscode/README.md) helyette.

### Konfiguráció

1. **Adj hozzá egy MCP-kiszolgáló-bejegyzést** a következőhöz: `%APPDATA%\Claude\claude_desktop_config.json`
   (Windows) vagy `~/Library/Application Support/Claude/claude_desktop_config.json`
   (Mac). Ha a fájl még nem létezik, hozd létre, a meglévő bejegyzéseket pedig őrizd meg.
   Cseréld ki a példában szereplő elérési utat a kiszolgáló abszolút elérési útjára:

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

   Állítsd be a `command` értékét annak a Python-futtatható fájlnak az elérési útjára, amely abban a környezetben található, ahol
   telepítetted a kiszolgáló függőségeit. A Windows elérési utakban a fordított perjeleket
   írd át `\\` formában a JSON-ban.

2. **Indítsd újra a Claude-ot**: Zárd be, majd nyisd meg újra a Claude-ot az új kiszolgálókonfiguráció betöltéséhez.

3. **Kapcsolat tesztelése**: Kezdj beszélgetést a Claude-dal, és próbáld ki a kiszolgáló eszközeit:
   - „Üdvözölnél a köszöntőeszköz használatával?”
   - „Számold ki 15 és 27 összegét.”
   - „Mi a kiszolgáló adata?”

### TypeScript stdio-kiszolgáló példa

A verziókövetésben szereplő [TypeScript-megoldás](solution/typescript/README.md) megvalósítja ezt a négy eszközt. A teljes belépési pontja:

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

### .NET stdio-kiszolgáló példa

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

## Összefoglalás

Ebben a frissített leckében megtanultad, hogyan lehet:

- Helyi MCP-kiszolgálókat készíteni a jelenlegi **stdio átviteli móddal**
- Megkülönböztetni az elavult HTTP+SSE átviteli módot a stdio és a Streamable HTTP használatától
- Olyan eszközöket létrehozni, amelyeket az MCP-kliensek meghívhatnak
- Hibakeresni a kiszolgálót az MCP Inspector segítségével
- Integrálni a stdio-kiszolgálót a VS Code-dal és a Claude-dal

A stdio esetén nincs szükség HTTP-figyelőre egy helyi gyermekfolyamathoz. Ez nem
helyettesíti az engedélyezést, a biztonságos eszköztervezést vagy a távoli
telepítésekhez használt korszerű HTTP-átviteli módot.


## Gyakorlat: a stdio-kiszolgáló tesztelése

Most, hogy elkészítetted a stdio-kiszolgálót, teszteljük le, hogy megfelelően működik-e.

### Előfeltételek

1. Legyen elérhető a Node.js és az npm az Inspector 2.18.0 verziójához.
2. Mentsd a kiszolgáló kódját a következő néven: `server.py`.

### Tesztelés az Inspectorral

1. **Indítsd el az Inspectort a kiszolgálóddal**:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0 python server.py
   ```

2. **Nyisd meg a webes felületet,**, válaszd a modern protokollmódot, majd csatlakozz.

3. **Teszteld az eszközöket**: 
   - Próbáld ki a `get_greeting` eszközt különböző nevekkel
   - Teszteld a `calculate_sum` eszközt különböző számokkal
   - Hívd meg a `get_server_info` eszközt a kiszolgáló metaadatainak megtekintéséhez

4. **Figyeld a kommunikációt**: Az Inspector megjeleníti a kliens és a kiszolgáló között váltott JSON-RPC-üzeneteket.

### Amit látnod kell

Ha a kiszolgáló megfelelően elindul, a következőket kell látnod:
- A kiszolgáló képességei felsorolva az Inspectorban
- Tesztelhető eszközök
- Sikeres JSON-RPC-üzenetváltások
- Az eszközök válaszai megjelennek a felületen

### Gyakori problémák és megoldások

**A kiszolgáló nem indul el:**
- Ellenőrizd, hogy minden függőség telepítve van-e: `pip install "mcp[cli]>=2.3.0,<3"`
- Ellenőrizd a Python szintaxisát és behúzásait
- Keresd a hibaüzeneteket a konzolon

**Az eszközök nem jelennek meg:**
- Győződj meg róla, hogy a `@server.tool()` dekorátorok szerepelnek
- Ellenőrizd, hogy az eszközfüggvények a `main()`
- előtt vannak-e meghatározva

**Kapcsolódási problémák:**
- Győződj meg róla, hogy a kiszolgáló megfelelően használja a stdio átviteli módot
- Ellenőrizd, hogy más folyamatok nem zavarják-e a működést
- Ellenőrizd az Inspector parancsának szintaxisát

## Feladat

Adj hozzá egy helyi eszközt a kiszolgálóhoz, és teszteld több bemenettel. Ha úgy
döntesz, hogy külső API-t hívsz meg, ne küldj érzékeny adatokat, és kezeld a válaszát
nem megbízhatóként.
## Megoldás

[Megoldás](./solution/README.md) Íme egy lehetséges megoldás működő kóddal.

## Legfontosabb tudnivalók

A fejezet legfontosabb tanulságai a következők:

- A stdio átviteli mód a helyi MCP-kiszolgálók ajánlott megoldása.
- A stdio átviteli mód lehetővé teszi az MCP-kiszolgálók és -kliensek zökkenőmentes kommunikációját a szabványos bemeneti és kimeneti adatfolyamokon keresztül.
- Az Inspector és a Visual Studio Code is használható stdio-kiszolgálók közvetlen elérésére, így a hibakeresés és az integráció egyszerű.

## Ellenőrizd, hogy megértetted-e

Hová írja a stdio-kiszolgáló a diagnosztikai naplókat? A stderr kimenetre; az stdout az
MCP-üzenetek klienshez történő továbbítására szolgál.

## Példák 

- [Java számológép](../samples/java/calculator/README.md)
- [.NET számológép](../../../../03-GettingStarted/samples/csharp)
- [JavaScript számológép](../samples/javascript/README.md)
- [TypeScript számológép](../samples/typescript/README.md)
- [Python számológép](../../../../03-GettingStarted/samples/python) 

## Mi következik?

Most, hogy megtanultad, hogyan készíts MCP-kiszolgálókat stdio átviteli móddal, további haladó témákat is megismerhetsz:

- **Következő**: [HTTP-adatfolyamok MCP-vel (Streamable HTTP)](../06-http-streaming/README.md) - Ismerd meg a távoli kiszolgálókhoz támogatott másik átviteli módot
- **Haladó**: [MCP-biztonsági ajánlott eljárások](../../02-Security/README.md) - Valósíts meg biztonsági megoldásokat MCP-kiszolgálóidban
- **Éles környezet**: [Telepítési stratégiák](../09-deployment/README.md) - Telepítsd kiszolgálóidat éles használatra

## További források

- [SSE](https://developer.mozilla.org/en-US/docs/Web/API/Server-sent_events)
- [MCP Specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/) - Aktuális specifikáció
- [MCP SDK dokumentáció](https://github.com/modelcontextprotocol) - SDK-referenciák minden nyelvhez
- [Közösségi példák](../../06-CommunityContributions/README.md) - További közösségi kiszolgálópéldák

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->