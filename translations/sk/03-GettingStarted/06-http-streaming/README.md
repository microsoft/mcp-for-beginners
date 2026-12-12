# Streamable HTTP s Model Context Protocol (MCP)

Táto lekcia vychádza zo špecifikácie [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Úroveň:** Začiatočník. **Odhadovaný čas:** 45–90 minút bez času na nastavenie.
**Predpokladané znalosti:** [Prenos stdio](../05-stdio-server/README.md) a
základná znalosť HTTP.

**Postupnosť lekcií:** [Predchádzajúca: prenos stdio](../05-stdio-server/README.md) |
[Nasledujúca: MCP Inspector](../13-mcp-inspector/README.md).

V tejto lekcii sa zoznámite so streamovaním pomocou Streamable HTTP. Lokálne príklady používajú
HTTP cez loopback; vzdialené nasadenie vyžaduje HTTPS, vhodné overovanie
a sieťové zabezpečenie. Preskúmate prenosy, oznámenia o priebehu a
prechod zo staršieho prenosu HTTP+SSE.

## Čo sa naučíte

- Vybrať medzi stdio a Streamable HTTP pre nasadenie.
- Vysvetliť oznámenia o priebehu viazané na požiadavku.
- Spustiť lokálny príklad HTTP a určiť, aké bezpečnostné opatrenia sú potrebné pri vzdialenom nasadení.

> [!NOTE]
> Príklady riešení v repozitári vychádzajú zo špecifikácie **MCP Specification `2026-07-28`**.
> Aktuálne požiadavky Streamable HTTP sú samostatné
> požiadavky POST s hlavičkami `MCP-Protocol-Version` a `Mcp-Method` hlavičkami, ako aj
> `Mcp-Name` v prípade potreby. Pozrite si
> [Čo sa zmenilo v MCP: špecifikácia z 28. 7. 2026](../../01-CoreConcepts/mcp-2026-07-28.md)
> pred použitím týchto príkladov v novej implementácii.

## Mechanizmy prenosu a streamovanie v MCP

V tejto časti preskúmame rôzne mechanizmy prenosu dostupné v MCP a ich úlohu pri umožňovaní streamovania na účely komunikácie medzi klientmi a servermi v reálnom čase.

### Čo je mechanizmus prenosu?

Mechanizmus prenosu určuje, ako sa vymieňajú údaje medzi klientom a serverom. MCP podporuje viacero typov prenosu pre rôzne prostredia a požiadavky:

- **stdio**: štandardný vstup/a výstup, vhodné pre lokálne nástroje a nástroje príkazového riadka. Je jednoduché, no nevhodné pre web alebo cloud.
- **HTTP+SSE**: starší vzdialený prenos, v MCP zastaraný `2025-03-26`
    a nahradený prenosom Streamable HTTP. Nepoužívajte ho v nových implementáciách.
- **Streamable HTTP**: Moderný streamovací prenos založený na HTTP, ktorý podporuje oznámenia a lepšiu škálovateľnosť. Odporúča sa pre väčšinu produkčných a cloudových scenárov.

### Porovnávacia tabuľka

Pozrite si porovnávaciu tabuľku nižšie, aby ste porozumeli rozdielom medzi týmito mechanizmami prenosu:

| Prenos | Stav | Oznámenia | Typické použitie |
|---|---|---|---|
| stdio | Aktuálny | Áno | Lokálne podprocesy |
| HTTP+SSE | Zastaraný | Áno | Staršie vzdialené implementácie |
| Streamable HTTP | Aktuálny | Áno | Vzdialené a cloudové servery |

> **Tip:** Výber správneho prenosu ovplyvňuje výkon, škálovateľnosť a používateľskú skúsenosť. **Streamable HTTP** sa odporúča pre moderné, škálovateľné aplikácie pripravené na cloud.

Štandardné prenosy sú stdio a Streamable HTTP. HTTP+SSE sa objavuje iba
v starších príkladoch.

## Streamovanie: koncepty a motivácia

Pochopenie základných konceptov a dôvodov streamovania je nevyhnutné na implementáciu efektívnych systémov komunikácie v reálnom čase.

**Streamovanie** je technika v sieťovom programovaní, ktorá umožňuje odosielať a prijímať údaje v malých, zvládnuteľných častiach alebo ako postupnosť udalostí namiesto čakania na dokončenie celej odpovede. Je užitočné najmä pri:

- Veľkých súboroch alebo súboroch údajov.
- Aktualizáciách v reálnom čase (napr. pri chate či indikátoroch priebehu).
- Dlho trvajúcich výpočtoch, pri ktorých chcete používateľa priebežne informovať.

Tu sú základné informácie o streamovaní:

- Údaje sa doručujú postupne, nie naraz.
- Klient môže spracúvať údaje hneď po ich príchode.
- Znižuje vnímané oneskorenie a zlepšuje používateľskú skúsenosť.

### Prečo používať streamovanie?

Dôvody používania streamovania sú tieto:

- Používatelia dostávajú spätnú väzbu okamžite, nielen na konci
- Umožňuje aplikácie v reálnom čase a responzívne používateľské rozhrania
- Efektívnejšie využíva sieťové a výpočtové zdroje

### Príklad: aktuálne streamovanie MCP a všeobecné streamovanie HTTP

Príklad v Pythone používa aktuálne MCP. Krátke porovnanie s Java WebFlux
nižšie sa týka všeobecného HTTP, **nie implementácie MCP**: jeho koncový bod GET
neimplementuje zisťovanie, nástroje ani metadáta požiadaviek. Pre úplné aktuálne
implementácie MCP v Jave použite [sprievodcu serverom a klientom](solution/java/README.md),
ktorý oznamuje priebeh počas `calculate` volania nástroja.

#### Python

**Server (Python s oficiálnou aplikáciou MCP HTTP):**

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

Server odošle tri oznámenia o priebehu a potom vráti jeden úplný výsledok
nástroja. Súprava SDK spravuje stream odpovede POST a priraďuje oznámenia o priebehu
k funkcii spätného volania daného volania. Nie je potrebná závislosť od `requests` ani od FastAPI.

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

**Klient (Java s klientom Spring WebFlux WebClient):**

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
- Udalosti môžu mať typy (`info`, `result`) na zjednodušenie spracovania klientom

### Porovnanie: klasické streamovanie a streamovanie MCP

Rozdiely medzi klasickým streamovaním a streamovaním v MCP možno znázorniť takto:

| Funkcia                | Klasické streamovanie HTTP         | Streamovanie MCP (Oznámenia)      |
|------------------------|-------------------------------|-------------------------------------|
| Hlavná odpoveď          | Po častiach                       | Jedna, na konci                      |
| Aktualizácie priebehu       | Odosielané ako časti údajov           | Odosielané ako oznámenia               |
| Požiadavky na klienta    | Musí spracúvať stream           | Funkcia spätného volania priebehu v súprave SDK pre každé volanie      |
| Prípad použitia               | Veľké súbory, streamy tokenov AI | Priebeh viazaný na požiadavku             |

### Odporúčania

Vyberte všeobecný koncový bod HTTP, napríklad porovnávací príklad v Jave, `/calculate`
alebo MCP podľa zmluvy s klientom. Všeobecný koncový bod môže vyhovovať
jednoduchým dátovým tokom; oznámenia o priebehu MCP pomáhajú hlásiť stav
dlho trvajúcich volaní nástrojov a zároveň zachovať oddelený konečný výsledok.

## Streamovanie v MCP

V MCP zostáva konečná odpoveď nástroja úplným výsledkom JSON-RPC.
Počas spracovania požiadavky môže jej odpoveďový stream prenášať
`notifications/progress` správy priradené k tokenu priebehu danej požiadavky.

### Ako to funguje

Hlavný výsledok sa stále odosiela ako jediná odpoveď. Počas spracovania sa však môžu odosielať samostatné oznámenia, ktoré klienta priebežne informujú. Klient musí vedieť tieto oznámenia spracovať a zobraziť.

### Cvičenie: spracovanie priebehu viazaného na požiadavku

Spustite [lokálny server v Pythone](./solution/python/README.md). Tento klient
používa nástroj v repozitári namiesto predpokladu, že externá `process_files` hostovaná služba podporuje aktuálnu špecifikáciu. Žiadne údaje neopustia loopback.
Žiadne údaje neopustia loopback.

Aktivujte virtuálne prostredie CPython 3.13.17 a nainštalujte súpravu SDK:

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

Očakávajte tri postupne rastúce aktualizácie priebehu a potom úplný výsledok pre súbor.
Skript kontroluje `is_error` pretože nástroj môže zlyhať aj v prípade úspešnej odpovede HTTP.
Priebeh patrí tejto odpovedi POST; nie je potrebná trvalá protokolová relácia,
samostatný stream GET ani identifikátor relácie.

## Čo je oznámenie?

Spomenuli sme „oznámenie“ — čo to znamená v kontexte MCP?

Oznámenie je správa JSON-RPC, ktorá nemá `id` a nedostane
odpoveď. MCP používa oznámenia pre priebeh, zrušenie a
ďalšie jednosmerné udalosti.

MCP `2026-07-28` nemá inicializačný handshake ani
`notifications/initialized`. Súprava SDK odosiela metadáta požiadavky nezávisle
pri každej operácii.

Oznámenie vo formáte JSON vyzerá takto:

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

Klient uvedie token priebehu v metadátach inicializačnej požiadavky.
Namiesto ručného vytvárania tokenov používajte funkcie spätného volania priebehu v súprave SDK.
Priebeh nie je kanál mimo pásma: patrí k aktívnej požiadavke.
Na diagnostiku používajte stderr pri stdio alebo štruktúrované monitorovanie, napríklad
OpenTelemetry, nie zastaranú funkciu protokolového zaznamenávania.

## Implementácia oznámení v MCP

Ak chcete v MCP implementovať oznámenia, musíte nastaviť serverovú aj klientsku stranu tak, aby spracúvali aktualizácie v reálnom čase. Aplikácia tak môže používateľom poskytovať okamžitú spätnú väzbu počas dlho trvajúcich operácií.

### Strana servera: odosielanie oznámení

Začnime stranou servera. V MCP definujete nástroje, ktoré môžu počas spracovania požiadaviek odosielať oznámenia. Server na odosielanie správ klientovi používa kontextový objekt (zvyčajne `ctx`) na odosielanie správ klientovi.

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

Nástroj `process_files` oznamuje priebeh počas spracovania súborov.
`ctx.report_progress(...)` odosiela `notifications/progress`; nepoužíva
zastarané spätné volanie na zaznamenávanie.

Nechajte zapnuté streamovanie odpovede HTTP, aby sa mohol prenášať priebeh, a pri volaní nástroja zadajte
`progress_callback` . Server z repozitára sa spúšťa takto:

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

V tomto príklade .NET je nástroj `ProcessFiles` označený atribútom `[McpServerTool]` a počas spracovania každého súboru odošle klientovi tri oznámenia o priebehu. Súprava SDK automaticky vloží parameter `IProgress<ProgressNotificationValue>` automaticky (nezobrazuje sa v schéme vstupu nástroja)a každé volanie `progress.Report(...)` odošle klientovi správu `notifications/progress` klientovi.

Ak chcete v serveri MCP pre .NET povoliť oznámenia, uistite sa, že používate prenos Streamable HTTP z balíka `ModelContextProtocol.AspNetCore` :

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

### Strana klienta: prijímanie oznámení

Klient musí implementovať obslužnú funkciu správ, ktorá spracuje a zobrazí prichádzajúce oznámenia.

#### Python

V [klientovi cvičenia](#exercise-consume-request-scoped-progress),
`show_progress` sa spracováva priebeh volania. Explicitné zisťovanie cez wire nastaví
schopnosti servera pred `call_tool`; súprava SDK priraďuje aktualizácie k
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

V tomto príklade .NET klient odovzdá obslužnú funkciu `IProgress<ProgressNotificationValue>`
do `CallToolAsync`. Súprava SDK pripojí k požiadavke token priebehu
a smeruje zodpovedajúce správy `notifications/progress` tejto obslužnej funkcii.
Plánovanie spätných volaní môže ovplyvniť, kedy sa zobrazí výstup. Pre iné typy oznámení
môžete zaregistrovať obslužnú funkciu pomocou `client.RegisterNotificationHandler(...)`.

Pri Streamable HTTP ponechajte zapnuté streamovanie odpovede a pre požiadavku zadajte
funkciu spätného volania priebehu. Oznámenia podporuje aj stdio.

## Oznámenia o priebehu a scenáre

Táto časť vysvetľuje koncept oznámení o priebehu v MCP, ich význam a spôsob implementácie pomocou Streamable HTTP. Nájdete tu aj praktickú úlohu na upevnenie získaných vedomostí.

Oznámenia o priebehu sú správy v reálnom čase, ktoré server odosiela klientovi počas dlho trvajúcich operácií. Namiesto čakania na dokončenie celého procesu server priebežne informuje klienta o aktuálnom stave. Zvyšuje sa tak transparentnosť a kvalita používateľskej skúsenosti a zjednodušuje sa ladenie.

**Príklad:**

```text

"Processing document 1/10"
"Processing document 2/10"
...
"Processing complete!"

```

### Ako implementovať oznámenia o priebehu

Oznámenia o priebehu v MCP môžete implementovať takto:

- **Na serveri:** Použite `ctx.report_progress(progress, total, message)` pri
  spracovaní každej položky a až potom vráťte konečný výsledok.
- **Na klientovi:** Implementujte obslužnú funkciu správ, ktorá počúva oznámenia a zobrazuje ich hneď po prijatí. Táto funkcia rozlišuje medzi oznámeniami a konečným výsledkom.

Cvičenie [obsahuje](#exercise-consume-request-scoped-progress) úplného klienta v Pythone a odkaz na jeho server.
úplného klienta v Pythone a odkaz na jeho server.

## Bezpečnostné aspekty

Bezpečnosť musí byť najvyššou prioritou pri implementácii každého servera, obzvlášť pri používaní prenosov založených na HTTP, ako je Streamable HTTP v MCP.

Pri implementácii serverov MCP s prenosmi založenými na HTTP je bezpečnosť kľúčovou otázkou, ktorá si vyžaduje dôkladné zváženie viacerých vektorov útoku a ochranných mechanizmov.

### Prehľad

Bezpečnosť je nevyhnutná pri sprístupňovaní serverov MCP cez HTTP. Streamable HTTP prináša nové oblasti útoku a vyžaduje dôkladnú konfiguráciu.

Tu je niekoľko dôležitých bezpečnostných aspektov:

- **Overovanie Host a Origin**: Overujte hostiteľa HTTP a všetky hlavičky `Origin`
  podľa požiadaviek prenosu, aby ste pomohli zabrániť útokom DNS rebinding.
  Kontroly Origin nie sú overovaním totožnosti; klienti mimo prehliadača môžu hlavičku vynechať.
- **Naviazanie na loopback**: Pri lokálnom vývoji sa naviažte na adresu loopback
  napríklad `127.0.0.1` namiesto verejného rozhrania.
- **Overovanie totožnosti**: Implementujte overovanie totožnosti (napr. pomocou kľúčov API alebo OAuth) pre produkčné nasadenia.
- **CORS**: Nakonfigurujte zdieľanie zdrojov medzi rôznymi doménami (CORS) pravidlá na obmedzenie prístupu.
- **HTTPS**: V produkčnom prostredí používajte HTTPS na šifrovanie prenosu.

### Osvedčené postupy

Ďalej uvádzame niekoľko osvedčených postupov, ktoré treba dodržiavať pri zabezpečovaní streamovacieho servera MCP:

- Nikdy nedôverujte prichádzajúcim požiadavkám bez ich overenia.
- Monitorujte prístup a chyby, ale nezaznamenávajte prihlasovacie údaje ani citlivé vstupy.
- Pravidelne aktualizujte závislosti, aby ste opravili bezpečnostné zraniteľnosti.

### Výzvy

Pri zabezpečovaní streamovacích serverov MCP budete čeliť týmto výzvam:

- Hľadanie rovnováhy medzi bezpečnosťou a jednoduchosťou vývoja
- Zabezpečenie kompatibility s rôznymi klientskymi prostrediami

## Prechod zo SSE na Streamable HTTP

Aplikácie používajúce starší transport HTTP+SSE migrujte na Streamable
HTTP. Server-Sent Events (SSE) zostávajú jedným z formátov odpovede v rámci Streamable HTTP.

### Prečo prejsť na novšiu verziu?

Pre vzdialené servery MCP používajte moderný Streamable HTTP. SSE môže naďalej kódovať
priebeh v odpovedi na požiadavku POST; to však nie je dôvod na zachovanie zastaraného
samostatného transportu HTTP+SSE ani relácie protokolu.

### Postup migrácie

Postup migrácie z HTTP+SSE na Streamable HTTP:

- **Aktualizujte server** na bezstavovú HTTP aplikáciu uvedenú v priloženom riešení.
- **Pripnite verziu klienta** na `2026-07-28` a explicitne zisťujte skutočné podporované funkcie.
- **Pripojte spätné volanie pre priebeh** ku každému dlhotrvajúcemu volaniu nástroja.
- **Otestujte komunikačný kontrakt**: metadáta požiadaviek, smerovacie hlavičky, úplné výsledky,
  chyby pri nepodporovanej verzii a kontroly hlavičiek Host/Origin.

### Zachovanie kompatibility

Tieto príklady odmietajú staršie verzie vyjednávania namiesto toho, aby na ne bez upozornenia prešli.
Klientov a servery migrujte spoločne. Ak je potrebný samostatný produkčný
koncový bod na zabezpečenie kompatibility, izolujte ho a zdokumentujte jeho vyradenie; nie je súčasťou
týchto príkladov podľa aktuálnej špecifikácie.

### Výzvy

Počas migrácie nezabudnite riešiť tieto výzvy:

- Zabezpečenie aktualizácie všetkých klientov
- Spracovanie rozdielov v doručovaní oznámení

### Úloha: Vytvorte vlastnú streamovaciu aplikáciu MCP

**Scenár:**
Vytvorte server a klienta MCP, pričom server spracuje zoznam položiek (napr. súborov alebo dokumentov) a po spracovaní každej položky odošle oznámenie. Klient by mal každé oznámenie zobraziť hneď po prijatí.

**Postup:**

1. Implementujte serverový nástroj, ktorý spracuje zoznam a pre každú položku odošle oznámenie.
2. Implementujte klienta so spätným volaním pre priebeh pri každom volaní na zobrazovanie aktualizácií.
3. Otestujte implementáciu spustením servera aj klienta a sledujte oznámenia.

[Riešenie](./solution/README.md)

## Zhrnutie

Streamable HTTP odosiela samostatné požiadavky a môže vracať
oznámenia o priebehu počas spracovania požiadavky. Príklady používajúce lokálne slučkové rozhranie potrebujú
pred vzdialeným nasadením dodatočné bezpečnostné opatrenia.

## Overte si svoje znalosti

Kam prichádzajú oznámenia o priebehu viazané na požiadavku? Do prúdu odpovede
na požiadavku, ktorá ich vytvorila, pred jej konečnou odpoveďou.

## Ďalšie čítanie a čo ďalej?

Táto časť obsahuje ďalšie zdroje a odporúčané kroky, ktoré vám pomôžu pokračovať v skúmaní streamovania MCP, rozšíriť si znalosti a vytvárať pokročilejšie aplikácie.

### Ďalšie čítanie

- [Microsoft: Čítanie prúdov HTTP odpovedí v .NET](https://learn.microsoft.com/dotnet/fundamentals/networking/http/httpclient#handle-an-http-response)
- [Microsoft: Server-Sent Events (SSE)](https://learn.microsoft.com/azure/application-gateway/for-containers/server-sent-events?tabs=server-sent-events-gateway-api&WT.mc_id=%3Fwt.mc_id%3DMVP_452430)
- [Microsoft: CORS v ASP.NET Core](https://learn.microsoft.com/aspnet/core/security/cors?view=aspnetcore-8.0&WT.mc_id=%3Fwt.mc_id%3DMVP_452430)
- [Python requests: Streamovanie požiadaviek](https://requests.readthedocs.io/en/latest/user/advanced/#streaming-requests)

### Čo ďalej?

- Skúste vytvoriť pokročilejšie nástroje MCP, ktoré využívajú streamovanie na analytiku v reálnom čase, chat alebo spoločné úpravy.
- Preskúmajte integráciu streamovania MCP s frontendovými frameworkmi (React, Vue atď.) na priebežnú aktualizáciu používateľského rozhrania.
- Ďalej: [Ladenie pomocou MCP Inspector](../13-mcp-inspector/README.md).
- Voliteľné: [Použitie Microsoft Foundry Toolkit](../07-aitk/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->