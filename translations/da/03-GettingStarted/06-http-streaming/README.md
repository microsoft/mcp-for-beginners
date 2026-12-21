# Streamable HTTP med Model Context Protocol (MCP)

Denne lektion er baseret på [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Niveau:** Begynder. **Anslået tid:** 45–90 minutter, eksklusive opsætning.
**Forudsætning:** [stdio-transporten](../05-stdio-server/README.md) og
grundlæggende kendskab til HTTP.

**Forløb:** [Forrige: stdio-transport](../05-stdio-server/README.md) |
[Næste: MCP Inspector](../13-mcp-inspector/README.md).

Denne lektion introducerer streaming med Streamable HTTP. De lokale eksempler bruger
HTTP på loopback; en ekstern implementering kræver HTTPS og passende autorisation
og netværkskontroller. Du udforsker transportmekanismer, statusnotifikationer og
migrering fra den ældre HTTP+SSE-transport.

## Det lærer du

- Vælge mellem stdio og Streamable HTTP til en implementering.
- Forklare anmodningsafgrænsede statusnotifikationer.
- Køre et lokalt HTTP-eksempel og identificere de nødvendige kontroller til ekstern implementering.

> [!NOTE]
> De medfølgende løsninger er baseret på **MCP-specifikationen `2026-07-28`**.
> Aktuelle Streamable HTTP-anmodninger er selvstændige
> POST-anmodninger med `MCP-Protocol-Version` og `Mcp-Method` headere samt
> `Mcp-Name` hvor det er påkrævet. Se
> [Hvad er ændret i MCP: Specifikationen 2026-07-28](../../01-CoreConcepts/mcp-2026-07-28.md)
> før du bruger disse eksempler i en ny implementering.

## Transportmekanismer og streaming i MCP

I dette afsnit udforskes de forskellige transportmekanismer, der er tilgængelige i MCP, og deres rolle i at muliggøre streamingfunktioner til realtidskommunikation mellem klienter og servere.

### Hvad er en transportmekanisme?

En transportmekanisme definerer, hvordan data udveksles mellem klienten og serveren. MCP understøtter flere transporttyper, der passer til forskellige miljøer og behov:

- **stdio**: Standard input/output, velegnet til lokale værktøjer og kommandolinjeværktøjer. Enkel, men ikke velegnet til web eller cloud.
- **HTTP+SSE**: Den ældre eksterne transport, der er udfaset i MCP `2025-03-26`
    og erstattet af Streamable HTTP. Brug den ikke i nye implementeringer.
- **Streamable HTTP**: Moderne HTTP-baseret streamingtransport, der understøtter notifikationer og bedre skalerbarhed. Anbefales til de fleste produktions- og cloudscenarier.

### Sammenligningstabel

Se sammenligningstabellen nedenfor for at forstå forskellene mellem disse transportmekanismer:

| Transport | Status | Notifikationer | Typisk anvendelse |
|---|---|---|---|
| stdio | Aktuel | Ja | Lokale underprocesser |
| HTTP+SSE | Udfaset | Ja | Ældre eksterne implementeringer |
| Streamable HTTP | Aktuel | Ja | Eksterne servere og cloudservere |

> **Tip:** Valget af transport påvirker ydeevne, skalerbarhed og brugeroplevelse. **Streamable HTTP** anbefales til moderne, skalerbare og cloudklare applikationer.

Standardtransportmekanismerne er stdio og Streamable HTTP. HTTP+SSE forekommer kun i
ældre eksempler.

## Streaming: Begreber og motivation

Det er afgørende at forstå de grundlæggende begreber og motivationen bag streaming for at implementere effektive systemer til realtidskommunikation.

**Streaming** er en teknik inden for netværksprogrammering, der gør det muligt at sende og modtage data i små, håndterbare bidder eller som en sekvens af hændelser i stedet for at vente på, at hele svaret er klar. Det er især nyttigt til:

- Store filer eller datasæt.
- Opdateringer i realtid (f.eks. chat og statusbjælker).
- Langvarige beregninger, hvor du vil holde brugeren informeret.

Her er det vigtigste, du skal vide om streaming på et overordnet niveau:

- Data leveres gradvist, ikke på én gang.
- Klienten kan behandle data, efterhånden som de ankommer.
- Reducerer den oplevede forsinkelse og forbedrer brugeroplevelsen.

### Hvorfor bruge streaming?

Her er grundene til at bruge streaming:

- Brugerne får feedback med det samme, ikke først til sidst
- Muliggør realtidsapplikationer og brugergrænseflader, der reagerer hurtigt
- Mere effektiv udnyttelse af netværks- og computerressourcer

### Eksempel: aktuel MCP- og generisk HTTP-streaming

Python-eksemplet bruger aktuel MCP. Den korte sammenligning med Java WebFlux
nedenfor er generisk HTTP, **ikke en MCP-implementering**: dets GET-endpoint
implementerer ikke registrering, værktøjer eller anmodningsmetadata. Brug de komplette, aktuelle
Java MCP-implementeringer i [server- og klientvejledningen](solution/java/README.md),
som rapporterer status under et `calculate` værktøjskald.

#### Python

**Server (Python med den officielle MCP-HTTP-app):**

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

**Klient (Python med den officielle MCP-klient):**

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

Serveren rapporterer tre statusnotifikationer, før den returnerer ét komplet
værktøjsresultat. SDK'et håndterer POST-svarstrømmen og knytter statusopdateringer
til kaldets callback. Der kræves ingen afhængighed af `requests` eller FastAPI.

#### Java

**Server (Java med Spring Boot og Server-Sent Events):**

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

**Klient (Java med Spring WebFlux WebClient):**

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

**Bemærkninger om Java-implementeringen:**

- Bruger Spring Boots reaktive stak med `Flux` til streaming
- `ServerSentEvent` giver struktureret hændelsesstreaming med hændelsestyper
- `WebClient` med `bodyToFlux()` muliggør reaktiv streamingforbrug
- `delayElements()` simulerer behandlingstid mellem hændelser
- Hændelser kan have typer (`info`, `result`) for at gøre dem nemmere for klienten at håndtere

### Sammenligning: klassisk streaming kontra MCP-streaming

Forskellene mellem den klassiske måde at streame på og streaming i MCP kan illustreres sådan:

| Funktion                | Klassisk HTTP-streaming         | MCP-streaming (Notifikationer)      |
|------------------------|-------------------------------|-------------------------------------|
| Hovedsvar          | Opdelt i bidder                       | Enkelt, til sidst                      |
| Statusopdateringer       | Sendes som databidder           | Sendes som notifikationer               |
| Krav til klienten    | Skal behandle strømmen           | Statuscallback i SDK'et pr. kald      |
| Anvendelse               | Store filer, AI-tokenstrømme | Anmodningsafgrænset status             |

### Anbefalinger

Vælg mellem et generisk HTTP-endpoint, såsom Java- `/calculate`
sammenligningen, og MCP ud fra klientkontrakten. Et generisk endpoint kan passe til
enkle datastrømme; MCP-statusnotifikationer hjælper med at rapportere status for
langvarige værktøjskald, mens det endelige resultat holdes adskilt.

## Streaming i MCP

I MCP forbliver det endelige værktøjssvar et komplet JSON-RPC-resultat.
Mens en anmodning behandles, kan dens svarstrøm indeholde
`notifications/progress` meddelelser, der er knyttet til anmodningens status-token.

### Sådan fungerer det

Hovedresultatet sendes stadig som ét enkelt svar. Notifikationer kan dog sendes som separate meddelelser under behandlingen og dermed opdatere klienten i realtid. Klienten skal kunne håndtere og vise disse notifikationer.

### Øvelse: håndtering af anmodningsafgrænset status

Start den [lokale Python-server](./solution/python/README.md). Denne klient
bruger det medfølgende `process_files` værktøj i stedet for at antage, at en ekstern
hostet tjeneste understøtter den aktuelle specifikation. Ingen data forlader loopback.

Med CPython 3.13.17 og et aktiveret virtuelt miljø skal du installere SDK'et:

```sh
python -m pip install "mcp==2.3.0"
```

Gem dette som `progress_client.py` og kør `python progress_client.py`:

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

Forvent tre stigende statusopdateringer efterfulgt af det komplette filresultat.
Skriptet kontrollerer `is_error` fordi et værktøj kan fejle, selv når HTTP lykkes.
Status hører til dette POST-svar; der kræves ingen vedvarende protokolsession,
selvstændig GET-strøm eller sessionsidentifikator.

## Hvad er en notifikation?

Vi sagde »notifikation« – hvad betyder det i forbindelse med MCP?

En notifikation er en JSON-RPC-meddelelse, der ikke har et `id` og ikke
modtager et svar. MCP bruger notifikationer til status, annullering og
andre envejs-hændelser.

MCP `2026-07-28` har intet initialiseringshåndtryk eller
`notifications/initialized`. SDK'et sender anmodningsmetadata uafhængigt
for hver handling.

En notifikation ser sådan ud som en JSON-meddelelse:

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

Klienten angiver statustokenet i metadataene for den anmodning, der starter handlingen.
Brug statuscallbacks i SDK'et i stedet for at konstruere tokens manuelt.
Status er ikke en separat kanal uden for båndet: Den hører til den aktive anmodning.
Til diagnosticering skal du bruge stderr med stdio eller struktureret observerbarhed såsom
OpenTelemetry, ikke den udfasede protokolfunktion Logging.

## Implementering af notifikationer i MCP

For at implementere notifikationer i MCP skal du konfigurere både server- og klientsiden til at håndtere opdateringer i realtid. Det gør det muligt for applikationen at give brugerne øjeblikkelig feedback under langvarige handlinger.

### Serverside: afsendelse af notifikationer

Lad os begynde med serversiden. I MCP definerer du værktøjer, der kan sende notifikationer under behandlingen af anmodninger. Serveren bruger kontekstobjektet (normalt `ctx`) til at sende meddelelser til klienten.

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

Værktøjet `process_files` rapporterer status, mens det behandler filer.
`ctx.report_progress(...)` sender `notifications/progress`; det bruger ikke
det udfasede logging-callback.

Lad streaming af HTTP-svar være aktiveret for status, og angiv en
`progress_callback` når du kalder værktøjet. Den medfølgende server køres sådan her:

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

I dette .NET-eksempel er værktøjet `ProcessFiles` markeret med attributten `[McpServerTool]` og sender tre statusnotifikationer til klienten, mens den behandler hver fil. SDK'et indsætter automatisk parameteren `IProgress<ProgressNotificationValue>` automatisk (den vises ikke i værktøjets inputskema), og hvert `progress.Report(...)` kald sender en `notifications/progress` meddelelse til klienten.

Hvis du vil aktivere notifikationer i din .NET MCP-server, skal du sikre dig, at du bruger Streamable HTTP-transporten fra pakken `ModelContextProtocol.AspNetCore` :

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

### Klientside: modtagelse af notifikationer

Klienten skal implementere en meddelelseshåndtering, der behandler og viser notifikationer, efterhånden som de ankommer.

#### Python

I [øvelsesklienten](#exercise-consume-request-scoped-progress),
`show_progress` håndteres status for kaldet. Eksplicit registrering via protokollen installerer
serverens funktioner før `call_tool`; SDK'et knytter opdateringerne til
den anmodning, der startede handlingen.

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

I dette .NET-eksempel videregiver klienten en `IProgress<ProgressNotificationValue>`
håndtering til `CallToolAsync`. SDK'et føjer et statustoken til anmodningen
og videresender matchende `notifications/progress` meddelelser til denne håndtering.
Planlægning af callbacks kan påvirke, hvornår output vises. For andre typer
notifikationer kan du registrere en håndtering med `client.RegisterNotificationHandler(...)`.

Med Streamable HTTP skal streaming af svar være aktiveret, og der skal angives en status-
callback for anmodningen. stdio understøtter også notifikationer.

## Statusnotifikationer og scenarier

Dette afsnit forklarer begrebet statusnotifikationer i MCP, hvorfor de er vigtige, og hvordan de implementeres med Streamable HTTP. Du finder også en praktisk opgave, der styrker din forståelse.

Statusnotifikationer er meddelelser i realtid, som serveren sender til klienten under langvarige handlinger. I stedet for at vente på, at hele processen afsluttes, holder serveren klienten opdateret om den aktuelle status. Det øger gennemsigtigheden og forbedrer brugeroplevelsen samt gør fejlfinding nemmere.

**Eksempel:**

```text

"Processing document 1/10"
"Processing document 2/10"
...
"Processing complete!"

```

### Sådan implementerer du statusnotifikationer

Sådan kan du implementere statusnotifikationer i MCP:

- **På serveren:** Brug `ctx.report_progress(progress, total, message)` mens
  hvert element behandles, før det endelige resultat returneres.
- **På klienten:** Implementer en meddelelseshåndtering, der lytter efter notifikationer og viser dem, efterhånden som de ankommer. Håndteringen skelner mellem notifikationer og det endelige resultat.

Øvelsen [indeholder](#exercise-consume-request-scoped-progress) en komplet
Python-klient og linker til dens server.

## Sikkerhedsovervejelser

Sikkerhed bør have højeste prioritet ved implementering af enhver server, især når der bruges HTTP-baserede transportmekanismer som Streamable HTTP i MCP.

Når MCP-servere implementeres med HTTP-baserede transportmekanismer, er sikkerhed afgørende og kræver omhyggelig opmærksomhed på flere angrebsvektorer og beskyttelsesmekanismer.

### Oversigt

Sikkerhed er afgørende, når MCP-servere eksponeres over HTTP. Streamable HTTP medfører nye angrebsflader og kræver omhyggelig konfiguration.

Her er nogle vigtige sikkerhedsovervejelser:

- **Validering af vært og Origin**: Valider HTTP-værten og enhver `Origin`
  header, som transporten kræver, for at hjælpe med at beskytte mod DNS-rebinding.
  Origin-kontroller er ikke autentificering; klienter uden browser kan udelade headeren.
- **Binding til loopback**: Ved lokal udvikling skal der bindes til en loopback-adresse
  såsom `127.0.0.1` i stedet for et offentligt tilgængeligt interface.
- **Autentificering**: Implementer autentificering (f.eks. API-nøgler eller OAuth) til produktionsimplementeringer.
- **CORS**: Konfigurer deling af ressourcer på tværs af oprindelser (CORS) politikker for at begrænse adgangen.
- **HTTPS**: Brug HTTPS i produktion til at kryptere trafikken.

### Bedste praksis

Her er desuden nogle anbefalede fremgangsmåder for sikkerhed i din MCP-streamingserver:

- Stol aldrig på indgående anmodninger uden validering.
- Overvåg adgang og fejl uden at logge legitimationsoplysninger eller følsomme input.
- Opdater jævnligt afhængigheder for at udbedre sikkerhedssårbarheder.

### Udfordringer

Du vil møde nogle udfordringer, når du implementerer sikkerhed i MCP-streamingservere:

- At afveje sikkerhed og nem udvikling
- At sikre kompatibilitet med forskellige klientmiljøer

## Opgradering fra SSE til Streamable HTTP

For applikationer, der bruger den ældre HTTP+SSE-transport, skal I migrere til Streamable
HTTP. Server-Sent Events (SSE) forbliver et svarformat inden for Streamable HTTP.

### Hvorfor opgradere?

Brug moderne Streamable HTTP til eksterne MCP-servere. SSE kan stadig formidle
fremskridt i et POST-svar; det er ikke en grund til at beholde den forældede
selvstændige HTTP+SSE-transport eller en protokolsession.

### Migreringstrin

Sådan migrerer I fra HTTP+SSE til Streamable HTTP:

- **Opdater serveren** til den tilstandsløse HTTP-app, der vises i den indtjekkede løsning.
- **Fastlås klienten** til `2026-07-28` og find eksplicit frem til dens faktiske funktioner.
- **Tilknyt en fremskridts-callback** til hvert værktøjskald, der tager lang tid.
- **Test wirekontrakten**: anmodningsmetadata, routingsheadere, fuldstændige resultater,
  fejl ved ikke-understøttede versioner samt Host-/og Origin-kontroller.

### Opretholdelse af kompatibilitet

Disse eksempler afviser ældre forhandling i stedet for lydløst at nedgradere.
Migrer klienter og servere samtidigt. Hvis der kræves et separat produktions-
kompatibilitetsendepunkt, skal det isoleres, og dets udfasning skal dokumenteres; det er ikke en del
af disse eksempler, der følger den aktuelle specifikation.

### Udfordringer

Sørg for at håndtere følgende udfordringer under migreringen:

- Sørg for, at alle klienter bliver opdateret
- Håndter forskelle i leveringen af notifikationer

### Opgave: Byg din egen MCP-app med streaming

**Scenarie:**
Byg en MCP-server og -klient, hvor serveren behandler en liste over elementer (f.eks. filer eller dokumenter) og sender en notifikation for hvert behandlet element. Klienten skal vise hver notifikation, efterhånden som den modtages.

**Trin:**

1. Implementer et serverværktøj, der behandler en liste og sender notifikationer for hvert element.
2. Implementer en klient med en fremskridts-callback pr. kald til at vise opdateringer.
3. Test din implementering ved at køre både serveren og klienten, og observer notifikationerne.

[Løsning](./solution/README.md)

## Opsummering

Streamable HTTP sender selvstændige anmodninger og kan returnere fremskridts-
notifikationer, mens en anmodning behandles. Lokale loopback-eksempler kræver
yderligere sikkerhedsforanstaltninger, før de udrulles eksternt.

## Tjek din forståelse

Hvor modtages anmodningsspecifikke fremskridtsnotifikationer? I svarstrømmen
for den anmodning, der udløste dem, før det endelige svar.

## Yderligere læsning og næste skridt

For at fortsætte din rejse med MCP-streaming og udvide din viden indeholder dette afsnit yderligere ressourcer og forslag til næste skridt i arbejdet med at bygge mere avancerede applikationer.

### Yderligere læsning

- [Microsoft: Læs HTTP-svarstreams i .NET](https://learn.microsoft.com/dotnet/fundamentals/networking/http/httpclient#handle-an-http-response)
- [Microsoft: Server-Sent Events (SSE)](https://learn.microsoft.com/azure/application-gateway/for-containers/server-sent-events?tabs=server-sent-events-gateway-api&WT.mc_id=%3Fwt.mc_id%3DMVP_452430)
- [Microsoft: CORS i ASP.NET Core](https://learn.microsoft.com/aspnet/core/security/cors?view=aspnetcore-8.0&WT.mc_id=%3Fwt.mc_id%3DMVP_452430)
- [Python requests: Streaming Requests](https://requests.readthedocs.io/en/latest/user/advanced/#streaming-requests)

### Hvad nu?

- Prøv at bygge mere avancerede MCP-værktøjer, der bruger streaming til analyse i realtid, chat eller samarbejdsredigering.
- Undersøg, hvordan MCP-streaming kan integreres med frontend-frameworks (React, Vue osv.) til liveopdateringer af brugergrænsefladen.
- Næste: [Fejlfinding med MCP Inspector](../13-mcp-inspector/README.md).
- Valgfrit: [Brug Microsoft Foundry Toolkit](../07-aitk/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->