# Grundläggande MCP-kalkylatortjänst

> [!NOTE]
> Den här lektionen utgår från [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
> Använd Java 25 LTS (Temurin 25.0.5.1+2), Maven 3.9.16, Spring Boot 4.1.2,
> Spring AI 2.1.0, MCP Java SDK 2.2.0 och LangChain4j 1.24.1.
> Transporten `MODERN` hanterar fristående POST-förfrågningar på `/mcp`.

Den här tjänsten tillhandahåller grundläggande kalkylatorfunktioner via Model Context Protocol (MCP) med Spring Boot och WebFlux-transporten Streamable HTTP. Den är utformad som ett enkelt exempel för nybörjare som vill lära sig om MCP-implementationer.

Mer information finns i [MCP Server Boot Starter](https://docs.spring.io/spring-ai/reference/api/mcp/mcp-server-boot-starter-docs.html) referensdokumentationen.

## Det här får du lära dig

Skapa en lokal kalkylatorserver, hitta dess verktyg och skilja mellan ett
offline-protokolltest och en modellbaserad klient.

## Förkunskaper

Gå igenom [lektionen om den första servern](../../../01-first-server/README.md) och
installera Java 25. Den medföljande Maven-wrappern hämtar Maven vid behov.
Inspector kräver Node.js 26.14.0; den valfria modellklienten behöver också en
Microsoft Foundry-distribution och autentiseringsuppgifter.

## Översikt

Tjänsten demonstrerar:
- Stöd för transporten Streamable HTTP (`/mcp` slutpunkt)
- Automatisk verktygsregistrering med Spring AI:s `@Tool` annotering
- Grundläggande kalkylatorfunktioner:
  - Addition, subtraktion, multiplikation och division
  - Potensberäkning och kvadratrot
  - Modulo (rest) och absolutvärde
  - Hjälpfunktion för beskrivningar av operationer

## Använd tjänsten

Tjänsten tillhandahåller följande API-slutpunkter via MCP-protokollet:

- `add(a, b)`: Addera två tal
- `subtract(a, b)`: Subtrahera det andra talet från det första
- `multiply(a, b)`: Multiplicera två tal
- `divide(a, b)`: Dividera det första talet med det andra (med kontroll av division med noll)
- `power(base, exponent)`: Beräkna ett tals potens
- `squareRoot(number)`: Beräkna kvadratroten (med kontroll av negativa tal)
- `modulus(a, b)`: Beräkna resten vid division
- `absolute(number)`: Beräkna absolutvärdet
- `help()`: Hämta information om tillgängliga operationer

## Testklient

En enkel testklient ingår i `com.microsoft.mcp.sample.client` paketet. Klassen `SDKClient` demonstrerar de tillgängliga operationerna i kalkylatortjänsten.

## Använd LangChain4j-klienten

Projektet innehåller ett exempel på en LangChain4j-klient i
`com.microsoft.mcp.sample.client.LangChain4jClient` som visar hur man kan
integrera kalkylatortjänsten med en Microsoft Foundry-modell.

### Förkunskaper

1. Skapa en Microsoft Foundry-resurs och distribuera en aktiv modell, till exempel
   `gpt-5.1`.
2. Ange modellens slutpunkt, API-nyckel och distributionsnamn:

   ```bash
   export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
   export AZURE_OPENAI_API_KEY="<api-key>"
   export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
   ```

   Använd följande i PowerShell:

   ```powershell
   $env:AZURE_OPENAI_ENDPOINT = "https://<resource-name>.openai.azure.com"
   $env:AZURE_OPENAI_API_KEY = "<api-key>"
   $env:AZURE_OPENAI_DEPLOYMENT = "gpt-5.1"
   ```

3. Kontrollera
   [schemat för när Microsoft Foundry-modeller tas ur bruk](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
   innan du väljer en distribution.
4. Kontrollera att kalkylatorservern körs på `localhost:8080`.

### Kör LangChain4j-klienten

Det här exemplet demonstrerar:
- Anslutning till MCP-kalkylatorservern via transporten Streamable HTTP (`http://localhost:8080/mcp`)
- Användning av LangChain4j för att skapa en chattbot som använder kalkylatorns operationer
- Integrering med en distribuerad Microsoft Foundry-modell

Klienten skickar följande exempel frågor för att demonstrera funktionaliteten:
1. Beräkna summan av två tal
2. Beräkna kvadratroten av ett tal
3. Hämta hjälpinformation om tillgängliga kalkylatoroperationer

När servern körs öppnar du en andra terminal i den här projektkatalogen och
kör klienten. Klienten finns i testkällorna och behöver därför testens
klassökväg:

```bash
./mvnw test-compile org.codehaus.mojo:exec-maven-plugin:3.6.2:java \
  -Dexec.classpathScope=test \
  -Dexec.mainClass=com.microsoft.mcp.sample.client.LangChain4jClient
```

Använd följande i PowerShell:

```powershell
.\mvnw.cmd test-compile org.codehaus.mojo:exec-maven-plugin:3.6.2:java `
  '-Dexec.classpathScope=test' `
  '-Dexec.mainClass=com.microsoft.mcp.sample.client.LangChain4jClient'
```

Kontrollera konsolutdata för att se hur modellen använder kalkylatorverktygen.
Svar beror på den distribuerade modellen. Klienten loggar förfrågningar och
svar, så dela inte loggar som innehåller känslig information.

### Konfiguration av Microsoft Foundry-modellen

LangChain4j-klienten använder den Azure OpenAI v1-kompatibla slutpunkt som
Microsoft Foundry tillhandahåller:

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

`AZURE_OPENAI_DEPLOYMENT` måste stämma överens med namnet som tilldelades när modellen
distribuerades, vilket kan skilja sig från den underliggande modellens namn.

## Beroenden

Projektet kräver följande viktiga beroenden:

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

Servern byter till transporten Streamable HTTP i `src/main/resources/application.properties`:

```properties
spring.ai.mcp.server.protocol=MODERN
```

## Bygg projektet

Bygg projektet med Maven:
```bash
./mvnw clean verify
```

Kör `.\mvnw.cmd clean verify`i Windows. Testerna startar en slumpmässig loopback-
port och använder MCP Java SDK 2.2.0 och LangChain4j 1.24.1 för att hitta och anropa
alla kalkylatorverktyg.
Inga molnautentiseringsuppgifter behövs. Direkta anrop till Microsoft Foundry är ett
separat steg som kräver autentiseringsuppgifter.

Servern lyssnar på `127.0.0.1` och validerar Host- och Origin-huvuden mot
loopback-tillåtelselistor. Varje förfrågan innehåller sin egen version och sina egna funktioner.

## Kör servern

### Använd Java

```bash
java -jar target/calculator-server-0.0.1-SNAPSHOT.jar
```

### Använd MCP Inspector

MCP Inspector är ett användbart verktyg för att interagera med MCP-tjänster. Så här använder du det med den här kalkylatortjänsten:

1. **Installera och starta MCP Inspector** i ett nytt terminalfönster:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0
   ```

2. **Öppna webbgränssnittet** genom att klicka på webbadressen som appen visar (vanligtvis http://localhost:6274)

3. **Konfigurera anslutningen**:
   - Ange transporttypen "Streamable HTTP"
   - Ange webbadressen till din körande servers MCP-slutpunkt: `http://127.0.0.1:8080/mcp`
   - Klicka på "Connect"

4. **Använd verktygen**:
   - Klicka på "List Tools" för att se tillgängliga kalkylatoroperationer
   - Välj ett verktyg och klicka på "Run Tool" för att utföra en operation

Följande historiska skärmbild från Inspector v0.10.2 visar endast ett `divide`
resultat. Dess SSE-transport och `/sse` URL motsvarar inte den aktuella konfigurationen ovan.

![Äldre Inspector som visar divisionen 1 med 2 med ett lyckat resultat på 0,50.](../../../../../../translated_images/sv/tool.c75a0b2380efcf1a.webp)

För en deterministisk CLI-kontroll med det aktuella protokollet anger du protokollversionen uttryckligen:

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:8080/mcp --transport http --protocol-era modern --connect-timeout 15000 --method tools/call --tool-name add --tool-arg a=5 b=3
```

Verktyget returnerar `5.00 + 3.00 = 8.00`. Tillfälliga Inspector-mål använder annars
som standard den äldre protokollversionen.

### Använd Docker

Projektet innehåller en Dockerfile för containerbaserad distribution:

1. **Bygg Docker-avbildningen**:
   ```bash
   docker build -t calculator-mcp-service .
   ```

2. **Kör Docker-containern**:
   ```bash
   docker run --rm -p 127.0.0.1:8080:8080 -e SERVER_ADDRESS=0.0.0.0 calculator-mcp-service
   ```

Detta gör följande:
- Bygger en Docker-avbildning i flera steg med Maven 3.9.16 och Eclipse Temurin 25
- Skapar en optimerad containeravbildning
- Exponerar tjänsten på port 8080
- Startar MCP-kalkylatortjänsten i containern

Du kommer åt tjänsten på `http://localhost:8080` när containern körs.
`SERVER_ADDRESS` möjliggör portvidarebefordran till containern; den publicerade värdporten
är fortfarande begränsad till loopback. Granska tillåtelselistorna och auktoriseringen före eventuell
distribution utanför den lokala miljön. Containerkörning är separat från Maven-testerna.

## Felsökning

### Vanliga problem med modellanslutningen

1. **Autentiseringsfel**: Kontrollera att `AZURE_OPENAI_API_KEY` tillhör
   resursen som identifieras av `AZURE_OPENAI_ENDPOINT`.
2. **Distributionen hittades inte**: Kontrollera att `AZURE_OPENAI_DEPLOYMENT` stämmer exakt överens med
   distributionsnamnet i Microsoft Foundry.
3. **Begränsning av anropsfrekvens**: Kontrollera distributionskvoten och försök igen efter det intervall
   som tjänsten anger.
4. **Anslutning till kalkylatorn avvisades**: Kontrollera att servern körs på port
   8080. LangChain4j-klienten använder `localhost`, medan servern lyssnar på
   IPv4-loopback (`127.0.0.1`). Om `localhost` slås upp till IPv6 på din
   dator konfigurerar du Java så att IPv4 prioriteras innan du startar Maven-klienten:

   ```powershell
   $env:MAVEN_OPTS = "$env:MAVEN_OPTS -Djava.net.preferIPv4Stack=true"
   ```

   Använd följande i ett POSIX-skal:
   `export MAVEN_OPTS="${MAVEN_OPTS} -Djava.net.preferIPv4Stack=true"` i stället.

Mer hjälp finns i
[LangChain4j-dokumentationen](https://github.com/langchain4j/langchain4j) och
[Microsoft Foundry-dokumentationen](https://learn.microsoft.com/azure/ai-foundry/).

## Kontrollera dina kunskaper

Kräver ett godkänt lokalt test en aktiv modelldistribution? Nej. Maven-testerna
använder lokala testfixturer; direkta modellanrop kräver separata autentiseringsuppgifter och en distribution.

## Sammanfattning

Kalkylatorn tillhandahåller aritmetikverktyg via lokal Streamable HTTP. Offline-
tester körs mot MCP-tjänsten separat från den valfria modellklienten.

## Nästa steg

Fortsätt med [din första klient](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->