# Einfacher MCP-Rechnerdienst

> [!NOTE]
> Diese Lektion richtet sich nach der [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
> Verwenden Sie Java 25 LTS (Temurin 25.0.5.1+2), Maven 3.9.16, Spring Boot 4.1.2,
> Spring AI 2.1.0, MCP Java SDK 2.2.0 und LangChain4j 1.24.1.
> Der `MODERN` Transport verarbeitet unabhängige POST-Anfragen unter `/mcp`.

Dieser Dienst stellt grundlegende Rechneroperationen über das Model Context Protocol bereit (MCP) mit Spring Boot und dem WebFlux-Transport Streamable HTTP. Er dient als einfaches Beispiel für Einsteiger, die mehr über MCP-Implementierungen lernen möchten.

Weitere Informationen finden Sie in der [MCP Server Boot Starter](https://docs.spring.io/spring-ai/reference/api/mcp/mcp-server-boot-starter-docs.html) Referenzdokumentation.

## Das lernen Sie

Einen lokalen Rechner-Server erstellen, seine Tools entdecken und einen
Offline-Protokolltest von einem modellgestützten Client unterscheiden.

## Voraussetzungen

Sehen Sie sich die Lektion [Ersten Server erstellen](../../../01-first-server/README.md) an und
installieren Sie Java 25. Der enthaltene Maven-Wrapper lädt Maven bei Bedarf herunter.
Für Inspector wird Node.js 26.14.0 benötigt; der optionale Modell-Client erfordert außerdem eine
Microsoft Foundry-Bereitstellung und Anmeldedaten.

## Übersicht

Der Dienst veranschaulicht Folgendes:
- Unterstützung des Transports Streamable HTTP (`/mcp` Endpunkt)
- Automatische Tool-Registrierung mithilfe der `@Tool` Annotationen von Spring AI
- Grundlegende Rechnerfunktionen:
  - Addition, Subtraktion, Multiplikation, Division
  - Potenzberechnung und Quadratwurzel
  - Modulo (Rest) und Absolutwert
  - Hilfefunktion mit Beschreibungen der Operationen

## Dienst verwenden

Der Dienst stellt über das MCP-Protokoll die folgenden API-Endpunkte bereit:

- `add(a, b)`: Zwei Zahlen addieren
- `subtract(a, b)`: Die zweite Zahl von der ersten subtrahieren
- `multiply(a, b)`: Zwei Zahlen multiplizieren
- `divide(a, b)`: Die erste Zahl durch die zweite teilen (mit Prüfung auf Division durch null)
- `power(base, exponent)`: Die Potenz einer Zahl berechnen
- `squareRoot(number)`: Die Quadratwurzel berechnen (mit Prüfung auf negative Zahlen)
- `modulus(a, b)`: Den Rest einer Division berechnen
- `absolute(number)`: Den Absolutwert berechnen
- `help()`: Informationen zu verfügbaren Operationen abrufen

## Client testen

Ein einfacher Test-Client ist im `com.microsoft.mcp.sample.client` Paket enthalten. Die `SDKClient` Klasse veranschaulicht die verfügbaren Operationen des Rechnerdienstes.

## LangChain4j-Client verwenden

Das Projekt enthält einen LangChain4j-Beispiel-Client in
`com.microsoft.mcp.sample.client.LangChain4jClient` der veranschaulicht, wie Sie
den Rechnerdienst in ein Microsoft Foundry-Modell integrieren.

### Voraussetzungen

1. Erstellen Sie eine Microsoft Foundry-Ressource und stellen Sie ein aktives Modell bereit, z. B.
   `gpt-5.1`.
2. Legen Sie den Modellendpunkt, den API-Schlüssel und den Bereitstellungsnamen fest:

   ```bash
   export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
   export AZURE_OPENAI_API_KEY="<api-key>"
   export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
   ```

   Verwenden Sie in PowerShell Folgendes:

   ```powershell
   $env:AZURE_OPENAI_ENDPOINT = "https://<resource-name>.openai.azure.com"
   $env:AZURE_OPENAI_API_KEY = "<api-key>"
   $env:AZURE_OPENAI_DEPLOYMENT = "gpt-5.1"
   ```

3. Prüfen Sie den
   [Zeitplan für die Einstellung von Microsoft Foundry-Modellen](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
   bevor Sie eine Bereitstellung auswählen.
4. Stellen Sie sicher, dass der Rechner-Server unter `localhost:8080`.

### LangChain4j-Client ausführen

Dieses Beispiel veranschaulicht Folgendes:
- Verbindung mit dem MCP-Rechner-Server über den Transport Streamable HTTP (`http://localhost:8080/mcp`)
- Erstellen eines Chatbots mit LangChain4j, der Rechneroperationen nutzt
- Integration mit einem bereitgestellten Microsoft Foundry-Modell

Der Client sendet die folgenden Beispielabfragen, um die Funktionalität zu veranschaulichen:
1. Die Summe zweier Zahlen berechnen
2. Die Quadratwurzel einer Zahl berechnen
3. Hilfeinformationen zu den verfügbaren Rechneroperationen abrufen

Öffnen Sie bei laufendem Server ein zweites Terminal in diesem Projektverzeichnis und
führen Sie den Client aus. Der Client befindet sich in den Testquellen und benötigt daher den Test-
Classpath:

```bash
./mvnw test-compile org.codehaus.mojo:exec-maven-plugin:3.6.2:java \
  -Dexec.classpathScope=test \
  -Dexec.mainClass=com.microsoft.mcp.sample.client.LangChain4jClient
```

Verwenden Sie in PowerShell Folgendes:

```powershell
.\mvnw.cmd test-compile org.codehaus.mojo:exec-maven-plugin:3.6.2:java `
  '-Dexec.classpathScope=test' `
  '-Dexec.mainClass=com.microsoft.mcp.sample.client.LangChain4jClient'
```

Prüfen Sie die Konsolenausgabe, um zu sehen, wie das Modell die Rechner-Tools verwendet.
Die Antworten hängen vom bereitgestellten Modell ab. Der Client protokolliert Anfragen und
Antworten. Geben Sie daher keine Protokolle weiter, die vertrauliche Informationen enthalten.

### Microsoft Foundry-Modell konfigurieren

Der LangChain4j-Client verwendet den Azure-OpenAI-v1-kompatiblen Endpunkt, der von
Microsoft Foundry bereitgestellt wird:

```java
String endpoint = System.getenv("AZURE_OPENAI_ENDPOINT");
ChatModel model = OpenAiOfficialChatModel.builder()
   .baseUrl(endpoint.replaceAll("/+$", "") + "/openai/v1/")
   .apiKey(System.getenv("AZURE_OPENAI_API_KEY"))
   .isMicrosoftFoundry(true)
   .modelName(System.getenv().getOrDefault("AZURE_OPENAI_DEPLOYMENT", "gpt-5.1"))
    .timeout(Duration.ofSeconds(60))
    .build();
```

`AZURE_OPENAI_DEPLOYMENT` muss dem Namen entsprechen, der bei der Bereitstellung zugewiesen wurde,
und kann vom Namen des zugrunde liegenden Modells abweichen.

## Abhängigkeiten

Für das Projekt sind die folgenden wichtigen Abhängigkeiten erforderlich:

```xml
<!-- Pinned BOMs manage the Spring AI and LangChain4j module versions -->
<dependencyManagement>
    <dependencies>
        <dependency>
            <groupId>org.springframework.ai</groupId>
            <artifactId>spring-ai-bom</artifactId>
            <version>2.1.0</version>
            <type>pom</type>
            <scope>import</scope>
        </dependency>
        <dependency>
            <groupId>dev.langchain4j</groupId>
            <artifactId>langchain4j-bom</artifactId>
            <version>${langchain4j.version}</version>
            <type>pom</type>
            <scope>import</scope>
        </dependency>
    </dependencies>
</dependencyManagement>

<!-- For MCP Server -->
<dependency>
    <groupId>org.springframework.ai</groupId>
    <artifactId>spring-ai-starter-mcp-server-webflux</artifactId>
</dependency>

<!-- For LangChain4j integration (version managed by the BOM) -->
<dependency>
    <groupId>dev.langchain4j</groupId>
    <artifactId>langchain4j-mcp</artifactId>
</dependency>

<!-- For Microsoft Foundry's OpenAI-compatible endpoint -->
<dependency>
    <groupId>dev.langchain4j</groupId>
    <artifactId>langchain4j-open-ai-official</artifactId>
</dependency>
```

Der Server wechselt in `src/main/resources/application.properties`:

```properties
spring.ai.mcp.server.protocol=MODERN
```

## Projekt erstellen

Erstellen Sie das Projekt mit Maven:
```bash
./mvnw clean verify
```

Führen Sie unter Windows `.\mvnw.cmd clean verify`. Die Tests starten einen zufälligen Loopback-
Port und verwenden MCP Java SDK 2.2.0 und LangChain4j 1.24.1, um jedes Rechner-Tool zu entdecken und aufzurufen.
Es sind keine Cloud-Anmeldedaten erforderlich. Live-Aufrufe an Microsoft Foundry sind ein
separater Schritt, für den Anmeldedaten erforderlich sind.
Der Server bindet sich an

und überprüft Host- und Origin-Header anhand von `127.0.0.1` Loopback-Zulassungslisten. Jede Anfrage enthält ihre eigene Version und ihre eigenen Funktionen.
Server ausführen

## Java verwenden

### MCP Inspector verwenden

```bash
java -jar target/calculator-server-0.0.1-SNAPSHOT.jar
```

### Der MCP Inspector ist ein nützliches Tool zur Interaktion mit MCP-Diensten. So verwenden Sie ihn mit diesem Rechnerdienst:

MCP Inspector installieren und ausführen

1. **in einem neuen Terminalfenster:** Auf die Weboberfläche zugreifen
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0
   ```

2. **indem Sie auf die von der App angezeigte URL klicken** in der Regel (Verbindung konfigurieren http://localhost:6274)

3. **Legen Sie als Transporttyp „Streamable HTTP“ fest**:
   - Legen Sie als URL den MCP-Endpunkt Ihres laufenden Servers fest:
   - Klicken Sie auf „Connect“ `http://127.0.0.1:8080/mcp`
   - Tools verwenden

4. **Klicken Sie auf „List Tools“, um die verfügbaren Rechneroperationen anzuzeigen**:
   - Wählen Sie ein Tool aus und klicken Sie auf „Run Tool“, um eine Operation auszuführen
   - Der folgende historische Screenshot von Inspector v0.10.2 zeigt lediglich ein

Ergebnis. Sein SSE-Transport und seine `divide`
URL entsprechen nicht der oben beschriebenen aktuellen Einrichtung. `/sse` Ältere Inspector-Version mit Division von 1 durch 2 und erfolgreichem Ergebnis 0,50.

![Für eine deterministische CLI-Prüfung mit dem aktuellen Protokoll geben Sie die Protokollära explizit an:](../../../../../../translated_images/de/tool.c75a0b2380efcf1a.webp)

Das Tool gibt

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:8080/mcp --transport http --protocol-era modern --connect-timeout 15000 --method tools/call --tool-name add --tool-arg a=5 b=3
```

zurück. Bei Ad-hoc-Inspector-Zielen wird standardmäßig andernfalls `5.00 + 3.00 = 8.00`die ältere Protokollära verwendet.
Docker verwenden

### Das Projekt enthält eine Dockerfile für die Bereitstellung in einem Container:

Docker-Image erstellen

1. **Docker-Container ausführen**:
   ```bash
   docker build -t calculator-mcp-service .
   ```

2. **Dadurch werden folgende Schritte ausgeführt:**:
   ```bash
   docker run --rm -p 127.0.0.1:8080:8080 -e SERVER_ADDRESS=0.0.0.0 calculator-mcp-service
   ```

Erstellen eines mehrstufigen Docker-Images mit Maven 3.9.16 und Eclipse Temurin 25
- Erstellen eines optimierten Container-Images
- Bereitstellen des Dienstes auf Port 8080
- Starten des MCP-Rechnerdienstes im Container
- Sie können auf den Dienst zugreifen unter

sobald der Container läuft. `http://localhost:8080` ermöglicht die Weiterleitung von Container-Ports; der veröffentlichte Host-Port
`SERVER_ADDRESS` bleibt ausschließlich an Loopback gebunden. Prüfen Sie vor jeder
Bereitstellung außerhalb des lokalen Systems die Zulassungslisten und die Autorisierung. Die Ausführung im Container ist von den Maven-Tests getrennt.
Fehlerbehebung

## Häufige Probleme mit Modellverbindungen

### Authentifizierungsfehler

1. **Vergewissern Sie sich, dass**: zur `AZURE_OPENAI_API_KEY` Ressource gehört, die durch
   identifiziert wird. `AZURE_OPENAI_ENDPOINT`.
2. **Bereitstellung nicht gefunden**: Vergewissern Sie sich, dass `AZURE_OPENAI_DEPLOYMENT` genau übereinstimmt mit
   dem Bereitstellungsnamen in Microsoft Foundry.
3. **Ratenbegrenzung**: Prüfen Sie das Kontingent der Bereitstellung und versuchen Sie es nach dem vom Dienst
   zurückgegebenen Intervall erneut.
4. **Verbindung zum Rechner verweigert**: Vergewissern Sie sich, dass der Server auf Port
   8080. Der LangChain4j-Client verwendet `localhost`, während der Server auf
   IPv4-Loopback (`127.0.0.1`)lauscht. Wenn `localhost` auf Ihrem
   Rechner zu IPv6 aufgelöst wird, konfigurieren Sie Java so, dass IPv4 bevorzugt wird, bevor Sie den Maven-Client starten:

   ```powershell
   $env:MAVEN_OPTS = "$env:MAVEN_OPTS -Djava.net.preferIPv4Stack=true"
   ```

   Verwenden Sie in einer POSIX-Shell
   `export MAVEN_OPTS="${MAVEN_OPTS} -Djava.net.preferIPv4Stack=true"` stattdessen.

Weitere Hilfe finden Sie in der
[LangChain4j-Dokumentation](https://github.com/langchain4j/langchain4j) und der
[Microsoft Foundry-Dokumentation](https://learn.microsoft.com/azure/ai-foundry/).

## Wissensüberprüfung

Erfordert ein erfolgreicher lokaler Test eine Live-Modellbereitstellung? Nein. Die Maven-Tests
verwenden lokale Testdaten; Live-Modellaufrufe erfordern separate Anmeldedaten und eine Bereitstellung.

## Zusammenfassung

Der Rechner stellt arithmetische Tools über lokales Streamable HTTP bereit. Offline-
Tests prüfen den MCP-Dienst unabhängig vom optionalen Modell-Client.

## Wie geht es weiter?

Fahren Sie fort mit [Ihrem ersten Client](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->