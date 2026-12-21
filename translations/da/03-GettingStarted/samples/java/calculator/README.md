# Grundlæggende MCP-beregner-tjeneste

> [!NOTE]
> Denne lektion er målrettet [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
> Brug Java 25 LTS (Temurin 25.0.5.1+2), Maven 3.9.16, Spring Boot 4.1.2,
> Spring AI 2.1.0, MCP Java SDK 2.2.0 og LangChain4j 1.24.1.
> Transporten `MODERN` sender uafhængige POST-anmodninger til `/mcp`.

Denne tjeneste tilbyder grundlæggende lommeregnerfunktioner via Model Context Protocol (MCP) med Spring Boot og Streamable HTTP-transporten via WebFlux. Den er udformet som et enkelt eksempel for begyndere, der vil lære om MCP-implementeringer.

Du kan finde flere oplysninger i [MCP Server Boot Starter](https://docs.spring.io/spring-ai/reference/api/mcp/mcp-server-boot-starter-docs.html) referencedokumentationen.

## Det lærer du

Byg en lokal lommeregner-server, find dens værktøjer, og skeln mellem en
offline protokoltest og en modelbaseret klient.

## Forudsætninger

Gennemgå [lektionen om den første server](../../../01-first-server/README.md) og
installér Java 25. Den medfølgende Maven-wrapper downloader Maven efter behov.
Inspector kræver Node.js 26.14.0; den valgfrie modelklient kræver også en
Microsoft Foundry-implementering og legitimationsoplysninger.

## Oversigt

Tjenesten viser:
- Understøttelse af Streamable HTTP-transportens (`/mcp` endpoint)
- Automatisk registrering af værktøjer ved hjælp af Spring AIs `@Tool` annotering
- Grundlæggende lommeregnerfunktioner:
  - Addition, subtraktion, multiplikation, division
  - Potensberegning og kvadratrod
  - Modulo (rest) og absolutværdi
  - Hjælpefunktion med beskrivelser af funktionerne

## Brug tjenesten

Tjenesten eksponerer følgende API-endpoints via MCP-protokollen:

- `add(a, b)`: Læg to tal sammen
- `subtract(a, b)`: Træk det andet tal fra det første
- `multiply(a, b)`: Multiplicer to tal
- `divide(a, b)`: Divider det første tal med det andet (med kontrol for nul)
- `power(base, exponent)`: Beregn et tals potens
- `squareRoot(number)`: Beregn kvadratroden (med kontrol af negative tal)
- `modulus(a, b)`: Beregn resten ved division
- `absolute(number)`: Beregn den absolutte værdi
- `help()`: Hent oplysninger om tilgængelige funktioner

## Testklient

En enkel testklient er inkluderet i `com.microsoft.mcp.sample.client` pakken. Klassen `SDKClient` demonstrerer de tilgængelige funktioner i lommeregner-tjenesten.

## Brug LangChain4j-klienten

Projektet indeholder et eksempel på en LangChain4j-klient i
`com.microsoft.mcp.sample.client.LangChain4jClient` der viser, hvordan man kan
integrere lommeregner-tjenesten med en Microsoft Foundry-model.

### Forudsætninger

1. Opret en Microsoft Foundry-ressource, og implementér en aktiv model, f.eks.
   `gpt-5.1`.
2. Angiv modelendpunktet, API-nøglen og implementeringsnavnet:

   ```bash
   export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
   export AZURE_OPENAI_API_KEY="<api-key>"
   export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
   ```

   Brug følgende i PowerShell:

   ```powershell
   $env:AZURE_OPENAI_ENDPOINT = "https://<resource-name>.openai.azure.com"
   $env:AZURE_OPENAI_API_KEY = "<api-key>"
   $env:AZURE_OPENAI_DEPLOYMENT = "gpt-5.1"
   ```

3. Kontrollér
   [Microsoft Foundrys tidsplan for udfasning af modeller](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
   før du vælger en implementering.
4. Sørg for, at lommeregner-serveren kører på `localhost:8080`.

### Kør LangChain4j-klienten

Dette eksempel viser:
- Tilslutning til MCP-lommeregner-serveren via Streamable HTTP-transporten (`http://localhost:8080/mcp`)
- Brug af LangChain4j til at oprette en chatbot, der benytter lommeregnerfunktioner
- Integration med en implementeret Microsoft Foundry-model

Klienten sender følgende eksempelforespørgsler for at demonstrere funktionaliteten:
1. Beregning af summen af to tal
2. Beregning af kvadratroden af et tal
3. Hentning af hjælpeoplysninger om tilgængelige lommeregnerfunktioner

Mens serveren kører, skal du åbne en anden terminal i projektmappen og
køre klienten. Klienten ligger i testkilderne, så den skal bruge testens
classpath:

```bash
./mvnw test-compile org.codehaus.mojo:exec-maven-plugin:3.6.2:java \
  -Dexec.classpathScope=test \
  -Dexec.mainClass=com.microsoft.mcp.sample.client.LangChain4jClient
```

Brug følgende i PowerShell:

```powershell
.\mvnw.cmd test-compile org.codehaus.mojo:exec-maven-plugin:3.6.2:java `
  '-Dexec.classpathScope=test' `
  '-Dexec.mainClass=com.microsoft.mcp.sample.client.LangChain4jClient'
```

Se konsoloutputtet for at se, hvordan modellen bruger lommeregnerens værktøjer.
Svarene afhænger af den implementerede model. Klienten logger anmodninger og
svar, så del ikke logfiler, der indeholder følsomme oplysninger.

### Konfiguration af Microsoft Foundry-modellen

LangChain4j-klienten bruger det Azure OpenAI v1-kompatible endpoint, der stilles til rådighed af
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

`AZURE_OPENAI_DEPLOYMENT` skal svare til det navn, der blev tildelt, da modellen blev
implementeret, hvilket kan afvige fra det underliggende modelnavn.

## Afhængigheder

Projektet kræver følgende vigtige afhængigheder:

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

Serveren skifter til Streamable HTTP-transporten i `src/main/resources/application.properties`:

```properties
spring.ai.mcp.server.protocol=MODERN
```

## Byg projektet

Byg projektet med Maven:
```bash
./mvnw clean verify
```

Kør følgende på Windows `.\mvnw.cmd clean verify`. Testene starter på en tilfældig loopback-port og bruger
MCP Java SDK 2.2.0 og LangChain4j 1.24.1 til at finde og kalde
alle lommeregnerens værktøjer.
Der kræves ingen cloud-legitimationsoplysninger. Aktive Microsoft Foundry-kald er et
separat trin, der kræver legitimationsoplysninger.

Serveren binder til `127.0.0.1` og validerer Host- og Origin-headere mod
loopback-allowlister. Hver anmodning medfører sin egen version og sine egne funktioner.

## Kør serveren

### Brug Java

```bash
java -jar target/calculator-server-0.0.1-SNAPSHOT.jar
```

### Brug MCP Inspector

MCP Inspector er et nyttigt værktøj til at interagere med MCP-tjenester. Sådan bruger du det med denne lommeregner-tjeneste:

1. **Installér og kør MCP Inspector** i et nyt terminalvindue:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0
   ```

2. **Åbn webbrugerfladen** ved at klikke på den URL, som appen viser (typisk http://localhost:6274)

3. **Konfigurér forbindelsen**:
   - Indstil transporttypen til "Streamable HTTP"
   - Indstil URL'en til MCP-endpointet på din kørende server: `http://127.0.0.1:8080/mcp`
   - Klik på "Connect"

4. **Brug værktøjerne**:
   - Klik på "List Tools" for at se de tilgængelige lommeregnerfunktioner
   - Vælg et værktøj, og klik på "Run Tool" for at udføre en funktion

Følgende historiske skærmbillede fra Inspector v0.10.2 viser kun et `divide`
resultat. Dets SSE-transport og `/sse` URL er ikke den aktuelle opsætning ovenfor.

![Ældre Inspector, der viser division af 1 med 2 med et vellykket resultat på 0,50.](../../../../../../translated_images/da/tool.c75a0b2380efcf1a.webp)

Angiv protokolepoken eksplicit for at udføre en deterministisk CLI-kontrol med den aktuelle protokol:

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:8080/mcp --transport http --protocol-era modern --connect-timeout 15000 --method tools/call --tool-name add --tool-arg a=5 b=3
```

Værktøjet returnerer `5.00 + 3.00 = 8.00`. Ad hoc-mål i Inspector
bruger ellers som standard den ældre protokolepoke.

### Brug Docker

Projektet indeholder en Dockerfile til containerbaseret udrulning:

1. **Byg Docker-imaget**:
   ```bash
   docker build -t calculator-mcp-service .
   ```

2. **Kør Docker-containeren**:
   ```bash
   docker run --rm -p 127.0.0.1:8080:8080 -e SERVER_ADDRESS=0.0.0.0 calculator-mcp-service
   ```

Dette vil:
- Bygge et Docker-image i flere trin med Maven 3.9.16 og Eclipse Temurin 25
- Oprette et optimeret container-image
- Eksponere tjenesten på port 8080
- Starte MCP-lommeregner-tjenesten i containeren

Du kan få adgang til tjenesten på `http://localhost:8080` når containeren kører.
`SERVER_ADDRESS` muliggør portviderestilling fra containeren; den offentliggjorte værtport
forbliver begrænset til loopback. Gennemgå tilladelseslisterne og godkendelsen, før du
udruller uden for den lokale maskine. Kørsel i en container er adskilt fra Maven-testene.

## Fejlfinding

### Almindelige problemer med modeltilslutning

1. **Godkendelsesfejl**: Bekræft, at `AZURE_OPENAI_API_KEY` tilhører den
   ressource, der er identificeret ved `AZURE_OPENAI_ENDPOINT`.
2. **Implementeringen blev ikke fundet**: Bekræft, at `AZURE_OPENAI_DEPLOYMENT` stemmer nøjagtigt overens med
   implementeringsnavnet i Microsoft Foundry.
3. **Hastighedsbegrænsning**: Kontrollér implementeringskvoten, og prøv igen efter det tidsinterval,
   som tjenesten har angivet.
4. **Forbindelse til lommeregneren afvist**: Bekræft, at serveren kører på port
   8080. LangChain4j-klienten bruger `localhost`, mens serveren lytter på
   IPv4-loopback (`127.0.0.1`). Hvis `localhost` oversættes til IPv6 på din
   maskine, skal du konfigurere Java til at foretrække IPv4, før du starter Maven-klienten:

   ```powershell
   $env:MAVEN_OPTS = "$env:MAVEN_OPTS -Djava.net.preferIPv4Stack=true"
   ```

   Brug følgende i en POSIX-shell
   `export MAVEN_OPTS="${MAVEN_OPTS} -Djava.net.preferIPv4Stack=true"` i stedet.

Du kan få mere hjælp i
[LangChain4j-dokumentationen](https://github.com/langchain4j/langchain4j) og
[Microsoft Foundry-dokumentationen](https://learn.microsoft.com/azure/ai-foundry/).

## Kontrollér din forståelse

Kræver en vellykket lokal test en aktiv modelimplementering? Nej. Maven-testene
bruger lokale testdata; aktive modelkald kræver separate legitimationsoplysninger og en implementering.

## Opsummering

Lommeregneren eksponerer aritmetiske værktøjer via lokal Streamable HTTP. Offline
test afprøver MCP-tjenesten separat fra den valgfrie modelklient.

## Hvad er det næste?

Fortsæt med [din første klient](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->