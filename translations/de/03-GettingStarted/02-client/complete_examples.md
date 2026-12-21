# Eigenständige Beispiele für MCP-Clients

Diese Lektion richtet sich an [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Diese eigenständigen Beispiele ergänzen das [Client-Tutorial](./README.md).
Wähle eine Sprache aus, um zu sehen, wie ein Client einen Server erkennt und dessen Tools aufruft.
Die Beispiele bieten nicht alle dieselben Funktionen.

## Das lernst du

Transport ermitteln, einen Client starten und seine Tool-Ergebnisse überprüfen.

## Voraussetzungen

Schließe die Lektionen [Erster Server](../01-first-server/README.md) und
[Erster Client](./README.md) ab. Installiere die Laufzeitumgebung der Sprache und die
für das gewählte Beispiel aufgeführten Abhängigkeiten. Java verbindet sich mit einem bereits
laufenden Server; die anderen Beispiele starten ihren Server über die Standardeingabe und
-ausgabe (stdio).

## Verfügbare Clients

### 1. Java-Client (`client_example_java.java`)

- **Transport**: Streamable HTTP
- **Zielserver**: `http://127.0.0.1:8080/mcp`
- **Funktionen**:
  - Moderne Erkennung und Serverfunktionen
  - Tool-Auflistung
  - Rechneroperationen (Addieren, Subtrahieren, Multiplizieren, Dividieren, Hilfe)
  - Gibt die Tool-Ergebnisse aus

**Ausführen:**

Die Datei deklariert `SDKClient` und verwendet das offizielle moderne Java-SDK 2.2.0.
Starte den ersten Java-Server und kompiliere dann diese eigenständige Kopie mit Java 25
und Maven 3.9.16 aus diesem Verzeichnis. Dieses PowerShell-Beispiel verwendet ein temporäres
Ausgabeverzeichnis, ohne den Lösungscode zu überschreiben:

```powershell
mvn -B -ntp -f solution/java/pom.xml dependency:build-classpath "-Dmdep.outputFile=target/classpath.txt"
$classpath = Get-Content solution/java/target/classpath.txt -Raw
$output = Join-Path ([System.IO.Path]::GetTempPath()) ([Guid]::NewGuid().ToString())
New-Item $output -ItemType Directory | Out-Null
Copy-Item client_example_java.java "$output/SDKClient.java"
javac -cp $classpath -d $output "$output/SDKClient.java"
java -cp "$output$([System.IO.Path]::PathSeparator)$classpath" com.microsoft.mcp.sample.client.SDKClient
```

Entferne dieses spezifische temporäre Verzeichnis, wenn du fertig bist.
Die Ausgabe enthält die verfügbaren Tools und Ergebnisse der Rechneroperationen
sowie des Hilfe-Tools.

### 2. C# -Client (`client_example_csharp.cs`)

- **Transport**: stdio (Standardeingabe/Standardausgabe)
- **Zielserver**: Der kompilierte erste .NET-Server, gestartet mit `dotnet`
- **Funktionen**:
  - Automatischer Serverstart über den stdio-Transport
  - Tool-Auflistung
  - Das `add` Tool (Tool, das vom C# SDK mit der Methode veröffentlicht wird `Add` unter dem Namen `add`)
  - Textergebnisextraktion aus `CallToolResult`

**Ausführen:** verwende .NET SDK 10.0.404. Erstelle in diesem Verzeichnis den Server
und lege dann neben dem Beispiel ein Konsolenprojekt an:

```bash
dotnet build ../01-first-server/solution/dotnet/dotnet.csproj --configuration Debug
dotnet new console -f net10.0 -o csharp-example
cd csharp-example
dotnet add package ModelContextProtocol --version 2.4.1
cp ../client_example_csharp.cs Program.cs
dotnet run
```

Die Tool-Liste und `Add 5 + 3 = Sum 8` werden in der Ausgabe angezeigt.
Wähle ein neues `csharp-example` Verzeichnis, damit du keine vorhandenen Dateien überschreibst.

### 3. TypeScript-Client (`client_example_typescript.ts`)

- **Transport**: stdio (Standardeingabe/Standardausgabe)
- **Zielserver**: Der TypeScript-Server aus `01-first-server/solution/typescript`
- **Funktionen**:
  - Tool-Auflistung und das `add` Tool
  - Auflistung und Lesen von Ressourcenvorlagen `greeting://World`
  - Prompt-Auflistung und der `review-code` Prompt
  - Schließt die Verbindung, damit der Prozess beendet wird

**Ausführen:** mit Node.js 26.14.0 startet der Client den Server mit
`node build/index.js`. Führe ihn daher im TypeScript-Projekt des ersten Servers aus.
Vergewissere dich, dass `src/client_example_typescript.ts` vor dem Kopieren nicht vorhanden ist:

```bash
cd ../01-first-server/solution/typescript
npm ci
cp ../../../02-client/client_example_typescript.ts src/
npm run build
node build/client_example_typescript.js
```

Die Ausgabe enthält `Add 5 + 3 = 8`, eine Begrüßungsressource und den Review-Prompt.
Die Kopie bleibt im `src` Verzeichnis des Projekts des ersten Servers.

### 4. Python-Client (`client_example_python.py`)

- **Transport**: stdio (Standardeingabe/Standardausgabe)  
- **Zielserver**: Der Python-Server aus `01-first-server/solution/python`
- **Funktionen**:
  - Asynchrones/await-Muster für Operationen
  - Tool-Erkennung sowie die `add` und `subtract` Tools
  - Auflistung und Lesen von Ressourcenvorlagen `greeting://World`

**Ausführen:** Verwende in diesem Verzeichnis CPython 3.13.17 und eine virtuelle Umgebung
mit installiertem MCP-Python-SDK. Siehe die Anleitung
[zum ersten Python-Server](../01-first-server/solution/python/README.md).

```bash
python -m pip install "mcp==2.3.0"
python client_example_python.py
```

Die Ausgabe listet Tools sowie Ergebnisse für Addition und Subtraktion und eine Begrüßung auf.
Die genaue Darstellung strukturierter Ergebnisse hängt vom SDK ab.

## Wichtige Unterschiede zwischen den Implementierungen

| Sprache | Transport | Serverstart | Ausführung | SDK |
| --- | --- | --- | --- | --- |
| Java | Streamable HTTP | Extern | Synchron | Java MCP SDK |
| C# | stdio | Automatisch | Asynchron/await | .NET MCP SDK |
| TypeScript | stdio | Automatisch | Asynchron/await | Node MCP SDK |
| Python | stdio | Automatisch | AsyncIO | Python MCP SDK |

## Teste dein Verständnis

Bei welchem Beispiel muss ein Server separat gestartet werden? Beim Java-Client; die
stdio-Clients starten ihre Server selbst.

## Zusammenfassung

Diese Clients zeigen die Erkennung und Tool-Aufrufe über HTTP oder stdio.

## Wie geht es weiter?

Fahre mit der Lektion zum [LLM-Client](../03-llm-client/README.md).

## Fehlerbehebung

### Häufige Probleme

1. **Verbindung abgelehnt**: Prüfe bei Java den Server und den Endpunkt.
2. **Modul nicht gefunden**: Installiere das erforderliche MCP-SDK für deine Sprache
3. **Zugriff verweigert**: Prüfe die Dateiberechtigungen für den stdio-Transport
4. **Tool nicht gefunden**: Vergewissere dich, dass der Server die erwarteten Tools implementiert

### Tipps zur Fehlersuche

1. **Aktiviere die ausführliche Protokollierung** in deinem MCP-SDK
2. **Prüfe die Serverprotokolle** auf Fehlermeldungen
3. **Überprüfe, ob Tool-Namen und Signaturen** bei Client und Server übereinstimmen
4. **Teste zuerst mit MCP Inspector** um die Serverfunktionalität zu überprüfen

## Zugehörige Dokumentation

- [Haupttutorial zu Clients](./README.md)
- [MCP-Serverbeispiele](../01-first-server/README.md)
- [MCP mit LLM-Integration](../03-llm-client/README.md)
- [Offizielle MCP-Dokumentation](https://modelcontextprotocol.io/)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->