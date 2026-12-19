# LLM-Rechnerclient

> [!NOTE]
> Diese Lektion richtet sich nach der [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
> Es verwendet LangChain4j 1.24.1 und Spring Boot 4.1.2. Der Client wählt ausdrücklich
> `2026-07-28`, sodass er niemals stillschweigend auf einen Legacy-Handshake zurückfällt.
> Starten Sie den Server aus Kapitel 1 mit dem `MODERN` Transport von Spring AI 2.1.0.

Eine Java-Anwendung, die zeigt, wie sich mit LangChain4j eine Verbindung zu einem MCP (Model Context Protocol) Rechnerdienst über die MiniMax-OpenAI-kompatible API herstellen lässt.
Ein LLM ist ein großes Sprachmodell. Eine Werkzeugdefinition teilt dem Modell mit, welche
Operationen verfügbar sind und welche Argumente sie entgegennehmen.

## Das lernen Sie

Ein Modell mit einem Rechner-Server verbinden und seine Antworten untersuchen.

## Voraussetzungen

- Java 25 LTS (Temurin 25.0.5.1+2)
- Maven 3.9.16 (oder den mitgelieferten Maven-Wrapper verwenden)
- Ein MiniMax-API-Schlüssel
- Der [Rechner-Server](../../../01-first-server/solution/java/README.md)
  läuft unter `http://127.0.0.1:8080/mcp`

Führen Sie die Befehle in diesem Verzeichnis aus. Für Anfragen an den Anbieter können Gebühren anfallen.
Die Beispiel-Prompts und Werkzeugdefinitionen werden an MiniMax gesendet. Verwenden Sie
nicht vertrauliche Beispiele, wenn Sie sie ändern.

Prüfen Sie bei jedem vom Modell vorgeschlagenen Werkzeugaufruf den angezeigten Namen und die Argumente.
Geben Sie `y` ein, um ihn zu genehmigen. Jede andere Antwort oder die Ausführung ohne interaktive
Konsole lehnt den Aufruf ab. Eine Genehmigung bedeutet nicht, dass ein Werkzeug sicher ist.

## API-Schlüssel abrufen

Diese Anwendung verwendet die OpenAI-kompatible API von MiniMax. Führen Sie die folgenden Schritte aus, um Ihren Schlüssel und den Endpunkt abzurufen:

### 1. Endpunkt auswählen
1. Verwenden Sie `https://api.minimax.io/v1` für den globalen Endpunkt
2. Verwenden Sie `https://api.minimaxi.com/v1` für den China-Endpunkt

### 2. API-Schlüssel erstellen
1. Erstellen Sie einen MiniMax-API-Schlüssel über Ihr MiniMax-Konto
2. Bewahren Sie den Schlüssel an einem sicheren Ort auf

### 3. Umgebungsvariablen festlegen

#### Unter Windows (Eingabeaufforderung):
```cmd
set OPENAI_API_KEY=your_minimax_api_key_here
set OPENAI_BASE_URL=https://api.minimax.io/v1
set MINIMAX_MODEL_ID=MiniMax-M3.1-Flash
```

#### Unter Windows (PowerShell):
```powershell
$env:OPENAI_API_KEY="your_minimax_api_key_here"
$env:OPENAI_BASE_URL="https://api.minimax.io/v1"
$env:MINIMAX_MODEL_ID="MiniMax-M3.1-Flash"
```

#### Unter macOS/Linux:
```bash
export OPENAI_API_KEY=your_minimax_api_key_here
export OPENAI_BASE_URL=https://api.minimax.io/v1
export MINIMAX_MODEL_ID=MiniMax-M3.1-Flash
```

## Einrichtung und Installation

1. **Klonen Sie das Projektverzeichnis oder wechseln Sie dorthin**

2. **Abhängigkeiten installieren**:
   ```cmd
   mvnw clean install
   ```
   Unter macOS/Linux:
   ```bash
   ./mvnw clean install
   ```
   Oder, wenn Maven global installiert ist:
   ```cmd
   mvn clean install
   ```

3. **Umgebungsvariablen festlegen** (siehe den obigen Abschnitt „API-Schlüssel abrufen“)

4. **MCP-Rechnerdienst starten**:
   Starten Sie den verknüpften Rechner-Server vor dem Client. Sein Streamable-HTTP
   Endpunkt lautet `http://127.0.0.1:8080/mcp`.

## Anwendung ausführen

Unter Windows:

```cmd
mvnw clean package
java -jar target\calculator-llm-client-0.0.1-SNAPSHOT.jar
```

Unter macOS/Linux:

```bash
./mvnw clean package
java -jar target/calculator-llm-client-0.0.1-SNAPSHOT.jar
```

## Was die Anwendung macht

Die Anwendung veranschaulicht drei wichtige Interaktionen mit dem Rechnerdienst:

1. **Addition**: Berechnet die Summe von 24.5 und 17.3
2. **Quadratwurzel**: Berechnet die Quadratwurzel von 144
3. **Hilfe**: Zeigt die verfügbaren Rechnerfunktionen an

## Erwartete Ausgabe

Bei erfolgreicher Ausführung sollte eine ähnliche Ausgabe angezeigt werden:
Die Formulierungen und die Werkzeugauswahl des Modells können variieren.

```text
The sum of 24.5 and 17.3 is 41.8.
The square root of 144 is 12.
The calculator service provides the following functions: add, subtract, multiply, divide, sqrt, power...
```

## Fehlerbehebung

### Häufige Probleme

1. **"OPENAI_API_KEY Umgebungsvariable ist nicht festgelegt"**
   - Legen Sie `OPENAI_API_KEY` im selben Terminal fest, in dem Sie die Anwendung ausführen.
   - Wenn Sie ein neues Terminal öffnen, legen Sie die Variable vor der Ausführung der Anwendung erneut fest.

2. **Verbindung abgelehnt zu `127.0.0.1:8080`**
   - Stellen Sie sicher, dass der MCP-Rechnerdienst auf Port 8080 läuft
   - Prüfen Sie, ob ein anderer Dienst Port 8080 verwendet

3. **"Authentifizierung fehlgeschlagen"**
   - Überprüfen Sie, ob Ihr API-Schlüssel gültig ist
   - Prüfen Sie, ob `OPENAI_BASE_URL` mit dem Endpunkt übereinstimmt, den Sie verwenden möchten

4. **Maven-Buildfehler**
   - Stellen Sie sicher, dass Sie Java 25 LTS verwenden: `java -version`
   - Versuchen Sie, den Build zu bereinigen: `mvnw clean`

### Fehlerbehebung

Um die Debug-Protokollierung zu aktivieren, fügen Sie beim Ausführen das folgende JVM-Argument hinzu:
```cmd
java -Dlogging.level.dev.langchain4j=DEBUG -jar target\calculator-llm-client-0.0.1-SNAPSHOT.jar
```

Protokolle können Anfragedaten enthalten. Verwenden Sie nicht vertrauliche Beispiele und prüfen Sie sie
bevor Sie sie weitergeben.

## Konfiguration

Die Anwendung ist folgendermaßen konfiguriert:

- Standardmäßig `MiniMax-M3.1-Flash` verwenden; legen Sie `MINIMAX_MODEL_ID=MiniMax-M3` für das
  andere aktuelle Modell
- Explizit konfigurierte Legacy- oder benutzerdefinierte `MINIMAX_MODEL_ID` Werte bei;
  die Verfügbarkeit hängt von Ihrem Endpunkt ab
- Verbindung zu `OPENAI_BASE_URL` herstellen, wenn dies festgelegt ist; andernfalls `https://api.minimaxi.com/v1` verwenden, wenn `MINIMAX_REGION=cn_zh`; oder `https://api.minimax.io/v1` standardmäßig
- Verbindung zum MCP-Dienst herstellen unter `http://127.0.0.1:8080/mcp` (Streamable HTTP)
- Für Anfragen ein Timeout von 60 Sekunden verwenden

## Abhängigkeiten

Wichtige Abhängigkeiten in diesem Projekt:
- **LangChain4j**: Für die KI-Integration und die Werkzeugverwaltung
- **LangChain4j MCP**: Für die Unterstützung des Model Context Protocol
- **LangChain4j OpenAI official**: Für die Integration der OpenAI-kompatiblen MiniMax-API
- **Spring Boot**: Für das Anwendungsframework und die Dependency Injection

## Ohne Cloud-Zugangsdaten testen

Führen Sie `mvn clean verify` aus, um die Modellanfragetests mit lokalen Mocks auszuführen,
sowie einen MCP-Fixture-Test für das aktuelle Protokoll, der die Produktions-Client-Factory
prüft. Es werden keine Anfragen an MiniMax oder Azure gesendet. Für Live-Aufrufe des Modells benötigen Sie eigene
Zugangsdaten; die Offline-Testsuite weist deren Funktion nicht nach.

## Lizenz

Die [Lizenz](../../../../../../LICENSE) des Repositorys enthält weitere Informationen.

## Wissen überprüfen

Beweist der Offline-Test, dass Ihre Zugangsdaten beim Anbieter funktionieren? Nein. Für Live-Aufrufe des Modells
benötigen Sie eigene Zugangsdaten und eine verfügbare Bereitstellung.

## Zusammenfassung

Der Client verbindet ein Modell mit den Rechnerwerkzeugen, die der MCP-Server bereitstellt.

## Wie geht es weiter?

Fahren Sie fort mit [der Verwendung eines Servers in VS Code](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->