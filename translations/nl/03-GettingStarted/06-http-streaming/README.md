# Streamable HTTP met Model Context Protocol (MCP)

Deze les is gebaseerd op [MCP-specificatie 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Niveau:** Beginner. **Geschatte duur:** 45–90 minuten, exclusief installatie.
**Vereiste voorkennis:** [Het stdio-transport](../05-stdio-server/README.md) en
basiskennis van HTTP.

**Leertraject:** [Vorige: stdio-transport](../05-stdio-server/README.md) |
[Volgende: MCP Inspector](../13-mcp-inspector/README.md).

In deze les maak je kennis met streaming via Streamable HTTP. De lokale voorbeelden gebruiken
HTTP op loopback; een implementatie op afstand vereist HTTPS en passende autorisatie
en netwerkbeveiligingsmaatregelen. Je verkent transports, voortgangsmeldingen en
de migratie vanaf het oudere HTTP+SSE-transport.

## Wat je leert

- Kiezen tussen stdio en Streamable HTTP voor een implementatie.
- Uitleggen hoe voortgangsmeldingen aan een verzoek zijn gekoppeld.
- Een lokaal HTTP-voorbeeld uitvoeren en vaststellen welke maatregelen nodig zijn voor een implementatie op afstand.

> [!NOTE]
> De opgenomen oplossingen zijn bedoeld voor **MCP-specificatie `2026-07-28`**.
> Huidige Streamable HTTP-verzoeken zijn zelfstandig
> POST-verzoeken met `MCP-Protocol-Version` en `Mcp-Method` headers, plus
> `Mcp-Name` waar vereist. Zie
> [Wat is er veranderd in MCP: de specificatie van 2026-07-28](../../01-CoreConcepts/mcp-2026-07-28.md)
> voordat je deze voorbeelden gebruikt in een nieuwe implementatie.

## Transportmechanismen en streaming in MCP

In dit gedeelte verkennen we de verschillende transportmechanismen die beschikbaar zijn in MCP en hun rol bij het mogelijk maken van streaming voor realtime communicatie tussen clients en servers.

### Wat is een transportmechanisme?

Een transportmechanisme bepaalt hoe gegevens worden uitgewisseld tussen de client en de server. MCP ondersteunt meerdere transporttypen voor verschillende omgevingen en vereisten:

- **stdio**: standaardinvoer/en -uitvoer, geschikt voor lokale tools en opdrachtregelprogramma's. Eenvoudig, maar niet geschikt voor web of cloud.
- **HTTP+SSE**: Het verouderde transport voor communicatie op afstand, afgeschaft in MCP `2025-03-26`
    en vervangen door Streamable HTTP. Gebruik het niet voor nieuwe implementaties.
- **Streamable HTTP**: Modern streamingtransport op basis van HTTP, met ondersteuning voor meldingen en betere schaalbaarheid. Aanbevolen voor de meeste productie- en cloudsituaties.

### Vergelijkingstabel

Bekijk de vergelijkingstabel hieronder om de verschillen tussen deze transportmechanismen te begrijpen:

| Transport | Status | Meldingen | Typisch gebruik |
|---|---|---|---|
| stdio | Actueel | Ja | Lokale subprocessen |
| HTTP+SSE | Afgeschaft | Ja | Verouderde implementaties voor communicatie op afstand |
| Streamable HTTP | Actueel | Ja | Servers op afstand en in de cloud |

> **Tip:** De keuze van het juiste transport is van invloed op de prestaties, schaalbaarheid en gebruikerservaring. **Streamable HTTP** wordt aanbevolen voor moderne, schaalbare en cloudgeschikte toepassingen.

De standaardtransports zijn stdio en Streamable HTTP. HTTP+SSE komt alleen voor in
oudere voorbeelden.

## Streaming: concepten en motivatie

Inzicht in de fundamentele concepten en motivaties achter streaming is essentieel voor het implementeren van effectieve realtime communicatiesystemen.

**Streaming** is een techniek in netwerkprogrammering waarmee gegevens in kleine, beheersbare delen of als een reeks gebeurtenissen kunnen worden verzonden en ontvangen, in plaats van te wachten tot een volledige reactie gereed is. Dit is vooral nuttig voor:

- Grote bestanden of datasets.
- Realtime-updates (bijv. chat, voortgangsbalken).
- Langdurige berekeningen waarbij je de gebruiker op de hoogte wilt houden.

Dit moet je weten over streaming op hoofdlijnen:

- Gegevens worden geleidelijk geleverd, niet allemaal tegelijk.
- De client kan gegevens verwerken zodra ze binnenkomen.
- Vermindert de ervaren latentie en verbetert de gebruikerservaring.

### Waarom streaming gebruiken?

De redenen om streaming te gebruiken zijn de volgende:

- Gebruikers krijgen meteen feedback, niet pas aan het einde
- Maakt realtime toepassingen en responsieve gebruikersinterfaces mogelijk
- Efficiënter gebruik van netwerk- en computerbronnen

### Voorbeeld: huidige MCP-streaming en generieke HTTP-streaming

Het Python-voorbeeld gebruikt de huidige MCP. De korte vergelijking met Java WebFlux
hieronder betreft generieke HTTP, **geen MCP-implementatie**: het GET-eindpunt ervan
implementeert geen discovery, tools of verzoekmetadata. Gebruik voor complete, actuele
Java MCP-implementaties de [handleiding voor server en client](solution/java/README.md),
die voortgang rapporteert tijdens een `calculate` toolaanroep.

#### Python

**Server (Python, met de officiële MCP HTTP-app):**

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

**Client (Python, met de officiële MCP-client):**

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

De server verstuurt drie voortgangsmeldingen voordat één volledig toolresultaat
wordt teruggegeven. De SDK beheert de POST-responsstream en koppelt de voortgang
aan de callback van de aanroep. Er is geen afhankelijkheid van `requests` of FastAPI nodig.

#### Java

**Server (Java, met Spring Boot en Server-Sent Events):**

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

**Client (Java, met Spring WebFlux WebClient):**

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

**Opmerkingen over de Java-implementatie:**

- Gebruikt de reactieve stack van Spring Boot met `Flux` voor streaming
- `ServerSentEvent` biedt gestructureerde gebeurtenisstreaming met gebeurtenistypen
- `WebClient` met `bodyToFlux()` maakt reactieve streamingverwerking mogelijk
- `delayElements()` simuleert verwerkingstijd tussen gebeurtenissen
- Gebeurtenissen kunnen typen hebben (`info`, `result`) voor betere verwerking door de client

### Vergelijking: klassieke streaming versus MCP-streaming

De verschillen tussen de klassieke manier van streamen en de manier waarop dit in MCP werkt, kunnen als volgt worden weergegeven:

| Functie                | Klassieke HTTP-streaming         | MCP-streaming (Meldingen)      |
|------------------------|-------------------------------|-------------------------------------|
| Hoofdreactie          | In delen                       | Eenmalig, aan het einde                      |
| Voortgangsupdates       | Verzonden als gegevensdelen           | Verzonden als meldingen               |
| Vereisten voor de client    | Moet de stream verwerken           | Voortgangscallback per aanroep via de SDK      |
| Gebruikssituatie               | Grote bestanden, AI-tokenstreams | Voortgang gekoppeld aan het verzoek             |

### Aanbevelingen

Kies tussen een generiek HTTP-eindpunt, zoals de Java `/calculate`
vergelijking, en MCP op basis van het clientcontract. Een generiek eindpunt kan geschikt zijn voor
eenvoudige datastreams; voortgangsmeldingen in MCP helpen de status van
langdurige toolaanroepen te rapporteren, terwijl het eindresultaat apart blijft.

## Streaming in MCP

In MCP blijft het uiteindelijke toolantwoord een volledig JSON-RPC-resultaat.
Terwijl een verzoek wordt uitgevoerd, kan de responsstream
`notifications/progress` berichten bevatten die aan het voortgangstoken van dat verzoek zijn gekoppeld.

### Hoe het werkt

Het hoofdresultaat wordt nog steeds als één reactie verzonden. Er kunnen echter tijdens de verwerking afzonderlijke meldingen worden verzonden, zodat de client in realtime wordt bijgewerkt. De client moet deze meldingen kunnen verwerken en weergeven.

### Oefening: verzoekgebonden voortgang verwerken

Start de [lokale Python-server](./solution/python/README.md). Deze client
gebruikt de meegeleverde `process_files` tool in plaats van ervan uit te gaan dat een externe
gehoste service de huidige specificatie ondersteunt. Er verlaten geen gegevens de loopback-interface.

Installeer de SDK met CPython 3.13.17 en een geactiveerde virtuele omgeving:

```sh
python -m pip install "mcp==2.3.0"
```

Sla dit op als `progress_client.py` en voer het uit `python progress_client.py`:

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

Verwacht drie oplopende voortgangsupdates, gevolgd door het volledige bestandsresultaat.
Het script controleert `is_error` omdat een tool kan mislukken, ook als HTTP slaagt.
Voortgang hoort bij deze POST-respons; er is geen blijvende protocolsessie,
afzonderlijke GET-stream of sessie-ID nodig.

## Wat is een melding?

We zeiden ‘melding’; wat betekent dat in de context van MCP?

Een melding is een JSON-RPC-bericht dat geen `id` heeft en waarop geen
antwoord wordt ontvangen. MCP gebruikt meldingen voor voortgang, annulering en
andere eenrichtingsgebeurtenissen.

MCP `2026-07-28` heeft geen initialisatiehandshake of
`notifications/initialized`. De SDK verstuurt verzoekmetadata onafhankelijk
bij elke bewerking.

Een melding ziet er als JSON-bericht als volgt uit:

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

De client geeft het voortgangstoken mee in de metadata van het initiërende verzoek.
Gebruik voortgangscallbacks van de SDK in plaats van tokens handmatig samen te stellen.
Voortgang is geen afzonderlijk kanaal: deze hoort bij het actieve verzoek.
Gebruik voor diagnostiek stderr bij stdio of gestructureerde observability zoals
OpenTelemetry, niet de verouderde protocolfunctie Logging.

## Meldingen implementeren in MCP

Voor het implementeren van meldingen in MCP moet je zowel de server- als de clientkant instellen om realtime-updates te verwerken. Zo kan je toepassing gebruikers direct feedback geven tijdens langdurige bewerkingen.

### Serverkant: meldingen verzenden

Laten we beginnen aan de serverkant. In MCP definieer je tools die tijdens het verwerken van verzoeken meldingen kunnen verzenden. De server gebruikt het contextobject (meestal `ctx`) om berichten naar de client te sturen.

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

De `process_files` tool rapporteert voortgang tijdens het verwerken van bestanden.
`ctx.report_progress(...)` verstuurt `notifications/progress`; deze gebruikt de
verouderde loggingcallback niet.

Houd streaming van HTTP-responsen ingeschakeld voor voortgang en geef een
`progress_callback` mee wanneer je de tool aanroept. De meegeleverde server wordt als volgt uitgevoerd:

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

In dit .NET-voorbeeld is de `ProcessFiles` tool gemarkeerd met het `[McpServerTool]` attribuut en verstuurt deze drie voortgangsmeldingen naar de client terwijl elk bestand wordt verwerkt. De SDK voegt de parameter `IProgress<ProgressNotificationValue>` automatisch toe (deze komt niet voor in het invoerschema van de tool), en elke `progress.Report(...)` aanroep verstuurt een `notifications/progress` bericht naar de client.

Gebruik het Streamable HTTP-transport uit het pakket `ModelContextProtocol.AspNetCore` om meldingen in je .NET MCP-server in te schakelen:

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

### Clientkant: meldingen ontvangen

De client moet een berichtenhandler implementeren om meldingen te verwerken en weer te geven zodra ze binnenkomen.

#### Python

In de [oefening gebruikt de client](#exercise-consume-request-scoped-progress),
`show_progress` om de voortgang van de aanroep te verwerken. Expliciete discovery via de verbinding registreert
de mogelijkheden van de server voordat `call_tool`; de SDK koppelt updates aan
het initiërende verzoek.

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

In dit .NET-voorbeeld geeft de client een `IProgress<ProgressNotificationValue>`
handler mee aan `CallToolAsync`. De SDK koppelt een voortgangstoken aan het verzoek
en stuurt overeenkomende `notifications/progress` berichten naar die handler.
De planning van callbacks kan van invloed zijn op wanneer uitvoer verschijnt. Voor andere typen meldingen
kun je een handler registreren met `client.RegisterNotificationHandler(...)`.

Houd voor Streamable HTTP het streamen van responsen ingeschakeld en geef een voortgangs-
callback mee aan het verzoek. Stdio ondersteunt ook meldingen.

## Voortgangsmeldingen en scenario's

In dit gedeelte wordt het concept van voortgangsmeldingen in MCP uitgelegd, waarom ze belangrijk zijn en hoe je ze implementeert met Streamable HTTP. Je vindt er ook een praktische opdracht om je kennis te versterken.

Voortgangsmeldingen zijn realtimeberichten die tijdens langdurige bewerkingen van de server naar de client worden verzonden. In plaats van te wachten tot het hele proces is voltooid, houdt de server de client op de hoogte van de huidige status. Dit vergroot de transparantie en verbetert de gebruikerservaring, en maakt foutopsporing eenvoudiger.

**Voorbeeld:**

```text

"Processing document 1/10"
"Processing document 2/10"
...
"Processing complete!"

```

### Voortgangsmeldingen implementeren

Zo kun je voortgangsmeldingen in MCP implementeren:

- **Op de server:** Gebruik `ctx.report_progress(progress, total, message)` terwijl
  elk item wordt verwerkt, voordat je het eindresultaat teruggeeft.
- **Op de client:** Implementeer een berichtenhandler die meldingen opvangt en weergeeft zodra ze binnenkomen. Deze handler maakt onderscheid tussen meldingen en het eindresultaat.

De [oefening](#exercise-consume-request-scoped-progress) bevat een complete
Python-client en een link naar de bijbehorende server.

## Beveiligingsoverwegingen

Beveiliging moet een topprioriteit zijn bij het implementeren van elke server, vooral bij HTTP-gebaseerde transports zoals Streamable HTTP in MCP.

Bij het implementeren van MCP-servers met HTTP-gebaseerde transports is beveiliging van het grootste belang. Besteed zorgvuldig aandacht aan meerdere aanvalsvectoren en beschermingsmechanismen.

### Overzicht

Beveiliging is cruciaal wanneer MCP-servers via HTTP toegankelijk worden gemaakt. Streamable HTTP introduceert nieuwe aanvalsoppervlakken en vereist een zorgvuldige configuratie.

Hier volgen enkele belangrijke beveiligingsoverwegingen:

- **Validatie van host en origin**: Valideer de HTTP-host en eventuele `Origin`
  header zoals vereist door het transport, om bescherming tegen DNS-rebinding te bieden.
  Origin-controles zijn geen authenticatie; niet-browserclients kunnen de header weglaten.
- **Binding aan loopback**: Bind voor lokale ontwikkeling aan een loopbackadres
  zoals `127.0.0.1` in plaats van aan een openbare interface.
- **Authenticatie**: Implementeer authenticatie (bijv. API-sleutels, OAuth) voor productie-implementaties.
- **CORS**: Configureer Cross-Origin Resource Sharing (CORS) beleid om toegang te beperken.
- **HTTPS**: Gebruik HTTPS in productie om verkeer te versleutelen.

### Aanbevolen werkwijzen

Hier volgen daarnaast enkele aanbevolen werkwijzen voor de beveiliging van je MCP-streamingserver:

- Vertrouw nooit inkomende verzoeken zonder ze te valideren.
- Houd toegang en fouten in de gaten zonder inloggegevens of gevoelige invoer te loggen.
- Werk afhankelijkheden regelmatig bij om beveiligingslekken te verhelpen.

### Uitdagingen

Bij het beveiligen van MCP-streamingservers krijg je met enkele uitdagingen te maken:

- Beveiliging en ontwikkelgemak met elkaar in evenwicht brengen
- Compatibiliteit met verschillende clientomgevingen waarborgen

## Migreren van SSE naar Streamable HTTP

Voor toepassingen die het verouderde HTTP+SSE-transport gebruiken, migreer je naar Streamable
HTTP. Server-Sent Events (SSE) blijven een antwoordformaat binnen Streamable HTTP.

### Waarom upgraden?

Gebruik modern Streamable HTTP voor externe MCP-servers. SSE kan nog steeds
voortgang coderen in een POST-antwoord; dat is geen reden om het verouderde
zelfstandige HTTP+SSE-transport of een protocolsessie te behouden.

### Migratiestappen

Zo migreer je van HTTP+SSE naar Streamable HTTP:

- **Werk de server bij** naar de stateless HTTP-app die in de meegeleverde oplossing wordt getoond.
- **Pin de client** op `2026-07-28` en ontdek expliciet de daadwerkelijke mogelijkheden.
- **Koppel een voortgangscallback** aan elke langlopende toolaanroep.
- **Test het wirecontract**: requestmetadata, routeringsheaders, volledige resultaten,
  fouten voor niet-ondersteunde versies en Host/Origin-controles.

### Compatibiliteit behouden

Deze voorbeelden wijzen legacy-onderhandelingen af in plaats van stilzwijgend terug te vallen op een oudere versie.
Migreer clients en servers tegelijk. Als een afzonderlijk compatibiliteits-
eindpunt voor productie vereist is, isoleer het dan en documenteer wanneer het wordt uitgefaseerd; het maakt geen
deel uit van deze voorbeelden die de huidige specificatie volgen.

### Uitdagingen

Zorg ervoor dat je tijdens de migratie de volgende uitdagingen aanpakt:

- Zorgen dat alle clients zijn bijgewerkt
- Omgaan met verschillen in de bezorging van meldingen

### Opdracht: bouw je eigen MCP-streamingapp

**Scenario:**
Bouw een MCP-server en -client waarbij de server een lijst items verwerkt (bijvoorbeeld bestanden of documenten) en voor elk verwerkt item een melding verstuurt. De client moet elke melding weergeven zodra deze binnenkomt.

**Stappen:**

1. Implementeer een servertool die een lijst verwerkt en voor elk item een melding verstuurt.
2. Implementeer een client met een voortgangscallback per aanroep om updates weer te geven.
3. Test je implementatie door zowel de server als de client uit te voeren en de meldingen te bekijken.

[Oplossing](./solution/README.md)

## Samenvatting

Streamable HTTP verstuurt zelfstandige verzoeken en kan voortgangs-
meldingen terugsturen terwijl een verzoek wordt verwerkt. Lokale loopbackvoorbeelden vereisen
aanvullende beveiligingsmaatregelen voordat ze extern worden ingezet.

## Test je kennis

Waar komen voortgangsmeldingen die aan een verzoek zijn gekoppeld binnen? In de antwoordstream
van het verzoek dat ze heeft veroorzaakt, vóór het definitieve antwoord.

## Verder lezen en wat nu?

Om je verder te verdiepen in MCP-streaming en je kennis uit te breiden, biedt deze sectie aanvullende bronnen en aanbevolen vervolgstappen voor het bouwen van geavanceerdere toepassingen.

### Verder lezen

- [Microsoft: HTTP-antwoordstreams lezen in .NET](https://learn.microsoft.com/dotnet/fundamentals/networking/http/httpclient#handle-an-http-response)
- [Microsoft: Server-Sent Events (SSE)](https://learn.microsoft.com/azure/application-gateway/for-containers/server-sent-events?tabs=server-sent-events-gateway-api&WT.mc_id=%3Fwt.mc_id%3DMVP_452430)
- [Microsoft: CORS in ASP.NET Core](https://learn.microsoft.com/aspnet/core/security/cors?view=aspnetcore-8.0&WT.mc_id=%3Fwt.mc_id%3DMVP_452430)
- [Python requests: streamingverzoeken](https://requests.readthedocs.io/en/latest/user/advanced/#streaming-requests)

### Wat nu?

- Probeer geavanceerdere MCP-tools te bouwen die streaming gebruiken voor realtime analyses, chat of gezamenlijk bewerken.
- Ontdek hoe je MCP-streaming kunt integreren met frontendframeworks (React, Vue, enz.) voor live UI-updates.
- Volgende: [Fouten opsporen met MCP Inspector](../13-mcp-inspector/README.md).
- Optioneel: [Gebruik Microsoft Foundry Toolkit](../07-aitk/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->