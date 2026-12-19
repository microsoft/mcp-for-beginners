# Einfacher Calculator-MCP-Dienst

Diese Lektion richtet sich an [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) mit dem offiziellen C# SDK 2.4.1.

Dieser Dienst stellt grundlegende Rechneroperationen über das Model Context Protocol bereit (MCP). Er ist als einfaches Beispiel für Einsteiger gedacht, die mehr über MCP-Implementierungen lernen möchten.

Weitere Informationen finden Sie im [C# SDK](https://github.com/modelcontextprotocol/csharp-sdk)

## Was Sie lernen werden

Einen Host mit einem lokalen Rechner verbinden und ein Tool-Ergebnis untersuchen.

## Voraussetzungen und automatisierte Tests

Verwenden Sie das [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (Runtime 10.0.15). Folgen Sie bei einem vollständigen Repository-Klon den Anweisungen für [.NET-Tests](../../tests/dotnet/README.md) , um das Beispiel zu erstellen und arithmetische Unit-Tests sowie einen strikten `2026-07-28` stdio-Rauchtest auszuführen.
Lesen Sie die Lektion [zum ersten Server](../../01-first-server/README.md).

Das SDK übernimmt die Erkennung, Metadaten pro Anfrage und Ergebnisumschläge. Der Rauchtest ruft jedes Tool auf und prüft, ob eine Division durch null einen Tool-Fehler zurückgibt.

## Funktionen

Dieser Rechnerdienst bietet die folgenden Funktionen:

1. **Grundlegende Rechenoperationen**:
   - Addition zweier Zahlen
   - Subtraktion einer Zahl von einer anderen
   - Multiplikation zweier Zahlen
   - Division einer Zahl durch eine andere (mit Prüfung auf Division durch null)

## Konfiguration

Folgen Sie für eine neue Copilot-Sitzung der [VS-Code-Lektion](../../04-vscode/README.md)
hinzuzufügen: einen **Befehls (stdio)** Server. Verwenden Sie `dotnet run --project` gefolgt von
dem absoluten Pfad zu `03-GettingStarted/samples/csharp/src/calculator.csproj`
in Ihrem Checkout. Setzen Sie den Pfad in Anführungszeichen, wenn er Leerzeichen enthält.

Die folgende vom Editor verwaltete Konfiguration ist für das veraltete Local
Harness gedacht. Seine Eingabeaufforderung kann nicht an Copilot weitergeleitet werden. Lesen Sie die
[Konfigurationsreferenz](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
, bevor Sie sie wiederverwenden.

1. **Einen älteren MCP-Server konfigurieren**:
   - Öffnen Sie Ihren Arbeitsbereich in VS Code.
   - Erstellen Sie eine `.vscode/mcp.json` Datei in Ihrem Arbeitsbereichsordner, um MCP-Server zu konfigurieren. Beispielkonfiguration:

     ```jsonc
     {
       "inputs": [
         {
           "type": "promptString",
           "id": "repository-root",
           "description": "The absolute path to the repository root"
         }
       ],
       "servers": {
         "calculator-mcp-dotnet": {
           "type": "stdio",
           "command": "dotnet",
           "args": [
             "run",
             "--project",
             "${input:repository-root}/03-GettingStarted/samples/csharp/src/calculator.csproj"
           ]
         }
       }
     }
     ```

   - Sie werden aufgefordert, das Stammverzeichnis des GitHub-Repositorys einzugeben. Dieses können Sie mit dem Befehl abrufen, `git rev-parse --show-toplevel`.

## Den Dienst verwenden

Der Dienst stellt über das MCP-Protokoll die folgenden API-Endpunkte bereit:

- `add(numberA, numberB)`: Zwei Zahlen addieren
- `subtract(numberA, numberB)`: Die zweite Zahl von der ersten subtrahieren
- `multiply(numberA, numberB)`: Zwei Zahlen multiplizieren
- `divide(numberA, numberB)`: Die erste Zahl durch die zweite teilen (mit Prüfung auf Division durch null)
- `is_prime(number)`: Prüfen, ob eine Zahl eine Primzahl ist

## Mit GitHub Copilot Chat in VS Code testen

1. Stellen Sie über das MCP-Protokoll eine Anfrage an den Dienst. Sie können zum Beispiel fragen:
   - „Addiere 5 und 3“
   - „Subtrahiere 10 von 4“
   - „Multipliziere 6 und 7“
   - „Teile 8 durch 2“
   - „Ist 37854 eine Primzahl?“
2. Wählen Sie in Copilot die Tools des konfigurierten Rechnerservers aus. Überprüfen Sie die
   Details des Tool-Aufrufs und das Ergebnis, um zu bestätigen, dass das Tool ausgeführt wurde.


## Containerisierte Version

Die vorherige Lösung eignet sich hervorragend, wenn das .NET SDK installiert und alle Abhängigkeiten vorhanden sind. Wenn Sie die Lösung jedoch weitergeben oder in einer anderen Umgebung ausführen möchten, können Sie die containerisierte Version verwenden.

1. Starten Sie Docker und stellen Sie sicher, dass es ausgeführt wird.
1. Navigieren Sie in einem Terminal zum Ordner `03-GettingStarted\samples\csharp\src` 
1. Führen Sie zum Erstellen eines lokalen Docker-Images für den Rechnerdienst Folgendes aus:
   ```bash
   docker build -t mcp-calculator .
   ``` 

Das Veröffentlichen eines Images ist optional und erfordert eine Registry sowie entsprechende Zugriffsrechte.
Für das lokale Beispiel ist kein Upload erforderlich.

## Die Docker-Version mit einer älteren Konfiguration verwenden

Das folgende `servers` und `envFile` Beispiel wird vom Editor verwaltet und ist keine native Copilot-Konfiguration. Fügen Sie für eine neue Copilot-Sitzung den Befehl
hinzu,
`docker run --rm -i mcp-calculator` unter Verwendung von **MCP: Server hinzufügen** stattdessen.

1. Ersetzen Sie in der `.vscode/mcp.json` Datei die Serverkonfiguration durch Folgendes:
   ```json
    {
      "servers": {
        "mcp-calculator": {
          "command": "docker",
          "args": [
            "run",
            "--rm",
            "-i",
            "mcp-calculator"
          ],
          "envFile": "",
          "env": {}
        }
      }
    }
   ```
   Die `--rm` Option entfernt den Container, nachdem er beendet wurde, und `-i` sorgt dafür, dass
   die Standardeingabe für MCP-Nachrichten geöffnet bleibt. Das letzte Argument ist das lokale Image.

## Die Docker-Version testen

Starten Sie den Server in der älteren, vom Editor verwalteten Konfiguration mit seiner
**Starten** Aktion. Verwenden Sie in einer Copilot-Sitzung stattdessen den konfigurierten Befehl.
Bitten Sie anschließend den Rechner, eine Operation auszuführen, und untersuchen Sie das Tool-Ergebnis.

## Fehlerbehebung

Wenn der Server nicht startet, überprüfen Sie den Projektpfad und das ausgewählte .NET SDK.
Prüfen Sie bei der Containeroption, ob Docker ausgeführt wird und das lokale Image
erfolgreich erstellt wurde.

## Wissen überprüfen

Warum verwendet der Docker-Befehl `-i`? Damit bleibt die Standardeingabe für MCP
Nachrichten geöffnet.

## Zusammenfassung

Der lokale Rechner stellt über stdio Tools für arithmetische Berechnungen und Primzahlprüfungen bereit.

## Wie geht es weiter?

Fahren Sie fort mit [Ihrem ersten Client](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->