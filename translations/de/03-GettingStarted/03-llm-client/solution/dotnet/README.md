# Führen Sie dieses Beispiel aus

Diese Lektion richtet sich an [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) mit dem offiziellen C# SDK 2.4.1.

Führen Sie einen .NET-Client aus, der ein Modell mit einem lokalen Taschenrechner-Server verbindet.

## Das lernen Sie

MCP-Tools in Model-Tooldefinitionen umwandeln und ein ausgewähltes Tool ausführen.

## Voraussetzungen

> [!NOTE]
> Stellen Sie ein aktives Modell wie `gpt-5.1` in Microsoft Foundry bereit und konfigurieren Sie
> dessen Endpunkt, API-Schlüssel und Bereitstellungsnamen.
>
> ```bash
> # zsh/bash
> export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
> export AZURE_OPENAI_API_KEY="<api-key>"
> export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
> ```
>
> ```powershell
> # PowerShell
> $env:AZURE_OPENAI_ENDPOINT = "https://<resource-name>.openai.azure.com"
> $env:AZURE_OPENAI_API_KEY = "<api-key>"
> $env:AZURE_OPENAI_DEPLOYMENT = "gpt-5.1"
> ```

Verwenden Sie das [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (Laufzeit 10.0.15).
Verwenden Sie einen vollständigen Repository-Klon und führen Sie die Befehle aus diesem Verzeichnis aus. Anbieter-
Anfragen können Kosten verursachen. Die feste Rechenaufforderung und die Tooldefinitionen
werden an den Modellanbieter gesendet; verwenden Sie nicht vertrauliche Beispiele, wenn Sie sie ändern.
Tool-Aufrufargumente werden ausgegeben. Prüfen Sie die Ausgabe daher, bevor Sie sie weitergeben.

Der MCP-Client pinnt die Protokollversion auf `2026-07-28` damit die Erkennung und die Metadaten pro Anfrage nicht unbemerkt auf einen älteren Handshake zurückfallen. Der OpenAI-Client ruft das Modell direkt auf; dieses Beispiel verwendet kein serverinitiiertes MCP-Sampling.

## Server erstellen

Der Client startet den kompilierten .NET-Server aus `02-client/solution/server`, erstellen Sie ihn daher zuerst:

```sh
cd ../../../02-client/solution/server
dotnet build
cd ../../../03-llm-client/solution/dotnet
```

## Bibliotheken installieren

```sh
dotnet restore
```

Dadurch werden der OpenAI .NET-Client und das Model Context Protocol SDK installiert.

## Ausführen

```sh
dotnet run
```

Wenn das Modell das `add` auswählt, prüfen Sie dessen Namen und Argumente und
geben Sie `y` ein, um den Vorgang zu genehmigen. Eine Ablehnung oder nicht interaktive Eingabe führt zum sicheren Abbruch. Die Ausgabe
kann dem Folgenden ähneln; die Auswahl und Antwort des Modells können variieren.

```text
Setting up stdio transport
Listing tools
Connected to server with tools: add
Tool description: Adds two numbers
Tool parameters: {"type":"object","properties":{"a":{"type":"integer"},"b":{"type":"integer"}},"required":["a","b"]}
Tool definition: OpenAI.Chat.ChatTool
MCP Tools def: 0: OpenAI.Chat.ChatTool
Approve tool call {"tool":"add","arguments":{"a":2,"b":4}}? [y/N] y
Sum 6
```

Der Client listet die Server-Tools auf, übergibt dem Modell ihre Definitionen
und gibt das Ergebnis aus, wenn das Modell ein Tool auswählt. Dieses Beispiel sendet
das Tool-Ergebnis nicht für eine weitere Antwort an das Modell zurück.

## Ohne Cloud-Anmeldedaten testen

Führen Sie in einem vollständigen Repository-Klon gemäß [den .NET-Testanweisungen](../../../tests/dotnet/README.md)vor. Die Testsuite startet einen lokalen Mock-Modellendpunkt, überprüft die generierte Tooldefinition und bestätigt, dass ein nicht interaktiver Toolaufruf abgelehnt wird. Es erfolgen keine Cloud-Aufrufe und es sind keine Anmeldedaten erforderlich.

Für die Live-Ausführung in Microsoft Foundry sind Anmeldedaten und eine aktive Bereitstellung erforderlich.
Der Mock überprüft weder die Cloud-Autorisierung noch die Verfügbarkeit des Modells.

## Fehlerbehebung

Wenn der Client seinen Server nicht starten kann, prüfen Sie, ob `dotnet build` erfolgreich abgeschlossen wurde
im Serververzeichnis. Prüfen Sie bei Anbieterfehlern den Endpunkt, den Bereitstellungsnamen
und den API-Schlüssel im selben Terminal; geben Sie den Schlüssel nicht weiter.

## Überprüfen Sie Ihr Verständnis

Überprüft der Offline-Mock den Zugriff auf Ihre Cloud-Bereitstellung? Nein. Er testet den
Client und den MCP-Server, ohne eine Cloud-Anfrage zu stellen.

## Zusammenfassung

Der Client übergibt dem Modell MCP-Tooldefinitionen und ruft den Server auf.

## Wie geht es weiter?

Fahren Sie fort mit [einem Server in VS Code](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->