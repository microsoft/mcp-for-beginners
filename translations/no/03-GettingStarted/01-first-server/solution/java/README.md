# Grunnleggende kalkulatortjeneste for MCP

> [!NOTE]
> Denne leksjonen retter seg mot [MCP-spesifikasjonen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
> Den bruker Spring Boot 4.1.2, Spring AI 2.1.0, MCP Java SDK 2.2.0 og Java 25 LTS.
> Den `MODERN` betjener uavhengige POST-forespørsler på `/mcp`.

Denne tjenesten tilbyr grunnleggende kalkulatoroperasjoner via Model Context Protocol (MCP) med Spring Boot og WebFlux-transporten Streamable HTTP. Den er utformet som et enkelt eksempel for nybegynnere som lærer om MCP-implementeringer.

## Dette lærer du

Bygg en lokal HTTP-server, og finn eller kall kalkulatorverktøyene dens.

Du finner mer informasjon i [MCP Server Boot Starter](https://docs.spring.io/spring-ai/reference/api/mcp/mcp-server-boot-starter-docs.html) referansedokumentasjonen.


## Bruk tjenesten

Tjenesten eksponerer følgende verktøy gjennom MCP-protokollen:

- `add(a, b)`: Legg sammen to tall
- `subtract(a, b)`: Trekk det andre tallet fra det første
- `multiply(a, b)`: Multipliser to tall
- `divide(a, b)`: Del det første tallet på det andre (med kontroll for null)
- `power(base, exponent)`: Beregn potensen av et tall
- `squareRoot(number)`: Beregn kvadratroten (med kontroll for negative tall)
- `modulus(a, b)`: Beregn resten ved divisjon
- `absolute(number)`: Beregn absoluttverdien
- `help()`: Vis de tilgjengelige kalkulatoroperasjonene

## Forutsetninger

- Java 25 LTS (JDK), for eksempel [Eclipse Temurin 25.0.5.1+2](https://github.com/adoptium/temurin25-binaries/releases/tag/jdk-25.0.5.1%2B2). Den inkluderte Maven-wrapperen laster ned Maven 3.9.16.
- [Node.js 26.14.0 LTS](https://nodejs.org/) for `npx`, for å teste serveren
  med MCP Inspector.

Kjør kommandoene nedenfor fra denne katalogen.

## Avhengigheter

Prosjektet krever følgende viktige avhengigheter:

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

Transporten velges i `src/main/resources/application.properties`:

```properties
spring.ai.mcp.server.protocol=MODERN
```

Serveren lytter på `127.0.0.1`. Valideringen av SDK-headeren tillater bare loopback-verdier for
Host og Origin. Den krever ikke en sesjon eller en initialiserings-
håndtryksutveksling: hver forespørsel inneholder sin versjon og sine funksjoner.
Dette lokale eksemplet autentiserer ikke kallere; ikke eksponer det offentlig.

## Bygg prosjektet

Bygg prosjektet med Maven-wrapperen:

```bash
./mvnw clean verify
```

På Windows bruker du `.\mvnw.cmd clean verify`. Testene starter en tilfeldig lokal port,
bruker den offisielle SDK-klienten til å finne og kalle alle ni verktøyene, og kontrollerer
resultattyper på wire-nivå, hurtigbufferpolicy, versjonsavvik og avvisning av Origin.

## Kjør serveren

### Bruk Java

```bash
java -jar target/calculator-server-0.0.1-SNAPSHOT.jar
```

Serveren lytter på `127.0.0.1:8080`. La den kjøre mens du tester den,
fordi Inspector kobler til den via HTTP. Kontroller den med
`curl http://127.0.0.1:8080/health`; svaret inneholder `"status":"UP"`.

### Bruk MCP Inspector

MCP Inspector er et nyttig verktøy for samhandling med MCP-tjenester. Slik bruker du det med denne kalkulatortjenesten:

1. **Installer og kjør MCP Inspector** i et nytt terminalvindu:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0
   ```

2. **Åpne nettgrensesnittet** ved å klikke på URL-adressen som vises av appen (vanligvis http://localhost:6274)

3. **Konfigurer tilkoblingen**:
   - Angi transporttypen til «Streamable HTTP»
   - Angi URL-adressen til MCP-endepunktet på serveren som kjører:
     `http://127.0.0.1:8080/mcp`
   - Klikk på «Connect»

4. **Bruk verktøyene**:
   - Klikk på «List Tools» for å se tilgjengelige kalkulatoroperasjoner
   - Velg et verktøy, og klikk på «Run Tool» for å utføre en operasjon

Dette historiske bildet av Inspector 0.10.2 illustrerer et verktøykall. Det viser den
foreldede HTTP+SSE-transporten, ikke de gjeldende tilkoblingsinnstillingene ovenfor.

![Tidligere Inspector-visning med inndata for divisjon og et vellykket resultat på 0,50.](../../../../../../translated_images/no/tool.40e180a7b0d0fe20.webp)

### Bruk MCP Inspector i CLI-modus

Mens serveren kjører, kan du også teste den fra kommandolinjen:

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:8080/mcp --transport http --protocol-era modern --connect-timeout 15000 --format json --method tools/call --tool-name add --tool-arg a=5 b=3
```

Den `add` resultatteksten er `5.00 + 3.00 = 8.00`. Andre felt i
Inspector-utdataene kan variere.

Angi `--protocol-era modern` eksplisitt: ad hoc Inspector-mål
bruker ellers som standard den eldre protokollversjonen. Inspector normaliserer CLI-utdataene sine; det
rå serversvaret inneholder også `resultType: "complete"`, som dekkes av de
automatiserte wire-testene.

## Feilsøking

Hvis klienten ikke kan koble til, må du kontrollere at serveren kjører på port 8080.
Hvis den fastlåste Inspector-pakken ikke finnes i npm-registeret ditt, kan du bruke
[instruksjonene for å bygge fra kildekoden](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
som et alternativ som bare bruker CLI.

## Sjekk hva du har lært

Hvorfor bør Java-serveren fortsette å kjøre når du bruker Inspector? Inspector kobler til
serverens eksisterende HTTP-endepunkt i stedet for å starte serveren.

## Sammendrag

Den lokale serveren eksponerer kalkulatorverktøy via Streamable HTTP.

## Hva nå?

Fortsett med [din første klient](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->