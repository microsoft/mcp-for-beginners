# Strömma förloppet för MCP-beräkningar över HTTP

Den här lektionen utgår från [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Kör en Java-server och klient som strömmar förloppet för beräkningar över HTTP.

## Förkunskaper

Använd Java 25 LTS (Temurin 25.0.5.1+2), Maven 3.9.16, Spring Boot 4.1.2,
Spring AI 2.1.0 och MCP Java SDK 2.2.0.
Läs först igenom [lektionen om Streamable HTTP](../../README.md) .

## Det här får du lära dig

- Exponera aritmetik som ett riktigt MCP-verktyg via Streamable HTTP.
- Skicka förloppsmeddelanden innan en beräkning är klar.
- Ta emot strömmade förloppsmeddelanden och slutresultatet med det officiella SDK:t.
- Returnera uttryckliga verktygsfel vid ogiltiga operationer.

**Äldre notering:** Den tidigare ad hoc-baserade `GET /calculate` SSE-demonstrationen har
ersatts av `POST /mcp`. SSE ramar fortfarande in ett strömmande POST-svar; det
är inte ett separat äldre transportprotokoll eller en återupptagbar GET-anslutning.

## Konfiguration

I `calculator-server` katalogen:

```powershell
mvn clean verify
java -jar target\calculator-server-0.0.1-SNAPSHOT.jar
```

Servern lyssnar på `127.0.0.1:8080` och tillåter endast loopback-värden i Host- och Origin-rubrikerna
. Den kräver ingen session eller initieringshandskakning.
Det här lokala exemplet saknar autentisering; exponera det inte offentligt.

I en annan terminal, från `calculator-client`:

```powershell
mvn clean verify
java -jar target\calculator-client-0.0.1-SNAPSHOT.jar
```

På macOS och Linux använder du `/` i JAR-sökvägarna.

## Så fungerar strömningen

`CalculatorController.calculate` är en `@McpTool` metod. Dess
`McpSyncNotifier` parameter instruerar Spring AI att strömma svaret.
`notifier.progress` skickar förloppsmeddelanden innan verktyget returnerar ett
slutligt MCP-resultat. SDK:t hanterar HTTP-inramning och metadata för begäran.

Klienten identifierar servern och anropar:

```java
static CallToolResult calculate(McpSyncClient client) {
    return client.tool("calculate")
        .arguments(Map.of("a", 7, "b", 5, "op", "mul"))
        .progress(progress -> System.out.println(progress.message()))
        .call();
}
```

Du får se `Calculating: 7.0 mul 5.0`, `Calculation complete`, och ett slutligt
verktygsresultat som innehåller `35.0`. Varje resultat innehåller `resultType`.

## Operationer och fel

Verktyget `calculate` kräver ett numeriskt `a`, ett numeriskt `b`och en `op` sträng:
`add`, `sub`, `mul`, eller `div`. Division med noll och okända operationer ger
verktygsfel i stället för ett lyckat `NaN`.

## Tester

`mvn clean verify` i servern startar en slumpmässig lokal port och kör en
officiell SDK-klient. Den kontrollerar identifiering, verktygslistan, alla fyra operationerna,
ordnade förloppshändelser, felärenden och tomma resurs-/promptlistor.
Inga inloggningsuppgifter eller externa tjänster behövs.

När servern körs kan du granska verktyget från kommandoraden:

```powershell
npx @modelcontextprotocol/inspector@2.18.0 `
  --cli http://127.0.0.1:8080/mcp --transport http --protocol-era modern `
  --connect-timeout 15000 --method tools/call --tool-name calculate `
  --tool-arg a=7 b=5 op=mul
```

Det uttryckliga protokollversionsvalet undviker Inspectors äldre standard för ad hoc-
mål. Det slutliga verktygsinnehållet är `35.0`.

Klienten använder `127.0.0.1:8080` som sin fasta slutpunkt. Om port 8080 är
upptagen stoppar du den andra tjänsten om du äger den och startar sedan servern. Stoppa
program med Ctrl+C i terminalerna där de körs.

## Felsökning

Om klienten inte kan ansluta kontrollerar du att servern körs på
`127.0.0.1:8080`. Om Maven-kommandon inte hittas installerar du Maven 3.9.16 och
kontrollerar att det finns i sökvägen.

## Kontrollera vad du har lärt dig

När får klienten förloppsmeddelanden? Under begäran,
innan det slutliga verktygsresultatet.

## Sammanfattning

Servern strömmar förloppsmeddelanden innan den returnerar ett verktygsresultat.

## Nästa steg

Fortsätt med [MCP Inspector](../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->