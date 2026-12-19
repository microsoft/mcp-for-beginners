# Tilstandsløse anmodninger og eksplicitte håndtag

Denne lektion er målrettet [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Opret en kurv på server A, og tilføj derefter et dokument på server B. En almindelig
round-robin-gateway skifter mellem anmodninger uden sticky routing. Kurven er
applikationsdata, ikke en protokolsession.

## Læringsmål

- Find en server via STDIO, og vælg en understøttet protokolrevision.
- Send uafhængige anmodningsmetadata og tilsvarende HTTP-routingheadere.
- Videregiv et servergenereret håndtag mellem kald, og godkend hver brug.
- Erstat Roots med et dokumentargument fra en tilladelsesliste.
- Observer `resultType`, private cachetip og versionsfejl på ledningen.

## Forudsætninger

Gennemfør [din første server](../01-first-server/README.md) og
[din første klient](../02-client/README.md). Vælg én lokal implementering:

| Sprog | Runtime | Fastlåst SDK-version | Instruktioner |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python-løsning](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | Modulære pakker 2.4.0; Node-adapter 2.1.2 | [TypeScript-løsning](solution/typescript/README.md) |
| C# | .NET SDK 10.0.404, `net10.0` | `ModelContextProtocol` og ASP.NET Core-integration 2.4.1 | [C# -løsning](solution/dotnet/README.md) |
| Java | Temurin JDK 25.0.5.1+2, Maven 3.9.x | `io.modelcontextprotocol.sdk:mcp` 2.2.0 (moderne API) | [Java-løsning](solution/java/README.md) |
| Rust | Rust 1.100.1, edition 2024 | `rmcp` 3.12.1 | [Rust-løsning](solution/rust/README.md) |

Der kræves ingen cloudressourcer, model-API eller private legitimationsoplysninger. De første
stabile SDK-udgivelser med understøttelse er dokumenteret i
[tabellen over minimumskrav til understøttelse](../../working/mcp-2026-07-28-migration.md#sdk-support).
Disse eksempler fastlåser nyere målversioner fra arkivet i stedet for at gå ned til disse
minimumsversioner. Alle fem servere består de samme `test_protocol.py` og
`test_transcript.py` wiretests. Java- og Rust-porteringerne dækker kun kerneudvekslingen:
opdagelse, metadata pr. anmodning `_meta`, `-32022`, ordnede `tools/list`,
og kurvhåndtaget. Deres README-filer beskriver, hvad de ikke dækker.

## Kør øvelsen

Følg opsætningskommandoerne i mappen til den valgte løsning. Kør klienten først:
den starter en rigtig STDIO-server og undersøger opdagelsen i stedet for at antage, at en
pakkeversion garanterer kompatibilitet. I HTTP-tilstand skal du starte serveren i én terminal
og køre klienten med `--url http://127.0.0.1:8017/mcp` i en anden.

HTTP-programmet starter to uafhængige MCP-lyttere og en gateway i én
proces. Begge lyttere deler et afgrænset applikationslager. Det udskriver:

```json
{"url":"http://127.0.0.1:8017/mcp"}
```

Klienten opretter en kurv og videregiver dens uforudsigelige `basket_id` til
`add_document` med `document: "guide"`Outputtet omfatter `guide`; Python
udskriver også `Created on A; continued on B` (rækkefølgen kan vendes).
Protokoltestene bekræfter, at oprettelse og fortsættelse når frem til forskellige
replikaer i alle sprog.

Hver HTTP-anmodning indeholder `Mcp-Method`, `MCP-Protocol-Version`, og for
`tools/call`, `Mcp-Name`. Gatewayen bevarer disse headere; SDK'et kontrollerer
dem mod JSON-RPC-konvolutten. Metadataene indeholder protokolversion, klientens
funktioner og klientoplysninger ved **hvert** kald.

## Vigtige begrænsninger

> [!WARNING]
> De offentlige strenge `Bearer local-alice` og `Bearer local-bob` er undervisningsmæssige
> identiteter, ikke produktionsgodkendelse. Enhver lokal bruger, der kender dem, kan
> udgive sig for at være en af identiteterne. Alle lyttere bindes til loopback, begrænser Host
> og accepterer kun `http` Origin-headere for `localhost` eller `127.0.0.1`.
> Tomt, ugyldigt formateret og andre Origin-værdier afvises. Eksponér eller tunnellér ikke
> disse endepunkter.

STDIO-procesgrænsen leverer den faste identitet `local-process`.
Hverken `clientInfo` eller et værktøjsargument fastslår identiteten. En ukendt
HTTP-undervisningslegitimationsoplysning afvises, før den når SDK-handleren.

En kurv tilhører den, der har oprettet den, udløber efter fem minutter og indeholder kun
dokumentnøgler fra tilladelseslisten. En anden identitet kan ikke bruge den. Betragt
`basket_id` som en kvittering, ikke en nøgle til en andens kurv: Den fortæller
serveren, hvilken kurv du mener, men beviser ikke, at du må bruge den. Serveren
kontrollerer ved hvert kald, at den kaldende identitet er kurvens ejer.
`../private.txt`
er ikke en sti, der skal åbnes, men en ukendt nøgle. Gentagelse af en tilføjelse opretter ikke
dubletter. Lageret rummer højst 100 aktive kurve og forsvinder ved genstart.

Dette er **ikke** et eksempel på distribueret lagring: separate processer ville
have brug for en delt database med atomisk godkendelse og opdateringer. Oprettelse af håndtag
er ikke idempotent; gentag det ikke ukritisk efter et usikkert svar.

## Undersøg kompatibilitet, caching og fejl

Normale resultater indeholder `resultType: "complete"`opdagelses-/listeresultater viser
SDK-cachetip; denne øvelse holder værktøjslister på `ttlMs: 0`,
`cacheScope: "private"`. Den implementerer ikke en cache og hævder ikke, at cachetræffene er
isolerede. Del aldrig kalderspecifikke cachelagrede data, blot fordi metodens
navn stemmer overens.

Testene sender en ikke-understøttet revision i en ny STDIO-proces og forventer
`-32022`, hvorefter de demonstrerer en gyldig HTTP-anmodning efter en versionsafvisning.
Python-klienten demonstrerer desuden denne skrivebeskyttede gendannelse direkte.
TypeScript-forhandling begrænser automatisk til `2026-07-28`; C# fastlåser den revision.
Ingen af dem falder lydløst tilbage til et ældre håndtryk.

De samme test kontrollerer stabil rækkefølge af værktøjer, manglende metadata (`-32602`),
uoverensstemmende navngivne headere (`-32020`), privat ejerskab, ikke-tilladte dokument
nøgler, gentagne tilføjelser og HTTP-metadataene fra de faktiske SDK-klienter. En
gennemsigtig testoptager videresender til de rigtige SDK-servere; den erstatter ikke
en mock-MCP-server. Separate chunked-anmodninger går direkte gennem
gatewayen uden optageren. Når TypeScript-gatewayen buffer en anmodning,
fjerner den de indgående framing-headere, så `fetch` indrammer næste hop.

## Inspector og kildegrundlag

Brug kommandoerne til Inspector 2.18.0 i sprogets README-fil. Vælg udtrykkeligt
moderne tilstand: Inspector bruger som standard ældre tilstand. `tools/list` skal vise
`create_basket` og `add_document`; `tools/call create_basket` returnerer et håndtag.
En Inspector-kommando starter en ny STDIO-proces, så et håndtag bevares ikke
mellem separate CLI-kørsler. Brug SDK-klienten eller testene til dette forløb.

API-kilder med belæg:

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/client/session.py` og
  `src/mcp/server/mcpserver/server.py`
  ([udgivelse](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)).
- `modelcontextprotocol/typescript-sdk@v2.4.0:docs/migration/support-2026-07-28.md`
  ([kilde](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/support-2026-07-28.md)).
- `modelcontextprotocol/csharp-sdk@v2.4.1:docs/concepts/stateless/stateless.md`
  ([kilde](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/docs/concepts/stateless/stateless.md)).

Se [reglerne for versionering](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)
og [registret over udfasede funktioner](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
Registrerede kørsler og begrænsninger findes i [migrationsrapporten](../../working/mcp-2026-07-28-migration.md).

## Hvad nu?

Fortsæt med [brugerinput på flere rundture](../18-multi-round-trip/README.md),
vend tilbage til [læringsforløbet for modulet](../README.md#your-learning-path), eller studér
[klienter til direkte udbyderadgang](../03-llm-client/README.md) til modelintegration.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->