# Streamable HTTP ja Model Context Protocol (MCP)

Tämä oppitunti perustuu versioon [MCP&#45;määritys 2026&#45;07&#45;28](https://modelcontextprotocol.io/specification/2026-07-28).

**Taso:** Aloittelija&#46; **Arvioitu kesto:** 45–90 minuuttia, käyttöönottoaika pois lukien&#46;
**Esitiedot:** [stdio&#45;siirtotapa](../05-stdio-server/README.md) ja
HTTP&#58;n perusteiden tuntemus&#46;

**Oppimispolku:** [Edellinen&#58; stdio&#45;siirtotapa](../05-stdio-server/README.md) |
[Seuraava&#58; MCP Inspector](../13-mcp-inspector/README.md).

Tällä oppitunnilla tutustutaan Streamable HTTP &#45;virtaustapaan&#46; Paikallisissa esimerkeissä käytetään
HTTP&#58;tä loopback&#45;osoitteessa; etäkäyttöönotto edellyttää HTTPS&#58;ää, asianmukaista valtuutusta
ja verkon hallintaa&#46; Tutustut siirtotapoihin, edistymisilmoituksiin ja
siirtymiseen vanhemmasta HTTP&#43;SSE&#45;siirtotavasta&#46;

## Mitä opit

- Valitse käyttöönottoon joko stdio tai Streamable HTTP&#46;
- Selitä pyyntökohtaisten edistymisilmoitusten toiminta&#46;
- Suorita paikallinen HTTP&#45;esimerkki ja tunnista etäkäyttöönottoon tarvittavat hallintatoimet&#46;

> [!NOTE]
> Mukana toimitetut esimerkkiratkaisut on tehty versiolle **MCP&#45;määritys `2026-07-28`**.
> Nykyiset Streamable HTTP &#45;pyynnöt ovat itsenäisiä
> POST&#45;pyyntöjä, joissa on `MCP-Protocol-Version` ja `Mcp-Method` otsakkeet sekä
> `Mcp-Name` tarvittaessa&#46; Katso
> [MCP&#58;n muutokset&#58; 2026&#45;07&#45;28&#45;määritys](../../01-CoreConcepts/mcp-2026-07-28.md)
> ennen kuin käytät näitä esimerkkejä uudessa toteutuksessa&#46;

## Siirtomekanismit ja virtaus MCP&#58;ssä

Tässä osiossa tarkastellaan MCP&#58;n eri siirtomekanismeja ja niiden roolia reaaliaikaisten asiakas&#45; ja palvelinyhteyksien virtausominaisuuksien mahdollistamisessa&#46;

### Mikä on siirtomekanismi?

Siirtomekanismi määrittää, miten tietoja vaihdetaan asiakkaan ja palvelimen välillä&#46; MCP tukee useita siirtotyyppejä eri ympäristöjen ja vaatimusten tarpeisiin&#58;

- **stdio**: Vakiosyöte/ja vakiotuloste, soveltuu paikallisille komentorivityökaluille&#46; Yksinkertainen, mutta ei sovellu verkko&#45; tai pilvipalveluille&#46;
- **HTTP+SSE**: Vanha etäsiirtotapa, joka on MCP&#58;ssä vanhentunut `2025-03-26`
    ja korvattu Streamable HTTP&#58;llä&#46; Älä käytä sitä uusissa toteutuksissa&#46;
- **Streamable HTTP**: Nykyaikainen HTTP&#45;pohjainen virtauksen siirtotapa, joka tukee ilmoituksia ja skaalautuu paremmin&#46; Suositeltu useimpiin tuotanto&#45; ja pilviympäristöihin&#46;

### Vertailutaulukko

Tutustu alla olevaan vertailutaulukkoon, jotta ymmärrät näiden siirtomekanismien erot&#58;

| Siirtotapa | Tila | Ilmoitukset | Tyypillinen käyttökohde |
|---|---|---|---|
| stdio | Nykyinen | Kyllä | Paikalliset aliprosessit |
| HTTP+SSE | Vanhentunut | Kyllä | Vanhojen etätoteutusten yhteydessä |
| Streamable HTTP | Nykyinen | Kyllä | Etä&#45; ja pilvipalvelimet |

> **Vinkki:** Oikean siirtotavan valinta vaikuttaa suorituskykyyn, skaalautuvuuteen ja käyttökokemukseen&#46; **Streamable HTTP&#58;tä** suositellaan nykyaikaisiin, skaalautuviin ja pilvivalmiisiin sovelluksiin&#46;

Vakiomuotoiset siirtotavat ovat stdio ja Streamable HTTP&#46; HTTP&#43;SSE esiintyy
vain vanhemmissa esimerkeissä&#46;

## Virtaus&#58; käsitteet ja perustelut

Virtauksen peruskäsitteiden ja käyttötarkoitusten ymmärtäminen on olennaista tehokkaiden reaaliaikaisten viestintäjärjestelmien toteuttamisessa&#46;

**Virtaus** on verkkokehityksen tekniikka, jossa tietoja lähetetään ja vastaanotetaan pieninä, hallittavina paloina tai tapahtumien virtana sen sijaan, että odotettaisiin koko vastauksen valmistumista&#46; Tämä on erityisen hyödyllistä seuraavissa tilanteissa&#58;

- Suuret tiedostot tai tietojoukot&#46;
- Reaaliaikaiset päivitykset (esim&#46; keskustelut ja edistymispalkit).
- Pitkään kestävät laskennat, joiden aikana käyttäjälle halutaan antaa tilannetietoja&#46;

Tässä on yleiskatsaus virtaukseen&#58;

- Tieto toimitetaan vähitellen, ei kerralla&#46;
- Asiakas voi käsitellä tietoja niiden saapuessa&#46;
- Vähentää koettua viivettä ja parantaa käyttökokemusta&#46;

### Miksi käyttää virtausta?

Virtauksen käyttöön on seuraavat syyt&#58;

- Käyttäjät saavat palautetta heti, eivät vasta lopuksi
- Mahdollistaa reaaliaikaiset sovellukset ja responsiiviset käyttöliittymät
- Verkko&#45; ja laskentaresurssien tehokkaampi käyttö

### Esimerkki&#58; nykyinen MCP&#45; ja yleinen HTTP&#45;virtaus

Python&#45;esimerkissä käytetään nykyistä MCP&#58;tä&#46; Alla oleva lyhyt Java WebFlux &#45;vertailuesimerkki
on yleistä HTTP&#58;tä, **ei MCP&#45;toteutus**: sen GET&#45;päätepiste
ei toteuta palveluiden etsintää, työkaluja tai pyyntömetatietoja&#46; Täydellisiä ja nykyisiä
Java MCP &#45;toteutuksia varten käytä [palvelin&#45; ja asiakasopasta](solution/java/README.md),
joka raportoi edistymisestä `calculate` työkalukutsun aikana&#46;

#### Python

**Palvelin (Python, virallista MCP HTTP &#45;sovellusta käyttäen):**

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

**Asiakas (Python, virallista MCP&#45;asiakasta käyttäen):**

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

Palvelin lähettää kolme edistymisilmoitusta ennen yhden täydellisen
työkalutuloksen palauttamista&#46; SDK hallitsee POST&#45;vastauksen virtaa ja yhdistää edistymisen
kutsun takaisinkutsuun&#46; Riippuvuutta `requests` tai FastAPIsta ei tarvita&#46;

#### Java

**Palvelin (Java, Spring Bootia ja Server&#45;Sent Events &#45;tapahtumia käyttäen):**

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

**Asiakas (Java, Spring WebFlux WebClientiä käyttäen):**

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

**Java&#45;toteutuksen huomioita:**

- Käyttää Spring Bootin reaktiivista pinoa ja `Flux` virtausta varten
- `ServerSentEvent` tarjoaa rakenteisen tapahtumavirran, jossa on tapahtumatyypit
- `WebClient` ja `bodyToFlux()` mahdollistaa reaktiivisen virran kulutuksen
- `delayElements()` simuloi tapahtumien välistä käsittelyaikaa
- Tapahtumilla voi olla tyypit (`info`, `result`) asiakkaan käsittelyn helpottamiseksi

### Vertailu&#58; perinteinen virtaus ja MCP&#45;virtaus

Perinteisen ja MCP&#45;virtauksen toimintatapojen erot voidaan esittää näin&#58;

| Ominaisuus                | Perinteinen HTTP&#45;virtaus         | MCP&#45;virtaus (Ilmoitukset)      |
|------------------------|-------------------------------|-------------------------------------|
| Päävastaus          | Paloiteltu                       | Yhtenäinen, lopussa                      |
| Edistymispäivitykset       | Lähetetään tietolohkoina           | Lähetetään ilmoituksina               |
| Asiakasvaatimukset    | Virta on käsiteltävä           | Pyyntökohtainen SDK&#58;n edistymisen takaisinkutsu      |
| Käyttötapaus               | Suuret tiedostot, tekoälyn token&#45;virrat | Pyyntökohtainen edistyminen             |

### Suositukset

Valitse yleinen HTTP&#45;päätepiste, kuten Javan `/calculate`
vertailuesimerkki, tai MCP asiakassopimuksen perusteella&#46; Yleinen päätepiste voi sopia
yksinkertaisille tietovirroille; MCP&#58;n edistymisilmoituksilla voidaan raportoida
pitkään kestävien työkalukutsujen tila pitäen lopputulos erillään&#46;

## Virtaus MCP&#58;ssä

MCP&#58;ssä työkalun lopullinen vastaus säilyy täydellisenä JSON&#45;RPC&#45;tuloksena&#46;
Kun pyyntö on käynnissä, sen vastausvirta voi sisältää
`notifications/progress` kyseisen pyynnön edistymistunnisteeseen yhdistettyjä viestejä&#46;

### Näin se toimii

Päätulos lähetetään edelleen yhtenä vastauksena&#46; Käsittelyn aikana voidaan kuitenkin lähettää erillisiä ilmoituksia, jotka päivittävät asiakasta reaaliajassa&#46; Asiakkaan on pystyttävä käsittelemään ja näyttämään nämä ilmoitukset&#46;

### Harjoitus&#58; pyyntökohtaisen edistymisen vastaanotto

Käynnistä [paikallinen Python&#45;palvelin](./solution/python/README.md)&#46; Tämä asiakas
käyttää mukana toimitettua `process_files` työkalua sen sijaan, että olettaisi ulkoisen
isännöidyn palvelun tukevan nykyistä määritystä&#46; Tietoja ei poistu loopback&#45;osoitteesta&#46;

Asenna SDK, kun CPython 3&#46;13&#46;17 ja virtuaaliympäristö ovat käytössä&#58;

```sh
python -m pip install "mcp==2.3.0"
```

Tallenna tämä nimellä `progress_client.py` ja suorita `python progress_client.py`:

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

Saat kolme kasvavaa edistymispäivitystä, joita seuraa koko tiedostotulos&#46;
Skripti tarkistaa `is_error` sillä työkalu voi epäonnistua, vaikka HTTP&#45;pyyntö onnistuu&#46;
Edistyminen liittyy tähän POST&#45;vastaukseen; pysyvää protokollaistuntoa,
erillistä GET&#45;virtaa tai istuntotunnistetta ei tarvita&#46;

## Mikä on ilmoitus?

Mainitsimme ”ilmoituksen”&#46; Mitä se tarkoittaa MCP&#58;n yhteydessä?

Ilmoitus on JSON&#45;RPC&#45;viesti, jolla ei ole `id` eikä se
saa vastausta&#46; MCP käyttää ilmoituksia edistymiseen, peruutukseen ja
muihin yksisuuntaisiin tapahtumiin&#46;

MCP&#58;ssä `2026-07-28` ei ole alustuskättelyä eikä
`notifications/initialized`&#46; SDK lähettää pyyntömetatiedot erikseen
jokaisessa toiminnossa&#46;

JSON&#45;viesti&#45;ilmoitus näyttää tältä&#58;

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

Asiakas antaa edistymistunnisteen käynnistävän pyynnön metatiedoissa&#46;
Käytä SDK&#58;n edistymisen takaisinkutsuja tunnisteiden manuaalisen muodostamisen sijaan&#46;
Edistyminen ei ole pyyntöön kuulumaton kanava, vaan se liittyy aktiiviseen pyyntöön&#46;
Käytä diagnostiikkaan stderr&#45;tulostetta stdio&#45;siirtotavassa tai rakenteista havainnointia, kuten
OpenTelemetryä, älä vanhentunutta protokollan Logging&#45;ominaisuutta&#46;

## Ilmoitusten toteuttaminen MCP&#58;ssä

Ilmoitusten toteuttaminen MCP&#58;ssä edellyttää, että sekä palvelin että asiakas määritetään käsittelemään reaaliaikaisia päivityksiä&#46; Näin sovellus voi antaa käyttäjille välitöntä palautetta pitkään kestävien toimintojen aikana&#46;

### Palvelinpuoli&#58; ilmoitusten lähettäminen

Aloitetaan palvelinpuolelta&#46; MCP&#58;ssä määritellään työkaluja, jotka voivat lähettää ilmoituksia pyyntöjen käsittelyn aikana&#46; Palvelin käyttää kontekstioliota (yleensä `ctx`) viestien lähettämiseen asiakkaalle&#46;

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

Työkalu `process_files` ilmoittaa edistymisestä tiedostoja käsitellessään&#46;
`ctx.report_progress(...)` lähettää `notifications/progress`; siinä ei käytetä
vanhentunutta lokituksen takaisinkutsua&#46;

Pidä HTTP&#45;vastausvirtaus käytössä edistymisen varalta ja anna
`progress_callback` työkalua kutsuttaessa&#46; Mukana toimitettu palvelin käynnistetään näin&#58;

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

Tässä &#46;NET&#45;esimerkissä `ProcessFiles` työkalu on merkitty määritteellä `[McpServerTool]` ja se lähettää asiakkaalle kolme edistymisilmoitusta käsitellessään kutakin tiedostoa&#46; SDK lisää `IProgress<ProgressNotificationValue>` parametrin automaattisesti (sitä ei näy työkalun syöteskeemassa), ja jokainen `progress.Report(...)` kutsu lähettää asiakkaalle `notifications/progress` viestin&#46;

Voit ottaa ilmoitukset käyttöön &#46;NET MCP &#45;palvelimessasi varmistamalla, että käytät Streamable HTTP &#45;siirtotapaa `ModelContextProtocol.AspNetCore` paketista&#58;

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

### Asiakaspuoli&#58; ilmoitusten vastaanottaminen

Asiakkaan on toteutettava viestinkäsittelijä ilmoitusten käsittelyä ja näyttämistä varten niiden saapuessa&#46;

#### Python

&#45;harjoituksen [asiakasohjelmassa](#exercise-consume-request-scoped-progress),
`show_progress` käsitellään kutsun edistymistä&#46; Nimenomainen protokollatason etsintä määrittää
palvelimen ominaisuudet ennen `call_tool`&#45;kutsua; SDK yhdistää päivitykset
käynnistävään pyyntöön&#46;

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

Tässä &#46;NET&#45;esimerkissä asiakas antaa `IProgress<ProgressNotificationValue>`
käsittelijän parametrina kohteelle `CallToolAsync`&#46; SDK liittää pyyntöön edistymistunnisteen
ja reitittää siihen täsmäävät `notifications/progress` viestit käsittelijälle&#46;
Takaisinkutsujen ajoitus voi vaikuttaa tulosteen näkymisajankohtaan&#46; Muiden ilmoitustyyppien
käsittelijän voi rekisteröidä kohteelle `client.RegisterNotificationHandler(...)`.

Streamable HTTP&#58;tä käytettäessä pidä vastausvirtaus käytössä ja anna pyynnölle edistymisen
takaisinkutsu&#46; Myös stdio tukee ilmoituksia&#46;

## Edistymisilmoitukset ja käyttötapaukset

Tässä osiossa selitetään MCP&#58;n edistymisilmoitusten käsite ja merkitys sekä niiden toteuttaminen Streamable HTTP&#58;llä&#46; Mukana on myös käytännön tehtävä, jonka avulla voit vahvistaa osaamistasi&#46;

Edistymisilmoitukset ovat reaaliaikaisia viestejä, joita palvelin lähettää asiakkaalle pitkään kestävien toimintojen aikana&#46; Sen sijaan, että odotettaisiin koko prosessin valmistumista, palvelin pitää asiakkaan ajan tasalla nykyisestä tilasta&#46; Tämä parantaa läpinäkyvyyttä ja käyttökokemusta sekä helpottaa virheiden selvittämistä&#46;

**Esimerkki:**

```text

"Processing document 1/10"
"Processing document 2/10"
...
"Processing complete!"

```

### Edistymisilmoitusten toteuttaminen

Näin voit toteuttaa edistymisilmoitukset MCP&#58;ssä&#58;

- **Palvelimella:** Käytä `ctx.report_progress(progress, total, message)` &#45;toimintoa
  kunkin kohteen käsittelyn yhteydessä ennen lopputuloksen palauttamista&#46;
- **Asiakkaalla:** Toteuta viestinkäsittelijä, joka vastaanottaa ja näyttää ilmoitukset niiden saapuessa&#46; Tämä käsittelijä erottaa ilmoitukset lopputuloksesta&#46;

&#45; [harjoitus](#exercise-consume-request-scoped-progress) sisältää kokonaisen
Python&#45;asiakasohjelman ja linkin sen palvelimeen&#46;

## Tietoturvahuomiot

Tietoturvan tulee olla etusijalla kaikkien palvelinten toteutuksessa, etenkin käytettäessä HTTP&#45;pohjaisia siirtotapoja, kuten MCP&#58;n Streamable HTTP&#58;tä&#46;

Kun MCP&#45;palvelimia toteutetaan HTTP&#45;pohjaisilla siirtotavoilla, tietoturva on ensisijaisen tärkeää&#46; Useita hyökkäyspintoja ja suojausmekanismeja on tarkasteltava huolellisesti&#46;

### Yleiskatsaus

Tietoturva on kriittisen tärkeää, kun MCP&#45;palvelimia tarjotaan HTTP&#58;n kautta&#46; Streamable HTTP tuo mukanaan uusia hyökkäyspintoja ja edellyttää huolellista määritystä&#46;

Tässä on keskeisiä tietoturvahuomioita&#58;

- **Host&#45; ja Origin&#45;otsakkeiden validointi**: Tarkista HTTP&#45;isäntä ja mahdollinen `Origin`
  &#45;otsake siirtotavan vaatimusten mukaisesti DNS&#45;uudelleensidontahyökkäysten torjumiseksi&#46;
  Origin&#45;tarkistukset eivät ole todennuskeino; muut kuin selainasiakkaat voivat jättää otsakkeen pois&#46;
- **Sidonta loopback&#45;osoitteeseen**: Sido paikallisessa kehityksessä palvelu loopback&#45;osoitteeseen,
  kuten `127.0.0.1` julkisen verkkoliittymän sijaan&#46;
- **Todennus**: Toteuta todennus (esim&#46; API&#45;avaimilla tai OAuthilla) tuotantokäyttöönottoja varten&#46;
- **CORS**: Määritä Cross&#45;Origin Resource Sharing &#45;käytäntö (CORS) käyttöoikeuksien rajoittamiseksi&#46;
- **HTTPS**: Salaa liikenne käyttämällä tuotannossa HTTPS&#58;ää&#46;

### Parhaat käytännöt

Seuraavassa on lisäksi parhaita käytäntöjä, joita kannattaa noudattaa MCP&#45;virtauspalvelimen tietoturvaa toteutettaessa&#58;

- Älä koskaan luota saapuviin pyyntöihin validoimatta niitä&#46;
- Valvo käyttöä ja virheitä kirjaamatta tunnistetietoja tai arkaluonteisia syötteitä&#46;
- Päivitä riippuvuudet säännöllisesti tietoturva&#45;aukkojen korjaamiseksi&#46;

### Haasteet

MCP&#45;virtauspalvelinten tietoturvan toteutuksessa kohtaat seuraavia haasteita&#58;

- Tietoturvan ja kehityksen helppouden tasapainottaminen
- Yhteensopivuuden varmistaminen erilaisten asiakasympäristöjen kanssa

## Siirtyminen SSE&#58;stä Streamable HTTP&#58;hen

Jos sovelluksesi käyttävät vanhaa HTTP+SSE-siirtotapaa, siirry käyttämään Streamable
HTTP:tä. Palvelimen lähettämät tapahtumat (SSE) säilyvät vastausmuotona Streamable HTTP:ssä.

### Miksi päivittää?

Käytä etä-MCP-palvelimissa nykyaikaista Streamable HTTP:tä. SSE voi edelleen välittää
edistymistietoja POST-vastauksessa; tämä ei ole syy pitäytyä vanhentuneessa
erillisessä HTTP+SSE-siirtotavassa tai protokollaistunnossa.

### Siirtymisvaiheet

Näin siirryt HTTP+SSE:stä Streamable HTTP:hen:

- **Päivitä palvelin** tilattomaan HTTP-sovellukseen, joka on esitetty versionhallintaan sisällytetyssä ratkaisussa.
- **Kiinnitä asiakas** versioon `2026-07-28` ja hae nimenomaisesti todelliset ominaisuudet.
- **Liitä edistymiskäsittelijä** jokaiseen pitkäkestoiseen työkalukutsuun.
- **Testaa siirtotason sopimus**: pyynnön metatiedot, reititysotsakkeet, täydelliset tulokset,
  tukemattoman version virheet sekä Host-/ja Origin-tarkistukset.

### Yhteensopivuuden ylläpito

Nämä esimerkit hylkäävät vanhan neuvottelun sen sijaan, että siirtyisivät huomaamatta vanhempaan versioon.
Siirrä asiakkaat ja palvelimet yhdessä. Jos erillistä tuotantoympäristön yhteensopivuus-
päätepistettä tarvitaan, eristä se ja dokumentoi sen käytöstä poistaminen; se ei kuulu
näihin nykyisen määrityksen mukaisiin esimerkkeihin.

### Haasteet

Varmista, että käsittelet seuraavat haasteet siirtymisen aikana:

- Varmista, että kaikki asiakkaat päivitetään
- Käsittele ilmoitusten toimitustapojen erot

### Tehtävä: Rakenna oma suoratoistava MCP-sovellus

**Tilanne:**
Rakenna MCP-palvelin ja asiakas, jossa palvelin käsittelee luettelon kohteita (esimerkiksi tiedostoja tai asiakirjoja) ja lähettää ilmoituksen jokaisesta käsittelemästään kohteesta. Asiakkaan tulee näyttää kukin ilmoitus sen saapuessa.

**Vaiheet:**

1. Toteuta palvelintyökalu, joka käsittelee luettelon ja lähettää ilmoituksen jokaisesta kohteesta.
2. Toteuta asiakas, joka näyttää päivitykset kutsukohtaisen edistymiskäsittelijän avulla.
3. Testaa toteutuksesi suorittamalla sekä palvelin että asiakas ja seuraamalla ilmoituksia.

[Ratkaisu](./solution/README.md)

## Yhteenveto

Streamable HTTP lähettää itsenäisiä pyyntöjä ja voi palauttaa edistymis-
ilmoituksia pyynnön käsittelyn aikana. Paikalliset loopback-esimerkit tarvitsevat
lisätietoturvakontrolleja ennen etäkäyttöönottoa.

## Testaa ymmärryksesi

Minne pyyntökohtaiset edistymisilmoitukset saapuvat? Sen pyynnön vastausvirtaan,
joka ne tuotti, ennen lopullista vastausta.

## Lisälukemista ja seuraavat vaiheet

Tässä osiossa on lisäresursseja ja ehdotuksia seuraaviksi vaiheiksi, joiden avulla voit jatkaa tutustumista MCP-suoratoistoon ja laajentaa osaamistasi kehittyneempien sovellusten rakentamisessa.

### Lisälukemista

- [Microsoft: HTTP-vastausvirtojen lukeminen .NETissä](https://learn.microsoft.com/dotnet/fundamentals/networking/http/httpclient#handle-an-http-response)
- [Microsoft: Palvelimen lähettämät tapahtumat (SSE)](https://learn.microsoft.com/azure/application-gateway/for-containers/server-sent-events?tabs=server-sent-events-gateway-api&WT.mc_id=%3Fwt.mc_id%3DMVP_452430)
- [Microsoft: CORS ASP.NET Coressa](https://learn.microsoft.com/aspnet/core/security/cors?view=aspnetcore-8.0&WT.mc_id=%3Fwt.mc_id%3DMVP_452430)
- [Python requests: Suoratoistopyynnöt](https://requests.readthedocs.io/en/latest/user/advanced/#streaming-requests)

### Mitä seuraavaksi?

- Kokeile rakentaa kehittyneempiä MCP-työkaluja, jotka käyttävät suoratoistoa reaaliaikaiseen analytiikkaan, chattiin tai yhteismuokkaukseen.
- Tutustu MCP-suoratoiston integrointiin käyttöliittymäkehyksiin (kuten Reactiin ja Vueen) reaaliaikaisia käyttöliittymäpäivityksiä varten.
- Seuraavaksi: [Virheiden jäljitys MCP Inspectorilla](../13-mcp-inspector/README.md).
- Valinnainen: [Käytä Microsoft Foundry Toolkitia](../07-aitk/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->