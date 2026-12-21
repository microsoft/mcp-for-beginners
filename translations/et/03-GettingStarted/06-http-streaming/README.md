# Voogedastatav HTTP koos Model Context Protocoliga (MCP)

See õppetund põhineb [MCP spetsifikatsioonil 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Tase:** Algaja. **Planeeritud kestus:** 45–90 minutit, seadistamisele kuluvat aega arvestamata.
**Eeldused:** [stdio-transport](../05-stdio-server/README.md) ja
HTTP põhiteadmised.

**Õppeteekond:** [Eelmine: stdio-transport](../05-stdio-server/README.md) |
[Järgmine: MCP Inspector](../13-mcp-inspector/README.md).

Selles õppetunnis tutvustatakse voogedastust Streamable HTTP abil. Kohalikes näidetes kasutatakse
HTTP-d loopback-liidesel; kaugjuurutus nõuab HTTPS-i, sobivat autoriseerimist
ja võrgukontrolle. Tutvud transpordiviiside, edenemisteavituste ja
vanemalt HTTP+SSE-transpordilt üleminekuga.

## Mida õpid

- Valima juurutuseks stdio ja Streamable HTTP vahel.
- Selgitama päringupõhiseid edenemisteavitusi.
- Käivitama kohaliku HTTP-näite ja tuvastama kaugjuurutuseks vajalikud kontrollid.

> [!NOTE]
> Hoidlas olevad lahendused kasutavad sihtversioonina **MCP spetsifikatsiooni `2026-07-28`**.
> Praegused Streamable HTTP päringud on iseseisvad
> POST-päringud koos `MCP-Protocol-Version` ja `Mcp-Method` päistega ning
> `Mcp-Name` vajaduse korral. Vaata
> [Mis on MCP-s muutunud: 2026-07-28 spetsifikatsioon](../../01-CoreConcepts/mcp-2026-07-28.md)
> enne nende näidete kasutamist uues teostuses.

## Transpordimehhanismid ja voogedastus MCP-s

Selles jaotises uuritakse MCP-s saadaolevaid eri transpordimehhanisme ja nende rolli klientide ja serverite vahelise reaalajas suhtluse voogedastusvõimaluste toetamisel.

### Mis on transpordimehhanism?

Transpordimehhanism määrab, kuidas andmeid kliendi ja serveri vahel vahetatakse. MCP toetab eri keskkondade ja vajaduste jaoks mitut transporditüüpi:

- **stdio**: Standardne sisend/ja väljund, sobib kohalikele ja CLI-põhistele tööriistadele. Lihtne, kuid ei sobi veebi ega pilve jaoks.
- **HTTP+SSE**: Pärandina kasutatav kaugtransport, mis on MCP-s aegunuks tunnistatud `2025-03-26`
    ja asendatud Streamable HTTP-ga. Ära kasuta seda uutes teostustes.
- **Streamable HTTP**: Kaasaegne HTTP-põhine voogedastustransport, mis toetab teavitusi ja on paremini skaleeritav. Soovitatav enamiku tootmis- ja pilvekeskkondade jaoks.

### Võrdlustabel

Vaata allolevat võrdlustabelit, et mõista nende transpordimehhanismide erinevusi:

| Transport | Olek | Teavitused | Tüüpiline kasutus |
|---|---|---|---|
| stdio | Praegune | Jah | Kohalikud alamprotsessid |
| HTTP+SSE | Aegunud | Jah | Pärandina kasutatavad kaugteostused |
| Streamable HTTP | Praegune | Jah | Kaug- ja pilveserverid |

> **Näpunäide:** Õige transpordi valik mõjutab jõudlust, skaleeritavust ja kasutajakogemust. **Streamable HTTP** on soovitatav tänapäevaste, skaleeritavate ja pilvevalmis rakenduste jaoks.

Standardsed transpordid on stdio ja Streamable HTTP. HTTP+SSE esineb
ainult vanemates näidetes.

## Voogedastus: mõisted ja motivatsioon

Voogedastuse põhikontseptsioonide ja kasutamise põhjuste mõistmine on tõhusate reaalajas suhtlussüsteemide rakendamiseks hädavajalik.

**Voogedastus** on võrguprogrammeerimise tehnika, mis võimaldab saata ja vastu võtta andmeid väikeste, hallatavate tükkidena või sündmuste jadana, selle asemel et oodata kogu vastuse valmimist. See on eriti kasulik järgmistel juhtudel:

- Suured failid või andmekogumid.
- Reaalajas uuendused (nt vestlus, edenemisribad).
- Pikad arvutused, mille ajal soovid kasutajat toimuvaga kursis hoida.

Siin on peamised asjad, mida voogedastuse kohta teada:

- Andmed edastatakse järk-järgult, mitte korraga.
- Klient saab andmeid nende saabumisel töödelda.
- Vähendab tajutavat viivitust ja parandab kasutajakogemust.

### Miks voogedastust kasutada?

Voogedastuse kasutamiseks on järgmised põhjused:

- Kasutajad saavad tagasisidet kohe, mitte alles lõpus
- Võimaldab luua reaalajas rakendusi ja reageerivaid kasutajaliideseid
- Võrgu- ja arvutusressursse kasutatakse tõhusamalt

### Näide: praegune MCP ja üldine HTTP voogedastus

Pythoni näide kasutab praegust MCP-d. Lühike Java WebFluxi võrdlusnäide
allpool kujutab üldist HTTP-d, **mitte MCP teostust**: selle GET-lõpp-punkt
ei teosta avastamist, tööriistu ega päringu metaandmeid. Täielike praeguste
Java MCP teostuste jaoks kasuta [serveri ja kliendi juhendit](solution/java/README.md),
mis annab tööriistakutse ajal edenemise kohta teavet. `calculate` tööriistakutse ajal.

#### Python

**Server (Python, kasutades ametlikku MCP HTTP-rakendust):**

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

**Klient (Python, kasutades ametlikku MCP klienti):**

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

Server saadab enne ühe täieliku tööriistatulemuse tagastamist kolm edenemisteavitust.
SDK haldab POST-vastuse voogu ja seostab edenemise
kutsungi tagasihelistusfunktsiooniga. Sõltuvust `requests` ega FastAPI-st pole vaja.

#### Java

**Server (Java, kasutades Spring Booti ja Server-Sent Eventsi):**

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

**Klient (Java, kasutades Spring WebFluxi WebClienti):**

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

**Java teostuse märkused:**

- Kasutab Spring Booti reaktiivset pinu koos `Flux` voogedastuseks
- `ServerSentEvent` pakub struktureeritud sündmuste voogedastust sündmusetüüpidega
- `WebClient` abil `bodyToFlux()` võimaldab reaktiivset voogedastuse tarbimist
- `delayElements()` jätab sündmuste vahele töötlemisaja
- Sündmustel võivad olla tüübid (`info`, `result`) kliendi paremaks töötlemiseks

### Võrdlus: klassikaline voogedastus ja MCP voogedastus

Erinevusi klassikalise voogedastuse ja MCP voogedastuse toimimise vahel saab kujutada järgmiselt:

| Funktsioon                | Klassikaline HTTP voogedastus         | MCP voogedastus (Teavitused)      |
|------------------------|-------------------------------|-------------------------------------|
| Põhivastus          | Tükeldatud                       | Üks, lõpus                      |
| Edenemise uuendused       | Saadetakse andmetükkidena           | Saadetakse teavitustena               |
| Kliendi nõuded    | Peab voogu töötlema           | Päringupõhine SDK edenemise tagasihelistusfunktsioon      |
| Kasutusjuht               | Suured failid, tehisintellekti tokenite vood | Päringupõhine edenemine             |

### Soovitused

Vali üldine HTTP lõpp-punkt, näiteks Java `/calculate`
võrdlusnäide, või MCP vastavalt kliendilepingule. Üldine lõpp-punkt võib sobida
lihtsate andmevoogude jaoks; MCP edenemisteavitused aitavad anda teada
kauakestvate tööriistakutsete olekust, hoides lõpptulemuse eraldi.

## Voogedastus MCP-s

MCP-s jääb lõplik tööriistavastus täielikuks JSON-RPC tulemuseks.
Päringu töötamise ajal võib selle vastusevoog kanda
`notifications/progress` selle päringu edenemismärgiga seotud sõnumeid.

### Kuidas see töötab

Põhitulemus saadetakse endiselt ühe vastusena. Töötlemise ajal saab aga saata eraldi sõnumeid sisaldavaid teavitusi, mis annavad kliendile reaalajas uuendusi. Klient peab suutma neid teavitusi käsitleda ja kuvada.

### Harjutus: päringupõhise edenemise tarbimine

Käivita [kohalik Pythoni server](./solution/python/README.md). See klient
kasutab hoidlas olevat `process_files` tööriista, selle asemel et eeldada, et mõni väline
majutatud teenus toetab praegust spetsifikatsiooni. Andmed ei lahku loopback-liideselt.

Kui CPython 3.13.17 ja virtuaalkeskkond on aktiveeritud, installi SDK:

```sh
python -m pip install "mcp==2.3.0"
```

Salvesta see failina `progress_client.py` ja käivita `python progress_client.py`:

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

Oodata on kolme järjest suureneva edenemisteavituse saabumist, millele järgneb täielik failitulemus.
Skript kontrollib `is_error` seda, sest tööriist võib ebaõnnestuda ka siis, kui HTTP päring õnnestub.
Edenemine kuulub selle POST-vastuse juurde; püsivat protokolliseanssi,
eraldi GET-voogu ega seansi identifikaatorit pole vaja.

## Mis on teavitus?

Ütlesime „teavitus“ — mida see MCP kontekstis tähendab?

Teavitus on JSON-RPC sõnum, millel puudub `id` ja millele ei
saada vastust. MCP kasutab teavitusi edenemise, tühistamise ja
muude ühesuunaliste sündmuste jaoks.

MCP `2026-07-28` ei kasuta lähtestamise käepigistust ega
`notifications/initialized`. SDK saadab päringu metaandmed iga toimingu juures eraldi
.

Teavitus näeb JSON-sõnumina välja järgmiselt:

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

Klient lisab edenemismärgi algatava päringu metaandmetesse.
Kasuta märkide käsitsi loomise asemel SDK edenemise tagasihelistusfunktsioone.
Edenemine ei ole ribaväline kanal: see kuulub aktiivse päringu juurde.
Diagnostikaks kasuta stdio puhul stderr-i või struktureeritud jälgitavust, näiteks
OpenTelemetryt, mitte aegunud protokolli Logging-funktsiooni.

## Teavituste rakendamine MCP-s

Teavituste rakendamiseks MCP-s tuleb seadistada nii serveri- kui ka kliendipoolne osa, et need reaalajas uuendusi käsitleksid. See võimaldab rakendusel anda kasutajatele kauakestvate toimingute ajal kohe tagasisidet.

### Serveripoolne osa: teavituste saatmine

Alustame serveri poolelt. MCP-s määratled tööriistad, mis saavad päringute töötlemise ajal teavitusi saata. Server kasutab kontekstiobjekti (tavaliselt `ctx`) kliendile sõnumite saatmiseks.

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

See `process_files` tööriist annab failide töötlemise ajal edenemisest teada.
`ctx.report_progress(...)` saadab `notifications/progress`; see ei kasuta
aegunud logimise tagasihelistusfunktsiooni.

Jäta edenemise jaoks HTTP-vastuse voogedastus lubatuks ja anna
`progress_callback` tööriista kutsumisel edasi. Hoidlas olev server käivitatakse järgmiselt:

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

Selles .NET-i näites on `ProcessFiles` tööriist tähistatud atribuudiga `[McpServerTool]` ja saadab failide töötlemise ajal kliendile kolm edenemisteavitust. SDK lisab `IProgress<ProgressNotificationValue>` parameetri automaatselt (seda tööriista sisendskeemis ei kuvata)ning iga `progress.Report(...)` kutse saadab kliendile `notifications/progress` sõnumi.

Teavituste lubamiseks .NET-i MCP serveris veendu, et kasutad paketist `ModelContextProtocol.AspNetCore` pärinevat Streamable HTTP transporti:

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

### Kliendipoolne osa: teavituste vastuvõtmine

Klient peab rakendama sõnumikäsitleja, et saabuvad teavitused töödelda ja kuvada.

#### Python

Harjutuses olev [klient](#exercise-consume-request-scoped-progress),
`show_progress` käsitleb kutse edenemist. Selgesõnaline protokolli kaudu avastamine paigaldab
serveri võimekused enne `call_tool`; SDK seostab uuendused
algatanud päringuga.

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

Selles .NET-i näites edastab klient `IProgress<ProgressNotificationValue>`
käsitleja funktsioonile `CallToolAsync`. SDK lisab päringule edenemismärgi
ja suunab sobivad `notifications/progress` sõnumid sellele käsitlejale.
Tagasihelistusfunktsioonide ajastamine võib mõjutada väljundi ilmumise aega. Muude teavituse
tüüpide jaoks saad registreerida käsitleja funktsiooniga `client.RegisterNotificationHandler(...)`.

Streamable HTTP puhul jäta vastuse voogedastus lubatuks ja lisa päringule edenemise
tagasihelistusfunktsioon. Teavitusi toetab ka stdio.

## Edenemisteavitused ja kasutusstsenaariumid

Selles jaotises selgitatakse MCP edenemisteavituste mõistet, nende olulisust ja nende rakendamist Streamable HTTP abil. Lisaks leiad praktilise ülesande, mis aitab õpitut kinnistada.

Edenemisteavitused on reaalajas sõnumid, mida server saadab kliendile kauakestvate toimingute ajal. Kogu protsessi lõppemise ootamise asemel hoiab server klienti jooksva olekuga kursis. See suurendab läbipaistvust ja parandab kasutajakogemust ning muudab silumise lihtsamaks.

**Näide:**

```text

"Processing document 1/10"
"Processing document 2/10"
...
"Processing complete!"

```

### Edenemisteavituste rakendamine

Edenemisteavitusi saab MCP-s rakendada järgmiselt:

- **Serveris:** Kasuta `ctx.report_progress(progress, total, message)` iga elemendi töötlemisel enne lõpptulemuse tagastamist
  seda.
- **Kliendis:** Rakenda sõnumikäsitleja, mis kuulab teavitusi ja kuvab need saabumisel. See käsitleja eristab teavitusi lõpptulemusest.

Harjutus [sisaldab](#exercise-consume-request-scoped-progress) täielikku
Pythoni klienti ja linki selle serverile.

## Turvalisusega seotud kaalutlused

Turvalisus peaks olema iga serveri rakendamisel esmatähtis, eriti kui kasutatakse HTTP-põhiseid transpordiviise, näiteks MCP Streamable HTTP-d.

HTTP-põhiste transpordiviisidega MCP serverite rakendamisel on turvalisus ülioluline ning nõuab mitme ründevektori ja kaitsemehhanismi hoolikat arvestamist.

### Ülevaade

Turvalisus on kriitilise tähtsusega, kui MCP serverid tehakse HTTP kaudu kättesaadavaks. Streamable HTTP toob kaasa uusi ründepindu ja nõuab hoolikat seadistamist.

Siin on mõned olulised turvalisusega seotud kaalutlused:

- **Hosti ja Origini valideerimine**: Valideeri HTTP host ja vajaduse korral transpordis nõutud `Origin`
  päis, et aidata kaitsta DNS-i ümbersuunamise ründe eest.
  Origini kontrollimine ei ole autentimine; brauserivälised kliendid võivad päise välja jätta.
- **Loopback-aadressiga sidumine**: Kohalikuks arenduseks seo server loopback-aadressiga,
  näiteks `127.0.0.1` avaliku võrguliidese asemel.
- **Autentimine**: Rakenda autentimine (nt API võtmed, OAuth) tootmiskeskkondades.
- **CORS**: Seadista päritoluüleste päringute jagamine ((CORS)) reeglid juurdepääsu piiramiseks.
- **HTTPS**: Kasuta liikluse krüptimiseks tootmiskeskkonnas HTTPS-i.

### Parimad tavad

Lisaks tasub MCP voogedastusserveri turvalisuse rakendamisel järgida järgmisi parimaid tavasid:

- Ära kunagi usalda sissetulevaid päringuid neid valideerimata.
- Jälgi juurdepääsu ja vigu, logimata mandaate ega tundlikke sisendeid.
- Uuenda sõltuvusi regulaarselt, et kõrvaldada turvaauke.

### Väljakutsed

MCP voogedastusserverite turvalisuse rakendamisel tuleb ette järgmisi väljakutseid:

- Turvalisuse ja arendamise lihtsuse tasakaalustamine
- Ühilduvuse tagamine erinevate kliendikeskkondadega

## SSE-lt Streamable HTTP-le üleminek

Pärand-HTTP+SSE-edastust kasutavate rakenduste puhul viige need üle Streamable
HTTP-le. Server-Sent Events (SSE) jääb Streamable HTTP-s vastusevorminguks.

### Miks uuendada?

Kasutage kaug-MCP-serverite jaoks nüüdisaegset Streamable HTTP-d. SSE saab endiselt kodeerida
POST-päringu vastuse edenemist; see pole põhjus säilitada aegunud
eraldi HTTP+SSE-edastust ega protokolliseanssi.

### Üleviimise juhised

HTTP+SSE-lt Streamable HTTP-le üleviimiseks toimige järgmiselt:

- **Uuendage server** olekuta HTTP-rakenduseks, mida näidatakse hoidlasse lisatud lahenduses.
- **Kinnitage kliendiversioon** versioonile `2026-07-28` ja tuvastage selgesõnaliselt tegelikud võimekused.
- **Lisage edenemise tagasikutse** igale pika kestusega tööriistakutsele.
- **Testige võrguprotokolli lepingut**: päringu metaandmed, marsruutimise päised, täielikud tulemused,
  toetamata versiooni vead ning Host- ja/Origin-kontrollid.

### Ühilduvuse säilitamine

Need näited lükkavad tagasi pärandläbirääkimised, selle asemel et vaikselt vanemale versioonile üle minna.
Viige kliendid ja serverid üle koos. Kui tootmises on vaja eraldi ühilduvuse
lõpp-punkti, eraldage see ja dokumenteerige selle kasutuselt kõrvaldamine; see ei kuulu
nende praeguse spetsifikatsiooni näidete hulka.

### Väljakutsed

Veenduge, et lahendate üleviimise käigus järgmised väljakutsed:

- Kõigi klientide uuendamine
- Teavituste edastamise erinevuste käsitlemine

### Ülesanne: loo oma voogedastusega MCP-rakendus

**Stsenaarium:**
Looge MCP-server ja klient, kus server töötleb üksuste loendit (nt faile või dokumente) ning saadab iga töödeldud üksuse kohta teavituse. Klient peaks kuvama iga teavituse selle saabumisel.

**Etapid:**

1. Rakendage serveri tööriist, mis töötleb loendit ja saadab iga üksuse kohta teavituse.
2. Rakendage klient, mis kuvab uuendusi kutsepõhise edenemise tagasikutse abil.
3. Testige rakendust, käivitades nii serveri kui ka kliendi, ja jälgige teavitusi.

[Lahendus](./solution/README.md)

## Kokkuvõte

Streamable HTTP saadab iseseisvaid päringuid ja võib tagastada edenemise
teavitusi päringu töötlemise ajal. Kohaliku loopbacki näited vajavad
enne kaugkeskkonda juurutamist täiendavaid turvameetmeid.

## Kontrolli oma teadmisi

Kuhu saabuvad päringuga seotud edenemisteavitused? Neid edastatakse päringu
vastusevoos, mis need tekitas, enne lõplikku vastust.

## Lisalugemist ja edasised sammud

MCP voogedastusega tutvumise jätkamiseks ja teadmiste täiendamiseks leiate siit lisaressursse ja soovitusi edasisteks sammudeks keerukamate rakenduste loomiseks.

### Lisalugemist

- [Microsoft: HTTP-vastusevoogude lugemine .NET-is](https://learn.microsoft.com/dotnet/fundamentals/networking/http/httpclient#handle-an-http-response)
- [Microsoft: Server-Sent Events (SSE)](https://learn.microsoft.com/azure/application-gateway/for-containers/server-sent-events?tabs=server-sent-events-gateway-api&WT.mc_id=%3Fwt.mc_id%3DMVP_452430)
- [Microsoft: CORS ASP.NET Core'is](https://learn.microsoft.com/aspnet/core/security/cors?view=aspnetcore-8.0&WT.mc_id=%3Fwt.mc_id%3DMVP_452430)
- [Python requests: voogedastusega päringud](https://requests.readthedocs.io/en/latest/user/advanced/#streaming-requests)

### Mis edasi?

- Proovige luua keerukamaid MCP-tööriistu, mis kasutavad voogedastust reaalajas analüütika, vestluse või koostööpõhise redigeerimise jaoks.
- Uurige MCP voogedastuse integreerimist kasutajaliidese raamistikega (React, Vue jne) kasutajaliidese reaalajas uuendamiseks.
- Järgmisena: [Silumine MCP Inspectoriga](../13-mcp-inspector/README.md).
- Valikuline: [Kasutage Microsoft Foundry Toolkitit](../07-aitk/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->