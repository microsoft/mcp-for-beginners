# Kompetencematrix: hvad hvert sprog dokumenterer

Denne lektion retter sig mod [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Denne side viser, hvilke MCP `2026-07-28` adfærdsmønstre dette kursus dokumenterer i hvert
sprog, og hvordan. Hver celle er en af følgende:

- **Testet**: en test i eksempel-CI'en afprøver adfærden og fejler af den
  rigtige grund. Cellen angiver testen.
- **Forventes ikke understøttet**: det fastlåste SDK tilbyder ikke funktionen. Det er en
  kendt begrænsning, ikke en fejl.
- **Ikke implementeret**: kurset har intet eksempel for dette par. Cellen angiver
  årsagen.
- **IKKE VERIFICERET**: der findes et eksempel eller et kodestykke, men ingen test i dette lager
  afvikler adfærden. Cellen angiver årsagen.

Go er kun en referencekolonne. Kurset har intet Go-spor, så ingen Go-celle er
vurderet. Se [referencenoterne om Go og Ruby](cards/reference-go-ruby.md).

Sidst kontrolleret 2026-12-05 i forhold til versionerne fastlåst i [AGENTS.md](../../AGENTS.md):
Python `mcp` 2.3.0, TypeScript 2.4.0 med Node-adapter 2.1.2, C# 2.4.1, Java
2.2.0 og Rust `rmcp` 3.12.1. Alle celler markeret "Testet" bestod i en lokal eksempel-CI-
kørsel den 2026-12-04 og 2026-12-05.

> [!IMPORTANT]
> Denne matrix lover ikke, at hver celle er dækket. Java 2.2.0's moderne API understøtter ikke Tasks
> to hostede Foundry-endepunkter attesterer ikke en wire-revision, og
> kurset har intet Go-modul. Genfastlæg kun denne side ud fra en tagget stabil
> MCP-revision.

## Kerneprotokol

| Adfærd | Python | TypeScript | C# | Java | Rust | Go (reference) |
| --- | --- | --- | --- | --- | --- | --- |
| Delt wire-transskript med ni trin: discovery, `_meta`, `-32022`, `tools/list` som den første moderne anmodning, identitet valgfrit | Testet: [`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py) mod `solution/python` | Testet: `npm test` kører `test_transcript.py` mod `solution/typescript` | Testet: `test_transcript.py` mod `solution/dotnet` | Testet: `test_transcript.py` mod `solution/java` | Testet: `test_transcript.py` mod `solution/rust` | Kun reference |
| Tilstandsløse handles bundet til kalderen på tværs af replikaer (M1) | Testet: [`17 test_protocol.py`](../../../../03-GettingStarted/17-stateless-core/test_protocol.py) `test_http_two_replicas_and_boundaries` | Testet: samme script gennem `npm test` | Testet: samme script mod `solution/dotnet` | Testet: `StatelessServerTest.handleIsBoundToTheCallerAcrossReplicas` | Testet: `tests/wire.rs` `http_gateway_spreads_calls_and_binds_handles_to_callers` | Kun reference |
| Versionskontrol for hver anmodning via stdio (M2) | Testet: `17 test_protocol.py` | Testet med en markeret omgåelse: SDK 2.4.0 `serveStdio` kontrollerer kun den første anmodning. Se [TypeScript-kortet](cards/typescript.md#known-issue-sdk-240-stdio-checks-the-version-only-while-opening). | Testet: `17 test_protocol.py` | Testet: `17 test_protocol.py` | Testet: `17 test_protocol.py` | Kun reference |
| SDK-klient fastlåser revisionen (`ProtocolVersion`, null-struktureret output, annoteret indhold) | Testet: [`test_migration.py`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) `test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` | Testet: [`protocol.test.mjs`](../../../../03-GettingStarted/tests/javascript/protocol.test.mjs) | Testet: [`SdkContractSmoke.cs`](../../../../03-GettingStarted/tests/dotnet/SdkContractSmoke.cs) `ProtocolVersionPinAsync`, `NullableStructuredOutputAsync`, `AnnotatedContentAsync` | IKKE VERIFICERET: Java-kortet viser den moderne klient, men kun serveren og URL-klienten har tests | Testet: `tests/wire.rs` `stdio_client_discovers_and_completes_the_flow` | Kun reference |
| Tilbagefald for gammel peer, værn mod lydløs nedgradering, ikke understøttet versus mislykket (lektion 3.20) | Testet: [`test_migration.py`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py), 25 tests, herunder kontroller af dateret fjern-evidens | Testet: [`solution/typescript`](solution/typescript/README.md), 30 `node --test` tilfælde, herunder en tilladelsesfejl, der aldrig udløser nedgradering, og en ugyldig `structuredContent` | Testet: [`solution/csharp`](solution/csharp/README.md) `SelfTest.cs`, 7 kontroller; SDK'et falder tilbage ved en stdio- `-32010` probe-fejl, så laboratoriets wrapper afviser det | Testet: [`solution/java`](solution/java/README.md), 19 JUnit-tests af SDK 2.2.0's moderne API; intet automatisk tilbagefald, så nedgraderingen kræver udtrykkeligt tilvalg, og en streng klient melder tydeligt fejl | Testet: [`solution/rust`](solution/rust/README.md), 13 `cargo test` tilfælde; `Discover` afviser `-32010`, `Auto` falder tilbage | Kun reference |
| Opstrøms-konformitet, `0.2.0-alpha.12` ved `c37eec8` | Testet: 32 påkrævede SDK-klientscenarier og negative kontroller for begge roller i [`conformance.yml`](../../../../.github/workflows/conformance.yml). Referencefixturen består 37/37 påkrævede serverscenarier uden en baseline; dette certificerer ikke den kanoniske basket-server, som fortsat har 29 kontroller markeret `not implemented in lesson scope`. [Én mock i klientharnessen er udtrykkeligt ældre](../../.github/conformance/README.md#sdk-client-and-negative-client) | Ikke implementeret: ét kanonisk sprog efter design | Ikke implementeret: ét kanonisk sprog efter design | Ikke implementeret: ét kanonisk sprog efter design | Ikke implementeret: ét kanonisk sprog efter design | Kun reference |

## Interaktionsmønstre

| Adfærd | Python | TypeScript | C# | Java | Rust | Go (reference) |
| --- | --- | --- | --- | --- | --- | --- |
| MRTR `input_required`, nyt anmodnings-ID, uigennemsigtig bundet tilstand (M7) | Testet: [`18 test_protocol.py`](../../../../03-GettingStarted/18-multi-round-trip/test_protocol.py) | Testet: `npm test` kører `18 test_protocol.py` | Testet: `18 test_protocol.py` mod `solution/dotnet` | Ikke implementeret: Java 3.18-eksemplet er kun en klient i URL-tilstand | Ikke implementeret: intet Rust 3.18-eksempel; [Rust-kortet](cards/rust.md) angiver de MRTR-bevidste svartyp­er | Kun reference |
| Ukendt `resultType` afvises; fravær betyder kun fuldført for ældre peers (M8) | Testet: [`test_result_type.py`](../../../../03-GettingStarted/18-multi-round-trip/solution/python/test_result_type.py) | Ikke implementeret | Ikke implementeret | Testet: [`parity_check.py`](../../../../03-GettingStarted/18-multi-round-trip/solution/java/parity_check.py) omskriver én `resultType` | Ikke implementeret | Kun reference |
| Fremkaldelse i URL-tilstand: præcis destination, samtykke, ingen forhåndshentning, nyt forsøg for at få resultatet (m11) | Testet: [`test_url_mode.py`](../../../../03-GettingStarted/18-multi-round-trip/solution/python/test_url_mode.py) | Ikke implementeret | Ikke implementeret | Testet (klientparitet): `UrlClientTest` og `parity_check.py` | Ikke implementeret | Kun reference |
| `subscriptions/listen`: kvittering, filter, genlytning, ingen genafspilning; fremdrift på kaldets stream (M4, M9) | Testet: [`test_subscriptions.py`](../../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) | Ikke implementeret: opgaven beder om TS eller Python | Ikke implementeret | Ikke implementeret | Ikke implementeret | Kun reference |
| Privat cache på tværs af autorisationskontekster; `listChanged` ugyldiggøres én gang (m5) | Testet: [`test_caching.py`](../../../../04-PracticalImplementation/samples/python/tests/test_caching.py) | Testet: [`cache.test.ts`](../../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) | Ikke implementeret | Ikke implementeret | Ikke implementeret | Kun reference |

## Udvidelser

| Adfærd | Python | TypeScript | C# | Java | Rust | Go (reference) |
| --- | --- | --- | --- | --- | --- | --- |
| MCP Apps (Stabil) med tekstbaseret reserve | Ikke implementeret | Testet: [`server.test.mjs`](../../../../03-GettingStarted/15-mcp-apps/code/typescript/my-app/server.test.mjs) | Ikke implementeret | Ikke implementeret | Ikke implementeret | Kun reference |
| Tasks (Beta): tilvalg, afstemning, `tasks/update`, annullering, binding til kalder, genstart (M6) | Testet: [`test_tasks.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py) | Ikke implementeret | Testet: [`SelfTest.cs`](../../../../05-AdvancedTopics/mcp-tasks/solution/csharp/SelfTest.cs) med `ModelContextProtocol.Extensions.Tasks` | Forventes ikke understøttet: Java SDK 2.2.0's moderne API understøtter ikke Tasks | Ikke implementeret | Kun reference |
| Forhandling af udvidelser med og uden udvidelsen (m1) | Testet: `test_tasks.py` `test_without_opt_in_same_call_returns_complete_result_and_creates_no_task`; [`test_events.py`](../../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/test_events.py) `test_core_is_unchanged_when_the_extension_is_not_offered` | Ikke implementeret | Testet: `SelfTest.cs` | Forventes ikke understøttet: ingen Java-udvidelse afprøver | Ikke implementeret | Kun reference |
| Hændelser (Beta) valgfrit | Testet: `test_events.py` | Ikke implementeret | Ikke implementeret | Ikke implementeret | Ikke implementeret | Kun reference |
| Enterprise-administreret autorisation og klientlegitimationsoplysninger (Stabil) | Testet: [`test_enterprise_auth.py`](../../../../05-AdvancedTopics/mcp-enterprise-auth/solution/python/test_enterprise_auth.py) | Testet: [`enterprise-auth.test.ts`](../../../../05-AdvancedTopics/mcp-enterprise-auth/solution/typescript/test/enterprise-auth.test.ts), kun kernekontrakten | Ikke implementeret | Ikke implementeret | Ikke implementeret | Kun reference |

## Transport, gateway og autorisation

| Adfærd | Python | TypeScript | C# | Java | Rust | Go (reference) |
| --- | --- | --- | --- | --- | --- | --- |
| `Mcp-Method`, `Mcp-Name`, `Mcp-Param-*` matcher indholdet; `400` med `-32020` (m4) | Testet: [`test_gateway.py`](../../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py) | Testet: [`gateway.test.ts`](../../../../05-AdvancedTopics/mcp-gateway-policy/solution/typescript/test/gateway.test.ts) | Ikke implementeret | Ikke implementeret | Ikke implementeret | Kun reference |
| Projicerede headere giver aldrig autorisation; afvisning af scope og step-up | Testet: `test_gateway.py` | Testet: `gateway.test.ts` | Ikke implementeret | Ikke implementeret | Ikke implementeret | Kun reference |
| W3C-tracekontekst gennem hop'et (m2) | Testet: `test_gateway.py`; [`test_two_replicas.py`](../../../../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python/test_two_replicas.py) | Testet: `gateway.test.ts` | Ikke implementeret | Ikke implementeret | Ikke implementeret | Kun reference |
| RFC 9207 `iss` kontrol før tokenanmodningen (m7) | Testet: `test_gateway.py` step-up-tests; `test_enterprise_auth.py` | Testet: [`flow.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/flow.test.ts); `enterprise-auth.test.ts` `rejects an iss mismatch before any token request` | Ikke implementeret | Ikke implementeret | Ikke implementeret | Kun reference |
| CIMD først, DCR som kompatibilitetsreserve (D4, m8) | Testet: `test_enterprise_auth.py` registreringstests | Testet: [`registration.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/registration.test.ts), [`dcr.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/dcr.test.ts) | Ikke implementeret | Ikke implementeret | Ikke implementeret | Kun reference |

## Fjernobservationer

Den **2026-12-05 kl. 01:47 UTC**, Python `mcp==2.3.0` observerede det offentlige Microsoft
Learn-endepunkt. De [daterede registreringer og reproduktion](remote-observations/README.md)
adskiller en mislykket moderne probe fra en udtrykkeligt valgt ældre forbindelse.

| Fjernadfærd | Evidens og status |
| --- | --- |
| Juli `server/discover` | Observeret ikke understøttet: HTTP 200 indeholdt `-32601`. Den strenge klient afviste en nedgradering; understøttelse i juli blev ikke fastslået. |
| Ældre initialisering og katalogvisning | Observeret: en separat forbindelse forhandlede **2025-06-18** og viste tre offentlige værktøjer. Intet værktøj blev kaldt. |
| Autorisation, abonnementer, udvidelser og værktøjsafvikling | IKKE VERIFICERET: kun metadata; annoncerede funktioner blev ikke afprøvet. |
| Hostede Foundry Toolbox-endepunkter | IKKE VERIFICERET: intet projekts endepunkt eller legitimationsoplysninger blev brugt. [3.16](../16-foundry-toolbox/README.md) og [5.x Foundry toolbox](../../05-AdvancedTopics/mcp-foundry-toolbox/README.md) beholder deres forbehold; deres klienter bruger lokale fixtures i CI. |
| Inspector, VS Code og andre interaktive værter | IKKE VERIFICERET ved denne observation: den bruger Python SDK-klienten, ikke disse værter. |

Den lokale `RemoteObservationTests` kontrollerer disse registreringer uden at kontakte
Microsoft Learn, herunder en negativ påstand om, at hverken beviser juli
understøttelse. Et hostet endpoint kan ændres uafhængigt af dets SDK eller disse
øjebliksbilleder; gør ikke en observation til en protokolgaranti.

## Sådan opdaterer du denne side

1. Tilføj eller ændr kun en celle med en test, som eksempel-CI kører, eller med en angivet
   IKKE VERIFICERET-begrundelse.
2. Notér datoen og de SDK-versioner, du kontrollerede.
3. Hvis et SDK tilføjer en funktion, der var **Forventet ikke understøttet**, ændres cellen
   først, når en test består.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->