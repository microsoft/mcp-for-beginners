# Streamable HTTP s protokolem Model Context Protocol (MCP)

Tato lekce se zaměřuje na [specifikaci MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Úroveň:** Začátečník. **Odhadovaná doba:** 45–90 minut, bez času na nastavení.
**Předpoklad:** [transport stdio](../05-stdio-server/README.md) a
základní znalost HTTP.

**Průvodce:** [Předchozí: transport stdio](../05-stdio-server/README.md) |
[Další: MCP Inspector](../13-mcp-inspector/README.md).

Tato lekce představuje streamování pomocí Streamable HTTP. Místní příklady používají
HTTP přes loopback; vzdálené nasazení vyžaduje HTTPS a odpovídající autorizaci
a síťová opatření. Prozkoumáte transporty, oznámení o průběhu a
migraci ze staršího transportu HTTP+SSE.

## Co se naučíte

- Zvolit mezi stdio a Streamable HTTP pro nasazení.
- Vysvětlit oznámení o průběhu vázaná na požadavek.
- Spustit místní příklad HTTP a určit opatření potřebná pro vzdálené nasazení.

> [!NOTE]
> Ověřená řešení v repozitáři odpovídají **specifikaci MCP `2026-07-28`**.
> Aktuální požadavky Streamable HTTP jsou soběstačné
> požadavky POST s hlavičkami `MCP-Protocol-Version` a `Mcp-Method` , plus
> `Mcp-Name` v případě potřeby. Viz
> [Co se změnilo v MCP: specifikace 2026-07-28](../../01-CoreConcepts/mcp-2026-07-28.md)
> než tyto příklady použijete v nové implementaci.

## Transportní mechanismy a streamování v MCP

Tato část se věnuje různým transportním mechanismům dostupným v MCP a jejich úloze při zajištění streamovacích funkcí pro komunikaci mezi klienty a servery v reálném čase.

### Co je transportní mechanismus?

Transportní mechanismus určuje, jak se vyměňují data mezi klientem a serverem. MCP podporuje několik typů transportu pro různá prostředí a požadavky:

- **stdio**: Standardní vstup/a výstup, vhodné pro místní nástroje a nástroje příkazového řádku. Jednoduché, ale nevhodné pro web nebo cloud.
- **HTTP+SSE**: Starší vzdálený transport, v MCP zastaralý `2025-03-26`
    a nahrazený transportem Streamable HTTP. Nepoužívejte jej v nových implementacích.
- **Streamable HTTP**: Moderní streamovací transport založený na HTTP, který podporuje oznámení a lepší škálovatelnost. Doporučuje se pro většinu produkčních a cloudových scénářů.

### Srovnávací tabulka

Prohlédněte si srovnávací tabulku níže a seznamte se s rozdíly mezi těmito transportními mechanismy:

| Transport | Stav | Oznámení | Typické použití |
|---|---|---|---|
| stdio | Aktuální | Ano | Místní podprocesy |
| HTTP+SSE | Zastaralý | Ano | Starší vzdálené implementace |
| Streamable HTTP | Aktuální | Ano | Vzdálené a cloudové servery |

> **Tip:** Volba správného transportu ovlivňuje výkon, škálovatelnost a uživatelské prostředí. **Streamable HTTP** se doporučuje pro moderní, škálovatelné aplikace připravené pro cloud.

Standardními transporty jsou stdio a Streamable HTTP. HTTP+SSE se objevuje pouze ve
starších příkladech.

## Streamování: principy a motivace

Pochopení základních principů a motivace streamování je nezbytné pro implementaci efektivních systémů komunikace v reálném čase.

**Streamování** je technika síťového programování, která umožňuje odesílat a přijímat data po malých, snadno zpracovatelných částech nebo jako posloupnost událostí, místo čekání na dokončení celé odpovědi. To je zvláště užitečné pro:

- Velké soubory nebo datové sady.
- Aktualizace v reálném čase (např. chat, indikátory průběhu).
- Dlouhotrvající výpočty, během nichž chcete uživatele průběžně informovat.

Zde jsou základní informace, které potřebujete o streamování:

- Data se doručují postupně, nikoli všechna najednou.
- Klient může data zpracovávat hned po jejich příchodu.
- Snižuje vnímanou latenci a zlepšuje uživatelské prostředí.

### Proč používat streamování?

Důvody pro použití streamování jsou následující:

- Uživatelé dostávají zpětnou vazbu okamžitě, ne až na konci
- Umožňuje aplikace v reálném čase a responzivní uživatelská rozhraní
- Efektivnější využití síťových a výpočetních prostředků

### Příklad: aktuální streamování v MCP a obecné streamování HTTP

Příklad v Pythonu používá aktuální MCP. Krátké srovnání s Java WebFlux
níže se týká obecného HTTP, **nikoli implementace MCP**: jeho koncový bod GET
neimplementuje zjišťování, nástroje ani metadata požadavků. Pro úplné aktuální
implementace MCP v Javě použijte [průvodce serverem a klientem](solution/java/README.md),
který během `calculate` volání nástroje hlásí průběh.

#### Python

**Server (Python s oficiální aplikací MCP HTTP):**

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

**Klient (Python s oficiálním klientem MCP):**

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

Server odešle tři oznámení o průběhu a poté vrátí jeden úplný výsledek
nástroje. SDK spravuje proud odpovědi POST a přiřazuje oznámení o průběhu
zpětnému volání daného volání. Není potřeba závislost na `requests` ani FastAPI.

#### Java

**Server (Java se Spring Boot a Server-Sent Events):**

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

**Klient (Java s klientem Spring WebFlux WebClient):**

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

**Poznámky k implementaci v Javě:**

- Používá reaktivní sadu Spring Boot s `Flux` pro streamování
- `ServerSentEvent` zajišťuje strukturované streamování událostí s typy událostí
- `WebClient` s `bodyToFlux()` umožňuje reaktivní zpracování streamu
- `delayElements()` simuluje dobu zpracování mezi událostmi
- Události mohou mít typy (`info`, `result`) pro snadnější zpracování klientem

### Srovnání: klasické streamování a streamování MCP

Rozdíly mezi klasickým streamováním a streamováním v MCP lze znázornit takto:

| Funkce                | Klasické streamování HTTP         | Streamování MCP (Oznámení)      |
|------------------------|-------------------------------|-------------------------------------|
| Hlavní odpověď          | Po částech                       | Jedna, na konci                      |
| Aktualizace průběhu       | Odesílají se jako části dat           | Odesílají se jako oznámení               |
| Požadavky na klienta    | Musí zpracovávat proud           | Zpětné volání průběhu v SDK pro každé volání      |
| Použití               | Velké soubory, proudy tokenů AI | Průběh vázaný na požadavek             |

### Doporučení

Zvolte obecný koncový bod HTTP, například `/calculate`
srovnávací příklad, nebo MCP podle smlouvy s klientem. Obecný koncový bod může vyhovovat
jednoduchým datovým proudům; oznámení o průběhu MCP pomáhají hlásit stav
dlouhotrvajících volání nástrojů a přitom zachovat samostatný konečný výsledek.

## Streamování v MCP

V MCP zůstává konečná odpověď nástroje úplným výsledkem JSON-RPC.
Během zpracování požadavku může jeho proud odpovědi obsahovat
`notifications/progress` zprávy propojené s tokenem průběhu daného požadavku.

### Jak to funguje

Hlavní výsledek se stále odesílá jako jediná odpověď. Během zpracování však lze odesílat samostatné zprávy s oznámeními, a klienta tak průběžně informovat. Klient musí umět tato oznámení zpracovat a zobrazit.

### Cvičení: zpracování průběhu vázaného na požadavek

Spusťte [místní server v Pythonu](./solution/python/README.md). Tento klient
používá nástroj přítomný v repozitáři, místo aby předpokládal, že externí `process_files` hostovaná služba podporuje aktuální specifikaci. Žádná data neopustí loopback.
Při použití CPythonu 3.13.17 a aktivovaného virtuálního prostředí nainstalujte SDK:

Uložte tento kód do souboru

```sh
python -m pip install "mcp==2.3.0"
```

a spusťte jej `progress_client.py` Očekávejte tři postupně se zvyšující aktualizace průběhu a poté úplný výsledek souboru. `python progress_client.py`:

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

Skript kontroluje
, protože nástroj může selhat, i když HTTP funguje. `is_error` Průběh náleží této odpovědi POST; není potřeba trvalá protokolová relace,
samostatný proud GET ani identifikátor relace.
Co je oznámení?

## Řekli jsme „oznámení“ — co to znamená v kontextu MCP?

Oznámení je zpráva JSON-RPC, která nemá

a nedostává `id` odpověď. MCP používá oznámení pro průběh, zrušení a
další jednosměrné události.
MCP

nemá inicializační výměnu ani `2026-07-28` . SDK odesílá metadata požadavku nezávisle
`notifications/initialized`při každé operaci.
Oznámení vypadá jako následující zpráva JSON:

Klient předává token průběhu v metadatech zahajovacího požadavku.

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

Místo ručního vytváření tokenů používejte zpětná volání průběhu SDK.
Průběh není mimopásmový kanál: náleží aktivnímu požadavku.
Pro diagnostiku používejte stderr u stdio nebo strukturovanou observabilitu, například
OpenTelemetry, nikoli zastaralou funkci protokolového zaznamenávání v protokolu.
Implementace oznámení v MCP

## Chcete-li v MCP implementovat oznámení, musíte nastavit serverovou i klientskou stranu tak, aby zpracovávaly aktualizace v reálném čase. Aplikace tak může uživatelům poskytovat okamžitou zpětnou vazbu při dlouhotrvajících operacích.

Strana serveru: odesílání oznámení

### Začněme stranou serveru. V MCP definujete nástroje, které mohou během zpracování požadavků odesílat oznámení. Server k odesílání zpráv klientovi používá objekt kontextu

obvykle (. `ctx`) Python

#### Nástroj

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

hlásí průběh při zpracování souborů. `process_files` odesílá
`ctx.report_progress(...)` ; nepoužívá `notifications/progress`zastaralé zpětné volání protokolování.
Ponechte streamování odpovědi HTTP povolené, aby mohl být hlášen průběh, a při volání nástroje předejte

. Server přítomný v repozitáři spustíte takto:
`progress_callback` .NET

```python
# app was built with stateless_http=True and Host/Origin checks.
import uvicorn
uvicorn.run(app, host="127.0.0.1", port=8000)
```

#### V tomto příkladu pro .NET je nástroj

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

označen atributem `ProcessFiles` a při zpracování každého souboru odesílá klientovi tři oznámení o průběhu. SDK automaticky vloží parametr `[McpServerTool]` . Ten `IProgress<ProgressNotificationValue>` se neobjeví ve schématu vstupu nástroje (a každé volání)odešle klientovi zprávu `progress.Report(...)` . `notifications/progress` Chcete-li v serveru MCP pro .NET povolit oznámení, ujistěte se, že používáte transport Streamable HTTP z balíčku

: `ModelContextProtocol.AspNetCore` Strana klienta: příjem oznámení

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

### Klient musí implementovat obslužnou funkci zpráv, která oznámení zpracuje a zobrazí hned po jejich příchodu.

Python

#### V

klientovi cvičení [se zpracovává průběh volání. Explicitní zjišťování přes protokol wire načte](#exercise-consume-request-scoped-progress),
`show_progress` schopnosti serveru před
; SDK přiřazuje aktualizace `call_tool`zahajovacímu požadavku.
.NET

#### V tomto příkladu pro .NET klient předává obslužnou funkci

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

do `IProgress<ProgressNotificationValue>`
. SDK připojí k požadavku token průběhu `CallToolAsync`a směruje odpovídající zprávy
této obslužné funkci. `notifications/progress` Plánování zpětných volání může ovlivnit, kdy se výstup zobrazí. Pro jiné typy oznámení můžete zaregistrovat obslužnou funkci pomocí
.
U Streamable HTTP ponechte streamování odpovědi povolené a pro požadavek poskytněte zpětné volání průběhu. Oznámení podporuje také stdio. `client.RegisterNotificationHandler(...)`.

Oznámení o průběhu a scénáře
Tato část vysvětluje pojem oznámení o průběhu v MCP, jejich význam a způsob implementace pomocí Streamable HTTP. Najdete zde také praktické zadání, které vám pomůže upevnit si znalosti.

## Oznámení o průběhu jsou zprávy v reálném čase, které server odesílá klientovi během dlouhotrvajících operací. Místo čekání na dokončení celého procesu server průběžně informuje klienta o aktuálním stavu. To zvyšuje transparentnost, zlepšuje uživatelské prostředí a usnadňuje ladění.

Příklad

Jak implementovat oznámení o průběhu

**Zde je postup, jak implementovat oznámení o průběhu v MCP::**

```text

"Processing document 1/10"
"Processing document 2/10"
...
"Processing complete!"

```

### Na serveru

Používejte

- **jako:** při zpracování každé položky a před vrácením konečného výsledku. `ctx.report_progress(progress, total, message)` Na klientovi
  Implementujte obslužnou funkci zpráv, která naslouchá oznámením a zobrazuje je hned po jejich příchodu. Tato funkce rozlišuje oznámení od konečného výsledku.
- **Cvičení:** obsahuje úplného klienta v Pythonu a odkaz na jeho server.

Bezpečnostní aspekty [Bezpečnost by měla být nejvyšší prioritou při implementaci jakéhokoli serveru, zvláště při použití transportů založených na HTTP, jako je Streamable HTTP v MCP.](#exercise-consume-request-scoped-progress) Při implementaci serverů MCP s transporty založenými na HTTP je bezpečnost zásadní a vyžaduje pečlivou pozornost věnovanou různým způsobům útoku a ochranným mechanismům.
Přehled

## Bezpečnost je klíčová při zpřístupňování serverů MCP přes HTTP. Streamable HTTP přináší nové oblasti možných útoků a vyžaduje pečlivou konfiguraci.

Zde je několik důležitých bezpečnostních hledisek:

Ověřování hostitele a Origin

### Ověřte hostitele HTTP a případnou hlavičku

podle požadavků transportu, abyste pomohli bránit útokům opětovného navázání DNS.

Kontroly Origin nejsou ověřováním totožnosti; klienti mimo prohlížeč mohou hlavičku vynechat.

- **Vazba na loopback**: Pro místní vývoj navažte server na adresu loopbacku, `Origin`
  například
  místo na veřejné rozhraní.
- **Ověřování totožnosti**: V produkčních nasazeních implementujte ověřování totožnosti,
  např. pomocí klíčů API nebo OAuth. `127.0.0.1` CORS
- **Nakonfigurujte sdílení prostředků mezi různými zdroji**: CORS (tak, aby zásady omezovaly přístup.) HTTPS
- **V produkci používejte HTTPS k šifrování provozu.**: Osvědčené postupy (Dále uvádíme několik osvědčených postupů, které je vhodné dodržovat při zabezpečování serveru MCP pro streamování:) Nikdy nedůvěřujte příchozím požadavkům bez ověření.
- **Sledujte přístup a chyby, ale nezaznamenávejte přihlašovací údaje ani citlivé vstupy.**: Pravidelně aktualizujte závislosti, abyste opravili bezpečnostní zranitelnosti.

### Výzvy

Při zabezpečování serverů MCP pro streamování se setkáte s několika výzvami:

- Vyvážení bezpečnosti a snadného vývoje
- Zajištění kompatibility s různými prostředími klientů
- Přechod z SSE na Streamable HTTP

### Upgradování z SSE na Streamable HTTP

Dbejte na vyvážení bezpečnosti a snadného vývoje

- Zajistěte kompatibilitu s různými prostředími klientů
- Upgradujte z SSE na Streamable HTTP

## Závěr

Pro aplikace využívající zastaralý přenos HTTP+SSE přejděte na Streamable
HTTP. Server-Sent Events (SSE) zůstávají formátem odpovědi v rámci Streamable HTTP.

### Proč přejít na novější verzi?

Pro vzdálené servery MCP používejte moderní Streamable HTTP. SSE může stále přenášet
průběh v odpovědi POST; není to důvod zachovávat zastaralý samostatný
přenos HTTP+SSE ani stavovou relaci protokolu.

### Postup migrace

Postup migrace z HTTP+SSE na Streamable HTTP:

- **Aktualizujte server** na bezstavovou HTTP aplikaci uvedenou v řešení v repozitáři.
- **Nastavte klienta** na `2026-07-28` a výslovně zjišťujte skutečné schopnosti.
- **Připojte zpětné volání pro průběh** ke každému dlouho trvajícímu volání nástroje.
- **Otestujte kontrakt protokolu**: metadata požadavku, směrovací hlavičky, úplné výsledky,
  chyby nepodporované verze a kontroly hlaviček Host/a Origin.

### Zachování kompatibility

Tyto ukázky odmítají zastaralé vyjednávání namísto tichého přechodu na starší verzi.
Migrujte klienty a servery společně. Pokud je vyžadován samostatný produkční endpoint
pro kompatibilitu, izolujte jej a zdokumentujte jeho vyřazení; není součástí
těchto ukázek podle aktuální specifikace.

### Výzvy

Během migrace se zaměřte na následující výzvy:

- Zajistit aktualizaci všech klientů
- Zohlednit rozdíly v doručování oznámení

### Zadání: Vytvořte vlastní streamovací aplikaci MCP

**Scénář:**
Vytvořte server a klienta MCP, kde server zpracovává seznam položek (např. souborů nebo dokumentů) a po zpracování každé položky odešle oznámení. Klient by měl každé oznámení zobrazit hned po jeho přijetí.

**Postup:**

1. Implementujte nástroj serveru, který zpracovává seznam a odesílá oznámení za každou položku.
2. Implementujte klienta se zpětným voláním pro průběh každého volání, které zobrazuje aktualizace.
3. Otestujte implementaci spuštěním serveru i klienta a sledujte oznámení.

[Řešení](./solution/README.md)

## Shrnutí

Streamable HTTP odesílá samostatné požadavky a může vracet oznámení o průběhu
během zpracování požadavku. Ukázky s místní smyčkou zpětného volání potřebují
před nasazením na vzdálené prostředí další bezpečnostní opatření.

## Ověřte si znalosti

Kam přicházejí oznámení o průběhu vázaná na požadavek? Do datového proudu odpovědi
k požadavku, který je vyvolal, a to před jeho konečnou odpovědí.

## Další četba a co dál?

Chcete-li pokračovat v poznávání streamování MCP a rozšířit své znalosti, tato část nabízí další zdroje a doporučené kroky k vytváření pokročilejších aplikací.

### Další četba

- [Microsoft: Čtení datových proudů odpovědí HTTP v .NET](https://learn.microsoft.com/dotnet/fundamentals/networking/http/httpclient#handle-an-http-response)
- [Microsoft: Server-Sent Events (SSE)](https://learn.microsoft.com/azure/application-gateway/for-containers/server-sent-events?tabs=server-sent-events-gateway-api&WT.mc_id=%3Fwt.mc_id%3DMVP_452430)
- [Microsoft: CORS v ASP.NET Core](https://learn.microsoft.com/aspnet/core/security/cors?view=aspnetcore-8.0&WT.mc_id=%3Fwt.mc_id%3DMVP_452430)
- [Python requests: Streamování požadavků](https://requests.readthedocs.io/en/latest/user/advanced/#streaming-requests)

### Co dál?

- Vyzkoušejte vytvářet pokročilejší nástroje MCP využívající streamování pro analýzu v reálném čase, chat nebo společné úpravy.
- Prozkoumejte integraci streamování MCP s frontendovými frameworky (React, Vue atd.) pro živé aktualizace uživatelského rozhraní.
- Další téma: [Ladění pomocí MCP Inspector](../13-mcp-inspector/README.md).
- Volitelné: [Použijte Microsoft Foundry Toolkit](../07-aitk/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->