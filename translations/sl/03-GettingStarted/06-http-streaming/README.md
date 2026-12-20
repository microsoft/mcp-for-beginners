# Streamable HTTP z Model Context Protocol (MCP)

Ta lekcija obravnava [specifikacijo MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Raven:** Začetna. **Predviden čas:** 45–90 minut, brez časa za namestitev.
**Predpogoj:** [prenos stdio](../05-stdio-server/README.md) in
osnovno poznavanje HTTP.

**Pot:** [Prejšnje: prenos stdio](../05-stdio-server/README.md) |
[Naslednje: MCP Inspector](../13-mcp-inspector/README.md).

V tej lekciji je predstavljeno pretakanje s Streamable HTTP. Lokalni primeri uporabljajo
HTTP prek povratne zanke; oddaljena uvedba zahteva HTTPS ter ustrezno avtorizacijo
in omrežne varnostne ukrepe. Spoznali boste prenose, obvestila o napredku in
prehod s starejšega prenosa HTTP+SSE.

## Kaj se boste naučili

- Izbrati med stdio in Streamable HTTP za uvedbo.
- Pojasniti obvestila o napredku, vezana na zahtevo.
- Zagnati lokalni primer HTTP in prepoznati potrebne varnostne ukrepe za oddaljeno uvedbo.

> [!NOTE]
> Priložene rešitve temeljijo na **specifikaciji MCP `2026-07-28`**.
> Zahteve Streamable HTTP so zdaj samozadostne
> zahteve POST z glavami `MCP-Protocol-Version` in `Mcp-Method` , ter
> `Mcp-Name` po potrebi. Pred uporabo teh primerov v novi implementaciji preberite
> [Kaj je novega v MCP: specifikacija 2026-07-28](../../01-CoreConcepts/mcp-2026-07-28.md)
> .

## Mehanizmi prenosa in pretakanje v MCP

V tem razdelku so predstavljeni različni mehanizmi prenosa, ki so na voljo v MCP, in njihova vloga pri omogočanju pretakanja za sprotno komunikacijo med odjemalci in strežniki.

### Kaj je mehanizem prenosa?

Mehanizem prenosa določa, kako se podatki izmenjujejo med odjemalcem in strežnikom. MCP podpira več vrst prenosov za različna okolja in zahteve:

- **stdio**: standardni vhod/in izhod, primeren za lokalna orodja in orodja CLI. Je preprost, vendar ni primeren za spletna ali oblačna okolja.
- **HTTP+SSE**: Starejši oddaljeni prenos, opuščen v MCP `2025-03-26`
    in nadomeščen s Streamable HTTP. Ne uporabljajte ga za nove implementacije.
- **Streamable HTTP**: Sodoben pretočni prenos na osnovi HTTP, ki podpira obvestila in omogoča boljšo razširljivost. Priporočen je za večino produkcijskih in oblačnih scenarijev.

### Primerjalna tabela

Oglejte si spodnjo primerjalno tabelo, da boste razumeli razlike med temi mehanizmi prenosa:

| Prenos | Stanje | Obvestila | Običajna uporaba |
|---|---|---|---|
| stdio | Trenutni | Da | Lokalni podprocesi |
| HTTP+SSE | Opuščen | Da | Starejše oddaljene implementacije |
| Streamable HTTP | Trenutni | Da | Oddaljeni in oblačni strežniki |

> **Namig:** Izbira ustreznega prenosa vpliva na zmogljivost, razširljivost in uporabniško izkušnjo. **Streamable HTTP** je priporočen za sodobne, razširljive aplikacije, pripravljene na oblak.

Standardna prenosa sta stdio in Streamable HTTP. HTTP+SSE je prisoten le v
starejših primerih.

## Pretakanje: pojmi in razlogi

Razumevanje temeljnih pojmov in razlogov za pretakanje je bistveno za implementacijo učinkovitih sistemov za sprotno komunikacijo.

**Pretakanje** je tehnika omrežnega programiranja, ki omogoča pošiljanje in prejemanje podatkov v majhnih, obvladljivih kosih ali kot zaporedje dogodkov, namesto da bi čakali na pripravo celotnega odziva. To je še posebej uporabno za:

- Velike datoteke ali nabore podatkov.
- Posodobitve v realnem času (npr. klepet, vrstice napredka).
- Dolgotrajne izračune, pri katerih želite uporabnika sproti obveščati.

Tukaj je nekaj pomembnih stvari o pretakanju na splošno:

- Podatki se dostavljajo postopoma, ne vsi naenkrat.
- Odjemalec lahko obdeluje podatke, ko prispejo.
- Zmanjšuje zaznano zakasnitev in izboljšuje uporabniško izkušnjo.

### Zakaj uporabljati pretakanje?

Razlogi za uporabo pretakanja so:

- Uporabniki takoj prejmejo povratne informacije, ne šele na koncu
- Omogoča aplikacije v realnem času in odzivne uporabniške vmesnike
- Učinkovitejša uporaba omrežnih in računalniških virov

### Primer: trenutno pretakanje MCP in splošno pretakanje HTTP

Primer v Pythonu uporablja trenutno različico MCP. Kratka primerjava z Java WebFlux
spodaj prikazuje splošni HTTP, **ne pa implementacije MCP**: njegova končna točka GET
ne implementira odkrivanja, orodij ali metapodatkov zahtev. Za popolne trenutne
implementacije MCP v Javi uporabite [vodnik za strežnik in odjemalca](solution/java/README.md),
, ki poroča o napredku med `calculate` klicem orodja.

#### Python

**Strežnik (Python z uradno aplikacijo MCP HTTP):**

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

**Odjemalec (Python z uradnim odjemalcem MCP):**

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

Strežnik pošlje tri obvestila o napredku, preden vrne en celoten rezultat
orodja. SDK upravlja tok odziva POST in poveže napredek
s povratnim klicem za klic. Odvisnost od `requests` ali FastAPI ni potrebna.

#### Java

**Strežnik (Java s Spring Boot in dogodki, ki jih pošilja strežnik):**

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

**Odjemalec (Java z WebClientom Spring WebFlux):**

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

**Opombe o implementaciji v Javi:**

- Uporablja reaktivni sklad Spring Boot z `Flux` za pretakanje
- `ServerSentEvent` omogoča strukturirano pretakanje dogodkov z vrstami dogodkov
- `WebClient` z `bodyToFlux()` omogoča reaktivno porabo toka
- `delayElements()` simulira čas obdelave med dogodki
- Dogodki so lahko vrste (`info`, `result`) za lažjo obravnavo na strani odjemalca

### Primerjava: klasično pretakanje in pretakanje MCP

Razlike med klasičnim pretakanjem in pretakanjem v MCP lahko prikažemo takole:

| Funkcija                | Klasično pretakanje HTTP         | Pretakanje MCP (Obvestila)      |
|------------------------|-------------------------------|-------------------------------------|
| Glavni odziv          | Po kosih                       | En sam, na koncu                      |
| Posodobitve napredka       | Poslane kot kosi podatkov           | Poslane kot obvestila               |
| Zahteve za odjemalca    | Obdelava toka je obvezna           | Povratni klic napredka SDK-ja za posamezno zahtevo      |
| Primer uporabe               | Velike datoteke, tokovi žetonov AI | Napredek, vezan na zahtevo             |

### Priporočila

Na podlagi pogodbe odjemalca izberite splošno končno točko HTTP, kot je `/calculate`
primerjava v Javi, ali MCP. Splošna končna točka je lahko primerna za
preproste podatkovne tokove; obvestila o napredku MCP pomagajo poročati o stanju
dolgotrajnih klicev orodij, pri čemer končni rezultat ostane ločen.

## Pretakanje v MCP

V MCP končni odziv orodja ostane celoten rezultat JSON-RPC.
Med izvajanjem zahteve lahko njen tok odziva prenaša
`notifications/progress` sporočila, povezana z žetonom napredka te zahteve.

### Kako deluje

Glavni rezultat je še vedno poslan kot en sam odziv. Med obdelavo pa se lahko pošiljajo ločena obvestila in tako sproti posodabljajo odjemalca. Odjemalec mora znati ta obvestila obravnavati in prikazati.

### Vaja: poraba napredka, vezanega na zahtevo

Zaženite [lokalni strežnik Python](./solution/python/README.md). Ta odjemalec
uporablja priloženo `process_files` orodje, namesto da bi predpostavljal, da zunanja
gostovana storitev podpira trenutno specifikacijo. Podatki ne zapustijo povratne zanke.

Ko je CPython 3.13.17 nameščen in je aktivirano navidezno okolje, namestite SDK:

```sh
python -m pip install "mcp==2.3.0"
```

Shranite to kot `progress_client.py` in zaženite `python progress_client.py`:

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

Pričakujte tri naraščajoče posodobitve napredka, ki jim sledi celoten rezultat datoteke.
Skript preveri `is_error` , saj lahko orodje odpove tudi, če je zahteva HTTP uspešna.
Napredek pripada temu odzivu POST; ne potrebujete trajne seje protokola,
samostojnega toka GET ali identifikatorja seje.

## Kaj je obvestilo?

Rekli smo »obvestilo«; kaj to pomeni v kontekstu MCP?

Obvestilo je sporočilo JSON-RPC, ki nima `id` in
ne prejme odziva. MCP uporablja obvestila za napredek, preklic in
druge enosmerne dogodke.

MCP `2026-07-28` nima inicializacijskega rokovanja ali
`notifications/initialized`. SDK pošilja metapodatke zahteve neodvisno
pri vsakem dejanju.

Obvestilo je videti takole kot sporočilo JSON:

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

Odjemalec poda žeton napredka v metapodatkih začetne zahteve.
Uporabljajte povratne klice napredka SDK-ja, namesto da žetone ustvarjate ročno.
Napredek ni zunajpasovni kanal: pripada aktivni zahtevi.
Za diagnostiko uporabite stderr pri stdio ali strukturirano opazljivost, kot je
OpenTelemetry, ne pa opuščene funkcije beleženja protokola.

## Implementacija obvestil v MCP

Za implementacijo obvestil v MCP morate nastaviti tako strežniško kot odjemalsko stran, da obravnavata posodobitve v realnem času. Tako lahko aplikacija uporabnikom zagotavlja takojšnje povratne informacije med dolgotrajnimi operacijami.

### Strežniška stran: pošiljanje obvestil

Začnimo na strežniški strani. V MCP določite orodja, ki lahko med obdelavo zahtev pošiljajo obvestila. Strežnik za pošiljanje sporočil odjemalcu uporablja objekt konteksta (običajno `ctx`) .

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

Orodje `process_files` med obdelavo datotek poroča o napredku.
`ctx.report_progress(...)` pošilja `notifications/progress`; ne uporablja
opuščenega povratnega klica za beleženje.

Za napredek pustite pretakanje odziva HTTP omogočeno in pri klicu orodja
`progress_callback` podajte. Priloženi strežnik zaženete takole:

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

V tem primeru .NET je orodje `ProcessFiles` označeno z atributom `[McpServerTool]` in med obdelavo vsake datoteke odjemalcu pošlje tri obvestila o napredku. SDK samodejno vstavi parameter `IProgress<ProgressNotificationValue>` samodejno (v shemi vhodnih podatkov orodja ni prikazan), vsak `progress.Report(...)` klic pa odjemalcu pošlje sporočilo `notifications/progress` .

Če želite v strežniku MCP .NET omogočiti obvestila, uporabite prenos Streamable HTTP iz paketa `ModelContextProtocol.AspNetCore` :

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

### Odjemalska stran: prejemanje obvestil

Odjemalec mora implementirati obravnavalnik sporočil, ki obvestila obdela in prikaže, ko prispejo.

#### Python

V [odjemalcu za vajo](#exercise-consume-request-scoped-progress),
`show_progress` obravnava napredek klica. Izrecno odkrivanje prek vodila namesti zmožnosti
strežnika pred `call_tool`; SDK posodobitve poveže
z začetno zahtevo.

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

V tem primeru .NET odjemalec poda `IProgress<ProgressNotificationValue>`
obravnavalnik v `CallToolAsync`. SDK zahtevi doda žeton napredka
in ustrezna sporočila `notifications/progress` posreduje temu obravnavalniku.
Načrtovanje povratnih klicev lahko vpliva na to, kdaj se izpišejo podatki. Za druge vrste obvestil
lahko registrirate obravnavalnik z `client.RegisterNotificationHandler(...)`.

Pri Streamable HTTP pustite pretakanje odziva omogočeno in zahtevi dodajte
povratni klic za napredek. Obvestila podpira tudi stdio.

## Obvestila o napredku in scenariji

V tem razdelku so pojasnjeni pojem obvestil o napredku v MCP, njihov pomen in način implementacije s Streamable HTTP. Našli boste tudi praktično nalogo za utrditev znanja.

Obvestila o napredku so sporočila v realnem času, ki jih strežnik pošilja odjemalcu med dolgotrajnimi operacijami. Namesto da bi čakal na zaključek celotnega postopka, strežnik odjemalca sproti obvešča o trenutnem stanju. To izboljša preglednost in uporabniško izkušnjo ter olajša odpravljanje napak.

**Primer:**

```text

"Processing document 1/10"
"Processing document 2/10"
...
"Processing complete!"

```

### Kako implementirati obvestila o napredku

Obvestila o napredku v MCP lahko implementirate takole:

- **Na strežniku:** Uporabite `ctx.report_progress(progress, total, message)` za vsak
  obdelan element, preden vrnete končni rezultat.
- **Na odjemalcu:** Implementirajte obravnavalnik sporočil, ki posluša obvestila in jih prikazuje ob prejemu. Ta obravnavalnik razlikuje med obvestili in končnim rezultatom.

Vaja [vključuje](#exercise-consume-request-scoped-progress) celoten odjemalec Python in povezavo do njegovega strežnika.
Do strežnika je na voljo povezava.

## Varnostni vidiki

Varnost mora biti najpomembnejša pri implementaciji katerega koli strežnika, zlasti pri uporabi prenosov na osnovi HTTP, kot je Streamable HTTP v MCP.

Pri implementaciji strežnikov MCP s prenosi na osnovi HTTP je varnost ključnega pomena, zato je treba skrbno upoštevati različne vektorje napadov in zaščitne mehanizme.

### Pregled

Varnost je ključna pri izpostavitvi strežnikov MCP prek HTTP. Streamable HTTP uvaja nova področja napada in zahteva skrbno konfiguracijo.

Tukaj je nekaj ključnih varnostnih vidikov:

- **Preverjanje gostitelja in izvora**: Preverite gostitelja HTTP in vse glave `Origin`
  v skladu z zahtevami prenosa, da se zaščitite pred prevezavo DNS.
  Preverjanje izvora ni preverjanje pristnosti; odjemalci, ki niso brskalniki, lahko glavo izpustijo.
- **Vezava na povratno zanko**: Za lokalni razvoj se vežite na naslov povratne zanke,
  kot je `127.0.0.1` namesto na javni vmesnik.
- **Preverjanje pristnosti**: Implementirajte preverjanje pristnosti (npr. s ključi API ali OAuth) za produkcijske uvedbe.
- **CORS**: Konfigurirajte deljenje virov med izvori (CORS) s pravilniki, ki omejujejo dostop.
- **HTTPS**: V produkciji uporabite HTTPS za šifriranje prometa.

### Dobre prakse

Poleg tega upoštevajte naslednje dobre prakse pri zagotavljanju varnosti strežnika MCP za pretakanje:

- Nikoli ne zaupajte dohodnim zahtevam brez preverjanja.
- Spremljajte dostop in napake, ne da bi beležili poverilnice ali občutljive vnose.
- Redno posodabljajte odvisnosti, da odpravite varnostne ranljivosti.

### Izzivi

Pri zagotavljanju varnosti strežnikov MCP za pretakanje se boste srečali z naslednjimi izzivi:

- Usklajevanje varnosti in enostavnosti razvoja
- Zagotavljanje združljivosti z različnimi okolji odjemalcev

## Prehod s SSE na Streamable HTTP

Za aplikacije, ki uporabljajo podedovani prenos HTTP+SSE, preidite na Streamable
HTTP. Dogodki, ki jih pošlje strežnik (SSE) ostajajo oblika odgovora v okviru Streamable HTTP.

### Zakaj nadgraditi?

Za oddaljene strežnike MCP uporabite sodobni Streamable HTTP. SSE lahko še vedno kodira
napredek v odgovoru POST; to ni razlog za ohranitev opuščenega
samostojnega prenosa HTTP+SSE ali seje protokola.

### Koraki za prehod

Tako preidete s HTTP+SSE na Streamable HTTP:

- **Posodobite strežnik** na aplikacijo HTTP brez stanja, prikazano v rešitvi v repozitoriju.
- **Določite različico odjemalca** na `2026-07-28` in izrecno odkrijte dejanske zmožnosti.
- **Dodajte povratni klic za napredek** vsakemu dolgotrajnemu klicu orodja.
- **Preizkusite pogodbo prenosa**: metapodatke zahteve, glave za usmerjanje, celotne rezultate,
  nepodprte različice ter preverjanja glave Host in/glave Origin.

### Ohranjanje združljivosti

Ti vzorci zavrnejo podedovano dogovarjanje o različici, namesto da bi neopazno prešli na starejšo različico.
Odjemalce in strežnike posodobite hkrati. Če je potrebna ločena produkcijska
končna točka za združljivost, jo izolirajte in dokumentirajte, kdaj bo ukinjena; ni del
teh vzorcev, ki sledijo trenutni specifikaciji.

### Izzivi

Med prehodom poskrbite za naslednje izzive:

- Poskrbite za posodobitev vseh odjemalcev
- Obravnavajte razlike pri dostavi obvestil

### Naloga: izdelajte lastno aplikacijo MCP s pretakanjem

**Scenarij:**
Izdelajte strežnik in odjemalca MCP, pri čemer strežnik obdeluje seznam elementov (npr. datotek ali dokumentov) in pošlje obvestilo za vsak obdelani element. Odjemalec naj prikaže vsako obvestilo, ko prispe.

**Koraki:**

1. Izvedite orodje strežnika, ki obdela seznam in pošlje obvestilo za vsak element.
2. Izvedite odjemalca s povratnim klicem za napredek pri vsakem klicu, ki prikazuje posodobitve.
3. Preizkusite svojo izvedbo tako, da zaženete strežnik in odjemalca ter opazujete obvestila.

[Rešitev](./solution/README.md)

## Povzetek

Streamable HTTP pošilja samozadostne zahteve in lahko med izvajanjem zahteve vrača obvestila o napredku.
Primeri lokalne povratne zanke potrebujejo
dodatne varnostne ukrepe pred uvedbo v oddaljenem okolju.

## Preverite svoje razumevanje

Kam prispejo obvestila o napredku, vezana na zahtevo? V tok odgovora
za zahtevo, ki jih je sprožila, in sicer pred končnim odgovorom.

## Dodatno branje in naslednji koraki

Za nadaljevanje raziskovanja pretakanja MCP in širjenje znanja ta razdelek ponuja dodatne vire ter predloge za naslednje korake pri izdelavi naprednejših aplikacij.

### Dodatno branje

- [Microsoft: Branje tokov odgovorov HTTP v .NET](https://learn.microsoft.com/dotnet/fundamentals/networking/http/httpclient#handle-an-http-response)
- [Microsoft: Dogodki, poslani s strežnika (SSE)](https://learn.microsoft.com/azure/application-gateway/for-containers/server-sent-events?tabs=server-sent-events-gateway-api&WT.mc_id=%3Fwt.mc_id%3DMVP_452430)
- [Microsoft: CORS v ASP.NET Core](https://learn.microsoft.com/aspnet/core/security/cors?view=aspnetcore-8.0&WT.mc_id=%3Fwt.mc_id%3DMVP_452430)
- [Python requests: Zahteve s pretakanjem](https://requests.readthedocs.io/en/latest/user/advanced/#streaming-requests)

### Kaj sledi?

- Poskusite izdelati naprednejša orodja MCP, ki uporabljajo pretakanje za sprotno analitiko, klepet ali sodelovalno urejanje.
- Raziščite povezovanje pretakanja MCP z ogrodji za uporabniški vmesnik (React, Vue itd.) za sprotno posodabljanje uporabniškega vmesnika.
- Naprej: [Odpravljanje napak z MCP Inspector](../13-mcp-inspector/README.md).
- Izbirno: [Uporabite Microsoft Foundry Toolkit](../07-aitk/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->