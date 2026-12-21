# Voortgang van MCP-berekeningen streamen via HTTP

Deze les is gericht op [MCP-specificatie 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Voer een Java-server en -client uit die voortgang van berekeningen streamen via HTTP.

## Vereisten

Gebruik Java 25 LTS (Temurin 25.0.5.1+2), Maven 3.9.16, Spring Boot 4.1.2,
Spring AI 2.1.0 en MCP Java SDK 2.2.0.
Bekijk eerst de [les over Streamable HTTP](../../README.md) .

## Wat je leert

- Stel rekenkundige bewerkingen beschikbaar als een echte MCP-tool via Streamable HTTP.
- Verstuur voortgangsmeldingen voordat een berekening is voltooid.
- Verwerk gestreamde voortgang en het eindresultaat met de officiële SDK.
- Geef expliciete toolfouten terug voor ongeldige bewerkingen.

**Opmerking over legacy:** De eerdere ad-hoc `GET /calculate` SSE-demonstratie is
vervangen door `POST /mcp`. SSE kadert nog steeds een gestreamd POST-antwoord in; het
is geen afzonderlijk legacytransport of hervatbare GET-verbinding.

## Installatie

Voer in de `calculator-server` map uit:

```powershell
mvn clean verify
java -jar target\calculator-server-0.0.1-SNAPSHOT.jar
```

De server luistert op `127.0.0.1:8080` en accepteert alleen loopback-headers voor Host en Origin
. Er is geen sessie of initialisatiehandshake vereist.
Dit lokale voorbeeld heeft geen authenticatie; stel het niet openbaar beschikbaar.

Voer dit in een andere terminal uit, vanuit `calculator-client`:

```powershell
mvn clean verify
java -jar target\calculator-client-0.0.1-SNAPSHOT.jar
```

Gebruik op macOS en Linux `/` in de JAR-paden.

## Hoe streaming werkt

`CalculatorController.calculate` is een `@McpTool` methode. De
`McpSyncNotifier` parameter ervan geeft Spring AI de opdracht het antwoord te streamen.
`notifier.progress` verstuurt voortgangsmeldingen voordat de tool een
eindresultaat van MCP teruggeeft. De SDK verwerkt de HTTP-framing en aanvraagmetadata.

De client ontdekt de server en roept het volgende aan:

```java
static CallToolResult calculate(McpSyncClient client) {
    return client.tool("calculate")
        .arguments(Map.of("a", 7, "b", 5, "op", "mul"))
        .progress(progress -> System.out.println(progress.message()))
        .call();
}
```

Je ziet `Calculating: 7.0 mul 5.0`, `Calculation complete`, en een uiteindelijk
toolresultaat met `35.0`. Elk resultaat bevat `resultType`.

## Bewerkingen en fouten

De `calculate` tool vereist een numerieke `a`, een numerieke `b`en een `op` tekenreeks:
`add`, `sub`, `mul`, of `div`. Delen door nul en onbekende bewerkingen leveren
toolfouten op in plaats van een geslaagd `NaN`.

## Tests

`mvn clean verify` in de server start een willekeurige lokale poort en voert een
officiële SDK-client uit. Deze controleert de ontdekking, de toollijst, alle vier bewerkingen,
geordende voortgangsgebeurtenissen, foutgevallen en lege resource/en promptlijsten.
Er zijn geen inloggegevens of externe services nodig.

Bekijk de tool vanaf de opdrachtregel terwijl de server actief is:

```powershell
npx @modelcontextprotocol/inspector@2.18.0 `
  --cli http://127.0.0.1:8080/mcp --transport http --protocol-era modern `
  --connect-timeout 15000 --method tools/call --tool-name calculate `
  --tool-arg a=7 b=5 op=mul
```

Door het protocoltijdperk expliciet op te geven, wordt de oudere standaard van Inspector voor ad-hoc
doelen vermeden. De uiteindelijke toolinhoud is `35.0`.

De client gebruikt `127.0.0.1:8080` als vast eindpunt. Als poort 8080
bezet is, stop dan de andere service als die van jou is en start vervolgens de server. Stop
toepassingen met Ctrl+C in de terminal waarin ze draaien.

## Problemen oplossen

Controleer als de client geen verbinding kan maken of de server actief is op
`127.0.0.1:8080`. Als Maven-opdrachten niet worden gevonden, installeer dan Maven 3.9.16 en
controleer of het op je pad staat.

## Test je begrip

Wanneer ontvangt de client voortgangsmeldingen? Tijdens de aanvraag,
vóór het uiteindelijke toolresultaat.

## Samenvatting

De server streamt voortgangsmeldingen voordat hij een toolresultaat teruggeeft.

## Wat nu?

Ga verder met [MCP Inspector](../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->