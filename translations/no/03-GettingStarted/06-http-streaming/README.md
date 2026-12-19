# Streamable HTTP med Model Context Protocol (MCP)

Denne leksjonen tar utgangspunkt i [MCP-spesifikasjonen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nivå:** Nybegynner. **Estimert tidsbruk:** 45–90 minutter, oppsett ikke medregnet.
**Forutsetning:** [stdio-transporten](../05-stdio-server/README.md) og
grunnleggende kjennskap til HTTP.

**Læringsløp:** [Forrige: stdio-transport](../05-stdio-server/README.md) |
[Neste: MCP Inspector](../13-mcp-inspector/README.md).

Denne leksjonen introduserer strømming med Streamable HTTP. De lokale eksemplene bruker
HTTP over loopback; en ekstern utrulling krever HTTPS, passende autorisering
og nettverkskontroller. Du skal utforske transporter, fremdriftsvarsler og
migrering fra den eldre HTTP+SSE-transporten.

## Dette skal du lære

- Velge mellom stdio og Streamable HTTP for en utrulling.
- Forklare forespørselsspesifikke fremdriftsvarsler.
- Kjøre et lokalt HTTP-eksempel og identifisere nødvendige kontroller for ekstern utrulling.

> [!NOTE]
> De inkluderte løsningene er rettet mot **MCP-spesifikasjonen `2026-07-28`**.
> Gjeldende Streamable HTTP-forespørsler er selvstendige
> POST-forespørsler med `MCP-Protocol-Version` og `Mcp-Method` headere, samt
> `Mcp-Name` der det er nødvendig. Se
> [Hva er nytt i MCP: spesifikasjonen fra 2026-07-28](../../01-CoreConcepts/mcp-2026-07-28.md)
> før du bruker disse eksemplene i en ny implementering.

## Transportmekanismer og strømming i MCP

Denne delen utforsker de ulike transportmekanismene som er tilgjengelige i MCP, og hvilken rolle de spiller for å muliggjøre strømming i sanntidskommunikasjon mellom klienter og servere.

### Hva er en transportmekanisme?

En transportmekanisme definerer hvordan data utveksles mellom klienten og serveren. MCP støtter flere transporttyper som passer til ulike miljøer og krav:

- **stdio**: Standard inn/og ut, egnet for lokale verktøy og CLI-baserte verktøy. Enkelt, men ikke egnet for nett eller sky.
- **HTTP+SSE**: Den eldre eksterne transporten, foreldet i MCP `2025-03-26`
    og erstattet av Streamable HTTP. Ikke bruk den i nye implementeringer.
- **Streamable HTTP**: Moderne HTTP-basert strømmetransport som støtter varsler og gir bedre skalerbarhet. Anbefales for de fleste produksjons- og skyscenarioer.

### Sammenligningstabell

Se på sammenligningstabellen nedenfor for å forstå forskjellene mellom disse transportmekanismene:

| Transport | Status | Varsler | Typisk bruk |
|---|---|---|---|
| stdio | Gjeldende | Ja | Lokale underprosesser |
| HTTP+SSE | Foreldet | Ja | Eldre eksterne implementeringer |
| Streamable HTTP | Gjeldende | Ja | Eksterne servere og skyservere |

> **Tips:** Valg av riktig transport påvirker ytelse, skalerbarhet og brukeropplevelse. **Streamable HTTP** anbefales for moderne, skalerbare og skyklare applikasjoner.

Standardtransportene er stdio og Streamable HTTP. HTTP+SSE finnes bare i
eldre eksempler.

## Strømming: konsepter og motivasjon

Det er viktig å forstå de grunnleggende konseptene bak strømming og hvorfor det brukes, for å kunne implementere effektive systemer for sanntidskommunikasjon.

**Strømming** er en teknikk innen nettverksprogrammering som gjør det mulig å sende og motta data i små, håndterbare deler eller som en sekvens av hendelser, i stedet for å vente til hele svaret er klart. Dette er spesielt nyttig for:

- Store filer eller datasett.
- Sanntidsoppdateringer (f.eks. chat og fremdriftsindikatorer).
- Langvarige beregninger der du vil holde brukeren informert.

Her er det viktigste du trenger å vite om strømming på et overordnet nivå:

- Data leveres gradvis, ikke alt på én gang.
- Klienten kan behandle data etter hvert som de kommer inn.
- Reduserer den opplevde ventetiden og forbedrer brukeropplevelsen.

### Hvorfor bruke strømming?

Her er grunnene til å bruke strømming:

- Brukerne får tilbakemelding umiddelbart, ikke bare til slutt
- Muliggjør sanntidsapplikasjoner og responsive brukergrensesnitt
- Mer effektiv bruk av nettverks- og databehandlingsressurser

### Eksempel: gjeldende MCP- og generell HTTP-strømming

Python-eksemplet bruker gjeldende MCP. Den korte Java WebFlux-sammenligningen
nedenfor er generell HTTP, **ikke en MCP-implementering**: GET-endepunktet
implementerer ikke oppdagelse, verktøy eller forespørselsmetadata. For fullstendige, gjeldende
Java MCP-implementeringer kan du bruke [veiledningen for server og klient](solution/java/README.md),
som rapporterer fremdrift under et `calculate` verktøykall.

#### Python

**Server (Python, med den offisielle MCP HTTP-appen):**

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

**Klient (Python, med den offisielle MCP-klienten):**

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

Serveren sender tre fremdriftsvarsler før den returnerer ett komplett
verktøyresultat. SDK-et håndterer POST-svarstrømmen og knytter fremdriften
til tilbakeringingsfunksjonen for kallet. Ingen avhengighet av `requests` eller FastAPI er nødvendig.

#### Java

**Server (Java, med Spring Boot og Server-Sent Events):**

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

**Merknader om Java-implementeringen:**

- Bruker den reaktive stakken i Spring Boot med `Flux` for strømming
- `ServerSentEvent` gir strukturert hendelsesstrømming med hendelsestyper
- `WebClient` med `bodyToFlux()` muliggjør reaktivt konsum av strømmer
- `delayElements()` simulerer behandlingstid mellom hendelser
- Hendelser kan ha typene (`info`, `result`) for bedre håndtering på klientsiden

### Sammenligning: klassisk strømming kontra MCP-strømming

Forskjellene mellom hvordan strømming fungerer på «klassisk» vis, og hvordan det fungerer i MCP, kan illustreres slik:

| Funksjon                | Klassisk HTTP-strømming         | MCP-strømming (Varsler)      |
|------------------------|-------------------------------|-------------------------------------|
| Hovedsvar          | Delt opp i biter                       | Ett, til slutt                      |
| Fremdriftsoppdateringer       | Sendes som databiter           | Sendes som varsler               |
| Krav til klienten    | Må behandle strømmen           | Fremdriftstilbakeringing per kall i SDK-et      |
| Bruksområde               | Store filer, AI-tokenstrømmer | Forespørselsspesifikk fremdrift             |

### Anbefalinger

Velg et generisk HTTP-endepunkt, som Java- `/calculate`
sammenligningen, eller MCP ut fra klientkontrakten. Et generisk endepunkt kan passe til
enkle datastrømmer; MCP-fremdriftsvarsler bidrar til å rapportere status for
langvarige verktøykall, samtidig som det endelige resultatet holdes separat.

## Strømming i MCP

I MCP forblir det endelige verktøysvaret et komplett JSON-RPC-resultat.
Mens en forespørsel behandles, kan svarstrømmen inneholde
`notifications/progress` meldinger som er knyttet til fremdriftstokenet for forespørselen.

### Slik fungerer det

Hovedresultatet sendes fortsatt som ett enkelt svar. Varsler kan imidlertid sendes som separate meldinger under behandlingen og dermed oppdatere klienten i sanntid. Klienten må kunne håndtere og vise disse varslene.

### Øvelse: bruk forespørselsspesifikk fremdrift

Start den [lokale Python-serveren](./solution/python/README.md). Denne klienten
bruker det inkluderte `process_files` verktøyet i stedet for å anta at en ekstern
vertsbasert tjeneste støtter den gjeldende spesifikasjonen. Ingen data forlater loopback.

Med CPython 3.13.17 og et aktivert virtuelt miljø installerer du SDK-et:

```sh
python -m pip install "mcp==2.3.0"
```

Lagre dette som `progress_client.py` og kjør `python progress_client.py`:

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

Forvent tre fremdriftsoppdateringer med økende verdier, etterfulgt av det komplette filresultatet.
Skriptet kontrollerer `is_error` fordi et verktøy kan mislykkes selv om HTTP lykkes.
Fremdriften hører til dette POST-svaret; det kreves ingen vedvarende protokolløkt,
frittstående GET-strøm eller øktidentifikator.

## Hva er et varsel?

Vi sa «varsel» – hva betyr det i MCP-sammenheng?

Et varsel er en JSON-RPC-melding som ikke har en `id` og som ikke
mottar et svar. MCP bruker varsler for fremdrift, avbrytelse og
andre enveis hendelser.

MCP `2026-07-28` har ingen initialiseringshåndtrykk eller
`notifications/initialized`. SDK-et sender forespørselsmetadata uavhengig
for hver operasjon.

Et varsel ser slik ut som en JSON-melding:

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

Klienten oppgir fremdriftstokenet i metadataene for den innledende forespørselen.
Bruk SDK-ets fremdriftstilbakeringinger i stedet for å opprette token manuelt.
Fremdrift er ikke en kanal utenfor båndet: den hører til den aktive forespørselen.
Bruk stderr med stdio for diagnostikk, eller strukturert observerbarhet som
OpenTelemetry, ikke den foreldede protokollfunksjonen Logging.

## Implementering av varsler i MCP

For å implementere varsler i MCP må du konfigurere både server- og klientsiden slik at de håndterer oppdateringer i sanntid. Dette gjør at applikasjonen kan gi brukerne umiddelbar tilbakemelding under langvarige operasjoner.

### Serversiden: sende varsler

La oss begynne på serversiden. I MCP definerer du verktøy som kan sende varsler mens forespørsler behandles. Serveren bruker kontekstobjektet (vanligvis `ctx`) til å sende meldinger til klienten.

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

Verktøyet `process_files` rapporterer fremdrift mens det behandler filer.
`ctx.report_progress(...)` sender `notifications/progress`; det bruker ikke
den foreldede tilbakeringingsfunksjonen for logging.

La strømming av HTTP-svar være aktivert for fremdrift, og oppgi en
`progress_callback` når du kaller verktøyet. Den inkluderte serveren kjøres slik:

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

I dette .NET-eksemplet er verktøyet `ProcessFiles` merket med attributtet `[McpServerTool]` og sender tre fremdriftsvarsler til klienten mens den behandler hver fil. SDK-et setter inn parameteren `IProgress<ProgressNotificationValue>` automatisk (den vises ikke i verktøyets inndataskjema), og hvert `progress.Report(...)` kall sender en `notifications/progress` melding til klienten.

For å aktivere varsler i .NET MCP-serveren må du sørge for at du bruker Streamable HTTP-transporten fra `ModelContextProtocol.AspNetCore` pakken:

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

### Klientsiden: motta varsler

Klienten må implementere en meldingsbehandler som behandler og viser varsler etter hvert som de kommer inn.

#### Python

I [øvelsesklienten](#exercise-consume-request-scoped-progress),
`show_progress` håndterer fremdriften for kallet. Eksplisitt oppdagelse over ledningen installerer
serverens funksjoner før `call_tool`; SDK-et knytter oppdateringene til
den innledende forespørselen.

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

I dette .NET-eksemplet sender klienten en `IProgress<ProgressNotificationValue>`
behandler til `CallToolAsync`. SDK-et knytter et fremdriftstoken til forespørselen
og videresender samsvarende `notifications/progress` meldinger til denne behandleren.
Tidspunktet for tilbakeringinger kan påvirke når utdata vises. For andre typer varsler
kan du registrere en behandler med `client.RegisterNotificationHandler(...)`.

For Streamable HTTP må du la strømming av svar være aktivert og oppgi en fremdrifts-
tilbakeringing for forespørselen. Stdio støtter også varsler.

## Fremdriftsvarsler og bruksscenarioer

Denne delen forklarer konseptet med fremdriftsvarsler i MCP, hvorfor de er viktige, og hvordan du implementerer dem med Streamable HTTP. Du finner også en praktisk oppgave som hjelper deg å styrke forståelsen.

Fremdriftsvarsler er sanntidsmeldinger som sendes fra serveren til klienten under langvarige operasjoner. I stedet for å vente til hele prosessen er ferdig, holder serveren klienten oppdatert om den gjeldende statusen. Dette øker åpenheten, forbedrer brukeropplevelsen og gjør feilsøking enklere.

**Eksempel:**

```text

"Processing document 1/10"
"Processing document 2/10"
...
"Processing complete!"

```

### Slik implementerer du fremdriftsvarsler

Slik kan du implementere fremdriftsvarsler i MCP:

- **På serveren:** Bruk `ctx.report_progress(progress, total, message)` mens
  hvert element behandles, før du returnerer det endelige resultatet.
- **På klienten:** Implementer en meldingsbehandler som lytter etter varsler og viser dem etter hvert som de kommer inn. Denne behandleren skiller mellom varsler og det endelige resultatet.

Øvelsen [øvelsen](#exercise-consume-request-scoped-progress) inneholder en komplett
Python-klient og lenker til serveren.

## Sikkerhetshensyn

Sikkerhet bør prioriteres høyt når du implementerer en server, særlig når du bruker HTTP-baserte transporter som Streamable HTTP i MCP.

Når du implementerer MCP-servere med HTTP-baserte transporter, blir sikkerhet svært viktig. Det krever nøye oppmerksomhet på flere angrepsvektorer og beskyttelsesmekanismer.

### Oversikt

Sikkerhet er avgjørende når MCP-servere eksponeres over HTTP. Streamable HTTP introduserer nye angrepsflater og krever nøye konfigurasjon.

Her er noen viktige sikkerhetshensyn:

- **Validering av vert og Origin**: Valider HTTP-verten og eventuelle `Origin`
  headere slik transporten krever, for å bidra til å beskytte mot DNS-rebinding.
  Origin-kontroller er ikke autentisering; ikke-nettleserklienter kan utelate headeren.
- **Loopback-binding**: For lokal utvikling binder du til en loopback-adresse,
  for eksempel `127.0.0.1` i stedet for til et offentlig grensesnitt.
- **Autentisering**: Implementer autentisering (f.eks. API-nøkler eller OAuth) for produksjonsutrullinger.
- **CORS**: Konfigurer deling av ressurser på tvers av opprinnelser (CORS) -regler for å begrense tilgangen.
- **HTTPS**: Bruk HTTPS i produksjon for å kryptere trafikken.

### Beste praksis

Her er også noen anbefalte fremgangsmåter du bør følge når du implementerer sikkerhet i MCP-strømmeserveren:

- Stol aldri på innkommende forespørsler uten validering.
- Overvåk tilgang og feil uten å logge legitimasjon eller sensitive inndata.
- Oppdater avhengigheter regelmessig for å rette sikkerhetssårbarheter.

### Utfordringer

Du vil møte noen utfordringer når du implementerer sikkerhet i MCP-strømmeserverne:

- Å balansere sikkerhet og enkel utvikling
- Å sikre kompatibilitet med ulike klientmiljøer

## Oppgradering fra SSE til Streamable HTTP

For applikasjoner som bruker den eldre HTTP+SSE-transporten, migrer til Streamable
HTTP. Server-Sent Events (SSE) forblir et svarformat i Streamable HTTP.

### Hvorfor oppgradere?

Bruk moderne Streamable HTTP for eksterne MCP-servere. SSE kan fortsatt kode
fremdrift i et POST-svar; det er ingen grunn til å beholde den utdaterte
frittstående HTTP+SSE-transporten eller en protokolløkt.

### Migreringstrinn

Slik migrerer du fra HTTP+SSE til Streamable HTTP:

- **Oppdater serveren** til den tilstandsløse HTTP-appen som vises i den innsjekkede løsningen.
- **Lås klienten** til `2026-07-28` og oppdag de faktiske funksjonene eksplisitt.
- **Knytt en fremdriftscallback** til hvert langvarige verktøykall.
- **Test wire-kontrakten**: forespørselsmetadata, rutingsheadere, fullstendige resultater,
  feil for versjoner som ikke støttes, og Host- og/Origin-kontroller.

### Oppretthold kompatibilitet

Disse eksemplene avviser eldre forhandling i stedet for å gå tilbake til en eldre versjon uten varsel.
Migrer klienter og servere samtidig. Hvis det er nødvendig med et separat kompatibilitetsendepunkt
i produksjon, isoler det og dokumenter når det skal avvikles; det er ikke en del
av disse eksemplene som følger gjeldende spesifikasjon.

### Utfordringer

Sørg for å håndtere følgende utfordringer under migreringen:

- Sørge for at alle klienter er oppdatert
- Håndtere forskjeller i leveringen av varsler

### Oppgave: Bygg din egen MCP-app for strømming

**Scenario:**
Bygg en MCP-server og -klient der serveren behandler en liste med elementer (for eksempel filer eller dokumenter) og sender et varsel for hvert behandlede element. Klienten skal vise hvert varsel etter hvert som det kommer.

**Trinn:**

1. Implementer et serververktøy som behandler en liste og sender varsler for hvert element.
2. Implementer en klient med en fremdriftscallback for hvert kall, slik at oppdateringer vises.
3. Test implementeringen ved å kjøre både serveren og klienten, og observer varslene.

[Løsning](./solution/README.md)

## Sammendrag

Streamable HTTP sender selvstendige forespørsler og kan returnere fremdriftsvarsler
mens en forespørsel pågår. Eksempler med lokal loopback trenger
ytterligere sikkerhetstiltak før ekstern distribusjon.

## Test forståelsen din

Hvor kommer fremdriftsvarsler som er avgrenset til en forespørsel, inn? I svarstrømmen
for forespørselen som utløste dem, før det endelige svaret.

## Videre lesning og hva nå?

Hvis du vil fortsette utforskingen av MCP-strømming og utvide kunnskapen din, finner du i denne delen flere ressurser og forslag til neste steg for å bygge mer avanserte applikasjoner.

### Videre lesning

- [Microsoft: Les HTTP-svarstrømmer i .NET](https://learn.microsoft.com/dotnet/fundamentals/networking/http/httpclient#handle-an-http-response)
- [Microsoft: Server-Sent Events (SSE)](https://learn.microsoft.com/azure/application-gateway/for-containers/server-sent-events?tabs=server-sent-events-gateway-api&WT.mc_id=%3Fwt.mc_id%3DMVP_452430)
- [Microsoft: CORS i ASP.NET Core](https://learn.microsoft.com/aspnet/core/security/cors?view=aspnetcore-8.0&WT.mc_id=%3Fwt.mc_id%3DMVP_452430)
- [Python requests: Forespørsler med strømming](https://requests.readthedocs.io/en/latest/user/advanced/#streaming-requests)

### Hva nå?

- Prøv å bygge mer avanserte MCP-verktøy som bruker strømming til sanntidsanalyse, chat eller samarbeidende redigering.
- Utforsk integrering av MCP-strømming med frontend-rammeverk (React, Vue osv.) for oppdateringer av brukergrensesnittet i sanntid.
- Neste: [Feilsøking med MCP Inspector](../13-mcp-inspector/README.md).
- Valgfritt: [Bruk Microsoft Foundry Toolkit](../07-aitk/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->