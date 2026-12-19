# Rekenmachine-LLM-client

> [!NOTE]
> Deze les richt zich op [MCP-specificatie 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
> Er wordt gebruikgemaakt van LangChain4j 1.24.1 en Spring Boot 4.1.2. De client selecteert expliciet
> `2026-07-28`, zodat deze nooit ongemerkt terugvalt op een verouderde handshake.
> Start de server uit hoofdstuk 1 met Spring AI 2.1.0's `MODERN` transport.

Een Java-applicatie die laat zien hoe je LangChain4j gebruikt om via de MiniMax OpenAI-compatibele API verbinding te maken met een MCP (Model Context Protocol) rekenmachineservice.
Een LLM is een groot taalmodel. Een tooldefinitie vertelt het model welke
bewerkingen beschikbaar zijn en welke argumenten ze accepteren.

## Wat je leert

Verbind een model met een rekenmachine-server en bekijk de antwoorden ervan.

## Vereisten

- Java 25 LTS (Temurin 25.0.5.1+2)
- Maven 3.9.16 (of gebruik de meegeleverde Maven-wrapper)
- Een MiniMax API-sleutel
- De [rekenmachineserver](../../../01-first-server/solution/java/README.md)
  draait op `http://127.0.0.1:8080/mcp`

Voer opdrachten uit vanuit deze map. Verzoeken aan providers kunnen kosten met zich meebrengen.
De voorbeeldprompts en tooldefinities worden naar MiniMax verzonden; gebruik
niet-gevoelige voorbeelden als je ze wijzigt.

Controleer voor elke door het model voorgestelde toolaanroep de weergegeven naam en argumenten.
Voer `y` in om deze goed te keuren; elk ander antwoord of uitvoeren zonder een interactieve
console wijst de aanroep af. Goedkeuring betekent niet dat een tool veilig is.

## Een API-sleutel ophalen

Deze applicatie gebruikt de MiniMax OpenAI-compatibele API. Volg deze stappen om je sleutel en endpoint te verkrijgen:

### 1. Kies een endpoint
1. Gebruik `https://api.minimax.io/v1` voor het globale endpoint
2. Gebruik `https://api.minimaxi.com/v1` voor het China-endpoint

### 2. Maak een API-sleutel aan
1. Maak een MiniMax API-sleutel aan vanuit je MiniMax-account
2. Bewaar de sleutel op een veilige plaats

### 3. Stel de omgevingsvariabelen in

#### Op Windows (Command Prompt):
```cmd
set OPENAI_API_KEY=your_minimax_api_key_here
set OPENAI_BASE_URL=https://api.minimax.io/v1
set MINIMAX_MODEL_ID=MiniMax-M3.1-Flash
```

#### Op Windows (PowerShell):
```powershell
$env:OPENAI_API_KEY="your_minimax_api_key_here"
$env:OPENAI_BASE_URL="https://api.minimax.io/v1"
$env:MINIMAX_MODEL_ID="MiniMax-M3.1-Flash"
```

#### Op macOS/Linux:
```bash
export OPENAI_API_KEY=your_minimax_api_key_here
export OPENAI_BASE_URL=https://api.minimax.io/v1
export MINIMAX_MODEL_ID=MiniMax-M3.1-Flash
```

## Installatie en configuratie

1. **Kloon de projectmap of navigeer ernaartoe**

2. **Installeer de afhankelijkheden**:
   ```cmd
   mvnw clean install
   ```
   Op macOS/Linux:
   ```bash
   ./mvnw clean install
   ```
   Of als Maven wereldwijd is geïnstalleerd:
   ```cmd
   mvn clean install
   ```

3. **Stel de omgevingsvariabelen in** (zie hierboven het gedeelte "De API-sleutel verkrijgen")

4. **Start de MCP Calculator Service**:
   Start de gekoppelde calculatorserver voordat u de client start. Het Streamable HTTP
   eindpunt is `http://127.0.0.1:8080/mcp`.

## De applicatie uitvoeren

Op Windows:

```cmd
mvnw clean package
java -jar target\calculator-llm-client-0.0.1-SNAPSHOT.jar
```

Op macOS/Linux:

```bash
./mvnw clean package
java -jar target/calculator-llm-client-0.0.1-SNAPSHOT.jar
```

## Wat de applicatie doet

De applicatie demonstreert drie hoofdinteracties met de calculatorservice:

1. **Optellen**: Bereken de som van 24,5 en 17,3
2. **Vierkantswortel**: Bereken de vierkantswortel van 144
3. **Help**: Toont beschikbare calculatorfuncties

## Verwachte uitvoer

Bij een succesvolle uitvoering zou je uitvoer moeten zien die lijkt op:
De formulering van het model en de keuze van tools kunnen variëren.

```text
The sum of 24.5 and 17.3 is 41.8.
The square root of 144 is 12.
The calculator service provides the following functions: add, subtract, multiply, divide, sqrt, power...
```

## Problemen oplossen

### Veelvoorkomende problemen

1. **"OPENAI_API_KEY omgevingsvariabele is niet ingesteld"**
   - Stel `OPENAI_API_KEY` in dezelfde terminal in waarin u de applicatie uitvoert.
   - Als u een nieuwe terminal opent, stelt u deze opnieuw in voordat u de applicatie uitvoert.

2. **Verbinding geweigerd met `127.0.0.1:8080`**
   - Controleer of de MCP-calculatorservice actief is op poort 8080
   - Controleer of een andere service poort 8080 gebruikt

3. **"Authenticatie mislukt"**
   - Controleer of uw API-sleutel geldig is
   - Controleer of `OPENAI_BASE_URL` overeenkomt met het endpoint dat u wilt gebruiken

4. **Maven-buildfouten**
   - Zorg ervoor dat u Java 25 LTS gebruikt: `java -version`
   - Probeer de build op te schonen: `mvnw clean`

### Debuggen

Om debug logging in te schakelen, voeg de volgende JVM-parameter toe bij het uitvoeren:
```cmd
java -Dlogging.level.dev.langchain4j=DEBUG -jar target\calculator-llm-client-0.0.1-SNAPSHOT.jar
```

Logboeken kunnen verzoekgegevens bevatten; gebruik niet-gevoelige voorbeelden en controleer ze
voordat u ze deelt.

## Configuratie

De applicatie is geconfigureerd om:

- Gebruik `MiniMax-M3.1-Flash` standaard; stel `MINIMAX_MODEL_ID=MiniMax-M3` voor het
  andere huidige model
- Behoud expliciet geconfigureerde verouderde of aangepaste `MINIMAX_MODEL_ID` waarden;
  beschikbaarheid hangt af van je endpoint
- Maak verbinding met `OPENAI_BASE_URL` wanneer deze is ingesteld; gebruik anders `https://api.minimaxi.com/v1` wanneer `MINIMAX_REGION=cn_zh`, of `https://api.minimax.io/v1` standaard
- Maak verbinding met de MCP-service op `http://127.0.0.1:8080/mcp` (Streamable HTTP)
- Gebruik een time-out van 60 seconden voor verzoeken

## Afhankelijkheden

Belangrijke afhankelijkheden gebruikt in dit project:
- **LangChain4j**: Voor AI-integratie en toolbeheer
- **LangChain4j MCP**: Voor Model Context Protocol-ondersteuning
- **LangChain4j OpenAI officieel**: Voor MiniMax OpenAI-compatibele API-integratie
- **Spring Boot**: Voor applicatiekader en dependency injection

## Testen zonder cloudreferenties

Voer `mvn clean verify` uit om de tests voor modelaanvragen met lokale mocks uit te voeren,
plus een MCP-fixturetest voor het huidige protocol die de factory van de productieclient
test. Er worden geen verzoeken naar MiniMax of Azure gedaan. Live modelaanroepen vereisen je
eigen inloggegevens en worden niet aangetoond door de offlinesuite.

## Licentie

Bekijk de repository [licentie](../../../../../../LICENSE) voor details.

## Controleer je begrip

Bewijst de offline test dat uw providergegevens werken? Nee. Live aanroepen
vereisen uw eigen providergegevens en een beschikbare deployment.

## Samenvatting

De client koppelt een model aan rekentools die door de MCP-server beschikbaar worden gesteld.

## Wat nu?

Ga verder met [het gebruik van een server in VS Code](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->