# LLM-klient til lommeregner

> [!NOTE]
> Denne lektion er rettet mod [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
> Den bruger LangChain4j 1.24.1 og Spring Boot 4.1.2. Klienten vælger eksplicit
> `2026-07-28`, så den aldrig lydløst falder tilbage til et ældre handshake.
> Start serveren fra kapitel 1 med Spring AI 2.1.0's `MODERN` transport.

En Java-applikation, der demonstrerer, hvordan man bruger LangChain4j til at oprette forbindelse til en MCP (Model Context Protocol) lommeregner-tjeneste via MiniMax OpenAI-kompatible API.
En LLM er en stor sprogmodel. En værktøjsdefinition fortæller modellen, hvilke
handlinger der er tilgængelige, og hvilke argumenter de accepterer.

## Det lærer du

Forbind en model til en lommeregner-server, og undersøg dens svar.

## Forudsætninger

- Java 25 LTS (Temurin 25.0.5.1+2)
- Maven 3.9.16 (eller brug den inkluderede Maven-wrapper)
- En MiniMax API-nøgle
- Den [server til lommeregneren](../../../01-first-server/solution/java/README.md)
  kører på `http://127.0.0.1:8080/mcp`

Kør kommandoer fra denne mappe. Anmodninger til udbyderen kan medføre omkostninger.
Eksempelprompterne og værktøjsdefinitionerne sendes til MiniMax; brug
ufølsomme eksempler, hvis du ændrer dem.

Kontrollér navnet og argumenterne, der vises, for hvert værktøjskald, modellen foreslår.
Indtast `y` for at godkende det; ethvert andet svar eller kørsel uden en interaktiv
konsol afviser kaldet. Godkendelse betyder ikke, at et værktøj er sikkert.

## Hent en API-nøgle

Denne applikation bruger MiniMax OpenAI-kompatible API. Følg disse trin for at hente din nøgle og dit endpoint:

### 1. Vælg et endpoint
1. Brug `https://api.minimax.io/v1` til det globale endpoint
2. Brug `https://api.minimaxi.com/v1` til endpointet i Kina

### 2. Opret en API-nøgle
1. Opret en MiniMax API-nøgle fra din MiniMax-konto
2. Opbevar nøglen et sikkert sted

### 3. Angiv miljøvariablerne

#### På Windows (Kommandoprompt):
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

## Opsætning og installation

1. **Klon projektet, eller gå til projektmappen**

2. **Installer afhængigheder**:
   ```cmd
   mvnw clean install
   ```
   På macOS/Linux:
   ```bash
   ./mvnw clean install
   ```
   Eller hvis Maven er installeret globalt:
   ```cmd
   mvn clean install
   ```

3. **Konfigurer miljøvariablerne** (se afsnittet "Hent API-nøglen" ovenfor)

4. **Start MCP-lommeregner-tjenesten**:
   Start den tilknyttede lommeregner-server, før du starter klienten. Dens Streamable HTTP
   endpoint er `http://127.0.0.1:8080/mcp`.

## Kør applikationen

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

## Hvad applikationen gør

Applikationen demonstrerer tre hovedinteraktioner med lommeregner-tjenesten:

1. **Addition**: Beregner summen af 24,5 og 17,3
2. **Kvadratrod**: Beregner kvadratroden af 144
3. **Hjælp**: Viser tilgængelige lommeregnerfunktioner

## Forventet output

Når programmet kører korrekt, bør du se output, der ligner:
Modellens formulering og valg af værktøjer kan variere.

```text
The sum of 24.5 and 17.3 is 41.8.
The square root of 144 is 12.
The calculator service provides the following functions: add, subtract, multiply, divide, sqrt, power...
```

## Fejlfinding

### Almindelige problemer

1. **"OPENAI_API_KEY miljøvariablen er ikke angivet"**
   - Angiv `OPENAI_API_KEY` i den samme terminal, hvor du kører applikationen.
   - Hvis du åbner en ny terminal, skal du angive den igen, før du kører applikationen.

2. **Forbindelse afvist til `127.0.0.1:8080`**
   - Sørg for, at MCP-lommeregner-tjenesten kører på port 8080
   - Kontrollér, om en anden tjeneste bruger port 8080

3. **"Godkendelse mislykkedes"**
   - Kontrollér, at din API-nøgle er gyldig
   - Kontrollér, at `OPENAI_BASE_URL` stemmer overens med det endpoint, du havde til hensigt at bruge

4. **Maven-buildfejl**
   - Sørg for, at du bruger Java 25 LTS: `java -version`
   - Prøv at rense buildet: `mvnw clean`

### Fejlsøgning

Hvis du vil aktivere debug-logning, skal du tilføje følgende JVM-argument, når du kører:
```cmd
java -Dlogging.level.dev.langchain4j=DEBUG -jar target\calculator-llm-client-0.0.1-SNAPSHOT.jar
```

Logfiler kan indeholde anmodningsdata; brug ufølsomme eksempler, og gennemgå dem
før deling.

## Konfiguration

Applikationen er konfigureret til at:

- Bruge `MiniMax-M3.1-Flash` som standard; angiv `MINIMAX_MODEL_ID=MiniMax-M3` for den
  anden aktuelle model
- Bevare eksplicit konfigurerede ældre eller brugerdefinerede `MINIMAX_MODEL_ID` værdier;
  tilgængeligheden afhænger af dit endpoint
- Oprette forbindelse til `OPENAI_BASE_URL` når det er angivet; ellers bruge `https://api.minimaxi.com/v1` når `MINIMAX_REGION=cn_zh`, eller `https://api.minimax.io/v1` som standard
- Oprette forbindelse til MCP-tjenesten på `http://127.0.0.1:8080/mcp` (Streamable HTTP)
- Bruge en timeout på 60 sekunder for anmodninger

## Afhængigheder

Vigtige afhængigheder, der bruges i dette projekt:
- **LangChain4j**: Til AI-integration og håndtering af værktøjer
- **LangChain4j MCP**: Til understøttelse af Model Context Protocol
- **LangChain4j OpenAI official**: Til integration med MiniMax OpenAI-kompatible API
- **Spring Boot**: Til applikationsframework og afhængighedsinjektion

## Test uden cloud-legitimationsoplysninger

Kør `mvn clean verify` for at udføre modelanmodningstestene mod lokale mocks,
samt en MCP-fixturetest for den aktuelle protokol, der afprøver produktionsklientens
factory. Der sendes ingen MiniMax- eller Azure-anmodninger. Live-modelkald kræver dine
egne legitimationsoplysninger og er ikke dokumenteret af offline-testpakken.

## Licens

Se repositoryets [licens](../../../../../../LICENSE) for detaljer.

## Kontrollér din forståelse

Beviser offline-testen, at dine legitimationsoplysninger til udbyderen virker? Nej. Live-kald
kræver dine egne legitimationsoplysninger og en tilgængelig deployment.

## Opsummering

Klienten forbinder en model med lommeregner-værktøjer, der stilles til rådighed af MCP-serveren.

## Næste skridt

Fortsæt med [at bruge en server i VS Code](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->