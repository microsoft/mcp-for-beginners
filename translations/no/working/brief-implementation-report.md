# Kortnotat om produksjonsgap: implementeringsrapport

Denne leksjonen retter seg mot [MCP-spesifikasjonen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Rapportdato:** 2026-12-05.
**Kortnotat:** «MCP for nybegynnere: hvor dagens kurs ikke går langt nok for produksjon»,
revidert `063e064` mot den stabile revisjonen 2026-07-28.
**Grenens utgangspunkt:** `063e06425d9eebc2074ab2c85810ecd13ea32140`.
**Omfang:** engelske kilder i modulene 00–12, rotdokumenter og CI. Ingen fil under
`translations/` eller `translated_images/` ble redigert.

> [!NOTE]
> Denne rapporten erstatter påstandene om åpne gap i
> [migreringsoversikten datert 2026-07-28](mcp-2026-07-28-migration.md) der de to
> er uenige. Denne oversikten beholdes uendret som datert revisjonshistorikk.

## Slik leser du resultatene

**Den manglende klient-//serverporten er nå implementert.** Samsvar med planen
5. desember viste at den opprinnelige porten bare testet servere. Oppfølgingen
legger til alle 32 påkrevde oppstrømsklientscenarioer og én negativ klient, med
dokumentasjon som er beholdt. De 36 matrisradene er OK etter/testfixture-
kriteriene nedenfor, ikke en sertifisering av produksjonsklarhet. Fem kanoniske
serverfeil ble rettet; **29 er fortsatt eksplisitt angitt som ikke
implementert innenfor leksjonens omfang**.

- **Testet** betyr at en innsjekket test utøver atferden og besto i
  miljøet nedenfor.
- **Undervist** betyr at en leksjon forklarer regelen, men at ingen kursprøve har et
  kjørbart grensesnitt for den. Årsaken er oppgitt.
- **UBEKREFTET** betyr en kontroll som ikke ble kjørt, med årsaken til det.
- En OK-status i gapmatrisen betyr at den anbefalte handlingen i kortnotatet ble
  utført, og at testfixturen eller testen besto. Det sertifiserer ikke enhver
  implementering i kurset.

## Miljø

| Verktøy | Brukt versjon | Mål i repositoriet |
| --- | --- | --- |
| Python | 3.13.14 | 3.13.17 (ikke tilgjengelig på byggmaskinen; UBEKREFTET for den nøyaktige oppdateringen) |
| `mcp` (Python SDK) | 2.3.0 | 2.3.0 |
| pytest | 9.2.0 | 9.2.0 |
| Node.js | 26.14.0 | 26.14.0 |
| .NET SDK | 10.0.404 | 10.0.404 |
| `ModelContextProtocol` (C#) | 2.4.1 | 2.4.1 |
| Java (Temurin) / Maven | 25.0.5.1 / 3.9.11 | 25.0.5.1+2 |
| Rust (`rustc`, `cargo`) / `rmcp` | 1.100.1 / 3.12.1 | 1.100.1 / 3.12.1 |
| Oppstrøms samsvar | `@modelcontextprotocol/conformance@0.2.0-alpha.12` per `c37eec8` | Se [samsvarslåsen](#open-decisions-and-defaults) |

Alle lokale kjøringer ble utført på Windows 11. Pakkeinstallasjonene brukte et internt speil, så
installasjon fra offentlig npm eller PyPI er UBEKREFTET.

Det lokale miljøet ovenfor er forskjellig fra de
[observerte GitHub Actions-kjøringene](#observed-github-actions). De
[daterte observasjonene fra eksterne kjøringer](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md)
brukte samme Python-klient, uten legitimasjon eller verktøykall.

## Reproduksjon av del 10

| Kommando | Resultat |
| --- | --- |
| `python ./03-GettingStarted/17-stateless-core/test_protocol.py -- python ./03-GettingStarted/17-stateless-core/solution/python/server.py` | 5 tester OK, inkludert godkjenning av localhost/127.0.0.1 Origin og avvisning av ekstern Origin |
| `python ./03-GettingStarted/18-multi-round-trip/test_protocol.py -- python ./03-GettingStarted/18-multi-round-trip/solution/python/server.py` | 5 tester OK |
| `python -m pytest -q -p no:cacheprovider ./03-GettingStarted/samples/python/test_calculator.py ./03-GettingStarted/tests/python/test_mrtr.py` | 8 bestått |
| `python -m pytest -q -p no:cacheprovider ./03-GettingStarted/tests/python/test_protocol.py` | 18 bestått |
| `python -m pytest -q -p no:cacheprovider ./06-CommunityContributions/samples/python/test_csv_server.py` | 6 bestått |

Alle fem kommandoene ble kjørt på nytt 5. desember etter endringene i observasjonene fra eksterne kjøringer.
Etter endringen for loopback-Origin ble protokolltestene for 3.17 og begge oppstrøms
serverkjøringene kjørt på nytt: leksjonens server har 29 kjente, 0 uventede og 0 foreldede
basiskontroller, og referansefixturen består alle 37 påkrevde scenarioer
uten en basislinje. Den utvidede migreringspakken besto separat **25 tester,
21 deltester**; og de fem observasjonstestene bruker bare loopback eller fryste rammer.

HTTP-beredskapssonden for 3.18 får ikke lenger tidsavbrudd ved en kald førstegangskjøring. Rettelsen
finnes i [`readiness.py`](../../../03-GettingStarted/18-multi-round-trip/readiness.py);
ingen påstand ble svekket.

### Eksempel på CI- og språkpakker

Eksempelkjøreren er [`samples_ci.py`](../../../.github/scripts/samples_ci.py), drevet
av [`samples.json`](../../../.github/samples.json). Dens egne enhetstester består (55 OK,
inkludert valg av den frakoblede migreringspakken når en ekstern registrering endres).
Dette er resultater per pakke, ikke en beståttprosent for hele kurset.

| Økosystem | Resultat | Ikke kjørt, og hvorfor |
| --- | --- | --- |
| npm (TypeScript) | Bestått | Ingen |
| pip (Python) | Bestått | `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit` UBEKREFTET (krever AI Toolkit-verten). Pakkekommandoen for modul 05 består (33 bestått), men CI-installasjonen er UBEKREFTET fordi speilet ligger etter `openai==3.61.0`, en oppstrøms Dependabot-lås |
| NuGet (.NET) | Bestått | Ingen |
| Maven (Java) | Bestått | Ingen |
| Cargo (Rust) | Bestått | `03-llm-client` og `06-http-streaming` HTTP-serveren trenger en C-kompilator for `ring`/`aws-lc-sys`; UBEKREFTET på denne maskinen |
| Oppstrøms samsvar | Oppfølgende lokale kjøringer: 32 påkrevde klientscenarioer består (402 kontroller); 37 påkrevde scenarioer for fixture-serveren består; begge negative kontroller feiler nøyaktig som forventet; den kanoniske serveren har 29 kjente, 0 uventede og 0 foreldede feil | Tidligere GitHub Actions-kjøringer ved `def2bac38` dekket bare servere og 34 kanoniske feil; de bekrefter ikke oppfølgingen |

En enkel `pytest` i `05-AdvancedTopics` pleide å samle labmappene
rekursivt, der `client.py` og `server.py` navn kolliderer.
[`05-AdvancedTopics/pytest.ini`](../../../05-AdvancedTopics/pytest.ini) begrenser det nå
til modulpakken, i samsvar med CI-kommandoen. Labene beholder sine egne
`unittest` kommandoer.

### Observerte GitHub Actions-kjøringer

Kjøringen av [samsvarstesten](https://github.com/microsoft/mcp-for-beginners/actions/runs/47464520711)
ble fullført uten feil **2026-12-05 kl. 01:58:02 UTC** for
`def2bac38bfe60a1c4e59e6d28f708eaef134846`. Loggene viser:

- Kanonisk server: 34 kjente feil i basislinjen, 0 uventede, 0 foreldede.
- Fixture-server: ingen mislykkede påkrevde kontroller.
- Negativ fixture: avslutningskode 1 for nøyaktig de tre forventede versjonskontrollene.

Eksempel- [CI-kjøringen](https://github.com/microsoft/mcp-for-beginners/actions/runs/47464520813)
for den samme revisjonen ble fullført uten feil **2026-12-05 kl. 02:08:12 UTC**:
alle **58 jobber** ble fullført (valg pluss 57 eksempeljobber). Dette omfatter
TypeScript-autentiseringstester, wire-drivere, Python-/.NET-kontrakter og Java-/Rust-pakker.
Arbeidsflyten kjørte på `ubuntu-24.04`; de fem språkjobbene for leksjon 3.20, inkludert
de nye frakoblede testene for observasjon av eksterne kjøringer, besto. Dette er resultater for arbeidsflytjobber,
ikke en beståttprosent for testtilfeller i hele kurset.

Disse kjøringene erstatter tidligere dokumentasjon ved `da9ffd081`, inkludert rapportens
tidligere forbehold om ventende Linux-verifisering. De bekrefter bare den angitte revisjonen;
verken en jobb i kø eller en beståttkjøring av en eldre revisjon bekrefter en nyere commit.

### Oppfølging av samsvar, 5. desember

Den nye [klientporten](../.github/conformance/README.md#sdk-client-and-negative-client)
har ingen feilbasislinje. Alle 32 påkrevde scenarioer består, inkludert
negative utstedertilfeller, opptrapping av omfang, metadata, speiling av headere og MRTR.
Sju ekstra informasjonsscenarioer støttes uttrykkelig ikke av denne
driveren, og feilene fra oppstrøms er registrert separat.

Klienten med manglende metadata feiler bare
`request-metadata:sep-2575-client-populates-meta`. Sju kjørerprøver dekker
manglende resultater, uventede beståtte tester og feil feil. To tester mot en ekte gateway
dekker den rettede abonnementsstrømmen og identitetsmetadata. Alle de fem kommandoene i §10
beholder de registrerte beståttallene etter endringene.

Den kanoniske basislinjen gikk ned fra 34 til 29 etter at bufrede lyttesvar ble rettet,
metadata for replikkversjon ble lagt til, og Origins begrenset til loopback ble tillatt
i HTTP-språkportene for 3.17.
Hver gjenværende oppføring er merket `not implemented in lesson scope`;
eksempelet med kurven for to verktøy eksponerer ikke disse oppstrøms fixture-funksjonene.
Separat består hele referansefixturen alle 37 påkrevde serverscenarioer
uten en basislinje. Resultatet for denne fixturen sertifiserer ikke leksjonseksempelet.

Den låste `json-schema-ref-no-deref` klientmocken krever at en eldre livssyklus velges
uttrykkelig. Beståttresultatet beviser sikker `$ref` håndtering, ikke støtte for juli-protokollen
. Driveren registrerer dette unntaket sammen med de andre protokollbevisene.

## Oppdatert gapmatrise

Hver rad beholder formuleringen fra kortnotatet for området. Linjenumrene i kortnotatet viser
til den reviderte commiten.

| Spesifikasjonsområde | Før | Nå | Dokumentasjon | Gjenstående eller blokkering |
| --- | --- | --- | --- | --- |
| Moderne forespørselskonvolutt og versjonsfeil | OK | OK | Kommentert konvolutt i [første server](../03-GettingStarted/01-first-server/README.md); [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) kontroller `-32022` med `supported`/`requested` | Ingen |
| Må klienten oppdage først? | FEIL | OK | [Inspektøren](../03-GettingStarted/13-mcp-inspector/README.md) sier nå «denne klienten oppdager først» og viser to gyldige første forespørsler; [`test_transcript.py`](../../../03-GettingStarted/17-stateless-core/test_transcript.py) sender `tools/list` som den første moderne forespørselen i fem språk | Ingen |
| Identitetsfelt kontra autentisering | INKONSEKVENT | OK | [Sikkerhet](../02-Security/README.md) og [Grunnleggende konsepter](../01-CoreConcepts/README.md) er enige: identitet er en SHOULD og en konvensjon i eksempelet. [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py) `test_identity_comes_from_token_not_client_info_or_headers` | Ingen |
| Stdio-kompatibilitet og reservealternativ | OVERFLADISK | OK | Fryste motparter i [leksjon 3.20](../03-GettingStarted/20-migrate-legacy-peer/README.md); [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) (25 tester, inkludert sikkerhetstiltak for observasjon av eksterne kjøringer) pluss TypeScript-, C-#, Rust- og Java-porter. Tillatelsesfeil holdes atskilt fra reservealternativet | Observasjoner fra eksterne kjøringer bekrefter ikke støtte for juli i vertsede miljøer |
| Ingen sesjoner; håndtak utstedt av serveren | OK | OK | Formuleringen «kravbillett» i [3.17](../03-GettingStarted/17-stateless-core/README.md); håndtaket til innringer A avvises for innringer B i [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) | Ingen |
| Påkrevde HTTP-headere og foreldet GET | OK | OK | Negative header-tilfeller gjenbrukt i [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py), inkludert `test_tools_list_without_mcp_name_passes` | Ingen |
| Speiling av egendefinerte parametere og gateway-policy | OVERFLADISK | OK | [Gateway-lab](../05-AdvancedTopics/mcp-gateway-policy/README.md): kommentert, ikke-hemmelig `region`, gyldige/ugyldige annotasjoner, avvik i meldingskroppen; Python (44 tester) og [TypeScript](../../../05-AdvancedTopics/mcp-gateway-policy/solution/typescript/test/gateway.test.ts) (27) | Den valgfrie APIM-policyen er ikke brukt på en aktiv gateway (UBEKREFTET; ingen betalte ressurser) |
| Droppet SSE-svar, nye forsøk | OVERFLADISK | OK | Tester av droppede svar fra gateway (en ny forespørsels-ID gjentar ikke skrivingen); [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py); [sanntidsspor](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | Sanntidsspor bruker transportmekanismer i minnet |
| Abonnementer kontra forespørselsvarsler | OVERFLADISK | OK | [Leksjon 3.19](../03-GettingStarted/19-subscriptions/README.md): kvittering, filter, abonnements-ID, avslutning og ny lytting, `test_graceful_close_then_relisten_and_refetch`; [wire-opptaker](../../../03-GettingStarted/19-subscriptions/solution/python/wire_recorder.py) | kun Python |
| Bufferfelt og stabil verktøyrekkefølge | OK | OK | 3.17-kontroller; [`test_tool_design.py`](../../../08-BestPractices/tool-design/solution/python/test_tool_design.py) | Ingen |
| Privat buffer, paginering, økonomi for prompt-buffer | OVERFLADISK | OK | [Bufferlab](../04-PracticalImplementation/caching/README.md); [`test_caching.py`](../../../04-PracticalImplementation/samples/python/tests/test_caching.py) (13: kald/varm/utløpte antall, separate markører, bytte av innringer, én `listChanged` ugyldiggjøring, MRTR bufres aldri, stabilitet for promptprefiks måles separat); [TypeScript-port](../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) (8) | Stabilitet for promptprefiks måles i byte, ikke som buffer- treff hos leverandøren |
| Ressurs- og reserverte feil | OK | OK | Hurtigreferanse for feil i [veiledningen fra 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) dekker `-32021`, gammel server `-32002` og det reserverte området | Ingen |
| Fjernede metoder og foreldet logging | OK | OK | Merknad om loggnivå på referansekortet; `ping` og `logging/setLevel` returner `404` med `-32601` i [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) | Ingen |
| Sporformidling over MCP-hoppet | OVERFLADISK | OK | W3C `traceparent`/`tracestate`/`baggage` påstander i gateway-testene; korrelerte spor på tvers av to prosesser i [`test_two_replicas.py`](../../../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python/test_two_replicas.py) | Ingen eksportørbackend kjøres |
| MRTR og `resultType` | OK | OK | [`test_result_type.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_result_type.py) avviser en ukjent verdi og begrenser «fraværende betyr fullstendig» til tidligere motparter | Ingen |
| URL-modus for elicitering | OVERFLADISK | OK | [`test_url_mode.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_url_mode.py) (22): nøyaktig destinasjon, samtykke, ingen forhåndshenting, ingen hemmeligheter i rammer, nytt forsøk for utfallet, ingen `elicitation/complete`; Java-paritet [`UrlClientTest`](../../../03-GettingStarted/18-multi-round-trip/solution/java/src/test/java/com/microsoft/mcp/sample/mrtr/UrlClientTest.java) | Ingen nettleser startes; destinasjonen er en loopback-fixture |
| Roots/Sampling som kompatibilitetskonsepter | OK | OK | [3.14](../03-GettingStarted/14-sampling/README.md) beholder URL-en og omdirigeringen; [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md) starter med eksplisitte argumenter; [5.6](../05-AdvancedTopics/mcp-sampling/README.md) er «Kall en modell direkte» | Ingen |
| Generisk forhandling av utvidelser | OVERFLADISK | OK | Samme forespørsel med og uten utvidelsen i [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py) og [`test_events.py`](../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/test_events.py); EMA-reserve ved manglende støtte | Ingen |
| Retningslinjer for utgivelse av utvidelser | UTDATERT | OK | Eksperimentell, Beta og Stabil, samt støtte for pakke kontra wire kontra vert, i [veiledningen fra 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | Ingen |
| Async Tasks | OVERFLADISK | OK | [Tasks-lab](../05-AdvancedTopics/mcp-tasks/README.md): valgfritt, umiddelbart kontra oppgave, omstart, avspørring med jitter, `tasks/update`, terminalt resultat, avbrytelsesintensjon, feil anroper; Python (21 tester) og C# [`SelfTest.cs`](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/SelfTest.cs) | Tasks-spesifikasjon festet til `ext-tasks@cc9aaac`; ingen Tasks-lab for TypeScript eller Rust |
| MCP Apps | OK | OK | Sammenligning med vert uten brukergrensesnitt i [3.15](../03-GettingStarted/15-mcp-apps/README.md) | Ingen |
| Administrert autentisering for virksomheter og M2M-utvidelse | MANGLER | OK | [Valgfritt for virksomheter](../05-AdvancedTopics/mcp-enterprise-auth/README.md): sju HTTP-transkripsjoner, Python (33 tester) og TypeScript (13); tre ulike målgrupper, avvisning av feil målgruppe og en reserve ved manglende støtte | Kun lokale utstedere: ekte Entra og Okta, SAML-påstander og fixture-ens `server/discover` er IKKE VERIFISERT |
| Skills, Server Cards, Events | MANGLER | OK | [Sammenligningsside](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) med trinn og dato; ett avgrenset valgfritt emne i [`mcp-beta-extensions`](../05-AdvancedTopics/mcp-beta-extensions/README.md) (17 tester); kontroller av kort og ferdigheter i [`test_discover_vs_trust.py`](../../../06-CommunityContributions/discover-vs-trust/solution/python/test_discover_vs_trust.py) | Skills testes bare på vertssiden |
| OAuth, ressursmetadata, CIMD/DCR | OK | OK | Registreringsrekkefølge angitt i [Sikkerhet](../02-Security/README.md); DCR-reservetesten beholdes | Ingen |
| Kontroller av RFC 9207-forveksling | OK | OK | Leksjonen lenker til `flow.test.ts` saken og navngir de tre utstederne | Ingen |
| Omfang og trinnvis autentisering | OVERFLADISK | OK | Union av omfang, avgrensede nye forsøk, avslag beholder eksisterende tilgang: tester av trinnvis autentisering i gatewayen | Ingen PKCE-nettleserflyt (IKKE VERIFISERT) |
| Oppdateringstokener og stibassert utstederoppdagelse | OVERFLADISK | OK | Rekkefølge for stibassert utstederoppdagelse og et avslått oppdateringstoken i virksomhetstestene; ingen av delene utvider tilgangen | Ingen |
| Videreformidling av token, stedfortreder, SSRF, tyveri av handletoken | OK | OK | «Kapring av tilstandshåndtak» for moderne endepunkter i [Sikkerhet](../02-Security/README.md) | Ingen |
| Verktøyforgiftning, injisert verktøyutdata, forsyningskjede | OVERFLADISK | OK | Frakoblet kontroll i [oppdag kontra stol på](../06-CommunityContributions/discover-vs-trust/README.md): endret beskrivelse krever ny godkjenning, utdata forblir data; kontroller av verktøyutforming | Ingen |
| Register/oppdagelse/publisering | OVERFLADISK | OK | Lokalt `server.json` validert mot et fastlåst skjema; pakkeidentitet og navneområde samordnet; ingen offentlig innsending | Ingen |
| Inspector, kontrakter og regresjon | OVERFLADISK | OK | [`conformance.yml`](../../../.github/workflows/conformance.yml) omfatter nå 32 påkrevde SDK-klientscenarioer og 37 påkrevde fixture-server-scenarioer, beholdte wire-poster og negative kontroller med nøyaktige feil for begge roller; [oppfølgingsresultater](#conformance-follow-up-december-5) | Kanonisk server beholder 29 kontroller merket `not implemented in lesson scope`; fixture-ens feilfrie resultat sertifiserer den ikke. Én oppstrøms klientmock er uttrykkelig eldre; sju informasjonsscenarioer støttes ikke av denne driveren. Inspector 2.17.0 er fortsatt IKKE VERIFISERT |
| Skalering, serverløst og kostnader/forsinkelse | OVERFLADISK | OK | [Lab med to replikaer](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md): separate prosesser, delt lager, resirkulert replika, forsinkelse og korrelerte spor (7 tester) | ACA-distribusjonen er et valgfritt emne, den kjøres ikke (IKKE VERIFISERT; betalt) |
| Verktøyutforming og strukturerte resultater | OVERFLADISK | OK | [Verktøyutforming](../08-BestPractices/tool-design/README.md) (37 tester): matrise- og skalarutdata, skjemafeil, avgrenset sammensetning, kun lokalt `$ref` | Modellens verktøyvalg bruker en deterministisk stub, ikke en aktiv modell |
| Tom sidevekslingsmarkør | OK | OK | Tomme og utelatte markører testes separat i [`test_pagination.py`](../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) | Ingen |
| Migrering mellom språk | INKONSISTENT | OK | Én [delt wire-transkripsjon](../../../03-GettingStarted/17-stateless-core/wire-transcript.json); [kort](../../../03-GettingStarted/20-migrate-legacy-peer/cards) per språk; [kapabilitetsmatrise](../03-GettingStarted/20-migrate-legacy-peer/capability-matrix.md) med [daterte Learn-opptak](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md) og en forventet probe som ikke støttes | Go og Ruby er kun referansenotater; driftede Foundry-revisjoner er fortsatt IKKE VERIFISERT |
| Bidragsyterveiledning og aktualitet for dokumentasjon | UTDATERT | OK | [AGENTS.md](../AGENTS.md) bruker 00–12, C# rad 2.4.1 og en eksplisitt regel for når noe erstattes | Ingen |

## Dekning av den normative sjekklisten

| Sjekklistens punkt | Leksjon | Test | Resultat |
| --- | --- | --- | --- |
| M1 Ingen sesjoner; håndtak er ikke autorisasjon | [3.17](../03-GettingStarted/17-stateless-core/README.md), [Sikkerhet](../02-Security/README.md) | [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) (anroper B nektes tilgang til anroper A sitt håndtak); [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) | Testet |
| M2 Ingen initialisering; per forespørsel `_meta`; `-32022` | [3.17](../03-GettingStarted/17-stateless-core/README.md), [første server](../03-GettingStarted/01-first-server/README.md) | [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py); [`test_transcript.py`](../../../03-GettingStarted/17-stateless-core/test_transcript.py) | Testet |
| M3 `server/discover`; regler for stdio-prober | [3.20](../03-GettingStarted/20-migrate-legacy-peer/README.md), [3.13](../03-GettingStarted/13-mcp-inspector/README.md) | [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) og porter | Testet |
| M4 `subscriptions/listen` | [3.19](../03-GettingStarted/19-subscriptions/README.md) | [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) | Testet (Python) |
| M5 Ingen `ping`/`logging/setLevel`; per forespørsel `logLevel` | [veiledning fra 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py); [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py) | Testet |
| M6 Tasks er valgfrie; hent/oppdatering/avbryt | [Tasks-lab](../05-AdvancedTopics/mcp-tasks/README.md) | [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py); [`SelfTest.cs`](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/SelfTest.cs) | Testet |
| M7 MRTR `input_required`, ny ID, ugjennomsiktig avgrenset tilstand | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_protocol.py`](../../../03-GettingStarted/18-multi-round-trip/test_protocol.py); [`test_mrtr.py`](../../../03-GettingStarted/tests/python/test_mrtr.py) | Testet |
| M8 `resultType`; ukjent avvises; fraværende godtas bare for eldre motparter | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_result_type.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_result_type.py) | Testet |
| M9 Ingen SSE-gjenopptakelse; ny ID; sikkerhet mot gjentakelse på applikasjonsnivå | [Gateway-lab](../05-AdvancedTopics/mcp-gateway-policy/README.md), [sidevognsprosesser](../08-BestPractices/reliability-sidecars/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) | Testet |
| m1 Forhandling av utvidelser | [Tasks-lab](../05-AdvancedTopics/mcp-tasks/README.md), [Beta-valgfag](../05-AdvancedTopics/mcp-beta-extensions/README.md) | [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py); [`test_events.py`](../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/test_events.py) | Testet |
| m2 W3C-sporingsnøkler i `_meta` | [Gateway-lab](../05-AdvancedTopics/mcp-gateway-policy/README.md), [to replikaer](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`test_two_replicas.py`](../../../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python/test_two_replicas.py) | Testet |
| m3 Deterministisk `tools/list` rekkefølge | [3.17](../03-GettingStarted/17-stateless-core/README.md) | [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) | Testet |
| m4 `Mcp-Method`, `Mcp-Name`, `Mcp-Param-*`; `400`/`-32020`; ikke legitimasjon | [Gateway-lab](../05-AdvancedTopics/mcp-gateway-policy/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`gateway.test.ts`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/typescript/test/gateway.test.ts) | Testet |
| m5 `ttlMs`/`cacheScope`; private cacher; TTL er ikke avspørring | [Caching-lab](../04-PracticalImplementation/caching/README.md) | [`test_caching.py`](../../../04-PracticalImplementation/samples/python/tests/test_caching.py); [`cache.test.ts`](../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) | Testet |
| m6 Manglende ressurs `-32602`; godta gammel `-32002` | [veiledning fra 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py); [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) | `-32602` testet; godta `-32002` undervises (ingen fixture for gammel ressursserver) |
| m7 RFC 9207 `iss` | [Sikkerhet](../02-Security/README.md) | `02-Security/samples/cimd-dcr-auth/test/flow.test.ts`; virksomhetstester | Testet |
| m8 DCR `application_type` | [Sikkerhet](../02-Security/README.md), [virksomhetstranskripsjon 07](../05-AdvancedTopics/mcp-enterprise-auth/transcripts/07-client-registration.md) | `cimd-dcr-auth` DCR-test; [`test_enterprise_auth.py`](../../../05-AdvancedTopics/mcp-enterprise-auth/solution/python/test_enterprise_auth.py) | Testet |
| m9 Legitimasjon knyttet til utsteder | [Sikkerhet](../02-Security/README.md) | `flow.test.ts`; Python- og TypeScript-tester for virksomheter | Testet |
| m10 JSON Schema 2020-12; enhver JSON-verdi; ikke noe nettverk `$ref`; avgrenset sammensetning | [Verktøyutforming](../08-BestPractices/tool-design/README.md) | [`test_tool_design.py`](../../../08-BestPractices/tool-design/solution/python/test_tool_design.py); tester av utdatas skjema i 3.20 | Testet |
| m11 Nei `elicitation/complete`; URL-modus for sensitive inndata | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_url_mode.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_url_mode.py) | Testet |
| m12 Feiltildeling | [veiledning fra 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | `-32020` gateway, `-32021` Tasks, `-32022` 3.17 | Testet; «aldri send ut `-32002` eller `-32042`» læres bort |
| D1 Roots, Sampling, protokollogging | [3.14](../03-GettingStarted/14-sampling/README.md), [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md), [5.6](../05-AdvancedTopics/mcp-sampling/README.md) | Testede erstatninger: eksplisitt avslag på håndtering i `test_advanced.py`; per forespørsel `logLevel` i [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py) | Testede erstatninger; kvalifikasjonsdatoen 2027-07-28 læres bort, ikke som et løfte om fjerning |
| D2 Gammel HTTP+SSE | [veiledning fra 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | Eldre ubundet `404` i `05-AdvancedTopics/tests/conftest.py` | Testet |
| D3 Sampling `includeContext` | [5.6](../05-AdvancedTopics/mcp-sampling/README.md) | Ingen | Lært bort: ingen gjeldende eksempel sender Sampling |
| D4 Kun for DCR-kompatibilitet | [Sikkerhet](../02-Security/README.md) | DCR-reservetesten er beholdt | Testet |
| PR 2710 numeriske grenser | [veiledning fra 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | Ingen | Lært bort: en retting av skjemageneratoren uten kjøretidsflate |
| SEP-2596-livssyklus, SEP-1850-prosess | [veiledning fra 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | Ingen | Lært bort som prosess, ikke RPC-er |
| SEP-2207-oppdateringstokener | [Valgfritt for bedrifter](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | Avslått test av oppdateringstoken | Testet |
| SEP-2350-omfangsakkumulering | [Gateway-lab](../05-AdvancedTopics/mcp-gateway-policy/README.md) | Opptrappingstester | Testet |
| SEP-2351-rekkefølge for AS-metadata | [Valgfritt for bedrifter](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | Test av utsteder med bane | Testet |
| PR 2463-liste = autorisert sett, kan være tom | [veiledning fra 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md), [hurtigbufringslab](../04-PracticalImplementation/caching/README.md) | Bytte av anroper i `test_caching.py` | Lært bort; lister per anroper gjennomgås, men en tom autorisert liste gjør det ikke |
| Paginering: tom markør, ett omfang, jitter/eksponentiell ventetid | [Paginering](../04-PracticalImplementation/pagination/README.md) | [`test_pagination.py`](../../../04-PracticalImplementation/samples/python/tests/test_pagination.py); `test_poll_delay_adds_bounded_jitter_and_backs_off_without_a_suggestion` | Testet |
| Avbryting og HTTP-innramming | [Protokollfunksjoner](../05-AdvancedTopics/mcp-protocol-features/README.md) | `test_http_request_contract_and_boundary` (`404` + `-32601`, `202` tom) | Testet |
| SSE-keep-alives, `X-Accel-Buffering: no` | [Protokollfunksjoner](../05-AdvancedTopics/mcp-protocol-features/README.md) | `test_progress_commits_an_unbuffered_sse_response_and_plain_results_stay_json` | Testet |
| levetid for stdio, avslutning, unikhet for forespørsels-ID-er | [3.18](../03-GettingStarted/18-multi-round-trip/README.md), [sanntid](../05-AdvancedTopics/mcp-realtimestreaming/README.md) | tester av lukking av stdin; test av forespørsels-ID i [`test_traces.py`](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | Testet |
| Ingen hemmeligheter i skjemaer; Roots håndhever ikke; fullføringer begrenset til 100 | [3.18](../03-GettingStarted/18-multi-round-trip/README.md), [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md) | Tester av hemmeligheter i rammer i `test_url_mode.py` | Skjemaer testet; grensen på 100 læres bort (ingen kursprøver implementerer fullføring) |
| SEP-2484 er en SEP-port | [Conformance-README](../.github/conformance/README.md) | Ingen | Lært bort |
| Utvidelse: Apps (Stabil) | [3.15](../03-GettingStarted/15-mcp-apps/README.md) | Eksisterende Apps-vertsprosjekt | Lært bort med sammenligning av vert uten brukergrensesnitt |
| Utvidelse: EMA, Client Credentials (Stabil) | [Valgfritt for bedrifter](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | [`test_enterprise_auth.py`](../../../05-AdvancedTopics/mcp-enterprise-auth/solution/python/test_enterprise_auth.py) | Testet (lokale utstedere) |
| Utvidelse: Tasks (Beta) | [Tasks-lab](../05-AdvancedTopics/mcp-tasks/README.md) | `Mcp-Name` er oppgave-ID-en; avbryting er ikke fullføring | Testet |
| Utvidelse: Skills, Server Cards, Events (Beta) | [Sammenligningsside](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) | `test_discover_vs_trust.py`; `test_events.py` | Testet (valgfritt) |
| Utvidelse: Eksperimentell | [Sammenligningsside](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) | Ingen | Lært bort: lås revisjoner, kun valgfritt |

## Sammendrag av endringer

| Kort seksjon | Element | Hva ble endret | Filer | Tester | Resultat |
| --- | --- | --- | --- | --- | --- |
| §1, §6.1 | Mangel 1: privat hurtigbufring | Hurtigbufferklient med to aktører; én `listChanged` ugyldiggjøring; MRTR hurtigbufres aldri | [`caching/`](../04-PracticalImplementation/caching/README.md) | `test_caching.py` (13), `cache.test.ts` (8) | Bestått |
| §1, §6.2 | Mangel 2: lytting og gjenoppretting | Leksjon 3.19 med to innfangede strømmer, ny lytting og en operasjonsnøkkel | [`19-subscriptions/`](../03-GettingStarted/19-subscriptions/README.md) | `test_subscriptions.py` (14) | Bestått |
| §1, §6.3 | Mangel 3: varige Tasks | Tasks-lab i Python og C# (Tasks-pakke 2.4.1) | [`mcp-tasks/`](../05-AdvancedTopics/mcp-tasks/README.md) | `test_tasks.py` (21), `SelfTest.cs` | Bestått |
| §1, §6.5 | Mangel 4: gateway | `x-mcp-header` speiling, autentisert policy, opptrapping og W3C-sporing | [`mcp-gateway-policy/`](../05-AdvancedTopics/mcp-gateway-policy/README.md) | Python 44, TypeScript 27 | Bestått |
| §1, §6.7 | Mangel 5: migreringsport | Leksjon 3.20 med fastlåste motparter på fem språk | [`20-migrate-legacy-peer/`](../03-GettingStarted/20-migrate-legacy-peer/README.md) | Python 25; TypeScript 30; C# 7; Rust 13; Java 19 | Bestått |
| §2 | SDK-migreringskort | TypeScript-, Python- og C-kort#, Rust- og Java-kort; Go/Ruby-referansemerknad; merknader om nivå og verktøy | [`cards/`](../../../03-GettingStarted/20-migrate-legacy-peer/cards) | Leksjon 3.20-testserier | Bestått |
| §2, §4 | C# 2.4.1 | Versjoner låst til 2.4.0 etter regresjonskjøringer; Tasks-pakke lagt til | `.csproj` filer under modulene 03–05 | NuGet-testserier | Bestått |
| §3 | Rader i mangelsmatrisen | Alle 36 rader er nå OK med merknader om gjenstående forhold | Se [mangelsmatrise](#updated-gap-matrix) | Som oppført | Bestått |
| §4 | Klarhetstest for 3.18 | Testen venter på et reelt svar; ingen påstander er svekket | [`readiness.py`](../../../03-GettingStarted/18-multi-round-trip/readiness.py) | kjøring av §10 | Bestått |
| §4 | Paritet mellom Java og Rust | Java 3.17 kun med kjernefunksjoner/3.18-fixtures og Java 3.20-portering av gammel motpart; Rust 3.17 med Discover-utvalget | `17-stateless-core/solution/{java,rust}`, `18-multi-round-trip/solution/java`, `20-migrate-legacy-peer/solution/java` | Maven- og Cargo-testserier | Bestått |
| §4 | Forbehold om vertsbaserte tjenester | Foundry-sidene opplyser at revisjonen til et vertsbasert endepunkt ikke er attestert | [`16-foundry-toolbox`](../03-GettingStarted/16-foundry-toolbox/README.md), [`mcp-foundry-toolbox`](../05-AdvancedTopics/mcp-foundry-toolbox/README.md) | Ingen (prosa) | Ferdig |
| §5 | 3.14, 5.4, 5.6, 3.2, 3.13 | Gamle navigasjonsetiketter fjernet, URL-er beholdt; livssyklustekster skrevet om | README-filer for leksjonene | Ingen (prosa) | Ferdig |
| §5 | Sanntid og sidevognsprosesser | «Spør igjen senere», «si fra når det endres», «fortell meg hvordan det går» side om side, ett feilspor hver | [`traces/`](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | `test_traces.py` (20) | Bestått |
| §6.4 | Samtykke for URL-modus | Skjemamodus kontra URL-modus, nøyaktig mål, samtykke, ingen forhåndshenting, nytt forsøk for å få resultat | `18-multi-round-trip/solution/{python,java}` | `test_url_mode.py` (22), `UrlClientTest` | Bestått |
| §6.6 | Discover er ikke tillit | Register, Server Cards, `server/discover` og `tools/list` sammenlignet; lokal `server.json` | [`discover-vs-trust/`](../06-CommunityContributions/discover-vs-trust/README.md) | `test_discover_vs_trust.py` (37) | Bestått |
| §6.8 | Valgfritt for bedrifter | Brukerdelegering, M2M, EMA ID-JAG, tre målgrupper, reservealternativ | [`mcp-enterprise-auth/`](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | Python 33, TypeScript 13 | Bestått |
| §6.9 | To replikaer | Separate prosesser, delt lagring, gjenbrukt replika, forsinkelse og spor | [`two-replicas/`](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | `test_two_replicas.py` (7) | Bestått; ACA IKKE VERIFISERT |
| §3 | Verktøyutforming | Strukturerte resultater og skjemasikkerhet | [`tool-design/`](../08-BestPractices/tool-design/README.md) | `test_tool_design.py` (37) | Bestått |
| §3 | Betautvidelser | Sammenligning merket med trinn og ett valgfritt Events-emne | [`mcp-beta-extensions/`](../05-AdvancedTopics/mcp-beta-extensions/README.md) | `test_events.py` (17) | Bestått |
| §3, §7 | Konformitetsport | Låste klient- og servertestserier; negative kontroller; strømming/identitet/oppretting av opprinnelse i kanonisk server | [`conformance.yml`](../../../.github/workflows/conformance.yml), [`client.py`](../../../.github/conformance/client.py), [gateway](../../../03-GettingStarted/17-stateless-core/solution/python/server.py) | 32 klientsenarioer, 37 fixture-server-scenarioer, begge negative kontroller og regresjonstester for gateway | Fixture består uten problemer; leksjonseksemplet beholder 29 eksplisitt avgrensede grunnlinjekontroller |
| §7 Senere | Fjernobservasjoner med dato | Registrerte en avvist Discover-probe i juli og en uavhengig valgt eldre tilkobling som forhandlet 2025-06-18; ingen legitimasjon eller verktøykall | [`remote-observations/`](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md), [`observe_learn.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/observe_learn.py) | Fem `RemoteObservationTests` i migreringstestserien med 25 tester; bare lokale motparter og bevarte rammer | Bestått; ingen påstand om fjernstøtte i juli |
| §8 | Dekning | Hvert sjekklisteelement er tilordnet | Se [dekning](#coverage-of-the-normative-checklist) | Som oppført | Ferdig |
| §0.7 | Bidragsyterveiledning | Omfang 00–12, datert SDK-tabell, regel om erstattede versjoner | [AGENTS.md](../AGENTS.md), [endringslogg](../changelog.md) | Ingen (prosa) | Ferdig |
| §10 | Rettet samling | Ubundet `pytest` i modul 05 kjører bare modultestserien | [`pytest.ini`](../../../05-AdvancedTopics/pytest.ini) | 33 bestått | Bestått |

## Definisjoner av ferdig for veikartet

| Fase | Definisjon av ferdig | Status |
| --- | --- | --- |
| Nå | Ingen universell håndtrykk- eller førstegangskallpåstand i læringsløpet | Oppfylt: Inspector- og klientleksjonene er skrevet om; delt transkripsjon sender `tools/list` først |
| Nå | Hurtigbuffertesten feiler hvis nøkler deles mellom aktører | Oppfylt: `test_caching.py` tester av partisjonering og bytte av anroper |
| Nå | CI oppgir nøyaktig oppstrømsversjon, revisjon og scenario; en negativ fixture får jobben til å feile | Oppfylt: `conformance.yml` låser versjon, revisjon og kravsett; `broken_server.py` feiler `sep-2575`. [Dokumentasjon fra GitHub Actions](#observed-github-actions) ved oppgitt revisjon |
| Nå | .NET-oppdateringen er evaluert | Oppfylt: 2.4.1 er gjennomgått, og versjonsbindingene er oppdatert |
| Neste | To separate strømmer er fanget opp | Oppfylt: 3.19 wire recorder |
| Neste | En oppgave overlever en omstart av klienten; Tasks brukes ikke uten eksplisitt aktivering | Oppfylt: `test_tasks.py` |
| Neste | Topptekst/kroppskonsistens og identitet er verifisert | Oppfylt: gateway-tester |
| Neste | Ingen tester trenger produksjonslegitimasjon | Kun lokale utstedere, loopback-peere og frosne data |
| Senere | Funksjonsmatrise med dokumentasjon eller en UNVERIFIED-begrunnelse for hver celle | Oppfylt: [funksjonsmatrise](../03-GettingStarted/20-migrate-legacy-peer/capability-matrix.md) |
| Senere | Fjernobservasjoner med dato | Oppfylt for det offentlige Learn-endepunktet: [rammer med UTC-dato og reproduksjon](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md) skiller den forventede testen fra juli med «ikke støttet» fra en katalog datert 2025-06-18. Foundry- og interaktive verter er fortsatt UNVERIFIED |
| Senere | Kontroller Beta-utvidelsene og målet for mars 2027 på nytt etter publisering | Utsatt til det finnes en stabil revisjon med tag, slik oppgaveteksten krever |

### Avstemt implementeringsgodkjenning

Serverens røykprøve for Nå-fasen var ikke hele anbefalingen i §3. Oppfølgingen
legger til SDK-klienten som tar hensyn til scenarioer, alle 32 påkrevde klient-
scenarioene, en separat klient-CI-jobb og lagrede resultater. Begrensningene i
[samsvarsdekningen](../.github/conformance/README.md#read-the-results-with-care)
skiller fortsatt full dekning av testfixturer fra den kanoniske serveren for testsettet, og
ikke-støttede informasjonsscenarioer fra påkrevde feil.

Tidligere åpne implementeringsoppføringer ble avstemt mot tilhørende commits
og kjøringsdokumentasjon. Oversettelsessporing er utelatt på brukerens forespørsel,
fordi oversettelser genereres automatisk.

## Åpne beslutninger og standardvalg

Vedlikeholderne bør bekrefte disse standardvalgene.

1. **Påkrevd interoperabilitetsport:** Python pluss TypeScript. Det kanoniske
   samsvarsmålet er Python-serveren i leksjon 3.17.
2. **Garanterte utvidelser:** Apps (Stable) og Tasks (Beta). Alt annet er
   valgfritt.
3. **Betalt skyutrulling:** valgfritt, ikke et vurdert læringsmål.
4. **Ingen garanti for hver celle:** Begrensningene i Javas utvidelser, de to vertsrelaterte
   forbeholdene og den manglende Go-modulen er oppgitt i funksjonsmatrisen.
5. **Samsvarsversjon:** Oppgaveteksten angav v0.1.16, som er eldre enn juli-
   kravsettet. Porten låser versjonen til `0.2.0-alpha.12` på `c37eec8` med
   `--requirements 2026-07-28`. Erstatt den med den første stabile utgaven som
   inneholder kravsettet fra juli.

### Merknader til vedlikeholderne

- TypeScript, C# og Rust `Auto` går tilbake til `initialize` etter en stdio
  `-32010`. Laboratorieoppgavene beskytter mot denne nedgraderingen; dette vernet er praksis, ikke en
  spesifikasjonsregel. Det er ennå ikke sendt inn noen sak til oppstrømsprosjektet.
- Den interne npm-proxyen vises i URL-ene i enkelte lock-filer. `resolved` URL-er.
- Aspire- og Foundry-eksemplene henter fortsatt inn eldre MCP-pakker transittivt.
- `openai==3.61.0` (en oppstrøms Dependabot-versjonsbinding) var ikke tilgjengelig på byggemaskinens
  speil; CI-installasjonen for modul 05 kunne ikke gjenskapes lokalt.
- markdownlint (standardreglene) viser ingen nye regelbrudd sammenlignet med basis-
  commiten, bortsett fra linjelengde (MD013, som allerede fantes i basisen,) og én MD034 i
  `08-BestPractices/tool-design/README.md`. Den e-postadressen uten omslag er med vilje:
  `test_lesson_readme_lists_every_fixture_request` kontrollerer at README-filen
  inneholder hver forespørsel for testfixturer ordrett.

## UNVERIFIED-elementer

| Element | Begrunnelse |
| --- | --- |
| Lokale Windows-kjøringer med Python 3.13.17 | Bare 3.13.14 var tilgjengelig lokalt; den observerte Linux-arbeidsflyten er konfigurert for 3.13.17 |
| Gjenoppretting fra offentlig npm og PyPI | Gjenopprettingene brukte et internt speil |
| Informasjonsscenarioer i klientporten | Sju uimplementerte utvidelses-/tilfeller etter lansering beholdes som ikke støttet og inngår ikke i vurderingen for juli. De påkrevde scenarioene testes |
| Inspector 2.17.0 | Krever en interaktiv nettleserøkt |
| APIM-policy | Ikke tatt i bruk; ville kreve en betalt gateway |
| ACA-distribusjon med to replikaer | Valgfritt, betalt alternativ |
| Ekte Entra eller Okta, SAML, PKCE-nettleserflyt | Kun lokale utstedere, med hensikt |
| Lokale Windows-eksempler i Rust som trenger en C-kompilator | Ingen kompilator på den lokale maskinen; CI-jobbene for eksemplene bestod på Linux med den angitte revisjonen |
| Verts­integrasjon for AI Toolkit i modul 10 | Den frakoblede CI-jobben for eksempelet bestod; det tester ikke den faktiske AI Toolkit-verten |
| Vertsrevisjoner for Foundry og interoperabilitet med interaktive verter | Den daterte fjernobservasjonen dekker bare det offentlige Learn-endepunktet og Python SDK-klienten; ingen leietakerendepunkter, ekte legitimasjon, Inspector eller VS Code ble brukt |
| Java 3.20: Spring AI `protocol: MODERN`; `-32022`, `-32020`, `-32021` fra en ekte peer | Testpakken bruker SDK-en direkte; ingen fryst peer sender disse feilene, så en stub-transport brukes til å dekke dem |
| Tasks-spesifikasjonen utover `ext-tasks@cc9aaac` | Beta-utvidelsen kan endres |
| Tasks i TypeScript eller Rust; Rust 3.18; abonnementer som ikke er i Python | Utenfor språkene som kreves i oppgaveteksten |

## Oppfølging av oversettelser

Utelatt på brukerens forespørsel: oversettelser genereres automatisk.
Ingen oversatte filer eller oversettelseskonfigurasjon ble endret.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->