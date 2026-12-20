# Grundläggande MCP-kalkylatortjänst

> [!NOTE]
> Den här lektionen riktar sig till [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
> Den använder Spring Boot 4.1.2, Spring AI 2.1.0, MCP Java SDK 2.2.0 och Java 25 LTS.
> Transporten `MODERN` betjänar oberoende POST-förfrågningar på `/mcp`.

Den här tjänsten tillhandahåller grundläggande kalkylatorfunktioner via Model Context Protocol (MCP) med Spring Boot och WebFlux-transporten Streamable HTTP. Den är utformad som ett enkelt exempel för nybörjare som lär sig om MCP-implementationer.

## Det här får du lära dig

Bygg en lokal HTTP-server och upptäck eller anropa dess kalkylatorverktyg.

Mer information finns i [MCP Server Boot Starter](https://docs.spring.io/spring-ai/reference/api/mcp/mcp-server-boot-starter-docs.html) referensdokumentationen.


## Använd tjänsten

Tjänsten exponerar följande verktyg via MCP-protokollet:

- `add(a, b)`: Addera två tal
- `subtract(a, b)`: Subtrahera det andra talet från det första
- `multiply(a, b)`: Multiplicera två tal
- `divide(a, b)`: Dividera det första talet med det andra (med kontroll av division med noll)
- `power(base, exponent)`: Beräkna ett tals potens
- `squareRoot(number)`: Beräkna kvadratroten (med kontroll av negativa tal)
- `modulus(a, b)`: Beräkna resten vid division
- `absolute(number)`: Beräkna absolutbeloppet
- `help()`: Lista tillgängliga kalkylatoroperationer

## Förutsättningar

- Java 25 LTS (JDK), till exempel [Eclipse Temurin 25.0.5.1+2](https://github.com/adoptium/temurin25-binaries/releases/tag/jdk-25.0.5.1%2B2). Den inkluderade Maven-wrappern hämtar Maven 3.9.16.
- [Node.js 26.14.0 LTS](https://nodejs.org/) för `npx`, för att testa servern
  med MCP Inspector.

Kör kommandona nedan från den här katalogen.

## Beroenden

Projektet kräver följande viktiga beroenden:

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

Transporten väljs i `src/main/resources/application.properties`:

```properties
spring.ai.mcp.server.protocol=MODERN
```

Servern lyssnar på `127.0.0.1`. Dess SDK-headervalidator tillåter endast loopbackvärden för
Host och Origin. Den kräver ingen session eller initierings
handskakning: varje förfrågan innehåller sin version och sina funktioner.
Det här lokala exemplet autentiserar inte anropare; exponera det inte offentligt.

## Bygg projektet

Bygg projektet med Maven-wrappern:

```bash
./mvnw clean verify
```

I Windows använder du `.\mvnw.cmd clean verify`. Testerna startar en slumpmässig lokal port,
använder den officiella SDK-klienten för att upptäcka och anropa alla nio verktyg samt kontrollerar
resultattyper på protokollnivå, cachepolicy, versionsfel och avvisning av Origin.

## Kör servern

### Använd Java

```bash
java -jar target/calculator-server-0.0.1-SNAPSHOT.jar
```

Servern lyssnar på `127.0.0.1:8080`. Låt den vara igång medan du testar,
eftersom Inspector ansluter till den via HTTP. Kontrollera den med
`curl http://127.0.0.1:8080/health`; svaret innehåller `"status":"UP"`.

### Använd MCP Inspector

MCP Inspector är ett användbart verktyg för att interagera med MCP-tjänster. Så här använder du det med den här kalkylatortjänsten:

1. **Installera och kör MCP Inspector** i ett nytt terminalfönster:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0
   ```

2. **Öppna webbgränssnittet** genom att klicka på appens visade URL (vanligtvis http://localhost:6274)

3. **Konfigurera anslutningen**:
   - Ange transporttypen "Streamable HTTP"
   - Ange URL:en till den körande serverns MCP-slutpunkt:
     `http://127.0.0.1:8080/mcp`
   - Klicka på "Connect"

4. **Använd verktygen**:
   - Klicka på "List Tools" för att se tillgängliga kalkylatoroperationer
   - Välj ett verktyg och klicka på "Run Tool" för att utföra en operation

Den här historiska bilden av Inspector 0.10.2 visar ett verktygsanrop. Den visar den
föråldrade HTTP+SSE-transporten, inte de aktuella anslutningsinställningarna ovan.

![Äldre Inspector som visar divisionens indata och ett lyckat resultat på 0,50.](../../../../../../translated_images/sv/tool.40e180a7b0d0fe20.webp)

### Använd MCP Inspector i CLI-läge

Medan servern körs kan du också testa den från kommandoraden:

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:8080/mcp --transport http --protocol-era modern --connect-timeout 15000 --format json --method tools/call --tool-name add --tool-arg a=5 b=3
```

Texten i `add` resultatet är `5.00 + 3.00 = 8.00`. Övriga fält i
Inspector-utdata kan variera.

Ange `--protocol-era modern` uttryckligen: ad hoc-mål i Inspector använder annars
den äldre protokollgenerationens standardvärden. Inspector normaliserar sina CLI-utdata; det
råa serversvaret innehåller också `resultType: "complete"`, vilket omfattas av de
automatiserade protokolltesterna.

## Felsökning

Om klienten inte kan ansluta kontrollerar du att servern körs på port 8080.
Om det låsta Inspector-paketet inte finns i ditt npm-register använder du
[instruktionerna för att bygga från källkod](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
som ett CLI-alternativ.

## Kontrollera dina kunskaper

Varför ska Java-servern fortsätta köras när du använder Inspector? Inspector ansluter till
serverns befintliga HTTP-slutpunkt i stället för att starta servern.

## Sammanfattning

Den lokala servern exponerar kalkylatorverktyg via Streamable HTTP.

## Nästa steg

Fortsätt med [din första klient](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->