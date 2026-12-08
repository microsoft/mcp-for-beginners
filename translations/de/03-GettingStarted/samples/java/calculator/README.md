# Einfacher MCP-Rechnerdienst

> [!NOTE]
> Diese Lektion bezieht sich auf die [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
> Verwenden Sie Java 25 LTS (Temurin 25.0.5.1+2), Maven 3.9.16, Spring Boot 4.1.2,
> Spring AI 2.1.0, MCP Java SDK 2.2.0 und LangChain4j 1.24.1.
> Der Transport `MODERN` verarbeitet unabhängige POST-Anforderungen unter `/mcp`.

Dieser Dienst stellt grundlegende Rechneroperationen über das Model Context Protocol (MCP) mithilfe von Spring Boot mit dem WebFlux Streamable HTTP-Transport bereit. Er ist als einfaches Beispiel für Anfänger konzipiert, die mehr über MCP-Implementierungen erfahren möchten.

Weitere Informationen finden Sie in der Referenzdokumentation zum [MCP Server Boot Starter](https://docs.spring.io/spring-ai/reference/api/mcp/mcp-server-boot-starter-docs.html).

## Was Sie lernen werden

Erstellen Sie einen lokalen Rechner-Server, ermitteln Sie seine Tools und unterscheiden Sie einen
Offline-Protokolltest von einem modellgestützten Client.

## Voraussetzungen

Lesen Sie die [Lektion zum ersten Server](../../../01-first-server/README.md) und
installieren Sie Java 25. Der mitgelieferte Maven-Wrapper lädt Maven bei Bedarf herunter.
Inspector erfordert Node.js 26.14.0; der optionale Modell-Client benötigt außerdem eine
Microsoft Foundry-Bereitstellung und Anmeldeinformationen.

## Übersicht

Der Dienst veranschaulicht:
- Unterstützung für den Streamable HTTP-Transport (Endpunkt `/mcp`)
- Automatische Tool-Registrierung mithilfe der Spring AI-Annotation `@Tool`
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
- `divide(a, b)`: Die erste Zahl durch die zweite teilen (mit Prüfung auf null)
- `power(base, exponent)`: Die Potenz einer Zahl berechnen
- `squareRoot(number)`: Die Quadratwurzel berechnen (mit Prüfung auf negative Zahlen)
- `modulus(a, b)`: Den Rest einer Division berechnen
- `absolute(number)`: Den Absolutwert berechnen
- `help()`: Informationen zu verfügbaren Operationen abrufen

## Test-Client

Ein einfacher Test-Client ist im Paket `com.microsoft.mcp.sample.client` enthalten. Die Klasse `SDKClient` veranschaulicht die verfügbaren Operationen des Rechnerdienstes.

## LangChain4j-Client verwenden

Das Projekt enthält einen LangChain4j-Beispielclient unter
`com.microsoft.mcp.sample.client.LangChain4jClient`, der veranschaulicht, wie der Rechnerdienst
in ein Microsoft Foundry-Modell integriert wird.

### Voraussetzungen

1. Erstellen Sie eine Microsoft Foundry-Ressource und stellen Sie ein aktives Modell bereit, beispielsweise
   `gpt-5.1`.
2. Legen Sie den Modellendpunkt, den API-Schlüssel und den Bereitstellungsnamen fest:

   ```bash
   export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
   export AZURE_OPENAI_API_KEY="<api-key>"
   export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
   ```

   Verwenden Sie in PowerShell:

   ```powershell
   $env:AZURE_OPENAI_ENDPOINT = "https://<resource-name>.openai.azure.com"
   $env:AZURE_OPENAI_API_KEY = "<api-key>"
   $env:AZURE_OPENAI_DEPLOYMENT = "gpt-5.1"
   ```

3. Prüfen Sie den
   [Zeitplan für die Einstellung von Microsoft Foundry-Modellen](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
   vor der Auswahl einer Bereitstellung.
4. Stellen Sie sicher, dass der Rechner-Server unter `localhost:8080` ausgeführt wird.

### LangChain4j-Client ausführen

Dieses Beispiel veranschaulicht:
- Die Verbindung mit dem Rechner-MCP-Server über den Streamable HTTP-Transport (`http://localhost:8080/mcp`)
- Die Verwendung von LangChain4j zum Erstellen eines Chatbots, der Rechneroperationen nutzt
- Die Integration mit einem bereitgestellten Microsoft Foundry-Modell

Der Client sendet die folgenden Beispielabfragen, um die Funktionalität zu veranschaulichen:
1. Die Summe zweier Zahlen berechnen
2. Die Quadratwurzel einer Zahl berechnen
3. Hilfeinformationen zu verfügbaren Rechneroperationen abrufen

Wenn der Server ausgeführt wird, öffnen Sie ein zweites Terminal in diesem Projektverzeichnis und
führen Sie den Client aus. Der Client befindet sich in den Testquellen und benötigt daher den
Test-Klassenpfad:

```bash
./mvnw test-compile org.codehaus.mojo:exec-maven-plugin:3.6.2:java \
  -Dexec.classpathScope=test \
  -Dexec.mainClass=com.microsoft.mcp.sample.client.LangChain4jClient
```

Verwenden Sie in PowerShell:

```powershell
.\mvnw.cmd test-compile org.codehaus.mojo:exec-maven-plugin:3.6.2:java `
  '-Dexec.classpathScope=test' `
  '-Dexec.mainClass=com.microsoft.mcp.sample.client.LangChain4jClient'
```

Prüfen Sie die Konsolenausgabe, um zu sehen, wie das Modell die Rechner-Tools verwendet.
Antworten hängen vom bereitgestellten Modell ab. Der Client protokolliert Anforderungen und
Antworten. Geben Sie daher keine Protokolle weiter, die vertrauliche Informationen enthalten.

### Microsoft Foundry-Modellkonfiguration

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

`AZURE_OPENAI_DEPLOYMENT` muss mit dem bei der Bereitstellung des Modells
zugewiesenen Namen übereinstimmen, der sich vom zugrunde liegenden Modellnamen unterscheiden kann.

## Abhängigkeiten

Das Projekt benötigt die folgenden wichtigen Abhängigkeiten:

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

Der Server wechselt in `src/main/resources/application.properties` zum Streamable HTTP-Transport:

```properties
spring.ai.mcp.server.protocol=MODERN
```

## Projekt erstellen

Erstellen Sie das Projekt mit Maven:
```bash
./mvnw clean verify
```

Führen Sie unter Windows `.\mvnw.cmd clean verify` aus. Die Tests starten an einem zufälligen Loopback-
Port und verwenden MCP Java SDK 2.2.0 und LangChain4j 1.24.1,
um jedes Rechner-Tool zu ermitteln und aufzurufen.
Cloud-Anmeldeinformationen sind nicht erforderlich. Live-Aufrufe an Microsoft Foundry sind ein
separater Schritt, der Anmeldeinformationen erfordert.

Der Server bindet an `127.0.0.1` und validiert Host- und Origin-Header anhand von
Loopback-Zulassungslisten. Jede Anforderung enthält ihre eigene Version und ihre eigenen Funktionen.

## Server ausführen

### Java verwenden

```bash
java -jar target/calculator-server-0.0.1-SNAPSHOT.jar
```

### MCP Inspector verwenden

Der MCP Inspector ist ein hilfreiches Tool für die Interaktion mit MCP-Diensten. So verwenden Sie ihn mit diesem Rechnerdienst:

1. **MCP Inspector installieren und ausführen** in einem neuen Terminalfenster:
   ```bash
   npx @modelcontextprotocol/inspector@2.17.0
   ```

2. **Auf die Web-UI zugreifen**, indem Sie auf die von der Anwendung angezeigte URL klicken (üblicherweise http://localhost:6274)

3. **Verbindung konfigurieren**:
   - Stellen Sie den Transporttyp auf "Streamable HTTP" ein
   - Legen Sie als URL den MCP-Endpunkt Ihres laufenden Servers fest: `http://127.0.0.1:8080/mcp`
   - Klicken Sie auf "Connect"

4. **Tools verwenden**:
   - Klicken Sie auf "List Tools", um die verfügbaren Rechneroperationen anzuzeigen
   - Wählen Sie ein Tool aus und klicken Sie auf "Run Tool", um eine Operation auszuführen

Der folgende historische Screenshot von Inspector v0.10.2 zeigt nur ein Ergebnis für `divide`.
Sein SSE-Transport und die `/sse`-URL entsprechen nicht der oben beschriebenen aktuellen Konfiguration.

![Ältere Inspector-Version mit Division von 1 durch 2 und erfolgreichem Ergebnis 0.50.](../../../../../../translated_images/de/tool.c75a0b2380efcf1a.webp)

Für eine deterministische CLI-Prüfung des aktuellen Protokolls geben Sie die Protokollära explizit an:

```powershell
npx @modelcontextprotocol/inspector@2.17.0 --cli http://127.0.0.1:8080/mcp --transport http --protocol-era modern --connect-timeout 15000 --method tools/call --tool-name add --tool-arg a=5 b=3
```

Das Tool gibt `5.00 + 3.00 = 8.00` zurück. Ad-hoc-Inspector-Ziele
verwenden andernfalls standardmäßig die ältere Protokollära.

### Docker verwenden

Das Projekt enthält eine Dockerfile für die Bereitstellung in einem Container:

1. **Docker-Image erstellen**:
   ```bash
   docker build -t calculator-mcp-service .
   ```

2. **Docker-Container ausführen**:
   ```bash
   docker run --rm -p 127.0.0.1:8080:8080 -e SERVER_ADDRESS=0.0.0.0 calculator-mcp-service
   ```

Dadurch werden:
- ein mehrstufiges Docker-Image mit Maven 3.9.16 und Eclipse Temurin 25 erstellt
- ein optimiertes Container-Image erstellt
- der Dienst auf Port 8080 verfügbar gemacht
- der MCP-Rechnerdienst im Container gestartet

Sobald der Container ausgeführt wird, können Sie unter `http://localhost:8080` auf den Dienst zugreifen.
`SERVER_ADDRESS` ermöglicht die Portweiterleitung des Containers; der veröffentlichte Host-Port
bleibt auf Loopback beschränkt. Prüfen Sie die Zulassungslisten und die Autorisierung, bevor Sie
den Dienst außerhalb des lokalen Netzwerks bereitstellen. Die Ausführung des Containers ist von den Maven-Tests getrennt.

## Fehlerbehebung

### Häufige Probleme mit Modellverbindungen

1. **Authentifizierungsfehler**: Prüfen Sie, ob `AZURE_OPENAI_API_KEY` zur
   durch `AZURE_OPENAI_ENDPOINT` angegebenen Ressource gehört.
2. **Bereitstellung nicht gefunden**: Prüfen Sie, ob `AZURE_OPENAI_DEPLOYMENT` genau mit
   dem Bereitstellungsnamen in Microsoft Foundry übereinstimmt.
3. **Ratenbegrenzung**: Prüfen Sie das Kontingent der Bereitstellung und wiederholen Sie den Versuch nach dem vom Dienst zurückgegebenen
   Zeitintervall.
4. **Verbindung zum Rechner abgelehnt**: Prüfen Sie, ob der Server auf Port
   8080. Der LangChain4j-Client verwendet `localhost`, während der Server auf
   der IPv4-Loopback-Adresse (`127.0.0.1`) lauscht. Wenn `localhost` auf Ihrem
   Rechner zu IPv6 aufgelöst wird, konfigurieren Sie Java vor dem Start des Maven-Clients so, dass IPv4 bevorzugt wird:

   ```powershell
   $env:MAVEN_OPTS = "$env:MAVEN_OPTS -Djava.net.preferIPv4Stack=true"
   ```

   Verwenden Sie in einer POSIX-Shell stattdessen
   `export MAVEN_OPTS="${MAVEN_OPTS} -Djava.net.preferIPv4Stack=true"`.

Weitere Informationen finden Sie in der
[LangChain4j-Dokumentation](https://github.com/langchain4j/langchain4j) und der
[Microsoft-Foundry-Dokumentation](https://learn.microsoft.com/azure/ai-foundry/).

## Überprüfen Sie Ihr Verständnis

Erfordert ein erfolgreicher lokaler Test eine aktive Modellbereitstellung? Nein. Die Maven-Tests
verwenden lokale Fixtures; Aufrufe an Live-Modelle benötigen separate Zugangsdaten und eine Bereitstellung.

## Zusammenfassung

Der Rechner stellt arithmetische Tools über lokales Streamable HTTP bereit. Offline-
Tests prüfen den MCP-Dienst getrennt vom optionalen Modell-Client.

## Wie geht es weiter?

Fahren Sie mit [Ihrem ersten Client](../../../02-client/README.md) fort.


---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->