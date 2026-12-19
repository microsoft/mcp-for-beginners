# Eenvoudige MCP-rekenmachine

> [!NOTE]
> Deze les richt zich op [MCP-specificatie 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
> De les gebruikt Spring Boot 4.1.2, Spring AI 2.1.0, MCP Java SDK 2.2.0 en Java 25 LTS.
> Het `MODERN` transport verwerkt onafhankelijke POST-verzoeken op `/mcp`.

Deze service biedt basisbewerkingen van een rekenmachine via het Model Context Protocol (MCP) met Spring Boot en het WebFlux Streamable HTTP-transport. Het is ontworpen als een eenvoudig voorbeeld voor beginners die meer willen leren over MCP-implementaties.

## Wat je zult leren

Bouw een lokale HTTP-server en ontdek of roep de rekenmachinetools ervan aan.

Voor meer informatie, zie de [MCP Server Boot Starter](https://docs.spring.io/spring-ai/reference/api/mcp/mcp-server-boot-starter-docs.html) referentiedocumentatie.


## Gebruik de service

De service stelt de volgende tools beschikbaar via het MCP-protocol:

- `add(a, b)`: Tel twee getallen bij elkaar op
- `subtract(a, b)`: Trek het tweede getal af van het eerste
- `multiply(a, b)`: Vermenigvuldig twee getallen
- `divide(a, b)`: Deel het eerste getal door het tweede (met controle op nul)
- `power(base, exponent)`: Bereken de macht van een getal
- `squareRoot(number)`: Bereken de vierkantswortel (met controle op negatieve getallen)
- `modulus(a, b)`: Bereken de rest bij deling
- `absolute(number)`: Bereken de absolute waarde
- `help()`: Geef de beschikbare calculatorbewerkingen weer

## Vereisten

- Java 25 LTS (JDK), bijvoorbeeld [Eclipse Temurin 25.0.5.1+2](https://github.com/adoptium/temurin25-binaries/releases/tag/jdk-25.0.5.1%2B2). De meegeleverde Maven-wrapper downloadt Maven 3.9.16.
- [Node.js 26.14.0 LTS](https://nodejs.org/) voor `npx`, om de server te testen
  met de MCP Inspector.

Voer de onderstaande opdrachten uit vanuit deze map.

## Afhankelijkheden

Het project vereist de volgende belangrijkste afhankelijkheden:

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

Het transport wordt geselecteerd in `src/main/resources/application.properties`:

```properties
spring.ai.mcp.server.protocol=MODERN
```

De server bindt aan `127.0.0.1`. De headervalidator van de SDK staat alleen loopback-
Host- en Origin-waarden toe. Er is geen sessie of initialisatie
handshake vereist: elk verzoek bevat zijn versie en mogelijkheden.
Dit lokale voorbeeld verifieert de aanroepers niet; stel het niet openbaar beschikbaar.

## Bouw het project

Bouw het project met de Maven-wrapper:

```bash
./mvnw clean verify
```

Gebruik op Windows `.\mvnw.cmd clean verify`. De tests starten een willekeurige lokale poort,
gebruiken de officiële SDK-client om alle negen tools te ontdekken en aan te roepen, en controleren
de resultaattypen op wire-niveau, het cachebeleid, versie-incompatibiliteit en afwijzing van Origin.

## Start de server

### Gebruik Java

```bash
java -jar target/calculator-server-0.0.1-SNAPSHOT.jar
```

De server luistert op `127.0.0.1:8080`. Laat de server draaien terwijl je deze test,
omdat Inspector er via HTTP verbinding mee maakt. Controleer dit met
`curl http://127.0.0.1:8080/health`; het antwoord bevat `"status":"UP"`.

### MCP Inspector gebruiken

De MCP Inspector is een handig gereedschap voor interactie met MCP services. Om het te gebruiken met deze calculator service:

1. **Installeer en start MCP Inspector** in een nieuw terminalvenster:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0
   ```

2. **Open de webinterface** door op de URL te klikken die door de app wordt weergegeven (doorgaans http://localhost:6274)

3. **Configureer de verbinding**:
   - Stel het transporttype in op "Streamable HTTP"
   - Stel de URL in op het MCP-eindpunt van je actieve server:
     `http://127.0.0.1:8080/mcp`
   - Klik op "Verbinden"

4. **Gebruik de tools**:
   - Klik op "Tools weergeven" om de beschikbare rekenmachinebewerkingen te bekijken
   - Selecteer een tool en klik op "Tool uitvoeren" om een bewerking uit te voeren

Deze historische afbeelding van Inspector 0.10.2 illustreert een toolaanroep. De afbeelding toont het
verouderde HTTP+SSE-transport, niet de huidige verbindingsinstellingen hierboven.

![Eerdere Inspector die de invoer voor delen en een geslaagd resultaat van 0,50 toont.](../../../../../../translated_images/nl/tool.40e180a7b0d0fe20.webp)

### Gebruik MCP Inspector in CLI-modus

Terwijl de server actief is, kun je hem ook vanaf de opdrachtregel testen:

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:8080/mcp --transport http --protocol-era modern --connect-timeout 15000 --format json --method tools/call --tool-name add --tool-arg a=5 b=3
```

De `add` resultaattekst is `5.00 + 3.00 = 8.00`. Andere velden in de
uitvoer van Inspector kunnen variëren.

Geef `--protocol-era modern` expliciet op: ad-hoc Inspector-doelen vallen anders terug op het oudere protocoltijdperk. Inspector normaliseert zijn CLI-uitvoer; de
ruwe serverreactie bevat ook
wordt gedekt door de `resultType: "complete"`geautomatiseerde wire-tests.
automatische wire-tests.

## Problemen oplossen

Als de client geen verbinding kan maken, controleer dan of de server op poort 8080 actief is.
Als het vastgezette Inspector-pakket niet in je npm-register staat, gebruik dan de
[instructies voor bouwen vanaf de broncode](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
voor een alternatief dat alleen de CLI gebruikt.

## Controleer je begrip

Waarom de Java-server laten draaien wanneer je Inspector gebruikt? Inspector maakt verbinding met
het bestaande HTTP-eindpunt van de server in plaats van de server te starten.

## Samenvatting

De lokale server biedt rekenhulpmiddelen aan via Streamable HTTP.

## Wat nu?

Ga verder met [je eerste klant](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->