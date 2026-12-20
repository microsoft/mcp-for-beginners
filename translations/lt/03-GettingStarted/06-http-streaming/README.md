# Streamable HTTP su Model Context Protocol (MCP)

Ši pamoka skirta [MCP specifikacijai 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Lygis:** Pradedantiesiems. **Numatoma trukmė:** 45–90 minučių, neįskaitant paruošimo.
**Būtinos žinios:** [stdio transportas](../05-stdio-server/README.md) ir
pagrindinės HTTP žinios.

**Mokymosi kelias:** [Ankstesnė: stdio transportas](../05-stdio-server/README.md) |
[Kita: MCP Inspector](../13-mcp-inspector/README.md).

Šioje pamokoje pristatomas srautinis perdavimas naudojant Streamable HTTP. Vietiniuose pavyzdžiuose naudojamas
HTTP per loopback sąsają; nuotoliniam diegimui reikia HTTPS, tinkamo autorizavimo
ir tinklo valdiklių. Susipažinsite su transportais, eigos pranešimais ir
perėjimu nuo senesnio HTTP+SSE transporto.

## Ko išmoksite

- Pasirinkti diegimui tinkamą stdio arba Streamable HTTP transportą.
- Paaiškinti užklausai skirtus eigos pranešimus.
- Paleisti vietinį HTTP pavyzdį ir nustatyti, kokių valdiklių reikia nuotoliniam diegimui.

> [!NOTE]
> Įtraukti sprendimai pritaikyti **MCP specifikacijai `2026-07-28`**.
> Dabartinės Streamable HTTP užklausos yra savarankiškos
> POST užklausos su `MCP-Protocol-Version` ir `Mcp-Method` antraštėmis, taip pat
> `Mcp-Name` kai to reikia. Žr.
> [Kas pasikeitė MCP: 2026-07-28 specifikacija](../../01-CoreConcepts/mcp-2026-07-28.md)
> prieš naudodami šiuos pavyzdžius naujame įgyvendinime.

## MCP transporto mechanizmai ir srautinis perdavimas

Šiame skyriuje nagrinėjami įvairūs MCP prieinami transporto mechanizmai ir jų vaidmuo užtikrinant srautinio perdavimo galimybes, reikalingas realiojo laiko ryšiui tarp klientų ir serverių.

### Kas yra transporto mechanizmas?

Transporto mechanizmas apibrėžia, kaip keičiamasi duomenimis tarp kliento ir serverio. MCP palaiko kelių tipų transportą, pritaikytą skirtingoms aplinkoms ir poreikiams:

- **stdio**: Standartinė įvestis/ir išvestis, tinkama vietiniams ir CLI įrankiams. Paprasta, bet netinka žiniatinklio ar debesijos aplinkoms.
- **HTTP+SSE**: Senas nuotolinis transportas, MCP nebepalaikomas `2025-03-26`
    ir pakeistas Streamable HTTP. Nenaudokite jo naujuose įgyvendinimuose.
- **Streamable HTTP**: Šiuolaikinis HTTP pagrindu veikiantis srautinio perdavimo transportas, palaikantis pranešimus ir geriau keičiantis apkrovai. Rekomenduojamas daugumai gamybinių ir debesijos scenarijų.

### Palyginimo lentelė

Peržiūrėkite toliau pateiktą palyginimo lentelę, kad suprastumėte šių transporto mechanizmų skirtumus:

| Transportas | Būsena | Pranešimai | Įprastas naudojimas |
|---|---|---|---|
| stdio | Dabartinis | Taip | Vietiniai antriniai procesai |
| HTTP+SSE | Nebepalaikomas | Taip | Seni nuotoliniai įgyvendinimai |
| Streamable HTTP | Dabartinis | Taip | Nuotoliniai ir debesijos serveriai |

> **Patarimas:** Tinkamo transporto pasirinkimas turi įtakos našumui, masteliui ir naudotojo patirčiai. **Streamable HTTP** rekomenduojamas šiuolaikinėms, lengvai plečiamoms ir debesijai paruoštoms programoms.

Standartiniai transportai yra stdio ir Streamable HTTP. HTTP+SSE pateikiamas tik
senesniuose pavyzdžiuose.

## Srautinis perdavimas: sąvokos ir priežastys

Norint kurti veiksmingas realiojo laiko ryšio sistemas, būtina suprasti pagrindines srautinio perdavimo sąvokas ir jo naudojimo priežastis.

**Srautinis perdavimas** yra tinklo programavimo būdas, leidžiantis siųsti ir gauti duomenis mažomis, lengvai valdomomis dalimis arba įvykių seka, užuot laukus, kol bus paruoštas visas atsakymas. Tai ypač naudinga:

- Dideliems failams ar duomenų rinkiniams.
- Realausio laiko naujinimams (pvz., pokalbiams, eigos juostoms).
- Ilgai trunkantiems skaičiavimams, kai norite informuoti naudotoją apie eigą.

Štai ką verta žinoti apie srautinį perdavimą apskritai:

- Duomenys pateikiami palaipsniui, o ne visi iš karto.
- Klientas gali apdoroti duomenis jiems atkeliaujant.
- Sumažėja juntama delsa ir pagerėja naudotojo patirtis.

### Kodėl verta naudoti srautinį perdavimą?

Srautinį perdavimą verta naudoti dėl šių priežasčių:

- Naudotojai iškart gauna grįžtamąjį ryšį, o ne tik pabaigoje
- Tai leidžia kurti realiojo laiko programas ir interaktyvias naudotojo sąsajas
- Efektyviau naudojami tinklo ir skaičiavimo ištekliai

### Pavyzdys: dabartinis MCP ir bendrasis HTTP srautinis perdavimas

Python pavyzdyje naudojamas dabartinis MCP. Toliau pateiktas trumpas Java WebFlux palyginimas
yra bendrojo HTTP pavyzdys, **o ne MCP įgyvendinimas**: jo GET galinis taškas
neįgyvendina aptikimo, įrankių ar užklausos metaduomenų. Išsamių dabartinių
Java MCP įgyvendinimų ieškokite [serverio ir kliento vadove](solution/java/README.md),
kuris praneša apie eigą įrankio `calculate` iškvietimo metu.

#### Python

**Serveris (Python, naudojant oficialią MCP HTTP programą):**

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

**Klientas (Python, naudojant oficialų MCP klientą):**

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

Serveris išsiunčia tris eigos pranešimus, o tada grąžina vieną išsamų
įrankio rezultatą. SDK tvarko POST atsakymo srautą ir susieja eigos pranešimus
su iškvietimo grįžtamojo ryšio funkcija. Nereikia `requests` arba FastAPI priklausomybės.

#### Java

**Serveris (Java, naudojant Spring Boot ir Server-Sent Events):**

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

**Klientas (Java, naudojant Spring WebFlux WebClient):**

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

**Java įgyvendinimo pastabos:**

- Naudojamas Spring Boot reaktyvusis stekas su `Flux` srautiniam perdavimui
- `ServerSentEvent` užtikrina struktūruotą įvykių srautą su įvykių tipais
- `WebClient` su `bodyToFlux()` leidžia reaktyviai vartoti srautą
- `delayElements()` imituoja apdorojimo trukmę tarp įvykių
- Įvykiai gali būti tipų (`info`, `result`) kad klientas galėtų juos geriau apdoroti

### Palyginimas: įprastas ir MCP srautinis perdavimas

Skirtumus tarp įprasto srautinio perdavimo ir MCP veikimo galima pavaizduoti taip:

| Savybė                | Įprastas HTTP srautinis perdavimas         | MCP srautinis perdavimas (Pranešimai)      |
|------------------------|-------------------------------|-------------------------------------|
| Pagrindinis atsakymas          | Dalinamas į dalis                       | Vienas, pabaigoje                      |
| Eigos naujinimai       | Siunčiami duomenų dalimis           | Siunčiami kaip pranešimai               |
| Kliento reikalavimai    | Turi apdoroti srautą           | SDK eigos grįžtamojo ryšio funkcija kiekvienam iškvietimui      |
| Naudojimo atvejis               | Dideli failai, AI žetonų srautai | Užklausai skirta eiga             |

### Rekomendacijos

Pasirinkite bendrąjį HTTP galinį tašką, pavyzdžiui, Java `/calculate`
palyginimo pavyzdyje, arba MCP, atsižvelgdami į kliento sutartį. Bendrasis galinis taškas gali tikti
paprastiems duomenų srautams; MCP eigos pranešimai padeda pranešti apie
ilgai trunkančių įrankio iškvietimų būseną, o galutinis rezultatas pateikiamas atskirai.

## Srautinis perdavimas MCP

MCP galutinis įrankio atsakymas tebėra visas JSON-RPC rezultatas.
Kol vykdoma užklausa, jos atsakymo sraute gali būti pranešimų, susietų
`notifications/progress` su tos užklausos eigos žetonu.

### Kaip tai veikia

Pagrindinis rezultatas vis tiek siunčiamas kaip vienas atsakymas. Tačiau apdorojimo metu galima siųsti atskirus pranešimus ir taip realiuoju laiku atnaujinti klientą. Klientas turi gebėti apdoroti ir rodyti šiuos pranešimus.

### Praktinė užduotis: gauti užklausai skirtos eigos pranešimus

Paleiskite [vietinį Python serverį](./solution/python/README.md). Šis klientas
naudoja įtrauktą `process_files` įrankį, o ne daro prielaidą, kad išorinė
priglobta paslauga palaiko dabartinę specifikaciją. Duomenys neišeina už loopback sąsajos.

Suaktyvinę virtualiąją aplinką ir naudodami CPython 3.13.17, įdiekite SDK:

```sh
python -m pip install "mcp==2.3.0"
```

Išsaugokite tai kaip `progress_client.py` ir paleiskite `python progress_client.py`:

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

Tikėkitės trijų didėjančių eigos naujinimų, o po jų – viso failo rezultato.
Skriptas patikrina `is_error` nes įrankis gali nepavykti net ir tada, kai HTTP užklausa pavyksta.
Eigos pranešimai priklauso šiam POST atsakymui; nereikia nuolatinės protokolo sesijos,
atskiro GET srauto ar sesijos identifikatoriaus.

## Kas yra pranešimas?

Sakėme „pranešimas“. Ką tai reiškia MCP kontekste?

Pranešimas yra JSON-RPC pranešimas, kuris neturi `id` ir į kurį
neatsakoma. MCP naudoja pranešimus eigai, atšaukimui ir
kitiems vienkrypčiams įvykiams.

MCP `2026-07-28` neturi inicializavimo patvirtinimo apsikeitimo ar
`notifications/initialized`. SDK savarankiškai siunčia užklausos metaduomenis
per kiekvieną operaciją.

Pranešimas JSON formatu atrodo taip:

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

Klientas inicijuojančios užklausos metaduomenyse pateikia eigos žetoną.
Žetonus kurkite ne rankiniu būdu, o naudokite SDK eigos grįžtamojo ryšio funkcijas.
Eiga nėra atskiras kanalas: ji priklauso aktyviai užklausai.
Diagnostikai naudokite stderr su stdio arba struktūruotą stebėseną, pavyzdžiui,
OpenTelemetry, o ne nebepalaikomą protokolo Logging funkciją.

## Pranešimų įgyvendinimas MCP

Norėdami MCP įgyvendinti pranešimus, turite paruošti ir serverio, ir kliento dalis, kad jos galėtų apdoroti naujinimus realiuoju laiku. Taip programa galės iškart pateikti naudotojams grįžtamąjį ryšį ilgai trunkančių operacijų metu.

### Serverio pusė: pranešimų siuntimas

Pradėkime nuo serverio pusės. MCP apibrėžiate įrankius, kurie apdorodami užklausas gali siųsti pranešimus. Serveris naudoja konteksto objektą (paprastai `ctx`) pranešimams klientui siųsti.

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

Įrankis `process_files` apdorodamas failus praneša apie eigą.
`ctx.report_progress(...)` siunčia `notifications/progress`; nenaudojamas
nebepalaikomas registravimo grįžtamojo ryšio mechanizmas.

Palikite įjungtą HTTP atsakymo srautinį perdavimą, kad būtų galima siųsti eigos pranešimus, ir pateikite
`progress_callback` iškviesdami įrankį. Įtrauktas serveris paleidžiamas taip:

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

Šiame .NET pavyzdyje `ProcessFiles` įrankis pažymėtas atributu `[McpServerTool]` ir apdorodamas kiekvieną failą siunčia klientui tris eigos pranešimus. SDK automatiškai įterpia `IProgress<ProgressNotificationValue>` parametrą (jis nerodomas įrankio įvesties schemoje), o kiekvienas `progress.Report(...)` iškvietimas klientui siunčia `notifications/progress` pranešimą.

Norėdami įjungti pranešimus .NET MCP serveryje, įsitikinkite, kad naudojate Streamable HTTP transportą iš `ModelContextProtocol.AspNetCore` paketo:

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

### Kliento pusė: pranešimų gavimas

Klientas turi įgyvendinti pranešimų apdorojimo priemonę, kad apdorotų ir rodytų gaunamus pranešimus.

#### Python

Praktinės užduoties [kliente](#exercise-consume-request-scoped-progress),
`show_progress` apdorojama iškvietimo eiga. Aiškus aptikimas per protokolą įdiegia
serverio galimybes prieš `call_tool`; SDK susieja naujinimus su
inicijuojančia užklausa.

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

Šiame .NET pavyzdyje klientas perduoda `IProgress<ProgressNotificationValue>`
apdorojimo priemonę į `CallToolAsync`. SDK prie užklausos prideda eigos žetoną
ir nukreipia atitinkamus `notifications/progress` pranešimus šiai apdorojimo priemonei.
Atgalinio iškvietimo planavimas gali turėti įtakos tam, kada pateikiama išvestis. Kitų tipų pranešimams
galite užregistruoti apdorojimo priemonę naudodami `client.RegisterNotificationHandler(...)`.

Naudodami Streamable HTTP palikite įjungtą atsakymo srautinį perdavimą ir užklausai pateikite eigos
grįžtamojo ryšio funkciją. Pranešimus palaiko ir stdio.

## Eigos pranešimai ir scenarijai

Šiame skyriuje paaiškinama eigos pranešimų MCP sąvoka, jų svarba ir įgyvendinimas naudojant Streamable HTTP. Taip pat rasite praktinę užduotį, padėsiančią įtvirtinti žinias.

Eigos pranešimai yra realiuoju laiku iš serverio klientui siunčiami pranešimai ilgai trunkančių operacijų metu. Užuot laukęs, kol visas procesas baigsis, serveris nuolat informuoja klientą apie dabartinę būseną. Tai didina skaidrumą, gerina naudotojo patirtį ir palengvina derinimą.

**Pavyzdys:**

```text

"Processing document 1/10"
"Processing document 2/10"
...
"Processing complete!"

```

### Kaip įgyvendinti eigos pranešimus

Štai kaip MCP galite įgyvendinti eigos pranešimus:

- **Serveryje:** Naudokite `ctx.report_progress(progress, total, message)` kol
  apdorojamas kiekvienas elementas, prieš grąžindami galutinį rezultatą.
- **Kliente:** Įgyvendinkite pranešimų apdorojimo priemonę, kuri klausosi pranešimų ir juos rodo, kai tik jie gaunami. Ši priemonė atskiria pranešimus nuo galutinio rezultato.

Praktinės užduoties [pavyzdyje](#exercise-consume-request-scoped-progress) pateikiamas visas
Python klientas ir nuoroda į jo serverį.

## Saugumo aspektai

Saugumas turi būti svarbiausias prioritetas kuriant bet kurį serverį, ypač naudojant HTTP pagrįstus transportus, tokius kaip MCP Streamable HTTP.

Kuriant MCP serverius su HTTP pagrįstais transportais, saugumas tampa itin svarbus: būtina atidžiai įvertinti įvairius atakų vektorius ir apsaugos priemones.

### Apžvalga

Saugumas itin svarbus, kai MCP serveriai pasiekiami per HTTP. Streamable HTTP sukuria naujų atakos paviršių, todėl būtina kruopščiai sukonfigūruoti sistemą.

Štai keli svarbūs saugumo aspektai:

- **Host ir Origin tikrinimas**: Patikrinkite HTTP host ir bet kurią `Origin`
  antraštę, kaip reikalaujama transporto specifikacijoje, kad apsisaugotumėte nuo DNS perrišimo atakų.
  Origin tikrinimas nėra autentifikavimas; ne naršyklės klientai gali antraštės nesiųsti.
- **Susiejimas su loopback sąsaja**: Vietinio kūrimo metu susiekite su loopback adresu,
  pavyzdžiui, `127.0.0.1` o ne su vieša sąsaja.
- **Autentifikavimas**: Įgyvendinkite autentifikavimą (pvz., API raktus ar OAuth) gamybinėse aplinkose.
- **CORS**: Sukonfigūruokite kryžminio šaltinio išteklių bendrinimo (CORS) taisykles, kad apribotumėte prieigą.
- **HTTPS**: Gamybinėje aplinkoje naudokite HTTPS srautui šifruoti.

### Geroji praktika

Be to, įgyvendindami saugumo priemones MCP srautinio perdavimo serveryje, laikykitės šios gerosios praktikos:

- Niekada nepasitikėkite gaunamomis užklausomis jų nepatikrinę.
- Stebėkite prieigą ir klaidas, bet nefiksuokite prisijungimo duomenų ar jautrios įvesties.
- Reguliariai atnaujinkite priklausomybes, kad pašalintumėte saugumo spragas.

### Iššūkiai

Įgyvendindami saugumą MCP srautinio perdavimo serveriuose susidursite su šiais iššūkiais:

- Saugumo ir kūrimo paprastumo pusiausvyra
- Suderinamumo su įvairiomis klientų aplinkomis užtikrinimas

## Perėjimas nuo SSE prie Streamable HTTP

Programoms, naudojančioms senąjį HTTP+SSE transportą, pereikite prie „Streamable
HTTP“. Serverio siunčiami įvykiai (SSE) lieka „Streamable HTTP“ atsakymo formatu.

### Kodėl verta atnaujinti?

Nuotoliniams MCP serveriams naudokite šiuolaikinį „Streamable HTTP“. SSE vis dar gali perduoti
eigos pranešimus POST atsakyme; tai nėra priežastis palikti nebenaudojamą
atskirą HTTP+SSE transportą ar protokolo seansą.

### Perėjimo veiksmai

Štai kaip pereiti nuo HTTP+SSE prie „Streamable HTTP“:

- **Atnaujinkite serverį** ir naudokite būsenos neišsaugančią HTTP programą, pateiktą sprendimo saugykloje.
- **Užfiksuokite kliento versiją** ties `2026-07-28` ir aiškiai aptikite tikrąsias galimybes.
- **Pridėkite eigos atgalinio iškvietimo funkciją** prie kiekvieno ilgai trunkančio įrankio iškvietimo.
- **Patikrinkite duomenų perdavimo sutartį**: užklausų metaduomenis, maršrutizavimo antraštes, užbaigtus rezultatus,
  nepalaikomos versijos klaidas ir Host/Origin patikras.

### Suderinamumo palaikymas

Šie pavyzdžiai atmeta senąjį suderinimo būdą, o ne tyliai grįžta prie ankstesnės versijos.
Atnaujinkite klientus ir serverius kartu. Jei reikia atskiro gamybinės aplinkos suderinamumo
galinio punkto, atskirkite jį ir dokumentuokite, kada jis bus pašalintas; jis nėra
šių pavyzdžių, atitinkančių dabartinę specifikaciją, dalis.

### Iššūkiai

Pereidami prie naujos versijos būtinai išspręskite šiuos iššūkius:

- Užtikrinti, kad būtų atnaujinti visi klientai
- Atsižvelgti į pranešimų pristatymo skirtumus

### Užduotis: sukurkite savo srautinio MCP programą

**Scenarijus:**
Sukurkite MCP serverį ir klientą, kuriame serveris apdoroja elementų sąrašą (pvz., failus ar dokumentus) ir siunčia pranešimą apie kiekvieną apdorotą elementą. Klientas turėtų rodyti kiekvieną pranešimą, kai tik jis gaunamas.

**Veiksmai:**

1. Įgyvendinkite serverio įrankį, kuris apdoroja sąrašą ir siunčia pranešimus apie kiekvieną elementą.
2. Įgyvendinkite klientą, kuriame kiekvienam iškvietimui skirta eigos atgalinio iškvietimo funkcija rodo atnaujinimus.
3. Išbandykite savo įgyvendinimą paleisdami serverį ir klientą bei stebėdami pranešimus.

[Sprendimas](./solution/README.md)

## Santrauka

„Streamable HTTP“ siunčia savarankiškas užklausas ir gali pateikti eigos
pranešimus, kol vykdoma užklausa. Vietinio grįžtamojo ryšio pavyzdžiams reikia
papildomų saugumo priemonių prieš juos diegiant nuotoliniu būdu.

## Pasitikrinkite, ką išmokote

Kur gaunami su užklausa susieti eigos pranešimai? Atsakymo sraute
tos užklausos, dėl kurios jie buvo sukurti, prieš galutinį atsakymą.

## Papildoma literatūra ir tolesni veiksmai

Norint tęsti pažintį su MCP srautiniu perdavimu ir plėsti žinias, šiame skyriuje pateikiami papildomi ištekliai ir siūlomi tolesni veiksmai, padėsiantys kurti pažangesnes programas.

### Papildoma literatūra

- [„Microsoft“: HTTP atsakymų srautų skaitymas .NET](https://learn.microsoft.com/dotnet/fundamentals/networking/http/httpclient#handle-an-http-response)
- [„Microsoft“: serverio siunčiami įvykiai (SSE)](https://learn.microsoft.com/azure/application-gateway/for-containers/server-sent-events?tabs=server-sent-events-gateway-api&WT.mc_id=%3Fwt.mc_id%3DMVP_452430)
- [„Microsoft“: CORS sistemoje ASP.NET Core](https://learn.microsoft.com/aspnet/core/security/cors?view=aspnetcore-8.0&WT.mc_id=%3Fwt.mc_id%3DMVP_452430)
- [Python requests: srautinių užklausų siuntimas](https://requests.readthedocs.io/en/latest/user/advanced/#streaming-requests)

### Kas toliau?

- Išbandykite kurti pažangesnius MCP įrankius, kurie naudoja srautinį perdavimą realiojo laiko analizei, pokalbiams ar bendram redagavimui.
- Išbandykite MCP srautinio perdavimo integravimą su sąsajos karkasais (React, Vue ir kt.) tiesioginiams naudotojo sąsajos atnaujinimams.
- Toliau: [Derinimas naudojant MCP Inspector](../13-mcp-inspector/README.md).
- Pasirinktinai: [Naudokite „Microsoft Foundry Toolkit“](../07-aitk/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->