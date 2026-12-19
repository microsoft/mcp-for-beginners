# Tilstandsløse forespørsler og eksplisitte håndtak

Denne leksjonen tar utgangspunkt i [MCP-spesifikasjonen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Opprett en kurv på server A, og legg deretter til et dokument på server B. En enkel
round-robin-gateway veksler mellom forespørsler uten klebrig ruting. Kurven er
applikasjonsdata, ikke en protokolløkt.

## Læringsmål

- Oppdag en server over STDIO, og velg en støttet protokollversjon.
- Send uavhengige forespørselsmetadata og samsvarende HTTP-rutingsheadere.
- Send et håndtak opprettet av serveren mellom kall, og autoriser hver bruk av det.
- Erstatt Roots med et dokumentargument fra en tillatelsesliste.
- Observer `resultType`, private hurtigbuffertips og versjonsfeil på ledningen.

## Forutsetninger

Fullfør [din første server](../01-first-server/README.md) og
[din første klient](../02-client/README.md). Velg én lokal implementering:

| Språk | Kjøremiljø | Fastlåst SDK | Instruksjoner |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python-løsning](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | Modulære pakker 2.4.0; Node-adapter 2.1.2 | [TypeScript-løsning](solution/typescript/README.md) |
| C# | .NET SDK 10.0.404, `net10.0` | `ModelContextProtocol` og ASP.NET Core-integrasjon 2.4.1 | [C# løsning](solution/dotnet/README.md) |
| Java | Temurin JDK 25.0.5.1+2, Maven 3.9.x | `io.modelcontextprotocol.sdk:mcp` 2.2.0 (moderne API) | [Java-løsning](solution/java/README.md) |
| Rust | Rust 1.100.1, utgave 2024 | `rmcp` 3.12.1 | [Rust-løsning](solution/rust/README.md) |

Ingen skyressurser, modell-API-er eller private legitimasjoner er påkrevd. De første
stabile SDK-utgivelsene med støtte er dokumentert i
[tabellen over støttegrenser](../../working/mcp-2026-07-28-migration.md#sdk-support).
Disse eksemplene låser til de nyere målene i repositoriet i stedet for å nedgradere til disse
grensene. Alle de fem serverne består de samme `test_protocol.py` og
`test_transcript.py` trådkontrollene. Java- og Rust-porteringene dekker bare kjerneutvekslingen: oppdagelse, per forespørsel
og kurvhåndtaket. README-filene deres beskriver hva de ikke dekker. `_meta`, `-32022`, ordnede `tools/list`,
og kurvhåndtaket. README-filene deres beskriver hva de ikke dekker.

## Kjør øvelsen

Følg oppsettkommandoene i mappen for løsningen du har valgt. Kjør klienten først:
den starter en ekte STDIO-server og undersøker oppdagelse i stedet for å anta at en
pakkeversjon garanterer kompatibilitet. I HTTP-modus starter du serveren i én terminal
og kjører klienten med `--url http://127.0.0.1:8017/mcp` i en annen.

HTTP-programmet starter to uavhengige MCP-lyttere og en gateway i én
prosess. Begge lytterne deler et avgrenset applikasjonslager. Det skriver ut:

```json
{"url":"http://127.0.0.1:8017/mcp"}
```

Klienten oppretter en kurv og sender det uforutsigbare `basket_id` til
`add_document` med `document: "guide"`. Utdataene inkluderer `guide`; Python gjør også
skriver ut `Created on A; continued on B` (rekkefølgen kan snus).
Protokolltestene bekrefter at oppretting og videreføring når ulike
replikaer i hvert språk.

Hver HTTP-forespørsel inneholder `Mcp-Method`, `MCP-Protocol-Version`, og, for
`tools/call`, `Mcp-Name`. Gatewayen bevarer disse headerne; SDK-et kontrollerer
dem mot JSON-RPC-konvolutten. Metadataene inneholder protokollversjon, klient
muligheter og klientinformasjon på **hvert** kall.

## Viktige begrensninger

> [!WARNING]
> De offentlige strengene `Bearer local-alice` og `Bearer local-bob` er undervisningsidentiteter, ikke produksjonsautentisering.
> Enhver lokal bruker som kjenner dem, kan utgi seg for å være en av identitetene.
> Alle lytterne bindes til loopback, begrenser Host
> og godtar bare `http` Origin-headere for `localhost` eller `127.0.0.1`.
> Tomme, feilformaterte og andre Origin-verdier avvises. Ikke eksponer eller tunnelér
> disse endepunktene.

STDIO-prosessgrensen angir den faste identiteten `local-process`.
Verken `clientInfo` eller et verktøyargument fastslår identiteten. En ukjent
HTTP-undervisningslegitimasjon avvises før SDK-behandleren.

En kurv tilhører den som opprettet den, utløper etter fem minutter og inneholder bare
dokumentnøkler fra tillatelseslisten. En annen identitet kan ikke bruke den. Tenk på
`basket_id` som en kravbillett, ikke en nøkkel til andres kurv: Den forteller
serveren hvilken kurv du mener, men beviser ikke at du har lov til å bruke den. Serveren
kontrollerer innringerens identitet mot kurveierens ved hvert kall.
`../private.txt`
er ikke en sti som skal åpnes: det er en ukjent nøkkel. Gjentatt tillegging oppretter ikke
duplikater. Lageret rommer maksimalt 100 aktive kurver og forsvinner ved omstart.

Dette er **ikke** et eksempel på distribuert lagring: separate prosesser ville
trenge en delt database med atomisk autorisering og oppdateringer. Oppretting av håndtak
er ikke idempotent; ikke prøv den på nytt ukritisk etter et usikkert svar.

## Observer kompatibilitet, hurtigbufring og feil

Normale resultater inneholder `resultType: "complete"`. Oppdagelsens/listeresultater viser
SDK-hurtigbuffertips; i denne øvelsen holdes verktøylister på `ttlMs: 0`,
`cacheScope: "private"`. Den implementerer ikke et hurtigbuffer eller hevder isolering av hurtigbuffer-treff
. Del aldri innringerspesifikke hurtigbufrede data bare fordi metodenavnet
er det samme.

Testene sender en ustøttet versjon i en ny STDIO-prosess og forventer
`-32022`, og demonstrerer deretter en gyldig HTTP-forespørsel etter en versjonsavvisning.
Python-klienten demonstrerer i tillegg denne skrivebeskyttede gjenopprettingen direkte.
TypeScript-forhandling tillater automatisk bare `2026-07-28`; C# låser til den versjonen.
Ingen av dem faller stille tilbake til en eldre håndtrykkprotokoll.

De samme testene kontrollerer stabil verktøyrekkefølge, manglende metadata (`-32602`),
og uoverensstemmende navngitte headere (`-32020`), privat eierskap, ikke-tillatte dokument
nøkler, gjentatte tillegginger og HTTP-metadataene fra de faktiske SDK-klientene. En
gjennomsiktig testopptaker videresender til de ekte SDK-serverne; den erstatter ikke
en MCP-mockserver. Separate oppdelte forespørsler går direkte gjennom
gatewayen uten opptakeren. Når TypeScript-gatewayen mellomlagrer en forespørsel,
fjerner den innkommende rammeheadere slik at `fetch` rammer inn neste hopp.

## Inspector og kildeopphav

Bruk Inspector 2.18.0-kommandoene i README-filen for språket. Velg uttrykkelig
moderne modus: standardinnstillingen i Inspector er eldre modus. `tools/list` skal vise
`create_basket` og `add_document`; `tools/call create_basket` returnerer et håndtak.
En Inspector-kommando starter en ny STDIO-prosess, så et håndtak overlever ikke
mellom separate CLI-kjøringer. Bruk SDK-klienten eller testene for denne flyten.

Kildegrunnlag for API-er:

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/client/session.py` og
  `src/mcp/server/mcpserver/server.py`
  ([utgivelse](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)).
- `modelcontextprotocol/typescript-sdk@v2.4.0:docs/migration/support-2026-07-28.md`
  ([kilde](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/support-2026-07-28.md)).
- `modelcontextprotocol/csharp-sdk@v2.4.1:docs/concepts/stateless/stateless.md`
  ([kilde](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/docs/concepts/stateless/stateless.md)).

Se [versjoneringsreglene](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)
og [registeret over utgåtte funksjoner](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
Registrerte kjøringer og begrensninger er beskrevet i [migreringsrapporten](../../working/mcp-2026-07-28-migration.md).

## Hva nå?

Fortsett med [brukerinndata over flere rundreiser](../18-multi-round-trip/README.md),
gå tilbake til [læringsløpet for modulen](../README.md#your-learning-path), eller studer
[klienter for direkte leverandørtilgang](../03-llm-client/README.md) for modellintegrasjon.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->