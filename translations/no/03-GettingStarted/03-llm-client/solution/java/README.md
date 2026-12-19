# Kalkulator-LLM-klient

> [!NOTE]
> Denne leksjonen tar sikte på [MCP-spesifikasjonen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
> Den bruker LangChain4j 1.24.1 og Spring Boot 4.1.2. Klienten velger eksplisitt
> `2026-07-28`, så den faller aldri stille tilbake til en eldre håndtrykksprotokoll.
> Start kapittel 1-serveren med `MODERN` -transporten i Spring AI 2.1.0.

En Java-applikasjon som viser hvordan du bruker LangChain4j til å koble til en MCP (Model Context Protocol) kalkulatortjeneste via det OpenAI-kompatible MiniMax-API-et.
En LLM er en stor språkmodell. En verktøydefinisjon forteller modellen hvilke
operasjoner som er tilgjengelige, og hvilke argumenter de godtar.

## Dette lærer du

Koble en modell til en kalkulatorserver, og undersøk svarene.

## Forutsetninger

- Java 25 LTS (Temurin 25.0.5.1+2)
- Maven 3.9.16 (eller bruk den inkluderte Maven-wrapperen)
- En MiniMax API-nøkkel
- Den [kalkulators serveren](../../../01-first-server/solution/java/README.md)
  kjører på `http://127.0.0.1:8080/mcp`

Kjør kommandoer fra denne katalogen. Forespørsler til leverandøren kan medføre kostnader.
Eksempelledetekstene og verktøydefinisjonene sendes til MiniMax; bruk
ikke-sensitive eksempler hvis du endrer dem.

For hvert verktøykall modellen foreslår, må du kontrollere det viste navnet og argumentene.
Skriv inn `y` for å godkjenne det. Alle andre svar, eller kjøring uten en interaktiv
konsoll, avviser kallet. Godkjenning betyr ikke at et verktøy er trygt.

## Skaff en API-nøkkel

Denne applikasjonen bruker det OpenAI-kompatible MiniMax-API-et. Følg disse trinnene for å skaffe nøkkelen og endepunktet:

### 1. Velg et endepunkt
1. Bruk `https://api.minimax.io/v1` for det globale endepunktet
2. Bruk `https://api.minimaxi.com/v1` for endepunktet i Kina

### 2. Opprett en API-nøkkel
1. Opprett en MiniMax API-nøkkel fra MiniMax-kontoen din
2. Oppbevar nøkkelen på et sikkert sted

### 3. Angi miljøvariablene

#### På Windows (Ledetekst):
```cmd
set OPENAI_API_KEY=your_minimax_api_key_here
set OPENAI_BASE_URL=https://api.minimax.io/v1
set MINIMAX_MODEL_ID=MiniMax-M3.1-Flash
```

#### På Windows (PowerShell):
```powershell
$env:OPENAI_API_KEY="your_minimax_api_key_here"
$env:OPENAI_BASE_URL="https://api.minimax.io/v1"
$env:MINIMAX_MODEL_ID="MiniMax-M3.1-Flash"
```

#### På macOS/Linux:
```bash
export OPENAI_API_KEY=your_minimax_api_key_here
export OPENAI_BASE_URL=https://api.minimax.io/v1
export MINIMAX_MODEL_ID=MiniMax-M3.1-Flash
```

## Oppsett og installasjon

1. **Klon prosjektkatalogen eller naviger til den**

2. **Installer avhengigheter**:
   ```cmd
   mvnw clean install
   ```
   På macOS/Linux:
   ```bash
   ./mvnw clean install
   ```
   Eller hvis du har Maven installert globalt:
   ```cmd
   mvn clean install
   ```

3. **Konfigurer miljøvariablene** (se «Skaff en API-nøkkel» ovenfor)

4. **Start MCP-kalkulatortjenesten**:
   Start den tilknyttede kalkulators serveren før klienten. Dens Streamable HTTP
   endepunkt er `http://127.0.0.1:8080/mcp`.

## Kjør applikasjonen

På Windows:

```cmd
mvnw clean package
java -jar target\calculator-llm-client-0.0.1-SNAPSHOT.jar
```

På macOS/Linux:

```bash
./mvnw clean package
java -jar target/calculator-llm-client-0.0.1-SNAPSHOT.jar
```

## Dette gjør applikasjonen

Applikasjonen demonstrerer tre hovedinteraksjoner med kalkulatortjenesten:

1. **Addisjon**: Beregner summen av 24.5 og 17.3
2. **Kvadratrot**: Beregner kvadratroten av 144
3. **Hjelp**: Viser tilgjengelige kalkulatorfunksjoner

## Forventet resultat

Når kjøringen er vellykket, bør du se et resultat som ligner på dette:
Formuleringene modellen bruker, og verktøyene den velger, kan variere.

```text
The sum of 24.5 and 17.3 is 41.8.
The square root of 144 is 12.
The calculator service provides the following functions: add, subtract, multiply, divide, sqrt, power...
```

## Feilsøking

### Vanlige problemer

1. **"OPENAI_API_KEY miljøvariabelen er ikke angitt"**
   - Angi `OPENAI_API_KEY` i den samme terminalen som du kjører applikasjonen fra.
   - Hvis du åpner en ny terminal, må du angi den på nytt før du kjører applikasjonen.

2. **Tilkoblingen til `127.0.0.1:8080`**
   - Kontroller at MCP-kalkulatortjenesten kjører på port 8080
   - Kontroller om en annen tjeneste bruker port 8080

3. **"Autentisering mislyktes"**
   - Kontroller at API-nøkkelen er gyldig
   - Kontroller at `OPENAI_BASE_URL` samsvarer med endepunktet du hadde tenkt å bruke

4. **Maven-byggfeil**
   - Kontroller at du bruker Java 25 LTS: `java -version`
   - Prøv å rydde opp i bygget: `mvnw clean`

### Feilsøking

Hvis du vil aktivere feilsøkingslogging, legger du til følgende JVM-argument når du kjører:
```cmd
java -Dlogging.level.dev.langchain4j=DEBUG -jar target\calculator-llm-client-0.0.1-SNAPSHOT.jar
```

Logger kan inneholde forespørselsdata; bruk ikke-sensitive eksempler, og gå gjennom dem
før du deler dem.

## Konfigurasjon

Applikasjonen er konfigurert til å:

- Bruke `MiniMax-M3.1-Flash` som standard; angi `MINIMAX_MODEL_ID=MiniMax-M3` for den
  andre gjeldende modellen
- Beholde eksplisitt konfigurerte eldre eller egendefinerte `MINIMAX_MODEL_ID` verdier;
  tilgjengeligheten avhenger av endepunktet ditt
- Koble til `OPENAI_BASE_URL` når den er angitt; ellers bruke `https://api.minimaxi.com/v1` når `MINIMAX_REGION=cn_zh`, eller `https://api.minimax.io/v1` som standard
- Koble til MCP-tjenesten på `http://127.0.0.1:8080/mcp` (Streamable HTTP)
- Bruke en tidsavbruddsgrense på 60 sekunder for forespørsler

## Avhengigheter

Viktige avhengigheter som brukes i dette prosjektet:
- **LangChain4j**: For AI-integrasjon og verktøyadministrasjon
- **LangChain4j MCP**: For støtte for Model Context Protocol
- **LangChain4j OpenAI official**: For integrasjon med det OpenAI-kompatible MiniMax-API-et
- **Spring Boot**: For applikasjonsrammeverk og avhengighetsinjeksjon

## Test uten skylegitimasjon

Kjør `mvn clean verify` for å kjøre testene av modellforespørsler mot lokale mocks,
samt en test av en MCP-fixture med gjeldende protokoll, som prøver produksjonsklientens
fabrikk. Ingen forespørsler sendes til MiniMax eller Azure. Kall mot aktive modeller krever dine
egne legitimasjonsopplysninger, og er ikke verifisert av den frakoblede testserien.

## Lisens

Se prosjektets [lisens](../../../../../../LICENSE) for mer informasjon.

## Test forståelsen din

Beviser den frakoblede testen at legitimasjonsopplysningene dine hos leverandøren fungerer? Nei. Aktive kall
krever dine egne legitimasjonsopplysninger og en tilgjengelig distribusjon.

## Sammendrag

Klienten kobler en modell til kalkulatorverktøy som MCP-serveren tilbyr.

## Neste steg

Fortsett med [ved å bruke en server i VS Code](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->