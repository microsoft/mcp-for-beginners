# Raport privind lacunele de producție: raport de implementare

Această lecție vizează [specificația MCP din 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Data raportului:** 2026-12-05.
**Documentul informativ:** „MCP pentru începători: unde cursul actual nu ajunge la nivelul producției”,
auditat la `063e064` față de revizia stabilă 2026-07-28.
**Baza ramurii:** `063e06425d9eebc2074ab2c85810ecd13ea32140`.
**Domeniu:** sursele în limba engleză din modulele 00–12, documentele rădăcină și CI. Niciun fișier din
`translations/` sau `translated_images/` nu a fost modificat.

> [!NOTE]
> Acest raport înlocuiește afirmațiile despre lacune încă valabile din
> [inventarul de migrare din 2026-07-28](mcp-2026-07-28-migration.md) acolo unde cele două
> nu sunt de acord. Inventarul respectiv este păstrat nemodificat ca istoric al auditului datat.

## Cum să interpretați rezultatele

**Poarta lipsă pentru client/server este acum implementată.** Reconcilierea planului
din 5 decembrie a constatat că poarta inițială testa doar serverele. Continuarea
adaugă toate cele 32 de scenarii obligatorii ale clientului din amonte și un client negativ, cu
dovezile păstrate. Cele 36 de rânduri ale matricei sunt OK conform criteriilor/fixture-ului
de instruire de mai jos, nu reprezintă o certificare a pregătirii pentru producție. Cinci
eșecuri canonice ale serverului au fost remediate; **29 rămân explicit stabilite ca nefiind
implementate în domeniul lecției**.

- **Testat** înseamnă că un test inclus în depozit exercită comportamentul și a trecut în
  mediul de mai jos.
- **Predat** înseamnă că o lecție explică regula, dar niciun exemplu din curs nu are o
  suprafață executabilă pentru aceasta. Motivul este precizat.
- **NEVERIFICAT** înseamnă o verificare care nu a fost rulată, împreună cu motivul.
- Un statut OK în matricea lacunelor înseamnă că acțiunea recomandată în raport a fost
  efectuată, iar fixture-ul sau testul aferent a trecut. Nu certifică fiecare
  implementare din curs.

## Mediu

| Instrument | Versiune utilizată | Ținta depozitului |
| --- | --- | --- |
| Python | 3.13.14 | 3.13.17 (nu este disponibil pe mașina de compilare; NEVERIFICAT pentru patch-ul exact) |
| `mcp` (SDK Python) | 2.3.0 | 2.3.0 |
| pytest | 9.2.0 | 9.2.0 |
| Node.js | 26.14.0 | 26.14.0 |
| SDK .NET | 10.0.404 | 10.0.404 |
| `ModelContextProtocol` (C#) | 2.4.1 | 2.4.1 |
| Java (Temurin) / Maven | 25.0.5.1 / 3.9.11 | 25.0.5.1+2 |
| Rust (`rustc`, `cargo`) / `rmcp` | 1.100.1 / 3.12.1 | 1.100.1 / 3.12.1 |
| Conformitate din amonte | `@modelcontextprotocol/conformance@0.2.0-alpha.12` la `c37eec8` | Consultați [versiunea fixată pentru conformitate](#open-decisions-and-defaults) |

Toate rulările locale au fost efectuate pe Windows 11. Restaurările pachetelor au folosit o oglindă internă, așadar o restaurare publică de pe npm sau PyPI este NEVERIFICATĂ.
O restaurare publică de pe npm sau PyPI este NEVERIFICATĂ.

Mediul local de mai sus este distinct de
[rulările observate în GitHub Actions](#observed-github-actions). Cele
[observații la distanță datate](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md)
au folosit același client Python, fără acreditări sau apeluri de instrumente.

## Reproducerea secțiunii 10

| Comandă | Rezultat |
| --- | --- |
| `python ./03-GettingStarted/17-stateless-core/test_protocol.py -- python ./03-GettingStarted/17-stateless-core/solution/python/server.py` | 5 teste OK, inclusiv acceptarea pe localhost a/Origin 127.0.0.1 și respingerea unui Origin extern |
| `python ./03-GettingStarted/18-multi-round-trip/test_protocol.py -- python ./03-GettingStarted/18-multi-round-trip/solution/python/server.py` | 5 teste OK |
| `python -m pytest -q -p no:cacheprovider ./03-GettingStarted/samples/python/test_calculator.py ./03-GettingStarted/tests/python/test_mrtr.py` | 8 au trecut |
| `python -m pytest -q -p no:cacheprovider ./03-GettingStarted/tests/python/test_protocol.py` | 18 au trecut |
| `python -m pytest -q -p no:cacheprovider ./06-CommunityContributions/samples/python/test_csv_server.py` | 6 au trecut |

Toate cele cinci comenzi au fost rulate din nou pe 5 decembrie, după modificările observațiilor la distanță.
După modificarea Origin pentru loopback, testele de protocol 3.17 și ambele rulări ale
serverului din amonte au fost executate din nou: serverul lecției are 29 de verificări cunoscute, 0 neașteptate și 0 învechite în
linia de bază, iar fixture-ul de referință trece toate cele 37 de scenarii obligatorii
fără o linie de bază. Suita extinsă de migrare a trecut separat **25 de teste,
21 de subteste**; cele cinci teste de observare folosesc doar loopback sau cadre înghețate.

Verificarea de pregătire HTTP 3.18 nu mai expiră la prima rulare după pornire la rece. Remedierea
este în [`readiness.py`](../../../03-GettingStarted/18-multi-round-trip/readiness.py);
nicio afirmație de test nu a fost slăbită.

### CI pentru exemple și suitele limbajelor

Programul de rulare a exemplelor este [`samples_ci.py`](../../../.github/scripts/samples_ci.py), condus
de [`samples.json`](../../../.github/samples.json). Testele sale unitare trec (55 OK,
inclusiv selectarea suitei de migrare offline când se modifică o captură la distanță).
Acestea sunt rezultate pe suite, nu o rată de promovare la nivelul întregului curs.

| Ecosistem | Rezultat | Nerulat și motivul |
| --- | --- | --- |
| npm (TypeScript) | Trece | Niciunul |
| pip (Python) | Trece | `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit` NEVERIFICAT (necesită gazda AI Toolkit). Comanda suitei modulului 05 trece (33 au trecut), dar instalarea CI este NEVERIFICATĂ deoarece oglinda nu este actualizată `openai==3.61.0`, o versiune fixată în amonte de Dependabot |
| NuGet (.NET) | Trece | Niciunul |
| Maven (Java) | Trece | Niciunul |
| Cargo (Rust) | Trece | `03-llm-client` iar `06-http-streaming` serverul HTTP necesită un compilator C pentru `ring`/`aws-lc-sys`; NEVERIFICAT pe această mașină |
| Conformitate din amonte | Rulări locale ulterioare: cele 32 de scenarii obligatorii ale clientului trec (402 de verificări); trec cele 37 de scenarii obligatorii ale serverului fixture; ambele controale negative eșuează exact cum era de așteptat; serverul canonic are 29 de eșecuri cunoscute, 0 neașteptate și 0 învechite | Rulările GitHub Actions anterioare de la `def2bac38` au acoperit doar serverele și 34 de eșecuri canonice; nu atestă verificarea ulterioară |

Un simplu `pytest` în `05-AdvancedTopics` era folosit pentru a colecta folderele laboratoarelor
recursiv, unde `client.py` și `server.py` numele intră în conflict.
[`05-AdvancedTopics/pytest.ini`](../../../05-AdvancedTopics/pytest.ini) acum limitează acest lucru
la suita modulului, în concordanță cu comanda CI. Laboratoarele își păstrează propriile
`unittest` comenzi.

### Rulări GitHub Actions observate

Rularea de [conformitate](https://github.com/microsoft/mcp-for-beginners/actions/runs/47464520711)
s-a încheiat cu succes la **2026-12-05 la 01:58:02 UTC** pentru
`def2bac38bfe60a1c4e59e6d28f708eaef134846`. Jurnalele arată:

- Server canonic: 34 de eșecuri cunoscute stabilite în linia de bază, 0 neașteptate, 0 învechite.
- Server fixture: nicio verificare obligatorie nu a eșuat.
- Fixture negativ: cod de ieșire 1 exact pentru cele trei verificări de versiune așteptate.

Rularea [CI pentru exemple](https://github.com/microsoft/mcp-for-beginners/actions/runs/47464520813)
pentru aceeași revizie s-a încheiat cu succes la **2026-12-05 la 02:08:12 UTC**:
toate cele **58 de sarcini** au reușit (selecția plus 57 de sarcini pentru exemple). Acestea includ
testele de autentificare TypeScript, driverele wire, Python/contractele .NET și suitele Java/și Rust.
Fluxul de lucru a rulat pe `ubuntu-24.04`; cele cinci sarcini pentru limbajele lecției 3.20, inclusiv
noile teste offline pentru observarea la distanță, au trecut. Acestea sunt rezultate ale sarcinilor
fluxului de lucru, nu o rată de promovare a cazurilor de testare la nivelul întregului curs.

Aceste rulări înlocuiesc dovezile anterioare de la `da9ffd081`, inclusiv
mențiunea anterioară a raportului privind verificarea Linux în așteptare. Ele atestă doar revizia declarată;
nici o sarcină aflată în coadă, nici promovarea unei revizii anterioare nu certifică un commit mai nou.

### Continuarea conformității, 5 decembrie

Noua poartă pentru [client](../.github/conformance/README.md#sdk-client-and-negative-client)
nu are o linie de bază a eșecurilor. Toate cele 32 de scenarii obligatorii trec, inclusiv cazurile
cu emitent negativ, escaladarea domeniului de acces, metadatele, oglindirea antetelor și MRTR.
Șapte scenarii informative suplimentare nu sunt acceptate explicit de acest
driver, iar eșecurile lor din amonte sunt păstrate separat.

Clientul cu metadate lipsă eșuează doar la
`request-metadata:sep-2575-client-populates-meta`. Șapte teste ale runnerului acoperă
rezultatele lipsă, promovările neașteptate și eșecurile greșite. Două teste pe gateway real
acoperă fluxul de abonare remediat și metadatele de identitate. Toate cele cinci comenzi §10
își păstrează numărul de teste promovate înregistrat după modificări.

Linia de bază canonică a scăzut de la 34 la 29 după remedierea răspunsurilor de ascultare
bufferizate, adăugarea metadatelor versiunii replicii și permiterea Origin-urilor doar pentru loopback
în porturile HTTP ale limbajelor 3.17.
Fiecare intrare rămasă este etichetată `not implemented in lesson scope`; cele
două exemple cu coș de instrumente nu expun aceste capabilități ale fixture-ului din amonte.
Separat, fixture-ul de referință complet trece toate cele 37 de scenarii obligatorii ale serverului
fără o linie de bază. Rezultatul fixture-ului nu certifică exemplul lecției.

Mock-ul `json-schema-ref-no-deref` clientului fixat necesită selectarea explicită a unui ciclu de viață
mai vechi. Promovarea sa dovedește gestionarea sigură, `$ref` nu compatibilitatea wire din iulie
. Driverul consemnează această excepție alături de celelalte dovezi wire.

## Matricea lacunelor actualizată

Fiecare rând păstrează formularea din raport pentru domeniul respectiv. Numerele de linie din raport se referă
la commit-ul auditat.

| Domeniul specificației | Înainte | Acum | Dovezi | Rămășițe sau blocaje |
| --- | --- | --- | --- | --- |
| Formatul modern al cererii și erorile de versiune | OK | OK | Formatul adnotat al cererii în [primul server](../03-GettingStarted/01-first-server/README.md); [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) verificări `-32022` cu `supported`/`requested` | Niciunul |
| Trebuie clientul să descopere mai întâi? | INCORECT | OK | [Inspectorul](../03-GettingStarted/13-mcp-inspector/README.md) spune acum „acest client descoperă mai întâi” și prezintă două cereri inițiale valide; [`test_transcript.py`](../../../03-GettingStarted/17-stateless-core/test_transcript.py) trimite `tools/list` ca prima cerere modernă în cinci limbaje | Niciunul |
| Câmpuri de identitate versus autentificare | INCONSISTENT | OK | [Securitate](../02-Security/README.md) și [Concepte de bază](../01-CoreConcepts/README.md) sunt de acord: identitatea este o recomandare SHOULD și o convenție a exemplelor. [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py) `test_identity_comes_from_token_not_client_info_or_headers` | Niciunul |
| Compatibilitatea și soluția de rezervă pentru stdio | SUPERFICIAL | OK | Participanți înghețați în [lecția 3.20](../03-GettingStarted/20-migrate-legacy-peer/README.md); [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) (25 de teste, inclusiv măsuri de protecție pentru observarea la distanță) precum și porturi TypeScript, C#, Rust și Java. Erorile de permisiune sunt separate de soluția de rezervă | Observațiile la distanță nu certifică suportul găzduit din iulie |
| Fără sesiuni; handle-uri emise de server | OK | OK | Formularea „tichet de revendicare” în [3.17](../03-GettingStarted/17-stateless-core/README.md); handle-ul apelantului A este refuzat apelantului B în [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) | Niciunul |
| Antete HTTP obligatorii și GET învechit | OK | OK | Cazuri negative pentru antete reutilizate în [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py), inclusiv `test_tools_list_without_mcp_name_passes` | Niciunul |
| Oglindirea parametrilor personalizați și politica gateway-ului | SUPERFICIAL | OK | [Laboratorul gateway-ului](../05-AdvancedTopics/mcp-gateway-policy/README.md): adnotare fără secrete `region`, validă/adnotări invalide, corp neconcordant; Python (44 de teste) și [TypeScript](../../../05-AdvancedTopics/mcp-gateway-policy/solution/typescript/test/gateway.test.ts) (27) | Politica APIM opțională nu este aplicată unui gateway activ (NEVERIFICAT; nu există resurse plătite) |
| Răspuns SSE abandonat, reîncercări | SUPERFICIAL | OK | Teste pentru răspunsuri abandonate de gateway (un ID nou al cererii nu repetă scrierea); [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py); [urme în timp real](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | Urmele în timp real folosesc transporturi în memorie |
| Abonări versus notificări de cerere | SUPERFICIAL | OK | [Lecția 3.19](../03-GettingStarted/19-subscriptions/README.md): confirmare, filtru, ID de abonare, închidere și reascultare, `test_graceful_close_then_relisten_and_refetch`; [înregistrator wire](../../../03-GettingStarted/19-subscriptions/solution/python/wire_recorder.py) | doar Python |
| Câmpuri de cache și ordine stabilă a instrumentelor | OK | OK | verificări 3.17; [`test_tool_design.py`](../../../08-BestPractices/tool-design/solution/python/test_tool_design.py) | Niciunul |
| Cache privat, paginare, economia cache-ului pentru prompturi | SUPERFICIAL | OK | [Laborator de cache](../04-PracticalImplementation/caching/README.md); [`test_caching.py`](../../../04-PracticalImplementation/samples/python/tests/test_caching.py) (13: la rece/la cald/numărători pentru elemente expirate, cursori distincți, schimbarea apelantului, o `listChanged` invalidare, MRTR niciodată memorat în cache, stabilitatea prefixului promptului măsurată separat); [Port TypeScript](../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) (8) | Stabilitatea prefixului promptului se măsoară în octeți, nu prin accesări cache-ului furnizorului |
| Erori de resurse și rezervate | OK | OK | Referință rapidă pentru erori din [ghidul din 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) acoperă `-32021`, serverul vechi `-32002` și intervalul rezervat | Niciuna |
| Metode eliminate și Logging depreciat | OK | OK | Notă privind nivelul de jurnalizare pe fișa de referință; `ping` și `logging/setLevel` return `404` cu `-32601` în [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) | Niciuna |
| Propagarea urmelor pe saltul MCP | SUPERFICIAL | OK | W3C `traceparent`/`tracestate`/`baggage` aserțiuni în testele gateway-ului; urme corelate în două procese din [`test_two_replicas.py`](../../../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python/test_two_replicas.py) | Nu rulează niciun backend de export |
| MRTR și `resultType` | OK | OK | [`test_result_type.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_result_type.py) respinge o valoare necunoscută și limitează „absent înseamnă complet” la participanții anteriori | Niciuna |
| Solicitarea de elicitare în modul URL | SUPERFICIAL | OK | [`test_url_mode.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_url_mode.py) (22): destinație exactă, consimțământ, fără preîncărcare, fără secrete în cadre, reîncercare pentru rezultat, fără `elicitation/complete`; paritate Java [`UrlClientTest`](../../../03-GettingStarted/18-multi-round-trip/solution/java/src/test/java/com/microsoft/mcp/sample/mrtr/UrlClientTest.java) | Nu este lansat niciun browser; destinația este o configurație de test loopback |
| Roots/Sampling ca noțiuni de compatibilitate | OK | OK | [3.14](../03-GettingStarted/14-sampling/README.md) își păstrează URL-ul și redirecționarea; [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md) începe cu argumente explicite; [5.6](../05-AdvancedTopics/mcp-sampling/README.md) este „Apelează direct un model” | Niciuna |
| Negocierea generică a extensiilor | SUPERFICIAL | OK | Aceeași solicitare cu și fără extensia în [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py) și [`test_events.py`](../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/test_events.py); fallback-ul de non-suport EMA | Niciuna |
| Politica de lansare a extensiilor | ÎNVECHIT | OK | Experimental, Beta și Stable, precum și suportul pentru pachet vs wire vs gazdă, în [ghidul din 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | Niciuna |
| Async Tasks | SUPERFICIAL | OK | [laboratorul Tasks](../05-AdvancedTopics/mcp-tasks/README.md): cu înscriere voluntară, imediat vs sarcină, repornire, interogare periodică cu variație aleatorie, `tasks/update`, rezultat terminal, intenție de anulare, apelant greșit; Python (21 de teste) și C# [`SelfTest.cs`](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/SelfTest.cs) | specificația Tasks fixată la `ext-tasks@cc9aaac`; niciun laborator Tasks pentru TypeScript sau Rust |
| MCP Apps | OK | OK | Comparație cu gazdă fără interfață de utilizator în [3.15](../03-GettingStarted/15-mcp-apps/README.md) | Niciuna |
| Autentificare gestionată enterprise și extensia M2M | LIPSEȘTE | OK | [opțională pentru enterprise](../05-AdvancedTopics/mcp-enterprise-auth/README.md): șapte transcrieri HTTP, Python (33 de teste) și TypeScript (13); trei categorii distincte de public, respingerea publicului greșit și fallback de non-suport | Doar emitente locale: Entra și Okta reale, aserțiuni SAML și `server/discover` din configurația de test sunt NEVERIFICATE |
| Skills, Server Cards, Events | LIPSEȘTE | OK | [Pagina de comparație](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) cu etapă și dată; o opțiune limitată în [`mcp-beta-extensions`](../05-AdvancedTopics/mcp-beta-extensions/README.md) (17 teste); verificări de carduri și competențe în [`test_discover_vs_trust.py`](../../../06-CommunityContributions/discover-vs-trust/solution/python/test_discover_vs_trust.py) | Skills sunt testate doar pe partea gazdei |
| OAuth, metadate de resurse, CIMD/DCR | OK | OK | Ordinea înregistrării este precizată în [Securitate](../02-Security/README.md); testul fallback-ului DCR este păstrat | Niciuna |
| Verificări RFC 9207 împotriva confuziei | OK | OK | Lecția trimite la cazul `flow.test.ts` și numește cei trei emitenți | Niciuna |
| Domenii de aplicare și autentificare step-up | SUPERFICIAL | OK | Reuniunea domeniilor de aplicare, reîncercări limitate, refuzul păstrează accesul existent: teste gateway pentru step-up | Fără flux de browser PKCE (NEVERIFICAT) |
| Tokenuri de reîmprospătare și descoperirea emitentului pe bază de cale | SUPERFICIAL | OK | Ordinea descoperirii emitentului cu cale și un token de reîmprospătare refuzat în testele enterprise; niciunul nu extinde accesul | Niciuna |
| Redirecționarea tokenurilor, confuzie de deputat, SSRF, furt de handle | OK | OK | „Deturnarea handle-ului de stare” pentru endpoint-uri moderne în [Securitate](../02-Security/README.md) | Niciuna |
| Otrăvirea instrumentelor, rezultat de instrument injectat, lanț de aprovizionare | SUPERFICIAL | OK | Poartă offline în [descoperire-vs-încredere](../06-CommunityContributions/discover-vs-trust/README.md): descrierea modificată necesită o aprobare nouă, rezultatul rămâne date; verificări de proiectare a instrumentelor | Niciuna |
| Registru/descoperire/publicare | SUPERFICIAL | OK | Local `server.json` validat în raport cu o schemă fixată; identitatea pachetului și spațiul de nume reconciliate; fără trimitere publică | Niciuna |
| Inspector, contracte și regresie | SUPERFICIAL | OK | [`conformance.yml`](../../../.github/workflows/conformance.yml) acum include 32 de scenarii obligatorii pentru clientul SDK și 37 de scenarii obligatorii pentru serverul de testare, înregistrări wire păstrate și controale negative cu eșec exact pentru ambele roluri; [rezultate ulterioare](#conformance-follow-up-december-5) | Serverul canonic păstrează 29 de verificări etichetate `not implemented in lesson scope`; rezultatul curat al configurației de test nu îl certifică. Un mock de client upstream este explicit vechi; șapte scenarii informative nu sunt acceptate de acest driver. Inspector 2.17.0 rămâne NEVERIFICAT |
| Scalare, serverless și cost/latență | SUPERFICIAL | OK | [Laborator cu două replici](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md): procese separate, stocare partajată, replică reciclată, latență și urme corelate (7 teste) | Implementarea ACA este o opțiune opțională, nu este rulată (NEVERIFICAT; contra cost) |
| Proiectarea instrumentelor și rezultate structurate | SUPERFICIAL | OK | [Proiectarea instrumentelor](../08-BestPractices/tool-design/README.md) (37 de teste): rezultate de tip tablou și scalare, eșec de schemă, compoziție limitată, doar local `$ref` | Alegerea instrumentului de către model folosește un stub determinist, nu un model activ |
| Cursor de paginare gol | OK | OK | Cursorele goale și omise sunt testate separat în [`test_pagination.py`](../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) | Niciuna |
| Migrarea între limbaje | INCONSISTENT | OK | O [transcriere wire partajată](../../../03-GettingStarted/17-stateless-core/wire-transcript.json); [fișe](../../../03-GettingStarted/20-migrate-legacy-peer/cards) pentru fiecare limbaj; [matrice de capabilități](../03-GettingStarted/20-migrate-legacy-peer/capability-matrix.md) cu [capturi Learn datate](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md) și o sondă modernă așteptată ca nesuportată | Go și Ruby sunt doar note de referință; reviziile găzduite Foundry rămân NEVERIFICATE |
| Îndrumări pentru colaboratori și actualitatea dovezilor | ÎNVECHIT | OK | [AGENTS.md](../AGENTS.md) folosește 00–12, rândul C# 2.4.1 și o regulă explicită de înlocuire | Niciuna |

## Acoperirea listei de verificare normative

| Element din lista de verificare | Lecție | Test | Rezultat |
| --- | --- | --- | --- |
| M1 Fără sesiuni; handle-urile nu sunt autorizare | [3.17](../03-GettingStarted/17-stateless-core/README.md), [Securitate](../02-Security/README.md) | [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) (apelantului B i s-a refuzat handle-ul apelantului A); [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) | Testat |
| M2 Fără initialize; per-solicitare `_meta`; `-32022` | [3.17](../03-GettingStarted/17-stateless-core/README.md), [primul server](../03-GettingStarted/01-first-server/README.md) | [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py); [`test_transcript.py`](../../../03-GettingStarted/17-stateless-core/test_transcript.py) | Testat |
| M3 `server/discover`; reguli de sondare stdio | [3.20](../03-GettingStarted/20-migrate-legacy-peer/README.md), [3.13](../03-GettingStarted/13-mcp-inspector/README.md) | [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) și porturi | Testat |
| M4 `subscriptions/listen` | [3.19](../03-GettingStarted/19-subscriptions/README.md) | [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) | Testat (Python) |
| M5 Fără `ping`/`logging/setLevel`; per-solicitare `logLevel` | [ghidul din 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py); [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py) | Testat |
| M6 Tasks cu înscriere voluntară; get/actualizare/anulare | [laboratorul Tasks](../05-AdvancedTopics/mcp-tasks/README.md) | [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py); [`SelfTest.cs`](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/SelfTest.cs) | Testat |
| M7 MRTR `input_required`, ID nou, stare opacă legată | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_protocol.py`](../../../03-GettingStarted/18-multi-round-trip/test_protocol.py); [`test_mrtr.py`](../../../03-GettingStarted/tests/python/test_mrtr.py) | Testat |
| M8 `resultType`; necunoscut este respins; absent doar pentru participanții mai vechi | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_result_type.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_result_type.py) | Testat |
| M9 Fără reluare SSE; ID nou; siguranță la reluare la nivelul aplicației | [laboratorul Gateway](../05-AdvancedTopics/mcp-gateway-policy/README.md), [sidecar-uri](../08-BestPractices/reliability-sidecars/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) | Testat |
| m1 Negocierea extensiilor | [laboratorul Tasks](../05-AdvancedTopics/mcp-tasks/README.md), [opțiune Beta](../05-AdvancedTopics/mcp-beta-extensions/README.md) | [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py); [`test_events.py`](../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/test_events.py) | Testat |
| m2 Chei de urmărire W3C în `_meta` | [laboratorul Gateway](../05-AdvancedTopics/mcp-gateway-policy/README.md), [două replici](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`test_two_replicas.py`](../../../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python/test_two_replicas.py) | Testat |
| m3 Deterministă `tools/list` ordine | [3.17](../03-GettingStarted/17-stateless-core/README.md) | [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) | Testat |
| m4 `Mcp-Method`, `Mcp-Name`, `Mcp-Param-*`; `400`/`-32020`; nu acreditări | [laboratorul Gateway](../05-AdvancedTopics/mcp-gateway-policy/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`gateway.test.ts`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/typescript/test/gateway.test.ts) | Testat |
| m5 `ttlMs`/`cacheScope`; cache-uri private; TTL nu este interogare periodică | [laboratorul Caching](../04-PracticalImplementation/caching/README.md) | [`test_caching.py`](../../../04-PracticalImplementation/samples/python/tests/test_caching.py); [`cache.test.ts`](../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) | Testat |
| m6 Resursă lipsă `-32602`; acceptă versiunea veche `-32002` | [ghidul din 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py); [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) | `-32602` testat; acceptarea `-32002` este predată (nicio configurație de test pentru serverul de resurse vechi) |
| m7 RFC 9207 `iss` | [Securitate](../02-Security/README.md) | `02-Security/samples/cimd-dcr-auth/test/flow.test.ts`; teste enterprise | Testat |
| m8 DCR `application_type` | [Securitate](../02-Security/README.md), [transcriere enterprise 07](../05-AdvancedTopics/mcp-enterprise-auth/transcripts/07-client-registration.md) | `cimd-dcr-auth` test DCR; [`test_enterprise_auth.py`](../../../05-AdvancedTopics/mcp-enterprise-auth/solution/python/test_enterprise_auth.py) | Testat |
| m9 Acreditări indexate după emitent | [Securitate](../02-Security/README.md) | `flow.test.ts`; teste enterprise Python și TypeScript | Testat |
| m10 JSON Schema 2020-12; orice valoare JSON; fără rețea `$ref`; compoziție limitată | [Proiectarea instrumentelor](../08-BestPractices/tool-design/README.md) | [`test_tool_design.py`](../../../08-BestPractices/tool-design/solution/python/test_tool_design.py); teste pentru schema de ieșire 3.20 | Testat |
| m11 Nu `elicitation/complete`; mod URL pentru intrări sensibile | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_url_mode.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_url_mode.py) | Testat |
| Alocarea erorilor m12 | [Ghid din 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | `-32020` gateway, `-32021` Tasks, `-32022` 3.17 | Testat; „nu emite niciodată `-32002` sau `-32042`” este predat |
| D1 Roots, eșantionare, protocol, înregistrare | [3.14](../03-GettingStarted/14-sampling/README.md), [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md), [5.6](../05-AdvancedTopics/mcp-sampling/README.md) | Înlocuiri testate: refuz explicit al handle-ului în `test_advanced.py`; pentru fiecare cerere `logLevel` în [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py) | Înlocuiri testate; data eligibilității 2027-07-28 este predată, nu este o promisiune de eliminare |
| D2 HTTP+SSE vechi | [Ghid din 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | Legacy fără `404` în `05-AdvancedTopics/tests/conftest.py` | Testat |
| D3 Eșantionare `includeContext` | [5.6](../05-AdvancedTopics/mcp-sampling/README.md) | Niciunul | Predat: niciun eșantion curent nu trimite Sampling |
| D4 Compatibilitate DCR exclusivă | [Securitate](../02-Security/README.md) | Testul de rezervă DCR este păstrat | Testat |
| Limite numerice PR 2710 | [Ghid din 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | Niciunul | Predat: o corecție a generatorului de scheme, fără suprafață de rulare |
| Ciclul de viață SEP-2596, procesul SEP-1850 | [Ghid din 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | Niciunul | Predat ca proces, nu ca RPC-uri |
| Tokenuri de reîmprospătare SEP-2207 | [Opțional pentru companii](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | Testul tokenului de reîmprospătare a fost refuzat | Testat |
| Acumularea domeniilor SEP-2350 | [Laborator Gateway](../05-AdvancedTopics/mcp-gateway-policy/README.md) | Teste de escaladare | Testat |
| Ordinea metadatelor AS SEP-2351 | [Opțional pentru companii](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | Testul emitentului cu cale | Testat |
| PR 2463 lista = set autorizat, poate fi goală | [Ghid din 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md), [laborator de caching](../04-PracticalImplementation/caching/README.md) | Comutarea apelantului în `test_caching.py` | Predat; listele per apelant sunt exersate, dar nu și lista autorizată goală |
| Paginare: cursor gol, un domeniu, fluctuație/reîncercare cu întârziere | [Paginare](../04-PracticalImplementation/pagination/README.md) | [`test_pagination.py`](../../../04-PracticalImplementation/samples/python/tests/test_pagination.py); `test_poll_delay_adds_bounded_jitter_and_backs_off_without_a_suggestion` | Testat |
| Anulare și încadrare HTTP | [Funcționalități de protocol](../05-AdvancedTopics/mcp-protocol-features/README.md) | `test_http_request_contract_and_boundary` (`404` + `-32601`, `202` gol) | Testat |
| Semnale keep-alive SSE, `X-Accel-Buffering: no` | [Funcționalități de protocol](../05-AdvancedTopics/mcp-protocol-features/README.md) | `test_progress_commits_an_unbuffered_sse_response_and_plain_results_stay_json` | Testat |
| Durata de viață stdio, oprire, unicitatea ID-urilor cererilor | [3.18](../03-GettingStarted/18-multi-round-trip/README.md), [în timp real](../05-AdvancedTopics/mcp-realtimestreaming/README.md) | teste la închiderea stdin; testul ID-ului cererii în [`test_traces.py`](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | Testat |
| Fără secrete în formulare; Roots nu impun reguli; completările sunt limitate la 100 | [3.18](../03-GettingStarted/18-multi-round-trip/README.md), [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md) | Teste pentru secrete în cadre în `test_url_mode.py` | Formularele sunt testate; limita de 100 este predată (niciun exemplu de curs nu implementează completarea) |
| SEP-2484 este o condiție pentru SEP | [README de conformitate](../.github/conformance/README.md) | Niciunul | Predat |
| Extensie: Apps (Stabil) | [3.15](../03-GettingStarted/15-mcp-apps/README.md) | Proiect gazdă Apps existent | Predat prin comparația cu o gazdă fără interfață UI |
| Extensie: EMA, Client Credentials (Stabil) | [Opțional pentru companii](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | [`test_enterprise_auth.py`](../../../05-AdvancedTopics/mcp-enterprise-auth/solution/python/test_enterprise_auth.py) | Testat (emitenți locali) |
| Extensie: Tasks (Beta) | [Laborator Tasks](../05-AdvancedTopics/mcp-tasks/README.md) | `Mcp-Name` este ID-ul sarcinii; anularea nu înseamnă finalizare | Testat |
| Extensie: Skills, Server Cards, Events (Beta) | [Pagină de comparație](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) | `test_discover_vs_trust.py`; `test_events.py` | Testat (opțional) |
| Extensie: Experimental | [Pagină de comparație](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) | Niciunul | Predat: fixați reviziile, doar opționale |

## Rezumatul modificărilor

| Secțiune succintă | Element | Ce s-a schimbat | Fișiere | Teste | Rezultat |
| --- | --- | --- | --- | --- | --- |
| §1, §6.1 | Lacună 1: caching privat | Client cache cu două entități; o singură `listChanged` invalidare; MRTR nu este niciodată pus în cache | [`caching/`](../04-PracticalImplementation/caching/README.md) | `test_caching.py` (13), `cache.test.ts` (8) | Trecut |
| §1, §6.2 | Lacună 2: ascultare și recuperare | Lecția 3.19 cu două fluxuri capturate, reascultare și o cheie de operație | [`19-subscriptions/`](../03-GettingStarted/19-subscriptions/README.md) | `test_subscriptions.py` (14) | Trecut |
| §1, §6.3 | Lacună 3: Tasks durabile | Laborator Tasks în Python și C# (pachetul Tasks 2.4.1) | [`mcp-tasks/`](../05-AdvancedTopics/mcp-tasks/README.md) | `test_tasks.py` (21), `SelfTest.cs` | Trecut |
| §1, §6.5 | Lacună 4: gateway | `x-mcp-header` oglindire, politică autentificată, escaladare și traseu W3C | [`mcp-gateway-policy/`](../05-AdvancedTopics/mcp-gateway-policy/README.md) | Python 44, TypeScript 27 | Trecut |
| §1, §6.7 | Lacună 5: condiție de migrare | Lecția 3.20 cu parteneri înghețați în cinci limbaje | [`20-migrate-legacy-peer/`](../03-GettingStarted/20-migrate-legacy-peer/README.md) | Python 25; TypeScript 30; C# 7; Rust 13; Java 19 | Trecut |
| §2 | Fișe de migrare SDK | Fișe pentru TypeScript, Python, C#, Rust și Java; Go/Notă de referință Ruby; note despre niveluri și instrumente | [`cards/`](../../../03-GettingStarted/20-migrate-legacy-peer/cards) | Suitele lecției 3.20 | Trecut |
| §2, §4 | C# 2.4.1 | Versiunile fixate au fost mutate de la 2.4.0 după rularea testelor de regresie; pachetul Tasks a fost adăugat | `.csproj` fișiere din modulele 03–05 | Suite NuGet | Trecut |
| §3 | Rânduri din matricea lacunelor | Toate cele 36 de rânduri sunt acum OK, cu note reziduale | Consultați [matricea lacunelor](#updated-gap-matrix) | Conform listei | Trecut |
| §4 | Verificare de disponibilitate 3.18 | Verificarea așteaptă un răspuns real; nicio aserțiune nu a fost slăbită | [`readiness.py`](../../../03-GettingStarted/18-multi-round-trip/readiness.py) | rulare §10 | Trecut |
| §4 | Paritate Java și Rust | Java 3.17 exclusiv Core/fixture-uri 3.18 și portul Java 3.20 pentru parteneri vechi; Rust 3.17 cu selecția Discover | `17-stateless-core/solution/{java,rust}`, `18-multi-round-trip/solution/java`, `20-migrate-legacy-peer/solution/java` | Suite Maven și Cargo | Trecut |
| §4 | Precizări privind serviciile găzduite | Paginile Foundry precizează că revizia unui endpoint găzduit nu este atestată | [`16-foundry-toolbox`](../03-GettingStarted/16-foundry-toolbox/README.md), [`mcp-foundry-toolbox`](../05-AdvancedTopics/mcp-foundry-toolbox/README.md) | Niciunul (text) | Finalizat |
| §5 | 3.14, 5.4, 5.6, 3.2, 3.13 | Etichetele vechi de navigare au fost retrase, URL-urile păstrate; enunțurile despre ciclul de viață au fost rescrise | README-urile lecțiilor | Niciunul (text) | Finalizat |
| §5 | Timp real și sidecar-uri | „Întreabă din nou mai târziu”, „anunță-mă când se schimbă”, „spune-mi cum merge”, unul lângă altul, câte un traseu de eroare fiecare | [`traces/`](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | `test_traces.py` (20) | Trecut |
| §6.4 | Consimțământ pentru modul URL | Mod formular vs. URL, destinație exactă, consimțământ, fără preîncărcare, reîncercare pentru rezultat | `18-multi-round-trip/solution/{python,java}` | `test_url_mode.py` (22), `UrlClientTest` | Trecut |
| §6.6 | Discover nu înseamnă încredere | Registry, Server Cards, `server/discover` și `tools/list` comparate; local `server.json` | [`discover-vs-trust/`](../06-CommunityContributions/discover-vs-trust/README.md) | `test_discover_vs_trust.py` (37) | Trecut |
| §6.8 | Opțional pentru companii | Delegarea utilizatorului, M2M, EMA ID-JAG, trei audiențe, soluție de rezervă | [`mcp-enterprise-auth/`](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | Python 33, TypeScript 13 | Trecut |
| §6.9 | Două replici | Procese separate, stocare partajată, replică reutilizată, latență și trasee | [`two-replicas/`](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | `test_two_replicas.py` (7) | Trecut; ACA NEVERIFICAT |
| §3 | Proiectarea instrumentelor | Rezultate structurate și siguranța schemelor | [`tool-design/`](../08-BestPractices/tool-design/README.md) | `test_tool_design.py` (37) | Trecut |
| §3 | Extensii beta | Comparație cu etape și o opțiune Events | [`mcp-beta-extensions/`](../05-AdvancedTopics/mcp-beta-extensions/README.md) | `test_events.py` (17) | Trecut |
| §3, §7 | Condiție de conformitate | Suite client și server cu versiuni fixate; controale negative; streaming/identitate/remedierea originii în serverul canonic | [`conformance.yml`](../../../.github/workflows/conformance.yml), [`client.py`](../../../.github/conformance/client.py), [gateway](../../../03-GettingStarted/17-stateless-core/solution/python/server.py) | 32 de scenarii client, 37 de scenarii pentru serverul fixture, ambele controale negative și teste de regresie pentru gateway | Fixture-ul trece fără probleme; exemplul lecției păstrează 29 de verificări de bază cu domeniu explicit |
| §7 Ulterior | Observații la distanță datate | A fost capturată o sondă de descoperire din iulie refuzată și o conexiune veche aleasă independent, care negociază 2025-06-18; fără acreditări sau apeluri de instrumente | [`remote-observations/`](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md), [`observe_learn.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/observe_learn.py) | Cinci `RemoteObservationTests` în suita de migrare cu 25 de teste; doar parteneri locali și cadre păstrate | Trecut; fără afirmații privind compatibilitatea la distanță din iulie |
| §8 | Acoperire | Fiecare element din listă este asociat | Consultați [acoperirea](#coverage-of-the-normative-checklist) | Conform listei | Finalizat |
| §0.7 | Îndrumări pentru colaboratori | Domeniul 00–12, tabel SDK datat, regulă de înlocuire | [AGENTS.md](../AGENTS.md), [jurnal de modificări](../changelog.md) | Niciunul (text) | Finalizat |
| §10 | Remedierea colecției | Fără calificator `pytest` în modulul 05 rulează doar suita modulului | [`pytest.ini`](../../../05-AdvancedTopics/pytest.ini) | 33 au trecut | Trecut |

## Criterii de finalizare pentru foaia de parcurs

| Fază | Criterii de finalizare | Stare |
| --- | --- | --- |
| Acum | Nicio afirmație universală despre negocierea inițială sau primul apel pe calea cursantului | Îndeplinit: lecțiile Inspector și client au fost rescrise; transcrierea partajată trimite `tools/list` primul |
| Acum | Testul de cache eșuează dacă cheile sunt partajate între entități | Îndeplinit: `test_caching.py` teste de partiționare și comutare a apelantului |
| Acum | CI specifică versiunea upstream exactă, revizia și scenariul; un fixture negativ face ca sarcina să eșueze | Îndeplinit: `conformance.yml` fixează versiunea, revizia și setul de cerințe; `broken_server.py` eșuează `sep-2575`. [Dovezi GitHub Actions](#observed-github-actions) la revizia indicată |
| Acum | patch-ul .NET evaluat | Îndeplinit: 2.4.1 revizuit și versiunile fixate actualizate |
| Urmează | Două fluxuri separate capturate | Îndeplinit: recorder de trafic 3.19 |
| Urmează | O sarcină supraviețuiește repornirii clientului; Tasks nu sunt utilizate fără activare explicită | Îndeplinit: `test_tasks.py` |
| Urmează | Antet/consistența corpului și identitatea verificate | Îndeplinit: teste gateway |
| Urmează | Niciun test nu necesită acreditări de producție | Îndeplinit: doar emitenți locali, participanți loopback și date înghețate |
| Mai târziu | Matricea capabilităților cu dovezi sau un motiv NEVERIFICAT pentru fiecare celulă | Îndeplinit: [matricea capabilităților](../03-GettingStarted/20-migrate-legacy-peer/capability-matrix.md) |
| Mai târziu | Observații la distanță datate | Îndeplinit pentru endpointul public Learn: [cadre datate în UTC și reproducere](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md) separă verificarea din iulie, despre care se anticipa că nu va fi acceptată, de catalogul din 2025-06-18. Foundry și gazdele interactive rămân NEVERIFICATE |
| Mai târziu | Verifică din nou extensiile Beta și ținta din martie 2027 după publicare | Amânat până când există o revizie stabilă etichetată, conform cerinței din brief |

### Acceptarea implementării reconciliată

Poarta de verificare smoke a serverului din etapa Acum nu acoperea toate recomandările din §3. Acest
demers ulterior furnizează clientul SDK conștient de scenarii, toate cele 32 de scenarii client
obligatorii, un job CI separat pentru client și rezultatele păstrate. Limitările de
[conformitate](../.github/conformance/README.md#read-the-results-with-care)
separă în continuare acoperirea cu fixture-uri complete de serverul cu setul canonic și
scenariile informative neacceptate de eșecurile obligatorii.

Elementele de implementare deschise anterior au fost reconciliate cu commit-urile lor
și cu dovezile de execuție. Urmărirea traducerilor este exclusă la cererea utilizatorului,
deoarece traducerile sunt generate automat.

## Decizii deschise și valori implicite

Responsabilii de mentenanță ar trebui să confirme aceste valori implicite.

1. **Poartă de interoperabilitate obligatorie:** Python plus TypeScript. Ținta canonică de
   conformitate este serverul Python din lecția 3.17.
2. **Extensii garantate:** Apps (Stable) și Tasks (Beta). Orice altceva este
   opțional.
3. **Implementare în cloud cu plată:** opțională, nu un rezultat evaluat.
4. **Nicio promisiune pentru fiecare celulă:** Limitele extensiilor Java, cele două avertismente despre mediile găzduite
   și modulul Go lipsă sunt menționate în matricea capabilităților.
5. **Versiunea fixată pentru conformitate:** brief-ul menționa v0.1.16, care precedă setul de cerințe din iulie. Poarta fixează versiunea
   la `0.2.0-alpha.12` cu `c37eec8` cu
   `--requirements 2026-07-28`. Înlocuiește-o cu prima versiune stabilă care
   include setul din iulie.

### Note pentru responsabilii de mentenanță

- TypeScript, C# și Rust `Auto` revin la `initialize` după o
  `-32010`. Laboratoarele previn această retrogradare; această protecție este o practică, nu o
  regulă a specificației. Încă nu a fost depusă nicio problemă în upstream.
- Proxy-ul npm intern apare în URL-urile unor fișiere lock. `resolved` URL-uri.
- Mostrele Aspire și Foundry încă trag tranzitiv pachete MCP mai vechi.
- `openai==3.61.0` (o fixare de versiune Dependabot în upstream) nu era disponibilă în
  oglinda mașinii de compilare; instalarea CI a modulului 05 nu a putut fi reprodusă local.
- markdownlint (regulile implicite) nu arată încălcări noi ale regulilor față de commit-ul de bază, cu excepția lungimii liniei
  MD013, configurația de bază existentă, (și un MD034 în) configurația de bază existentă și un MD034 în
  `08-BestPractices/tool-design/README.md`. Acel e-mail neîncadrat este păstrat intenționat:
  `test_lesson_readme_lists_every_fixture_request` verifică dacă README-ul
  conține textual fiecare cerere de fixture.

## Elemente NEVERIFICATE

| Element | Motiv |
| --- | --- |
| Rulări locale Windows pe Python 3.13.17 | Doar 3.13.14 era disponibil local; fluxul Linux observat este configurat pentru 3.13.17 |
| Restaurări din npm și PyPI publice | Restaurările au folosit o oglindă internă |
| Scenarii informative ale porții clientului | Șapte extensii neimplementate/cazuri apărute după lansare sunt păstrate ca neacceptate, nu sunt punctate pentru iulie. Scenariile obligatorii sunt exercitate |
| Inspector 2.17.0 | Necesită o sesiune interactivă de browser |
| Politica APIM | Neaplicată; ar necesita un gateway cu plată |
| Implementare ACA cu două replici | Opțională, cu plată |
| Entra sau Okta reale, SAML, flux de browser PKCE | Doar emitenți locali, prin proiectare |
| Mostre Rust locale pe Windows care necesită un compilator C | Nu există compilator pe mașina locală; joburile CI pentru mostrele respective au trecut pe Linux la revizia menționată |
| Integrarea gazdei AI Toolkit din modulul 10 | Jobul CI pentru mostra offline a trecut; asta nu testează gazda AI Toolkit reală |
| Revizii Foundry găzduite și interoperabilitatea cu gazde interactive | Observația la distanță datată acoperă doar endpointul public Learn și clientul SDK Python; nu au fost folosite niciun endpoint de tenant, acreditări reale, Inspector sau VS Code |
| Java 3.20: Spring AI `protocol: MODERN`; `-32022`, `-32020`, `-32021` de la un participant real | Suita utilizează SDK-ul direct; niciun participant înghețat nu trimite acele erori, așa că un transport stub le acoperă |
| Specificația Tasks dincolo de `ext-tasks@cc9aaac` | Extensia Beta se poate schimba |
| Tasks în TypeScript sau Rust; Rust 3.18; abonamente non-Python | În afara limbajelor obligatorii din brief |

## Demers ulterior pentru traduceri

Exclus la cererea utilizatorului: traducerile sunt generate automat.
Nu au fost modificate fișiere traduse sau configurații de traducere.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->