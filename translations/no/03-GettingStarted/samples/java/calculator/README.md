# MCP-tjeneste for enkel kalkulator

> [!NOTE]
> Denne leksjonen tar utgangspunkt i [MCP-spesifikasjonen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
> Bruk Java 25 LTS (Temurin 25.0.5.1+2), Maven 3.9.16, Spring Boot 4.1.2,
> Spring AI 2.1.0, MCP Java SDK 2.2.0 og LangChain4j 1.24.1.
> Transporten `MODERN` betjener uavhengige POST-forespørsler på `/mcp`.

Denne tjenesten tilbyr grunnleggende kalkulatoroperasjoner via Model Context Protocol (MCP) med Spring Boot og WebFlux Streamable HTTP-transport. Den er laget som et enkelt eksempel for nybegynnere som vil lære om MCP-implementeringer.

Hvis du vil ha mer informasjon, kan du se [MCP Server Boot Starter](https://docs.spring.io/spring-ai/reference/api/mcp/mcp-server-boot-starter-docs.html) referansedokumentasjonen.

## Dette skal du lære

Bygg en lokal kalkulatorserver, finn verktøyene dens, og skill mellom en
frakoblet protokolltest og en modellbasert klient.

## Forutsetninger

Gå gjennom [leksjonen om den første serveren](../../../01-first-server/README.md) og
installer Java 25. Den medfølgende Maven-wrapperen laster ned Maven ved behov.
Inspector krever Node.js 26.14.0. Den valgfrie modellklienten trenger også en
Microsoft Foundry-distribusjon og legitimasjon.

## Oversikt

Tjenesten viser frem:
- Støtte for Streamable HTTP-transporten (`/mcp` endepunkt)
- Automatisk verktøyregistrering ved hjelp av Spring AIs `@Tool` annotasjon
- Grunnleggende kalkulatorfunksjoner:
  - Addisjon, subtraksjon, multiplikasjon, divisjon
  - Potensregning og kvadratrot
  - Modulo (rest) og absoluttverdi
  - Hjelpefunksjon for beskrivelser av operasjoner

## Bruk tjenesten

Tjenesten viser følgende API-endepunkter via MCP-protokollen:

- `add(a, b)`: Legg sammen to tall
- `subtract(a, b)`: Trekk det andre tallet fra det første
- `multiply(a, b)`: Multipliser to tall
- `divide(a, b)`: Divider det første tallet med det andre (med kontroll for divisjon med null)
- `power(base, exponent)`: Beregn potensen av et tall
- `squareRoot(number)`: Beregn kvadratroten (med kontroll for negative tall)
- `modulus(a, b)`: Beregn resten ved divisjon
- `absolute(number)`: Beregn absoluttverdien
- `help()`: Hent informasjon om tilgjengelige operasjoner

## Testklient

En enkel testklient er inkludert i `com.microsoft.mcp.sample.client` pakken. Klassen `SDKClient` viser de tilgjengelige operasjonene i kalkulatortjenesten.

## Bruk LangChain4j-klienten

Prosjektet inneholder et eksempel på en LangChain4j-klient i
`com.microsoft.mcp.sample.client.LangChain4jClient` som viser hvordan du kan
integrere kalkulatortjenesten med en Microsoft Foundry-modell.

### Forutsetninger

1. Opprett en Microsoft Foundry-ressurs og distribuer en aktiv modell, for eksempel
   `gpt-5.1`.
2. Angi modellens endepunkt, API-nøkkel og distribusjonsnavn:

   ```bash
   export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
   export AZURE_OPENAI_API_KEY="<api-key>"
   export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
   ```

   Bruk følgende i PowerShell:

   ```powershell
   $env:AZURE_OPENAI_ENDPOINT = "https://<resource-name>.openai.azure.com"
   $env:AZURE_OPENAI_API_KEY = "<api-key>"
   $env:AZURE_OPENAI_DEPLOYMENT = "gpt-5.1"
   ```

3. Sjekk
   [tidsplanen for utfasing av Microsoft Foundry-modeller](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
   før du velger en distribusjon.
4. Kontroller at kalkulatorserveren kjører på `localhost:8080`.

### Kjør LangChain4j-klienten

Dette eksemplet viser:
- Tilkobling til MCP-kalkulatorserveren via Streamable HTTP-transport (`http://localhost:8080/mcp`)
- Bruk av LangChain4j til å opprette en chatbot som benytter kalkulatoroperasjoner
- Integrasjon med en distribuert Microsoft Foundry-modell

Klienten sender følgende eksempelspørringer for å demonstrere funksjonaliteten:
1. Beregning av summen av to tall
2. Beregning av kvadratroten av et tall
3. Henting av hjelpeinformasjon om tilgjengelige kalkulatoroperasjoner

Når serveren kjører, åpner du en ny terminal i denne prosjektkatalogen og
kjører klienten. Klienten ligger i testkildekoden, så den trenger testens
klassesti:

```bash
./mvnw test-compile org.codehaus.mojo:exec-maven-plugin:3.6.2:java \
  -Dexec.classpathScope=test \
  -Dexec.mainClass=com.microsoft.mcp.sample.client.LangChain4jClient
```

Bruk følgende i PowerShell:

```powershell
.\mvnw.cmd test-compile org.codehaus.mojo:exec-maven-plugin:3.6.2:java `
  '-Dexec.classpathScope=test' `
  '-Dexec.mainClass=com.microsoft.mcp.sample.client.LangChain4jClient'
```

Se på konsollutdataene for å se hvordan modellen bruker kalkulatorverktøyene.
Svarene avhenger av den distribuerte modellen. Klienten logger forespørsler og
svar, så ikke del logger som inneholder sensitiv informasjon.

### Konfigurasjon av Microsoft Foundry-modell

LangChain4j-klienten bruker det Azure OpenAI v1-kompatible endepunktet som
Microsoft Foundry tilbyr:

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

`AZURE_OPENAI_DEPLOYMENT` må samsvare med navnet som ble tilordnet da modellen
ble distribuert. Dette kan være et annet navn enn navnet på den underliggende modellen.

## Avhengigheter

Prosjektet krever følgende viktige avhengigheter:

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

Serveren bytter til Streamable HTTP-transport i `src/main/resources/application.properties`:

```properties
spring.ai.mcp.server.protocol=MODERN
```

## Bygg prosjektet

Bygg prosjektet med Maven:
```bash
./mvnw clean verify
```

Kjør følgende på Windows `.\mvnw.cmd clean verify`. Testene starter en tilfeldig loopback-
port og bruker MCP Java SDK 2.2.0 og LangChain4j 1.24.1 til å finne og kalle
alle kalkulatorverktøyene.
Ingen skylegitimasjon er nødvendig. Direkte kall til Microsoft Foundry er et
separat trinn som krever legitimasjon.

Serveren lytter på `127.0.0.1` og validerer Host- og Origin-headere mot
loopback-tillatelseslister. Hver forespørsel har sin egen versjon og sine egne funksjoner.

## Kjør serveren

### Bruk Java

```bash
java -jar target/calculator-server-0.0.1-SNAPSHOT.jar
```

### Bruk MCP Inspector

MCP Inspector er et nyttig verktøy for samhandling med MCP-tjenester. Slik bruker du det med denne kalkulatortjenesten:

1. **Installer og start MCP Inspector** i et nytt terminalvindu:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0
   ```

2. **Åpne nettgrensesnittet** ved å klikke på URL-en som vises av appen (vanligvis http://localhost:6274)

3. **Konfigurer tilkoblingen**:
   - Angi transporttypen til «Streamable HTTP»
   - Angi URL-en til den kjørende serverens MCP-endepunkt: `http://127.0.0.1:8080/mcp`
   - Klikk på «Connect»

4. **Bruk verktøyene**:
   - Klikk på «List Tools» for å se tilgjengelige kalkulatoroperasjoner
   - Velg et verktøy og klikk på «Run Tool» for å utføre en operasjon

Følgende historiske skjermbilde fra Inspector v0.10.2 viser bare et `divide`
resultat. SSE-transporten og `/sse` URL-en er ikke det gjeldende oppsettet ovenfor.

![Eldre Inspector som viser divisjon av 1 på 2 med et vellykket resultat på 0.50.](../../../../../../translated_images/no/tool.c75a0b2380efcf1a.webp)

For en deterministisk kontroll av gjeldende protokoll via CLI, angir du protokollperioden eksplisitt:

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:8080/mcp --transport http --protocol-era modern --connect-timeout 15000 --method tools/call --tool-name add --tool-arg a=5 b=3
```

Verktøyet returnerer `5.00 + 3.00 = 8.00`. Mål i Inspector som angis manuelt,
bruker ellers den eldre protokollperioden som standard.

### Bruk Docker

Prosjektet inneholder en Dockerfile for containerbasert distribusjon:

1. **Bygg Docker-imaget**:
   ```bash
   docker build -t calculator-mcp-service .
   ```

2. **Kjør Docker-containeren**:
   ```bash
   docker run --rm -p 127.0.0.1:8080:8080 -e SERVER_ADDRESS=0.0.0.0 calculator-mcp-service
   ```

Dette vil:
- Bygge et Docker-image i flere trinn med Maven 3.9.16 og Eclipse Temurin 25
- Opprette et optimalisert container-image
- Eksponere tjenesten på port 8080
- Starte MCP-kalkulatortjenesten i containeren

Du får tilgang til tjenesten på `http://localhost:8080` når containeren kjører.
`SERVER_ADDRESS` muliggjør portvideresending fra containeren. Den publiserte vertsporten
forblir begrenset til loopback. Gå gjennom tillatelseslistene og autoriseringen før
distribusjon utenfor den lokale maskinen. Kjøring i container er separat fra Maven-testene.

## Feilsøking

### Vanlige problemer med modelltilkobling

1. **Autentiseringsfeil**: Bekreft at `AZURE_OPENAI_API_KEY` tilhører
   ressursen som identifiseres av `AZURE_OPENAI_ENDPOINT`.
2. **Fant ikke distribusjonen**: Bekreft at `AZURE_OPENAI_DEPLOYMENT` samsvarer nøyaktig med
   distribusjonsnavnet i Microsoft Foundry.
3. **Begrensning av forespørsler**: Kontroller distribusjonskvoten, og prøv på nytt etter tidsintervallet
   som tjenesten oppgir.
4. **Tilkobling til kalkulatoren ble avvist**: Kontroller at serveren kjører på port
   8080. LangChain4j-klienten bruker `localhost`, mens serveren lytter på
   IPv4-loopback (`127.0.0.1`). Hvis `localhost` slås opp som IPv6 på
   maskinen din, konfigurerer du Java til å foretrekke IPv4 før du starter Maven-klienten:

   ```powershell
   $env:MAVEN_OPTS = "$env:MAVEN_OPTS -Djava.net.preferIPv4Stack=true"
   ```

   Bruk følgende i et POSIX-skall:
   `export MAVEN_OPTS="${MAVEN_OPTS} -Djava.net.preferIPv4Stack=true"` i stedet.

Hvis du trenger mer hjelp, kan du se
[LangChain4j-dokumentasjonen](https://github.com/langchain4j/langchain4j) og
[Microsoft Foundry-dokumentasjonen](https://learn.microsoft.com/azure/ai-foundry/).

## Sjekk hva du har lært

Krever en vellykket lokal test en aktiv modelldistribusjon? Nei. Maven-testene
bruker lokale testdata. Direkte modellkall krever separat legitimasjon og en distribusjon.

## Oppsummering

Kalkulatoren tilbyr aritmetiske verktøy via lokal Streamable HTTP. Frakoblede
tester prøver MCP-tjenesten uavhengig av den valgfrie modellklienten.

## Neste steg

Fortsett med [din første klient](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->