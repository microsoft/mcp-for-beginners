# HTTP Streamable con Model Context Protocol (MCP)

Questa lezione si basa sulla [specifica MCP 2026&#45;07&#45;28](https://modelcontextprotocol.io/specification/2026-07-28).

**Livello:** Principiante&#46; **Tempo stimato:** 45–90 minuti, esclusa la configurazione&#46;
**Prerequisito:** [Il trasporto stdio](../05-stdio-server/README.md) e
una conoscenza di base di HTTP&#46;

**Percorso:** [Precedente&#58; trasporto stdio](../05-stdio-server/README.md) |
[Successivo&#58; MCP Inspector](../13-mcp-inspector/README.md).

Questa lezione introduce lo streaming con HTTP Streamable&#46; Gli esempi locali usano
HTTP su loopback; una distribuzione remota richiede HTTPS e un&#39;autorizzazione appropriata
e controlli di rete&#46; Esaminerai i trasporti, le notifiche di avanzamento e la
migrazione dal precedente trasporto HTTP&#43;SSE&#46;

## Cosa imparerai

- Scegliere tra stdio e HTTP Streamable per una distribuzione&#46;
- Spiegare le notifiche di avanzamento associate alle singole richieste&#46;
- Eseguire un esempio HTTP locale e individuare i controlli necessari per una distribuzione remota&#46;

> [!NOTE]
> Le soluzioni incluse nel repository sono basate sulla **specifica MCP `2026-07-28`**.
> Le richieste HTTP Streamable attuali sono autonome&#58;
> richieste POST con `MCP-Protocol-Version` e `Mcp-Method` intestazioni, oltre a
> `Mcp-Name` ove richiesto&#46; Consulta
> [Novità in MCP&#58; la specifica 2026&#45;07&#45;28](../../01-CoreConcepts/mcp-2026-07-28.md)
> prima di usare questi esempi in una nuova implementazione&#46;

## Meccanismi di trasporto e streaming in MCP

Questa sezione esamina i diversi meccanismi di trasporto disponibili in MCP e il loro ruolo nel consentire funzionalità di streaming per la comunicazione in tempo reale tra client e server&#46;

### Che cos&#39;è un meccanismo di trasporto?

Un meccanismo di trasporto definisce il modo in cui i dati vengono scambiati tra client e server&#46; MCP supporta diversi tipi di trasporto per adattarsi a vari ambienti e requisiti&#58;

- **stdio**: input standard/e output, adatto agli strumenti locali e basati su CLI&#46; Semplice, ma non adatto al web o al cloud&#46;
- **HTTP+SSE**: Il trasporto remoto precedente, deprecato in MCP `2025-03-26`
    e sostituito da HTTP Streamable&#46; Non usarlo per nuove implementazioni&#46;
- **HTTP Streamable**: Trasporto di streaming moderno basato su HTTP, che supporta le notifiche e offre una migliore scalabilità&#46; Consigliato per la maggior parte degli scenari di produzione e cloud&#46;

### Tabella di confronto

Consulta la tabella di confronto qui sotto per comprendere le differenze tra questi meccanismi di trasporto&#58;

| Trasporto | Stato | Notifiche | Uso tipico |
|---|---|---|---|
| stdio | Attuale | Sì | Sottoprocessi locali |
| HTTP+SSE | Deprecato | Sì | Implementazioni remote legacy |
| HTTP Streamable | Attuale | Sì | Server remoti e cloud |

> **Suggerimento:** La scelta del trasporto giusto influisce su prestazioni, scalabilità ed esperienza utente&#46; **HTTP Streamable** è consigliato per applicazioni moderne, scalabili e pronte per il cloud&#46;

I trasporti standard sono stdio e HTTP Streamable&#46; HTTP&#43;SSE compare solo negli
esempi meno recenti&#46;

## Streaming&#58; concetti e motivazioni

Comprendere i concetti fondamentali e le motivazioni alla base dello streaming è essenziale per implementare sistemi efficaci di comunicazione in tempo reale&#46;

**Lo streaming** è una tecnica di programmazione di rete che consente di inviare e ricevere dati in blocchi piccoli e gestibili o come sequenza di eventi, invece di attendere che sia pronta un&#39;intera risposta&#46; È particolarmente utile per&#58;

- File o set di dati di grandi dimensioni&#46;
- Aggiornamenti in tempo reale (ad es&#46; chat, barre di avanzamento).
- Calcoli di lunga durata durante i quali si desidera tenere informato l&#39;utente&#46;

Ecco cosa occorre sapere sullo streaming in generale&#58;

- I dati vengono forniti progressivamente, non tutti insieme&#46;
- Il client può elaborare i dati man mano che arrivano&#46;
- Riduce la latenza percepita e migliora l&#39;esperienza utente&#46;

### Perché usare lo streaming?

Ecco i motivi per usare lo streaming&#58;

- Gli utenti ricevono feedback immediato, non solo al termine
- Consente applicazioni in tempo reale e interfacce utente reattive
- Uso più efficiente delle risorse di rete e di calcolo

### Esempio&#58; streaming HTTP generico e MCP attuale

L&#39;esempio Python usa MCP attuale&#46; Il breve confronto Java WebFlux
qui sotto riguarda HTTP generico, **non un&#39;implementazione MCP**: Il suo endpoint GET
non implementa il rilevamento, gli strumenti o i metadati delle richieste&#46; Per implementazioni
Java MCP complete e attuali, usa la guida [per server e client](solution/java/README.md),
che segnala l&#39;avanzamento durante una `calculate` chiamata allo strumento&#46;

#### Python

**Server (Python, con l&#39;app HTTP ufficiale di MCP):**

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

**Client (Python, con il client MCP ufficiale):**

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

Il server invia tre notifiche di avanzamento prima di restituire un unico risultato
completo dello strumento&#46; L&#39;SDK gestisce il flusso della risposta POST e associa l&#39;avanzamento
al callback della chiamata&#46; Non serve `requests` né una dipendenza da FastAPI&#46;

#### Java

**Server (Java, con Spring Boot e Server&#45;Sent Events):**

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

**Client (Java, con WebClient di Spring WebFlux):**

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

**Note sull&#39;implementazione Java:**

- Usa lo stack reattivo di Spring Boot con `Flux` per lo streaming
- `ServerSentEvent` fornisce uno streaming strutturato di eventi con tipi di evento
- `WebClient` con `bodyToFlux()` consente il consumo reattivo dello streaming
- `delayElements()` simula il tempo di elaborazione tra gli eventi
- Gli eventi possono avere tipi (`info`, `result`) per agevolarne la gestione da parte del client

### Confronto&#58; streaming classico e streaming MCP

Le differenze tra il funzionamento dello streaming in modalità &#34;classica&#34; e in MCP possono essere illustrate così&#58;

| Funzionalità                | Streaming HTTP classico         | Streaming MCP (Notifiche)      |
|------------------------|-------------------------------|-------------------------------------|
| Risposta principale          | Suddivisa in blocchi                       | Unica, al termine                      |
| Aggiornamenti sull&#39;avanzamento       | Inviati come blocchi di dati           | Inviati come notifiche               |
| Requisiti del client    | Deve elaborare il flusso           | Callback di avanzamento SDK per chiamata      |
| Caso d&#39;uso               | File di grandi dimensioni, flussi di token AI | Avanzamento associato alla richiesta             |

### Raccomandazioni

Scegli tra un endpoint HTTP generico, come il `/calculate`
confronto Java, e MCP in base al contratto del client&#46; Un endpoint generico può essere adatto a
semplici flussi di dati; le notifiche di avanzamento MCP aiutano a segnalare lo stato delle
chiamate a strumenti di lunga durata, mantenendo separato il risultato finale&#46;

## Streaming in MCP

In MCP, la risposta finale dello strumento rimane un risultato JSON&#45;RPC completo&#46;
Mentre una richiesta è in corso, il relativo flusso di risposta può trasportare
`notifications/progress` messaggi correlati al token di avanzamento di quella richiesta&#46;

### Come funziona

Il risultato principale viene comunque inviato come un&#39;unica risposta&#46; Tuttavia, durante l&#39;elaborazione possono essere inviati messaggi separati di notifica, aggiornando così il client in tempo reale&#46; Il client deve essere in grado di gestire e visualizzare queste notifiche&#46;

### Esercizio&#58; usare l&#39;avanzamento associato alla richiesta

Avvia il [server Python locale](./solution/python/README.md)&#46; Questo client
usa lo strumento incluso nel repository invece di presumere che un servizio `process_files` esterno ospitato supporti la specifica attuale&#46; Nessun dato esce da loopback&#46;
Con CPython 3&#46;13&#46;17 e un ambiente virtuale attivato, installa l&#39;SDK&#58;

Salvalo con questo nome&#58;

```sh
python -m pip install "mcp==2.3.0"
```

e avvialo con `progress_client.py` Aspettati tre aggiornamenti di avanzamento crescenti, seguiti dal risultato completo del file&#46; `python progress_client.py`:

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

Lo script controlla
perché uno strumento può non riuscire anche se HTTP ha esito positivo&#46; `is_error` L&#39;avanzamento appartiene a questa risposta POST; non servono una sessione di protocollo persistente,
un flusso GET autonomo o un identificatore di sessione&#46;
Che cos&#39;è una notifica?

## Abbiamo detto &#34;notifica&#34;&#58; cosa significa nel contesto di MCP?

Una notifica è un messaggio JSON&#45;RPC che non ha un

e non `id` riceve una risposta&#46; MCP usa le notifiche per l&#39;avanzamento, l&#39;annullamento e
altri eventi unidirezionali&#46;
MCP

non prevede una negoziazione iniziale di inizializzazione né `2026-07-28` &#46; L&#39;SDK invia i metadati della richiesta separatamente
`notifications/initialized`per ogni operazione&#46;
Una notifica è simile a questo messaggio JSON&#58;

Il client fornisce il token di avanzamento nei metadati della richiesta iniziale&#46;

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

Usa i callback di avanzamento dell&#39;SDK invece di creare token manualmente&#46;
L&#39;avanzamento non è un canale fuori banda&#58; appartiene alla richiesta attiva&#46;
Per la diagnostica, usa stderr con stdio oppure strumenti strutturati di osservabilità come
OpenTelemetry, non la funzionalità di registrazione del protocollo deprecata&#46;
Implementazione delle notifiche in MCP

## Per implementare le notifiche in MCP, devi configurare sia il server sia il client per gestire gli aggiornamenti in tempo reale&#46; In questo modo l&#39;applicazione può fornire agli utenti un feedback immediato durante le operazioni di lunga durata&#46;

Lato server&#58; inviare notifiche

### Cominciamo dal lato server&#46; In MCP, si definiscono strumenti che possono inviare notifiche durante l&#39;elaborazione delle richieste&#46; Il server usa l&#39;oggetto context

di solito (per inviare messaggi al client&#46; `ctx`) Python

#### Lo strumento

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

segnala l&#39;avanzamento durante l&#39;elaborazione dei file&#46; `process_files` invia
`ctx.report_progress(...)` ; non usa `notifications/progress`il callback di registrazione deprecato&#46;
Mantieni abilitato lo streaming della risposta HTTP per l&#39;avanzamento e fornisci un

quando chiami lo strumento&#46; Il server incluso nel repository viene eseguito così&#58;
`progress_callback` &#46;NET

```python
# app was built with stateless_http=True and Host/Origin checks.
import uvicorn
uvicorn.run(app, host="127.0.0.1", port=8000)
```

#### In questo esempio &#46;NET, lo strumento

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

è contrassegnato con l&#39;attributo `ProcessFiles` e invia al client tre notifiche di avanzamento mentre elabora ciascun file&#46; L&#39;SDK inserisce automaticamente il parametro `[McpServerTool]` ; `IProgress<ProgressNotificationValue>` non compare nello schema di input dello strumento (, e ogni)chiamata invia un messaggio `progress.Report(...)` al client&#46; `notifications/progress` Per abilitare le notifiche nel server MCP &#46;NET, assicurati di usare il trasporto HTTP Streamable dal pacchetto

&#58; `ModelContextProtocol.AspNetCore` Lato client&#58; ricevere notifiche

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

### Il client deve implementare un gestore di messaggi per elaborare e visualizzare le notifiche man mano che arrivano&#46;

Python

#### Nel client dell&#39;

esercizio [viene gestito l&#39;avanzamento della chiamata&#46; Il rilevamento esplicito sul protocollo installa](#exercise-consume-request-scoped-progress),
`show_progress` le capacità del server prima di
; l&#39;SDK associa gli aggiornamenti alla `call_tool`richiesta iniziale&#46;
&#46;NET

#### In questo esempio &#46;NET, il client passa un gestore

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

a `IProgress<ProgressNotificationValue>`
&#46; L&#39;SDK associa un token di avanzamento alla richiesta `CallToolAsync`e inoltra i messaggi
corrispondenti a quel gestore&#46; `notifications/progress` La pianificazione dei callback può influire sul momento in cui compare l&#39;output&#46; Per altri tipi di notifiche,
puoi registrare un gestore con
Per HTTP Streamable, mantieni abilitato lo streaming della risposta e fornisci un callback di avanzamento `client.RegisterNotificationHandler(...)`.

nella richiesta&#46; Anche stdio supporta le notifiche&#46;
Notifiche di avanzamento e scenari

## Questa sezione spiega il concetto di notifiche di avanzamento in MCP, la loro importanza e come implementarle con HTTP Streamable&#46; Troverai anche un esercizio pratico per consolidare quanto appreso&#46;

Le notifiche di avanzamento sono messaggi in tempo reale inviati dal server al client durante le operazioni di lunga durata&#46; Invece di attendere il completamento dell&#39;intero processo, il server aggiorna il client sullo stato corrente&#46; Ciò aumenta la trasparenza, migliora l&#39;esperienza utente e facilita il debug&#46;

Esempio

**Come implementare le notifiche di avanzamento:**

```text

"Processing document 1/10"
"Processing document 2/10"
...
"Processing complete!"

```

### Ecco come implementare le notifiche di avanzamento in MCP&#58;

Sul server

- **Usa:** a ogni elaborazione di un elemento, prima di restituire il risultato finale&#46; `ctx.report_progress(progress, total, message)` Sul client
  Implementa un gestore di messaggi che ascolti e visualizzi le notifiche man mano che arrivano&#46; Questo gestore distingue le notifiche dal risultato finale&#46;
- **L&#39;:** esercizio

include un client Python completo e rimanda al relativo server&#46; [Considerazioni sulla sicurezza](#exercise-consume-request-scoped-progress) La sicurezza deve essere una priorità assoluta quando si implementa qualsiasi server, soprattutto con trasporti basati su HTTP come HTTP Streamable in MCP&#46;
Quando si implementano server MCP con trasporti basati su HTTP, la sicurezza è fondamentale e richiede attenzione a diversi vettori di attacco e meccanismi di protezione&#46;

## Panoramica

La sicurezza è essenziale quando si espongono server MCP tramite HTTP&#46; HTTP Streamable introduce nuove superfici di attacco e richiede una configurazione attenta&#46;

Ecco alcune considerazioni importanti sulla sicurezza&#58;

### Convalida di Host e Origin

Convalida l&#39;host HTTP e qualsiasi intestazione

richiesta dal trasporto per contribuire a difendersi dal DNS rebinding&#46;

- **I controlli Origin non sono autenticazione; i client non basati su browser possono omettere l&#39;intestazione&#46;**: Binding su loopback `Origin`
  Per lo sviluppo locale, associa il server a un indirizzo loopback
  come
- **anziché a un&#39;interfaccia pubblica&#46;**: Autenticazione
  Implementa l&#39;autenticazione `127.0.0.1` ad es&#46; con chiavi API o OAuth
- **per le distribuzioni di produzione&#46;**: CORS (Configura la condivisione delle risorse tra origini) CORS
- **per limitare l&#39;accesso&#46;**: HTTPS (Usa HTTPS in produzione per cifrare il traffico&#46;) Procedure consigliate
- **Inoltre, ecco alcune procedure consigliate da seguire per implementare la sicurezza nel server MCP di streaming&#58;**: Non fidarti mai delle richieste in ingresso senza convalidarle&#46;

### Monitora accessi ed errori senza registrare credenziali o dati sensibili&#46;

Aggiorna regolarmente le dipendenze per correggere le vulnerabilità di sicurezza&#46;

- Sfide
- Nell&#39;implementazione della sicurezza nei server MCP di streaming dovrai affrontare alcune sfide&#58;
- Bilanciare sicurezza e facilità di sviluppo

### Garantire la compatibilità con i diversi ambienti client

Passaggio da SSE a HTTP Streamable

- &#42;&#42;272&#42;&#42;
- &#42;&#42;271&#42;&#42;

## Aggiornamento da SSE a HTTP Streamable

Per le applicazioni che usano il trasporto HTTP+SSE legacy, esegui la migrazione a Streamable
HTTP. Eventi inviati dal server (SSE) restano un formato di risposta all'interno di Streamable HTTP.

### Perché eseguire l'upgrade?

Usa Streamable HTTP, la soluzione moderna per i server MCP remoti. SSE può comunque codificare
l'avanzamento in una risposta POST; non è un motivo per mantenere il trasporto HTTP+SSE autonomo, ormai deprecato,
o una sessione di protocollo.

### Passaggi per la migrazione

Ecco come eseguire la migrazione da HTTP+SSE a Streamable HTTP:

- **Aggiorna il server** per usare l'app HTTP senza stato mostrata nella soluzione inclusa nel repository.
- **Fissa il client** alla versione `2026-07-28` e rileva esplicitamente le funzionalità effettive.
- **Collega una callback di avanzamento** a ogni chiamata a uno strumento di lunga durata.
- **Verifica il contratto di comunicazione**: metadati delle richieste, intestazioni di routing, risultati completi,
  errori di versione non supportata e controlli di Host/Origin.

### Mantenere la compatibilità

Questi esempi rifiutano la negoziazione legacy invece di effettuare un downgrade in modo silenzioso.
Esegui la migrazione di client e server insieme. Se è necessario un endpoint di compatibilità
separato in produzione, isolalo e documentane la dismissione; non fa parte
di questi esempi basati sulle specifiche attuali.

### Sfide

Assicurati di affrontare le seguenti sfide durante la migrazione:

- Assicurarsi che tutti i client siano aggiornati
- Gestire le differenze nella consegna delle notifiche

### Esercizio: crea la tua app MCP con streaming

**Scenario:**
Crea un server e un client MCP in cui il server elabora un elenco di elementi (ad esempio, file o documenti) e invia una notifica per ogni elemento elaborato. Il client dovrebbe visualizzare ogni notifica non appena arriva.

**Passaggi:**

1. Implementa uno strumento del server che elabori un elenco e invii notifiche per ogni elemento.
2. Implementa un client con una callback di avanzamento per chiamata, che visualizzi gli aggiornamenti.
3. Verifica la tua implementazione eseguendo sia il server sia il client e osservando le notifiche.

[Soluzione](./solution/README.md)

## Riepilogo

Streamable HTTP invia richieste autonome e può restituire notifiche di avanzamento
mentre una richiesta è in corso. Gli esempi con loopback locale richiedono
ulteriori controlli di sicurezza prima della distribuzione remota.

## Verifica la tua comprensione

Dove arrivano le notifiche di avanzamento associate a una richiesta? Nel flusso di risposta
della richiesta che le ha generate, prima della risposta finale.

## Approfondimenti e prossimi passi

Per proseguire il tuo percorso con lo streaming MCP e ampliare le tue conoscenze, questa sezione offre risorse aggiuntive e suggerisce i prossimi passi per creare applicazioni più avanzate.

### Approfondimenti

- [Microsoft: leggere i flussi di risposta HTTP in .NET](https://learn.microsoft.com/dotnet/fundamentals/networking/http/httpclient#handle-an-http-response)
- [Microsoft: eventi inviati dal server (SSE)](https://learn.microsoft.com/azure/application-gateway/for-containers/server-sent-events?tabs=server-sent-events-gateway-api&WT.mc_id=%3Fwt.mc_id%3DMVP_452430)
- [Microsoft: CORS in ASP.NET Core](https://learn.microsoft.com/aspnet/core/security/cors?view=aspnetcore-8.0&WT.mc_id=%3Fwt.mc_id%3DMVP_452430)
- [Python requests: richieste in streaming](https://requests.readthedocs.io/en/latest/user/advanced/#streaming-requests)

### Prossimi passi

- Prova a creare strumenti MCP più avanzati che usano lo streaming per analisi in tempo reale, chat o modifica collaborativa.
- Esplora l'integrazione dello streaming MCP con framework frontend (React, Vue ecc.) per aggiornamenti dell'interfaccia utente in tempo reale.
- Prossimo: [Debug con MCP Inspector](../13-mcp-inspector/README.md).
- Facoltativo: [Usa Microsoft Foundry Toolkit](../07-aitk/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->