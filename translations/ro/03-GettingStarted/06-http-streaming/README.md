# HTTP transmisibil cu Model Context Protocol (MCP)

Această lecție se bazează pe [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nivel:** Începător. **Durată estimată:** 45–90 de minute, fără a include configurarea.
**Condiție prealabilă:** [Transportul stdio](../05-stdio-server/README.md) și
cunoștințe de bază despre HTTP.

**Parcurs:** [Anterior: transportul stdio](../05-stdio-server/README.md) |
[Următorul: MCP Inspector](../13-mcp-inspector/README.md).

Această lecție prezintă transmiterea în flux cu Streamable HTTP. Exemplele locale folosesc
HTTP pe adresa loopback; o implementare la distanță necesită HTTPS și autorizare adecvată
și controale de rețea. Vei explora transporturile, notificările de progres și
migrarea de la transportul HTTP+SSE mai vechi.

## Ce vei învăța

- Să alegi între stdio și Streamable HTTP pentru o implementare.
- Să explici notificările de progres asociate unei cereri.
- Să rulezi un exemplu HTTP local și să identifici controalele necesare pentru o implementare la distanță.

> [!NOTE]
> Soluțiile incluse în depozit vizează **specificația MCP `2026-07-28`**.
> Cererile Streamable HTTP actuale sunt autonome
> cereri POST cu `MCP-Protocol-Version` și `Mcp-Method` antete, plus
> `Mcp-Name` acolo unde este necesar. Consultă
> [Noutăți în MCP: specificația 2026-07-28](../../01-CoreConcepts/mcp-2026-07-28.md)
> înainte de a folosi aceste exemple într-o implementare nouă.

## Mecanisme de transport și transmitere în flux în MCP

Această secțiune explorează diferitele mecanisme de transport disponibile în MCP și rolul lor în activarea funcționalităților de transmitere în flux pentru comunicarea în timp real dintre clienți și servere.

### Ce este un mecanism de transport?

Un mecanism de transport definește modul în care se schimbă datele între client și server. MCP acceptă mai multe tipuri de transport pentru diferite medii și cerințe:

- **stdio**: Intrare standard/ieșire standard, potrivită pentru instrumente locale și bazate pe CLI. Simplă, dar nepotrivită pentru web sau cloud.
- **HTTP+SSE**: Transportul la distanță vechi, depreciat în MCP `2025-03-26`
    și înlocuit cu Streamable HTTP. Nu îl folosi pentru implementări noi.
- **Streamable HTTP**: Transport modern de transmitere în flux bazat pe HTTP, care acceptă notificări și oferă o scalabilitate mai bună. Recomandat pentru majoritatea scenariilor de producție și cloud.

### Tabel comparativ

Consultă tabelul comparativ de mai jos pentru a înțelege diferențele dintre aceste mecanisme de transport:

| Transport | Stare | Notificări | Utilizare tipică |
|---|---|---|---|
| stdio | Actual | Da | Procese secundare locale |
| HTTP+SSE | Depreciat | Da | Implementări la distanță vechi |
| Streamable HTTP | Actual | Da | Servere la distanță și cloud |

> **Sfat:** Alegerea transportului potrivit influențează performanța, scalabilitatea și experiența utilizatorului. **Streamable HTTP** este recomandat pentru aplicații moderne, scalabile și pregătite pentru cloud.

Transporturile standard sunt stdio și Streamable HTTP. HTTP+SSE apare doar în
exemplele mai vechi.

## Transmiterea în flux: concepte și motivație

Înțelegerea conceptelor fundamentale și a motivațiilor din spatele transmiterii în flux este esențială pentru implementarea unor sisteme eficiente de comunicare în timp real.

**Transmiterea în flux** este o tehnică de programare în rețea care permite trimiterea și primirea datelor în fragmente mici, ușor de gestionat, sau ca secvență de evenimente, în loc să se aștepte până când întregul răspuns este gata. Este deosebit de utilă pentru:

- Fișiere sau seturi de date mari.
- Actualizări în timp real (de exemplu, chat, bare de progres).
- Calcule de lungă durată, când vrei să informezi utilizatorul pe parcurs.

Iată ce trebuie să știi despre transmiterea în flux, la nivel general:

- Datele sunt livrate progresiv, nu toate deodată.
- Clientul poate procesa datele pe măsură ce sosesc.
- Reduce latența percepută și îmbunătățește experiența utilizatorului.

### De ce să folosești transmiterea în flux?

Iată motivele pentru care se folosește transmiterea în flux:

- Utilizatorii primesc feedback imediat, nu doar la final
- Permite aplicații în timp real și interfețe de utilizator receptive
- Utilizare mai eficientă a resurselor de rețea și de calcul

### Exemplu: transmiterea actuală în flux din MCP și transmiterea generică în flux prin HTTP

Exemplul Python folosește MCP actual. Comparația scurtă cu Java WebFlux
de mai jos este HTTP generic, **nu o implementare MCP**: punctul său final GET
nu implementează descoperirea, instrumentele sau metadatele cererii. Pentru implementări
complete și actuale de MCP în Java, folosește [ghidul pentru server și client](solution/java/README.md),
care raportează progresul în timpul unui `calculate` apel de instrument.

#### Python

**Server (Python, folosind aplicația HTTP oficială MCP):**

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

**Client (Python, folosind clientul MCP oficial):**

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

Serverul raportează trei notificări de progres înainte de a returna un singur rezultat
complet al instrumentului. SDK-ul gestionează fluxul răspunsului POST și asociază progresul
cu funcția de apel invers aferentă apelului. Nu este necesară o dependență de `requests` sau FastAPI.

#### Java

**Server (Java, folosind Spring Boot și Server-Sent Events):**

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

**Client (Java, folosind WebClient din Spring WebFlux):**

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

**Note despre implementarea în Java:**

- Folosește stiva reactivă a Spring Boot cu `Flux` pentru transmiterea în flux
- `ServerSentEvent` oferă transmitere structurată a evenimentelor cu tipuri de evenimente
- `WebClient` cu `bodyToFlux()` permite consumul reactiv al fluxului
- `delayElements()` simulează timpul de procesare dintre evenimente
- Evenimentele pot avea tipuri (`info`, `result`) pentru o gestionare mai bună de către client

### Comparație: transmiterea clasică în flux față de cea din MCP

Diferențele dintre modul clasic de transmitere în flux și modul în care funcționează în MCP pot fi prezentate astfel:

| Caracteristică                | Transmitere clasică în flux prin HTTP         | Transmitere în flux MCP (Notificări)      |
|------------------------|-------------------------------|-------------------------------------|
| Răspunsul principal          | Fragmentat                       | Un singur răspuns, la final                      |
| Actualizări de progres       | Trimise ca fragmente de date           | Trimise ca notificări               |
| Cerințe pentru client    | Trebuie să proceseze fluxul           | Funcție de apel invers pentru progres în SDK, per apel      |
| Caz de utilizare               | Fișiere mari, fluxuri de tokenuri AI | Progres asociat unei cereri             |

### Recomandări

Alege între un punct final HTTP generic, precum comparația `/calculate`
din Java, și MCP, în funcție de contractul clientului. Un punct final generic poate fi potrivit pentru
fluxuri simple de date; notificările de progres MCP ajută la raportarea stării
apelurilor de instrumente de lungă durată, păstrând separat rezultatul final.

## Transmiterea în flux în MCP

În MCP, răspunsul final al instrumentului rămâne un rezultat JSON-RPC complet.
Cât timp o cerere este în curs de procesare, fluxul răspunsului poate transporta
`notifications/progress` mesaje asociate tokenului de progres al cererii respective.

### Cum funcționează

Rezultatul principal este trimis în continuare ca un singur răspuns. Totuși, în timpul procesării pot fi trimise notificări ca mesaje separate, actualizând astfel clientul în timp real. Clientul trebuie să poată gestiona și afișa aceste notificări.

### Exercițiu: consumarea progresului asociat unei cereri

Pornește [serverul Python local](./solution/python/README.md). Acest client
folosește instrumentul inclus în depozit, în loc să presupună că un serviciu extern `process_files` găzduit acceptă specificația actuală. Nicio dată nu părăsește adresa loopback.
Cu CPython 3.13.17 și un mediu virtual activat, instalează SDK-ul:

Salvează acest fișier ca

```sh
python -m pip install "mcp==2.3.0"
```

și rulează `progress_client.py` Așteaptă-te la trei actualizări de progres succesive, urmate de rezultatul complet al fișierului. `python progress_client.py`:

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

Scriptul verifică
deoarece un instrument poate eșua chiar dacă HTTP reușește. `is_error` Progresul aparține acestui răspuns POST; nu este nevoie de o sesiune de protocol persistentă,
de un flux GET independent sau de un identificator de sesiune.
Ce este o notificare?

## Am spus „notificare”; ce înseamnă acest lucru în contextul MCP?

O notificare este un mesaj JSON-RPC care nu are un

și nu `id` primește un răspuns. MCP folosește notificările pentru progres, anulare și
alte evenimente unidirecționale.
MCP

nu are o secvență inițială de negociere sau `2026-07-28` . SDK-ul trimite metadatele cererii în mod independent
`notifications/initialized`pentru fiecare operație.
O notificare arată astfel, ca mesaj JSON:

Clientul furnizează tokenul de progres în metadatele cererii inițiale.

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

Folosește funcțiile de apel invers pentru progres din SDK, în loc să creezi manual tokenuri.
Progresul nu este un canal în afara benzii: aparține cererii active.
Pentru diagnosticare, folosește stderr cu stdio sau observabilitate structurată, precum
OpenTelemetry, nu funcționalitatea de înregistrare în jurnal a protocolului, care este depreciată.
Implementarea notificărilor în MCP

## Pentru a implementa notificările în MCP, trebuie să configurezi atât serverul, cât și clientul pentru a gestiona actualizările în timp real. Astfel, aplicația poate oferi utilizatorilor feedback imediat în timpul operațiilor de lungă durată.

Pe server: trimiterea notificărilor

### Să începem cu partea de server. În MCP, definești instrumente care pot trimite notificări în timp ce procesează cereri. Serverul folosește obiectul context

de obicei (pentru a trimite mesaje clientului. `ctx`) Python

#### Instrumentul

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

raportează progresul în timpul procesării fișierelor. `process_files` trimite
`ctx.report_progress(...)` ; nu folosește `notifications/progress`apelul invers pentru înregistrarea în jurnal, care este depreciat.
Menține activă transmiterea în flux a răspunsului HTTP pentru progres și furnizează un

atunci când apelezi instrumentul. Serverul inclus în depozit rulează astfel:
`progress_callback` .NET

```python
# app was built with stateless_http=True and Host/Origin checks.
import uvicorn
uvicorn.run(app, host="127.0.0.1", port=8000)
```

#### În acest exemplu .NET, instrumentul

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

este marcat cu atributul `ProcessFiles` și trimite clientului trei notificări de progres pe măsură ce procesează fiecare fișier. SDK-ul injectează automat parametrul `[McpServerTool]` parametru automat `IProgress<ProgressNotificationValue>` acesta nu apare în schema de intrare a instrumentului (, iar fiecare)apel trimite clientului un mesaj `progress.Report(...)` . `notifications/progress` Pentru a activa notificările în serverul MCP .NET, asigură-te că folosești transportul Streamable HTTP din pachetul

: `ModelContextProtocol.AspNetCore` Pe client: primirea notificărilor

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

### Clientul trebuie să implementeze un gestionar de mesaje pentru a procesa și afișa notificările pe măsură ce sosesc.

Python

#### În clientul exercițiului

gestionează progresul apelului. Descoperirea explicită prin protocol instalează [capabilitățile serverului înainte de](#exercise-consume-request-scoped-progress),
`show_progress` ; SDK-ul asociază actualizările cu
cererea inițială. `call_tool`.NET
În acest exemplu .NET, clientul transmite un gestionar

#### către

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

. SDK-ul atașează un token de progres la cerere `IProgress<ProgressNotificationValue>`
și direcționează mesajele `CallToolAsync`corespunzătoare către acel gestionar.
Programarea apelurilor inverse poate influența momentul în care apare rezultatul. Pentru alte tipuri de notificări, `notifications/progress` poți înregistra un gestionar cu
Pentru Streamable HTTP, menține activă transmiterea în flux a răspunsului și furnizează un apel invers
pentru progres în cerere. Stdio acceptă și el notificări. `client.RegisterNotificationHandler(...)`.

Notificări de progres și scenarii
Această secțiune explică noțiunea de notificări de progres în MCP, importanța lor și modul de implementare cu Streamable HTTP. Vei găsi și un exercițiu practic pentru a-ți consolida înțelegerea.

## Notificările de progres sunt mesaje în timp real trimise de server către client în timpul operațiilor de lungă durată. În loc să aștepte finalizarea întregului proces, serverul informează clientul despre starea curentă. Astfel se îmbunătățesc transparența și experiența utilizatorului și se facilitează depanarea.

Exemplu

Cum se implementează notificările de progres

**Iată cum poți implementa notificări de progres în MCP::**

```text

"Processing document 1/10"
"Processing document 2/10"
...
"Processing complete!"

```

### Pe server

Folosește

- **ca:** pe măsură ce este procesat fiecare element, înainte de a returna rezultatul final. `ctx.report_progress(progress, total, message)` Pe client
  Implementează un gestionar de mesaje care ascultă notificările și le afișează pe măsură ce sosesc. Acest gestionar face distincția între notificări și rezultatul final.
- **Exercițiul:** include un client complet în Python și trimite către serverul acestuia.

Considerații de securitate [Securitatea trebuie să fie o prioritate de top la implementarea oricărui server, mai ales când se folosesc transporturi bazate pe HTTP, precum Streamable HTTP în MCP.](#exercise-consume-request-scoped-progress) La implementarea serverelor MCP cu transporturi bazate pe HTTP, securitatea devine o preocupare esențială, care necesită atenție sporită pentru mai mulți vectori de atac și mecanisme de protecție.
Prezentare generală

## Securitatea este esențială atunci când expui servere MCP prin HTTP. Streamable HTTP introduce noi suprafețe de atac și necesită o configurare atentă.

Iată câteva considerații importante de securitate:

Validarea Host și Origin

### Validează gazda HTTP și orice

antet, după cum cere transportul, pentru a contribui la protecția împotriva rebinding-ului DNS.

Verificările Origin nu reprezintă autentificare; clienții care nu sunt browsere pot omite antetul.

- **Asocierea la loopback**: Pentru dezvoltarea locală, asociază la o adresă loopback, `Origin`
  cum ar fi
  în locul unei interfețe publice.
- **Autentificare**: Implementează autentificarea
  de exemplu, chei API, OAuth `127.0.0.1` pentru implementările de producție.
- **CORS**: Configurează partajarea resurselor între origini (CORS) cu politici care restricționează accesul.
- **HTTPS**: Folosește HTTPS în producție pentru a cripta traficul. (Cele mai bune practici) În plus, iată câteva bune practici de urmat la implementarea securității în serverul MCP de transmitere în flux:
- **Nu avea niciodată încredere în cererile primite fără validare.**: Monitorizează accesul și erorile fără a înregistra acreditările sau datele sensibile introduse.

### Actualizează periodic dependențele pentru a remedia vulnerabilitățile de securitate.

Provocări

- Te vei confrunta cu câteva provocări la implementarea securității în serverele MCP de transmitere în flux:
- Echilibrarea securității cu ușurința dezvoltării
- Asigurarea compatibilității cu diverse medii client

### Actualizarea de la SSE la Streamable HTTP

Actualizarea de la SSE la Streamable HTTP

- Echilibrarea securității cu ușurința dezvoltării
- Asigurarea compatibilității cu diverse medii client

## Actualizarea de la SSE la Streamable HTTP

Pentru aplicațiile care folosesc transportul HTTP+SSE moștenit, migrați la Streamable
HTTP. Evenimentele trimise de server (SSE) rămân un format de răspuns în Streamable HTTP.

### De ce să faceți upgrade?

Folosiți Streamable HTTP modern pentru serverele MCP la distanță. SSE poate codifica în continuare
progresul într-un răspuns POST; acesta nu este un motiv pentru a păstra transportul autonom HTTP+SSE
învechit sau o sesiune de protocol.

### Pașii migrării

Iată cum să migrați de la HTTP+SSE la Streamable HTTP:

- **Actualizați serverul** la aplicația HTTP fără stare prezentată în soluția inclusă în depozit.
- **Fixați clientul** la `2026-07-28` și descoperiți explicit capabilitățile reale.
- **Atașați un callback de progres** la fiecare apel de instrument cu durată lungă.
- **Testați contractul wire**: metadatele cererii, antetele de rutare, rezultatele complete,
  erorile de versiune neacceptată și verificările pentru Host/Origin.

### Menținerea compatibilității

Aceste exemple resping negocierea moștenită în loc să revină în mod silențios la o versiune anterioară.
Migrați clienții și serverele împreună. Dacă este necesar un endpoint separat de compatibilitate
pentru producție, izolați-l și documentați retragerea acestuia; el nu face parte
din aceste exemple bazate pe specificația actuală.

### Provocări

Asigurați-vă că abordați următoarele provocări în timpul migrării:

- Asigurarea actualizării tuturor clienților
- Gestionarea diferențelor în livrarea notificărilor

### Temă: creați propria aplicație MCP cu streaming

**Scenariu:**
Creați un server și un client MCP, în care serverul procesează o listă de elemente (de exemplu, fișiere sau documente) și trimite o notificare pentru fiecare element procesat. Clientul trebuie să afișeze fiecare notificare pe măsură ce sosește.

**Pași:**

1. Implementați un instrument de server care procesează o listă și trimite notificări pentru fiecare element.
2. Implementați un client cu un callback de progres per apel pentru a afișa actualizările.
3. Testați implementarea rulând atât serverul, cât și clientul, și urmăriți notificările.

[Soluție](./solution/README.md)

## Rezumat

Streamable HTTP trimite cereri autonome și poate returna notificări de progres
în timp ce o cerere este în curs de procesare. Exemplele locale cu loopback au nevoie de
controale de securitate suplimentare înainte de implementarea la distanță.

## Verificați-vă cunoștințele

Unde sosesc notificările de progres asociate unei cereri? În fluxul de răspuns
pentru cererea care le-a produs, înainte de răspunsul final.

## Lecturi suplimentare și pașii următori

Pentru a vă continua parcursul cu streamingul MCP și a vă aprofunda cunoștințele, această secțiune oferă resurse suplimentare și pași următori recomandați pentru crearea unor aplicații mai avansate.

### Lecturi suplimentare

- [Microsoft: Citiți fluxurile de răspuns HTTP în .NET](https://learn.microsoft.com/dotnet/fundamentals/networking/http/httpclient#handle-an-http-response)
- [Microsoft: Evenimente trimise de server (SSE)](https://learn.microsoft.com/azure/application-gateway/for-containers/server-sent-events?tabs=server-sent-events-gateway-api&WT.mc_id=%3Fwt.mc_id%3DMVP_452430)
- [Microsoft: CORS în ASP.NET Core](https://learn.microsoft.com/aspnet/core/security/cors?view=aspnetcore-8.0&WT.mc_id=%3Fwt.mc_id%3DMVP_452430)
- [Python requests: Cereri cu streaming](https://requests.readthedocs.io/en/latest/user/advanced/#streaming-requests)

### Ce urmează?

- Încercați să creați instrumente MCP mai avansate, care folosesc streamingul pentru analiză în timp real, chat sau editare colaborativă.
- Explorați integrarea streamingului MCP cu framework-uri frontend (React, Vue etc.) pentru actualizări live ale interfeței.
- Urmează: [Depanarea cu MCP Inspector](../13-mcp-inspector/README.md).
- Opțional: [Folosiți Microsoft Foundry Toolkit](../07-aitk/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->