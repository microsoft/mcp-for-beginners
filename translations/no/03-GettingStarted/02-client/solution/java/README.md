# MCP Java-kalkulatorklient

Denne leksjonen retter seg mot [MCP-spesifikasjonen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Den bruker den offisielle MCP Java SDK 2.2.0, administrert via Spring AI 2.1.0,
på Spring Boot 4.1.2.

## Dette lærer du

- Oppdag en server og vis verktøyene dens.
- Kall hvert kalkulatorverktøy med typede SDK-forespørselsbyggere.
- Send uavhengige HTTP-forespørsler uten en økt eller et oppstartshåndtrykk.

## Forutsetninger

- Java 25 LTS, for eksempel Temurin 25.0.5.1+2.
- Maven 3.9.16 eller den inkluderte Maven-wrapperen.
- Den [kapittel 1-kalkulatorserveren](../../../01-first-server/solution/java/README.md)
  som kjører på `http://127.0.0.1:8080/mcp` med `spring.ai.mcp.server.protocol=MODERN`.
- Gå gjennom [den første klientleksjonen](../../README.md).

## Bygg og test

Fra denne katalogen:

```powershell
.\mvnw.cmd clean verify
```

På macOS eller Linux bruker du `./mvnw clean verify`.

## Kjør

La kalkulatorserveren fortsette å kjøre i en annen terminal:

```powershell
java -jar target\calculator-client-0.0.1-SNAPSHOT.jar
```

Klienten skriver ut oppdagelsesresultater, verktøylisten og resultater for addisjon,
subtraksjon, multiplikasjon, divisjon, potens, kvadratrot og modulus,
absoluttverdi og hjelp. For eksempel returnerer addisjon `5.00 + 3.00 = 8.00`.
Desimalskilletegnet følger de lokale innstillingene dine.

## Slik fungerer forespørsler

`SDKClient.java` bruker SDK-ens moderne pakker:

```java
var transport = HttpClientMcpTransport.builder("http://127.0.0.1:8080/mcp").build();
```

Opprett en synkron klient og oppdag serveren:

```java
var client = McpClient.sync(this.transport).build();
System.out.println("Server = " + client.discover());
```

Kall et verktøy:

```java
CallToolResult resultAdd = client.tool("add").arguments(Map.of("a", 5.0, "b", 3.0)).call();
```

SDK-en leverer versjons- og funksjonsmetadata per forespørsel, samt
`MCP-Protocol-Version`, `Mcp-Method` og `Mcp-Name` HTTP-hoder.
Serveren returnerer resultater med `resultType: "complete"` og hurtigbuffermetadata
for oppdagelse og lister.

## Feilsøking

Hvis tilkoblingen avvises, starter du kapittel 1-serveren først. Hvis oppdagelsen
mislykkes, må du kontrollere at den bruker Spring AI 2.1.0 og `MODERN`, ikke den eldre øktbaserte
transporten. Denne klienten starter ikke en innebygd server.

## Sjekk forståelsen din

Hvorfor starte kalkulatorserveren separat? Denne klienten kobler seg til serverens
Streamable HTTP-endepunkt i stedet for å starte en serverprosess.

## Oppsummering

Klienten oppdager en kjørende HTTP-server og kaller kalkulatorverktøyene dens.

## Neste steg

Fortsett med [LLM-klientleksjonen](../../../03-llm-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->