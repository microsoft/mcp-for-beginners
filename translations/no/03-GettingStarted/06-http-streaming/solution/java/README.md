# Strøm fremdriften i MCP-beregninger over HTTP

Denne leksjonen tar utgangspunkt i [MCP-spesifikasjonen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Kjør en Java-server og -klient som strømmer fremdrift i beregninger over HTTP.

## Forutsetninger

Bruk Java 25 LTS (Temurin 25.0.5.1+2), Maven 3.9.16, Spring Boot 4.1.2,
Spring AI 2.1.0 og MCP Java SDK 2.2.0.
Gå gjennom [leksjonen om Streamable HTTP](../../README.md) først.

## Dette lærer du

- Eksponer aritmetikk som et ekte MCP-verktøy over Streamable HTTP.
- Send fremdriftsvarsler før en beregning er fullført.
- Motta strømmet fremdrift og det endelige resultatet med den offisielle SDK-en.
- Returner eksplisitte verktøyfeil for ugyldige operasjoner.

**Merknad om eldre løsning:** Den tidligere ad hoc- `GET /calculate` -demonstrasjonen har
blitt erstattet av `POST /mcp`. SSE rammer fortsatt inn et strømmende POST-svar; det
er ikke en separat eldre transport eller en tilkobling med gjenopptakbar GET.

## Oppsett

I `calculator-server` katalogen:

```powershell
mvn clean verify
java -jar target\calculator-server-0.0.1-SNAPSHOT.jar
```

Serveren lytter på `127.0.0.1:8080` og tillater bare loopback-verdier i Host- og Origin-headerne
. Den krever verken en økt eller et initialiseringshåndtrykk.
Dette lokale eksemplet har ingen autentisering; ikke eksponer det offentlig.

I en annen terminal, fra `calculator-client`:

```powershell
mvn clean verify
java -jar target\calculator-client-0.0.1-SNAPSHOT.jar
```

På macOS og Linux bruker du `/` i JAR-banene.

## Slik fungerer strømming

`CalculatorController.calculate` er en `@McpTool` metode. Parameteren
`McpSyncNotifier` forteller Spring AI at svaret skal strømmes.
`notifier.progress` sender fremdriftsvarsler før verktøyet returnerer et
endelig MCP-resultat. SDK-en håndterer HTTP-innramming og metadata for forespørselen.

Klienten oppdager serveren og kaller:

```java
static CallToolResult calculate(McpSyncClient client) {
    return client.tool("calculate")
        .arguments(Map.of("a", 7, "b", 5, "op", "mul"))
        .progress(progress -> System.out.println(progress.message()))
        .call();
}
```

Du vil se `Calculating: 7.0 mul 5.0`, `Calculation complete`, og et endelig
verktøyresultat som inneholder `35.0`. Hvert resultat inneholder `resultType`.

## Operasjoner og feil

Verktøyet `calculate` krever en numerisk `a`, en numerisk `b`og en `op` streng:
`add`, `sub`, `mul`, eller `div`. Divisjon med null og ukjente operasjoner gir
verktøyfeil i stedet for en vellykket `NaN`.

## Tester

`mvn clean verify` i serveren starter på en tilfeldig lokal port og kjører en
offisiell SDK-klient. Den kontrollerer oppdagelse, verktøylisten, alle fire operasjonene,
sorterte fremdriftshendelser, feiltilfeller og tomme ressurs-/og promptlister.
Det er ikke nødvendig med legitimasjon eller eksterne tjenester.

Mens serveren kjører, kan du undersøke verktøyet fra kommandolinjen:

```powershell
npx @modelcontextprotocol/inspector@2.18.0 `
  --cli http://127.0.0.1:8080/mcp --transport http --protocol-era modern `
  --connect-timeout 15000 --method tools/call --tool-name calculate `
  --tool-arg a=7 b=5 op=mul
```

Den eksplisitte protokollversjonen unngår Inspectorens eldre standardvalg for ad hoc-
mål. Det endelige verktøyinnholdet er `35.0`.

Klienten bruker `127.0.0.1:8080` som fast endepunkt. Hvis port 8080 er
opptatt, må du stoppe den andre tjenesten hvis du eier den, og deretter starte serveren på nytt. Stopp
programmer med Ctrl+C i terminalene der de kjører.

## Feilsøking

Hvis klienten ikke kan koble til, må du kontrollere at serveren kjører på
`127.0.0.1:8080`. Hvis Maven-kommandoene ikke blir funnet, installerer du Maven 3.9.16 og
kontrollerer at den finnes i søkebanen.

## Test forståelsen

Når mottar klienten fremdriftsvarsler? Under forespørselen,
før det endelige verktøyresultatet.

## Oppsummering

Serveren strømmer fremdriftsvarsler før den returnerer et verktøyresultat.

## Hva nå?

Fortsett med [MCP Inspector](../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->