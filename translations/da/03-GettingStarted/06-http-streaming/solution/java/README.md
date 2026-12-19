# Stream beregningsfremskridt for MCP via HTTP

Denne lektion er rettet mod [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Kør en Java-server og -klient, der streamer beregningsfremskridt via HTTP.

## Forudsætninger

Brug Java 25 LTS (Temurin 25.0.5.1+2), Maven 3.9.16, Spring Boot 4.1.2,
Spring AI 2.1.0 og MCP Java SDK 2.2.0.
Gennemgå først [lektionen om Streamable HTTP](../../README.md) .

## Det lærer du

- Eksponér aritmetik som et ægte MCP-værktøj via Streamable HTTP.
- Send fremdriftsmeddelelser, før en beregning er færdig.
- Modtag streamet fremdrift og det endelige resultat med det officielle SDK.
- Returnér eksplicitte værktøjsfejl ved ugyldige handlinger.

**Ældre note:** Den tidligere ad hoc- `GET /calculate` SSE-demonstration er blevet
erstattet af `POST /mcp`. SSE indrammer stadig et streamet POST-svar; det
er ikke en separat ældre transport eller en GET-forbindelse, der kan genoptages.

## Opsætning

I mappen `calculator-server` :

```powershell
mvn clean verify
java -jar target\calculator-server-0.0.1-SNAPSHOT.jar
```

Serveren binder til `127.0.0.1:8080` og tillader kun Host- og Origin-headere fra loopback-adresser
. Den kræver ikke en session eller et initialiseringshåndtryk.
Dette lokale eksempel har ingen autentificering; eksponér det ikke offentligt.

I en anden terminal, fra `calculator-client`:

```powershell
mvn clean verify
java -jar target\calculator-client-0.0.1-SNAPSHOT.jar
```

På macOS og Linux skal du bruge `/` i JAR-stierne.

## Sådan fungerer streaming

`CalculatorController.calculate` er en `@McpTool` metode. Dens
`McpSyncNotifier` parameter fortæller Spring AI, at svaret skal streames.
`notifier.progress` sender fremdriftsmeddelelser, før værktøjet returnerer et
endeligt MCP-resultat. SDK'et håndterer HTTP-indramning og metadata for anmodninger.

Klienten finder serveren og kalder:

```java
static CallToolResult calculate(McpSyncClient client) {
    return client.tool("calculate")
        .arguments(Map.of("a", 7, "b", 5, "op", "mul"))
        .progress(progress -> System.out.println(progress.message()))
        .call();
}
```

Du vil se `Calculating: 7.0 mul 5.0`, `Calculation complete`og et endeligt
værktøjsresultat, der indeholder `35.0`. Hvert resultat indeholder `resultType`.

## Handlinger og fejl

Værktøjet `calculate` kræver en numerisk `a`, en numerisk `b`og en `op` streng:
`add`, `sub`, `mul`, eller `div`. Division med nul og ukendte handlinger giver
værktøjsfejl i stedet for et vellykket `NaN`.

## Test

`mvn clean verify` i serveren starter en tilfældig lokal port og kører en
officiel SDK-klient. Den kontrollerer opdagelse, værktøjslisten, alle fire handlinger,
ordnede fremdriftsmeddelelser, fejlsituationer og tomme ressource-//promptlister.
Der kræves ingen legitimationsoplysninger eller eksterne tjenester.

Mens serveren kører, kan du undersøge værktøjet fra kommandolinjen:

```powershell
npx @modelcontextprotocol/inspector@2.18.0 `
  --cli http://127.0.0.1:8080/mcp --transport http --protocol-era modern `
  --connect-timeout 15000 --method tools/call --tool-name calculate `
  --tool-arg a=7 b=5 op=mul
```

Den eksplicitte protokolversion undgår Inspectors ældre standard for ad hoc-
mål. Det endelige værktøjsindhold er `35.0`.

Klienten bruger `127.0.0.1:8080` som sit faste slutpunkt. Hvis port 8080 er
optaget, skal du stoppe den anden tjeneste, hvis du ejer den, og derefter starte serveren. Stop
programmer med Ctrl+C i de terminaler, hvor de kører.

## Fejlfinding

Hvis klienten ikke kan oprette forbindelse, skal du kontrollere, at serveren kører på
`127.0.0.1:8080`. Hvis Maven-kommandoer ikke findes, skal du installere Maven 3.9.16 og
kontrollere, at Maven findes i din sti.

## Test din forståelse

Hvornår modtager klienten fremdriftsmeddelelser? Under anmodningen,
før det endelige værktøjsresultat.

## Resumé

Serveren streamer fremdriftsmeddelelser, før den returnerer et værktøjsresultat.

## Næste trin

Fortsæt med [MCP Inspector](../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->