# Streamable HTTP s protokolom Model Context Protocol (MCP)

Ova je lekcija namijenjena [specifikaciji MCP-a 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Razina:** Početna. **Procijenjeno trajanje:** 45–90 minuta, ne uključujući postavljanje.
**Preduvjet:** [prijenos stdio](../05-stdio-server/README.md) i
osnovno poznavanje HTTP-a.

**Put:** [Prethodno: prijenos stdio](../05-stdio-server/README.md) |
[Sljedeće: MCP Inspector](../13-mcp-inspector/README.md).

Ova lekcija uvodi strujanje putem Streamable HTTP-a. Lokalni primjeri koriste
HTTP preko loopback sučelja; za udaljenu implementaciju potrebni su HTTPS te odgovarajuća autorizacija
i mrežne kontrole. Istražit ćete prijenose, obavijesti o napretku i
migraciju sa starijeg prijenosa HTTP+SSE.

## Što ćete naučiti

- Odabrati između prijenosa stdio i Streamable HTTP za implementaciju.
- Objasniti obavijesti o napretku vezane uz zahtjev.
- Pokrenuti lokalni primjer HTTP-a i prepoznati kontrole potrebne za udaljenu implementaciju.

> [!NOTE]
> Rješenja u repozitoriju namijenjena su za **specifikaciju MCP-a `2026-07-28`**.
> Trenutačni zahtjevi za Streamable HTTP samostalni su
> zahtjevi POST s `MCP-Protocol-Version` i `Mcp-Method` zaglavlja, uz
> `Mcp-Name` gdje je potrebno. Pogledajte
> [Što se promijenilo u MCP-u: specifikacija 2026-07-28](../../01-CoreConcepts/mcp-2026-07-28.md)
> prije upotrebe ovih primjera u novoj implementaciji.

## Mehanizmi prijenosa i strujanje u MCP-u

Ovaj odjeljak istražuje različite mehanizme prijenosa dostupne u MCP-u i njihovu ulogu u omogućavanju mogućnosti strujanja za komunikaciju u stvarnom vremenu između klijenata i poslužitelja.

### Što je mehanizam prijenosa?

Mehanizam prijenosa određuje način razmjene podataka između klijenta i poslužitelja. MCP podržava više vrsta prijenosa za različita okruženja i zahtjeve:

- **stdio**: standardni ulaz/i izlaz, prikladno za lokalne alate i alate temeljene na CLI-ju. Jednostavno, ali neprikladno za web ili oblak.
- **HTTP+SSE**: naslijeđeni udaljeni prijenos, zastario u MCP-u `2025-03-26`
    i zamijenjen s Streamable HTTP-om. Nemojte ga upotrebljavati u novim implementacijama.
- **Streamable HTTP**: suvremeni prijenos strujanja temeljen na HTTP-u, koji podržava obavijesti i bolju skalabilnost. Preporučuje se za većinu produkcijskih scenarija i scenarija u oblaku.

### Usporedna tablica

Pogledajte usporednu tablicu u nastavku kako biste razumjeli razlike između ovih mehanizama prijenosa:

| Prijenos | Status | Obavijesti | Uobičajena upotreba |
|---|---|---|---|
| stdio | Trenutačno | Da | Lokalni podprocesi |
| HTTP+SSE | Zastario | Da | Naslijeđene udaljene implementacije |
| Streamable HTTP | Trenutačno | Da | Udaljeni poslužitelji i poslužitelji u oblaku |

> **Savjet:** Odabir odgovarajućeg prijenosa utječe na performanse, skalabilnost i korisničko iskustvo. **Streamable HTTP** preporučuje se za moderne, skalabilne aplikacije spremne za oblak.

Standardni prijenosi su stdio i Streamable HTTP. HTTP+SSE pojavljuje se samo u
starijim primjerima.

## Strujanje: koncepti i motivacija

Razumijevanje temeljnih koncepata i razloga za upotrebu strujanja ključno je za implementaciju učinkovitih komunikacijskih sustava u stvarnom vremenu.

**Strujanje** je tehnika u mrežnom programiranju koja omogućuje slanje i primanje podataka u malim, obradivim dijelovima ili kao slijeda događaja, umjesto čekanja da cijeli odgovor bude spreman. To je osobito korisno za:

- Velike datoteke ili skupove podataka.
- Ažuriranja u stvarnom vremenu (npr. chat, trake napretka).
- Dugotrajna izračunavanja tijekom kojih želite korisnika obavještavati o napretku.

Evo što trebate znati o strujanju na visokoj razini:

- Podaci se isporučuju postupno, a ne odjednom.
- Klijent može obrađivati podatke čim stignu.
- Smanjuje percipiranu latenciju i poboljšava korisničko iskustvo.

### Zašto upotrebljavati strujanje?

Razlozi za upotrebu strujanja su sljedeći:

- Korisnici odmah dobivaju povratne informacije, a ne tek na kraju
- Omogućuje aplikacije u stvarnom vremenu i responzivna korisnička sučelja
- Učinkovitije korištenje mrežnih i računalnih resursa

### Primjer: trenutačno strujanje MCP-a i generičko strujanje HTTP-a

Primjer u Pythonu koristi trenutačni MCP. Kratka usporedba s Java WebFluxom
u nastavku prikazuje generički HTTP, **a ne implementaciju MCP-a**: njegova krajnja točka GET
ne implementira otkrivanje, alate ni metapodatke zahtjeva. Za potpune trenutačne
implementacije MCP-a u Javi upotrijebite [vodič za poslužitelj i klijent](solution/java/README.md),
koji izvještava o napretku tijekom `calculate` poziva alata.

#### Python

**Poslužitelj (Python, uz službenu HTTP aplikaciju MCP-a):**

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

**Klijent (Python, uz službenog klijenta MCP-a):**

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

Poslužitelj šalje tri obavijesti o napretku prije nego što vrati jedan cjelovit
rezultat alata. SDK upravlja tokom odgovora POST i povezuje napredak s
povratnim pozivom poziva. Nije potrebna ovisnost o `requests` ni FastAPI-ju.

#### Java

**Poslužitelj (Java, uz Spring Boot i Server-Sent Events):**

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

**Klijent (Java, uz Spring WebFlux WebClient):**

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

**Napomene o implementaciji u Javi:**

- Koristi reaktivni skup tehnologija Spring Boota s `Flux` za strujanje
- `ServerSentEvent` omogućuje strukturirano strujanje događaja s vrstama događaja
- `WebClient` s `bodyToFlux()` omogućuje reaktivno konzumiranje toka
- `delayElements()` simulira vrijeme obrade između događaja
- Događaji mogu imati vrste (`info`, `result`) radi lakše obrade na strani klijenta

### Usporedba: klasično strujanje i strujanje MCP-a

Razlike između klasičnog načina strujanja i načina na koji ono funkcionira u MCP-u mogu se prikazati ovako:

| Značajka                | Klasično strujanje HTTP-a         | Strujanje MCP-a (Obavijesti)      |
|------------------------|-------------------------------|-------------------------------------|
| Glavni odgovor          | U dijelovima                       | Jedan, na kraju                      |
| Ažuriranja napretka       | Šalju se kao dijelovi podataka           | Šalju se kao obavijesti               |
| Zahtjevi klijenta    | Mora obrađivati tok           | Povratni poziv SDK-a za napredak po pozivu      |
| Slučaj upotrebe               | Velike datoteke, tokovi tokena umjetne inteligencije | Napredak vezan uz zahtjev             |

### Preporuke

Odaberite generičku krajnju točku HTTP-a, kao što je Java `/calculate`
usporedba, ili MCP, ovisno o ugovoru klijenta. Generička krajnja točka može odgovarati
jednostavnim tokovima podataka; obavijesti MCP-a o napretku pomažu izvještavati o statusu
dugotrajnih poziva alata, a pritom konačni rezultat ostaje odvojen.

## Strujanje u MCP-u

U MCP-u konačni odgovor alata ostaje cjelovit rezultat JSON-RPC-a.
Dok je zahtjev u tijeku, njegov tok odgovora može prenositi
`notifications/progress` poruke povezane s tokenom napretka tog zahtjeva.

### Kako funkcionira

Glavni se rezultat i dalje šalje kao jedan odgovor. Međutim, tijekom obrade mogu se slati zasebne poruke s obavijestima, čime se klijent ažurira u stvarnom vremenu. Klijent mora moći obraditi i prikazati te obavijesti.

### Vježba: obrada napretka vezanog uz zahtjev

Pokrenite [lokalni poslužitelj u Pythonu](./solution/python/README.md). Ovaj klijent
koristi alat `process_files` koji je u repozitoriju, umjesto da pretpostavlja kako neka vanjska
usluga podržava trenutačnu specifikaciju. Podaci ne napuštaju loopback sučelje.

Kad je CPython 3.13.17 instaliran i virtualno okruženje aktivirano, instalirajte SDK:

```sh
python -m pip install "mcp==2.3.0"
```

Spremite ovo kao `progress_client.py` i pokrenite `python progress_client.py`:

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

Očekujte tri sve veća ažuriranja napretka, a zatim cjelovit rezultat datoteke.
Skripta provjerava `is_error` jer poziv alata može ne uspjeti čak i ako HTTP uspije.
Napredak pripada ovom odgovoru POST; nije potrebna trajna protokolarna sesija,
zaseban tok GET ni identifikator sesije.

## Što je obavijest?

Rekli smo „obavijest”; što to znači u kontekstu MCP-a?

Obavijest je poruka JSON-RPC-a koja nema `id` i ne
prima odgovor. MCP koristi obavijesti za napredak, otkazivanje i
druge jednosmjerne događaje.

MCP `2026-07-28` nema rukovanje inicijalizacijom ni
`notifications/initialized`. SDK zasebno šalje metapodatke zahtjeva
pri svakoj operaciji.

Obavijest u obliku JSON poruke izgleda ovako:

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

Klijent u metapodatke početnog zahtjeva unosi token napretka.
Umjesto ručnog stvaranja tokena upotrebljavajte povratne pozive SDK-a za napredak.
Napredak nije izvanpojasni kanal: pripada aktivnom zahtjevu.
Za dijagnostiku upotrijebite stderr uz stdio ili strukturiranu opservabilnost, primjerice
OpenTelemetry, a ne zastarjelu značajku bilježenja protokola.

## Implementacija obavijesti u MCP-u

Za implementaciju obavijesti u MCP-u potrebno je postaviti i stranu poslužitelja i stranu klijenta tako da obrađuju ažuriranja u stvarnom vremenu. Tako aplikacija može korisnicima pružiti neposredne povratne informacije tijekom dugotrajnih operacija.

### Strana poslužitelja: slanje obavijesti

Počnimo sa stranom poslužitelja. U MCP-u definirate alate koji mogu slati obavijesti tijekom obrade zahtjeva. Poslužitelj upotrebljava objekt konteksta (obično `ctx`) za slanje poruka klijentu.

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

Alat `process_files` izvještava o napretku tijekom obrade datoteka.
`ctx.report_progress(...)` šalje `notifications/progress`; ne upotrebljava
zastarjeli povratni poziv za bilježenje.

Za napredak ostavite uključeno strujanje HTTP odgovora i navedite
`progress_callback` pri pozivanju alata. Poslužitelj iz repozitorija pokreće se ovako:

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

U ovom primjeru za .NET alat `ProcessFiles` označen je atributom `[McpServerTool]` i šalje klijentu tri obavijesti o napretku dok obrađuje svaku datoteku. SDK automatski umeće parametar `IProgress<ProgressNotificationValue>` u (on se ne pojavljuje u ulaznoj shemi alata), a svaki poziv `progress.Report(...)` šalje klijentu poruku `notifications/progress` .

Da biste omogućili obavijesti u poslužitelju MCP za .NET, provjerite upotrebljavate li prijenos Streamable HTTP iz paketa `ModelContextProtocol.AspNetCore` :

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

### Strana klijenta: primanje obavijesti

Klijent mora implementirati rukovatelj porukama kako bi obrađivao i prikazivao obavijesti čim stignu.

#### Python

U [klijentskoj vježbi](#exercise-consume-request-scoped-progress),
`show_progress` obrađuje napredak poziva. Izričito otkrivanje putem žice instalira mogućnosti
poslužitelja prije `call_tool`; SDK povezuje ažuriranja s
početnim zahtjevom.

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

U ovom primjeru za .NET klijent prosljeđuje rukovatelj `IProgress<ProgressNotificationValue>`
za `CallToolAsync`. SDK zahtjevu dodaje token napretka
i usmjerava odgovarajuće poruke `notifications/progress` tom rukovatelju.
Raspoređivanje povratnih poziva može utjecati na to kada se izlaz prikaže. Za druge vrste obavijesti
možete registrirati rukovatelja pomoću `client.RegisterNotificationHandler(...)`.

Za Streamable HTTP ostavite uključeno strujanje odgovora i navedite povratni poziv za napredak
u zahtjevu. Stdio također podržava obavijesti.

## Obavijesti o napretku i scenariji

Ovaj odjeljak objašnjava koncept obavijesti o napretku u MCP-u, njihovu važnost i način implementacije pomoću Streamable HTTP-a. Pronaći ćete i praktični zadatak koji će učvrstiti vaše razumijevanje.

Obavijesti o napretku poruke su u stvarnom vremenu koje se šalju s poslužitelja klijentu tijekom dugotrajnih operacija. Umjesto da čeka završetak cijelog postupka, poslužitelj klijenta obavještava o trenutačnom statusu. Time se povećavaju transparentnost i kvaliteta korisničkog iskustva te olakšava ispravljanje pogrešaka.

**Primjer:**

```text

"Processing document 1/10"
"Processing document 2/10"
...
"Processing complete!"

```

### Kako implementirati obavijesti o napretku

Ovako možete implementirati obavijesti o napretku u MCP-u:

- **Na poslužitelju:** Upotrijebite `ctx.report_progress(progress, total, message)` dok se obrađuje
  svaka stavka, prije vraćanja konačnog rezultata.
- **Na klijentu:** Implementirajte rukovatelja porukama koji osluškuje obavijesti i prikazuje ih čim stignu. Taj rukovatelj razlikuje obavijesti od konačnog rezultata.

Vježba [uključuje](#exercise-consume-request-scoped-progress) cjelovitog klijenta za Python i poveznicu na njegov poslužitelj.
i poveznicu na njegov poslužitelj.

## Sigurnosna pitanja

Sigurnost bi trebala biti glavni prioritet pri implementaciji svakog poslužitelja, osobito pri upotrebi prijenosa temeljenih na HTTP-u, poput Streamable HTTP-a u MCP-u.

Pri implementaciji poslužitelja MCP-a s prijenosima temeljenima na HTTP-u sigurnost je od najveće važnosti i zahtijeva pažljivo razmatranje više vektora napada i zaštitnih mehanizama.

### Pregled

Sigurnost je ključna pri izlaganju poslužitelja MCP-a putem HTTP-a. Streamable HTTP uvodi nove površine napada i zahtijeva pažljivu konfiguraciju.

Evo nekoliko ključnih sigurnosnih pitanja:

- **Provjera valjanosti Host i Origin**: Provjerite valjanost HTTP zaglavlja Host i svakog zaglavlja `Origin`
  koje prijenos zahtijeva, kako biste se zaštitili od ponovnog vezivanja DNS-a.
  Provjere Origin nisu autentifikacija; klijenti koji nisu preglednici mogu izostaviti zaglavlje.
- **Vezanje na loopback**: Za lokalni razvoj vežite se na loopback adresu
  kao što je `127.0.0.1` umjesto na javno sučelje.
- **Autentifikacija**: Implementirajte autentifikaciju (npr. API ključevi, OAuth) za produkcijske implementacije.
- **CORS**: Konfigurirajte dijeljenje resursa između različitih izvora (CORS) pravila za ograničavanje pristupa.
- **HTTPS**: U produkciji upotrebljavajte HTTPS za šifriranje prometa.

### Najbolji postupci

Uz to, evo nekoliko najboljih postupaka kojih se treba pridržavati pri implementaciji sigurnosti poslužitelja MCP-a za strujanje:

- Nikad nemojte vjerovati dolaznim zahtjevima bez provjere.
- Nadzirite pristup i pogreške, ali nemojte bilježiti vjerodajnice ni osjetljive ulazne podatke.
- Redovito ažurirajte ovisnosti kako biste zakrpali sigurnosne ranjivosti.

### Izazovi

Pri implementaciji sigurnosti poslužitelja MCP-a za strujanje suočit ćete se s nekim izazovima:

- Usklađivanje sigurnosti s jednostavnošću razvoja
- Osiguravanje kompatibilnosti s različitim klijentskim okruženjima

## Nadogradnja sa SSE-a na Streamable HTTP

Za aplikacije koje upotrebljavaju zastarjeli HTTP+SSE prijenos, prijeđite na Streamable
HTTP. Događaji koje šalje poslužitelj (SSE) ostaju format odgovora unutar Streamable HTTP-a.

### Zašto prijeći na novu verziju?

Za udaljene MCP poslužitelje upotrebljavajte moderni Streamable HTTP. SSE i dalje može kodirati
napredak u odgovoru na POST zahtjev; to nije razlog za zadržavanje zastarjelog
samostalnog HTTP+SSE prijenosa ili sesije protokola.

### Koraci migracije

Evo kako prijeći s HTTP+SSE-a na Streamable HTTP:

- **Ažurirajte poslužitelj** tako da upotrebljava bezstanjsku HTTP aplikaciju prikazanu u rješenju u repozitoriju.
- **Prikvačite klijenta** na `2026-07-28` i izričito otkrijte stvarne mogućnosti.
- **Priložite povratni poziv za napredak** svakom dugotrajnom pozivu alata.
- **Testirajte ugovor na žici**: metapodatke zahtjeva, zaglavlja usmjeravanja, potpune rezultate,
  pogreške zbog nepodržane verzije te provjere zaglavlja Host i/Origin.

### Održavanje kompatibilnosti

Ovi primjeri odbacuju zastarjelo pregovaranje umjesto da neprimjetno prijeđu na stariju verziju.
Migrirajte klijente i poslužitelje istodobno. Ako je potrebna zasebna produkcijska krajnja točka za kompatibilnost,
izolirajte je i dokumentirajte njezino ukidanje; ona nije dio
ovih primjera koji slijede trenutačnu specifikaciju.

### Izazovi

Tijekom migracije svakako riješite sljedeće izazove:

- Provjera jesu li svi klijenti ažurirani
- Rješavanje razlika u isporuci obavijesti

### Zadatak: izradite vlastitu aplikaciju MCP sa streamingom

**Scenarij:**
Izradite MCP poslužitelj i klijenta tako da poslužitelj obrađuje popis stavki (npr. datoteka ili dokumenata) i šalje obavijest za svaku obrađenu stavku. Klijent bi trebao prikazati svaku obavijest čim stigne.

**Koraci:**

1. Implementirajte alat poslužitelja koji obrađuje popis i šalje obavijesti za svaku stavku.
2. Implementirajte klijenta s povratnim pozivom za napredak za svaki poziv kako bi prikazivao ažuriranja.
3. Testirajte implementaciju pokretanjem poslužitelja i klijenta te promatrajte obavijesti.

[Rješenje](./solution/README.md)

## Sažetak

Streamable HTTP šalje samostalne zahtjeve i može vratiti obavijesti o napretku
dok je zahtjev u tijeku. Primjeri s lokalnom povratnom petljom zahtijevaju
dodatne sigurnosne kontrole prije udaljene implementacije.

## Provjerite svoje razumijevanje

Gdje stižu obavijesti o napretku vezane uz zahtjev? U toku odgovora
na zahtjev koji ih je proizveo, prije njegova konačnog odgovora.

## Dodatna literatura i što dalje?

Kako biste nastavili učiti o MCP streamingu i proširili svoje znanje, ovaj odjeljak pruža dodatne resurse i predložene sljedeće korake za izradu naprednijih aplikacija.

### Dodatna literatura

- [Microsoft: čitanje tokova HTTP odgovora u .NET-u](https://learn.microsoft.com/dotnet/fundamentals/networking/http/httpclient#handle-an-http-response)
- [Microsoft: događaji koje šalje poslužitelj (SSE)](https://learn.microsoft.com/azure/application-gateway/for-containers/server-sent-events?tabs=server-sent-events-gateway-api&WT.mc_id=%3Fwt.mc_id%3DMVP_452430)
- [Microsoft: CORS u ASP.NET Coreu](https://learn.microsoft.com/aspnet/core/security/cors?view=aspnetcore-8.0&WT.mc_id=%3Fwt.mc_id%3DMVP_452430)
- [Python requests: zahtjevi sa streamingom](https://requests.readthedocs.io/en/latest/user/advanced/#streaming-requests)

### Što dalje?

- Pokušajte izraditi naprednije MCP alate koji upotrebljavaju streaming za analitiku u stvarnom vremenu, razgovore ili zajedničko uređivanje.
- Istražite integraciju MCP streaminga s frontend okvirima (React, Vue itd.) za ažuriranja korisničkog sučelja uživo.
- Sljedeće: [Otklanjanje pogrešaka pomoću MCP Inspectora](../13-mcp-inspector/README.md).
- Neobavezno: [Upotrijebite Microsoft Foundry Toolkit](../07-aitk/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->