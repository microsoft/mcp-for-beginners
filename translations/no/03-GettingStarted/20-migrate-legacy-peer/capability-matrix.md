# Kompetansematrise: hva hvert språk beviser

Denne leksjonen retter seg mot [MCP-spesifikasjonen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Denne siden viser hvilke `2026-07-28` atferder dette kurset beviser i hvert
språk, og hvordan. Hver celle er én av disse:

- **Testet**: en test i eksempel-CI-en utøver atferden og feiler av
  riktig grunn. Cellen navngir testen.
- **Forventet ikke støttet**: den fastlåste SDK-en tilbyr ikke funksjonen. Dette er en
  kjent begrensning, ikke en feil.
- **Ikke implementert**: kurset har ikke noe eksempel for dette paret. Cellen oppgir
  årsaken.
- **IKKE VERIFISERT**: det finnes et eksempel eller kodeutdrag, men ingen test i dette repositoriet
  kjører atferden. Cellen oppgir årsaken.

Go er kun en referansekolonne. Kurset har ikke noe Go-spor, så ingen Go-celle er
vurdert. Se [referansenotatene for Go og Ruby](cards/reference-go-ruby.md).

Sist kontrollert 2026-12-05 mot de fastlåste versjonene i [AGENTS.md](../../AGENTS.md):
Python `mcp` 2.3.0, TypeScript 2.4.0 med Node-adapter 2.1.2, C# 2.4.1, Java
2.2.0 og Rust `rmcp` 3.12.1. Alle «Testet»-celler bestod i en lokal eksempel-CI-
kjøring 2026-12-04 og 2026-12-05.

> [!IMPORTANT]
> Denne matrisen lover ikke noe for hver celle. Java 2.2.0s moderne API har ikke støtte for Tasks,
> to vertsbaserte Foundry-endepunkter attesterer ikke en wire-revisjon, og
> kurset har ingen Go-modul. Grunnlinjen for denne siden skal bare oppdateres mot en stabil MCP-
> revisjon med tag.

## Kjerneprotokoll

| Atferd | Python | TypeScript | C# | Java | Rust | Go (referanse) |
| --- | --- | --- | --- | --- | --- | --- |
| Felles wire-transkripsjon i ni trinn: oppdagelse, `_meta`, `-32022`, `tools/list` som første moderne forespørsel, identitet valgfri | Testet: [`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py) mot `solution/python` | Testet: `npm test` kjører `test_transcript.py` mot `solution/typescript` | Testet: `test_transcript.py` mot `solution/dotnet` | Testet: `test_transcript.py` mot `solution/java` | Testet: `test_transcript.py` mot `solution/rust` | Kun referanse |
| Tilstandsløse håndtak bundet til kalleren på tvers av replikaer (M1) | Testet: [`17 test_protocol.py`](../../../../03-GettingStarted/17-stateless-core/test_protocol.py) `test_http_two_replicas_and_boundaries` | Testet: samme skript gjennom `npm test` | Testet: samme skript mot `solution/dotnet` | Testet: `StatelessServerTest.handleIsBoundToTheCallerAcrossReplicas` | Testet: `tests/wire.rs` `http_gateway_spreads_calls_and_binds_handles_to_callers` | Kun referanse |
| Versjonskontroll per forespørsel over stdio (M2) | Testet: `17 test_protocol.py` | Testet, med en merket omgåelse: SDK 2.4.0 `serveStdio` kontrollerer bare den første forespørselen. Se [TypeScript-kortet](cards/typescript.md#known-issue-sdk-240-stdio-checks-the-version-only-while-opening). | Testet: `17 test_protocol.py` | Testet: `17 test_protocol.py` | Testet: `17 test_protocol.py` | Kun referanse |
| SDK-klienten låser revisjonen (`ProtocolVersion`, nullbar strukturert utdata, kommentert innhold) | Testet: [`test_migration.py`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) `test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` | Testet: [`protocol.test.mjs`](../../../../03-GettingStarted/tests/javascript/protocol.test.mjs) | Testet: [`SdkContractSmoke.cs`](../../../../03-GettingStarted/tests/dotnet/SdkContractSmoke.cs) `ProtocolVersionPinAsync`, `NullableStructuredOutputAsync`, `AnnotatedContentAsync` | IKKE VERIFISERT: Java-kortet viser den moderne klienten, men bare serveren og URL-klienten har tester | Testet: `tests/wire.rs` `stdio_client_discovers_and_completes_the_flow` | Kun referanse |
| Tilbakefall for eldre motpart, vern mot stille nedgradering, ikke støttet versus mislykket (leksjon 3.20) | Testet: [`test_migration.py`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py), 25 tester, inkludert kontroller av eksterne bevis med dato | Testet: [`solution/typescript`](solution/typescript/README.md), 30 `node --test` tilfeller, inkludert en tillatelsesfeil som aldri utløser nedgradering, og en ugyldig `structuredContent` | Testet: [`solution/csharp`](solution/csharp/README.md) `SelfTest.cs`, 7 kontroller; SDK-en går tilbake ved en stdio- `-32010` probe-feil, så laboratorieomslaget avviser den | Testet: [`solution/java`](solution/java/README.md), 19 JUnit-tester på SDK 2.2.0s moderne API; ingen automatisk tilbakegang, så nedgraderingen er et uttrykkelig opt-in-valg og en streng klient feiler tydelig | Testet: [`solution/rust`](solution/rust/README.md), 13 `cargo test` tilfeller; `Discover` avviser `-32010`, `Auto` går tilbake | Kun referanse |
| Samsvar med oppstrømsimplementasjonen, `0.2.0-alpha.12` ved `c37eec8` | Testet: 32 påkrevde SDK-klientsenarioer og negative kontroller for begge roller i [`conformance.yml`](../../../../.github/workflows/conformance.yml). Referanse-fixturen består 37/37 påkrevde serverscenarioer uten en grunnlinje; dette sertifiserer ikke den kanoniske kurvserveren, som beholder 29 kontroller merket `not implemented in lesson scope`. [Én klientharness-mock er uttrykkelig eldre](../../.github/conformance/README.md#sdk-client-and-negative-client) | Ikke implementert: ett kanonisk språk etter design | Ikke implementert: ett kanonisk språk etter design | Ikke implementert: ett kanonisk språk etter design | Ikke implementert: ett kanonisk språk etter design | Kun referanse |

## Samhandlingsmønstre

| Atferd | Python | TypeScript | C# | Java | Rust | Go (referanse) |
| --- | --- | --- | --- | --- | --- | --- |
| MRTR `input_required`, ny forespørsels-ID, ugjennomsiktig bundet tilstand (M7) | Testet: [`18 test_protocol.py`](../../../../03-GettingStarted/18-multi-round-trip/test_protocol.py) | Testet: `npm test` kjører `18 test_protocol.py` | Testet: `18 test_protocol.py` mot `solution/dotnet` | Ikke implementert: Java 3.18-eksempelet er kun en klient i URL-modus | Ikke implementert: ingen Rust 3.18-eksempel; [Rust-kortet](cards/rust.md) navngir de MRTR-bevisste svartypene | Kun referanse |
| Ukjent `resultType` avvist; fravær betyr bare fullført for eldre motparter (M8) | Testet: [`test_result_type.py`](../../../../03-GettingStarted/18-multi-round-trip/solution/python/test_result_type.py) | Ikke implementert | Ikke implementert | Testet: [`parity_check.py`](../../../../03-GettingStarted/18-multi-round-trip/solution/java/parity_check.py) skriver om én `resultType` | Ikke implementert | Kun referanse |
| Elicitering i URL-modus: nøyaktig mål, samtykke, ingen forhåndshenting, nytt forsøk for resultatet (m11) | Testet: [`test_url_mode.py`](../../../../03-GettingStarted/18-multi-round-trip/solution/python/test_url_mode.py) | Ikke implementert | Ikke implementert | Testet (klientparitet): `UrlClientTest` og `parity_check.py` | Ikke implementert | Kun referanse |
| `subscriptions/listen`: bekreftelse, filter, lytt på nytt, ingen avspilling; fremdrift på kallestrømmen (M4, M9) | Testet: [`test_subscriptions.py`](../../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) | Ikke implementert: oppgaven ber om TS eller Python | Ikke implementert | Ikke implementert | Ikke implementert | Kun referanse |
| Privat hurtigbuffer på tvers av autorisasjonskontekster; `listChanged` ugyldiggjøres én gang (m5) | Testet: [`test_caching.py`](../../../../04-PracticalImplementation/samples/python/tests/test_caching.py) | Testet: [`cache.test.ts`](../../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) | Ikke implementert | Ikke implementert | Ikke implementert | Kun referanse |

## Utvidelser

| Atferd | Python | TypeScript | C# | Java | Rust | Go (referanse) |
| --- | --- | --- | --- | --- | --- | --- |
| MCP-apper (Stabil) med tekstbasert reserve | Ikke implementert | Testet: [`server.test.mjs`](../../../../03-GettingStarted/15-mcp-apps/code/typescript/my-app/server.test.mjs) | Ikke implementert | Ikke implementert | Ikke implementert | Kun referanse |
| Tasks (Beta): opt-in, avspørring, `tasks/update`, avbryt, kallertilknytning, omstart (M6) | Testet: [`test_tasks.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py) | Ikke implementert | Testet: [`SelfTest.cs`](../../../../05-AdvancedTopics/mcp-tasks/solution/csharp/SelfTest.cs) med `ModelContextProtocol.Extensions.Tasks` | Forventet ikke støttet: Java SDK 2.2.0s moderne API har ikke støtte for Tasks | Ikke implementert | Kun referanse |
| Forhandling om utvidelser med og uten utvidelsen (m1) | Testet: `test_tasks.py` `test_without_opt_in_same_call_returns_complete_result_and_creates_no_task`; [`test_events.py`](../../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/test_events.py) `test_core_is_unchanged_when_the_extension_is_not_offered` | Ikke implementert | Testet: `SelfTest.cs` | Forventet ikke støttet: ingen Java-utvidelse utøver | Ikke implementert | Kun referanse |
| Hendelser (Beta) valgfri | Testet: `test_events.py` | Ikke implementert | Ikke implementert | Ikke implementert | Ikke implementert | Kun referanse |
| Enterprise-Managed Authorization og klientlegitimasjon (Stabil) | Testet: [`test_enterprise_auth.py`](../../../../05-AdvancedTopics/mcp-enterprise-auth/solution/python/test_enterprise_auth.py) | Testet: [`enterprise-auth.test.ts`](../../../../05-AdvancedTopics/mcp-enterprise-auth/solution/typescript/test/enterprise-auth.test.ts), kun kjerneavtalen | Ikke implementert | Ikke implementert | Ikke implementert | Kun referanse |

## Transport, gateway og autorisasjon

| Atferd | Python | TypeScript | C# | Java | Rust | Go (referanse) |
| --- | --- | --- | --- | --- | --- | --- |
| `Mcp-Method`, `Mcp-Name`, `Mcp-Param-*` samsvarer med brødteksten; `400` med `-32020` (m4) | Testet: [`test_gateway.py`](../../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py) | Testet: [`gateway.test.ts`](../../../../05-AdvancedTopics/mcp-gateway-policy/solution/typescript/test/gateway.test.ts) | Ikke implementert | Ikke implementert | Ikke implementert | Kun referanse |
| Projiserte headere gir aldri autorisasjon; omfangsavslag og trinnvis autorisering | Testet: `test_gateway.py` | Testet: `gateway.test.ts` | Ikke implementert | Ikke implementert | Ikke implementert | Kun referanse |
| W3C-sporingskontekst gjennom hoppet (m2) | Testet: `test_gateway.py`; [`test_two_replicas.py`](../../../../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python/test_two_replicas.py) | Testet: `gateway.test.ts` | Ikke implementert | Ikke implementert | Ikke implementert | Kun referanse |
| RFC 9207 `iss` kontroll før tokenforespørselen (m7) | Testet: `test_gateway.py` trinnvise autoriseringstester; `test_enterprise_auth.py` | Testet: [`flow.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/flow.test.ts); `enterprise-auth.test.ts` `rejects an iss mismatch before any token request` | Ikke implementert | Ikke implementert | Ikke implementert | Kun referanse |
| CIMD først, DCR som kompatibilitetsreserve (D4, m8) | Testet: `test_enterprise_auth.py` registreringstester | Testet: [`registration.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/registration.test.ts), [`dcr.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/dcr.test.ts) | Ikke implementert | Ikke implementert | Ikke implementert | Kun referanse |

## Eksterne observasjoner

Den **2026-12-05 kl. 01:47 UTC**, Python `mcp==2.3.0` observerte det offentlige Microsoft
Learn-endepunktet. De [daterte opptakene og gjenskapingen](remote-observations/README.md)
skiller en mislykket moderne probe fra en uttrykkelig valgt eldre tilkobling.

| Ekstern atferd | Bevis og status |
| --- | --- |
| Juli `server/discover` | Observert ikke støttet: HTTP 200 inneholdt `-32601`. Den strenge klienten avviste en nedgradering; støtte i juli ble ikke fastslått. |
| Eldre initialisering og katalogoppføring | Observert: en separat tilkobling forhandlet fram **2025-06-18** og listet opp tre offentlige verktøy. Ingen verktøy ble kalt. |
| Autorisasjon, abonnementer, utvidelser og verktøyutførelse | IKKE VERIFISERT: bare metadata; annonserte funksjoner ble ikke utøvd. |
| Vertsbaserte Foundry Toolbox-endepunkter | IKKE VERIFISERT: ingen prosjektendepunkt eller legitimasjon ble brukt. [3.16](../16-foundry-toolbox/README.md) og [5.x Foundry Toolbox](../../05-AdvancedTopics/mcp-foundry-toolbox/README.md) beholder forbeholdene sine; klientene bruker lokale fixturer i CI. |
| Inspector, VS Code og andre interaktive verter | IKKE VERIFISERT av denne observasjonen: den bruker Python SDK-klienten, ikke disse vertene. |

De lokale `RemoteObservationTests` kontrollerer disse opptakene uten å kontakte
Microsoft Learn, inkludert en negativ påstand om at ingen av delene beviser juli
støtte. Et vertsbasert endepunkt kan endres uavhengig av SDK-et eller disse
øyeblikksbildene; ikke gjør en observasjon om til en protokollgaranti.

## Slik oppdaterer du denne siden

1. Legg til eller endre en celle bare med en test som eksempel-CI kjører, eller med en angitt
   UBEKREFTET begrunnelse.
2. Registrer datoen og SDK-versjonene du kontrollerte.
3. Hvis et SDK legger til en funksjon som er **Forventet ikke støttet**, endre cellen
   først etter at en test består.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->