# Basisrekenmachine-MCP-service

> [!NOTE]
> Deze les richt zich op [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
> Gebruik Java 25 LTS (Temurin 25.0.5.1+2), Maven 3.9.16, Spring Boot 4.1.2,
> Spring AI 2.1.0, MCP Java SDK 2.2.0 en LangChain4j 1.24.1.
> Het `MODERN` transport verwerkt afzonderlijke POST-verzoeken op `/mcp`.

Deze service biedt basisbewerkingen met een rekenmachine via het Model Context Protocol (MCP) met Spring Boot en het WebFlux Streamable HTTP-transport. Het is bedoeld als eenvoudig voorbeeld voor beginners die meer willen leren over MCP-implementaties.

Zie voor meer informatie de [MCP Server Boot Starter](https://docs.spring.io/spring-ai/reference/api/mcp/mcp-server-boot-starter-docs.html) referentiedocumentatie.

## Wat je leert

Bouw een lokale rekenmachineserver, ontdek de tools en maak onderscheid tussen een
offline protocoltest en een modelgestuurde client.

## Vereisten

Bekijk de [eerste-serverles](../../../01-first-server/README.md) en
installeer Java 25. De meegeleverde Maven-wrapper downloadt Maven indien nodig.
Inspector vereist Node.js 26.14.0; voor de optionele modelclient is ook een
Microsoft Foundry-implementatie en bijbehorende referenties nodig.

## Overzicht

De service laat het volgende zien:
- Ondersteuning voor het Streamable HTTP-transport (`/mcp` eindpunt)
- Automatische toolregistratie met behulp van Spring AI- `@Tool` annotaties
- Basisfuncties van de rekenmachine:
  - Optellen, aftrekken, vermenigvuldigen en delen
  - Machtsverheffen en vierkantswortel
  - Modulo (rest) en absolute waarde
  - Helpfunctie met beschrijvingen van bewerkingen

## De service gebruiken

De service biedt de volgende API-eindpunten via het MCP-protocol:

- `add(a, b)`: Twee getallen bij elkaar optellen
- `subtract(a, b)`: Het tweede getal van het eerste aftrekken
- `multiply(a, b)`: Twee getallen vermenigvuldigen
- `divide(a, b)`: Het eerste getal delen door het tweede (met controle op nul)
- `power(base, exponent)`: De macht van een getal berekenen
- `squareRoot(number)`: De vierkantswortel berekenen (met controle op negatieve getallen)
- `modulus(a, b)`: De rest bij een deling berekenen
- `absolute(number)`: De absolute waarde berekenen
- `help()`: Informatie over beschikbare bewerkingen opvragen

## Testclient

Er is een eenvoudige testclient opgenomen in het `com.microsoft.mcp.sample.client` pakket. De `SDKClient` klasse demonstreert de beschikbare bewerkingen van de rekenmachineservice.

## De LangChain4j-client gebruiken

Het project bevat een voorbeeldclient voor LangChain4j in
`com.microsoft.mcp.sample.client.LangChain4jClient` die laat zien hoe je
de rekenmachineservice integreert met een Microsoft Foundry-model.

### Vereisten

1. Maak een Microsoft Foundry-resource en implementeer een actief model, zoals
   `gpt-5.1`.
2. Stel het modeleindpunt, de API-sleutel en de implementatienaam in:

   ```bash
   export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
   export AZURE_OPENAI_API_KEY="<api-key>"
   export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
   ```

   Gebruik in PowerShell:

   ```powershell
   $env:AZURE_OPENAI_ENDPOINT = "https://<resource-name>.openai.azure.com"
   $env:AZURE_OPENAI_API_KEY = "<api-key>"
   $env:AZURE_OPENAI_DEPLOYMENT = "gpt-5.1"
   ```

3. Controleer het
   [overzicht van de uitfasering van Microsoft Foundry-modellen](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
   voordat je een implementatie kiest.
4. Zorg dat de rekenmachineserver actief is op `localhost:8080`.

### De LangChain4j-client uitvoeren

Dit voorbeeld demonstreert:
- Verbinding maken met de rekenmachine-MCP-server via het Streamable HTTP-transport (`http://localhost:8080/mcp`)
- LangChain4j gebruiken om een chatbot te maken die rekenmachinebewerkingen gebruikt
- Integratie met een geïmplementeerd Microsoft Foundry-model

De client verstuurt de volgende voorbeeldvragen om de functionaliteit te demonstreren:
1. De som van twee getallen berekenen
2. De vierkantswortel van een getal bepalen
3. Helpinformatie over beschikbare rekenmachinebewerkingen opvragen

Open, terwijl de server actief is, een tweede terminal in deze projectmap en
voer de client uit. De client staat in de testbronnen en heeft daarom het test-
classpath nodig:

```bash
./mvnw test-compile org.codehaus.mojo:exec-maven-plugin:3.6.2:java \
  -Dexec.classpathScope=test \
  -Dexec.mainClass=com.microsoft.mcp.sample.client.LangChain4jClient
```

Gebruik in PowerShell:

```powershell
.\mvnw.cmd test-compile org.codehaus.mojo:exec-maven-plugin:3.6.2:java `
  '-Dexec.classpathScope=test' `
  '-Dexec.mainClass=com.microsoft.mcp.sample.client.LangChain4jClient'
```

Bekijk de console-uitvoer om te zien hoe het model de rekenmachinetools gebruikt.
De antwoorden zijn afhankelijk van het geïmplementeerde model. De client registreert verzoeken en
antwoorden; deel daarom geen logbestanden met gevoelige informatie.

### Configuratie van Microsoft Foundry-modellen

De LangChain4j-client gebruikt het Azure OpenAI v1-compatibele eindpunt dat Microsoft Foundry beschikbaar stelt:
Microsoft Foundry:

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

`AZURE_OPENAI_DEPLOYMENT` moet overeenkomen met de naam die aan het model is
toegewezen. Deze kan afwijken van de naam van het onderliggende model.

## Afhankelijkheden

Het project vereist de volgende belangrijke afhankelijkheden:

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

De server schakelt over op het Streamable HTTP-transport in `src/main/resources/application.properties`:

```properties
spring.ai.mcp.server.protocol=MODERN
```

## Het project bouwen

Bouw het project met Maven:
```bash
./mvnw clean verify
```

Voer op Windows uit `.\mvnw.cmd clean verify`. De tests starten een willekeurige loopback-
poort en gebruiken MCP Java SDK 2.2.0 en LangChain4j 1.24.1 om alle rekenmachinetools te ontdekken en aan te roepen.
Er zijn geen cloudreferenties nodig. Live aanroepen naar Microsoft Foundry zijn een aparte stap waarvoor referenties nodig zijn.
Live aanroepen naar Microsoft Foundry zijn een
aparte stap waarvoor referenties nodig zijn.

De server luistert op `127.0.0.1` en valideert Host- en Origin-headers aan de hand van
loopback-allowlists. Elk verzoek bevat een eigen versie en mogelijkheden.

## De server uitvoeren

### Java gebruiken

```bash
java -jar target/calculator-server-0.0.1-SNAPSHOT.jar
```

### MCP Inspector gebruiken

MCP Inspector is een handige tool om met MCP-services te werken. Zo gebruik je Inspector met deze rekenmachineservice:

1. **MCP Inspector installeren en uitvoeren** in een nieuw terminalvenster:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0
   ```

2. **De webinterface openen** door op de URL te klikken die de app weergeeft (meestal http://localhost:6274)

3. **De verbinding configureren**:
   - Stel het transporttype in op "Streamable HTTP"
   - Stel de URL in op het MCP-eindpunt van je actieve server: `http://127.0.0.1:8080/mcp`
   - Klik op "Connect"

4. **De tools gebruiken**:
   - Klik op "List Tools" om de beschikbare rekenmachinebewerkingen te bekijken
   - Selecteer een tool en klik op "Run Tool" om een bewerking uit te voeren

De volgende historische schermafbeelding van Inspector v0.10.2 toont alleen een `divide`
resultaat. Het SSE-transport en de `/sse` URL zijn niet de huidige configuratie hierboven.

![Oudere Inspector-versie met een deling van 1 door 2 en het geslaagde resultaat 0.50.](../../../../../../translated_images/nl/tool.c75a0b2380efcf1a.webp)

Geef voor een deterministische CLI-controle met het huidige protocol de protocolperiode expliciet op:

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:8080/mcp --transport http --protocol-era modern --connect-timeout 15000 --method tools/call --tool-name add --tool-arg a=5 b=3
```

De tool retourneert `5.00 + 3.00 = 8.00`. Inspector-doelen die ad hoc worden ingesteld,
vallen anders standaard terug op de oudere protocolperiode.

### Docker gebruiken

Het project bevat een Dockerfile voor implementatie in een container:

1. **De Docker-image bouwen**:
   ```bash
   docker build -t calculator-mcp-service .
   ```

2. **De Docker-container uitvoeren**:
   ```bash
   docker run --rm -p 127.0.0.1:8080:8080 -e SERVER_ADDRESS=0.0.0.0 calculator-mcp-service
   ```

Hiermee wordt het volgende gedaan:
- Een Docker-image met meerdere fasen bouwen met Maven 3.9.16 en Eclipse Temurin 25
- Een geoptimaliseerde containerimage maken
- De service beschikbaar maken op poort 8080
- De MCP-rekenmachineservice starten in de container

Je kunt de service bereiken op `http://localhost:8080` wanneer de container actief is.
`SERVER_ADDRESS` maakt het doorsturen van containerpoorten mogelijk; de gepubliceerde hostpoort
blijft beperkt tot loopback. Controleer de allowlists en autorisatie voordat je de service
buiten het lokale netwerk implementeert. Het uitvoeren van de container staat los van de Maven-tests.

## Probleemoplossing

### Veelvoorkomende problemen met modelverbindingen

1. **Verificatiefouten**: Controleer of `AZURE_OPENAI_API_KEY` bij de
   resource hoort die wordt aangeduid door `AZURE_OPENAI_ENDPOINT`.
2. **Implementatie niet gevonden**: Controleer of `AZURE_OPENAI_DEPLOYMENT` precies overeenkomt met
   de implementatienaam in Microsoft Foundry.
3. **Snelheidsbeperking**: Controleer het quotum van de implementatie en probeer het opnieuw na de intervalduur
   die de service teruggeeft.
4. **Verbinding met de rekenmachine geweigerd**: Controleer of de server actief is op poort
   8080. De LangChain4j-client gebruikt `localhost`, terwijl de server luistert op
   IPv4-loopback (`127.0.0.1`). Als `localhost` op je
   computer naar IPv6 wordt omgezet, configureer Java dan zo dat IPv4 de voorkeur krijgt voordat je de Maven-client start:

   ```powershell
   $env:MAVEN_OPTS = "$env:MAVEN_OPTS -Djava.net.preferIPv4Stack=true"
   ```

   Gebruik in een POSIX-shell
   `export MAVEN_OPTS="${MAVEN_OPTS} -Djava.net.preferIPv4Stack=true"` in plaats daarvan.

Raadpleeg voor meer hulp de
[LangChain4j-documentatie](https://github.com/langchain4j/langchain4j) en de
[Microsoft Foundry-documentatie](https://learn.microsoft.com/azure/ai-foundry/).

## Controleer wat je hebt geleerd

Is een actieve modelimplementatie nodig om een lokale test te laten slagen? Nee. De Maven-tests
gebruiken lokale testgegevens; voor live modelaanroepen zijn aparte referenties en een implementatie nodig.

## Samenvatting

De rekenmachine biedt rekenkundige tools via lokale Streamable HTTP. Offline
tests oefenen de MCP-service afzonderlijk van de optionele modelclient.

## Volgende stappen

Ga verder met [je eerste client](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->