# Grundlæggende MCP-tjeneste til lommeregner

> [!NOTE]
> Denne lektion er rettet mod [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
> Den bruger Spring Boot 4.1.2, Spring AI 2.1.0, MCP Java SDK 2.2.0 og Java 25 LTS.
> Transporten `MODERN` håndterer uafhængige POST-anmodninger på `/mcp`.

Denne tjeneste tilbyder grundlæggende lommeregnerfunktioner via Model Context Protocol (MCP) med Spring Boot og WebFlux Streamable HTTP-transporten. Den er designet som et enkelt eksempel for begyndere, der lærer om MCP-implementeringer.

## Det lærer du

Byg en lokal HTTP-server, og find eller kald dens lommeregnerfunktioner.

Du kan finde flere oplysninger i [MCP Server Boot Starter](https://docs.spring.io/spring-ai/reference/api/mcp/mcp-server-boot-starter-docs.html) referencedokumentationen.


## Brug tjenesten

Tjenesten stiller følgende værktøjer til rådighed via MCP-protokollen:

- `add(a, b)`: Læg to tal sammen
- `subtract(a, b)`: Træk det andet tal fra det første
- `multiply(a, b)`: Gang to tal med hinanden
- `divide(a, b)`: Divider det første tal med det andet (med kontrol af division med nul)
- `power(base, exponent)`: Beregn et tals potens
- `squareRoot(number)`: Beregn kvadratroden (med kontrol af negative tal)
- `modulus(a, b)`: Beregn resten ved division
- `absolute(number)`: Beregn den absolutte værdi
- `help()`: Vis de tilgængelige lommeregnerfunktioner

## Forudsætninger

- Java 25 LTS (JDK), for eksempel [Eclipse Temurin 25.0.5.1+2](https://github.com/adoptium/temurin25-binaries/releases/tag/jdk-25.0.5.1%2B2). Den medfølgende Maven-wrapper downloader Maven 3.9.16.
- [Node.js 26.14.0 LTS](https://nodejs.org/) til `npx`, for at teste serveren
  med MCP Inspector.

Kør kommandoerne nedenfor fra denne mappe.

## Afhængigheder

Projektet kræver følgende vigtige afhængigheder:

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

Transporten vælges i `src/main/resources/application.properties`:

```properties
spring.ai.mcp.server.protocol=MODERN
```

Serveren lytter på `127.0.0.1`. Dens SDK-headervalidator tillader kun loopback-
værdier for Host og Origin. Den kræver ikke en session eller et initialiserings-
håndtryk: hver anmodning indeholder sin version og sine funktioner.
Dette lokale eksempel autentificerer ikke brugere; eksponér det ikke offentligt.

## Byg projektet

Byg projektet med Maven-wrapperen:

```bash
./mvnw clean verify
```

På Windows skal du bruge `.\mvnw.cmd clean verify`. Testene starter en tilfældig lokal port,
bruger den officielle SDK-klient til at finde og kalde alle ni værktøjer og kontrollerer
resultattyper på wire-niveau, cachepolitik, versionsuoverensstemmelse og afvisning af Origin.

## Start serveren

### Brug Java

```bash
java -jar target/calculator-server-0.0.1-SNAPSHOT.jar
```

Serveren lytter på `127.0.0.1:8080`. Lad den køre, mens du tester den,
da Inspector opretter forbindelse til den via HTTP. Kontrollér den med
`curl http://127.0.0.1:8080/health`; svaret indeholder `"status":"UP"`.

### Brug MCP Inspector

MCP Inspector er et nyttigt værktøj til at interagere med MCP-tjenester. Sådan bruger du det med denne lommeregner-tjeneste:

1. **Installer og kør MCP Inspector** i et nyt terminalvindue:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0
   ```

2. **Åbn webgrænsefladen** ved at klikke på den URL, som appen viser (typisk http://localhost:6274)

3. **Konfigurer forbindelsen**:
   - Indstil transporttypen til "Streamable HTTP"
   - Indstil URL'en til MCP-endpointet på din kørende server:
     `http://127.0.0.1:8080/mcp`
   - Klik på "Connect"

4. **Brug værktøjerne**:
   - Klik på "List Tools" for at se de tilgængelige lommeregnerfunktioner
   - Vælg et værktøj, og klik på "Run Tool" for at udføre en handling

Dette historiske Inspector 0.10.2-billede viser et værktøjskald. Det viser den
forældede HTTP+SSE-transport, ikke de aktuelle forbindelsesindstillinger ovenfor.

![Tidligere Inspector-visning med divisionsinput og et vellykket resultat på 0,50.](../../../../../../translated_images/da/tool.40e180a7b0d0fe20.webp)

### Brug MCP Inspector i CLI-tilstand

Mens serveren kører, kan du også teste den fra kommandolinjen:

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:8080/mcp --transport http --protocol-era modern --connect-timeout 15000 --format json --method tools/call --tool-name add --tool-arg a=5 b=3
```

Resultatteksten `add` er `5.00 + 3.00 = 8.00`. Andre felter i
Inspector-outputtet kan variere.

Angiv `--protocol-era modern` udtrykkeligt: Inspector-mål angivet ad hoc
bruger ellers som standard den ældre protokolperiode. Inspector normaliserer sit CLI-output; det
rå serversvar indeholder også `resultType: "complete"`, som dækkes af de
automatiserede wire-tests.

## Fejlfinding

Hvis klienten ikke kan oprette forbindelse, skal du kontrollere, at serveren kører på port 8080.
Hvis den fastlåste Inspector-pakke ikke findes i dit npm-register, kan du bruge
[vejledningen til at bygge fra kildekoden](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
som et alternativ, der kun bruger CLI.

## Kontrollér din forståelse

Hvorfor skal Java-serveren blive ved med at køre, når du bruger Inspector? Inspector opretter forbindelse til
serverens eksisterende HTTP-endpoint i stedet for at starte serveren.

## Opsummering

Den lokale server stiller lommeregnerfunktioner til rådighed via Streamable HTTP.

## Hvad nu?

Fortsæt med [din første klient](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->