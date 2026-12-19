# MCP Java-rekenmachineclient

Deze les is gericht op [MCP-specificatie 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
De officiële MCP Java SDK 2.2.0 wordt gebruikt en beheerd via Spring AI 2.1.0,
op Spring Boot 4.1.2.

## Wat je leert

- Ontdek een server en geef de beschikbare tools weer.
- Roep elke rekenmachinetool aan met getypeerde SDK-aanvraagbuilders.
- Verstuur onafhankelijke HTTP-aanvragen zonder sessie of opstart-handshake.

## Vereisten

- Java 25 LTS, zoals Temurin 25.0.5.1+2.
- Maven 3.9.16 of de meegeleverde Maven-wrapper.
- De [rekenmachineserver uit hoofdstuk 1](../../../01-first-server/solution/java/README.md)
  die draait op `http://127.0.0.1:8080/mcp` met `spring.ai.mcp.server.protocol=MODERN`.
- Bekijk de [eerste clientles](../../README.md).

## Bouwen en testen

Voer vanuit deze map het volgende uit:

```powershell
.\mvnw.cmd clean verify
```

Gebruik op macOS of Linux `./mvnw clean verify`.

## Voer uit

Laat de rekenmachineserver in een andere terminal draaien:

```powershell
java -jar target\calculator-client-0.0.1-SNAPSHOT.jar
```

De client toont de detectie, de lijst met tools en de resultaten voor optellen,
aftrekken, vermenigvuldigen, delen, machtsverheffen, vierkantswortel, modulo,
absolute waarde en hulp. Optellen geeft bijvoorbeeld als resultaat `5.00 + 3.00 = 8.00`.
Het decimaalteken is afhankelijk van je landinstelling.

## Hoe aanvragen werken

`SDKClient.java` gebruikt de moderne pakketten van de officiële SDK:

```java
var transport = HttpClientMcpTransport.builder("http://127.0.0.1:8080/mcp").build();
```

Maak een synchrone client en ontdek de server:

```java
var client = McpClient.sync(this.transport).build();
System.out.println("Server = " + client.discover());
```

Roep een tool aan:

```java
CallToolResult resultAdd = client.tool("add").arguments(Map.of("a", 5.0, "b", 3.0)).call();
```

De SDK levert versie- en mogelijkhedenmetadata per aanvraag, plus de
`MCP-Protocol-Version`, `Mcp-Method` en `Mcp-Name` HTTP-headers.
De server retourneert resultaten met `resultType: "complete"` en cachemetadata
voor detectie en lijsten.

## Problemen oplossen

Als de verbinding wordt geweigerd, start dan eerst de server uit hoofdstuk 1. Als de detectie
mislukt, controleer dan of deze Spring AI 2.1.0 gebruikt en `MODERN`, niet het legacy sessiegebaseerde
transport. Deze client start geen ingebedde server.

## Controleer je begrip

Waarom moet je de rekenmachineserver afzonderlijk starten? Deze client maakt verbinding met het
Streamable HTTP-eindpunt in plaats van een serverproces te starten.

## Samenvatting

De client ontdekt een actieve HTTP-server en roept de rekenmachinetools ervan aan.

## Wat nu

Ga verder met de [LLM-clientles](../../../03-llm-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->