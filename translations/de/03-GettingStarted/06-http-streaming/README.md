# Streamable HTTP mit dem Model Context Protocol (MCP)

Diese Lektion basiert auf [der MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Niveau:** Anfänger. **Geschätzter Zeitaufwand:** 45–90 Minuten, ohne Einrichtungszeit.
**Voraussetzung:** [dem stdio-Transport](../05-stdio-server/README.md) und
Grundkenntnissen zu HTTP.

**Lernpfad:** [Zurück: stdio-Transport](../05-stdio-server/README.md) |
[Weiter: MCP Inspector](../13-mcp-inspector/README.md).

In dieser Lektion lernst du Streaming mit Streamable HTTP kennen. Die lokalen Beispiele verwenden
HTTP auf Loopback; für eine Bereitstellung im Netzwerk sind HTTPS sowie geeignete Autorisierungs-
und Netzwerkkontrollen erforderlich. Du lernst Transportmechanismen und Fortschrittsbenachrichtigungen kennen und erfährst, wie du
vom älteren HTTP+SSE-Transport migrierst.

## Das lernst du

- Zwischen stdio und Streamable HTTP für eine Bereitstellung wählen.
- Anfragebezogene Fortschrittsbenachrichtigungen erklären.
- Ein lokales HTTP-Beispiel ausführen und die für eine Bereitstellung im Netzwerk erforderlichen Kontrollen benennen.

> [!NOTE]
> Die eingecheckten Lösungen zielen auf **die MCP-Spezifikation `2026-07-28`**.
> Aktuelle Streamable-HTTP-Anfragen sind in sich abgeschlossen:
> POST-Anfragen mit `MCP-Protocol-Version` und `Mcp-Method` Headern sowie
> `Mcp-Name` sofern erforderlich. Lies vor der Verwendung dieser Beispiele in einer neuen Implementierung den Beitrag
> [Was ist neu in MCP: Die Spezifikation vom 2026-07-28?](../../01-CoreConcepts/mcp-2026-07-28.md)
> bevor du diese Beispiele in einer neuen Implementierung verwendest.

## Transportmechanismen und Streaming in MCP

In diesem Abschnitt werden die verschiedenen in MCP verfügbaren Transportmechanismen und ihre Rolle bei der Ermöglichung von Streaming für die Echtzeitkommunikation zwischen Clients und Servern erläutert.

### Was ist ein Transportmechanismus?

Ein Transportmechanismus legt fest, wie Daten zwischen Client und Server ausgetauscht werden. MCP unterstützt verschiedene Transporttypen für unterschiedliche Umgebungen und Anforderungen:

- **stdio**: Standardeingabe/und -ausgabe, geeignet für lokale und CLI-basierte Tools. Einfach, aber nicht für Web- oder Cloud-Anwendungen geeignet.
- **HTTP+SSE**: Der veraltete Transport für Remote-Verbindungen, der in MCP `2025-03-26`
    als veraltet gilt und durch Streamable HTTP ersetzt wurde. Nicht für neue Implementierungen verwenden.
- **Streamable HTTP**: Moderner HTTP-basierter Streaming-Transport, der Benachrichtigungen unterstützt und besser skalierbar ist. Für die meisten Produktions- und Cloud-Szenarien empfohlen.

### Vergleichstabelle

Sieh dir die folgende Vergleichstabelle an, um die Unterschiede zwischen diesen Transportmechanismen zu verstehen:

| Transport | Status | Benachrichtigungen | Typische Verwendung |
|---|---|---|---|
| stdio | Aktuell | Ja | Lokale Unterprozesse |
| HTTP+SSE | Veraltet | Ja | Ältere Remote-Implementierungen |
| Streamable HTTP | Aktuell | Ja | Remote- und Cloud-Server |

> **Tipp:** Die Wahl des richtigen Transports wirkt sich auf Leistung, Skalierbarkeit und Benutzererfahrung aus. **Streamable HTTP** wird für moderne, skalierbare und cloudfähige Anwendungen empfohlen.

Die standardmäßigen Transportmechanismen sind stdio und Streamable HTTP. HTTP+SSE findet sich nur in
älteren Beispielen.

## Streaming: Konzepte und Motivation

Für die Implementierung effektiver Echtzeitkommunikationssysteme ist es wichtig, die grundlegenden Konzepte und Beweggründe für Streaming zu verstehen.

**Streaming** ist eine Technik der Netzwerkprogrammierung, bei der Daten in kleinen, handhabbaren Teilen oder als Folge von Ereignissen gesendet und empfangen werden, statt auf die vollständige Antwort zu warten. Das ist besonders nützlich für:

- Große Dateien oder Datensätze.
- Echtzeitaktualisierungen (z. B. Chats und Fortschrittsbalken).
- Lange Berechnungen, bei denen du die Benutzer auf dem Laufenden halten möchtest.

Das solltest du über Streaming im Allgemeinen wissen:

- Daten werden schrittweise und nicht auf einmal übermittelt.
- Der Client kann die Daten verarbeiten, sobald sie eintreffen.
- Verringert die wahrgenommene Latenz und verbessert die Benutzererfahrung.

### Warum Streaming verwenden?

Die folgenden Gründe sprechen für die Verwendung von Streaming:

- Benutzer erhalten sofort Rückmeldungen und müssen nicht bis zum Ende warten.
- Ermöglicht Echtzeitanwendungen und reaktionsschnelle Benutzeroberflächen.
- Effizientere Nutzung von Netzwerk- und Rechenressourcen.

### Beispiel: aktuelles MCP- und allgemeines HTTP-Streaming

Das Python-Beispiel verwendet das aktuelle MCP. Der kurze Vergleich mit Java WebFlux
weiter unten ist allgemeines HTTP und **keine MCP-Implementierung;**: sein GET-Endpunkt
implementiert weder Discovery noch Tools oder Anfragemetadaten. Für vollständige aktuelle
MCP-Implementierungen in Java verwende den [Leitfaden zu Server und Client,](solution/java/README.md),
der den Fortschritt während eines `calculate` Tool-Aufrufs meldet.

#### Python

**Server (Python mit der offiziellen MCP-HTTP-App):**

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

**Client (Python mit dem offiziellen MCP-Client):**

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

Der Server sendet drei Fortschrittsbenachrichtigungen, bevor er ein vollständiges Tool-Ergebnis zurückgibt.
Das SDK verwaltet den POST-Antwortstream und ordnet den Fortschritt dem Rückruf
des Aufrufs zu. Es ist keine `requests` oder FastAPI-Abhängigkeit erforderlich.

#### Java

**Server (Java mit Spring Boot und Server-Sent Events):**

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

**Client (Java mit Spring WebFlux WebClient):**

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

**Hinweise zur Java-Implementierung:**

- Verwendet den reaktiven Stack von Spring Boot mit `Flux` für Streaming
- `ServerSentEvent` stellt strukturiertes Event-Streaming mit Ereignistypen bereit
- `WebClient` mit `bodyToFlux()` ermöglicht den reaktiven Konsum des Streams
- `delayElements()` simuliert Verarbeitungszeit zwischen Ereignissen
- Ereignisse können Typen wie (`info`, `result`) haben, damit der Client sie besser verarbeiten kann

### Vergleich: klassisches Streaming und MCP-Streaming

Die Unterschiede zwischen klassischem Streaming und Streaming in MCP lassen sich wie folgt darstellen:

| Merkmal                | Klassisches HTTP-Streaming         | MCP-Streaming (Benachrichtigungen)      |
|------------------------|-------------------------------|-------------------------------------|
| Hauptantwort          | In Blöcken übertragen                       | Einmalig am Ende                      |
| Fortschrittsaktualisierungen       | Als Datenblöcke gesendet           | Als Benachrichtigungen gesendet               |
| Anforderungen an den Client    | Muss den Stream verarbeiten           | Anfragebezogener Fortschrittsrückruf des SDK      |
| Anwendungsfall               | Große Dateien, KI-Tokenstreams | Anfragebezogener Fortschritt             |

### Empfehlungen

Wähle je nach Client-Vertrag einen allgemeinen HTTP-Endpunkt wie den Java- `/calculate`
Vergleich oder MCP. Ein allgemeiner Endpunkt kann sich für einfache Datenstreams eignen; MCP-Fortschrittsbenachrichtigungen helfen, den Status
lang laufender Tool-Aufrufe zu melden und dabei das endgültige Ergebnis getrennt zu halten.
des Tool-Aufrufs zu melden, während das endgültige Ergebnis separat bleibt.

## Streaming in MCP

In MCP bleibt die endgültige Tool-Antwort ein vollständiges JSON-RPC-Ergebnis.
Während eine Anfrage ausgeführt wird, kann ihr Antwortstream
`notifications/progress` Nachrichten enthalten, die dem Fortschrittstoken dieser Anfrage zugeordnet sind.

### Funktionsweise

Das Hauptergebnis wird weiterhin als einzelne Antwort gesendet. Während der Verarbeitung können jedoch separate Benachrichtigungen gesendet werden, die den Client in Echtzeit aktualisieren. Der Client muss diese Benachrichtigungen verarbeiten und anzeigen können.

### Übung: anfragebezogenen Fortschritt verarbeiten

Starte den [lokalen Python-Server](./solution/python/README.md). Dieser Client
verwendet das eingecheckte `process_files` Tool, statt anzunehmen, dass ein externer
gehosteter Dienst die aktuelle Spezifikation unterstützt. Es verlassen keine Daten den Loopback-Bereich.

Installiere bei aktiviertem virtuellem Environment mit CPython 3.13.17 das SDK:

```sh
python -m pip install "mcp==2.3.0"
```

Speichere dies als `progress_client.py` und führe es aus `python progress_client.py`:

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

Erwarte drei ansteigende Fortschrittsaktualisierungen, gefolgt vom vollständigen Dateiergebnis.
Das Skript prüft `is_error` denn ein Tool kann auch dann fehlschlagen, wenn die HTTP-Anfrage erfolgreich ist.
Der Fortschritt gehört zu dieser POST-Antwort; eine persistente Protokollsitzung,
ein eigenständiger GET-Stream oder eine Sitzungskennung sind nicht erforderlich.

## Was ist eine Benachrichtigung?

Wir haben „Benachrichtigung“ gesagt. Was bedeutet das im Zusammenhang mit MCP?

Eine Benachrichtigung ist eine JSON-RPC-Nachricht ohne `id` und erhält
keine Antwort. MCP verwendet Benachrichtigungen für Fortschritt, Abbruch und
andere Ereignisse, die nur in eine Richtung übertragen werden.

MCP `2026-07-28` verwendet keinen Initialisierungs-Handshake und
`notifications/initialized`. Das SDK sendet die Anfragemetadaten unabhängig
bei jedem Vorgang.

Eine Benachrichtigung sieht als JSON-Nachricht folgendermaßen aus:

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

Der Client übermittelt das Fortschrittstoken in den Metadaten der auslösenden Anfrage.
Verwende Fortschrittsrückrufe des SDK, statt Token manuell zu erstellen.
Fortschritt ist kein separater Nebenkanal, sondern gehört zur aktiven Anfrage.
Verwende für Diagnosen stderr mit stdio oder strukturierte Beobachtbarkeit wie
OpenTelemetry, nicht die veraltete Protokollfunktion Logging.

## Benachrichtigungen in MCP implementieren

Für die Implementierung von Benachrichtigungen in MCP müssen sowohl Server- als auch Client-Seite so eingerichtet werden, dass sie Echtzeitaktualisierungen verarbeiten. So kann deine Anwendung Benutzer bei lang laufenden Vorgängen sofort informieren.

### Serverseitig: Benachrichtigungen senden

Beginnen wir mit der Serverseite. In MCP definierst du Tools, die während der Verarbeitung von Anfragen Benachrichtigungen senden können. Der Server verwendet das Kontextobjekt (üblicherweise `ctx`) um Nachrichten an den Client zu senden.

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

Das `process_files` Tool meldet während der Verarbeitung von Dateien den Fortschritt.
`ctx.report_progress(...)` sendet `notifications/progress`; es verwendet nicht
den veralteten Logging-Rückruf.

Lass das Streaming der HTTP-Antwort für den Fortschritt aktiviert und übergib beim Aufruf des Tools einen
`progress_callback` . Der eingecheckte Server wird folgendermaßen ausgeführt:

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

In diesem .NET-Beispiel ist das `ProcessFiles` Tool mit dem Attribut `[McpServerTool]` markiert und sendet während der Verarbeitung jeder Datei drei Fortschrittsbenachrichtigungen an den Client. Das SDK fügt den `IProgress<ProgressNotificationValue>` Parameter automatisch hinzu. (Er erscheint nicht im Eingabeschema des Tools), und jeder `progress.Report(...)` Aufruf sendet eine `notifications/progress` Nachricht an den Client.

Um Benachrichtigungen in deinem .NET-MCP-Server zu aktivieren, stelle sicher, dass du den Streamable-HTTP-Transport aus dem Paket `ModelContextProtocol.AspNetCore` verwendest:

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

### Clientseitig: Benachrichtigungen empfangen

Der Client muss einen Nachrichtenhandler implementieren, der Benachrichtigungen verarbeitet und anzeigt, sobald sie eintreffen.

#### Python

Im [Übungsclient](#exercise-consume-request-scoped-progress),
`show_progress` verarbeitet den Fortschritt des Aufrufs. Eine explizite Discovery über die Leitung übernimmt die Registrierung
der Fähigkeiten des Servers vor `call_tool`; das SDK ordnet die Aktualisierungen
der auslösenden Anfrage zu.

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

In diesem .NET-Beispiel übergibt der Client einen `IProgress<ProgressNotificationValue>`
Handler an `CallToolAsync`. Das SDK hängt ein Fortschrittstoken an die Anfrage an
und leitet passende `notifications/progress` Nachrichten an diesen Handler weiter.
Die Zeitplanung von Rückrufen kann beeinflussen, wann die Ausgabe erscheint. Für andere Benachrichtigungstypen
kannst du mit `client.RegisterNotificationHandler(...)`.

einen Handler registrieren. Aktiviere bei Streamable HTTP das Streaming der Antwort und übergib einen Fortschrittsrückruf
für die Anfrage. Auch stdio unterstützt Benachrichtigungen.

## Fortschrittsbenachrichtigungen und Szenarien

In diesem Abschnitt werden Fortschrittsbenachrichtigungen in MCP, ihre Bedeutung und ihre Implementierung mit Streamable HTTP erläutert. Außerdem findest du eine praktische Aufgabe, mit der du dein Verständnis vertiefen kannst.

Fortschrittsbenachrichtigungen sind Echtzeitnachrichten, die der Server während lang laufender Vorgänge an den Client sendet. Statt auf den Abschluss des gesamten Vorgangs zu warten, hält der Server den Client über den aktuellen Status auf dem Laufenden. Das sorgt für mehr Transparenz, verbessert die Benutzererfahrung und erleichtert die Fehlersuche.

**Beispiel:**

```text

"Processing document 1/10"
"Processing document 2/10"
...
"Processing complete!"

```

### Fortschrittsbenachrichtigungen implementieren

So kannst du Fortschrittsbenachrichtigungen in MCP implementieren:

- **Auf dem Server:** Verwende `ctx.report_progress(progress, total, message)` bei der Verarbeitung jedes Elements, bevor das endgültige Ergebnis zurückgegeben wird.
  dies bei der Verarbeitung jedes Elements, bevor das endgültige Ergebnis zurückgegeben wird.
- **Auf dem Client:** Implementiere einen Nachrichtenhandler, der Benachrichtigungen empfängt und anzeigt, sobald sie eintreffen. Dieser Handler unterscheidet zwischen Benachrichtigungen und dem endgültigen Ergebnis.

Die [Übung](#exercise-consume-request-scoped-progress) enthält einen vollständigen
Python-Client und einen Link zum zugehörigen Server.

## Sicherheitsaspekte

Sicherheit sollte bei der Implementierung jedes Servers höchste Priorität haben, insbesondere bei HTTP-basierten Transportmechanismen wie Streamable HTTP in MCP.

Bei der Implementierung von MCP-Servern mit HTTP-basierten Transportmechanismen ist Sicherheit von größter Bedeutung. Sie erfordert sorgfältige Aufmerksamkeit für verschiedene Angriffsvektoren und Schutzmaßnahmen.

### Überblick

Sicherheit ist entscheidend, wenn MCP-Server über HTTP zugänglich gemacht werden. Streamable HTTP eröffnet neue Angriffsflächen und erfordert eine sorgfältige Konfiguration.

Hier sind einige wichtige Sicherheitsaspekte:

- **Validierung von Host und Origin**: Validiere den HTTP-Host und gegebenenfalls den `Origin`
  Header gemäß den Anforderungen des Transports, um dich vor DNS-Rebinding zu schützen.
  Origin-Prüfungen sind keine Authentifizierung; Nicht-Browser-Clients können den Header weglassen.
- **Bindung an Loopback**: Binde für die lokale Entwicklung an eine Loopback-Adresse,
  zum Beispiel `127.0.0.1` statt an eine öffentliche Schnittstelle.
- **Authentifizierung**: Implementiere eine Authentifizierung (z. B. mit API-Schlüsseln oder OAuth) für Produktionsbereitstellungen.
- **CORS**: Konfiguriere Cross-Origin Resource Sharing ((CORS)) so, dass Richtlinien den Zugriff beschränken.
- **HTTPS**: Verwende HTTPS in der Produktion, um den Datenverkehr zu verschlüsseln.

### Bewährte Vorgehensweisen

Zusätzlich findest du hier einige bewährte Vorgehensweisen für die Sicherheit deines MCP-Streamingservers:

- Vertraue eingehenden Anfragen niemals, ohne sie zu validieren.
- Überwache Zugriffe und Fehler, ohne Anmeldedaten oder sensible Eingaben zu protokollieren.
- Aktualisiere Abhängigkeiten regelmäßig, um Sicherheitslücken zu schließen.

### Herausforderungen

Bei der Implementierung der Sicherheit von MCP-Streamingservern wirst du vor einigen Herausforderungen stehen:

- Sicherheit und einfache Entwicklung miteinander in Einklang bringen
- Kompatibilität mit verschiedenen Client-Umgebungen gewährleisten

## Von SSE zu Streamable HTTP migrieren

Für Anwendungen, die den veralteten HTTP+SSE-Transport verwenden, migrieren Sie zu Streamable
HTTP. Server-Sent Events (SSE) bleiben ein Antwortformat innerhalb von Streamable HTTP.

### Warum aktualisieren?

Verwenden Sie modernes Streamable HTTP für MCP-Server, auf die remote zugegriffen wird. SSE kann weiterhin
Fortschritt in einer POST-Antwort übertragen; das ist kein Grund, den veralteten
eigenständigen HTTP+SSE-Transport oder eine Protokollsitzung beizubehalten.

### Migrationsschritte

So migrieren Sie von HTTP+SSE zu Streamable HTTP:

- **Server aktualisieren** auf die zustandslose HTTP-App umstellen, die in der eingecheckten Lösung gezeigt wird.
- **Client festlegen** auf `2026-07-28` und die tatsächlich unterstützten Funktionen explizit ermitteln.
- **Fortschritts-Callback anhängen** an jeden lang laufenden Tool-Aufruf.
- **Wire-Vertrag testen**: Anforderungsmetadaten, Routing-Header, vollständige Ergebnisse,
  nicht unterstützte Versionsfehler sowie Host-/Origin-Prüfungen.

### Kompatibilität aufrechterhalten

Diese Beispiele lehnen eine veraltete Aushandlung ab, statt stillschweigend auf eine ältere Version zurückzustufen.
Migrieren Sie Clients und Server gemeinsam. Falls ein separater Kompatibilitätsendpunkt für die Produktion
erforderlich ist, grenzen Sie ihn ab und dokumentieren Sie seine Außerbetriebnahme; er ist nicht Teil
dieser Beispiele für die aktuelle Spezifikation.

### Herausforderungen

Stellen Sie sicher, dass Sie während der Migration die folgenden Herausforderungen bewältigen:

- Sicherstellen, dass alle Clients aktualisiert werden
- Unterschiede bei der Zustellung von Benachrichtigungen handhaben

### Aufgabe: Erstellen Sie Ihre eigene MCP-App mit Streaming

**Szenario:**
Erstellen Sie einen MCP-Server und einen Client, wobei der Server eine Liste von Elementen verarbeitet (z. B. Dateien oder Dokumente) und für jedes verarbeitete Element eine Benachrichtigung sendet. Der Client sollte jede Benachrichtigung anzeigen, sobald sie eintrifft.

**Schritte:**

1. Implementieren Sie ein Server-Tool, das eine Liste verarbeitet und für jedes Element eine Benachrichtigung sendet.
2. Implementieren Sie einen Client mit einem Fortschritts-Callback pro Aufruf, der Aktualisierungen anzeigt.
3. Testen Sie Ihre Implementierung, indem Sie Server und Client ausführen und die Benachrichtigungen beobachten.

[Lösung](./solution/README.md)

## Zusammenfassung

Streamable HTTP sendet eigenständige Anfragen und kann Fortschrittsbenachrichtigungen zurückgeben,
während eine Anfrage verarbeitet wird. Lokale Loopback-Beispiele benötigen
zusätzliche Sicherheitsmaßnahmen, bevor sie remote bereitgestellt werden.

## Überprüfen Sie Ihr Verständnis

Wo gehen anfragebezogene Fortschrittsbenachrichtigungen ein? Im Antwortstream
der Anfrage, durch die sie ausgelöst wurden, vor deren abschließender Antwort.

## Weiterführende Informationen und nächste Schritte

Um Ihre Kenntnisse zum MCP-Streaming zu vertiefen und zu erweitern, bietet dieser Abschnitt zusätzliche Ressourcen und empfohlene nächste Schritte zum Erstellen fortgeschrittenerer Anwendungen.

### Weiterführende Informationen

- [Microsoft: HTTP-Antwortstreams in .NET lesen](https://learn.microsoft.com/dotnet/fundamentals/networking/http/httpclient#handle-an-http-response)
- [Microsoft: Server-Sent Events (SSE)](https://learn.microsoft.com/azure/application-gateway/for-containers/server-sent-events?tabs=server-sent-events-gateway-api&WT.mc_id=%3Fwt.mc_id%3DMVP_452430)
- [Microsoft: CORS in ASP.NET Core](https://learn.microsoft.com/aspnet/core/security/cors?view=aspnetcore-8.0&WT.mc_id=%3Fwt.mc_id%3DMVP_452430)
- [Python requests: Streaming-Anfragen](https://requests.readthedocs.io/en/latest/user/advanced/#streaming-requests)

### Wie geht es weiter?

- Erstellen Sie fortgeschrittenere MCP-Tools, die Streaming für Echtzeitanalysen, Chat oder gemeinsames Bearbeiten verwenden.
- Informieren Sie sich darüber, wie sich MCP-Streaming mit Frontend-Frameworks integrieren lässt (React, Vue usw.) für Live-Aktualisierungen der Benutzeroberfläche.
- Weiter: [Debuggen mit MCP Inspector](../13-mcp-inspector/README.md).
- Optional: [Microsoft Foundry Toolkit verwenden](../07-aitk/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->