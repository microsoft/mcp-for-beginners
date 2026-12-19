# Streamable HTTP a Model Context Protocol használatával (MCP)

Ez a lecke a következőhöz készült [MCP-specifikáció, 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Szint:** Kezdő. **Becsült idő:** 45–90 perc, a beállítási idő nélkül.
**Előfeltétel:** [A stdio-átvitel](../05-stdio-server/README.md) és
a HTTP alapszintű ismerete.

**Tanulási útvonal:** [Előző: stdio-átvitel](../05-stdio-server/README.md) |
[Következő: MCP Inspector](../13-mcp-inspector/README.md).

Ez a lecke bemutatja a Streamable HTTP használatával történő adatfolyam-továbbítást. A helyi példák
loopback címen használják a HTTP-t; távoli telepítés esetén HTTPS-re, megfelelő hitelesítésre
és hálózati vezérlőkre van szükség. Megismerjük az átviteli módokat, az előrehaladási értesítéseket és
a régebbi HTTP+SSE-átvitelről való átállást.

## A lecke végére képes leszel

- Kiválasztani a stdio és a Streamable HTTP közül a telepítéshez megfelelőt.
- Elmagyarázni a kérésekhez kötött előrehaladási értesítéseket.
- Futtatni egy helyi HTTP-példát, és azonosítani a távoli telepítéshez szükséges vezérlőket.

> [!NOTE]
> A repóban található megoldások a következőre készültek: **MCP-specifikáció `2026-07-28`**.
> A jelenlegi Streamable HTTP-kérések önállóak
> POST-kérések, amelyek tartalmazzák a `MCP-Protocol-Version` és `Mcp-Method` fejléceket, valamint
> `Mcp-Name` ahol ez szükséges. Lásd:
> [Mi változott az MCP-ben: a 2026-07-28-i specifikáció](../../01-CoreConcepts/mcp-2026-07-28.md)
> mielőtt ezeket a példákat új implementációban használnád.

## Átviteli mechanizmusok és adatfolyam-továbbítás az MCP-ben

Ez a szakasz az MCP-ben elérhető különböző átviteli mechanizmusokat és azok szerepét mutatja be, amelyek valós idejű kommunikációt tesznek lehetővé az ügyfelek és a kiszolgálók között.

### Mi az az átviteli mechanizmus?

Az átviteli mechanizmus határozza meg, hogyan cserél adatokat az ügyfél és a kiszolgáló. Az MCP többféle átviteli módot támogat, hogy megfeleljen a különböző környezeteknek és igényeknek:

- **stdio**: Szabványos bemenet/és kimenet, helyi és parancssori eszközökhöz megfelelő. Egyszerű, de webes vagy felhőalapú használatra nem alkalmas.
- **HTTP+SSE**: A régebbi távoli átviteli mód, amely az MCP-ben elavulttá vált `2025-03-26`
    és helyét a Streamable HTTP vette át. Új implementációkhoz ne használd.
- **Streamable HTTP**: Modern, HTTP-alapú adatfolyam-átviteli mód, amely támogatja az értesítéseket és jobb skálázhatóságot biztosít. A legtöbb éles és felhőalapú felhasználási esethez ezt ajánljuk.

### Összehasonlító táblázat

Az alábbi táblázatban összehasonlíthatod ezeket az átviteli mechanizmusokat:

| Átviteli mód | Állapot | Értesítések | Jellemző felhasználás |
|---|---|---|---|
| stdio | Aktuális | Igen | Helyi alfolyamatok |
| HTTP+SSE | Elavult | Igen | Régebbi távoli implementációk |
| Streamable HTTP | Aktuális | Igen | Távoli és felhőalapú kiszolgálók |

> **Tipp:** A megfelelő átviteli mód kiválasztása hatással van a teljesítményre, a skálázhatóságra és a felhasználói élményre. **A Streamable HTTP** a modern, skálázható és felhőre kész alkalmazásokhoz ajánlott.

A szabványos átviteli módok a stdio és a Streamable HTTP. A HTTP+SSE csak
régebbi példákban fordul elő.

## Adatfolyam-továbbítás: fogalmak és indokok

A hatékony, valós idejű kommunikációs rendszerek megvalósításához elengedhetetlen az adatfolyam-továbbítás alapfogalmainak és céljainak megértése.

**Az adatfolyam-továbbítás** olyan hálózati programozási technika, amely lehetővé teszi az adatok kisebb, kezelhető darabokban vagy eseménysorozatként történő küldését és fogadását, ahelyett, hogy megvárnánk a teljes válasz elkészültét. Ez különösen hasznos a következő esetekben:

- Nagy fájlok vagy adatkészletek.
- Valós idejű frissítések (például csevegés, folyamatjelző sávok).
- Hosszan futó számítások, amelyek során tájékoztatni szeretnéd a felhasználót.

Íme, amit érdemes tudnod az adatfolyam-továbbításról, röviden:

- Az adatok fokozatosan érkeznek meg, nem egyszerre.
- Az ügyfél már érkezés közben feldolgozhatja az adatokat.
- Csökkenti az észlelt késleltetést és javítja a felhasználói élményt.

### Miért használjunk adatfolyam-továbbítást?

Az adatfolyam-továbbítás használatának okai a következők:

- A felhasználók azonnal visszajelzést kapnak, nem csak a folyamat végén
- Valós idejű alkalmazásokat és reszponzív felhasználói felületeket tesz lehetővé
- Hatékonyabban használja a hálózati és számítási erőforrásokat

### Példa: aktuális MCP- és általános HTTP-adatfolyam-továbbítás

A Python-példa az aktuális MCP-t használja. Az alábbi rövid Java WebFlux-példa
általános HTTP-t mutat be, **nem MCP-implementációt**: a GET-végpontja
nem valósít meg felderítést, eszközöket vagy kérésmetaadatokat. Teljes körű, aktuális
Java MCP-implementációkhoz használd a [kiszolgáló- és ügyfélútmutatót](solution/java/README.md),
amely egy `calculate` eszközhívás közben jelent előrehaladást.

#### Python

**Kiszolgáló (Python, a hivatalos MCP HTTP-alkalmazással):**

```python
"""Stateless MCP Streamable HTTP with request-scoped progress."""

import asyncio

from mcp.server import MCPServer
from mcp.server.mcpserver import Context
from mcp.server.transport_security import TransportSecuritySettings

mcp = MCPServer("File processing")
security = TransportSecuritySettings(
    enable_dns_rebinding_protection=True,
    allowed_hosts=["127.0.0.1:*", "localhost:*"],
    allowed_origins=["http://127.0.0.1:*", "http://localhost:*"],
)


@mcp.tool()
async def process_files(message: str, ctx: Context) -> dict[str, object]:
    """Simulate processing three files and stream increasing progress."""
    files = [f"file_{index}.txt" for index in range(1, 4)]
    for completed, name in enumerate(files, 1):
        await asyncio.sleep(0.05)
        await ctx.report_progress(completed, total=len(files), message=f"Processed {name}")
    return {"files": files, "message": message}


app = mcp.streamable_http_app(
    stateless_http=True, transport_security=security, host="127.0.0.1",
)


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="127.0.0.1", port=8000)
```

**Ügyfél (Python, a hivatalos MCP-ügyféllel):**

```python
"""Consume MCP progress on the POST response, without a legacy GET stream."""

import asyncio

from mcp import Client
from mcp.types import DiscoverResult


async def show_progress(progress: float, total: float | None, message: str | None) -> None:
    print(f"{progress}/{total}: {message}")


async def main() -> None:
    async with Client("http://127.0.0.1:8000/mcp", mode="2026-07-28") as client:
        discovery = DiscoverResult.model_validate(await client.session.send_discover("2026-07-28"))
        client.session.adopt(discovery)
        result = await client.call_tool(
            "process_files", {"message": "hello"}, progress_callback=show_progress,
        )
        if result.is_error:
            raise RuntimeError(str(result.content))
        print(result.structured_content)


if __name__ == "__main__":
    asyncio.run(main())
```

A kiszolgáló három előrehaladási értesítést küld, majd visszaad egy teljes
eszközeredményt. Az SDK kezeli a POST-válasz adatfolyamát, és az előrehaladást
összekapcsolja a hívás visszahívási függvényével. Nincs szükség `requests` vagy FastAPI-függőségre.

#### Java

**Kiszolgáló (Java, Spring Boot és Server-Sent Events használatával):**

```java
@RestController
public class CalculatorController {

    @GetMapping(value = "/calculate", produces = MediaType.TEXT_EVENT_STREAM_VALUE)
    public Flux<ServerSentEvent<String>> calculate(@RequestParam double a,
                                                   @RequestParam double b,
                                                   @RequestParam String op) {
        
        double result;
        switch (op) {
            case "add": result = a + b; break;
            case "sub": result = a - b; break;
            case "mul": result = a * b; break;
            case "div": result = b != 0 ? a / b : Double.NaN; break;
            default: result = Double.NaN;
        }

        return Flux.<ServerSentEvent<String>>just(
                    ServerSentEvent.<String>builder()
                        .event("info")
                        .data("Calculating: " + a + " " + op + " " + b)
                        .build(),
                    ServerSentEvent.<String>builder()
                        .event("result")
                        .data(String.valueOf(result))
                        .build()
                )
                .delayElements(Duration.ofSeconds(1));
    }
}
```

**Ügyfél (Java, Spring WebFlux WebClient használatával):**

```java
@SpringBootApplication
public class CalculatorClientApplication implements CommandLineRunner {

    private final WebClient client = WebClient.builder()
            .baseUrl("http://localhost:8080")
            .build();

    @Override
    public void run(String... args) {
        client.get()
                .uri(uriBuilder -> uriBuilder
                        .path("/calculate")
                        .queryParam("a", 7)
                        .queryParam("b", 5)
                        .queryParam("op", "mul")
                        .build())
                .accept(MediaType.TEXT_EVENT_STREAM)
                .retrieve()
                .bodyToFlux(String.class)
                .doOnNext(System.out::println)
                .blockLast();
    }
}
```

**Java-implementációs megjegyzések:**

- A Spring Boot reaktív veremét használja a `Flux` adatfolyam-továbbításhoz
- `ServerSentEvent` strukturált esemény-adatfolyamot biztosít a következő eseménytípusokkal:
- `WebClient` a `bodyToFlux()` reaktív adatfolyam-fogyasztást tesz lehetővé
- `delayElements()` szimulálja az események közötti feldolgozási időt
- Az események típusa lehet például (`info`, `result`) az ügyfél általi jobb feldolgozás érdekében

### Összehasonlítás: hagyományos adatfolyam-továbbítás és MCP-adatfolyam-továbbítás

A hagyományos adatfolyam-továbbítás és az MCP-beli működés közötti különbségeket így ábrázolhatjuk:

| Jellemző                | Hagyományos HTTP-adatfolyam         | MCP-adatfolyam (Értesítések)      |
|------------------------|-------------------------------|-------------------------------------|
| Fő válasz          | Darabokban                       | Egyetlen, a végén                      |
| Előrehaladási frissítések       | Adatdarabokként küldve           | Értesítésként küldve               |
| Ügyfél követelményei    | Fel kell dolgoznia az adatfolyamot           | Kérésenkénti SDK-előrehaladási visszahívás      |
| Felhasználási eset               | Nagy fájlok, MI-token-adatfolyamok | Kéréshez kötött előrehaladás             |

### Ajánlások

Az ügyfélszerződés alapján válassz egy általános HTTP-végpontot, például a Java- `/calculate`
összehasonlító példában szereplőt, vagy az MCP-t. Egy általános végpont megfelelhet
egyszerű adatfolyamokhoz; az MCP előrehaladási értesítései segítenek jelenteni a
hosszan futó eszközhívások állapotát, miközben a végeredmény külön marad.

## Adatfolyam-továbbítás az MCP-ben

Az MCP-ben a végső eszközválasz továbbra is teljes JSON-RPC-eredmény marad.
Amíg egy kérés feldolgozása folyamatban van, a válasz adatfolyama tartalmazhat
`notifications/progress` az adott kérés előrehaladási tokenjével összekapcsolt üzeneteket.

### Hogyan működik

A fő eredmény továbbra is egyetlen válaszként érkezik. A feldolgozás közben azonban külön üzenetként értesítések is küldhetők, így valós időben frissíthetik az ügyfelet. Az ügyfélnek képesnek kell lennie ezen értesítések kezelésére és megjelenítésére.

### Gyakorlat: a kéréshez kötött előrehaladás fogadása

Indítsd el a [helyi Python-kiszolgálót](./solution/python/README.md). Ez az ügyfél
a repóban található `process_files` eszközt használja, nem feltételezi, hogy egy külső
hosztolt szolgáltatás támogatja az aktuális specifikációt. Semmilyen adat nem hagyja el a loopback címet.

A CPython 3.13.17 és egy aktivált virtuális környezet használatával telepítsd az SDK-t:

```sh
python -m pip install "mcp==2.3.0"
```

Mentsd ezt `progress_client.py` néven, majd futtasd `python progress_client.py`:

```python
"""Consume MCP progress on the POST response, without a legacy GET stream."""

import asyncio

from mcp import Client
from mcp.types import DiscoverResult


async def show_progress(progress: float, total: float | None, message: str | None) -> None:
    print(f"{progress}/{total}: {message}")


async def main() -> None:
    async with Client("http://127.0.0.1:8000/mcp", mode="2026-07-28") as client:
        discovery = DiscoverResult.model_validate(await client.session.send_discover("2026-07-28"))
        client.session.adopt(discovery)
        result = await client.call_tool(
            "process_files", {"message": "hello"}, progress_callback=show_progress,
        )
        if result.is_error:
            raise RuntimeError(str(result.content))
        print(result.structured_content)


if __name__ == "__main__":
    asyncio.run(main())
```

Három, egyre növekvő előrehaladási frissítésre, majd a teljes fájleredményre számíts.
A szkript ellenőrzi a `is_error` értékét, mert egy eszköz akkor is hibát jelezhet, ha a HTTP-kérés sikeres.
Az előrehaladás ehhez a POST-válaszhoz tartozik; nincs szükség tartós protokoll-munkamenetre,
önálló GET-adatfolyamra vagy munkamenet-azonosítóra.

## Mi az az értesítés?

Azt mondtuk, hogy „értesítés”. Mit jelent ez az MCP kontextusában?

Az értesítés olyan JSON-RPC-üzenet, amelynek nincs `id` mezője, és nem
érkezik rá válasz. Az MCP értesítéseket használ az előrehaladáshoz, a megszakításhoz és
más, egyirányú eseményekhez.

Az MCP `2026-07-28` nem használ inicializálási kézfogást vagy
`notifications/initialized`elemet. Az SDK minden művelethez külön küldi el a kérés metaadatait.
függetlenül, műveletenként.

Egy értesítés például így néz ki JSON-üzenetként:

```json
{
  "jsonrpc": "2.0",
  "method": "notifications/progress",
  "params": {
    "progressToken": "request-42",
    "progress": 1,
    "total": 3,
    "message": "Processed file 1"
  }
}
```

Az ügyfél a kezdeményező kérés metaadataiban adja meg az előrehaladási tokent.
Tokenek kézi létrehozása helyett használd az SDK előrehaladási visszahívásait.
Az előrehaladás nem a sávon kívüli csatornán zajlik: az aktív kéréshez tartozik.
Diagnosztikához stdio esetén használj stderr-t, vagy strukturált megfigyelhetőségi megoldást, például
OpenTelemetryt, ne az elavult protokollszintű Logging funkciót.

## Értesítések implementálása az MCP-ben

Az MCP-beli értesítések implementálásához be kell állítanod a kiszolgáló és az ügyfél oldalát is a valós idejű frissítések kezelésére. Így az alkalmazásod azonnali visszajelzést adhat a felhasználóknak a hosszan futó műveletek során.

### Kiszolgálóoldal: értesítések küldése

Kezdjük a kiszolgáló oldalával. Az MCP-ben olyan eszközöket definiálsz, amelyek kérésfeldolgozás közben értesítéseket küldhetnek. A kiszolgáló a kontextusobjektumot használja (általában `ctx`) az ügyfélnek küldött üzenetek továbbítására.

#### Python

```python
from mcp.server.mcpserver import Context

@mcp.tool()
async def process_files(message: str, ctx: Context) -> dict[str, object]:
    """Simulate processing three files and stream increasing progress."""
    files = [f"file_{index}.txt" for index in range(1, 4)]
    for completed, name in enumerate(files, 1):
        await asyncio.sleep(0.05)
        await ctx.report_progress(completed, total=len(files), message=f"Processed {name}")
    return {"files": files, "message": message}
```

A `process_files` eszköz fájlfeldolgozás közben előrehaladást jelent.
`ctx.report_progress(...)` A `notifications/progress`üzenetet küld; nem használja
az elavult naplózási visszahívást.

Az előrehaladás érdekében hagyd bekapcsolva a HTTP-válasz adatfolyam-továbbítását, és adj meg egy
`progress_callback` értéket az eszköz meghívásakor. A repóban található kiszolgáló így futtatható:

```python
# app was built with stateless_http=True and Host/Origin checks.
import uvicorn
uvicorn.run(app, host="127.0.0.1", port=8000)
```

#### .NET

```csharp
using System.ComponentModel;
using ModelContextProtocol;
using ModelContextProtocol.Server;

[McpServerToolType]
public sealed class FileTools
{
    [McpServerTool, Description("A tool that sends progress notifications")]
    public static async Task<string> ProcessFiles(
        string message,
        IProgress<ProgressNotificationValue> progress,
        CancellationToken cancellationToken)
    {
        for (int i = 1; i <= 3; i++)
        {
            progress.Report(new ProgressNotificationValue
            {
                Progress = i,
                Total = 3,
                Message = $"Processing file {i}/3..."
            });
            await Task.Delay(500, cancellationToken);
        }

        return $"Done: {message}";
    }
}
```

Ebben a .NET-példában az `ProcessFiles` eszközt a `[McpServerTool]` attribútum jelöli meg, és az eszköz három előrehaladási értesítést küld az ügyfélnek, miközben feldolgozza az egyes fájlokat. Az SDK automatikusan beilleszti a `IProgress<ProgressNotificationValue>` paramétert (ez nem jelenik meg az eszköz bemeneti sémájában), és minden `progress.Report(...)` hívás egy `notifications/progress` üzenetet küld az ügyfélnek.

Ha értesítéseket szeretnél engedélyezni a .NET MCP-kiszolgálódon, használd a Streamable HTTP-átvitelt a `ModelContextProtocol.AspNetCore` csomagból:

```csharp
var builder = WebApplication.CreateBuilder(args);
builder.Configuration["AllowedHosts"] = "localhost;127.0.0.1;[::1]";
builder.WebHost.UseUrls("http://127.0.0.1:5000");

builder.Services
    .AddMcpServer()
    .WithHttpTransport(options => options.Stateless = true)
    .WithTools<FileTools>();

var app = builder.Build();
app.Use(async (context, next) =>
{
    var origin = context.Request.Headers.Origin;
    if (origin.Count > 0 &&
        (origin.Count != 1 || !string.Equals(origin[0],
            $"{context.Request.Scheme}://{context.Request.Host}", StringComparison.OrdinalIgnoreCase)))
    {
        context.Response.StatusCode = StatusCodes.Status403Forbidden;
        return;
    }
    await next(context);
});
app.MapMcp("/mcp");
app.Run();
```

### Ügyféloldal: értesítések fogadása

Az ügyfélnek olyan üzenetkezelőt kell implementálnia, amely feldolgozza és megjeleníti a beérkező értesítéseket.

#### Python

A [gyakorlati feladat ügyfele](#exercise-consume-request-scoped-progress),
`show_progress` kezeli a hívás előrehaladását. A kifejezett, vezetéken keresztüli felderítés telepíti
a kiszolgáló képességeit a `call_tool`előtt; az SDK összekapcsolja a frissítéseket
a kezdeményező kéréssel.

#### .NET

```csharp
using ModelContextProtocol;
using ModelContextProtocol.Client;
using ModelContextProtocol.Protocol;

var transport = new HttpClientTransport(new()
{
    Endpoint = new Uri("http://127.0.0.1:5000/mcp")
});

await using var client = await McpClient.CreateAsync(transport,
    new McpClientOptions { ProtocolVersion = "2026-07-28" });

// Handle progress notifications as they arrive
var progress = new Progress<ProgressNotificationValue>(p =>
    Console.WriteLine($"NOTIFICATION: {p.Progress}/{p.Total} {p.Message}"));

var result = await client.CallToolAsync(
    "process_files",
    new Dictionary<string, object?> { ["message"] = "hello" },
    progress);

Console.WriteLine(result.Content.OfType<TextContentBlock>().First().Text);
```

Ebben a .NET-példában az ügyfél egy `IProgress<ProgressNotificationValue>`
kezelőt ad át a `CallToolAsync`metódusnak. Az SDK előrehaladási tokent csatol a kéréshez,
és az egyező `notifications/progress` üzeneteket ehhez a kezelőhöz irányítja.
A visszahívások ütemezése befolyásolhatja, mikor jelenik meg a kimenet. Más értesítési
típusokhoz kezelőt regisztrálhatsz a `client.RegisterNotificationHandler(...)`.

Streamable HTTP esetén hagyd bekapcsolva a válasz adatfolyam-továbbítását, és adj meg egy előrehaladási
visszahívást a kérésben. A stdio is támogatja az értesítéseket.

## Előrehaladási értesítések és felhasználási esetek

Ez a szakasz bemutatja az MCP-beli előrehaladási értesítések fogalmát, jelentőségét és Streamable HTTP használatával történő implementálását. Egy gyakorlati feladat is segít elmélyíteni a tudásodat.

Az előrehaladási értesítések valós idejű üzenetek, amelyeket a kiszolgáló hosszan futó műveletek közben küld az ügyfélnek. Ahelyett, hogy megvárná a teljes folyamat végét, a kiszolgáló folyamatosan tájékoztatja az ügyfelet az aktuális állapotról. Ez átláthatóbbá és felhasználóbarátabbá teszi a rendszert, és megkönnyíti a hibakeresést.

**Példa:**

```text

"Processing document 1/10"
"Processing document 2/10"
...
"Processing complete!"

```

### Előrehaladási értesítések implementálása

Így implementálhatsz előrehaladási értesítéseket az MCP-ben:

- **A kiszolgálón:** Használd a `ctx.report_progress(progress, total, message)` megoldást, miközben
  az egyes elemek feldolgozása zajlik, még a végeredmény visszaadása előtt.
- **Az ügyfélen:** Implementálj egy üzenetkezelőt, amely figyeli és megjeleníti a beérkező értesítéseket. Ez a kezelő megkülönbözteti az értesítéseket a végeredménytől.

A [gyakorlati feladat](#exercise-consume-request-scoped-progress) teljes
Python-ügyfelet tartalmaz, és hivatkozik a kiszolgálójára.

## Biztonsági megfontolások

A biztonságnak elsődleges szempontnak kell lennie bármilyen kiszolgáló implementálásakor, különösen az MCP Streamable HTTP-jéhez hasonló, HTTP-alapú átviteli módok használatakor.

HTTP-alapú átviteli módokat használó MCP-kiszolgálók implementálásakor kiemelten fontos a biztonság, ezért gondosan figyelembe kell venni a különböző támadási felületeket és védelmi mechanizmusokat.

### Áttekintés

A biztonság kulcsfontosságú, ha MCP-kiszolgálókat teszünk elérhetővé HTTP-n keresztül. A Streamable HTTP új támadási felületeket nyit meg, és gondos konfigurációt igényel.

Íme néhány fontos biztonsági szempont:

- **A Host és az Origin ellenőrzése**: Ellenőrizd a HTTP Host fejlécét és az esetleges `Origin`
  fejlécet az átviteli mód előírásainak megfelelően, hogy védekezz a DNS-újrakötés ellen.
  Az Origin ellenőrzése nem hitelesítés; a nem böngészőalapú ügyfelek elhagyhatják ezt a fejlécet.
- **Loopback címhez kötés**: Helyi fejlesztéshez loopback címre kösd a szolgáltatást,
  például erre: `127.0.0.1` nyilvános hálózati interfész helyett.
- **Hitelesítés**: Valósíts meg hitelesítést (például API-kulcsokkal vagy OAuth használatával) éles telepítések esetén.
- **CORS**: Konfiguráld a Cross-Origin Resource Sharinget (CORS) hozzáférést korlátozó szabályzatait.
- **HTTPS**: Éles környezetben HTTPS használatával titkosítsd a forgalmat.

### Bevált módszerek

Emellett íme néhány bevált módszer, amelyeket érdemes követni az MCP-adatfolyam-kiszolgáló biztonságának megvalósításakor:

- Soha ne bízz meg a bejövő kérésekben ellenőrzés nélkül.
- Figyeld a hozzáféréseket és a hibákat, de ne naplózz hitelesítő adatokat vagy bizalmas bemeneteket.
- A biztonsági rések javítása érdekében rendszeresen frissítsd a függőségeket.

### Kihívások

Az MCP-adatfolyam-kiszolgálók biztonságának megvalósításakor néhány kihívással kell szembenézned:

- A biztonság és a könnyű fejlesztés közötti egyensúly megteremtése
- A különböző ügyfélkörnyezetekkel való kompatibilitás biztosítása

## Átállás az SSE-ről a Streamable HTTP-re

A régi HTTP+SSE átvitelt használó alkalmazások esetén térj át a Streamable
HTTP-ra. A kiszolgáló által küldött események (SSE) továbbra is válaszformátumként használhatók a Streamable HTTP-n belül.

### Miért érdemes frissíteni?

Használj modern Streamable HTTP-t a távoli MCP-kiszolgálókhoz. Az SSE továbbra is kódolhat
folyamatban lévő műveleteket egy POST-válaszban; ez nem indok arra, hogy megtartsd az elavult
önálló HTTP+SSE átvitelt vagy protokollmunkamenetet.

### Átállási lépések

Így állhatsz át a HTTP+SSE-ről a Streamable HTTP-re:

- **Frissítsd a kiszolgálót** a megoldásban szereplő, állapot nélküli HTTP-alkalmazásra.
- **Rögzítsd az ügyfelet** a `2026-07-28` értékre, és kérdezd le kifejezetten a tényleges képességeket.
- **Csatolj folyamatjelző visszahívást** minden hosszú ideig futó eszközhíváshoz.
- **Teszteld a vezetékprotokoll-szerződést**: a kérés metaadatait, az útválasztási fejléceket, a teljes eredményeket,
  a nem támogatott verziókra vonatkozó hibákat, valamint a Host/és az Origin ellenőrzését.

### A kompatibilitás fenntartása

Ezek a minták elutasítják a régi egyeztetést, ahelyett hogy észrevétlenül visszaváltanának rá.
Állítsd át együtt az ügyfeleket és a kiszolgálókat. Ha külön éles kompatibilitási
végpontra van szükség, különítsd el, és dokumentáld a kivezetését; ez nem része
a jelenlegi specifikációt követő mintáknak.

### Kihívások

Az átállás során ügyelj a következő kihívások kezelésére:

- Gondoskodás az összes ügyfél frissítéséről
- Az értesítések kézbesítésében mutatkozó különbségek kezelése

### Feladat: Készíts saját streamelő MCP-alkalmazást

**Forgatókönyv:**
Készíts egy MCP-kiszolgálót és -ügyfelet, ahol a kiszolgáló egy elemlistát dolgoz fel (például fájlokat vagy dokumentumokat) és minden feldolgozott elemről értesítést küld. Az ügyfélnek meg kell jelenítenie az értesítéseket, amint megérkeznek.

**Lépések:**

1. Valósíts meg egy kiszolgálóoldali eszközt, amely feldolgoz egy listát, és minden elemről értesítést küld.
2. Valósíts meg egy ügyfelet, amely hívásonkénti folyamatjelző visszahívással jeleníti meg a frissítéseket.
3. Teszteld a megvalósítást a kiszolgáló és az ügyfél futtatásával, és figyeld meg az értesítéseket.

[Megoldás](./solution/README.md)

## Összefoglalás

A Streamable HTTP önálló kéréseket küld, és egy kérés futása közben folyamatjelző
értesítéseket adhat vissza. A helyi visszacsatolásos példákhoz
további biztonsági intézkedések szükségesek a távoli üzembe helyezés előtt.

## Ellenőrizd a tudásodat

Hová érkeznek a kéréshez kötött folyamatjelző értesítések? A választ tartalmazó válaszfolyamba,
az értesítéseket kiváltó kérés végső válasza előtt.

## További olvasnivalók és következő lépések

Ha tovább szeretnéd fejleszteni az MCP streamelésével kapcsolatos ismereteidet, ez a szakasz további forrásokat és javasolt következő lépéseket kínál fejlettebb alkalmazások készítéséhez.

### További olvasnivalók

- [Microsoft: HTTP-válaszfolyamok olvasása .NET-ben](https://learn.microsoft.com/dotnet/fundamentals/networking/http/httpclient#handle-an-http-response)
- [Microsoft: Kiszolgáló által küldött események (SSE)](https://learn.microsoft.com/azure/application-gateway/for-containers/server-sent-events?tabs=server-sent-events-gateway-api&WT.mc_id=%3Fwt.mc_id%3DMVP_452430)
- [Microsoft: CORS az ASP.NET Core-ban](https://learn.microsoft.com/aspnet/core/security/cors?view=aspnetcore-8.0&WT.mc_id=%3Fwt.mc_id%3DMVP_452430)
- [Python requests: Streamelő kérések](https://requests.readthedocs.io/en/latest/user/advanced/#streaming-requests)

### Mi következik?

- Próbálj fejlettebb MCP-eszközöket készíteni, amelyek valós idejű elemzéshez, csevegéshez vagy közös szerkesztéshez használnak streamelést.
- Fedezd fel az MCP-streamelés integrálását frontend keretrendszerekkel (például Reacttel és Vue-val) az élő felületi frissítésekhez.
- Következő: [Hibakeresés az MCP Inspectorral](../13-mcp-inspector/README.md).
- Választható: [Használd a Microsoft Foundry Toolkit eszközt](../07-aitk/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->