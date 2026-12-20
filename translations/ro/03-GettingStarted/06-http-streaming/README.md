# HTTP cu streaming și Model Context Protocol (MCP)

Această lecție se bazează pe [specificația MCP din 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nivel:** Începător. **Durată estimată:** 45–90 de minute, fără a include configurarea.
**Cerință preliminară:** [Transportul stdio](../05-stdio-server/README.md) și
cunoștințe de bază despre HTTP.

**Parcurs:** [Anterior: transportul stdio](../05-stdio-server/README.md) |
[Următorul: MCP Inspector](../13-mcp-inspector/README.md).

Această lecție prezintă streamingul prin HTTP cu streaming. Exemplele locale folosesc
HTTP pe loopback; o implementare la distanță necesită HTTPS și autorizare adecvată
și controale de rețea. Vei explora transporturile, notificările de progres și
migrarea de la vechiul transport HTTP+SSE.

## Ce vei învăța

- Să alegi între stdio și HTTP cu streaming pentru o implementare.
- Să explici notificările de progres asociate unei cereri.
- Să rulezi un exemplu HTTP local și să identifici controalele necesare pentru o implementare la distanță.

> [!NOTE]
> Soluțiile incluse în depozit vizează **Specificația MCP `2026-07-28`**.
> Cererile actuale HTTP cu streaming sunt autonome
> cereri POST cu `MCP-Protocol-Version` și `Mcp-Method` antete, plus
> `Mcp-Name` acolo unde este necesar. Consultă
> [Ce s-a schimbat în MCP: specificația din 2026-07-28](../../01-CoreConcepts/mcp-2026-07-28.md)
> înainte de a folosi aceste exemple într-o implementare nouă.

## Mecanisme de transport și streaming în MCP

Această secțiune explorează diferitele mecanisme de transport disponibile în MCP și rolul lor în facilitarea capabilităților de streaming pentru comunicarea în timp real între clienți și servere.

### Ce este un mecanism de transport?

Un mecanism de transport definește modul în care se schimbă datele între client și server. MCP acceptă mai multe tipuri de transport, pentru a se adapta diferitelor medii și cerințe:

- **stdio**: Intrare standard/și ieșire standard, potrivite pentru instrumente locale și bazate pe CLI. Simple, dar nepotrivite pentru web sau cloud.
- **HTTP+SSE**: Transportul vechi la distanță, depreciat în MCP `2025-03-26`
    și înlocuit cu HTTP cu streaming. Nu-l folosi pentru implementări noi.
- **HTTP cu streaming**: Transport modern de streaming bazat pe HTTP, care acceptă notificări și oferă o scalabilitate mai bună. Recomandat pentru majoritatea scenariilor de producție și cloud.

### Tabel comparativ

Consultă tabelul comparativ de mai jos pentru a înțelege diferențele dintre aceste mecanisme de transport:

| Transport | Stare | Notificări | Utilizare obișnuită |
|---|---|---|---|
| stdio | Actual | Da | Procese secundare locale |
| HTTP+SSE | Depreciat | Da | Implementări vechi la distanță |
| HTTP cu streaming | Actual | Da | Servere la distanță și cloud |

> **Sfat:** Alegerea transportului potrivit influențează performanța, scalabilitatea și experiența utilizatorului. **HTTP cu streaming** este recomandat pentru aplicații moderne, scalabile și pregătite pentru cloud.

Transporturile standard sunt stdio și HTTP cu streaming. HTTP+SSE apare doar în
exemple mai vechi.

## Streaming: concepte și motivație

Înțelegerea conceptelor fundamentale și a motivațiilor din spatele streamingului este esențială pentru implementarea unor sisteme eficiente de comunicare în timp real.

**Streamingul** este o tehnică de programare în rețea care permite trimiterea și primirea datelor în fragmente mici, ușor de gestionat, sau ca secvență de evenimente, în loc să aștepți pregătirea întregului răspuns. Acest lucru este util mai ales pentru:

- Fișiere mari sau seturi de date.
- Actualizări în timp real (de ex., chat, bare de progres).
- Calcule de lungă durată, pentru care vrei să ții utilizatorul la curent.

Iată ce trebuie să știi despre streaming, pe scurt:

- Datele sunt livrate progresiv, nu toate deodată.
- Clientul poate procesa datele pe măsură ce sosesc.
- Reduce latența percepută și îmbunătățește experiența utilizatorului.

### De ce să folosești streamingul?

Iată motivele pentru care se folosește streamingul:

- Utilizatorii primesc feedback imediat, nu doar la final
- Permite aplicații în timp real și interfețe reactive
- Utilizare mai eficientă a resurselor de rețea și de calcul

### Exemplu: streamingul actual din MCP și streamingul HTTP generic

Exemplul Python folosește MCP actual. Comparația scurtă cu Java WebFlux
de mai jos este HTTP generic, **nu o implementare MCP**: Punctul său final GET
nu implementează descoperirea, instrumentele sau metadatele cererilor. Pentru implementări
complete de MCP în Java, folosește ghidul pentru [server și client](solution/java/README.md),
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

**Client (Python, folosind clientul oficial MCP):**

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

Serverul raportează trei notificări de progres înainte de a returna un singur rezultat complet
al instrumentului. SDK-ul gestionează fluxul răspunsului POST și asociază progresul
cu funcția de callback a apelului. Nu este necesară o dependență de `requests` sau de FastAPI.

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

**Client (Java, folosind Spring WebFlux WebClient):**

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

- Folosește stiva reactivă Spring Boot cu `Flux` pentru streaming
- `ServerSentEvent` oferă streaming structurat de evenimente, cu tipuri de evenimente
- `WebClient` cu `bodyToFlux()` permite consumul reactiv al fluxului
- `delayElements()` simulează timpul de procesare dintre evenimente
- Evenimentele pot avea tipuri (`info`, `result`) pentru o gestionare mai bună de către client

### Comparație: streaming clasic și streaming MCP

Diferențele dintre modul „clasic” de funcționare a streamingului și modul în care funcționează în MCP pot fi ilustrate astfel:

| Caracteristică                | Streaming HTTP clasic         | Streaming MCP (Notificări)      |
|------------------------|-------------------------------|-------------------------------------|
| Răspuns principal          | Fragmentat                       | Un singur răspuns, la final                      |
| Actualizări de progres       | Trimise ca fragmente de date           | Trimise ca notificări               |
| Cerințe pentru client    | Trebuie să proceseze fluxul           | Callback de progres SDK per apel      |
| Caz de utilizare               | Fișiere mari, fluxuri de tokenuri AI | Progres asociat cererii             |

### Recomandări

Alege între un punct final HTTP generic, precum `/calculate`
comparația Java, și MCP, în funcție de contractul clientului. Un punct final generic poate fi potrivit pentru
fluxuri simple de date; notificările de progres MCP ajută la raportarea stării
apelurilor de instrumente de lungă durată, păstrând separat rezultatul final.

## Streaming în MCP

În MCP, răspunsul final al instrumentului rămâne un rezultat JSON-RPC complet.
Cât timp o cerere este în curs, fluxul răspunsului său poate transporta
`notifications/progress` mesaje asociate tokenului de progres al cererii respective.

### Cum funcționează

Rezultatul principal este trimis în continuare ca un singur răspuns. Totuși, în timpul procesării pot fi trimise notificări ca mesaje separate, actualizând astfel clientul în timp real. Clientul trebuie să poată gestiona și afișa aceste notificări.

### Exercițiu: consumă progresul asociat unei cereri

Pornește [serverul Python local](./solution/python/README.md). Acest client
folosește instrumentul inclus în depozit, în loc să presupună că un serviciu extern `process_files` găzduit acceptă specificația actuală. Nicio dată nu părăsește loopback.
Cu CPython 3.13.17 și un mediu virtual activat, instalează SDK-ul:

Salvează acest conținut ca

```sh
python -m pip install "mcp==2.3.0"
```

și rulează `progress_client.py` Așteaptă-te să primești trei actualizări de progres crescătoare, urmate de rezultatul complet al fișierului. `python progress_client.py`:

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
deoarece un instrument poate eșua chiar dacă HTTP funcționează. `is_error` Progresul aparține acestui răspuns POST; nu este nevoie de o sesiune de protocol persistentă,
de un flux GET independent sau de un identificator de sesiune.
Ce este o notificare?

## Am spus „notificare”. Ce înseamnă acest lucru în contextul MCP?

O notificare este un mesaj JSON-RPC care nu are un

și nu `id` primește un răspuns. MCP folosește notificările pentru progres, anulare și
alte evenimente unidirecționale.
MCP

nu are un schimb inițial de mesaje pentru inițializare și nici `2026-07-28` . SDK-ul trimite metadatele cererii în mod independent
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

Folosește funcții de callback de progres din SDK, în loc să creezi manual tokenuri.
Progresul nu este un canal în afara benzii: aparține cererii active.
Pentru diagnosticare, folosește stderr cu stdio sau observabilitate structurată, precum
OpenTelemetry, nu funcționalitatea depreciată de jurnalizare a protocolului.
Implementarea notificărilor în MCP

## Pentru a implementa notificări în MCP, trebuie să configurezi atât serverul, cât și clientul pentru a gestiona actualizările în timp real. Astfel, aplicația poate oferi utilizatorilor feedback imediat în timpul operațiunilor de lungă durată.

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

raportează progresul în timp ce procesează fișierele. `process_files` trimite
`ctx.report_progress(...)` ; nu folosește `notifications/progress`callback-ul depreciat de jurnalizare.
Păstrează activ streamingul răspunsului HTTP pentru progres și furnizează un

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

este marcat cu atributul `ProcessFiles` și trimite clientului trei notificări de progres pe măsură ce procesează fiecare fișier. SDK-ul injectează automat parametrul `[McpServerTool]` în mod automat `IProgress<ProgressNotificationValue>` acesta nu apare în schema de intrare a instrumentului (, iar fiecare apel)trimite clientului un mesaj `progress.Report(...)` . `notifications/progress` Pentru a activa notificările în serverul MCP .NET, asigură-te că folosești transportul HTTP cu streaming din pachetul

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

#### În clientul

exercițiului [gestionează progresul apelului. Descoperirea explicită pe fir înregistrează](#exercise-consume-request-scoped-progress),
`show_progress` capabilitățile serverului înainte de
; SDK-ul asociază actualizările cu `call_tool`cererea inițială.
.NET

#### În acest exemplu .NET, clientul transmite un gestionar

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

către `IProgress<ProgressNotificationValue>`
. SDK-ul atașează un token de progres cererii `CallToolAsync`și direcționează mesajele
corespunzătoare către acel gestionar. `notifications/progress` Planificarea callback-urilor poate influența momentul în care apare rezultatul. Pentru alte tipuri de notificări, poți înregistra un gestionar cu
Pentru HTTP cu streaming, menține activ streamingul răspunsului și furnizează un callback de progres pentru cerere. Stdio acceptă, de asemenea, notificări.
Notificări de progres și scenarii `client.RegisterNotificationHandler(...)`.

Această secțiune explică noțiunea de notificări de progres în MCP, importanța lor și modul de implementare folosind HTTP cu streaming. Vei găsi, de asemenea, o temă practică pentru a-ți consolida cunoștințele.
Notificările de progres sunt mesaje în timp real trimise de server către client în timpul operațiunilor de lungă durată. În loc să aștepte încheierea întregului proces, serverul ține clientul la curent cu starea curentă. Acest lucru sporește transparența și îmbunătățește experiența utilizatorului, facilitând și depanarea.

## Exemplu

Cum se implementează notificările de progres

Iată cum poți implementa notificări de progres în MCP:

**Pe server:**

```text

"Processing document 1/10"
"Processing document 2/10"
...
"Processing complete!"

```

### Folosește

la procesarea fiecărui element, înainte de a returna rezultatul final.

- **Pe client:** Implementează un gestionar de mesaje care ascultă notificările și le afișează pe măsură ce sosesc. Acest gestionar diferențiază notificările de rezultatul final. `ctx.report_progress(progress, total, message)` Exercițiul
  include un client complet în Python și trimite la serverul acestuia.
- **Considerații de securitate:** Securitatea trebuie să fie o prioritate de top la implementarea oricărui server, în special când se folosesc transporturi bazate pe HTTP, precum HTTP cu streaming în MCP.

La implementarea serverelor MCP cu transporturi bazate pe HTTP, securitatea devine o preocupare esențială, care necesită atenție sporită față de mai multe vectori de atac și mecanisme de protecție. [Prezentare generală](#exercise-consume-request-scoped-progress) Securitatea este esențială când expui servere MCP prin HTTP. HTTP cu streaming introduce noi suprafețe de atac și necesită o configurare atentă.
Iată câteva considerații importante privind securitatea:

## Validarea gazdei și a originii

Validează gazda HTTP și orice antet

cerut de transport, pentru a contribui la apărarea împotriva rebindingului DNS.

### Verificările originii nu reprezintă autentificare; clienții care nu sunt browsere pot omite antetul.

Asociere la loopback

Pentru dezvoltarea locală, asociază serverul la o adresă loopback,

- **precum**: în locul unei interfețe publice. `Origin`
  Autentificare
  Implementează autentificarea
- **de ex., chei API, OAuth**: pentru implementările de producție.
  CORS `127.0.0.1` Configurează partajarea resurselor între origini
- **CORS**: cu politici care restricționează accesul. (HTTPS) Folosește HTTPS în producție pentru a cripta traficul.
- **Cele mai bune practici**: În plus, iată câteva bune practici de urmat la implementarea securității în serverul tău MCP cu streaming: (Nu te baza niciodată pe cererile primite fără să le validezi.) Monitorizează accesul și erorile fără a înregistra datele de autentificare sau intrări sensibile.
- **Actualizează periodic dependențele pentru a remedia vulnerabilitățile de securitate.**: Provocări

### Te vei confrunta cu câteva provocări la implementarea securității în serverele MCP cu streaming:

Găsirea echilibrului între securitate și ușurința dezvoltării

- Asigurarea compatibilității cu diverse medii client
- Migrarea de la SSE la HTTP cu streaming
- Implementarea de notificări de progres și scenarii

### Această secțiune explică noțiunea de notificări de progres în MCP, importanța lor și modul de implementare folosind HTTP cu streaming. Vei găsi, de asemenea, o temă practică pentru a-ți consolida cunoștințele.

Notificările de progres sunt mesaje în timp real trimise de server către client în timpul operațiunilor de lungă durată. În loc să aștepte încheierea întregului proces, serverul ține clientul la curent cu starea curentă. Acest lucru sporește transparența și îmbunătățește experiența utilizatorului, facilitând și depanarea.

- Echilibrarea securității cu ușurința dezvoltării
- Asigurarea compatibilității cu diverse medii client

## Migrarea de la SSE la HTTP cu streaming

Pentru aplicațiile care utilizează transportul HTTP+SSE vechi, migrați la Streamable
HTTP. Evenimente trimise de server (SSE) rămân un format de răspuns în cadrul Streamable HTTP.

### De ce să faceți upgrade?

Utilizați Streamable HTTP modern pentru serverele MCP la distanță. SSE poate în continuare să codifice
progresul într-un răspuns POST; acesta nu este un motiv pentru a păstra transportul
HTTP+SSE autonom, depreciat, sau o sesiune de protocol.

### Pașii migrării

Iată cum să migrați de la HTTP+SSE la Streamable HTTP:

- **Actualizați serverul** la aplicația HTTP fără stare prezentată în soluția inclusă în depozit.
- **Fixați versiunea clientului** la `2026-07-28` și descoperiți explicit capabilitățile reale.
- **Atașați un callback de progres** fiecărui apel de instrument de lungă durată.
- **Testați contractul de comunicare**: metadatele cererii, antetele de rutare, rezultatele complete,
  erorile de versiune nesuportată și verificările Host/și Origin.

### Menținerea compatibilității

Aceste exemple resping negocierea veche în loc să treacă în mod silențios la o versiune inferioară.
Migrați clienții și serverele împreună. Dacă este necesar un endpoint separat de compatibilitate
pentru producție, izolați-l și documentați retragerea sa; acesta nu face parte
din exemplele care respectă specificația curentă.

### Provocări

Asigurați-vă că abordați următoarele provocări în timpul migrării:

- Asigurarea actualizării tuturor clienților
- Gestionarea diferențelor de livrare a notificărilor

### Temă: construiți propria aplicație MCP cu flux de date

**Scenariu:**
Construiți un server și un client MCP, astfel încât serverul să proceseze o listă de elemente (de exemplu, fișiere sau documente) și să trimită o notificare pentru fiecare element procesat. Clientul trebuie să afișeze fiecare notificare pe măsură ce sosește.

**Pași:**

1. Implementați un instrument de server care procesează o listă și trimite notificări pentru fiecare element.
2. Implementați un client cu un callback de progres pentru fiecare apel, care să afișeze actualizările.
3. Testați implementarea rulând atât serverul, cât și clientul și observând notificările.

[Soluție](./solution/README.md)

## Rezumat

Streamable HTTP trimite cereri autonome și poate returna notificări de progres
în timp ce o cerere este în curs de execuție. Exemplele cu loopback local necesită
controale de securitate suplimentare înainte de implementarea la distanță.

## Verificați-vă cunoștințele

Unde sosesc notificările de progres asociate unei cereri? În fluxul de răspuns
pentru cererea care le-a produs, înainte de răspunsul final.

## Lecturi suplimentare și pașii următori

Pentru a vă continua parcursul cu fluxurile MCP și a vă aprofunda cunoștințele, această secțiune oferă resurse suplimentare și pași următori sugerați pentru crearea unor aplicații mai avansate.

### Lecturi suplimentare

- [Microsoft: Citirea fluxurilor de răspuns HTTP în .NET](https://learn.microsoft.com/dotnet/fundamentals/networking/http/httpclient#handle-an-http-response)
- [Microsoft: Evenimente trimise de server (SSE)](https://learn.microsoft.com/azure/application-gateway/for-containers/server-sent-events?tabs=server-sent-events-gateway-api&WT.mc_id=%3Fwt.mc_id%3DMVP_452430)
- [Microsoft: CORS în ASP.NET Core](https://learn.microsoft.com/aspnet/core/security/cors?view=aspnetcore-8.0&WT.mc_id=%3Fwt.mc_id%3DMVP_452430)
- [Python requests: Cereri cu flux de date](https://requests.readthedocs.io/en/latest/user/advanced/#streaming-requests)

### Ce urmează?

- Încercați să creați instrumente MCP mai avansate, care utilizează fluxuri de date pentru analize în timp real, chat sau editare colaborativă.
- Explorați integrarea fluxurilor MCP cu cadrele frontend (React, Vue etc.) pentru actualizări live ale interfeței.
- Următorul: [Depanarea cu MCP Inspector](../13-mcp-inspector/README.md).
- Opțional: [Utilizați Microsoft Foundry Toolkit](../07-aitk/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->