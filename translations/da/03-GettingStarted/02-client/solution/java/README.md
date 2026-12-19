# MCP Java-beregningsklient

Denne lektion er målrettet [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Den bruger det officielle MCP Java SDK 2.2.0, administreret via Spring AI 2.1.0,
på Spring Boot 4.1.2.

## Det lærer du

- Find en server, og få vist dens værktøjer.
- Kald hvert beregnerværktøj med typede SDK-anmodningsbyggere.
- Send uafhængige HTTP-anmodninger uden en session eller opstartshåndtryk.

## Forudsætninger

- Java 25 LTS, f.eks. Temurin 25.0.5.1+2.
- Maven 3.9.16 eller den medfølgende Maven-wrapper.
- Den [beregnerserver fra kapitel 1](../../../01-first-server/solution/java/README.md)
  kører på `http://127.0.0.1:8080/mcp` med `spring.ai.mcp.server.protocol=MODERN`.
- Gennemgå [den første klientlektion](../../README.md).

## Byg og test

Fra denne mappe:

```powershell
.\mvnw.cmd clean verify
```

På macOS eller Linux skal du bruge `./mvnw clean verify`.

## Kør

Lad beregnerserveren køre i en anden terminal:

```powershell
java -jar target\calculator-client-0.0.1-SNAPSHOT.jar
```

Klienten udskriver opdagelsesresultater, værktøjslisten og resultater for addition,
subtraktion, multiplikation, division, potens, kvadratrod og modulus,
absolut værdi og hjælp. For eksempel returnerer addition `5.00 + 3.00 = 8.00`.
Decimaltegnet afhænger af din lokalitet.

## Sådan fungerer anmodninger

`SDKClient.java` bruger det officielle SDK's moderne pakker:

```java
var transport = HttpClientMcpTransport.builder("http://127.0.0.1:8080/mcp").build();
```

Opret en synkron klient, og find serveren:

```java
var client = McpClient.sync(this.transport).build();
System.out.println("Server = " + client.discover());
```

Kald et værktøj:

```java
CallToolResult resultAdd = client.tool("add").arguments(Map.of("a", 5.0, "b", 3.0)).call();
```

SDK'et leverer versions- og funktionsmetadata for hver anmodning samt
`MCP-Protocol-Version`, `Mcp-Method` og `Mcp-Name` HTTP-headere.
Serveren returnerer resultater med `resultType: "complete"` og cachemetadata
for opdagelse og lister.

## Fejlfinding

Hvis forbindelsen afvises, skal du først starte serveren fra kapitel 1. Hvis opdagelsen
mislykkes, skal du sikre dig, at den bruger Spring AI 2.1.0 og `MODERN`, ikke den ældre sessionsbaserede
transport. Denne klient starter ikke en indlejret server.

## Tjek din forståelse

Hvorfor starte beregnerserveren separat? Denne klient opretter forbindelse til dens
Streamable HTTP-slutpunkt i stedet for at starte en serverproces.

## Opsummering

Klienten finder en kørende HTTP-server og kalder dens beregnerværktøjer.

## Hvad nu?

Fortsæt med [lektionen om LLM-klienten](../../../03-llm-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->