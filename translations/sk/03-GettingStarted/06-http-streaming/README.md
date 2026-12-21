# Streamable HTTP s protokolom Model Context Protocol (MCP)

Táto lekcia vychádza z [špecifikácie MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Úroveň:** Začiatočník. **Odhadovaný čas:** 45–90 minút bez času na nastavenie.
**Predpokladané znalosti:** [Transport stdio](../05-stdio-server/README.md) a
základná znalosť HTTP.

**Postupnosť lekcií:** [Predchádzajúce: transport stdio](../05-stdio-server/README.md) |
[Nasledujúce: MCP Inspector](../13-mcp-inspector/README.md).

V tejto lekcii sa zoznámite so streamovaním pomocou Streamable HTTP. Lokálne príklady používajú
HTTP cez loopback; vzdialené nasadenie vyžaduje HTTPS a vhodné autorizačné
a sieťové opatrenia. Preskúmate transporty, upozornenia na priebeh a
migráciu zo staršieho transportu HTTP+SSE.

## Čo sa naučíte

- Vybrať medzi stdio a Streamable HTTP pre nasadenie.
- Vysvetliť upozornenia na priebeh viazané na požiadavku.
- Spustiť lokálny príklad HTTP a určiť opatrenia potrebné pri vzdialenom nasadení.

> [!NOTE]
> Príklady v repozitári sú určené pre **špecifikáciu MCP `2026-07-28`**.
> Aktuálne požiadavky Streamable HTTP sú samostatné
> požiadavky POST s `MCP-Protocol-Version` a `Mcp-Method` hlavičkami a
> `Mcp-Name` tam, kde je to potrebné. Pozrite si
> [Čo sa zmenilo v MCP: špecifikácia z 2026-07-28](../../01-CoreConcepts/mcp-2026-07-28.md)
> pred použitím týchto príkladov v novej implementácii.

## Mechanizmy transportu a streamovanie v MCP

V tejto časti preskúmate rôzne mechanizmy transportu dostupné v MCP a ich úlohu pri umožnení streamovania na komunikáciu medzi klientmi a servermi v reálnom čase.

### Čo je mechanizmus transportu?

Mechanizmus transportu určuje, ako sa vymieňajú údaje medzi klientom a serverom. MCP podporuje viacero typov transportu pre rôzne prostredia a požiadavky:

- **stdio**: štandardný vstup/a výstup, vhodný pre lokálne nástroje a nástroje CLI. Je jednoduchý, ale nevhodný pre webové alebo cloudové prostredie.
- **HTTP+SSE**: starší vzdialený transport, v MCP označený ako zastaraný `2025-03-26`
    a nahradený transportom Streamable HTTP. Nepoužívajte ho v nových implementáciách.
- **Streamable HTTP**: Moderný streamovací transport založený na HTTP, ktorý podporuje upozornenia a lepšiu škálovateľnosť. Odporúča sa pre väčšinu produkčných a cloudových scenárov.

### Porovnávacia tabuľka

Pozrite si nasledujúcu porovnávaciu tabuľku, aby ste porozumeli rozdielom medzi týmito mechanizmami transportu:

| Transport | Stav | Upozornenia | Typické použitie |
|---|---|---|---|
| stdio | Aktuálny | Áno | Lokálne podprocesy |
| HTTP+SSE | Zastaraný | Áno | Staršie vzdialené implementácie |
| Streamable HTTP | Aktuálny | Áno | Vzdialené a cloudové servery |

> **Tip:** Výber správneho transportu ovplyvňuje výkon, škálovateľnosť a používateľskú skúsenosť. **Streamable HTTP** sa odporúča pre moderné, škálovateľné a cloudové aplikácie.

Štandardné transporty sú stdio a Streamable HTTP. HTTP+SSE sa vyskytuje iba
v starších príkladoch.

## Streamovanie: koncepty a motivácia

Pochopenie základných konceptov a dôvodov streamovania je nevyhnutné na implementáciu efektívnych systémov komunikácie v reálnom čase.

**Streamovanie** je technika v sieťovom programovaní, ktorá umožňuje odosielať a prijímať údaje v malých, spravovateľných častiach alebo ako postupnosť udalostí namiesto čakania, kým bude pripravená celá odpoveď. Je obzvlášť užitočná pre:

- Veľké súbory alebo množiny údajov.
- Aktualizácie v reálnom čase (napr. chat, indikátory priebehu).
- Dlho trvajúce výpočty, pri ktorých chcete používateľa priebežne informovať.

Tu sú základné informácie o streamovaní:

- Údaje sa doručujú postupne, nie naraz.
- Klient môže údaje spracúvať hneď po ich príchode.
- Znižuje vnímanú latenciu a zlepšuje používateľskú skúsenosť.

### Prečo používať streamovanie?

Dôvody na používanie streamovania sú tieto:

- Používatelia dostávajú spätnú väzbu okamžite, nie až na konci
- Umožňuje vytvárať aplikácie v reálnom čase a responzívne používateľské rozhrania
- Efektívnejšie využíva sieťové a výpočtové zdroje

### Príklad: aktuálne streamovanie MCP a všeobecné streamovanie HTTP

Príklad v Pythone používa aktuálne MCP. Krátke porovnanie Java WebFlux
nižšie predstavuje všeobecné HTTP, **nie implementáciu MCP**: jeho koncový bod GET
neimplementuje zisťovanie, nástroje ani metadáta požiadavky. Úplné aktuálne
implementácie MCP v jazyku Java nájdete v [príručke pre server a klienta](solution/java/README.md),
ktorá hlási priebeh počas `calculate` volania nástroja.

#### Python

**Server (Python s oficiálnou HTTP aplikáciou MCP):**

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

**Klient (Python s oficiálnym klientom MCP):**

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

Server odošle tri upozornenia na priebeh a potom vráti jeden úplný výsledok
nástroja. SDK spravuje stream odpovede POST a priraďuje upozornenia na priebeh
k spätnému volaniu daného volania. Nie je potrebná závislosť od `requests` ani od FastAPI.

#### Java

**Server (Java so Spring Boot a Server-Sent Events):**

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

**Klient (Java s WebClientom Spring WebFlux):**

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

**Poznámky k implementácii v Jave:**

- Používa reaktívny zásobník Spring Boot s `Flux` na streamovanie
- `ServerSentEvent` poskytuje štruktúrované streamovanie udalostí s typmi udalostí
- `WebClient` s `bodyToFlux()` umožňuje reaktívne spracovanie streamu
- `delayElements()` simuluje čas spracovania medzi udalosťami
- Udalosti môžu mať typy (`info`, `result`) na uľahčenie spracovania klientom

### Porovnanie: klasické streamovanie a streamovanie MCP

Rozdiely medzi klasickým spôsobom streamovania a spôsobom používaným v MCP možno znázorniť takto:

| Funkcia                | Klasické streamovanie HTTP         | Streamovanie MCP (Upozornenia)      |
|------------------------|-------------------------------|-------------------------------------|
| Hlavná odpoveď          | Rozdelená na časti                       | Jedna, na konci                      |
| Aktualizácie priebehu       | Odosielané ako časti údajov           | Odosielané ako upozornenia               |
| Požiadavky na klienta    | Musí spracúvať stream           | Spätné volanie SDK pre priebeh jednotlivých požiadaviek      |
| Prípad použitia               | Veľké súbory, streamy tokenov AI | Priebeh viazaný na požiadavku             |

### Odporúčania

Vyberte si medzi všeobecným koncovým bodom HTTP, napríklad `/calculate`
porovnaním v Jave, a MCP podľa zmluvy s klientom. Všeobecný koncový bod môže vyhovovať
jednoduchým dátovým streamom; upozornenia MCP na priebeh pomáhajú hlásiť stav
dlho trvajúcich volaní nástrojov a zároveň ponechávajú konečný výsledok oddelený.

## Streamovanie v MCP

V MCP zostáva konečná odpoveď nástroja úplným výsledkom JSON-RPC.
Počas spracovania požiadavky môže jej stream odpovede prenášať
`notifications/progress` správy spojené s tokenom priebehu danej požiadavky.

### Ako to funguje

Hlavný výsledok sa stále odosiela ako jedna odpoveď. Počas spracovania sa však môžu odosielať samostatné správy s upozorneniami, ktoré tak aktualizujú klienta v reálnom čase. Klient musí vedieť tieto upozornenia spracovať a zobraziť.

### Cvičenie: spracovanie priebehu viazaného na požiadavku

Spustite [lokálny server v Pythone](./solution/python/README.md). Tento klient
používa nástroj z repozitára namiesto predpokladu, že externá `process_files` hostovaná služba podporuje aktuálnu špecifikáciu. Žiadne údaje neopustia loopback.
Žiadne údaje neopustia loopback.

Pri aktivovanom virtuálnom prostredí s CPython 3.13.17 nainštalujte SDK:

```sh
python -m pip install "mcp==2.3.0"
```

Uložte to ako `progress_client.py` a spustite `python progress_client.py`:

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

Očakávajte tri postupne sa zvyšujúce aktualizácie priebehu a potom úplný výsledok súboru.
Skript kontroluje `is_error` pretože nástroj môže zlyhať aj vtedy, keď HTTP funguje.
Priebeh patrí k tejto odpovedi POST; netreba trvalú protokolovú reláciu,
samostatný stream GET ani identifikátor relácie.

## Čo je upozornenie?

Povedali sme „upozornenie“; čo to znamená v kontexte MCP?

Upozornenie je správa JSON-RPC, ktorá nemá `id` a nedostane
odpoveď. MCP používa upozornenia na priebeh, zrušenie a
ďalšie jednosmerné udalosti.

MCP `2026-07-28` nemá inicializačné nadviazanie spojenia ani
`notifications/initialized`. SDK odosiela metadáta požiadavky nezávisle
pri každej operácii.

Upozornenie vyzerá ako táto správa JSON:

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

Klient poskytuje token priebehu v metadátach inicializačnej požiadavky.
Namiesto manuálneho vytvárania tokenov používajte spätné volania priebehu SDK.
Priebeh nie je kanál mimo pásma: patrí k aktívnej požiadavke.
Na diagnostiku používajte stderr pri stdio alebo štruktúrovanú observabilitu, napríklad
OpenTelemetry, nie zastaranú funkciu protokolového zaznamenávania.

## Implementácia upozornení v MCP

Ak chcete implementovať upozornenia v MCP, musíte nastaviť spracovanie aktualizácií v reálnom čase na strane servera aj klienta. Aplikácia tak môže používateľom poskytovať okamžitú spätnú väzbu počas dlho trvajúcich operácií.

### Strana servera: odosielanie upozornení

Začnime stranou servera. V MCP definujete nástroje, ktoré môžu počas spracovania požiadaviek odosielať upozornenia. Server na odosielanie správ klientovi používa objekt kontextu (zvyčajne `ctx`) .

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

Nástroj `process_files` priebežne hlási priebeh pri spracovaní súborov.
`ctx.report_progress(...)` odosiela `notifications/progress`; nepoužíva zastarané spätné volanie
na zaznamenávanie.

Pri hlásení priebehu ponechajte streamovanie odpovede HTTP povolené a pri
`progress_callback` volaní nástroja zadajte hodnotu. Server z repozitára sa spúšťa takto:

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

V tomto príklade .NET je nástroj `ProcessFiles` označený atribútom `[McpServerTool]` a počas spracovania každého súboru odosiela klientovi tri upozornenia na priebeh. SDK automaticky vkladá parameter `IProgress<ProgressNotificationValue>` ; nezobrazuje sa v schéme vstupu nástroja (a každé)volanie odošle klientovi správu `progress.Report(...)` správy `notifications/progress` klientovi.

Ak chcete povoliť upozornenia na serveri MCP pre .NET, uistite sa, že používate transport Streamable HTTP z balíka `ModelContextProtocol.AspNetCore` :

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

### Strana klienta: prijímanie upozornení

Klient musí implementovať obslužnú rutinu správ, ktorá spracúva a zobrazuje prichádzajúce upozornenia.

#### Python

V [klientovi z cvičenia](#exercise-consume-request-scoped-progress),
`show_progress` spracúva priebeh volania. Explicitné zisťovanie cez sieť nainštaluje
schopnosti servera pred `call_tool`; SDK priradí aktualizácie
inicializačnej požiadavke.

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

V tomto príklade .NET klient odovzdáva obslužnú rutinu `IProgress<ProgressNotificationValue>`
do `CallToolAsync`. SDK pripája k požiadavke token priebehu
a smeruje zodpovedajúce správy `notifications/progress` do tejto obslužnej rutiny.
Plánovanie spätných volaní môže ovplyvniť, kedy sa zobrazí výstup. Pre iné typy upozornení
môžete zaregistrovať obslužnú rutinu pomocou `client.RegisterNotificationHandler(...)`.

Pri použití Streamable HTTP ponechajte streamovanie odpovede povolené a pre požiadavku zadajte
spätné volanie priebehu. Upozornenia podporuje aj stdio.

## Upozornenia na priebeh a scenáre

Táto časť vysvetľuje koncept upozornení na priebeh v MCP, ich význam a spôsob implementácie pomocou Streamable HTTP. Nájdete tu aj praktické zadanie, ktoré vám pomôže upevniť si vedomosti.

Upozornenia na priebeh sú správy v reálnom čase, ktoré server odosiela klientovi počas dlho trvajúcich operácií. Namiesto čakania na dokončenie celého procesu server priebežne informuje klienta o aktuálnom stave. Zvyšuje sa tým transparentnosť a kvalita používateľskej skúsenosti a zjednodušuje sa ladenie.

**Príklad:**

```text

"Processing document 1/10"
"Processing document 2/10"
...
"Processing complete!"

```

### Implementácia upozornení na priebeh

Upozornenia na priebeh v MCP môžete implementovať takto:

- **Na serveri:** Použite `ctx.report_progress(progress, total, message)` pri spracovaní každej položky
  pred vrátením konečného výsledku.
- **Na klientovi:** Implementujte obslužnú rutinu správ, ktorá počúva upozornenia a zobrazuje ich hneď po príchode. Táto rutina rozlišuje medzi upozorneniami a konečným výsledkom.

Cvičenie [obsahuje](#exercise-consume-request-scoped-progress) úplného klienta v Pythone a odkaz na jeho server.
klienta v Pythone a odkaz na jeho server.

## Bezpečnostné aspekty

Bezpečnosť by mala byť najvyššou prioritou pri implementácii každého servera, najmä pri použití transportov založených na HTTP, ako je Streamable HTTP v MCP.

Pri implementácii serverov MCP s transportmi založenými na HTTP je bezpečnosť zásadnou otázkou, ktorá si vyžaduje dôkladnú pozornosť voči viacerým vektorom útokov a ochranným mechanizmom.

### Prehľad

Bezpečnosť je kľúčová pri sprístupňovaní serverov MCP cez HTTP. Streamable HTTP prináša nové oblasti možných útokov a vyžaduje starostlivú konfiguráciu.

Tu je niekoľko dôležitých bezpečnostných aspektov:

- **Overovanie Host a Origin**: Overujte hlavičku HTTP Host a prípadnú hlavičku `Origin`
  podľa požiadaviek transportu, aby ste pomohli predchádzať útokom DNS rebinding.
  Kontrola Origin nie je autentifikácia; klienti mimo prehliadača môžu hlavičku vynechať.
- **Naviazanie na loopback**: Pri lokálnom vývoji naviažte server na loopback adresu,
  napríklad `127.0.0.1` namiesto verejného rozhrania.
- **Autentifikácia**: Implementujte autentifikáciu (napr. pomocou kľúčov API alebo OAuth) pre produkčné nasadenia.
- **CORS**: Nakonfigurujte zdieľanie zdrojov medzi rôznymi pôvodmi ((CORS)) pomocou pravidiel obmedzujúcich prístup.
- **HTTPS**: V produkcii používajte HTTPS na šifrovanie prenosu.

### Osvedčené postupy

Pri implementácii zabezpečenia streamovacieho servera MCP dodržiavajte aj tieto osvedčené postupy:

- Nikdy neverte prichádzajúcim požiadavkám bez ich overenia.
- Monitorujte prístup a chyby, no nezaznamenávajte prihlasovacie údaje ani citlivé vstupy.
- Pravidelne aktualizujte závislosti, aby ste opravili bezpečnostné zraniteľnosti.

### Výzvy

Pri implementácii zabezpečenia streamovacích serverov MCP sa stretnete s týmito výzvami:

- Vyváženie bezpečnosti a jednoduchosti vývoja
- Zabezpečenie kompatibility s rôznymi klientskymi prostrediami

## Prechod z SSE na Streamable HTTP

V prípade aplikácií používajúcich zastaraný prenos HTTP+SSE prejdite na Streamable
HTTP. Server-Sent Events (SSE) zostávajú formátom odpovede v rámci Streamable HTTP.

### Prečo prejsť na novú verziu?

Pre vzdialené servery MCP používajte moderný Streamable HTTP. SSE môže naďalej prenášať
priebeh spracovania v odpovedi POST; nie je to dôvod na zachovanie zastaraného
samostatného prenosu HTTP+SSE ani protokolovej relácie.

### Postup migrácie

Postup migrácie z HTTP+SSE na Streamable HTTP:

- **Aktualizujte server** na bezstavovú HTTP aplikáciu uvedenú v riešení v repozitári.
- **Nastavte verziu klienta** na `2026-07-28` a explicitne zisťujte skutočné možnosti.
- **Priraďte spätné volanie priebehu** ku každému dlhšie trvajúcemu volaniu nástroja.
- **Otestujte komunikačný kontrakt**: metadáta požiadavky, smerovacie hlavičky, úplné výsledky,
  chyby nepodporovanej verzie a kontroly hlavičiek Host/a Origin.

### Zachovanie kompatibility

Tieto ukážky odmietajú zastaranú negociáciu namiesto tichého prechodu na staršiu verziu.
Migrujte klientov a servery súčasne. Ak je potrebný samostatný koncový bod
pre produkčnú kompatibilitu, oddeľte ho a zdokumentujte jeho vyradenie; nie je
súčasťou týchto ukážok zodpovedajúcich aktuálnej špecifikácii.

### Výzvy

Počas migrácie nezabudnite vyriešiť tieto výzvy:

- Zabezpečenie aktualizácie všetkých klientov
- Riešenie rozdielov v doručovaní oznámení

### Zadanie: Vytvorte si vlastnú streamovaciu aplikáciu MCP

**Scenár:**
Vytvorte server MCP a klienta, pri ktorom server spracúva zoznam položiek (napríklad súborov alebo dokumentov) a pre každú spracovanú položku odošle oznámenie. Klient má každé oznámenie zobraziť hneď po jeho prijatí.

**Postup:**

1. Implementujte nástroj servera, ktorý spracúva zoznam a odosiela oznámenia pre každú položku.
2. Implementujte klienta so spätným volaním priebehu pre každé volanie, ktoré zobrazuje aktualizácie.
3. Otestujte svoju implementáciu spustením servera aj klienta a sledujte oznámenia.

[Riešenie](./solution/README.md)

## Zhrnutie

Streamable HTTP odosiela samostatné požiadavky a počas ich spracovania môže vracať
oznámenia o priebehu. Ukážky využívajúce lokálnu slučku spätnej väzby potrebujú
pred nasadením na vzdialené prostredie ďalšie bezpečnostné opatrenia.

## Overte si, čo ste sa naučili

Kam prichádzajú oznámenia o priebehu viazané na požiadavku? Do streamu odpovede
na požiadavku, ktorá ich vyvolala, ešte pred jej konečnou odpoveďou.

## Ďalšie čítanie a čo ďalej?

Ak chcete pokračovať v práci so streamovaním MCP a rozšíriť si znalosti, táto časť ponúka ďalšie zdroje a odporúčané nasledujúce kroky na vytváranie pokročilejších aplikácií.

### Ďalšie čítanie

- [Microsoft: Čítanie streamov odpovedí HTTP v .NET](https://learn.microsoft.com/dotnet/fundamentals/networking/http/httpclient#handle-an-http-response)
- [Microsoft: Server-Sent Events (SSE)](https://learn.microsoft.com/azure/application-gateway/for-containers/server-sent-events?tabs=server-sent-events-gateway-api&WT.mc_id=%3Fwt.mc_id%3DMVP_452430)
- [Microsoft: CORS v ASP.NET Core](https://learn.microsoft.com/aspnet/core/security/cors?view=aspnetcore-8.0&WT.mc_id=%3Fwt.mc_id%3DMVP_452430)
- [Python requests: Požiadavky so streamovaním](https://requests.readthedocs.io/en/latest/user/advanced/#streaming-requests)

### Čo ďalej?

- Skúste vytvoriť pokročilejšie nástroje MCP, ktoré využívajú streamovanie na analýzy v reálnom čase, chat alebo spoločnú úpravu.
- Preskúmajte integráciu streamovania MCP s frontendovými frameworkami (napríklad React, Vue a ďalšími) na živé aktualizácie používateľského rozhrania.
- Ďalej: [Ladenie pomocou MCP Inspector](../13-mcp-inspector/README.md).
- Voliteľné: [Použite Microsoft Foundry Toolkit](../07-aitk/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->