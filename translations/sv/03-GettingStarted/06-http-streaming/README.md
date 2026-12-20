# Streamable HTTP med Model Context Protocol (MCP)

Den här lektionen utgår från [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nivå:** Nybörjare. **Beräknad tid:** 45–90 minuter, exklusive installation.
**Förkunskaper:** [stdio-transporten](../05-stdio-server/README.md) och
grundläggande kunskaper om HTTP.

**Lärstig:** [Föregående: stdio-transporten](../05-stdio-server/README.md) |
[Nästa: MCP Inspector](../13-mcp-inspector/README.md).

Den här lektionen introducerar strömning med Streamable HTTP. De lokala exemplen använder
HTTP på loopback; en fjärrdistribution behöver HTTPS och lämplig auktorisering
samt nätverkskontroller. Du får utforska transporter, förloppsaviseringar och
migrering från den äldre HTTP+SSE-transporten.

## Det här får du lära dig

- Välja mellan stdio och Streamable HTTP för en driftsättning.
- Förklara förloppsaviseringar som är begränsade till en begäran.
- Köra ett lokalt HTTP-exempel och identifiera vilka kontroller som behövs för fjärrdriftsättning.

> [!NOTE]
> De inkluderade lösningarna bygger på **MCP-specifikationen `2026-07-28`**.
> Aktuella Streamable HTTP-begäranden är fristående
> POST-begäranden med `MCP-Protocol-Version` och `Mcp-Method` headers, samt
> `Mcp-Name` där det krävs. Se
> [Vad är nytt i MCP: specifikationen från 2026-07-28](../../01-CoreConcepts/mcp-2026-07-28.md)
> innan du använder de här exemplen i en ny implementering.

## Transportmekanismer och strömning i MCP

I det här avsnittet utforskas de olika transportmekanismer som finns i MCP och deras roll när det gäller att möjliggöra strömningsfunktioner för realtidskommunikation mellan klienter och servrar.

### Vad är en transportmekanism?

En transportmekanism definierar hur data utbyts mellan klienten och servern. MCP stöder flera transporttyper för olika miljöer och behov:

- **stdio**: Standardinmatning/och standardutmatning, lämpligt för lokala verktyg och CLI-baserade verktyg. Enkelt, men inte lämpligt för webb eller moln.
- **HTTP+SSE**: Den äldre fjärrtransporten, föråldrad i MCP `2025-03-26`
    och ersatt av Streamable HTTP. Använd den inte i nya implementeringar.
- **Streamable HTTP**: Modern HTTP-baserad strömningstransport med stöd för aviseringar och bättre skalbarhet. Rekommenderas för de flesta produktions- och molnscenarier.

### Jämförelsetabell

Ta en titt på jämförelsetabellen nedan för att förstå skillnaderna mellan transportmekanismerna:

| Transport | Status | Aviseringar | Typisk användning |
|---|---|---|---|
| stdio | Aktuell | Ja | Lokala underprocesser |
| HTTP+SSE | Föråldrad | Ja | Äldre fjärrimplementeringar |
| Streamable HTTP | Aktuell | Ja | Fjärr- och molnservrar |

> **Tips:** Valet av transport påverkar prestanda, skalbarhet och användarupplevelse. **Streamable HTTP** rekommenderas för moderna, skalbara och molnklara program.

Standardtransporterna är stdio och Streamable HTTP. HTTP+SSE förekommer endast i
äldre exempel.

## Strömning: begrepp och motiv

Det är viktigt att förstå de grundläggande begreppen och motiven bakom strömning för att kunna implementera effektiva system för realtidskommunikation.

**Strömning** är en teknik inom nätverksprogrammering som gör det möjligt att skicka och ta emot data i små, hanterbara delar eller som en sekvens av händelser, i stället för att vänta tills ett helt svar är klart. Detta är särskilt användbart för:

- Stora filer eller datamängder.
- Realtidsuppdateringar (t.ex. chatt och förloppsindikatorer).
- Långvariga beräkningar där du vill hålla användaren informerad.

Här är det viktigaste att känna till om strömning på en övergripande nivå:

- Data levereras successivt, inte på en gång.
- Klienten kan bearbeta data allt eftersom den kommer.
- Minskar den upplevda fördröjningen och förbättrar användarupplevelsen.

### Varför använda strömning?

Det finns följande skäl att använda strömning:

- Användarna får återkoppling direkt, inte bara i slutet
- Möjliggör realtidsprogram och responsiva användargränssnitt
- Effektivare användning av nätverks- och beräkningsresurser

### Exempel: aktuell MCP- och generell HTTP-strömning

Python-exemplet använder aktuell MCP. Den korta jämförelsen med Java WebFlux
nedan är generell HTTP, **inte en MCP-implementering**: Dess GET-slutpunkt
implementerar inte identifiering, verktyg eller metadata för begäranden. För fullständiga
aktuella Java MCP-implementeringar, använd [guiden för servrar och klienter](solution/java/README.md),
som rapporterar förlopp under ett `calculate` verktygsanrop.

#### Python

**Server (Python, med den officiella MCP HTTP-appen):**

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

**Klient (Python, med den officiella MCP-klienten):**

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

Servern skickar tre förloppsaviseringar innan den returnerar ett fullständigt
verktygsresultat. SDK:n hanterar POST-svarsströmmen och kopplar förloppet
till återanropsfunktionen för anropet. Ingen `requests` eller FastAPI-beroende behövs.

#### Java

**Server (Java, med Spring Boot och Server-Sent Events):**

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

**Klient (Java, med Spring WebFlux WebClient):**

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

**Anmärkningar om Java-implementeringen:**

- Använder Spring Boots reaktiva stack med `Flux` för strömning
- `ServerSentEvent` tillhandahåller strukturerad händelseströmning med händelsetyper
- `WebClient` med `bodyToFlux()` möjliggör reaktiv strömförbrukning
- `delayElements()` simulerar bearbetningstid mellan händelser
- Händelser kan ha typer (`info`, `result`) för smidigare hantering på klientsidan

### Jämförelse: klassisk strömning kontra MCP-strömning

Skillnaderna mellan hur strömning fungerar på ett ”klassiskt” sätt och hur den fungerar i MCP kan beskrivas så här:

| Funktion                | Klassisk HTTP-strömning         | MCP-strömning (Aviseringar)      |
|------------------------|-------------------------------|-------------------------------------|
| Huvudsvar          | Uppdelat i delar                       | En enda, i slutet                      |
| Förloppsuppdateringar       | Skickas som datadelar           | Skickas som aviseringar               |
| Klientkrav    | Måste bearbeta strömmen           | Förloppsåteranrop i SDK:n per begäran      |
| Användningsfall               | Stora filer, AI-tokenströmmar | Förlopp knutet till en begäran             |

### Rekommendationer

Välj en generell HTTP-slutpunkt, till exempel Java- `/calculate`
jämförelsen, eller MCP utifrån klientkontraktet. En generell slutpunkt kan passa
enkla dataströmmar; MCP-förloppsaviseringar hjälper till att rapportera status för
långvariga verktygsanrop och hålla det slutliga resultatet separat.

## Strömning i MCP

I MCP förblir det slutliga verktygssvaret ett fullständigt JSON-RPC-resultat.
Medan en begäran körs kan dess svarsström innehålla
`notifications/progress` meddelanden som kopplas till begärans förloppstoken.

### Så fungerar det

Huvudresultatet skickas fortfarande som ett enda svar. Aviseringar kan däremot skickas som separata meddelanden under bearbetningen och därmed uppdatera klienten i realtid. Klienten måste kunna hantera och visa dessa aviseringar.

### Övning: ta emot förlopp knutet till en begäran

Starta den [lokala Python-servern](./solution/python/README.md). Den här klienten
använder det inkluderade `process_files` verktyget i stället för att anta att en extern
värdtjänst stöder den aktuella specifikationen. Inga data lämnar loopback.

Installera SDK:n med CPython 3.13.17 och en aktiverad virtuell miljö:

```sh
python -m pip install "mcp==2.3.0"
```

Spara detta som `progress_client.py` och kör `python progress_client.py`:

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

Förvänta dig tre ökande förloppsuppdateringar, följda av det fullständiga filresultatet.
Skriptet kontrollerar `is_error` eftersom ett verktyg kan misslyckas även om HTTP fungerar.
Förloppet hör till detta POST-svar; ingen beständig protokollsession,
fristående GET-ström eller sessionsidentifierare behövs.

## Vad är en avisering?

Vi nämnde ”avisering”. Vad betyder det i MCP-sammanhang?

En avisering är ett JSON-RPC-meddelande som inte har något `id` och inte
får något svar. MCP använder aviseringar för förlopp, avbrytning och
andra envägshändelser.

MCP `2026-07-28` har ingen initieringshandskakning eller
`notifications/initialized`. SDK:n skickar metadata för begäranden separat
vid varje åtgärd.

En avisering ser ut så här som ett JSON-meddelande:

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

Klienten tillhandahåller förloppstoken i metadata för den begäran som inleder förloppet.
Använd SDK:ns återanrop för förlopp i stället för att skapa token manuellt.
Förlopp är inte en kanal utanför bandet: det hör till den aktiva begäran.
Använd stderr med stdio för diagnostik, eller strukturerad observerbarhet som
OpenTelemetry, inte den föråldrade protokollfunktionen Logging.

## Implementera aviseringar i MCP

För att implementera aviseringar i MCP måste du konfigurera både server- och klientsidan för att hantera uppdateringar i realtid. Då kan programmet ge användarna omedelbar återkoppling under långvariga åtgärder.

### Serversidan: skicka aviseringar

Vi börjar på serversidan. I MCP definierar du verktyg som kan skicka aviseringar medan begäranden bearbetas. Servern använder kontextobjektet (vanligtvis `ctx`) för att skicka meddelanden till klienten.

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

Det här `process_files` verktyget rapporterar förlopp medan filer bearbetas.
`ctx.report_progress(...)` skickar `notifications/progress`; det använder inte
det föråldrade återanropet för loggning.

Låt HTTP-svarsströmningen vara aktiverad för förlopp och ange en
`progress_callback` när du anropar verktyget. Den inkluderade servern körs så här:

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

I det här .NET-exemplet är `ProcessFiles` verktyget markerat med attributet `[McpServerTool]` och skickar tre förloppsaviseringar till klienten medan den bearbetar varje fil. SDK:n injicerar parametern `IProgress<ProgressNotificationValue>` automatiskt (den visas inte i verktygets inmatningsschema), och varje `progress.Report(...)` anrop skickar ett `notifications/progress` meddelande till klienten.

Om du vill aktivera aviseringar i din .NET MCP-server ska du se till att du använder transporten Streamable HTTP från `ModelContextProtocol.AspNetCore` paketet:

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

### Klientsidan: ta emot aviseringar

Klienten måste implementera en meddelandehanterare som bearbetar och visar aviseringar allt eftersom de kommer.

#### Python

I [övningsklienten](#exercise-consume-request-scoped-progress),
`show_progress` hanterar förloppet för anropet. Explicit trådupptäckt installerar
serverns funktioner före `call_tool`; SDK:n kopplar uppdateringarna till
den begäran som inledde förloppet.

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

I det här .NET-exemplet skickar klienten en `IProgress<ProgressNotificationValue>`
hanterare till `CallToolAsync`. SDK:n bifogar en förloppstoken till begäran
och dirigerar matchande `notifications/progress` meddelanden till den hanteraren.
Schemaläggningen av återanrop kan påverka när utdata visas. För andra typer av
aviseringar kan du registrera en hanterare med `client.RegisterNotificationHandler(...)`.

För Streamable HTTP ska du låta svarsströmningen vara aktiverad och ange ett
återanrop för förlopp i begäran. Stdio stöder också aviseringar.

## Förloppsaviseringar och scenarier

I det här avsnittet förklaras begreppet förloppsaviseringar i MCP, varför de är viktiga och hur de implementeras med Streamable HTTP. Du får också en praktisk uppgift som hjälper dig att befästa dina kunskaper.

Förloppsaviseringar är meddelanden i realtid som skickas från servern till klienten under långvariga åtgärder. I stället för att vänta tills hela processen är klar håller servern klienten uppdaterad om aktuell status. Det ökar transparensen, förbättrar användarupplevelsen och gör felsökningen enklare.

**Exempel:**

```text

"Processing document 1/10"
"Processing document 2/10"
...
"Processing complete!"

```

### Så implementerar du förloppsaviseringar

Så här kan du implementera förloppsaviseringar i MCP:

- **På servern:** Använd `ctx.report_progress(progress, total, message)` när
  varje objekt bearbetas, innan det slutliga resultatet returneras.
- **På klienten:** Implementera en meddelandehanterare som lyssnar efter aviseringar och visar dem allt eftersom de kommer. Hanteraren skiljer mellan aviseringar och det slutliga resultatet.

Övningen [innehåller](#exercise-consume-request-scoped-progress) en fullständig
Python-klient och länkar till dess server.

## Säkerhetsöverväganden

Säkerhet bör prioriteras vid implementering av alla servrar, särskilt vid användning av HTTP-baserade transporter som Streamable HTTP i MCP.

När du implementerar MCP-servrar med HTTP-baserade transporter blir säkerheten en avgörande fråga som kräver noggrann uppmärksamhet på flera angreppsvägar och skyddsåtgärder.

### Översikt

Säkerhet är avgörande när MCP-servrar exponeras över HTTP. Streamable HTTP innebär nya angreppsytor och kräver noggrann konfiguration.

Här är några viktiga säkerhetsöverväganden:

- **Validering av värd och Origin**: Validera HTTP-värden och eventuella `Origin`
  headers enligt transportens krav för att bidra till att skydda mot DNS-rebindning.
  Origin-kontroller är inte autentisering; klienter som inte är webbläsare kan utelämna headern.
- **Bindning till loopback**: Bind till en loopback-adress vid lokal utveckling,
  till exempel `127.0.0.1` i stället för ett publikt gränssnitt.
- **Autentisering**: Implementera autentisering (t.ex. API-nycklar eller OAuth) för produktionsdriftsättningar.
- **CORS**: Konfigurera Cross-Origin Resource Sharing (CORS) policyer för att begränsa åtkomsten.
- **HTTPS**: Använd HTTPS i produktion för att kryptera trafiken.

### Bästa praxis

Här är även några rekommenderade metoder för att skydda MCP-strömningsservern:

- Lita aldrig på inkommande begäranden utan validering.
- Övervaka åtkomst och fel utan att logga autentiseringsuppgifter eller känsliga indata.
- Uppdatera beroenden regelbundet för att åtgärda säkerhetsbrister.

### Utmaningar

Du kommer att stöta på vissa utmaningar när du implementerar säkerhet i MCP-strömningsservrar:

- Att balansera säkerhet med enkel utveckling
- Att säkerställa kompatibilitet med olika klientmiljöer

## Uppgradering från SSE till Streamable HTTP

För program som använder den äldre HTTP+SSE-transporten, migrera till Streamable
HTTP. Server-Sent Events (SSE) förblir ett svarsformat inom Streamable HTTP.

### Varför uppgradera?

Använd modern Streamable HTTP för fjärranslutna MCP-servrar. SSE kan fortfarande förmedla
förlopp i ett POST-svar; det är ingen anledning att behålla den föråldrade
fristående HTTP+SSE-transporten eller en protokollsession.

### Migreringssteg

Så här migrerar du från HTTP+SSE till Streamable HTTP:

- **Uppdatera servern** till den tillståndslösa HTTP-appen som visas i den incheckade lösningen.
- **Lås klienten** till `2026-07-28` och identifiera uttryckligen de faktiska funktionerna.
- **Ange en förloppsåteranropning** för varje långvarigt verktygsanrop.
- **Testa protokollkontraktet**: begärandemetadata, routningsrubriker, fullständiga resultat,
  fel för versioner som inte stöds samt Host/Origin-kontroller.

### Bibehålla kompatibilitet

Dessa exempel avvisar äldre förhandling i stället för att tyst nedgradera.
Migrera klienter och servrar samtidigt. Om en separat kompatibilitets-
slutpunkt krävs i produktion ska den isoleras och dess avveckling dokumenteras; den ingår inte
i dessa exempel som följer den aktuella specifikationen.

### Utmaningar

Se till att du hanterar följande utmaningar under migreringen:

- Se till att alla klienter uppdateras
- Hantera skillnader i leverans av aviseringar

### Uppgift: Bygg din egen MCP-app för strömning

**Scenario:**
Bygg en MCP-server och klient där servern bearbetar en lista med objekt (t.ex. filer eller dokument) och skickar en avisering för varje bearbetat objekt. Klienten ska visa varje avisering när den kommer.

**Steg:**

1. Implementera ett serververktyg som bearbetar en lista och skickar aviseringar för varje objekt.
2. Implementera en klient med en förloppsåteranropning per anrop för att visa uppdateringar.
3. Testa implementeringen genom att köra både servern och klienten och observera aviseringarna.

[Lösning](./solution/README.md)

## Sammanfattning

Streamable HTTP skickar fristående begäranden och kan returnera förloppsaviseringar
medan en begäran körs. Lokala loopback-exempel behöver
ytterligare säkerhetskontroller innan de distribueras externt.

## Kontrollera dina kunskaper

Var kommer begärandeomfattade förloppsaviseringar? I svarströmmen
för begäran som utlöste dem, före det slutliga svaret.

## Vidare läsning och nästa steg

För att fortsätta din resa med MCP-strömning och utöka dina kunskaper innehåller det här avsnittet fler resurser och förslag på nästa steg för att bygga mer avancerade program.

### Vidare läsning

- [Microsoft: Läs HTTP-svarsströmmar i .NET](https://learn.microsoft.com/dotnet/fundamentals/networking/http/httpclient#handle-an-http-response)
- [Microsoft: Server-Sent Events (SSE)](https://learn.microsoft.com/azure/application-gateway/for-containers/server-sent-events?tabs=server-sent-events-gateway-api&WT.mc_id=%3Fwt.mc_id%3DMVP_452430)
- [Microsoft: CORS i ASP.NET Core](https://learn.microsoft.com/aspnet/core/security/cors?view=aspnetcore-8.0&WT.mc_id=%3Fwt.mc_id%3DMVP_452430)
- [Python requests: Strömmande begäranden](https://requests.readthedocs.io/en/latest/user/advanced/#streaming-requests)

### Vad händer härnäst?

- Prova att bygga mer avancerade MCP-verktyg som använder strömning för realtidsanalys, chatt eller samarbetsredigering.
- Utforska hur MCP-strömning kan integreras med frontendramverk (React, Vue osv.) för liveuppdateringar av gränssnittet.
- Nästa: [Felsökning med MCP Inspector](../13-mcp-inspector/README.md).
- Valfritt: [Använd Microsoft Foundry Toolkit](../07-aitk/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->