# Produktionsgaprapport: implementeringsrapport

Den här lektionen riktar in sig på [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Rapportdatum:** 2026-12-05.
**Brief:** ”MCP for Beginners: where the current course stops short of production”,
granskad `063e064` mot den stabila revisionen 2026-07-28.
**Grenbas:** `063e06425d9eebc2074ab2c85810ecd13ea32140`.
**Omfattning:** Engelska källor i modulerna 00–12, rotdokument och CI. Ingen fil under
`translations/` eller `translated_images/` har redigerats.

> [!NOTE]
> Den här rapporten ersätter de öppna gapbeskrivningarna i
> [migrationsinventeringen daterad 2026-07-28](mcp-2026-07-28-migration.md) där de två
> inte överensstämmer. Inventeringen bevaras oförändrad som daterad granskningshistorik.

## Så läser du resultaten

**Den saknade klient/servergrinden är nu implementerad.** Avstämning mot planen
den 5 december visade att den ursprungliga grinden endast testade servrar. Uppföljningen
lägger till alla 32 obligatoriska uppströmsscenarier för klienter och en negativ klient, med
bevarade testresultat. De 36 matrismodulerna är OK enligt undervisningsfixturens/kriterier
nedan, inte en certifiering av produktionsberedskap. Fem kanoniska
serverfel åtgärdades; **29 anges fortfarande uttryckligen som inte
implementerade inom lektionens omfattning**.

- **Testat** innebär att ett incheckat test utövar beteendet och godkändes i
  miljön nedan.
- **Undervisas** innebär att en lektion förklarar regeln, men att inget kursprov har en
  körbar yta för den. Orsaken anges.
- **UNVERIFIED** innebär en kontroll som inte kördes, med angiven orsak.
- Statusen OK i gaptabellen innebär att den rekommenderade åtgärden i rapporten
  genomfördes och att dess fixtur eller test godkändes. Det certifierar inte varje
  implementation i kursen.

## Miljö

| Verktyg | Använd version | Mål i arkivet |
| --- | --- | --- |
| Python | 3.13.14 | 3.13.17 (inte tillgängligt på byggmaskinen; UNVERIFIED för den exakta ändringen) |
| `mcp` (Python SDK) | 2.3.0 | 2.3.0 |
| pytest | 9.2.0 | 9.2.0 |
| Node.js | 26.14.0 | 26.14.0 |
| .NET SDK | 10.0.404 | 10.0.404 |
| `ModelContextProtocol` (C#) | 2.4.1 | 2.4.1 |
| Java (Temurin) / Maven | 25.0.5.1 / 3.9.11 | 25.0.5.1+2 |
| Rust (`rustc`, `cargo`) / `rmcp` | 1.100.1 / 3.12.1 | 1.100.1 / 3.12.1 |
| Uppströmskonformitet | `@modelcontextprotocol/conformance@0.2.0-alpha.12` vid `c37eec8` | Se [konformitetens versionslåsning](#open-decisions-and-defaults) |

Alla lokala körningar gjordes på Windows 11. Paketåterställningar använde en intern spegel, så en
offentlig npm- eller PyPI-återställning är UNVERIFIED.

Den lokala miljön ovan är skild från
[de observerade GitHub Actions-körningarna](#observed-github-actions). De
[daterade fjärrobservationerna](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md)
använde samma Python-klient, utan autentiseringsuppgifter eller verktygsanrop.

## Reproduktion av avsnitt 10

| Kommando | Resultat |
| --- | --- |
| `python ./03-GettingStarted/17-stateless-core/test_protocol.py -- python ./03-GettingStarted/17-stateless-core/solution/python/server.py` | 5 tester OK, inklusive godkännande av localhost/127.0.0.1 Origin och avvisning av extern Origin |
| `python ./03-GettingStarted/18-multi-round-trip/test_protocol.py -- python ./03-GettingStarted/18-multi-round-trip/solution/python/server.py` | 5 tester OK |
| `python -m pytest -q -p no:cacheprovider ./03-GettingStarted/samples/python/test_calculator.py ./03-GettingStarted/tests/python/test_mrtr.py` | 8 godkända |
| `python -m pytest -q -p no:cacheprovider ./03-GettingStarted/tests/python/test_protocol.py` | 18 godkända |
| `python -m pytest -q -p no:cacheprovider ./06-CommunityContributions/samples/python/test_csv_server.py` | 6 godkända |

Alla fem kommandon kördes igen den 5 december efter ändringarna av fjärobservationerna.
Efter ändringen för loopback-Origin kördes protokolltesterna för 3.17 och båda uppströms
serverkörningarna igen: lektionsservern har 29 kända, 0 oväntade och 0 inaktuella
baslinjekontroller, och referensfixturen godkänner alla 37 obligatoriska scenarier
utan baslinje. Den utökade migrationssviten godkände separat **25 tester,
21 deltester**; dess fem observationstester använder endast loopback eller frysta ramar.

Beredskapskontrollen för HTTP i 3.18 får inte längre timeout vid en kall första körning. Korrigeringen
finns i [`readiness.py`](../../../03-GettingStarted/18-multi-round-trip/readiness.py);
inget påstående har försvagats.

### Exempel på CI- och språkpaket

Exempelköraren är [`samples_ci.py`](../../../.github/scripts/samples_ci.py), som drivs
av [`samples.json`](../../../.github/samples.json). Dess egna enhetstester godkänns (55 OK,
inklusive val av offline-migrationssviten när en fjärrinsamling ändras).
Det här är resultat per svit, inte en godkännandegrad för hela kursen.

| Ekosystem | Resultat | Inte kört, och varför |
| --- | --- | --- |
| npm (TypeScript) | Godkänt | Inget |
| pip (Python) | Godkänt | `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit` UNVERIFIED (kräver AI Toolkit-värden). Svitskommandot för modul 05 godkänns (33 godkända), men CI-installationen är UNVERIFIED eftersom spegeln ligger efter `openai==3.61.0`, en uppströms Dependabot-låsning |
| NuGet (.NET) | Godkänt | Inget |
| Maven (Java) | Godkänt | Inget |
| Cargo (Rust) | Godkänt | `03-llm-client` och `06-http-streaming` HTTP-servern behöver en C-kompilator för `ring`/`aws-lc-sys`; UNVERIFIED på den här maskinen |
| Uppströmskonformitet | Uppföljande lokala körningar: 32 obligatoriska klients scenarier godkänns (402 kontroller); 37 obligatoriska scenarier för fixturservern godkänns; båda negativa kontrollerna misslyckas precis som förväntat; den kanoniska servern har 29 kända, 0 oväntade och 0 inaktuella fel | Tidigare GitHub Actions vid `def2bac38` omfattade endast servrar och 34 kanoniska fel; den intygar inte uppföljningen |

En fristående `pytest` i `05-AdvancedTopics` användes tidigare för att samla in labbmapparna
rekursivt, där `client.py` och `server.py` namn kolliderar.
[`05-AdvancedTopics/pytest.ini`](../../../05-AdvancedTopics/pytest.ini) begränsar det nu
till moduls viten, i enlighet med CI-kommandot. Labben har egna
`unittest` kommandon.

### Observerade GitHub Actions

Den [konformitetskörningen](https://github.com/microsoft/mcp-for-beginners/actions/runs/47464520711)
slutfördes utan fel den **2026-12-05 kl. 01:58:02 UTC** för
`def2bac38bfe60a1c4e59e6d28f708eaef134846`. Loggarna visar:

- Kanonisk server: 34 baslinjelagda kända fel, 0 oväntade, 0 inaktuella.
- Fixturserver: inga misslyckade obligatoriska kontroller.
- Negativ fixtur: avslutskod 1 för exakt de tre förväntade versionskontrollerna.

Den [exempel-CI-körningen](https://github.com/microsoft/mcp-for-beginners/actions/runs/47464520813)
för samma revision slutfördes utan fel den **2026-12-05 kl. 02:08:12 UTC**:
alla **58 jobb** lyckades (valet plus 57 exempeljobb). Detta omfattar
TypeScript-autentiseringstester, wire-drivrutiner, Python-/.NET-kontrakt och Java-/Rust-sviter.
Arbetsflödet kördes på `ubuntu-24.04`; de fem språkjobben för lektion 3.20, inklusive
de nya offline-testerna för fjärobservation, godkändes. Det här är resultat för
arbetsflödesjobb, inte en godkännandegrad för testfall i hela kursen.

Dessa körningar ersätter de tidigare beläggen vid `da9ffd081`, inklusive rapportens
tidigare reservation om väntande Linux-verifiering. De intygar endast den angivna revisionen;
varken ett köat jobb eller ett godkänt resultat för en äldre revision intygar en nyare incheckning.

### Uppföljning av konformitet, 5 december

Den nya [klientgrinden](../.github/conformance/README.md#sdk-client-and-negative-client)
har ingen felbaslinje. Alla 32 obligatoriska scenarier godkänns, inklusive
negativa utfärdarscenarier, upptrappning av omfattning, metadata, spegling av headrar och MRTR.
Sju ytterligare informationsscenarier stöds uttryckligen inte av den här
drivrutinen; deras uppströmsfel bevaras separat.

Klienten med saknade metadata misslyckas endast med
`request-metadata:sep-2575-client-populates-meta`. Sju körartester täcker
saknade resultat, oväntade godkännanden och felaktiga fel. Två tester mot en riktig gateway
täcker den åtgärdade prenumerationsströmmen och identitetsmetadata. Alla fem kommandon i §10
behåller sina registrerade godkännandeantal efter ändringarna.

Den kanoniska baslinjen minskade från 34 till 29 efter att buffrade lyssnarsvar
åtgärdats, replika-versionsmetadata lagts till och Origins som endast använder loopback tillåtits
i HTTP-språkportarna för 3.17.
Varje återstående post är märkt `not implemented in lesson scope`;
exemplet med två verktyg exponerar inte funktionerna i den uppströmsfixturen.
Separat godkänner den fullständiga referensfixturen alla 37 obligatoriska serverscenarier
utan baslinje. Fixturresultatet certifierar inte lektionsprovet.

Den låsta `json-schema-ref-no-deref` klientmocken kräver en uttryckligen
vald äldre livscykel. Godkännandet visar säker `$ref` hantering, inte stöd för julis wire-protokoll.
Drivrutinen registrerar det undantaget tillsammans med övriga wire-belägg.

## Uppdaterad gaptabell

Varje rad behåller rapportens formulering för området. Radnumren i rapporten hänvisar
till den granskade incheckningen.

| Specifikationsområde | Tidigare | Nu | Belägg | Kvarstående eller blockerande faktor |
| --- | --- | --- | --- | --- |
| Modernt begärandehölje och versionsfel | OK | OK | Kommenterat begärandehölje i [första servern](../03-GettingStarted/01-first-server/README.md); [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) kontroller `-32022` med `supported`/`requested` | Inget |
| Måste klienten först upptäcka? | FELAKTIGT | OK | [Inspektören](../03-GettingStarted/13-mcp-inspector/README.md) säger nu ”den här klienten upptäcker först” och visar två giltiga första begäranden; [`test_transcript.py`](../../../03-GettingStarted/17-stateless-core/test_transcript.py) skickar `tools/list` som den första moderna begäran i fem språk | Inget |
| Identitetsfält kontra autentisering | INKONSEKVENT | OK | [Säkerhet](../02-Security/README.md) och [Grundläggande begrepp](../01-CoreConcepts/README.md) är överens: identitet är en SHOULD och en konvention i exempel. [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py) `test_identity_comes_from_token_not_client_info_or_headers` | Inget |
| Stdio-kompatibilitet och reservlösning | YTFLIGT | OK | Frysta motparter i [lektion 3.20](../03-GettingStarted/20-migrate-legacy-peer/README.md); [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) (25 tester, inklusive skydd för fjärobservation) samt TypeScript-, C-#, Rust- och Java-portar. Behörighetsfel hålls åtskilda från reservlösningen | Fjärobservationer intygar inte stöd för värdtjänsten i juli |
| Inga sessioner; handtag utfärdas av servern | OK | OK | Formuleringen ”anspråksbiljett” i [3.17](../03-GettingStarted/17-stateless-core/README.md); A-anroparens handtag nekas för B-anroparen i [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) | Inget |
| Obligatoriska HTTP-headrar och föråldrad GET | OK | OK | Negativa headerfall återanvänds i [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py), inklusive `test_tools_list_without_mcp_name_passes` | Inget |
| Spegling av anpassade parametrar och gateway-policy | YTFLIGT | OK | [Gateway-labb](../05-AdvancedTopics/mcp-gateway-policy/README.md): kommenterad, icke-hemlig `region`, giltiga/ogiltiga kommentarer, avvikande innehåll i begärandekroppen; Python (44 tester) och [TypeScript](../../../05-AdvancedTopics/mcp-gateway-policy/solution/typescript/test/gateway.test.ts) (27) | Den valfria APIM-policyn tillämpas inte på en aktiv gateway (UNVERIFIED; inga betalda resurser) |
| Tappat SSE-svar, återförsök | YTFLIGT | OK | Tester av tappade svar i gatewayen (ett nytt begärande-ID upprepar inte skrivningen); [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py); [realtidsspår](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | Realtidsspår använder transporter i minnet |
| Prenumerationer kontra begärandenotiser | YTFLIGT | OK | [Lektion 3.19](../03-GettingStarted/19-subscriptions/README.md): kvittens, filter, prenumerations-ID, koppla från och lyssna igen, `test_graceful_close_then_relisten_and_refetch`; [wire-inspelare](../../../03-GettingStarted/19-subscriptions/solution/python/wire_recorder.py) | endast Python |
| Cachefält och stabil verktygsordning | OK | OK | 3.17-kontroller; [`test_tool_design.py`](../../../08-BestPractices/tool-design/solution/python/test_tool_design.py) | Inget |
| Privat cache, sidnumrering, ekonomi för promptcache | YTFLIGT | OK | [Cachelabb](../04-PracticalImplementation/caching/README.md); [`test_caching.py`](../../../04-PracticalImplementation/samples/python/tests/test_caching.py) (13: kall/varm/utgångna antal, olika markörer, byte av anropare, en `listChanged` ogiltigförklaring, MRTR cachelagras aldrig, stabilitet för promptprefix mäts separat); [TypeScript-port](../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) (8) | Stabilitet för promptprefix mäts i byte, inte i träffar i leverantörens cache |
| Resurs- och reserverade fel | OK | OK | Snabbreferens för fel i [guiden från 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) omfattar `-32021`, äldre-server `-32002` och det reserverade intervallet | Ingen |
| Borttagna metoder och föråldrad loggning | OK | OK | Anteckning om loggnivå på referenskortet; `ping` och `logging/setLevel` retur `404` med `-32601` i [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) | Ingen |
| Spårpropagering via MCP-hoppet | YT-LIG | OK | W3C `traceparent`/`tracestate`/`baggage` påståenden i gateway-testerna; korrelerade spår mellan två processer i [`test_two_replicas.py`](../../../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python/test_two_replicas.py) | Ingen exportörsbackend körs |
| MRTR och `resultType` | OK | OK | [`test_result_type.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_result_type.py) avvisar ett okänt värde och begränsar "frånvarande betyder komplett" till tidigare peers | Ingen |
| URL-lägeselicitering | YT-LIG | OK | [`test_url_mode.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_url_mode.py) (22): exakt destination, samtycke, ingen förhämtning, ingen hemlighet i ramar, nytt försök för resultatet, inget `elicitation/complete`; paritet med Java [`UrlClientTest`](../../../03-GettingStarted/18-multi-round-trip/solution/java/src/test/java/com/microsoft/mcp/sample/mrtr/UrlClientTest.java) | Ingen webbläsare startas; destinationen är en loopback-fixture |
| Roots/Sampling som kompatibilitetsbegrepp | OK | OK | [3.14](../03-GettingStarted/14-sampling/README.md) behåller sin URL och omdirigering; [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md) inleder med explicita argument; [5.6](../05-AdvancedTopics/mcp-sampling/README.md) är "Anropa en modell direkt" | Ingen |
| Generisk förhandling om tillägg | YT-LIG | OK | Samma begäran med och utan tillägget i [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py) och [`test_events.py`](../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/test_events.py); EMA-fallback vid bristande stöd | Ingen |
| Policy för tilläggsutgåvor | FÖRÅLDRAD | OK | Experimental, Beta och Stable, samt stöd på paket-, wire- och värdnivå, i [guiden från 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | Ingen |
| Asynkrona uppgifter | YT-LIG | OK | [Tasks-labb](../05-AdvancedTopics/mcp-tasks/README.md): valfritt, omedelbar kontra uppgift, omstart, avsökning med jitter, `tasks/update`, terminalresultat, avsiktsavbrott, fel anropare; Python (21 tester) och C# [`SelfTest.cs`](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/SelfTest.cs) | Tasks-specifikation låst till `ext-tasks@cc9aaac`; inget Tasks-labb för TypeScript eller Rust |
| MCP Apps | OK | OK | Jämförelse med värd utan användargränssnitt i [3.15](../03-GettingStarted/15-mcp-apps/README.md) | Ingen |
| Hanterad autentisering för företag och M2M-tillägg | SAKNAS | OK | [Valbart för företag](../05-AdvancedTopics/mcp-enterprise-auth/README.md): sju HTTP-transkript, Python (33 tester) och TypeScript (13); tre skilda målgrupper, avvisning av fel målgrupp och en fallback vid bristande stöd | Endast lokala utfärdare: riktig Entra och Okta, SAML-påståenden och fixture-filens `server/discover` ÄR INTE VERIFIERADE |
| Skills, Server Cards, Events | SAKNAS | OK | [Jämförelsesida](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) med fas och datum; ett avgränsat valbart moment i [`mcp-beta-extensions`](../05-AdvancedTopics/mcp-beta-extensions/README.md) (17 tester); kort- och skill-kontroller i [`test_discover_vs_trust.py`](../../../06-CommunityContributions/discover-vs-trust/solution/python/test_discover_vs_trust.py) | Skills testas endast på värdsidan |
| OAuth, resursmetadata, CIMD/DCR | OK | OK | Registreringsordning anges i [Säkerhet](../02-Security/README.md); DCR-fallbacktestet behålls | Ingen |
| Kontroller av RFC 9207-mixup | OK | OK | Lärdomen länkar till `flow.test.ts` fallet och namnger de tre utfärdarna | Ingen |
| Omfång och stegvis åtkomst | YT-LIG | OK | Union av omfång, avgränsade återförsök, avslag behåller befintlig åtkomst: tester av stegvis åtkomst i gatewayen | Inget PKCE-webbläsarflöde (INTE VERIFIERAT) |
| Uppdateringstoken och sökning efter utfärdare baserat på sökväg | YT-LIG | OK | Sökningsordning för utfärdare med sökväg och en nekad uppdateringstoken i företagstesterna; ingetdera utökar åtkomsten | Ingen |
| Tokenvidarebefordran, deputy, SSRF, stöld av handtag | OK | OK | "Kapning av tillståndshandtag" för moderna ändpunkter i [Säkerhet](../02-Security/README.md) | Ingen |
| Verktygsförgiftning, injicerade verktygsutdata, leveranskedja | YT-LIG | OK | Offlinegrind i [upptäck kontra lita på](../06-CommunityContributions/discover-vs-trust/README.md): ändrad beskrivning kräver nytt godkännande, utdata förblir data; kontroller av verktygsdesign | Ingen |
| Register/upptäckt/publicering | YT-LIG | OK | Lokalt `server.json` validerat mot ett låst schema; paketidentitet och namnrymd stämda mot varandra; ingen offentlig inlämning | Ingen |
| Inspector, kontrakt och regression | YT-LIG | OK | [`conformance.yml`](../../../.github/workflows/conformance.yml) omfattar nu 32 obligatoriska SDK-klientsituationer och 37 obligatoriska fixture-server-situationer, bevarade wire-poster och negativa kontroller med exakt fel för båda rollerna; [uppföljningsresultat](#conformance-follow-up-december-5) | Den kanoniska servern behåller 29 kontroller märkta `not implemented in lesson scope`; fixture-körningens godkända resultat certifierar den inte. En uppströms klientmock är uttryckligen föråldrad; sju informationsscenarier stöds inte av den här drivrutinen. Inspector 2.17.0 är fortsatt INTE VERIFIERAD |
| Skalning, serverlös drift och kostnad/latens | YT-LIG | OK | [Labb med två repliker](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md): separata processer, delat lager, återanvänd replik, latens och korrelerade spår (7 tester) | ACA-distributionen är ett valfritt moment och har inte körts (INTE VERIFIERAD; avgiftsbelagd) |
| Verktygsdesign och strukturerade resultat | YT-LIG | OK | [Verktygsdesign](../08-BestPractices/tool-design/README.md) (37 tester): matris- och skalärutdata, schemafel, avgränsad komposition, endast lokalt `$ref` | Modellens val av verktyg använder en deterministisk stub, inte en aktiv modell |
| Tom pagineringsmarkör | OK | OK | Tomma och utelämnade markörer testas separat i [`test_pagination.py`](../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) | Ingen |
| Migrering mellan språk | INKONSEKVENT | OK | En [delat wire-transkript](../../../03-GettingStarted/17-stateless-core/wire-transcript.json); [kort](../../../03-GettingStarted/20-migrate-legacy-peer/cards) per språk; [kapabilitetsmatris](../03-GettingStarted/20-migrate-legacy-peer/capability-matrix.md) med [daterade Learn-inspelningar](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md) och en förväntad probe för funktioner som inte stöds | Go och Ruby är endast referensanteckningar; värdbaserade Foundry-revisioner är fortsatt INTE VERIFIERADE |
| Bidragsgivarriktlinjer och evidensens aktualitet | FÖRÅLDRAD | OK | [AGENTS.md](../AGENTS.md) använder 00–12, C# raden 2.4.1 och en uttrycklig regel om ersättning | Ingen |

## Täckning av den normativa checklistan

| Checklistepunkt | Lektion | Test | Resultat |
| --- | --- | --- | --- |
| M1 Inga sessioner; handtag är inte behörighetsuppgifter | [3.17](../03-GettingStarted/17-stateless-core/README.md), [Säkerhet](../02-Security/README.md) | [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) (anropare B nekas anropare A:s handtag); [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) | Testat |
| M2 Ingen initiering; per begäran `_meta`; `-32022` | [3.17](../03-GettingStarted/17-stateless-core/README.md), [första servern](../03-GettingStarted/01-first-server/README.md) | [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py); [`test_transcript.py`](../../../03-GettingStarted/17-stateless-core/test_transcript.py) | Testat |
| M3 `server/discover`; regler för stdio-probe | [3.20](../03-GettingStarted/20-migrate-legacy-peer/README.md), [3.13](../03-GettingStarted/13-mcp-inspector/README.md) | [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) och portar | Testat |
| M4 `subscriptions/listen` | [3.19](../03-GettingStarted/19-subscriptions/README.md) | [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) | Testat (Python) |
| M5 Ingen `ping`/`logging/setLevel`; per begäran `logLevel` | [guide från 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py); [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py) | Testat |
| M6 Tasks är valfritt; hämta/uppdatering/avbryt | [Tasks-labb](../05-AdvancedTopics/mcp-tasks/README.md) | [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py); [`SelfTest.cs`](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/SelfTest.cs) | Testat |
| M7 MRTR `input_required`, nytt ID, ogenomskinligt begränsat tillstånd | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_protocol.py`](../../../03-GettingStarted/18-multi-round-trip/test_protocol.py); [`test_mrtr.py`](../../../03-GettingStarted/tests/python/test_mrtr.py) | Testat |
| M8 `resultType`; okänt avvisas; frånvarande endast för äldre peers | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_result_type.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_result_type.py) | Testat |
| M9 Ingen SSE-återupptagning; nytt ID; säkerhet mot återspelning på appnivå | [Gateway-labb](../05-AdvancedTopics/mcp-gateway-policy/README.md), [sidecars](../08-BestPractices/reliability-sidecars/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) | Testat |
| m1 Förhandling om tillägg | [Tasks-labb](../05-AdvancedTopics/mcp-tasks/README.md), [valbart Beta-moment](../05-AdvancedTopics/mcp-beta-extensions/README.md) | [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py); [`test_events.py`](../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/test_events.py) | Testat |
| m2 W3C-spårnycklar i `_meta` | [Gateway-labb](../05-AdvancedTopics/mcp-gateway-policy/README.md), [två repliker](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`test_two_replicas.py`](../../../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python/test_two_replicas.py) | Testat |
| m3 Deterministisk `tools/list` ordning | [3.17](../03-GettingStarted/17-stateless-core/README.md) | [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) | Testat |
| m4 `Mcp-Method`, `Mcp-Name`, `Mcp-Param-*`; `400`/`-32020`; inte autentiseringsuppgifter | [Gateway-labb](../05-AdvancedTopics/mcp-gateway-policy/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`gateway.test.ts`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/typescript/test/gateway.test.ts) | Testat |
| m5 `ttlMs`/`cacheScope`; privata cachar; TTL är inte avsökning | [Cachelagringslabb](../04-PracticalImplementation/caching/README.md) | [`test_caching.py`](../../../04-PracticalImplementation/samples/python/tests/test_caching.py); [`cache.test.ts`](../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) | Testat |
| m6 Saknad resurs `-32602`; acceptera gammal `-32002` | [guide från 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py); [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) | `-32602` testat; godkännande av `-32002` lärs ut (ingen fixture för gammal resursserver) |
| m7 RFC 9207 `iss` | [Säkerhet](../02-Security/README.md) | `02-Security/samples/cimd-dcr-auth/test/flow.test.ts`; företagstester | Testat |
| m8 DCR `application_type` | [Säkerhet](../02-Security/README.md), [företagstranskript 07](../05-AdvancedTopics/mcp-enterprise-auth/transcripts/07-client-registration.md) | `cimd-dcr-auth` DCR-test; [`test_enterprise_auth.py`](../../../05-AdvancedTopics/mcp-enterprise-auth/solution/python/test_enterprise_auth.py) | Testat |
| m9 Autentiseringsuppgifter nycklade efter utfärdare | [Säkerhet](../02-Security/README.md) | `flow.test.ts`; företagstester för Python och TypeScript | Testat |
| m10 JSON Schema 2020-12; valfritt JSON-värde; inget nätverk `$ref`; begränsad komposition | [Verktygsdesign](../08-BestPractices/tool-design/README.md) | [`test_tool_design.py`](../../../08-BestPractices/tool-design/solution/python/test_tool_design.py); tester av utdataschema 3.20 | Testat |
| m11 Nej `elicitation/complete`; URL-läge för känsliga indata | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_url_mode.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_url_mode.py) | Testat |
| m12 Felallokering | [guide från 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | `-32020` gateway, `-32021` Tasks, `-32022` 3.17 | Testat; ”emitera aldrig `-32002` eller `-32042`” lärs ut |
| D1 Rötter, sampling, protokolloggning | [3.14](../03-GettingStarted/14-sampling/README.md), [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md), [5.6](../05-AdvancedTopics/mcp-sampling/README.md) | Ersättningar testade: uttryckligt nekande av handle i `test_advanced.py`; per begäran `logLevel` in [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py) | Ersättningar testade; behörighetsdatumet 2027-07-28 lärs ut, men inget löfte om borttagning ges |
| D2 Gammal HTTP+SSE | [guide från 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | Äldre bare `404` in `05-AdvancedTopics/tests/conftest.py` | Testat |
| D3 Sampling `includeContext` | [5.6](../05-AdvancedTopics/mcp-sampling/README.md) | Ingen | Lärs ut: inget aktuellt exempel skickar Sampling |
| D4 DCR endast för kompatibilitet | [Säkerhet](../02-Security/README.md) | DCR-reservtestet finns kvar | Testat |
| PR 2710 numeriska gränser | [guide från 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | Ingen | Lärs ut: en korrigering av schemageneratorn utan körningsyta |
| SEP-2596 livscykel, SEP-1850 process | [guide från 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | Ingen | Lärs ut som process, inte RPC:er |
| SEP-2207 uppdateringstoken | [Valbart för företag](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | Test av nekad uppdateringstoken | Testat |
| SEP-2350 ackumulering av scope | [Gateway-labb](../05-AdvancedTopics/mcp-gateway-policy/README.md) | Tester av stegvis upptrappning | Testat |
| SEP-2351 ordning för AS-metadata | [Valbart för företag](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | Test av issuer med sökväg | Testat |
| PR 2463 list = auktoriserad mängd, kan vara tom | [guide från 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md), [cachelabb](../04-PracticalImplementation/caching/README.md) | växling av anropare i `test_caching.py` | Lärs ut; listor per anropare testas, men en tom auktoriserad lista gör det inte |
| Sidnumrering: tom markör, ett scope, jitter/återförsök med backoff | [Sidnumrering](../04-PracticalImplementation/pagination/README.md) | [`test_pagination.py`](../../../04-PracticalImplementation/samples/python/tests/test_pagination.py); `test_poll_delay_adds_bounded_jitter_and_backs_off_without_a_suggestion` | Testat |
| Avbrytning och HTTP-inramning | [Protokollfunktioner](../05-AdvancedTopics/mcp-protocol-features/README.md) | `test_http_request_contract_and_boundary` (`404` + `-32601`, `202` tom) | Testat |
| SSE-hållanslutningar, `X-Accel-Buffering: no` | [Protokollfunktioner](../05-AdvancedTopics/mcp-protocol-features/README.md) | `test_progress_commits_an_unbuffered_sse_response_and_plain_results_stay_json` | Testat |
| stdio-livslängd, avstängning, unikhet för request-ID | [3.18](../03-GettingStarted/18-multi-round-trip/README.md), [realtid](../05-AdvancedTopics/mcp-realtimestreaming/README.md) | tester vid stängning av stdin; request-ID-test i [`test_traces.py`](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | Testat |
| Inga hemligheter i formulär; Roots verkställer inte; completions begränsas till 100 | [3.18](../03-GettingStarted/18-multi-round-trip/README.md), [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md) | Tester av hemligheter i ramar i `test_url_mode.py` | Formulär testade; gränsen på 100 lärs ut (inget kursexempel implementerar completion) |
| SEP-2484 är en SEP-grind | [README för konformitet](../.github/conformance/README.md) | Ingen | Lärs ut |
| Tillägg: Apps (Stabil) | [3.15](../03-GettingStarted/15-mcp-apps/README.md) | Befintligt Apps-värdprojekt | Lärs ut med jämförelse mot värd utan UI |
| Tillägg: EMA, Client Credentials (Stabil) | [Valbart för företag](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | [`test_enterprise_auth.py`](../../../05-AdvancedTopics/mcp-enterprise-auth/solution/python/test_enterprise_auth.py) | Testat (lokala issuers) |
| Tillägg: Tasks (Beta) | [Tasks-labb](../05-AdvancedTopics/mcp-tasks/README.md) | `Mcp-Name` är uppgifts-ID:t; avbrytning är inte slutförande | Testat |
| Tillägg: Skills, Server Cards, Events (Beta) | [Jämförelsesida](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) | `test_discover_vs_trust.py`; `test_events.py` | Testat (valbart) |
| Tillägg: experimentellt | [Jämförelsesida](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) | Ingen | Lärs ut: lås revisioner, endast valbara delar |

## Sammanfattning av ändringar

| Kort avsnitt | Punkt | Vad ändrades | Filer | Tester | Resultat |
| --- | --- | --- | --- | --- | --- |
| §1, §6.1 | Lucka 1: privat cachelagring | Cacheklient med två principaler; en `listChanged` ogiltigförklaring; MRTR cachelagras aldrig | [`caching/`](../04-PracticalImplementation/caching/README.md) | `test_caching.py` (13), `cache.test.ts` (8) | Godkänt |
| §1, §6.2 | Lucka 2: lyssna och återhämta | Lektion 3.19 med två inspelade strömmar, ny lyssning och en operationsnyckel | [`19-subscriptions/`](../03-GettingStarted/19-subscriptions/README.md) | `test_subscriptions.py` (14) | Godkänt |
| §1, §6.3 | Lucka 3: beständiga Tasks | Tasks-labb i Python och C# (Tasks-paket 2.4.1) | [`mcp-tasks/`](../05-AdvancedTopics/mcp-tasks/README.md) | `test_tasks.py` (21), `SelfTest.cs` | Godkänt |
| §1, §6.5 | Lucka 4: gateway | `x-mcp-header` spegling, autentiserad policy, stegvis upptrappning och W3C-spårning | [`mcp-gateway-policy/`](../05-AdvancedTopics/mcp-gateway-policy/README.md) | Python 44, TypeScript 27 | Godkänt |
| §1, §6.7 | Lucka 5: migreringsgrind | Lektion 3.20 med frysta motparter på fem språk | [`20-migrate-legacy-peer/`](../03-GettingStarted/20-migrate-legacy-peer/README.md) | Python 25; TypeScript 30; C# 7; Rust 13; Java 19 | Godkänt |
| §2 | SDK-migreringskort | TypeScript-, Python- och C-kort#, Rust- och Java-kort; Go/Ruby-referensnotering; nivå- och verktygsnoteringar | [`cards/`](../../../03-GettingStarted/20-migrate-legacy-peer/cards) | Lektion 3.20-testsviter | Godkänt |
| §2, §4 | C# 2.4.1 | Lås flyttade från 2.4.0 efter regressionstester; Tasks-paket tillagt | `.csproj` filer under modulerna 03–05 | NuGet-testsviter | Godkänt |
| §3 | Rader i luckmatrisen | Alla 36 rader är nu OK med kvarstående noteringar | Se [luckmatris](#updated-gap-matrix) | Som angivet | Godkänt |
| §4 | 3.18-beredskapstest | Testet väntar på ett verkligt svar; inga assertioner har försvagats | [`readiness.py`](../../../03-GettingStarted/18-multi-round-trip/readiness.py) | körning i §10 | Godkänt |
| §4 | Java- och Rust-paritet | Endast Java-kärnan 3.17/3.18-fixturer och Java-porten för gamla motparter i 3.20; Rust 3.17 med Discover-valet | `17-stateless-core/solution/{java,rust}`, `18-multi-round-trip/solution/java`, `20-migrate-legacy-peer/solution/java` | Maven- och Cargo-testsviter | Godkänt |
| §4 | Förbehåll för värdbaserade tjänster | Foundry-sidor anger att en värdbaserad slutpunkts revision inte är bestyrkt | [`16-foundry-toolbox`](../03-GettingStarted/16-foundry-toolbox/README.md), [`mcp-foundry-toolbox`](../05-AdvancedTopics/mcp-foundry-toolbox/README.md) | Ingen (prosa) | Klart |
| §5 | 3.14, 5.4, 5.6, 3.2, 3.13 | Gamla navigeringsetiketter avvecklade, URL:er behållna; livscykelmeningar omskrivna | Lektionernas README-filer | Ingen (prosa) | Klart |
| §5 | Realtid och sidoprocesser | ”Fråga igen senare”, ”säg till när det ändras”, ”säg hur det går” sida vid sida, ett felspår vardera | [`traces/`](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | `test_traces.py` (20) | Godkänt |
| §6.4 | Samtycke för URL-läge | Formulär- kontra URL-läge, exakt destination, samtycke, ingen förhämtning, nytt försök för resultatet | `18-multi-round-trip/solution/{python,java}` | `test_url_mode.py` (22), `UrlClientTest` | Godkänt |
| §6.6 | Discover är inte förtroende | Registry, Server Cards, `server/discover` och `tools/list` jämförda; lokala `server.json` | [`discover-vs-trust/`](../06-CommunityContributions/discover-vs-trust/README.md) | `test_discover_vs_trust.py` (37) | Godkänt |
| §6.8 | Valbart för företag | Användardelegering, M2M, EMA ID-JAG, tre målgrupper, reservlösning | [`mcp-enterprise-auth/`](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | Python 33, TypeScript 13 | Godkänt |
| §6.9 | Två repliker | Separata processer, delat lager, återanvänd replik, latens och spårningar | [`two-replicas/`](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | `test_two_replicas.py` (7) | Godkänt; ACA EJ VERIFIERAD |
| §3 | Verktygsdesign | Strukturerade resultat och schemasäkerhet | [`tool-design/`](../08-BestPractices/tool-design/README.md) | `test_tool_design.py` (37) | Godkänt |
| §3 | Betatillägg | Jämförelse med stegmarkeringar och ett valbart Events-inslag | [`mcp-beta-extensions/`](../05-AdvancedTopics/mcp-beta-extensions/README.md) | `test_events.py` (17) | Godkänt |
| §3, §7 | Konformitetsgrind | Låsta klient- och servertestsviter; negativa kontroller; strömning/identitet/reparation av ursprung i kanonisk server | [`conformance.yml`](../../../.github/workflows/conformance.yml), [`client.py`](../../../.github/conformance/client.py), [gateway](../../../03-GettingStarted/17-stateless-core/solution/python/server.py) | 32 klientscenarier, 37 fixturserverscenarier, båda negativa kontrollerna och gateway-regressionstester | Fixturen klarar testerna utan problem; lektionsprovets 29 uttryckligen avgränsade baskontroller finns kvar |
| §7 Senare | Daterade fjärrobservationer | En avvisad upptäcktskontroll från juli och en oberoende vald äldre anslutning som förhandlade 2025-06-18 spelades in; inga autentiseringsuppgifter eller verktygsanrop | [`remote-observations/`](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md), [`observe_learn.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/observe_learn.py) | Fem `RemoteObservationTests` i migreringstestsviten med 25 tester; endast lokala motparter och bevarade ramar | Godkänt; inga påståenden om stöd för juli på distans |
| §8 | Täckning | Varje checklistepunkt har mappats | Se [täckning](#coverage-of-the-normative-checklist) | Som angivet | Klart |
| §0.7 | Vägledning för bidragsgivare | Omfattning 00–12, daterad SDK-tabell, regel för ersättning | [AGENTS.md](../AGENTS.md), [ändringslogg](../changelog.md) | Ingen (prosa) | Klart |
| §10 | Korrigering av samling | Bare `pytest` i modul 05 kör endast modultestsviten | [`pytest.ini`](../../../05-AdvancedTopics/pytest.ini) | 33 godkända | Godkänt |

## Definitioner av klart för färdplanen

| Fas | Definition av klart | Status |
| --- | --- | --- |
| Nu | Inget universellt handslag eller påstående om första anropet i elevflödet | Uppfyllt: Inspector- och klientlektionerna har skrivits om; den delade transkriptionen skickar `tools/list` första |
| Nu | Cachetestet misslyckas om nycklar delas mellan principaler | Uppfyllt: `test_caching.py` tester av partitionering och byte av anropare |
| Nu | CI anger exakt uppströmsversion, revision och scenario; en negativ fixtur gör att jobbet misslyckas | Uppfyllt: `conformance.yml` låser version, revision och kravuppsättning; `broken_server.py` misslyckas `sep-2575`. [GitHub Actions-bevis](#observed-github-actions) vid angiven revision |
| Nu | .NET-korrigering utvärderad | Uppfyllt: 2.4.1 granskad och pinningar uppdaterade |
| Nästa | Två separata strömmar registrerade | Uppfyllt: 3.19-trafikregistrerare |
| Nästa | En uppgift överlever en klientomstart; Tasks används inte utan uttryckligt val | Uppfyllt: `test_tasks.py` |
| Nästa | Header/body-konsekvens och identitet verifierade | Uppfyllt: gateway-tester |
| Nästa | Inga tester behöver produktionsautentiseringsuppgifter | Uppfyllt: endast lokala utfärdare, loopback-peers och frysta data |
| Senare | Kapabilitetsmatris med belägg eller en orsak till UNVERIFIED för varje cell | Uppfyllt: [kapabilitetsmatris](../03-GettingStarted/20-migrate-legacy-peer/capability-matrix.md) |
| Senare | Fjärrobservationer med datum | Uppfyllt för den offentliga Learn-slutpunkten: [UTC-daterade observationer och reproduktion](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md) skiljer den väntat ej stödda juli-proben från en katalog daterad 2025-06-18. Foundry och interaktiva värdar är fortsatt UNVERIFIED |
| Senare | Kontrollera Beta-tilläggen och måldatumet mars 2027 på nytt efter publicering | Uppskjutet tills det finns en taggad stabil revision, enligt briefens krav |

### Avstämd acceptans av implementeringen

Serverns röktestgrind för Nu-fasen var inte hela rekommendationen i §3. Uppföljningen
tillhandahåller den scenariomedvetna SDK-klienten, alla 32 obligatoriska klientscenarier, ett separat klient-CI-jobb och sparade resultat. Begränsningarna i
konformitets-
[begränsningar](../.github/conformance/README.md#read-the-results-with-care)
skiljer fortfarande full täckning av testfixturer från den kanoniska servern för testuppsättningen, och
scenarier som endast är informativa och inte stöds från obligatoriska fel.

Tidigare öppna implementeringsposter stämdes av mot deras incheckningar
och körningsbevis. Översättningsspårning utesluts på användarens begäran
eftersom översättningar genereras automatiskt.

## Öppna beslut och standardvärden

Underhållarna bör bekräfta dessa standardvärden.

1. **Obligatorisk interoperabilitetsgrind:** Python plus TypeScript. Det kanoniska
   konformitetsmålet är Python-servern från lektion 3.17.
2. **Garanterade tillägg:** Appar (Stabila) och Tasks (Beta). Allt annat är
   valfritt.
3. **Betald molndistribution:** valfritt tillval, inte ett bedömt resultat.
4. **Inget löfte för varje cell:** Javas tilläggsbegränsningar, de två värdtjänst-
   reservationerna och den saknade Go-modulen anges i kapabilitetsmatrisen.
5. **Konformitetspinning:** briefen angav v0.1.16, som föregår kravuppsättningen från juli. Grinden låser
   versionen `0.2.0-alpha.12` till `c37eec8` med
   `--requirements 2026-07-28`. Ersätt den med den första stabila versionen som
   innehåller juliuppsättningen.

### Anteckningar för underhållare

- TypeScript, C# och Rust `Auto` faller tillbaka till `initialize` efter en stdio
  `-32010`. Laborationerna skyddar mot den nedgraderingen; detta skydd är praxis, inte en
  specifikationsregel. Inget ärende har ännu skickats in uppströms.
- Den interna npm-proxyn förekommer i URL:er i vissa låsfiler. `resolved` URL:er.
- Aspire- och Foundry-exempel hämtar fortfarande äldre MCP-paket transitivt.
- `openai==3.61.0` (en uppströms Dependabot-pinning) fanns inte i byggmaskinens
  spegel; CI-installationen för modul 05 kunde inte reproduceras lokalt.
- markdownlint (standardregler) visar inga nya regelträffar jämfört med bas-
  incheckningen, förutom radlängd (MD013, den befintliga baslinjen) och en MD034 i
  `08-BestPractices/tool-design/README.md`. Den nakna e-postadressen är avsiktlig:
  `test_lesson_readme_lists_every_fixture_request` kontrollerar att README-filen
  innehåller varje testfixturbegäran ordagrant.

## OBEKRÄFTADE poster

| Post | Orsak |
| --- | --- |
| Lokala Windows-körningar med Python 3.13.17 | Endast 3.13.14 fanns tillgänglig lokalt; det observerade Linux-arbetsflödet är konfigurerat för 3.13.17 |
| Återställningar från offentliga npm och PyPI | Återställningarna använde en intern spegel |
| Informativa klientscenarier i grinden | Sju ej implementerade tilläggs-/fall efter lanseringen behålls som ej stödda och poängsätts inte för juli. De obligatoriska scenarierna testas |
| Inspector 2.17.0 | Kräver en interaktiv webbläsarsession |
| APIM-princip | Har inte tillämpats; skulle kräva en betald gateway |
| ACA-distribution med två repliker | Valfritt betalt tillval |
| Riktig Entra eller Okta, SAML, PKCE-webbläsarflöde | Endast lokala utfärdare, enligt utformningen |
| Lokala Windows-exempel i Rust som behöver en C-kompilator | Ingen kompilator på den lokala datorn; deras exempel-CI-jobb godkändes på Linux vid den angivna revisionen |
| Värdintegrering för modul 10 AI Toolkit | Dess offline-exempel-CI-jobb godkändes; det testar inte den riktiga AI Toolkit-värden |
| Värdbaserade Foundry-revisioner och interoperabilitet med interaktiva värdar | Fjärrobservationen med datum omfattar endast den offentliga Learn-slutpunkten och Python SDK-klienten; ingen tenant-slutpunkt, verklig autentiseringsuppgift, Inspector eller VS Code användes |
| Java 3.20: Spring AI `protocol: MODERN`; `-32022`, `-32020`, `-32021` från en riktig peer | Testsviten använder SDK:t direkt; ingen fryst peer skickar dessa fel, så en stubtransport täcker dem |
| Tasks-specifikationen utöver `ext-tasks@cc9aaac` | Beta-tillägget kan ändras |
| Tasks i TypeScript eller Rust; Rust 3.18; prenumerationer som inte är i Python | Utanför briefens obligatoriska språk |

## Uppföljning av översättningar

Uteslutet på användarens begäran: översättningar genereras automatiskt.
Inga översatta filer eller någon översättningskonfiguration ändrades.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->