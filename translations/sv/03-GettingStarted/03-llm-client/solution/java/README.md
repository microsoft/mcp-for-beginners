# LLM-kalkylatorklient

> [!NOTE]
> Den här lektionen riktar sig mot [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
> Den använder LangChain4j 1.24.1 och Spring Boot 4.1.2. Klienten väljer uttryckligen
> `2026-07-28`, så den faller aldrig tyst tillbaka på en äldre handskakning.
> Starta servern från kapitel 1 med Spring AI 2.1.0:s `MODERN` transport.

En Java-applikation som visar hur du använder LangChain4j för att ansluta till en MCP (Model Context Protocol) kalkylatortjänst via det MiniMax OpenAI-kompatibla API:et.
En LLM är en stor språkmodell. En verktygsdefinition talar om för modellen vilka
åtgärder som är tillgängliga och vilka argument de tar emot.

## Vad du får lära dig

Anslut en modell till en kalkylatorserver och granska dess svar.

## Förkunskaper

- Java 25 LTS (Temurin 25.0.5.1+2)
- Maven 3.9.16 (eller använd den medföljande Maven-wrappern)
- En MiniMax API-nyckel
- Den [kalkylatorservern](../../../01-first-server/solution/java/README.md)
  igång på `http://127.0.0.1:8080/mcp`

Kör kommandon från den här katalogen. Anrop till leverantören kan medföra kostnader.
Exempelfrågorna och verktygsdefinitionerna skickas till MiniMax; använd
icke-känsliga exempel om du ändrar dem.

Granska namnet och argumenten som visas för varje verktygsanrop som föreslås av modellen.
Ange `y` för att godkänna det; alla andra svar, eller körning utan en interaktiv
konsol, nekar anropet. Godkännande innebär inte att ett verktyg är säkert.

## Skaffa en API-nyckel

Den här applikationen använder MiniMax OpenAI-kompatibla API. Följ stegen nedan för att skaffa din nyckel och slutpunkt:

### 1. Välj en slutpunkt
1. Använd `https://api.minimax.io/v1` för den globala slutpunkten
2. Använd `https://api.minimaxi.com/v1` för slutpunkten i Kina

### 2. Skapa en API-nyckel
1. Skapa en MiniMax API-nyckel från ditt MiniMax-konto
2. Förvara nyckeln på en säker plats

### 3. Ställ in miljövariablerna

#### På Windows (Kommandotolken):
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

## Konfigurering och installation

1. **Klona projektet eller gå till projektkatalogen**

2. **Installera beroenden**:
   ```cmd
   mvnw clean install
   ```
   På macOS/Linux:
   ```bash
   ./mvnw clean install
   ```
   Eller om du har Maven installerat globalt:
   ```cmd
   mvn clean install
   ```

3. **Ställ in miljövariablerna** (se avsnittet ”Skaffa en API-nyckel” ovan)

4. **Starta MCP-kalkylatortjänsten**:
   Starta den länkade kalkylatorservern innan klienten. Dess Streamable HTTP
   slutpunkt är `http://127.0.0.1:8080/mcp`.

## Kör applikationen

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

## Vad applikationen gör

Applikationen demonstrerar tre huvudsakliga interaktioner med kalkylatortjänsten:

1. **Addition**: Beräknar summan av 24,5 och 17,3
2. **Kvadratrot**: Beräknar kvadratroten ur 144
3. **Hjälp**: Visar tillgängliga kalkylatorfunktioner

## Förväntat resultat

När det körs korrekt bör du se ungefär följande utdata:
Modellens formulering och verktygsval kan variera.

```text
The sum of 24.5 and 17.3 is 41.8.
The square root of 144 is 12.
The calculator service provides the following functions: add, subtract, multiply, divide, sqrt, power...
```

## Felsökning

### Vanliga problem

1. **"OPENAI_API_KEY miljövariabeln är inte inställd"**
   - Ange `OPENAI_API_KEY` i samma terminal där du kör applikationen.
   - Om du öppnar en ny terminal måste du ange den igen innan du kör applikationen.

2. **Anslutningen nekades till `127.0.0.1:8080`**
   - Kontrollera att MCP-kalkylatortjänsten körs på port 8080
   - Kontrollera om en annan tjänst använder port 8080

3. **"Autentiseringen misslyckades"**
   - Kontrollera att din API-nyckel är giltig
   - Kontrollera att `OPENAI_BASE_URL` motsvarar den slutpunkt du avsåg att använda

4. **Maven-byggfel**
   - Kontrollera att du använder Java 25 LTS: `java -version`
   - Försök rensa bygget: `mvnw clean`

### Felsökning

Lägg till följande JVM-argument när du kör för att aktivera felsökningsloggning:
```cmd
java -Dlogging.level.dev.langchain4j=DEBUG -jar target\calculator-llm-client-0.0.1-SNAPSHOT.jar
```

Loggar kan innehålla data från förfrågningar; använd icke-känsliga exempel och granska dem
innan du delar dem.

## Konfiguration

Applikationen är konfigurerad för att:

- Använda `MiniMax-M3.1-Flash` som standard; ange `MINIMAX_MODEL_ID=MiniMax-M3` för den
  andra aktuella modellen
- Bevara uttryckligen konfigurerade äldre eller anpassade `MINIMAX_MODEL_ID` värden;
  tillgängligheten beror på din slutpunkt
- Ansluta till `OPENAI_BASE_URL` när det är inställt; annars använda `https://api.minimaxi.com/v1` när `MINIMAX_REGION=cn_zh`, eller `https://api.minimax.io/v1` som standard
- Ansluta till MCP-tjänsten på `http://127.0.0.1:8080/mcp` (Streamable HTTP)
- Använda en timeout på 60 sekunder för förfrågningar

## Beroenden

Viktiga beroenden som används i det här projektet:
- **LangChain4j**: För AI-integration och verktygshantering
- **LangChain4j MCP**: För stöd för Model Context Protocol
- **LangChain4j OpenAI official**: För MiniMax OpenAI-kompatibel API-integration
- **Spring Boot**: För applikationsramverk och beroendeinjektion

## Testa utan molnuppgifter

Kör `mvn clean verify` för att köra modellförfrågningstesterna mot lokala mockar,
samt ett MCP-fixturtest för det aktuella protokollet som testar produktionsklientens
fabrik. Inga MiniMax- eller Azure-anrop görs. Aktiva modellförfrågningar kräver dina
egna autentiseringsuppgifter och verifieras inte av offline-testsviten.

## Licens

Se repositoryts [licens](../../../../../../LICENSE) för mer information.

## Kontrollera dina kunskaper

Bevisar offline-testet att dina autentiseringsuppgifter hos leverantören fungerar? Nej. Aktiva anrop
kräver dina egna autentiseringsuppgifter och en tillgänglig distribution.

## Sammanfattning

Klienten ansluter en modell till kalkylatorverktyg som exponeras av MCP-servern.

## Nästa steg

Fortsätt med [med en server i VS Code.](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->