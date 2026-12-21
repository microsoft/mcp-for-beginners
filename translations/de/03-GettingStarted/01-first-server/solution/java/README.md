# Ein einfacher MCP-Taschenrechnerdienst

> [!NOTE]
> Diese Lektion richtet sich nach der [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
> Sie verwendet Spring Boot 4.1.2, Spring AI 2.1.0, MCP Java SDK 2.2.0 und Java 25 LTS.
> Der `MODERN` Transport verarbeitet unabhängige POST-Anfragen unter `/mcp`.

Dieser Dienst stellt grundlegende Taschenrechnerfunktionen über das Model Context Protocol (MCP) mit Spring Boot und dem WebFlux-Transport für Streamable HTTP bereit. Er ist als einfaches Beispiel für Einsteiger gedacht, die Implementierungen von MCP kennenlernen möchten.

## Das lernst du

Einen lokalen HTTP-Server erstellen und dessen Taschenrechner-Tools entdecken oder aufrufen.

Weitere Informationen findest du in der [Referenzdokumentation zum MCP Server Boot Starter](https://docs.spring.io/spring-ai/reference/api/mcp/mcp-server-boot-starter-docs.html) .


## Den Dienst verwenden

Der Dienst stellt über das MCP-Protokoll die folgenden Tools bereit:

- `add(a, b)`: Zwei Zahlen addieren
- `subtract(a, b)`: Die zweite Zahl von der ersten subtrahieren
- `multiply(a, b)`: Zwei Zahlen multiplizieren
- `divide(a, b)`: Die erste Zahl durch die zweite Zahl teilen (mit Prüfung auf Division durch null)
- `power(base, exponent)`: Eine Zahl potenzieren
- `squareRoot(number)`: Die Quadratwurzel berechnen (mit Prüfung auf negative Zahlen)
- `modulus(a, b)`: Den Rest einer Division berechnen
- `absolute(number)`: Den Absolutwert berechnen
- `help()`: Die verfügbaren Taschenrechneroperationen auflisten

## Voraussetzungen

- Java 25 LTS (JDK), zum Beispiel [Eclipse Temurin 25.0.5.1+2](https://github.com/adoptium/temurin25-binaries/releases/tag/jdk-25.0.5.1%2B2). Der enthaltene Maven-Wrapper lädt Maven 3.9.16 herunter.
- [Node.js 26.14.0 LTS](https://nodejs.org/) zum `npx`Testen des Servers
  mit dem MCP Inspector.

Führe die folgenden Befehle in diesem Verzeichnis aus.

## Abhängigkeiten

Das Projekt benötigt die folgenden wichtigen Abhängigkeiten:

```xml
<dependencyManagement>
    <dependencies>
        <dependency>
            <groupId>org.springframework.ai</groupId>
            <artifactId>spring-ai-bom</artifactId>
            <version>2.1.0</version>
            <type>pom</type>
            <scope>import</scope>
        </dependency>
    </dependencies>
</dependencyManagement>

<dependency>
    <groupId>org.springframework.ai</groupId>
    <artifactId>spring-ai-starter-mcp-server-webflux</artifactId>
</dependency>
```

Der Transport wird in `src/main/resources/application.properties`:

```properties
spring.ai.mcp.server.protocol=MODERN
```

Der Server bindet sich an `127.0.0.1`. Der Header-Validator des SDK lässt nur Loopback-
Host- und Origin-Werte zu. Er erfordert weder eine Sitzung noch einen Initialisierungs-
Handshake: Jede Anfrage enthält ihre Version und ihre Capabilities.
Dieses lokale Beispiel authentifiziert Aufrufer nicht; mache es nicht öffentlich zugänglich.

## Das Projekt erstellen

Erstelle das Projekt mit dem Maven-Wrapper:

```bash
./mvnw clean verify
```

Verwende unter Windows `.\mvnw.cmd clean verify`. Die Tests starten auf einem zufälligen lokalen Port,
verwenden den offiziellen SDK-Client, um alle neun Tools zu entdecken und aufzurufen, und prüfen
Ergebnistypen auf Protokollebene, Cache-Richtlinien, Versionsabweichungen und die Zurückweisung von Origin-Werten.

## Den Server starten

### Verwende Java

```bash
java -jar target/calculator-server-0.0.1-SNAPSHOT.jar
```

Der Server lauscht auf `127.0.0.1:8080`. Lass ihn während des Tests laufen,
denn Inspector stellt über HTTP eine Verbindung zu ihm her. Prüfe ihn mit
`curl http://127.0.0.1:8080/health`; die Antwort enthält `"status":"UP"`.

### MCP Inspector verwenden

Der MCP Inspector ist ein nützliches Tool für die Interaktion mit MCP-Diensten. So verwendest du ihn mit diesem Taschenrechnerdienst:

1. **MCP Inspector installieren und starten** in einem neuen Terminalfenster:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0
   ```

2. **Die Weboberfläche öffnen** indem du auf die von der Anwendung angezeigte URL klickst (in der Regel http://localhost:6274)

3. **Die Verbindung konfigurieren**:
   - Den Transporttyp auf „Streamable HTTP“ setzen
   - Die URL des laufenden MCP-Endpunkts deines Servers eingeben:
     `http://127.0.0.1:8080/mcp`
   - Auf „Connect“ klicken

4. **Die Tools verwenden**:
   - Auf „List Tools“ klicken, um die verfügbaren Taschenrechneroperationen anzuzeigen
   - Ein Tool auswählen und auf „Run Tool“ klicken, um eine Operation auszuführen

Dieses historische Inspector-0.10.2-Bild veranschaulicht einen Tool-Aufruf. Es zeigt den
veralteten HTTP+SSE-Transport und nicht die oben beschriebenen aktuellen Verbindungseinstellungen.

![Frühere Inspector-Version mit Dividenden- und Divisor-Eingaben sowie dem erfolgreichen Ergebnis 0,50.](../../../../../../translated_images/de/tool.40e180a7b0d0fe20.webp)

### MCP Inspector im CLI-Modus verwenden

Während der Server läuft, kannst du ihn auch über die Befehlszeile testen:

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:8080/mcp --transport http --protocol-era modern --connect-timeout 15000 --format json --method tools/call --tool-name add --tool-arg a=5 b=3
```

Das `add` Ergebnistext lautet `5.00 + 3.00 = 8.00`. Andere Felder in der
Inspector-Ausgabe können abweichen.

Übergib `--protocol-era modern` explizit: Ad-hoc-Inspector-Ziele verwenden andernfalls standardmäßig
eine ältere Protokollversion. Inspector normalisiert seine CLI-Ausgabe; die
unveränderte Serverantwort enthält außerdem `resultType: "complete"`, was durch die
automatisierten Protokolltests abgedeckt wird.

## Fehlerbehebung

Wenn der Client keine Verbindung herstellen kann, prüfe, ob der Server auf Port 8080 läuft.
Wenn sich das festgelegte Inspector-Paket nicht in deiner npm-Registry befindet, verwende die
[Anleitung zum Erstellen aus dem Quellcode](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
als Alternative, die nur die CLI verwendet.

## Überprüfe dein Verständnis

Warum muss der Java-Server während der Verwendung von Inspector weiterlaufen? Inspector verbindet sich mit dem
bereits vorhandenen HTTP-Endpunkt des Servers, anstatt den Server zu starten.

## Zusammenfassung

Der lokale Server stellt Taschenrechner-Tools über Streamable HTTP bereit.

## Wie geht es weiter?

Fahre fort mit [deinem ersten Client](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->