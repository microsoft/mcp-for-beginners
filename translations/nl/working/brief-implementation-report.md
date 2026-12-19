# Productiekloof: implementatierapport

Deze les is gericht op [MCP-specificatie 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Rapportdatum:** 2026-12-05.
**Briefing:** "MCP voor beginners: waar de huidige cursus tekortschiet voor productie",
gecontroleerd op `063e064` tegen de stabiele revisie 2026-07-28.
**Branchbasis:** `063e06425d9eebc2074ab2c85810ecd13ea32140`.
**Reikwijdte:** Engelstalige bronnen in modules 00–12, hoofddocumenten en CI. Er is geen bestand onder
`translations/` of `translated_images/` bewerkt.

> [!NOTE]
> Dit rapport vervangt de uitspraken over openstaande hiaten in
> [de migratie-inventaris van 2026-07-28](mcp-2026-07-28-migration.md) waar de twee
> van elkaar verschillen. Die inventaris is ongewijzigd bewaard als gedateerde auditgeschiedenis.

## De resultaten lezen

**De ontbrekende client/serverpoort is nu geïmplementeerd.** Reconciliatie van het plan
op 5 december stelde vast dat de oorspronkelijke poort alleen servers testte. De vervolgactie
voegt alle 32 vereiste upstreamclientscenario's en een negatieve client toe, met
behouden bewijs. De 36 matrixrijen zijn OK volgens de criteria voor onderwijs/fixture
hieronder, geen certificering van productiegereedheid. Vijf canonieke
serverfouten zijn hersteld; **29 blijven expliciet als niet
geïmplementeerd binnen de lesreikwijdte**.

- **Getest** betekent dat een ingecheckte test het gedrag controleert en is geslaagd in de
  onderstaande omgeving.
- **Onderwezen** betekent dat een les de regel uitlegt, maar dat geen cursusvoorbeeld een
  uitvoerbaar oppervlak ervoor heeft. De reden wordt vermeld.
- **ONVERIFIEERD** betekent een controle die niet is uitgevoerd, met de reden.
- Een status OK in de matrix met hiaten betekent dat de aanbevolen actie uit de briefing is
  uitgevoerd en dat de fixture of test is geslaagd. Het certificeert niet elke
  implementatie in de cursus.

## Omgeving

| Tool | Gebruikte versie | Doel van de repository |
| --- | --- | --- |
| Python | 3.13.14 | 3.13.17 (niet beschikbaar op de buildmachine; ONVERIFIEERD voor de exacte patch) |
| `mcp` (Python SDK) | 2.3.0 | 2.3.0 |
| pytest | 9.2.0 | 9.2.0 |
| Node.js | 26.14.0 | 26.14.0 |
| .NET SDK | 10.0.404 | 10.0.404 |
| `ModelContextProtocol` (C#) | 2.4.1 | 2.4.1 |
| Java (Temurin) / Maven | 25.0.5.1 / 3.9.11 | 25.0.5.1+2 |
| Rust (`rustc`, `cargo`) / `rmcp` | 1.100.1 / 3.12.1 | 1.100.1 / 3.12.1 |
| Upstream-conformiteit | `@modelcontextprotocol/conformance@0.2.0-alpha.12` op `c37eec8` | Zie [conformiteitspinning](#open-decisions-and-defaults) |

Alle lokale uitvoeringen waren op Windows 11. Pakketten werden hersteld via een interne mirror; een
herstel vanaf publieke npm of PyPI is daarom ONVERIFIEERD.

De bovenstaande lokale omgeving verschilt van de
[waargenomen GitHub Actions-uitvoeringen](#observed-github-actions). De
[gedateerde externe waarnemingen](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md)
gebruikten dezelfde Python-client, zonder inloggegevens of toolaanroepen.

## Reproductie van sectie 10

| Opdracht | Resultaat |
| --- | --- |
| `python ./03-GettingStarted/17-stateless-core/test_protocol.py -- python ./03-GettingStarted/17-stateless-core/solution/python/server.py` | 5 tests OK, inclusief acceptatie van localhost/127.0.0.1 Origin en afwijzing van een externe Origin |
| `python ./03-GettingStarted/18-multi-round-trip/test_protocol.py -- python ./03-GettingStarted/18-multi-round-trip/solution/python/server.py` | 5 tests OK |
| `python -m pytest -q -p no:cacheprovider ./03-GettingStarted/samples/python/test_calculator.py ./03-GettingStarted/tests/python/test_mrtr.py` | 8 geslaagd |
| `python -m pytest -q -p no:cacheprovider ./03-GettingStarted/tests/python/test_protocol.py` | 18 geslaagd |
| `python -m pytest -q -p no:cacheprovider ./06-CommunityContributions/samples/python/test_csv_server.py` | 6 geslaagd |

Alle vijf opdrachten zijn op 5 december opnieuw uitgevoerd na de wijzigingen in de externe waarnemingen.
Na de wijziging voor loopback-Origin zijn de protocoltests van 3.17 en beide upstream
serveruitvoeringen opnieuw gedaan: de lesserver heeft 29 bekende, 0 onverwachte en 0 verouderde
baselinecontroles, en de referentie-fixture slaagt voor alle 37 vereiste scenario's
zonder baseline. De uitgebreide migratiesuite slaagde afzonderlijk voor **25 tests,
21 subtests**; de vijf waarnemingstests gebruiken alleen loopback of bevroren frames.

De HTTP-gereedheidscontrole van 3.18 loopt niet langer vast bij een koude eerste uitvoering. De oplossing
staat in [`readiness.py`](../../../03-GettingStarted/18-multi-round-trip/readiness.py);
geen enkele assertion is afgezwakt.

### Voorbeeld-CI- en taalsuites

De voorbeeldrunner is [`samples_ci.py`](../../../.github/scripts/samples_ci.py), aangestuurd
door [`samples.json`](../../../.github/samples.json). De eigen unittests slagen (55 OK,
inclusief selectie van de offline migratiesuite wanneer een externe opname verandert).
Dit zijn resultaten per suite, geen slagingspercentage voor de hele cursus.

| Ecosysteem | Resultaat | Niet uitgevoerd, en waarom |
| --- | --- | --- |
| npm (TypeScript) | Geslaagd | Geen |
| pip (Python) | Geslaagd | `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit` ONVERIFIEERD (vereist de host van AI Toolkit). De suiteopdracht van module 05 slaagt (33 geslaagd), maar de CI-installatie is ONVERIFIEERD omdat de mirror achterloopt `openai==3.61.0`, een upstream Dependabot-pinning |
| NuGet (.NET) | Geslaagd | Geen |
| Maven (Java) | Geslaagd | Geen |
| Cargo (Rust) | Geslaagd | `03-llm-client` en de `06-http-streaming` HTTP-server hebben een C-compiler nodig voor `ring`/`aws-lc-sys`; ONVERIFIEERD op deze machine |
| Upstream-conformiteit | Lokale vervolguitvoeringen: 32 vereiste clientscenario's geslaagd (402 controles); 37 vereiste fixture-serverscenario's geslaagd; beide negatieve controles mislukken precies zoals verwacht; canonieke server heeft 29 bekende, 0 onverwachte en 0 verouderde fouten | Eerdere GitHub Actions op `def2bac38` dekten alleen servers en 34 canonieke fouten; dit bevestigt de vervolgactie niet |

Een kale `pytest` in `05-AdvancedTopics` werd gebruikt om de labmappen te verzamelen
recursief, waarbij `client.py` en `server.py` namen met elkaar botsen.
[`05-AdvancedTopics/pytest.ini`](../../../05-AdvancedTopics/pytest.ini) beperkt dit nu
tot de modulesuite, overeenkomstig de CI-opdracht. De labs behouden hun eigen
`unittest` opdrachten.

### Waargenomen GitHub Actions

De [conformiteitsuitvoering](https://github.com/microsoft/mcp-for-beginners/actions/runs/47464520711)
is succesvol voltooid op **2026-12-05 om 01:58:02 UTC** voor
`def2bac38bfe60a1c4e59e6d28f708eaef134846`. De logboeken tonen:

- Canonieke server: 34 bekende fouten in de baseline, 0 onverwachte, 0 verouderde.
- Fixture-server: geen mislukte vereiste controles.
- Negatieve fixture: exitcode 1 bij precies de drie verwachte versiecontroles.

De [voorbeeld-CI-uitvoering](https://github.com/microsoft/mcp-for-beginners/actions/runs/47464520813)
voor diezelfde revisie is succesvol voltooid op **2026-12-05 om 02:08:12 UTC**:
alle **58 taken** zijn geslaagd (selectie plus 57 voorbeeldtaken). Dit omvat de
TypeScript-authenticatietests, wire-drivers, Python-/.NET-contracten en Java-/Rust-suites.
De workflow draaide op `ubuntu-24.04`; de vijf taaltaken van les 3.20, waaronder
de nieuwe offline tests voor externe waarnemingen, zijn geslaagd. Dit zijn resultaten van workflowtaken,
geen slagingspercentage van testgevallen voor de hele cursus.

Deze uitvoeringen vervangen het eerdere bewijs op `da9ffd081`, waaronder de
voormalige kanttekening over nog uit te voeren Linux-verificatie in het rapport. Ze bevestigen alleen de vermelde revisie;
noch een ingeplande taak, noch een geslaagde eerdere revisie certificeert een nieuwere commit.

### Vervolg op conformiteit, 5 december

De nieuwe [clientpoort](../.github/conformance/README.md#sdk-client-and-negative-client)
heeft geen baseline van fouten. Alle 32 vereiste scenario's slagen, waaronder de
negatieve issuergevallen, scope-uitbreiding, metadata, header-spiegeling en MRTR.
Zeven aanvullende informatieve scenario's worden door deze driver expliciet niet ondersteund;
de upstreamfouten daarvoor worden apart bewaard.

De client met ontbrekende metadata faalt alleen
`request-metadata:sep-2575-client-populates-meta`. Zeven runner-tests behandelen
ontbrekende resultaten, onverwachte successen en onjuiste fouten. Twee tests met een echte gateway
behandelen de herstelde abonnementenstroom en identiteitsmetadata. Alle vijf opdrachten uit §10
behouden hun geregistreerde aantallen geslaagde tests na de wijzigingen.

De canonieke baseline daalde van 34 naar 29 na herstel van gebufferde luister
reacties, toevoeging van replicaversiemetadata en ondersteuning van uitsluitend loopback-Origins
in de HTTP-taalimplementaties van 3.17.
Elk resterend item is aangeduid als `not implemented in lesson scope`; het
voorbeeld met twee tools stelt deze upstream-fixturemogelijkheden niet beschikbaar.
Afzonderlijk slaagt de volledige referentie-fixture voor alle 37 vereiste serverscenario's
zonder baseline. Dat fixtureresultaat certificeert het lesvoorbeeld niet.

De vastgepinde `json-schema-ref-no-deref` clientmock vereist een expliciet
geselecteerde oudere levenscyclus. Het slagen ervan bewijst veilige `$ref` afhandeling, geen ondersteuning van het wire-protocol van juli
. De driver registreert die uitzondering naast het overige wire-bewijs.

## Bijgewerkte matrix met hiaten

Elke rij behoudt de formulering van de briefing voor het betreffende gebied. Regelnummerverwijzingen in de briefing verwijzen
naar de gecontroleerde commit.

| Specificatiegebied | Was | Nu | Bewijs | Resterend of blokkade |
| --- | --- | --- | --- | --- |
| Moderne aanvraag-envelop en versie-fouten | OK | OK | Geannoteerde envelop in [eerste server](../03-GettingStarted/01-first-server/README.md); [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) controles `-32022` met `supported`/`requested` | Geen |
| Moet de client eerst ontdekken? | ONJUIST | OK | [Inspector](../03-GettingStarted/13-mcp-inspector/README.md) zegt nu "deze client ontdekt eerst" en toont twee geldige eerste verzoeken; [`test_transcript.py`](../../../03-GettingStarted/17-stateless-core/test_transcript.py) verstuurt `tools/list` als eerste moderne verzoek in vijf talen | Geen |
| Identiteitsvelden versus authenticatie | INCONSISTENT | OK | [Beveiliging](../02-Security/README.md) en [Kernconcepten](../01-CoreConcepts/README.md) zijn het eens: identiteit is een SHOULD en een voorbeeldconventie. [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py) `test_identity_comes_from_token_not_client_info_or_headers` | Geen |
| Stdio-compatibiliteit en terugval | OPPERVLAKKIG | OK | Bevroren peers in [les 3.20](../03-GettingStarted/20-migrate-legacy-peer/README.md); [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) (25 tests, inclusief waarborgen voor externe waarnemingen) plus TypeScript-, C-#, Rust- en Java-poorten. Toestemmingsfouten blijven gescheiden van terugval | Externe waarnemingen certificeren geen gehoste ondersteuning voor de versie van juli |
| Geen sessies; door de server uitgegeven handles | OK | OK | Formulering "claimticket" in [3.17](../03-GettingStarted/17-stateless-core/README.md); de handle van aanroeper A wordt geweigerd voor aanroeper B in [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) | Geen |
| Vereiste HTTP-headers en verouderde GET | OK | OK | Negatieve headergevallen hergebruikt in [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py), waaronder `test_tools_list_without_mcp_name_passes` | Geen |
| Spiegeling van aangepaste parameters en gatewaybeleid | OPPERVLAKKIG | OK | [Gatewaylab](../05-AdvancedTopics/mcp-gateway-policy/README.md): geannoteerde niet-geheime `region`, geldige/ongeldige annotaties, afwijkende body; Python (44 tests) en [TypeScript](../../../05-AdvancedTopics/mcp-gateway-policy/solution/typescript/test/gateway.test.ts) (27) | Het optionele APIM-beleid is niet toegepast op een live gateway (ONVERIFIEERD; geen betaalde resources) |
| Door SSE weggevallen respons, nieuwe pogingen | OPPERVLAKKIG | OK | Tests voor weggevallen gatewayrespons (een nieuwe aanvraag-ID herhaalt de schrijfbewerking niet); [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py); [realtime-traces](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | Realtime-traces gebruiken transporten in het geheugen |
| Abonnementen versus aanvraagmeldingen | OPPERVLAKKIG | OK | [Les 3.19](../03-GettingStarted/19-subscriptions/README.md): bevestiging, filter, abonnements-ID, verbreken en opnieuw luisteren, `test_graceful_close_then_relisten_and_refetch`; [wire-recorder](../../../03-GettingStarted/19-subscriptions/solution/python/wire_recorder.py) | alleen Python |
| Cachevelden en stabiele volgorde van tools | OK | OK | controles van 3.17; [`test_tool_design.py`](../../../08-BestPractices/tool-design/solution/python/test_tool_design.py) | Geen |
| Privécache, paginering, economie van promptcaching | OPPERVLAKKIG | OK | [Cachinglab](../04-PracticalImplementation/caching/README.md); [`test_caching.py`](../../../04-PracticalImplementation/samples/python/tests/test_caching.py) (13: koud/warm/verlopen aantallen, verschillende cursors, wisseling van aanroeper, één `listChanged` ongeldigmaking, MRTR wordt nooit gecachet, stabiliteit van promptprefix afzonderlijk gemeten); [TypeScript-port](../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) (8) | Stabiliteit van de promptprefix wordt gemeten in bytes, niet in cachehits van de provider |
| Resource- en gereserveerde fouten | OK | OK | Snelreferentie voor fouten in [de gids van 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) behandelt `-32021`, oude server `-32002` en het gereserveerde bereik | Geen |
| Verwijderde methoden en verouderde Logging | OK | OK | Opmerking over logniveaus op de referentiekaart; `ping` en `logging/setLevel` retourneren `404` met `-32601` in [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) | Geen |
| Tracepropagatie via de MCP-hop | ONDIEP | OK | W3C `traceparent`/`tracestate`/`baggage` beweringen in de gatewaytests; gecorreleerde traces tussen twee processen in [`test_two_replicas.py`](../../../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python/test_two_replicas.py) | Er wordt geen exporterbackend uitgevoerd |
| MRTR en `resultType` | OK | OK | [`test_result_type.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_result_type.py) wijst een onbekende waarde af en beperkt "afwezig betekent compleet" tot eerdere peers | Geen |
| URL-modus voor elicitation | ONDIEP | OK | [`test_url_mode.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_url_mode.py) (22): exacte bestemming, toestemming, geen prefetch, geen geheim in frames, opnieuw proberen voor de uitkomst, geen `elicitation/complete`; Java-pariteit [`UrlClientTest`](../../../03-GettingStarted/18-multi-round-trip/solution/java/src/test/java/com/microsoft/mcp/sample/mrtr/UrlClientTest.java) | Er wordt geen browser gestart; de bestemming is een loopback-fixture |
| Roots/Sampling als compatibiliteitsconcepten | OK | OK | [3.14](../03-GettingStarted/14-sampling/README.md) behoudt de URL en redirect; [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md) begint met expliciete argumenten; [5.6](../05-AdvancedTopics/mcp-sampling/README.md) is "Een model rechtstreeks aanroepen" | Geen |
| Generieke extensieonderhandeling | ONDIEP | OK | Dezelfde aanvraag met en zonder de extensie in [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py) en [`test_events.py`](../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/test_events.py); de terugvaloptie bij niet-ondersteuning van EMA | Geen |
| Releasebeleid voor extensies | VEROUDERD | OK | Experimental, Beta en Stable, en ondersteuning van pakket versus wire versus host, in [de gids van 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | Geen |
| Async Tasks | ONDIEP | OK | [Tasks-lab](../05-AdvancedTopics/mcp-tasks/README.md): opt-in, direct versus task, herstarten, pollen met jitter, `tasks/update`, terminale uitkomst, annuleerintentie, verkeerde aanroeper; Python (21 tests) en C# [`SelfTest.cs`](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/SelfTest.cs) | Tasks-specificatie vastgelegd op `ext-tasks@cc9aaac`; geen Tasks-lab voor TypeScript of Rust |
| MCP Apps | OK | OK | Vergelijking met host zonder UI in [3.15](../03-GettingStarted/15-mcp-apps/README.md) | Geen |
| Beheerde bedrijfsauthenticatie en M2M-extensie | ONTBREEKT | OK | [Optioneel onderdeel voor bedrijven](../05-AdvancedTopics/mcp-enterprise-auth/README.md): zeven HTTP-transcripten, Python (33 tests) en TypeScript (13); drie afzonderlijke doelgroepen, afwijzing van de verkeerde doelgroep en een terugvaloptie bij niet-ondersteuning | Alleen lokale uitgevers: echte Entra en Okta, SAML-assertions en de `server/discover` van de fixture zijn NIET GEVERIFIEERD |
| Skills, Server Cards, Events | ONTBREEKT | OK | [Vergelijkingspagina](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) met fase en datum; één afgebakend optioneel onderdeel in [`mcp-beta-extensions`](../05-AdvancedTopics/mcp-beta-extensions/README.md) (17 tests); kaart- en skillcontroles in [`test_discover_vs_trust.py`](../../../06-CommunityContributions/discover-vs-trust/solution/python/test_discover_vs_trust.py) | Skills worden alleen aan de hostzijde getest |
| OAuth, resource-metadata, CIMD/DCR | OK | OK | Registratievolgorde vermeld in [Beveiliging](../02-Security/README.md); de DCR-terugvaltest blijft behouden | Geen |
| RFC 9207-controles op verwarring tussen autorisatieservers | OK | OK | De les bevat een link naar de `flow.test.ts` casus en noemt de drie uitgevers | Geen |
| Scopes en stapsgewijze toegangsverhoging | ONDIEP | OK | Unie van scopes, begrensde nieuwe pogingen, weigering behoudt bestaande toegang: gatewaytests voor stapsgewijze toegangsverhoging | Geen PKCE-browserflow (NIET GEVERIFIEERD) |
| Vernieuwtokens en padgebaseerde ontdekking van uitgevers | ONDIEP | OK | Volgorde voor padgebaseerde ontdekking van uitgevers en een geweigerd vernieuwingstoken in de bedrijfstests; geen van beide verruimt de toegang | Geen |
| Token-passthrough, deputy, SSRF, diefstal van handles | OK | OK | "Kaping van state-handle" voor moderne endpoints in [Beveiliging](../02-Security/README.md) | Geen |
| Tool poisoning, geïnjecteerde tooluitvoer, toeleveringsketen | ONDIEP | OK | Offline gate in [ontdekken-versus-vertrouwen](../06-CommunityContributions/discover-vs-trust/README.md): gewijzigde beschrijving vereist nieuwe goedkeuring, uitvoer blijft data; controles voor toolontwerp | Geen |
| Register/ontdekking/publicatie | ONDIEP | OK | Lokaal `server.json` gevalideerd aan de hand van een vastgezette schema; pakketidentiteit en namespace met elkaar in overeenstemming gebracht; geen openbare inzending | Geen |
| Inspector, contracten en regressie | ONDIEP | OK | [`conformance.yml`](../../../.github/workflows/conformance.yml) omvat nu 32 vereiste scenario's voor SDK-clients en 37 vereiste scenario's voor fixtureservers, bewaarde wire-records en negatieve controles met exacte fouten voor beide rollen; [resultaten van vervolgcontroles](#conformance-follow-up-december-5) | De canonieke server behoudt 29 controles met het label `not implemented in lesson scope`; het schone resultaat van de fixture vormt geen certificering. Eén upstream-clientmock is expliciet verouderd; zeven informatieve scenario's worden niet door deze driver ondersteund. Inspector 2.17.0 blijft NIET GEVERIFIEERD |
| Opschaling, serverless en kosten/latentie | ONDIEP | OK | [Lab met twee replica's](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md): afzonderlijke processen, gedeelde opslag, hergebruikte replica, latentie en gecorreleerde traces (7 tests) | De ACA-implementatie is een optioneel onderdeel en is niet uitgevoerd (NIET GEVERIFIEERD; betaald) |
| Toolontwerp en gestructureerde resultaten | ONDIEP | OK | [Toolontwerp](../08-BestPractices/tool-design/README.md) (37 tests): array- en scalaire uitvoer, schemafout, begrensde samenstelling, alleen lokaal `$ref` | Bij de modeltoolkeuze wordt een deterministische stub gebruikt, geen live model |
| Lege pagineringscursor | OK | OK | Lege en ontbrekende cursors afzonderlijk getest in [`test_pagination.py`](../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) | Geen |
| Migratie tussen talen | INCONSISTENT | OK | Eén [gedeeld wire-transcript](../../../03-GettingStarted/17-stateless-core/wire-transcript.json); [kaarten](../../../03-GettingStarted/20-migrate-legacy-peer/cards) per taal; [mogelijkhedenmatrix](../03-GettingStarted/20-migrate-legacy-peer/capability-matrix.md) met [gedateerde Learn-opnamen](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md) en een verwachte niet-ondersteunde moderne probe | Go en Ruby zijn alleen referentienotities; gehoste Foundry-revisies blijven NIET GEVERIFIEERD |
| Richtlijnen voor bijdragers en actualiteit van bewijsmateriaal | VEROUDERD | OK | [AGENTS.md](../AGENTS.md) gebruikt 00–12, de C# rij 2.4.1 en een expliciete regel voor vervanging | Geen |

## Dekking van de normatieve checklist

| Checklistitem | Les | Test | Resultaat |
| --- | --- | --- | --- |
| M1 Geen sessies; handles geven geen autorisatie | [3.17](../03-GettingStarted/17-stateless-core/README.md), [Beveiliging](../02-Security/README.md) | [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) (aanroeper B krijgt de handle van aanroeper A niet toegewezen); [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) | Getest |
| M2 Geen initialisatie; per aanvraag `_meta`; `-32022` | [3.17](../03-GettingStarted/17-stateless-core/README.md), [eerste server](../03-GettingStarted/01-first-server/README.md) | [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py); [`test_transcript.py`](../../../03-GettingStarted/17-stateless-core/test_transcript.py) | Getest |
| M3 `server/discover`; regels voor stdio-probes | [3.20](../03-GettingStarted/20-migrate-legacy-peer/README.md), [3.13](../03-GettingStarted/13-mcp-inspector/README.md) | [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) en poorten | Getest |
| M4 `subscriptions/listen` | [3.19](../03-GettingStarted/19-subscriptions/README.md) | [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) | Getest (Python) |
| M5 Geen `ping`/`logging/setLevel`; per aanvraag `logLevel` | [gids van 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py); [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py) | Getest |
| M6 Tasks opt-in; ophalen/bijwerken/annuleren | [Tasks-lab](../05-AdvancedTopics/mcp-tasks/README.md) | [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py); [`SelfTest.cs`](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/SelfTest.cs) | Getest |
| M7 MRTR `input_required`, nieuwe ID, ondoorzichtige gebonden status | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_protocol.py`](../../../03-GettingStarted/18-multi-round-trip/test_protocol.py); [`test_mrtr.py`](../../../03-GettingStarted/tests/python/test_mrtr.py) | Getest |
| M8 `resultType`; onbekende waarde afgewezen; afwezig alleen voor oudere peers | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_result_type.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_result_type.py) | Getest |
| M9 Geen SSE-hervatting; nieuwe ID; veiligheid van herhaling op applicatieniveau | [Gateway-lab](../05-AdvancedTopics/mcp-gateway-policy/README.md), [sidecars](../08-BestPractices/reliability-sidecars/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) | Getest |
| m1 Onderhandeling over extensies | [Tasks-lab](../05-AdvancedTopics/mcp-tasks/README.md), [Beta-keuzevak](../05-AdvancedTopics/mcp-beta-extensions/README.md) | [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py); [`test_events.py`](../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/test_events.py) | Getest |
| m2 W3C-tracesleutels in `_meta` | [Gateway-lab](../05-AdvancedTopics/mcp-gateway-policy/README.md), [twee replica's](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`test_two_replicas.py`](../../../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python/test_two_replicas.py) | Getest |
| m3 Deterministische `tools/list` volgorde | [3.17](../03-GettingStarted/17-stateless-core/README.md) | [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) | Getest |
| m4 `Mcp-Method`, `Mcp-Name`, `Mcp-Param-*`; `400`/`-32020`; geen inloggegevens | [Gateway-lab](../05-AdvancedTopics/mcp-gateway-policy/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`gateway.test.ts`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/typescript/test/gateway.test.ts) | Getest |
| m5 `ttlMs`/`cacheScope`; privé-caches; TTL is geen polling | [Caching-lab](../04-PracticalImplementation/caching/README.md) | [`test_caching.py`](../../../04-PracticalImplementation/samples/python/tests/test_caching.py); [`cache.test.ts`](../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) | Getest |
| m6 Ontbrekende resource `-32602`; oude versie accepteren `-32002` | [gids van 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py); [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) | `-32602` getest; accepteren van `-32002` wordt onderwezen (geen fixture voor oude resourceserver) |
| m7 RFC 9207 `iss` | [Beveiliging](../02-Security/README.md) | `02-Security/samples/cimd-dcr-auth/test/flow.test.ts`; bedrijfstests | Getest |
| m8 DCR `application_type` | [Beveiliging](../02-Security/README.md), [bedrijfstranscript 07](../05-AdvancedTopics/mcp-enterprise-auth/transcripts/07-client-registration.md) | `cimd-dcr-auth` DCR-test; [`test_enterprise_auth.py`](../../../05-AdvancedTopics/mcp-enterprise-auth/solution/python/test_enterprise_auth.py) | Getest |
| m9 Inloggegevens gekoppeld aan uitgever | [Beveiliging](../02-Security/README.md) | `flow.test.ts`; bedrijfstests in Python en TypeScript | Getest |
| m10 JSON Schema 2020-12; elke JSON-waarde; geen netwerk `$ref`; begrensde compositie | [Toolontwerp](../08-BestPractices/tool-design/README.md) | [`test_tool_design.py`](../../../08-BestPractices/tool-design/solution/python/test_tool_design.py); tests voor uitvoerschema's 3.20 | Getest |
| m11 Nee `elicitation/complete`; URL-modus voor gevoelige invoer | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_url_mode.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_url_mode.py) | Getest |
| m12 Fouttoewijzing | [gids van 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | `-32020` gateway, `-32021` Tasks, `-32022` 3.17 | Getest; "never emit `-32002` of `-32042`" wordt onderwezen |
| D1 Roots, sampling, protocolregistratie | [3.14](../03-GettingStarted/14-sampling/README.md), [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md), [5.6](../05-AdvancedTopics/mcp-sampling/README.md) | Geteste vervangingen: expliciete weigering van een handle in `test_advanced.py`; per verzoek `logLevel` in [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py) | Geteste vervangingen; de geschiktheidsdatum 2027-07-28 wordt onderwezen, niet als belofte tot verwijdering |
| D2 Oude HTTP+SSE | [gids van 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | Oude onbewerkte `404` in `05-AdvancedTopics/tests/conftest.py` | Getest |
| D3 Sampling `includeContext` | [5.6](../05-AdvancedTopics/mcp-sampling/README.md) | Geen | Onderwezen: geen huidig voorbeeld verstuurt Sampling |
| D4 Alleen DCR-compatibiliteit | [Beveiliging](../02-Security/README.md) | DCR-fallbacktest behouden | Getest |
| PR 2710 numerieke grenzen | [gids van 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | Geen | Onderwezen: een oplossing voor een schemagenerator zonder runtime-oppervlak |
| SEP-2596-levenscyclus, SEP-1850-proces | [gids van 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | Geen | Onderwezen als proces, niet als RPC's |
| SEP-2207-vernieuwingstokens | [Enterprise-keuzevak](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | Test voor geweigerd vernieuwingstoken | Getest |
| SEP-2350-scope-accumulatie | [Gateway-lab](../05-AdvancedTopics/mcp-gateway-policy/README.md) | Step-up-tests | Getest |
| SEP-2351-volgorde van AS-metadata | [Enterprise-keuzevak](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | Test met issuer-pad | Getest |
| PR 2463-lijst = geautoriseerde set, mag leeg zijn | [gids van 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md), [cachelab](../04-PracticalImplementation/caching/README.md) | Wisselen van aanroeper in `test_caching.py` | Onderwezen; lijsten per aanroeper worden getest, een lege geautoriseerde lijst niet |
| Paginering: lege cursor, één scope, jitter/back-off | [Paginering](../04-PracticalImplementation/pagination/README.md) | [`test_pagination.py`](../../../04-PracticalImplementation/samples/python/tests/test_pagination.py); `test_poll_delay_adds_bounded_jitter_and_backs_off_without_a_suggestion` | Getest |
| Annulering en HTTP-framing | [Protocolfuncties](../05-AdvancedTopics/mcp-protocol-features/README.md) | `test_http_request_contract_and_boundary` (`404` + `-32601`, `202` leeg) | Getest |
| SSE-keep-alives, `X-Accel-Buffering: no` | [Protocolfuncties](../05-AdvancedTopics/mcp-protocol-features/README.md) | `test_progress_commits_an_unbuffered_sse_response_and_plain_results_stay_json` | Getest |
| levensduur van stdio, afsluiten, uniciteit van aanvraag-ID's | [3.18](../03-GettingStarted/18-multi-round-trip/README.md), [realtime](../05-AdvancedTopics/mcp-realtimestreaming/README.md) | tests voor sluiten van stdin; aanvraag-ID-test in [`test_traces.py`](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | Getest |
| Geen geheimen in formulieren; Roots dwingen niets af; completions beperkt tot 100 | [3.18](../03-GettingStarted/18-multi-round-trip/README.md), [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md) | Tests met geheimen in frames in `test_url_mode.py` | Formulieren getest; de limiet van 100 wordt onderwezen (geen cursusvoorbeeld implementeert completion) |
| SEP-2484 is een SEP-poort | [README voor conformiteit](../.github/conformance/README.md) | Geen | Onderwezen |
| Uitbreiding: Apps (Stabiel) | [3.15](../03-GettingStarted/15-mcp-apps/README.md) | Bestaand Apps-hostproject | Onderwezen met vergelijking met een host zonder UI |
| Uitbreiding: EMA, Client Credentials (Stabiel) | [Enterprise-keuzevak](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | [`test_enterprise_auth.py`](../../../05-AdvancedTopics/mcp-enterprise-auth/solution/python/test_enterprise_auth.py) | Getest (lokale issuers) |
| Uitbreiding: Tasks (Bèta) | [Tasks-lab](../05-AdvancedTopics/mcp-tasks/README.md) | `Mcp-Name` is de taak-ID; annuleren is niet voltooien | Getest |
| Uitbreiding: Skills, Server Cards, Events (Bèta) | [Vergelijkingspagina](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) | `test_discover_vs_trust.py`; `test_events.py` | Getest (keuzevak) |
| Uitbreiding: experimenteel | [Vergelijkingspagina](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) | Geen | Onderwezen: versies vastzetten, alleen keuzevakken |

## Samenvatting van wijzigingen

| Korte sectie | Onderdeel | Wat is gewijzigd | Bestanden | Tests | Resultaat |
| --- | --- | --- | --- | --- | --- |
| §1, §6.1 | Lacune 1: privécaching | Cacheclient met twee principals; één `listChanged` ongeldigmaking; MRTR wordt nooit gecachet | [`caching/`](../04-PracticalImplementation/caching/README.md) | `test_caching.py` (13), `cache.test.ts` (8) | Geslaagd |
| §1, §6.2 | Lacune 2: luisteren en herstellen | Les 3.19 met twee vastgelegde streams, opnieuw luisteren en een bewerkingssleutel | [`19-subscriptions/`](../03-GettingStarted/19-subscriptions/README.md) | `test_subscriptions.py` (14) | Geslaagd |
| §1, §6.3 | Lacune 3: duurzame Tasks | Tasks-lab in Python en C# (Tasks-pakket 2.4.1) | [`mcp-tasks/`](../05-AdvancedTopics/mcp-tasks/README.md) | `test_tasks.py` (21), `SelfTest.cs` | Geslaagd |
| §1, §6.5 | Lacune 4: gateway | `x-mcp-header` spiegeling, geverifieerd beleid, step-up en W3C-trace | [`mcp-gateway-policy/`](../05-AdvancedTopics/mcp-gateway-policy/README.md) | Python 44, TypeScript 27 | Geslaagd |
| §1, §6.7 | Lacune 5: migratiepoort | Les 3.20 met vastgezette peers in vijf talen | [`20-migrate-legacy-peer/`](../03-GettingStarted/20-migrate-legacy-peer/README.md) | Python 25; TypeScript 30; C# 7; Rust 13; Java 19 | Geslaagd |
| §2 | SDK-migratiekaarten | Kaarten voor TypeScript, Python, C#, Rust en Java; Go/Ruby-referentienotitie; opmerkingen over niveaus en tooling | [`cards/`](../../../03-GettingStarted/20-migrate-legacy-peer/cards) | Les 3.20-suites | Geslaagd |
| §2, §4 | C# 2.4.1 | Vastgezette versies gewijzigd van 2.4.0 na regressieruns; Tasks-pakket toegevoegd | `.csproj` bestanden onder modules 03–05 | NuGet-suites | Geslaagd |
| §3 | Rijen van de lacunematrix | Alle 36 rijen nu OK met resterende opmerkingen | Zie [lacunematrix](#updated-gap-matrix) | Zoals vermeld | Geslaagd |
| §4 | Gereedheidscontrole 3.18 | De controle wacht op een echte respons; geen bewering afgezwakt | [`readiness.py`](../../../03-GettingStarted/18-multi-round-trip/readiness.py) | uitvoering §10 | Geslaagd |
| §4 | Java- en Rust-pariteit | Alleen Java 3.17-kern/3.18-fixtures en de Java 3.20-poort voor oude peers; Rust 3.17 met de Discover-selectie | `17-stateless-core/solution/{java,rust}`, `18-multi-round-trip/solution/java`, `20-migrate-legacy-peer/solution/java` | Maven- en Cargo-suites | Geslaagd |
| §4 | Voorbehouden voor gehoste omgevingen | Foundry-pagina's vermelden dat de revisie van een gehost endpoint niet is geattesteerd | [`16-foundry-toolbox`](../03-GettingStarted/16-foundry-toolbox/README.md), [`mcp-foundry-toolbox`](../05-AdvancedTopics/mcp-foundry-toolbox/README.md) | Geen (proza) | Voltooid |
| §5 | 3.14, 5.4, 5.6, 3.2, 3.13 | Oude navigatielabels verwijderd, URL's behouden; levenscycluszinnen herschreven | Les-README's | Geen (proza) | Voltooid |
| §5 | Realtime en sidecars | "Vraag het later opnieuw", "laat me weten wanneer het verandert", "vertel me hoe het gaat" naast elkaar, elk met één fouttrace | [`traces/`](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | `test_traces.py` (20) | Geslaagd |
| §6.4 | Toestemming voor URL-modus | Formulier- versus URL-modus, exacte bestemming, toestemming, geen prefetch, opnieuw proberen voor resultaat | `18-multi-round-trip/solution/{python,java}` | `test_url_mode.py` (22), `UrlClientTest` | Geslaagd |
| §6.6 | Discover is geen vertrouwen | Registry, Server Cards, `server/discover` en `tools/list` vergeleken; lokaal `server.json` | [`discover-vs-trust/`](../06-CommunityContributions/discover-vs-trust/README.md) | `test_discover_vs_trust.py` (37) | Geslaagd |
| §6.8 | Enterprise-keuzevak | Gebruikersdelegatie, M2M, EMA ID-JAG, drie doelgroepen, fallback | [`mcp-enterprise-auth/`](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | Python 33, TypeScript 13 | Geslaagd |
| §6.9 | Twee replica's | Afzonderlijke processen, gedeelde opslag, hergebruikte replica, latentie en traces | [`two-replicas/`](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | `test_two_replicas.py` (7) | Geslaagd; ACA NIET GEVERIFIEERD |
| §3 | Toolontwerp | Gestructureerde resultaten en schemaveiligheid | [`tool-design/`](../08-BestPractices/tool-design/README.md) | `test_tool_design.py` (37) | Geslaagd |
| §3 | Bèta-uitbreidingen | Vergelijking met faselabels en één Events-keuzevak | [`mcp-beta-extensions/`](../05-AdvancedTopics/mcp-beta-extensions/README.md) | `test_events.py` (17) | Geslaagd |
| §3, §7 | Conformiteitspoort | Vastgezette client- en serversuites; negatieve controles; streaming/identiteit/oorsprongherstel in canonieke server | [`conformance.yml`](../../../.github/workflows/conformance.yml), [`client.py`](../../../.github/conformance/client.py), [gateway](../../../03-GettingStarted/17-stateless-core/solution/python/server.py) | 32 clientscenario's, 37 fixture-serverscenario's, beide negatieve controles en gateway-regressietests | Fixture slaagt probleemloos; het lesvoorbeeld behoudt 29 expliciet afgebakende basiscontroles |
| §7 Later | Gedateerde waarnemingen op afstand | Een geweigerde discovery-controle in juli vastgelegd en een onafhankelijk gekozen legacy-verbinding die 2025-06-18 onderhandelde; geen inloggegevens of toolaanroepen | [`remote-observations/`](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md), [`observe_learn.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/observe_learn.py) | Vijf `RemoteObservationTests` in de migratiesuite met 25 tests; alleen lokale peers en behouden frames | Geslaagd; geen bewering over ondersteuning op afstand in juli |
| §8 | Dekking | Elk checklistitem in kaart gebracht | Zie [dekking](#coverage-of-the-normative-checklist) | Zoals vermeld | Voltooid |
| §0.7 | Richtlijnen voor bijdragers | Scope 00–12, SDK-tabel met datums, regel voor vervanging | [AGENTS.md](../AGENTS.md), [changelog](../changelog.md) | Geen (proza) | Voltooid |
| §10 | Oplossing voor collectie | Onbewerkt `pytest` in module 05 voert alleen de modulesuite uit | [`pytest.ini`](../../../05-AdvancedTopics/pytest.ini) | 33 geslaagd | Geslaagd |

## Definities van voltooiing voor de roadmap

| Fase | Definitie van voltooiing | Status |
| --- | --- | --- |
| Nu | Geen universele handshake- of eerste-aanroepclaim in het leertraject | Voldaan: Inspector- en clientlessen herschreven; gedeeld transcript verstuurt `tools/list` eerste |
| Nu | De cachetest faalt als sleutels tussen principals worden gedeeld | Voldaan: `test_caching.py` partitionerings- en aanroeperwisseltests |
| Nu | CI vermeldt de exacte upstream-versie, revisie en het scenario; een negatieve fixture laat de taak mislukken | Voldaan: `conformance.yml` versie, revisie en vereistenverzameling vastgezet; `broken_server.py` mislukt `sep-2575`. [bewijs van GitHub Actions](#observed-github-actions) bij de vermelde revisie |
| Nu | .NET-patch geëvalueerd | Voldaan: 2.4.1 beoordeeld en pins bijgewerkt |
| Volgende | Twee afzonderlijke stromen vastgelegd | Voldaan: 3.19-wire recorder |
| Volgende | Een taak blijft bestaan na een clientherstart; Tasks ongebruikt zonder opt-in | Voldaan: `test_tasks.py` |
| Volgende | Header/bodyconsistentie en identiteit geverifieerd | Voldaan: gatewaytests |
| Volgende | Geen enkele test vereist productiegegevens | Alleen lokale issuers, loopback-peers en bevroren gegevens |
| Later | Capabilitymatrix met bewijs of een reden voor NIET GEVERIFIEERD voor elke cel | Voldaan: [capabilitymatrix](../03-GettingStarted/20-migrate-legacy-peer/capability-matrix.md) |
| Later | Gedateerde externe waarnemingen | Voldaan voor het openbare Learn-eindpunt: [UTC-gedateerde frames en reproductie](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md) maken onderscheid tussen de verwachte niet-ondersteunde probe van juli en een catalogus van 2025-06-18. Foundry- en interactieve hosts blijven NIET GEVERIFIEERD |
| Later | Controleer Beta-extensies en de doelstelling van maart 2027 opnieuw na publicatie | Uitgesteld totdat er een getagde stabiele revisie bestaat, zoals de briefing vereist |

### Afgestemde acceptatie van de implementatie

De server-smoketestpoort van de Nu-fase was niet de volledige aanbeveling van §3. De
vervolgstap levert de scenariobewuste SDK-client, alle 32 vereiste client
scenario's, een afzonderlijke client-CI-taak en bewaarde resultaten. De
[conformiteitsbeperkingen](../.github/conformance/README.md#read-the-results-with-care)
maken nog steeds onderscheid tussen volledige fixturedekking voor de canonieke
basketserver en niet-ondersteunde informatieve scenario's enerzijds en vereiste fouten anderzijds.

Eerder openstaande implementatie-items zijn afgestemd op hun commits
en uitvoeringsbewijs. De vertaalregistratie is op verzoek van de gebruiker
uitgesloten, omdat vertalingen automatisch worden gegenereerd.

## Openstaande beslissingen en standaardinstellingen

Onderhouders moeten deze standaardinstellingen bevestigen.

1. **Vereiste interoperabiliteitspoort:** Python plus TypeScript. Het canonieke
   conformiteitsdoel is de Python-server van les 3.17.
2. **Gegarandeerde extensies:** Apps (Stabiel) en Tasks (Bèta). Al het overige is
   optioneel.
3. **Betaalde clouddistributie:** optioneel, geen beoordeeld resultaat.
4. **Geen belofte voor elke cel:** De extensiebeperkingen van Java, de twee gehoste
   kanttekeningen en de ontbrekende Go-module staan vermeld in de capabilitymatrix.
5. **Conformiteitspin:** de briefing noemde v0.1.16, dat dateert van vóór de vereisteset van juli. De poort pint
   op `0.2.0-alpha.12` op `c37eec8` met
   `--requirements 2026-07-28`. Vervang deze door de eerste stabiele release die
   de set van juli bevat.

### Opmerkingen voor beheerders

- TypeScript, C# en Rust `Auto` vallen terug op `initialize` na een stdio
  `-32010`. De labs beschermen tegen die terugval; deze bescherming is praktijk, geen
  regel uit de specificatie. Er is nog geen upstream-issue ingediend.
- De interne npm-proxy komt voor in de URL's van sommige lockbestanden `resolved` URL's.
- Aspire- en Foundry-voorbeelden halen nog oudere MCP-pakketten transitief op.
- `openai==3.61.0` (een upstream Dependabot-pin) stond niet op de
  mirror van de bouwmachine; de CI-installatie van module 05 kon lokaal niet worden gereproduceerd.
- markdownlint (standaardregels) levert geen nieuwe regelmeldingen op vergeleken met de basis
  commit, behalve regellengte (MD013, de bestaande basislijn) en één MD034 in
  `08-BestPractices/tool-design/README.md`. Dat kale e-mailadres is met opzet behouden:
  `test_lesson_readme_lists_every_fixture_request` controleert of de README
  elk fixtureverzoek letterlijk bevat.

## Items die NIET GEVERIFIEERD zijn

| Item | Reden |
| --- | --- |
| Lokale Windows-uitvoeringen met Python 3.13.17 | Lokaal was alleen 3.13.14 beschikbaar; de waargenomen Linux-workflow is ingesteld op 3.13.17 |
| Herstelacties van de openbare npm- en PyPI-registers | Bij het herstellen is een interne mirror gebruikt |
| Informatieve scenario's van de clientpoort | Zeven niet-geïmplementeerde extensie-/post-releasescenario's zijn behouden als niet-ondersteund en tellen niet mee voor juli. De vereiste scenario's worden getest |
| Inspector 2.17.0 | Vereist een interactieve browsersessie |
| APIM-beleid | Niet toegepast; hiervoor zou een betaalde gateway nodig zijn |
| ACA-implementatie met twee replica's | Optionele betaalde keuze |
| Echte Entra of Okta, SAML, PKCE-browserflow | Uitsluitend lokale issuers, bewust zo ontworpen |
| Lokale Rust-voorbeelden voor Windows waarvoor een C-compiler nodig is | Geen compiler op de lokale machine; de voorbeeld-CI-taken zijn op Linux geslaagd bij de vermelde revisie |
| Hostintegratie met AI Toolkit van module 10 | De offline voorbeeld-CI-taak is geslaagd; daarmee wordt de echte AI Toolkit-host niet getest |
| Gehoste Foundry-revisies en interoperabiliteit met interactieve hosts | De gedateerde externe waarneming betreft alleen het openbare Learn-eindpunt en de Python SDK-client; er is geen tenant-eindpunt, echte referentie, Inspector of VS Code gebruikt |
| Java 3.20: Spring AI `protocol: MODERN`; `-32022`, `-32020`, `-32021` van een echte peer | De suite gebruikt de SDK rechtstreeks; geen bevroren peer verzendt die fouten, dus een stubtransport dekt ze af |
| Tasks-specificatie buiten `ext-tasks@cc9aaac` | De Beta-extensie kan veranderen |
| TypeScript- of Rust-Tasks; Rust 3.18; niet-Python-abonnementen | Buiten de vereiste talen van de briefing |

## Vervolg voor vertalingen

Op verzoek van de gebruiker uitgesloten: vertalingen worden automatisch gegenereerd.
Er zijn geen vertaalde bestanden of vertaalconfiguraties gewijzigd.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->