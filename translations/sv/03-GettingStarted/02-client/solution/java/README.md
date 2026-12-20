# MCP Java-kalkylatorklient

Den här lektionen riktar sig till [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Den använder det officiella MCP Java SDK 2.2.0, som hanteras via Spring AI 2.1.0,
på Spring Boot 4.1.2.

## Det här lär du dig

- Upptäcka en server och lista dess verktyg.
- Anropa varje kalkylatorverktyg med typade SDK-begärandebyggare.
- Skicka oberoende HTTP-begäranden utan session eller startskakning.

## Förkunskaper

- Java 25 LTS, till exempel Temurin 25.0.5.1+2.
- Maven 3.9.16 eller den medföljande Maven-omslutaren.
- Den [kalkylatorservern från kapitel 1](../../../01-first-server/solution/java/README.md)
  som körs på `http://127.0.0.1:8080/mcp` med `spring.ai.mcp.server.protocol=MODERN`.
- Gå igenom [den första klientlektionen](../../README.md).

## Bygg och testa

Från den här katalogen:

```powershell
.\mvnw.cmd clean verify
```

På macOS eller Linux använder du `./mvnw clean verify`.

## Kör

Låt kalkylatorservern fortsätta köras i en annan terminal:

```powershell
java -jar target\calculator-client-0.0.1-SNAPSHOT.jar
```

Klienten skriver ut upptäcktsresultatet, verktygslistan och resultat för addition,
subtraktion, multiplikation, division, upphöjning, kvadratrot, modulus,
absolutbelopp och hjälp. Till exempel returnerar addition `5.00 + 3.00 = 8.00`.
Decimalavgränsaren följer dina regionala inställningar.

## Så fungerar begäranden

`SDKClient.java` använder det officiella SDK:ts moderna paket:

```java
var transport = HttpClientMcpTransport.builder("http://127.0.0.1:8080/mcp").build();
```

Skapa en synkron klient och upptäck servern:

```java
var client = McpClient.sync(this.transport).build();
System.out.println("Server = " + client.discover());
```

Anropa ett verktyg:

```java
CallToolResult resultAdd = client.tool("add").arguments(Map.of("a", 5.0, "b", 3.0)).call();
```

SDK:t tillhandahåller versions- och funktionsmetadata för varje begäran, samt
`MCP-Protocol-Version`, `Mcp-Method` och `Mcp-Name` HTTP-rubriker.
Servern returnerar resultat med `resultType: "complete"` och cachemetadata
för upptäckt och listor.

## Felsökning

Om anslutningen avvisas startar du först servern från kapitel 1. Om upptäckten
misslyckas kontrollerar du att den använder Spring AI 2.1.0 och `MODERN`, inte den äldre sessionsbaserade
transporten. Den här klienten startar ingen inbäddad server.

## Kontrollera att du har förstått

Varför ska kalkylatorservern startas separat? Den här klienten ansluter till dess
Streamable HTTP-slutpunkt i stället för att starta en serverprocess.

## Sammanfattning

Klienten upptäcker en HTTP-server som körs och anropar dess kalkylatorverktyg.

## Nästa steg

Fortsätt med [LLM-klientlektionen](../../../03-llm-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->