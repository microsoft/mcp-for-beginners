# Brief om produktionsgab: implementeringsrapport

Denne lektion retter sig mod [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Rapportdato:** 2026-12-05.
**Brief:** »MCP for begyndere: hvor det nuværende kursus ikke når hele vejen til produktion«,
auditeret `063e064` mod den stabile revision 2026-07-28.
**Grenens udgangspunkt:** `063e06425d9eebc2074ab2c85810ecd13ea32140`.
**Omfang:** Engelske kilder i modulerne 00–12, roddokumenter og CI. Ingen fil under
`translations/` eller `translated_images/` blev redigeret.

> [!NOTE]
> Denne rapport erstatter udsagnene om åbne mangler i
> [migrationsoversigten fra 2026-07-28](mcp-2026-07-28-migration.md) på de punkter, hvor de to
> er uenige. Oversigten er uændret og opbevares som dateret revisionshistorik.

## Sådan læses resultaterne

**Den manglende klient-/server-gate er nu implementeret.** Afstemning af planen
den 5. december viste, at den oprindelige gate kun testede servere. Opfølgningen
tilføjer alle 32 påkrævede upstream-klientsituationer og en negativ klient med
bevaret evidens. De 36 matrixrækker er OK efter undervisnings-/fixturets
kriterier nedenfor, ikke en certificering af produktionsparathed. Fem kanoniske
serverfejl blev rettet; **29 er fortsat eksplicit markeret som ikke
implementeret inden for lektionens omfang**.

- **Testet** betyder, at en indtjekket test afprøver adfærden og bestod i det
  nedenfor beskrevne miljø.
- **Undervist** betyder, at en lektion forklarer reglen, men at ingen kursuseksempel har en
  eksekverbar overflade for den. Årsagen er angivet.
- **UBEKRÆFTET** betyder en kontrol, der ikke blev kørt, med angivelse af årsagen.
- En OK-status i manglermatricen betyder, at briefens anbefalede handling blev
  udført, og at dens fixture eller test bestod. Det certificerer ikke enhver
  implementering i kurset.

## Miljø

| Værktøj | Anvendt version | Mål for repository |
| --- | --- | --- |
| Python | 3.13.14 | 3.13.17 (ikke tilgængelig på buildmaskinen; UBEKRÆFTET for den præcise patch) |
| `mcp` (Python SDK) | 2.3.0 | 2.3.0 |
| pytest | 9.2.0 | 9.2.0 |
| Node.js | 26.14.0 | 26.14.0 |
| .NET SDK | 10.0.404 | 10.0.404 |
| `ModelContextProtocol` (C#) | 2.4.1 | 2.4.1 |
| Java (Temurin) / Maven | 25.0.5.1 / 3.9.11 | 25.0.5.1+2 |
| Rust (`rustc`, `cargo`) / `rmcp` | 1.100.1 / 3.12.1 | 1.100.1 / 3.12.1 |
| Upstream-konformitet | `@modelcontextprotocol/conformance@0.2.0-alpha.12` ved `c37eec8` | Se [konformitets-pinning](#open-decisions-and-defaults) |

Alle lokale kørsler blev udført på Windows 11. Pakkeinstallationer brugte et internt spejl, så
installation fra offentlige npm eller PyPI er UBEKRÆFTET.

Det lokale miljø ovenfor er adskilt fra de
[observerede GitHub Actions-kørsler](#observed-github-actions). De
[daterede fjernobservationer](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md)
brugte den samme Python-klient uden legitimationsoplysninger eller værktøjskald.

## Gengivelse af afsnit 10

| Kommando | Resultat |
| --- | --- |
| `python ./03-GettingStarted/17-stateless-core/test_protocol.py -- python ./03-GettingStarted/17-stateless-core/solution/python/server.py` | 5 tests OK, herunder accept af localhost/127.0.0.1 Origin og afvisning af ekstern Origin |
| `python ./03-GettingStarted/18-multi-round-trip/test_protocol.py -- python ./03-GettingStarted/18-multi-round-trip/solution/python/server.py` | 5 tests OK |
| `python -m pytest -q -p no:cacheprovider ./03-GettingStarted/samples/python/test_calculator.py ./03-GettingStarted/tests/python/test_mrtr.py` | 8 bestået |
| `python -m pytest -q -p no:cacheprovider ./03-GettingStarted/tests/python/test_protocol.py` | 18 bestået |
| `python -m pytest -q -p no:cacheprovider ./06-CommunityContributions/samples/python/test_csv_server.py` | 6 bestået |

Alle fem kommandoer blev kørt igen den 5. december efter ændringerne af fjernobservationerne.
Efter ændringen for loopback-Origin blev 3.17-protokoltestene og begge upstream-
serverkørsler kørt igen: lektionsserveren har 29 kendte, 0 uventede og 0 forældede
baselinekontroller, og reference-fixturen består alle 37 påkrævede scenarier
uden en baseline. Den udvidede migrationssuite bestod desuden **25 tests,
21 undertests**; dens fem observationstests bruger kun loopback eller fastfrosne rammer.

3.18 HTTP-parathedskontrollen får ikke længere timeout ved en kold første kørsel. Rettelsen
findes i [`readiness.py`](../../../03-GettingStarted/18-multi-round-trip/readiness.py);
ingen assertion blev svækket.

### Eksempel på CI- og sprogsuiter

Eksempelkørslen er [`samples_ci.py`](../../../.github/scripts/samples_ci.py), drevet
af [`samples.json`](../../../.github/samples.json). Dens egne enhedstests består (55 OK,
herunder valg af den offline migrationssuite, når en fjernoptagelse ændres).
Dette er resultater for hver suite, ikke en beståelsesprocent for hele kurset.

| Økosystem | Resultat | Ikke kørt og hvorfor |
| --- | --- | --- |
| npm (TypeScript) | Bestået | Ingen |
| pip (Python) | Bestået | `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit` UBEKRÆFTET (kræver AI Toolkit-værten). Testkommandoen for modul 05 består (33 bestået), men CI-installationen er UBEKRÆFTET, fordi spejlet er bagefter `openai==3.61.0`, en upstream Dependabot-pinning |
| NuGet (.NET) | Bestået | Ingen |
| Maven (Java) | Bestået | Ingen |
| Cargo (Rust) | Bestået | `03-llm-client` og `06-http-streaming` HTTP-serveren kræver en C-kompilator til `ring`/`aws-lc-sys`; UBEKRÆFTET på denne maskine |
| Upstream-konformitet | Opfølgende lokale kørsler: 32 påkrævede klientsituationer består (402 kontroller); 37 påkrævede fixture-serverscenarier består; begge negative kontroller fejler præcis som forventet; den kanoniske server har 29 kendte, 0 uventede og 0 forældede fejl | Tidligere GitHub Actions-kørsler ved `def2bac38` dækkede kun servere og 34 kanoniske fejl; de dokumenterer ikke opfølgningen |

En almindelig `pytest` i `05-AdvancedTopics` brugte tidligere rekursivt til at indsamle labmapperne
, hvor `client.py` og `server.py` navne kolliderer.
[`05-AdvancedTopics/pytest.ini`](../../../05-AdvancedTopics/pytest.ini) begrænser det nu
til modulsuiten, så det stemmer overens med CI-kommandoen. Labs har deres egne
`unittest` kommandoer.

### Observerede GitHub Actions-kørsler

Den [konformitetskørsel](https://github.com/microsoft/mcp-for-beginners/actions/runs/47464520711)
blev gennemført uden fejl den **2026-12-05 kl. 01:58:02 UTC** for
`def2bac38bfe60a1c4e59e6d28f708eaef134846`. Logfilerne viser:

- Kanonisk server: 34 kendte fejl i baseline, 0 uventede, 0 forældede.
- Fixture-server: ingen fejlede påkrævede kontroller.
- Negativ fixture: afslutningskode 1 på præcis de tre forventede versionskontroller.

Den [eksempel-CI-kørsel](https://github.com/microsoft/mcp-for-beginners/actions/runs/47464520813)
for samme revision blev gennemført uden fejl den **2026-12-05 kl. 02:08:12 UTC**:
alle **58 jobs** bestod (udvælgelse plus 57 eksempeljobs). Dette omfatter
TypeScript-auth-tests, wire-drivere, Python-/.NET-kontrakter og Java-/Rust-suiter.
Workflowet kørte på `ubuntu-24.04`; de fem sprogjobs for lektion 3.20, herunder
de nye offline fjernobservationstests, bestod. Dette er workflow-jobresultater,
ikke en beståelsesprocent for testtilfælde i hele kurset.

Disse kørsler erstatter den tidligere evidens ved `da9ffd081`, herunder rapportens
tidligere forbehold om afventende Linux-verifikation. De dokumenterer kun den angivne revision;
hverken et job i kø eller en bestået tidligere revision certificerer en nyere commit.

### Opfølgning på konformitet, 5. december

Den nye [klient-gate](../.github/conformance/README.md#sdk-client-and-negative-client)
har ingen fejlsbaseline. Alle 32 påkrævede scenarier består, herunder
tilfælde med negativ issuer, scope-opgradering, metadata, spejling af headers og MRTR.
Syv yderligere informationsscenarier er eksplicit ikke understøttet af denne
driver, og deres upstream-fejl er bevaret separat.

Klienten med manglende metadata fejler kun
`request-metadata:sep-2575-client-populates-meta`. Syv runner-tests dækker
manglende resultater, uventede beståelser og forkerte fejl. To tests mod en rigtig gateway
dækker den rettede abonnementsstrøm og identitetsmetadata. Alle fem kommandoer i §10
bevarer deres registrerede beståelsestal efter ændringerne.

Den kanoniske baseline blev reduceret fra 34 til 29 efter rettelse af bufferlagrede lytte-
svar, tilføjelse af replika-versionsmetadata og tilladelse af Origins kun fra loopback
i HTTP-sprogporteringerne i 3.17.
Hver resterende post er mærket `not implemented in lesson scope`; de
to-værktøjers kurveeksempel viser ikke disse upstream-fixturefunktioner.
Separat består den fulde reference-fixture alle 37 påkrævede serverscenarier
uden en baseline. Fixture-resultatet certificerer ikke lektionseksemplet.

Den fastlåste `json-schema-ref-no-deref` klientmock kræver en eksplicit
valgt ældre livscyklus. Dens beståelse dokumenterer sikker `$ref` håndtering, ikke understøttelse af julis wire-protokol
. Driveren registrerer denne undtagelse sammen med de øvrige wire-oplysninger.

## Opdateret manglermatrix

Hver række bevarer briefens formulering for området. Linjenumrene i briefen henviser
til den auditerede commit.

| Specifikationsområde | Før | Nu | Evidens | Resterende forhold eller blokering |
| --- | --- | --- | --- | --- |
| Moderne request-envelope og versionsfejl | OK | OK | Kommenteret envelope i [første server](../03-GettingStarted/01-first-server/README.md); [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) kontroller `-32022` med `supported`/`requested` | Ingen |
| Skal klienten først finde serveren? | FORKERT | OK | [Inspektøren](../03-GettingStarted/13-mcp-inspector/README.md) siger nu »denne klient finder først serveren« og viser to gyldige første requests; [`test_transcript.py`](../../../03-GettingStarted/17-stateless-core/test_transcript.py) sender `tools/list` som den første moderne request i fem sprog | Ingen |
| Identitetsfelter kontra autentificering | INKONSISTENT | OK | [Sikkerhed](../02-Security/README.md) og [Grundlæggende begreber](../01-CoreConcepts/README.md) er enige: identitet er en SHOULD og en konvention i eksemplerne. [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py) `test_identity_comes_from_token_not_client_info_or_headers` | Ingen |
| Stdio-kompatibilitet og fallback | OVERFLADISK | OK | Fastfrosne peers i [lektion 3.20](../03-GettingStarted/20-migrate-legacy-peer/README.md); [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) (25 tests, herunder sikkerhedsforanstaltninger for fjernobservation) samt TypeScript-, C-#, Rust- og Java-porteringer. Tilladelsesfejl holdes adskilt fra fallback | Fjernobservationer certificerer ikke understøttelse af den hostede juli-version |
| Ingen sessioner; handles udstedt af serveren | OK | OK | Formuleringen »claim ticket« i [3.17](../03-GettingStarted/17-stateless-core/README.md); caller A's handle afvises for caller B i [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) | Ingen |
| Påkrævede HTTP-headere og forældet GET | OK | OK | Negative headertilfælde genbrugt i [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py), herunder `test_tools_list_without_mcp_name_passes` | Ingen |
| Spejling af brugerdefinerede parametre og gateway-politik | OVERFLADISK | OK | [Gateway-lab](../05-AdvancedTopics/mcp-gateway-policy/README.md): annotering uden hemmeligheder `region`, gyldig/ugyldige annoteringer, uoverensstemmelse i body; Python (44 tests) og [TypeScript](../../../05-AdvancedTopics/mcp-gateway-policy/solution/typescript/test/gateway.test.ts) (27) | Den valgfri APIM-politik anvendes ikke på en live-gateway (UBEKRÆFTET; ingen betalte ressourcer) |
| Mistede SSE-svar, gentagelser | OVERFLADISK | OK | Gateway-tests for mistede svar (et nyt request-ID gentager ikke skrivningen); [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py); [realtidsspor](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | Realtidsspor bruger transport i hukommelsen |
| Abonnementer kontra request-notifikationer | OVERFLADISK | OK | [Lektion 3.19](../03-GettingStarted/19-subscriptions/README.md): bekræftelse, filter, abonnements-ID, afbryd og lyt igen, `test_graceful_close_then_relisten_and_refetch`; [wire-optager](../../../03-GettingStarted/19-subscriptions/solution/python/wire_recorder.py) | kun Python |
| Cachefelter og stabil værktøjsrækkefølge | OK | OK | 3.17-kontroller; [`test_tool_design.py`](../../../08-BestPractices/tool-design/solution/python/test_tool_design.py) | Ingen |
| Privat cache, sideinddeling, økonomi ved prompt-cache | OVERFLADISK | OK | [Caching-lab](../04-PracticalImplementation/caching/README.md); [`test_caching.py`](../../../04-PracticalImplementation/samples/python/tests/test_caching.py) (13: kold/varm/udløbne tællinger, forskellige markører, skift af caller, én `listChanged` ugyldiggørelse, MRTR caches aldrig, stabilitet af prompt-præfikset måles separat); [TypeScript-portering](../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) (8) | Stabilitet af prompt-præfikset måles i bytes, ikke i cache-træffere hos udbyderen |
| Ressource- og reserverede fejl | OK | OK | Hurtigreference over fejl i [vejledningen fra 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) dækker `-32021`, gamle servere `-32002` og det reserverede interval | Ingen |
| Fjernede metoder og forældet logning | OK | OK | Bemærkning om logniveau på referencekortet; `ping` og `logging/setLevel` returnering `404` med `-32601` i [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) | Ingen |
| Sporingspropagering over MCP-hop | OVERFLADISK | OK | W3C `traceparent`/`tracestate`/`baggage` påstande i gateway-testene; korrelerede spor på tværs af to processer i [`test_two_replicas.py`](../../../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python/test_two_replicas.py) | Ingen eksportørbackend køres |
| MRTR og `resultType` | OK | OK | [`test_result_type.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_result_type.py) afviser en ukendt værdi og begrænser "fraværende betyder fuldstændig" til tidligere peers | Ingen |
| URL-tilstandsbaseret elicitering | OVERFLADISK | OK | [`test_url_mode.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_url_mode.py) (22): præcis destination, samtykke, ingen forhåndshentning, ingen hemmelighed i frames, gentagelse for resultatet, ingen `elicitation/complete`; Java-paritet [`UrlClientTest`](../../../03-GettingStarted/18-multi-round-trip/solution/java/src/test/java/com/microsoft/mcp/sample/mrtr/UrlClientTest.java) | Ingen browser startes; destinationen er en loopback-fixture |
| Roots/Sampling som kompatibilitetskoncepter | OK | OK | [3.14](../03-GettingStarted/14-sampling/README.md) bevarer sin URL og omdirigering; [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md) lægger ud med eksplicitte argumenter; [5.6](../05-AdvancedTopics/mcp-sampling/README.md) er "Kald en model direkte" | Ingen |
| Generisk forhandling af udvidelser | OVERFLADISK | OK | Samme forespørgsel med og uden udvidelsen i [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py) og [`test_events.py`](../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/test_events.py); EMA-reserveadfærden ved manglende understøttelse | Ingen |
| Politik for udgivelse af udvidelser | FORÆLDET | OK | Experimental, Beta og Stable samt understøttelse i pakke, wireprotokol og vært i [vejledningen fra 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | Ingen |
| Async Tasks | OVERFLADISK | OK | [Tasks-laboratoriet](../05-AdvancedTopics/mcp-tasks/README.md): tilvalg, øjeblikkelig udførelse kontra opgave, genstart, polling med jitter, `tasks/update`, terminalresultat, annulleringshensigt, forkert kaldende; Python (21 tests) og C# [`SelfTest.cs`](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/SelfTest.cs) | Tasks-specifikation fastlåst til `ext-tasks@cc9aaac`; intet Tasks-laboratorium for TypeScript eller Rust |
| MCP Apps | OK | OK | Sammenligning med vært uden brugergrænseflade i [3.15](../03-GettingStarted/15-mcp-apps/README.md) | Ingen |
| Administreret virksomhedsautentificering og M2M-udvidelse | MANGLER | OK | [Valgfri øvelse for virksomheder](../05-AdvancedTopics/mcp-enterprise-auth/README.md): syv HTTP-transskriptioner, Python (33 tests) og TypeScript (13); tre særskilte målgrupper, afvisning af forkert målgruppe og reserveadfærd ved manglende understøttelse | Kun lokale udstedere: ægte Entra og Okta, SAML-påstande og fixturets `server/discover` ER IKKE VERIFICERET |
| Skills, Server Cards, Events | MANGLER | OK | [Sammenligningsside](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) med trin og dato; én afgrænset valgfri øvelse i [`mcp-beta-extensions`](../05-AdvancedTopics/mcp-beta-extensions/README.md) (17 tests); kort- og færdighedstjek i [`test_discover_vs_trust.py`](../../../06-CommunityContributions/discover-vs-trust/solution/python/test_discover_vs_trust.py) | Skills testes kun på værtssiden |
| OAuth, ressourcemetadata, CIMD/DCR | OK | OK | Registreringsrækkefølgen angives i [Sikkerhed](../02-Security/README.md); DCR-reservetesten bevares | Ingen |
| Kontrol af RFC 9207-forveksling | OK | OK | Læringsmaterialet linker til `flow.test.ts` tilfældet og navngiver de tre udstedere | Ingen |
| Omfang og trinvis adgang | OVERFLADISK | OK | Forening af scopes, afgrænsede gentagelser, afslag bevarer eksisterende adgang: gateway-tests af trinvis adgang | Intet PKCE-browserflow (IKKE VERIFICERET) |
| Opdateringstokener og stibaseret opdagelse af udsteder | OVERFLADISK | OK | Stibaseret rækkefølge for opdagelse af udsteder og et afvist opdateringstoken i virksomhedstestene; ingen af delene udvider adgangen | Ingen |
| Tokenvideregivelse, stedfortræder, SSRF, kapring af handle | OK | OK | "Kapring af state-handle" for moderne endepunkter i [Sikkerhed](../02-Security/README.md) | Ingen |
| Værktøjsforgiftning, injiceret værktøjsoutput, forsyningskæde | OVERFLADISK | OK | Offline-gate i [opdagelse kontra tillid](../06-CommunityContributions/discover-vs-trust/README.md): ændret beskrivelse kræver ny godkendelse, output forbliver data; kontroller af værktøjsdesign | Ingen |
| Register/opdagelse/publicering | OVERFLADISK | OK | Lokal `server.json` valideret mod et fastlåst skema; pakkeidentitet og navneområde afstemt; ingen offentlig indsendelse | Ingen |
| Inspector, kontrakter og regression | OVERFLADISK | OK | [`conformance.yml`](../../../.github/workflows/conformance.yml) omfatter nu 32 påkrævede scenarier for SDK-klienter og 37 påkrævede scenarier for fixture-servere, bevarede wire-protokolposter og negative kontroller med præcise fejl for begge roller; [opfølgningsresultater](#conformance-follow-up-december-5) | Den kanoniske server bevarer 29 kontroller mærket `not implemented in lesson scope`; fixturets fejlfri resultat certificerer den ikke. Én upstream-klientmock er udtrykkeligt forældet; syv informative scenarier understøttes ikke af denne driver. Inspector 2.17.0 er fortsat IKKE VERIFICERET |
| Skalering, serverløs drift og omkostninger/forsinkelse | OVERFLADISK | OK | [Laboratorium med to replikaer](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md): separate processer, delt lager, genbrugt replika, forsinkelse og korrelerede spor (7 tests) | ACA-udrulningen er en valgfri øvelse og er ikke kørt (IKKE VERIFICERET; betaling) |
| Værktøjsdesign og strukturerede resultater | OVERFLADISK | OK | [Værktøjsdesign](../08-BestPractices/tool-design/README.md) (37 tests): array- og skalaroutput, skemafejl, afgrænset sammensætning, kun lokalt `$ref` | Modelværktøjsvalg bruger en deterministisk stub, ikke en aktiv model |
| Tom pagineringsmarkør | OK | OK | Tomme og udeladte markører testes separat i [`test_pagination.py`](../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) | Ingen |
| Migrering på tværs af sprog | INKONSISTENT | OK | Én [fælles wire-protokoltransskription](../../../03-GettingStarted/17-stateless-core/wire-transcript.json); [kort](../../../03-GettingStarted/20-migrate-legacy-peer/cards) pr. sprog; [funktionsmatrix](../03-GettingStarted/20-migrate-legacy-peer/capability-matrix.md) med [daterede Learn-optagelser](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md) og en forventet probe for ikke-understøttede moderne funktioner | Go og Ruby er kun referencenoter; hostede Foundry-revisioner er fortsat IKKE VERIFICERET |
| Bidragydervejledning og evidensens aktualitet | FORÆLDET | OK | [AGENTS.md](../AGENTS.md) bruger 00–12, rækken for C# 2.4.1 og en eksplicit regel for erstattelse | Ingen |

## Dækning af den normative tjekliste

| Tjeklistepunkt | Lektion | Test | Resultat |
| --- | --- | --- | --- |
| M1 Ingen sessioner; handles er ikke autorisation | [3.17](../03-GettingStarted/17-stateless-core/README.md), [Sikkerhed](../02-Security/README.md) | [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) (kaldende B nægtet adgang til kaldende A's handle); [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) | Testet |
| M2 Ingen initialisering; pr. forespørgsel `_meta`; `-32022` | [3.17](../03-GettingStarted/17-stateless-core/README.md), [første server](../03-GettingStarted/01-first-server/README.md) | [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py); [`test_transcript.py`](../../../03-GettingStarted/17-stateless-core/test_transcript.py) | Testet |
| M3 `server/discover`; regler for stdio-probe | [3.20](../03-GettingStarted/20-migrate-legacy-peer/README.md), [3.13](../03-GettingStarted/13-mcp-inspector/README.md) | [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) og porte | Testet |
| M4 `subscriptions/listen` | [3.19](../03-GettingStarted/19-subscriptions/README.md) | [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) | Testet (Python) |
| M5 Ingen `ping`/`logging/setLevel`; pr. forespørgsel `logLevel` | [vejledningen fra 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py); [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py) | Testet |
| M6 Tasks som tilvalg; hent/opdater/annuller | [Tasks-laboratoriet](../05-AdvancedTopics/mcp-tasks/README.md) | [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py); [`SelfTest.cs`](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/SelfTest.cs) | Testet |
| M7 MRTR `input_required`, nyt ID, uigennemsigtig bundet tilstand | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_protocol.py`](../../../03-GettingStarted/18-multi-round-trip/test_protocol.py); [`test_mrtr.py`](../../../03-GettingStarted/tests/python/test_mrtr.py) | Testet |
| M8 `resultType`; ukendt afvises; fraværende kun for ældre peers | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_result_type.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_result_type.py) | Testet |
| M9 Ingen SSE-genoptagelse; nyt ID; replay-sikkerhed på appniveau | [Gateway-laboratoriet](../05-AdvancedTopics/mcp-gateway-policy/README.md), [sidevogne](../08-BestPractices/reliability-sidecars/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) | Testet |
| m1 Forhandling af udvidelser | [Tasks-laboratoriet](../05-AdvancedTopics/mcp-tasks/README.md), [Beta-valgfri øvelse](../05-AdvancedTopics/mcp-beta-extensions/README.md) | [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py); [`test_events.py`](../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/test_events.py) | Testet |
| m2 W3C-sporingsnøgler i `_meta` | [Gateway-laboratoriet](../05-AdvancedTopics/mcp-gateway-policy/README.md), [to replikaer](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`test_two_replicas.py`](../../../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python/test_two_replicas.py) | Testet |
| m3 Deterministisk `tools/list` rækkefølge | [3.17](../03-GettingStarted/17-stateless-core/README.md) | [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) | Testet |
| m4 `Mcp-Method`, `Mcp-Name`, `Mcp-Param-*`; `400`/`-32020`; ikke legitimationsoplysninger | [Gateway-laboratoriet](../05-AdvancedTopics/mcp-gateway-policy/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`gateway.test.ts`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/typescript/test/gateway.test.ts) | Testet |
| m5 `ttlMs`/`cacheScope`; private caches; TTL er ikke polling | [Cachelaboratoriet](../04-PracticalImplementation/caching/README.md) | [`test_caching.py`](../../../04-PracticalImplementation/samples/python/tests/test_caching.py); [`cache.test.ts`](../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) | Testet |
| m6 Manglende ressource `-32602`; accepter gammel `-32002` | [vejledningen fra 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py); [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) | `-32602` testet; accept af `-32002` undervises i (ingen fixture for gammel ressourceserver) |
| m7 RFC 9207 `iss` | [Sikkerhed](../02-Security/README.md) | `02-Security/samples/cimd-dcr-auth/test/flow.test.ts`; virksomhedstests | Testet |
| m8 DCR `application_type` | [Sikkerhed](../02-Security/README.md), [virksomhedstransskription 07](../05-AdvancedTopics/mcp-enterprise-auth/transcripts/07-client-registration.md) | `cimd-dcr-auth` DCR-test; [`test_enterprise_auth.py`](../../../05-AdvancedTopics/mcp-enterprise-auth/solution/python/test_enterprise_auth.py) | Testet |
| m9 Legitimationsoplysninger knyttet til udsteder | [Sikkerhed](../02-Security/README.md) | `flow.test.ts`; virksomhedstests i Python og TypeScript | Testet |
| m10 JSON Schema 2020-12; enhver JSON-værdi; intet netværk `$ref`; begrænset komposition | [Værktøjsdesign](../08-BestPractices/tool-design/README.md) | [`test_tool_design.py`](../../../08-BestPractices/tool-design/solution/python/test_tool_design.py); tests af outputskema 3.20 | Testet |
| m11 Nej `elicitation/complete`; URL-tilstand for følsomme input | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_url_mode.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_url_mode.py) | Testet |
| m12 Fejlallokering | [vejledning fra 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | `-32020` gateway, `-32021` opgaver, `-32022` 3.17 | Testet; »aldrig udsende `-32002` eller `-32042`« indlæres |
| D1 Roots, Sampling, protokollogning | [3.14](../03-GettingStarted/14-sampling/README.md), [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md), [5.6](../05-AdvancedTopics/mcp-sampling/README.md) | Testede erstatninger: eksplicit afvisning af handle i `test_advanced.py`; pr. `logLevel` i [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py) | Testede erstatninger; berettigelsesdatoen 2027-07-28 indlæres, men der loves ikke fjernelse |
| D2 Gammel HTTP+SSE | [vejledning fra 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | Ældre bare `404` i `05-AdvancedTopics/tests/conftest.py` | Testet |
| D3 Sampling `includeContext` | [5.6](../05-AdvancedTopics/mcp-sampling/README.md) | Ingen | Indlært: ingen aktuelle eksempler sender Sampling |
| D4 Kun kompatibilitet med DCR | [Sikkerhed](../02-Security/README.md) | DCR-fallbacktest bevaret | Testet |
| PR 2710 numeriske grænser | [vejledning fra 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | Ingen | Indlært: en rettelse af skemageneratoren uden runtime-overflade |
| SEP-2596-livscyklus, SEP-1850-proces | [vejledning fra 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | Ingen | Indlært som proces, ikke som RPC'er |
| SEP-2207-opdateringstokener | [Valgfrit for virksomheder](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | Afvist test af opdateringstoken | Testet |
| SEP-2350-akkumulering af scopes | [Gateway-laboratorium](../05-AdvancedTopics/mcp-gateway-policy/README.md) | Step-up-tests | Testet |
| SEP-2351-rækkefølge for AS-metadata | [Valgfrit for virksomheder](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | Test af issuer med sti | Testet |
| PR 2463 liste = autoriseret sæt, kan være tomt | [vejledning fra 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md), [cachelaboratorium](../04-PracticalImplementation/caching/README.md) | Skift af caller i `test_caching.py` | Indlært; lister pr. caller afprøves, men en tom autoriseret liste gør ikke |
| Sideinddeling: tom cursor, ét scope, jitter/backoff | [Sideinddeling](../04-PracticalImplementation/pagination/README.md) | [`test_pagination.py`](../../../04-PracticalImplementation/samples/python/tests/test_pagination.py); `test_poll_delay_adds_bounded_jitter_and_backs_off_without_a_suggestion` | Testet |
| Annullering og HTTP-indramning | [Protokolfunktioner](../05-AdvancedTopics/mcp-protocol-features/README.md) | `test_http_request_contract_and_boundary` (`404` + `-32601`, `202` tom) | Testet |
| SSE-keep-alives, `X-Accel-Buffering: no` | [Protokolfunktioner](../05-AdvancedTopics/mcp-protocol-features/README.md) | `test_progress_commits_an_unbuffered_sse_response_and_plain_results_stay_json` | Testet |
| stdio-levetid, nedlukning, entydige request-ID'er | [3.18](../03-GettingStarted/18-multi-round-trip/README.md), [realtid](../05-AdvancedTopics/mcp-realtimestreaming/README.md) | tests af lukning af stdin; request-ID-test i [`test_traces.py`](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | Testet |
| Ingen hemmeligheder i formularer; Roots håndhæver ikke; completions begrænset til 100 | [3.18](../03-GettingStarted/18-multi-round-trip/README.md), [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md) | Tests af hemmeligheder i rammer i `test_url_mode.py` | Formularer testet; grænsen på 100 indlæres (intet kursuseksempel implementerer completion) |
| SEP-2484 er en SEP-port | [README for konformitet](../.github/conformance/README.md) | Ingen | Indlært |
| Udvidelse: Apps (Stabil) | [3.15](../03-GettingStarted/15-mcp-apps/README.md) | Eksisterende Apps-værtsprojekt | Indlært med sammenligning med vært uden UI |
| Udvidelse: EMA, Client Credentials (Stabil) | [Valgfrit for virksomheder](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | [`test_enterprise_auth.py`](../../../05-AdvancedTopics/mcp-enterprise-auth/solution/python/test_enterprise_auth.py) | Testet (lokale issuers) |
| Udvidelse: Tasks (Beta) | [Tasks-laboratorium](../05-AdvancedTopics/mcp-tasks/README.md) | `Mcp-Name` er opgave-ID'et; annullering er ikke fuldførelse | Testet |
| Udvidelse: Skills, Server Cards, Events (Beta) | [Sammenligningsside](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) | `test_discover_vs_trust.py`; `test_events.py` | Testet (valgfrit) |
| Udvidelse: Eksperimentel | [Sammenligningsside](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) | Ingen | Indlært: fastlås revisioner, kun valgfrit |

## Oversigt over ændringer

| Kort afsnit | Element | Hvad blev ændret | Filer | Tests | Resultat |
| --- | --- | --- | --- | --- | --- |
| §1, §6.1 | Mangel 1: privat cachelagring | Cacheklient med to principaler; én `listChanged` ugyldiggørelse; MRTR caches aldrig | [`caching/`](../04-PracticalImplementation/caching/README.md) | `test_caching.py` (13), `cache.test.ts` (8) | Bestået |
| §1, §6.2 | Mangel 2: lyt og genopret | Lektion 3.19 med to optagede streams, ny lytning og en operationsnøgle | [`19-subscriptions/`](../03-GettingStarted/19-subscriptions/README.md) | `test_subscriptions.py` (14) | Bestået |
| §1, §6.3 | Mangel 3: vedvarende Tasks | Tasks-laboratorium i Python og C# (Tasks-pakke 2.4.1) | [`mcp-tasks/`](../05-AdvancedTopics/mcp-tasks/README.md) | `test_tasks.py` (21), `SelfTest.cs` | Bestået |
| §1, §6.5 | Mangel 4: gateway | `x-mcp-header` spejling, autentificeret politik, step-up og W3C-sporing | [`mcp-gateway-policy/`](../05-AdvancedTopics/mcp-gateway-policy/README.md) | Python 44, TypeScript 27 | Bestået |
| §1, §6.7 | Mangel 5: migrationsport | Lektion 3.20 med fastfrosne peers på fem sprog | [`20-migrate-legacy-peer/`](../03-GettingStarted/20-migrate-legacy-peer/README.md) | Python 25; TypeScript 30; C# 7; Rust 13; Java 19 | Bestået |
| §2 | SDK-migrationskort | Kort til TypeScript, Python, C#, Rust og Java; Go/Ruby-referencenote; noter om niveauer og værktøjer | [`cards/`](../../../03-GettingStarted/20-migrate-legacy-peer/cards) | Lektion 3.20-testsuiter | Bestået |
| §2, §4 | C# 2.4.1 | Fastlåsninger flyttet fra 2.4.0 efter regressionstests; Tasks-pakke tilføjet | `.csproj` filer under modulerne 03–05 | NuGet-testsuiter | Bestået |
| §3 | Rækker i manglermatricen | Alle 36 rækker er nu OK med resterende noter | Se [manglermatrix](#updated-gap-matrix) | Som angivet | Bestået |
| §4 | 3.18-parathedskontrol | Kontrollen venter på et reelt svar; ingen assertion er svækket | [`readiness.py`](../../../03-GettingStarted/18-multi-round-trip/readiness.py) | kørsel i §10 | Bestået |
| §4 | Paritet mellem Java og Rust | Kun kernefunktioner i Java 3.17/3.18-fixtures og Java 3.20-porten til gamle peers; Rust 3.17 med Discover-udvalget | `17-stateless-core/solution/{java,rust}`, `18-multi-round-trip/solution/java`, `20-migrate-legacy-peer/solution/java` | Maven- og Cargo-testsuiter | Bestået |
| §4 | Forbehold for hostede tjenester | Foundry-sider angiver, at en hostet endpoints revision ikke er attesteret | [`16-foundry-toolbox`](../03-GettingStarted/16-foundry-toolbox/README.md), [`mcp-foundry-toolbox`](../05-AdvancedTopics/mcp-foundry-toolbox/README.md) | Ingen (prosa) | Færdig |
| §5 | 3.14, 5.4, 5.6, 3.2, 3.13 | Gamle navigationsetiketter udfaset, URL'er bevaret; livscyklussætninger omskrevet | README-filer til lektioner | Ingen (prosa) | Færdig |
| §5 | Realtid og sidecars | »Spørg igen senere«, »fortæl mig, når det ændrer sig«, »fortæl mig, hvordan det går« side om side, ét fejlspor for hver | [`traces/`](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | `test_traces.py` (20) | Bestået |
| §6.4 | Samtykke i URL-tilstand | Formular- kontra URL-tilstand, præcis destination, samtykke, ingen forhåndshentning, nyt forsøg for udfald | `18-multi-round-trip/solution/{python,java}` | `test_url_mode.py` (22), `UrlClientTest` | Bestået |
| §6.6 | Discover er ikke tillid | Registry, Server Cards, `server/discover` og `tools/list` sammenlignet; lokal `server.json` | [`discover-vs-trust/`](../06-CommunityContributions/discover-vs-trust/README.md) | `test_discover_vs_trust.py` (37) | Bestået |
| §6.8 | Valgfrit for virksomheder | Brugerdelegering, M2M, EMA ID-JAG, tre målgrupper, fallback | [`mcp-enterprise-auth/`](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | Python 33, TypeScript 13 | Bestået |
| §6.9 | To replikaer | Separate processer, delt lager, genbrugt replika, latenstid og spor | [`two-replicas/`](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | `test_two_replicas.py` (7) | Bestået; ACA IKKE VERIFICERET |
| §3 | Værktøjsdesign | Strukturerede resultater og skemasikkerhed | [`tool-design/`](../08-BestPractices/tool-design/README.md) | `test_tool_design.py` (37) | Bestået |
| §3 | Betaudvidelser | Sammenligning mærket med trin og ét valgfrit Events-emne | [`mcp-beta-extensions/`](../05-AdvancedTopics/mcp-beta-extensions/README.md) | `test_events.py` (17) | Bestået |
| §3, §7 | Konformitetsport | Fastlåste klient- og server-testsuiter; negative kontroller; streaming/identitet/reparation af oprindelse i kanonisk server | [`conformance.yml`](../../../.github/workflows/conformance.yml), [`client.py`](../../../.github/conformance/client.py), [gateway](../../../03-GettingStarted/17-stateless-core/solution/python/server.py) | 32 klientsenarier, 37 fixture-server-scenarier, begge negative kontroller og gateway-regressionstests | Fixture består uden problemer; lektionseksemplet bevarer 29 eksplicit afgrænsede baselinekontroller |
| §7 Senere | Daterede observationer af eksterne tjenester | Registrerede en afvist discovery-kontrol i juli og en uafhængigt valgt ældre forbindelse, der forhandlede 2025-06-18; ingen legitimationsoplysninger eller værktøjskald | [`remote-observations/`](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md), [`observe_learn.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/observe_learn.py) | Fem `RemoteObservationTests` i migrationssuiten med 25 tests; kun lokale peers og bevarede rammer | Bestået; ingen påstand om ekstern understøttelse i juli |
| §8 | Dækning | Hvert tjeklisteelement kortlagt | Se [dækning](#coverage-of-the-normative-checklist) | Som angivet | Færdig |
| §0.7 | Bidragydervejledning | Omfang 00–12, dateret SDK-tabel, regel om erstattelse | [AGENTS.md](../AGENTS.md), [ændringslog](../changelog.md) | Ingen (prosa) | Færdig |
| §10 | Rettelse af samling | Bare `pytest` i modul 05 kører kun modulsuiten | [`pytest.ini`](../../../05-AdvancedTopics/pytest.ini) | 33 bestået | Bestået |

## Færdigdefinitioner for køreplanen

| Fase | Færdigdefinition | Status |
| --- | --- | --- |
| Nu | Ingen påstand om universelt handshake eller første kald på læringsstien | Opfyldt: Inspector- og klientlektioner omskrevet; den delte transskription sender `tools/list` første |
| Nu | Cachetesten fejler, hvis nøgler deles på tværs af principaler | Opfyldt: `test_caching.py` partitionerings- og caller-switch-tests |
| Nu | CI angiver den præcise upstream-version, revision og scenarie; en negativ fixture får jobbet til at fejle | Opfyldt: `conformance.yml` fastlåser version, revision og kravsæt; `broken_server.py` fejler `sep-2575`. [GitHub Actions-bevis](#observed-github-actions) ved den angivne revision |
| Nu | .NET-rettelse evalueret | Opfyldt: 2.4.1 gennemgået og pins opdateret |
| Næste | To separate strømme indsamlet | Opfyldt: 3.19-wireoptager |
| Næste | En opgave overlever en genstart af klienten; Opgaver bruges ikke uden tilvalg | Opfyldt: `test_tasks.py` |
| Næste | Header/konsistens mellem body og identitet verificeret | Opfyldt: gatewaytests |
| Næste | Ingen test kræver produktionslegitimationsoplysninger | Kun lokale udstedere, loopback-peers og frosne data |
| Senere | Kapabilitetsmatrix med dokumentation eller en UNVERIFIED-begrundelse for hver celle | Opfyldt: [kapabilitetsmatrix](../03-GettingStarted/20-migrate-legacy-peer/capability-matrix.md) |
| Senere | Daterede eksterne observationer | Opfyldt for det offentlige Learn-endpoint: [UTC-daterede frames og reproduktion](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md) adskiller den forventede ikke-understøttede juli-probe fra et katalog dateret 2025-06-18. Foundry- og interaktive værter er fortsat UNVERIFIED |
| Senere | Kontrollér Beta-udvidelserne og målet for marts 2027 igen efter offentliggørelsen | Udskudt, indtil der findes en tagget stabil revision, som briefen kræver |

### Afstemt accept af implementeringen

Serverens smoke-gate i Nu-fasen var ikke hele anbefalingen i §3. Den
opfølgning tilføjer SDK-klienten, der tager højde for scenarier, alle 32 påkrævede klient
scenarier, et separat klient-CI-job og gemte resultater. Begrænsningerne i
[overensstemmelse](../.github/conformance/README.md#read-the-results-with-care)
adskiller stadig dækning af alle fixtures fra den kanoniske serverkurv og
ikke-understøttede informationsscenarier fra påkrævede fejl.

Tidligere åbne implementeringspunkter blev afstemt med deres commits
og eksekveringsdokumentation. Oversættelsessporing er udeladt efter brugerens anmodning
da oversættelser genereres automatisk.

## Åbne beslutninger og standardindstillinger

Vedligeholderne bør bekræfte disse standardindstillinger.

1. **Påkrævet interoperabilitetsgate:** Python plus TypeScript. Det kanoniske
   overensstemmelsesmål er lektion 3.17 Python-serveren.
2. **Garanterede udvidelser:** Apps (Stabil) og Tasks (Beta). Alt andet er
   et valgfrit tilvalg.
3. **Betalt cloud-udrulning:** valgfrit tilvalg, ikke et resultat, der evalueres.
4. **Intet løfte for hver celle:** Javas begrænsninger for udvidelser, de to hostede
   forbehold og det manglende Go-modul er angivet i kapabilitetsmatrixen.
5. **Pin til overensstemmelse:** briefen angav v0.1.16, som er fra før kravsættet i juli. Gaten fastlåser
   til `0.2.0-alpha.12` på `c37eec8` med
   `--requirements 2026-07-28`. Erstat den med den første stabile version, der
   indeholder juli-sættet.

### Noter til vedligeholderne

- TypeScript, C# og Rust `Auto` falder tilbage til `initialize` efter en stdio
  `-32010`. Laboratorieøvelserne beskytter mod denne nedgradering; denne beskyttelse er praksis, ikke en
  specifikationsregel. Der er endnu ikke indsendt noget upstream-problem.
- Den interne npm-proxy optræder i URL'er i nogle lockfiler. `resolved` URL'er.
- Aspire- og Foundry-eksempler trækker stadig ældre MCP-pakker ind transitivt.
- `openai==3.61.0` (en upstream Dependabot-pin) var ikke på byggemaskinens
  spejl; CI-installationen i modul 05 kunne ikke reproduceres lokalt.
- markdownlint (standardregler) viser ingen nye regelovertrædelser sammenlignet med basis
  committet bortset fra linjelængde (MD013, den eksisterende basislinje) og én MD034 i
  `08-BestPractices/tool-design/README.md`. Den nøgne e-mailadresse er med vilje bevaret:
  `test_lesson_readme_lists_every_fixture_request` kontrollerer, at README-filen
  indeholder hver fixture-anmodning ordret.

## IKKE VERIFICEREDE punkter

| Punkt | Begrundelse |
| --- | --- |
| Lokale Windows-kørsler med Python 3.13.17 | Kun 3.13.14 var tilgængelig lokalt; det observerede Linux-workflow er konfigureret til 3.13.17 |
| Offentlige npm- og PyPI-gendannelser | Gendannelserne brugte et internt spejl |
| Informative scenarier i klientgaten | Syv ikke-implementerede udvidelses-/tilfælde efter udgivelsen bevares som ikke-understøttede og tæller ikke med i vurderingen for juli. De påkrævede scenarier afprøves |
| Inspector 2.17.0 | Kræver en interaktiv browsersession |
| APIM-politik | Ikke anvendt; ville kræve en betalt gateway |
| ACA-udrulning med to replikaer | Valgfrit betalt tilvalg |
| Ægte Entra eller Okta, SAML, PKCE-browserflow | Kun lokale udstedere, efter hensigten |
| Lokale Windows-Rust-eksempler, der kræver en C-kompilator | Ingen kompilator på den lokale maskine; deres eksempel-CI-job bestod på Linux ved den angivne revision |
| Integration af Module 10-værten med AI Toolkit | Dets offline-eksempel-CI-job bestod; det afprøver ikke den rigtige AI Toolkit-vært |
| Foundry-hostede revisioner og interoperabilitet med interaktive værter | Den daterede eksterne observation dækker kun det offentlige Learn-endpoint og Python SDK-klienten; ingen tenant-endpoint, ægte legitimationsoplysninger, Inspector eller VS Code blev brugt |
| Java 3.20: Spring AI `protocol: MODERN`; `-32022`, `-32020`, `-32021` fra en ægte peer | Testpakken bruger SDK'et direkte; ingen frossen peer sender disse fejl, så en stubtransport dækker dem |
| Tasks-specifikation ud over `ext-tasks@cc9aaac` | Beta-udvidelsen kan ændre sig |
| TypeScript- eller Rust-Tasks; Rust 3.18; abonnementer, der ikke er Python | Uden for briefens påkrævede sprog |

## Opfølgning på oversættelse

Udeladt efter brugerens anmodning: oversættelser genereres automatisk.
Ingen oversatte filer eller oversættelseskonfiguration blev ændret.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->