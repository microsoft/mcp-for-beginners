# Raport de implementare privind lacunele pentru producție

Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Data raportului:** 2026-12-05.
**Document de referință:** „MCP pentru începători: unde nu ajunge cursul actual la nivelul necesar pentru producție”,
auditat la `063e064` în raport cu revizia stabilă 2026-07-28.
**Baza ramurii:** `063e06425d9eebc2074ab2c85810ecd13ea32140`.
**Domeniu:** Sursele în limba engleză din modulele 00–12, documentele din rădăcină și CI. Niciun fișier din
`translations/` sau `translated_images/` nu a fost modificat.

> [!NOTE]
> Acest raport înlocuiește afirmațiile despre lacunele deschise din
> [inventarul migrării din 2026-07-28](mcp-2026-07-28-migration.md) în cazurile în care cele două
> nu concordă. Inventarul este păstrat nemodificat ca istoric de audit datat.

## Cum se citesc rezultatele

**Poarta lipsă pentru client/server este acum implementată.** Reconcilierea planului
din 5 decembrie a constatat că poarta inițială testa doar serverele. Actualizarea ulterioară
adaugă toate cele 32 de scenarii obligatorii pentru client din proiectul upstream și un client negativ, cu
dovezile păstrate. Cele 36 de rânduri ale matricei sunt OK conform criteriilor didactice/pentru fixture
de mai jos, nu ca certificare a pregătirii pentru producție. Cinci eșecuri ale serverului
canonic au fost remediate; **29 rămân incluse explicit în baza de referință ca
neimplementate în domeniul lecției**.

- **Testat** înseamnă că un test inclus în depozit verifică comportamentul și a trecut în
  mediul de mai jos.
- **Predat** înseamnă că o lecție explică regula, dar niciun exemplu din curs nu are o
  suprafață executabilă pentru aceasta. Motivul este precizat.
- **NEVERIFICAT** înseamnă o verificare care nu a fost rulată, cu indicarea motivului.
- Un statut OK în matricea lacunelor înseamnă că acțiunea recomandată în document
  a fost efectuată și că fixture-ul sau testul aferent a trecut. Nu certifică fiecare
  implementare din curs.

## Mediu

| Instrument | Versiune utilizată | Ținta din depozit |
| --- | --- | --- |
| Python | 3.13.14 | 3.13.17 (indisponibil pe mașina de build; NEVERIFICAT pentru versiunea exactă de patch) |
| `mcp` (Python SDK) | 2.3.0 | 2.3.0 |
| pytest | 9.2.0 | 9.2.0 |
| Node.js | 26.14.0 | 26.14.0 |
| .NET SDK | 10.0.404 | 10.0.404 |
| `ModelContextProtocol` (C#) | 2.4.1 | 2.4.1 |
| Java (Temurin) / Maven | 25.0.5.1 / 3.9.11 | 25.0.5.1+2 |
| Rust (`rustc`, `cargo`) / `rmcp` | 1.100.1 / 3.12.1 | 1.100.1 / 3.12.1 |
| Conformitate upstream | `@modelcontextprotocol/conformance@0.2.0-alpha.12` la `c37eec8` | Consultați [fixarea versiunii de conformitate](#open-decisions-and-defaults) |

Toate rulările locale au avut loc pe Windows 11. Restaurările pachetelor au folosit o oglindă internă, astfel încât
restaurarea din npm sau PyPI public este NEVERIFICATĂ.

Mediul local de mai sus este distinct de
[rulările GitHub Actions observate](#observed-github-actions).
[Observațiile la distanță datate](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md)
au folosit același client Python, fără credențiale sau apeluri de instrumente.

## Reproducerea secțiunii 10

| Comandă | Rezultat |
| --- | --- |
| `python ./03-GettingStarted/17-stateless-core/test_protocol.py -- python ./03-GettingStarted/17-stateless-core/solution/python/server.py` | 5 teste OK, inclusiv acceptarea Origin localhost/127.0.0.1 și respingerea Origin extern |
| `python ./03-GettingStarted/18-multi-round-trip/test_protocol.py -- python ./03-GettingStarted/18-multi-round-trip/solution/python/server.py` | 5 teste OK |
| `python -m pytest -q -p no:cacheprovider ./03-GettingStarted/samples/python/test_calculator.py ./03-GettingStarted/tests/python/test_mrtr.py` | 8 trecute |
| `python -m pytest -q -p no:cacheprovider ./03-GettingStarted/tests/python/test_protocol.py` | 18 trecute |
| `python -m pytest -q -p no:cacheprovider ./06-CommunityContributions/samples/python/test_csv_server.py` | 6 trecute |

Toate cele cinci comenzi au fost rulate din nou pe 5 decembrie după modificările privind observațiile la distanță.
După modificarea Origin pentru loopback, testele protocolului 3.17 și ambele rulări
upstream ale serverului au fost reluate: serverul lecției are 29 de verificări cunoscute, 0 neașteptate și 0 învechite
în baza de referință, iar fixture-ul de referință trece toate cele 37 de scenarii obligatorii
fără o bază de referință. Suita extinsă de migrare a trecut separat **25 de teste,
21 de subteste**; cele cinci teste de observație ale sale folosesc doar loopback sau cadre înghețate.

Verificarea disponibilității HTTP 3.18 nu mai expiră la o primă rulare la rece. Remedierea
se află în [`readiness.py`](../../../03-GettingStarted/18-multi-round-trip/readiness.py);
nicio aserțiune nu a fost slăbită.

### CI pentru exemple și suitele de limbaj

Executorul exemplelor este [`samples_ci.py`](../../../.github/scripts/samples_ci.py), controlat
de [`samples.json`](../../../.github/samples.json). Propriile sale teste unitare trec (55 OK,
inclusiv selectarea suitei de migrare offline când se modifică o captură la distanță).
Acestea sunt rezultate pe suită, nu o rată de succes pentru întregul curs.

| Ecosistem | Rezultat | Ce nu a fost rulat și de ce |
| --- | --- | --- |
| npm (TypeScript) | Trecut | Nimic |
| pip (Python) | Trecut | `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit` NEVERIFICAT (necesită gazda AI Toolkit). Comanda suitei modulului 05 trece (33 trecute), dar instalarea sa în CI este NEVERIFICATĂ deoarece oglinda nu este actualizată cu `openai==3.61.0`, o versiune upstream fixată de Dependabot |
| NuGet (.NET) | Trecut | Nimic |
| Maven (Java) | Trecut | Nimic |
| Cargo (Rust) | Trecut | `03-llm-client` și serverul HTTP `06-http-streaming` necesită un compilator C pentru `ring`/`aws-lc-sys`; NEVERIFICAT pe această mașină |
| Conformitate upstream | Rulări locale ulterioare: toate cele 32 de scenarii obligatorii pentru client trec (402 verificări); cele 37 de scenarii obligatorii pentru serverul fixture trec; ambele controale negative eșuează exact conform așteptărilor; serverul canonic are 29 de eșecuri cunoscute, 0 neașteptate și 0 învechite | Rulările GitHub Actions anterioare de la `def2bac38` au acoperit doar serverele și 34 de eșecuri canonice; nu atestă actualizarea ulterioară |

Un simplu `pytest` în `05-AdvancedTopics` colecta anterior folderele de laborator
recursiv, unde numele `client.py` și `server.py` intră în conflict.
[`05-AdvancedTopics/pytest.ini`](../../../05-AdvancedTopics/pytest.ini) îl limitează acum
la suita modulului, în concordanță cu comanda CI. Laboratoarele își păstrează propriile
`unittest` comenzi.

### Rulări GitHub Actions observate

Rularea de [conformitate](https://github.com/microsoft/mcp-for-beginners/actions/runs/47464520711)
s-a încheiat cu succes la **2026-12-05 la 01:58:02 UTC** pentru
`def2bac38bfe60a1c4e59e6d28f708eaef134846`. Jurnalele sale arată:

- Server canonic: 34 de eșecuri cunoscute în baza de referință, 0 neașteptate, 0 învechite.
- Server fixture: nicio verificare obligatorie eșuată.
- Fixture negativ: cod de ieșire 1 pentru exact cele trei verificări de versiune așteptate.

Rularea [CI pentru exemple](https://github.com/microsoft/mcp-for-beginners/actions/runs/47464520813)
pentru aceeași revizie s-a încheiat cu succes la **2026-12-05 la 02:08:12 UTC**:
toate cele **58 de joburi** au reușit (selecția plus 57 de joburi pentru exemple). Aceasta include
testele de autentificare TypeScript, driverele de protocol, contractele Python/.NET și suitele Java/Rust.
Fluxul de lucru a rulat pe `ubuntu-24.04`; cele cinci joburi pentru limbajele lecției 3.20, inclusiv
noile teste offline de observare la distanță, au trecut. Acestea sunt rezultate ale joburilor
din fluxul de lucru, nu o rată de succes a cazurilor de test pentru întregul curs.

Aceste rulări înlocuiesc dovezile anterioare de la `da9ffd081`, inclusiv
rezerva anterioară din raport privind verificarea Linux în așteptare. Ele atestă doar revizia specificată;
nici un job în coadă, nici succesul unei revizii anterioare nu certifică un commit mai nou.

### Actualizare privind conformitatea, 5 decembrie

Noua [poartă pentru client](../.github/conformance/README.md#sdk-client-and-negative-client)
nu are o bază de referință pentru eșecuri. Toate cele 32 de scenarii obligatorii trec, inclusiv
cazurile negative privind emitentul, creșterea nivelului de scope, metadatele, oglindirea antetelor și MRTR.
Alte șapte scenarii informative nu sunt acceptate în mod explicit de acest
driver, iar eșecurile lor upstream sunt păstrate separat.

Clientul cu metadate lipsă eșuează doar la
`request-metadata:sep-2575-client-populates-meta`. Șapte teste ale executorului acoperă
rezultatele lipsă, reușitele neașteptate și eșecurile greșite. Două teste cu gateway real
acoperă fluxul de abonare remediat și metadatele de identitate. Toate cele cinci comenzi din §10
își păstrează numărul de reușite înregistrat după modificări.

Baza de referință canonică a scăzut de la 34 la 29 după remedierea răspunsurilor listen
bufferizate, adăugarea metadatelor de versiune pentru replici și permiterea Origin-urilor exclusiv loopback
în portările HTTP 3.17 pentru diverse limbaje.
Fiecare intrare rămasă este etichetată `not implemented in lesson scope`;
exemplul de coș cu două instrumente nu expune acele capabilități ale fixture-ului upstream.
Separat, fixture-ul complet de referință trece toate cele 37 de scenarii obligatorii pentru server
fără o bază de referință. Rezultatul fixture-ului nu certifică exemplul din lecție.

Mock-ul de client `json-schema-ref-no-deref` cu versiunea fixată necesită un ciclu de viață mai vechi
selectat explicit. Reușita sa dovedește gestionarea sigură a `$ref` , nu suportul pentru protocolul din iulie
. Driverul înregistrează această excepție alături de celelalte dovezi ale protocolului.

## Matricea actualizată a lacunelor

Fiecare rând păstrează formularea din documentul de referință pentru domeniul respectiv. Numerele de linie din document se referă
la commitul auditat.

| Domeniul specificației | Anterior | Acum | Dovezi | Aspect rămas sau blocaj |
| --- | --- | --- | --- | --- |
| Anvelopa modernă a cererii și erorile de versiune | OK | OK | Anvelopă adnotată în [primul server](../03-GettingStarted/01-first-server/README.md); [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) verifică `-32022` cu `supported`/`requested` | Niciunul |
| Trebuie clientul să efectueze mai întâi descoperirea? | INCORECT | OK | [Inspector](../03-GettingStarted/13-mcp-inspector/README.md) afirmă acum „acest client efectuează mai întâi descoperirea” și arată două prime cereri valide; [`test_transcript.py`](../../../03-GettingStarted/17-stateless-core/test_transcript.py) trimite `tools/list` ca primă cerere modernă în cinci limbaje | Niciunul |
| Câmpurile de identitate versus autentificare | INCONSECVENT | OK | [Security](../02-Security/README.md) și [Core Concepts](../01-CoreConcepts/README.md) concordă: identitatea este o recomandare SHOULD și o convenție a exemplului. [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py) `test_identity_comes_from_token_not_client_info_or_headers` | Niciunul |
| Compatibilitate Stdio și mecanism de rezervă | SUPERFICIAL | OK | Parteneri înghețați în [lecția 3.20](../03-GettingStarted/20-migrate-legacy-peer/README.md); [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) (25 de teste, inclusiv măsuri de protecție pentru observațiile la distanță) plus portări TypeScript, C#, Rust și Java. Erorile de permisiune sunt păstrate distinct de mecanismul de rezervă | Observațiile la distanță nu certifică suportul găzduit pentru versiunea din iulie |
| Fără sesiuni; identificatori emiși de server | OK | OK | Formularea „tichet de revendicare” în [3.17](../03-GettingStarted/17-stateless-core/README.md); identificatorul apelantului A este refuzat apelantului B în [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) | Niciunul |
| Antete HTTP obligatorii și GET învechit | OK | OK | Cazuri negative pentru antete reutilizate în [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py), inclusiv `test_tools_list_without_mcp_name_passes` | Niciunul |
| Oglindirea parametrilor personalizați și politica gateway-ului | SUPERFICIAL | OK | [Laboratorul gateway](../05-AdvancedTopics/mcp-gateway-policy/README.md): adnotare pentru date nesecrete `region`, adnotări valide/invalide, neconcordanță a corpului; Python (44 de teste) și [TypeScript](../../../05-AdvancedTopics/mcp-gateway-policy/solution/typescript/test/gateway.test.ts) (27) | Politica APIM opțională nu este aplicată unui gateway activ (NEVERIFICAT; fără resurse plătite) |
| Răspuns SSE pierdut, reîncercări | SUPERFICIAL | OK | Teste gateway pentru răspunsuri pierdute (un ID nou de cerere nu repetă scrierea); [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py); [urme în timp real](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | Urmele în timp real folosesc transporturi în memorie |
| Abonări versus notificări de cerere | SUPERFICIAL | OK | [Lecția 3.19](../03-GettingStarted/19-subscriptions/README.md): confirmare, filtru, ID de abonare, întrerupere și reluare a ascultării, `test_graceful_close_then_relisten_and_refetch`; [înregistrator de protocol](../../../03-GettingStarted/19-subscriptions/solution/python/wire_recorder.py) | Doar Python |
| Câmpuri cache și ordinea stabilă a instrumentelor | OK | OK | Verificări 3.17; [`test_tool_design.py`](../../../08-BestPractices/tool-design/solution/python/test_tool_design.py) | Niciunul |
| Cache privat, paginare, economia cache-ului pentru prompturi | SUPERFICIAL | OK | [Laboratorul de caching](../04-PracticalImplementation/caching/README.md); [`test_caching.py`](../../../04-PracticalImplementation/samples/python/tests/test_caching.py) (13: numărători la rece/la cald/și după expirare, cursoare distincte, schimbarea apelantului, o singură `listChanged` invalidare, MRTR nu este niciodată memorat în cache, stabilitatea prefixului promptului este măsurată separat); [Portarea TypeScript](../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) (8) | Stabilitatea prefixului promptului este măsurată în octeți, nu în accesări reușite ale cache-ului furnizorului |
| Erori de resurse și erori rezervate | OK | OK | Referință rapidă pentru erori în [ghidul din 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) acoperă `-32021`, serverele vechi `-32002` și intervalul rezervat | Niciuna |
| Metode eliminate și Logging depreciat | OK | OK | Notă despre nivelurile de jurnalizare pe fișa de referință; `ping` și `logging/setLevel` return `404` cu `-32601` în [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) | Niciuna |
| Propagarea urmăririi pe saltul MCP | SUPERFICIAL | OK | W3C `traceparent`/`tracestate`/`baggage` afirmații în testele gateway-ului; urme corelate între două procese în [`test_two_replicas.py`](../../../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python/test_two_replicas.py) | Nu se execută niciun backend de export |
| MRTR și `resultType` | OK | OK | [`test_result_type.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_result_type.py) respinge o valoare necunoscută și limitează „absent înseamnă complet” la omologii anteriori | Niciuna |
| Elucidare în modul URL | SUPERFICIAL | OK | [`test_url_mode.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_url_mode.py) (22): destinație exactă, consimțământ, fără preîncărcare, fără secrete în cadre, reîncercare pentru rezultat, fără `elicitation/complete`; paritate Java [`UrlClientTest`](../../../03-GettingStarted/18-multi-round-trip/solution/java/src/test/java/com/microsoft/mcp/sample/mrtr/UrlClientTest.java) | Nu se lansează niciun browser; destinația este o configurație de test loopback |
| Rădăcini/Eșantionarea ca noțiuni de compatibilitate | OK | OK | [3.14](../03-GettingStarted/14-sampling/README.md) își păstrează URL-ul și redirecționarea; [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md) începe cu argumente explicite; [5.6](../05-AdvancedTopics/mcp-sampling/README.md) este „Apelează direct un model” | Niciuna |
| Negociere generică a extensiilor | SUPERFICIAL | OK | Aceeași cerere, cu și fără extensia în [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py) și [`test_events.py`](../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/test_events.py); soluția de rezervă pentru lipsa suportului EMA | Niciuna |
| Politica de lansare a extensiilor | ÎNVECHIT | OK | Experimental, Beta și Stable, precum și suportul pentru pachet vs. wire vs. host, în [ghidul din 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | Niciuna |
| Sarcini asincrone | SUPERFICIAL | OK | [laboratorul Tasks](../05-AdvancedTopics/mcp-tasks/README.md): activare opțională, imediat vs. sarcină, repornire, interogare periodică cu variație aleatorie, `tasks/update`, rezultat terminal, intenție de anulare, apelant greșit; Python (21 de teste) și C# [`SelfTest.cs`](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/SelfTest.cs) | specificația Tasks fixată la `ext-tasks@cc9aaac`; fără laborator Tasks pentru TypeScript sau Rust |
| Aplicații MCP | OK | OK | Comparație cu host fără interfață în [3.15](../03-GettingStarted/15-mcp-apps/README.md) | Niciuna |
| Autentificare gestionată pentru companii și extensia M2M | LIPSĂ | OK | [opțiune suplimentară pentru companii](../05-AdvancedTopics/mcp-enterprise-auth/README.md): șapte transcrieri HTTP, Python (33 de teste) și TypeScript (13); trei audiențe distincte, respingerea audienței greșite și o soluție de rezervă pentru lipsa suportului | Doar emitenți locali: Entra și Okta reale, afirmații SAML și parametrul fixture-ului `server/discover` NU SUNT VERIFICATE |
| Competențe, fișe de server, evenimente | LIPSĂ | OK | [Pagină de comparație](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) cu etapă și dată; o opțiune suplimentară limitată în [`mcp-beta-extensions`](../05-AdvancedTopics/mcp-beta-extensions/README.md) (17 teste); verificări ale fișelor și competențelor în [`test_discover_vs_trust.py`](../../../06-CommunityContributions/discover-vs-trust/solution/python/test_discover_vs_trust.py) | Competențele sunt testate doar pe partea hostului |
| OAuth, metadatele resurselor, CIMD/DCR | OK | OK | Ordinea înregistrării este precizată în [Securitate](../02-Security/README.md); testul de rezervă DCR este păstrat | Niciuna |
| Verificări de confuzie RFC 9207 | OK | OK | Lecția face trimitere la `flow.test.ts` caz și numește cei trei emitenți | Niciuna |
| Domenii de aplicare și autentificare suplimentară | SUPERFICIAL | OK | Reuniunea domeniilor de aplicare, reîncercări limitate, refuzul păstrează accesul existent: teste gateway pentru autentificare suplimentară | Fără flux de browser PKCE (NEVERIFICAT) |
| Tokenuri de reîmprospătare și descoperirea emitentului bazată pe cale | SUPERFICIAL | OK | Ordinea descoperirii emitentului cu cale și un token de reîmprospătare refuzat în testele pentru companii; niciunul nu extinde accesul | Niciuna |
| Transmiterea directă a tokenului, delegat-confuz, SSRF, furtul handle-ului | OK | OK | „Deturnarea handle-ului de stare” pentru endpointuri moderne în [Securitate](../02-Security/README.md) | Niciuna |
| Otrăvirea instrumentelor, ieșire de instrument injectată, lanțul de aprovizionare | SUPERFICIAL | OK | Poartă offline în [descoperire-vs-încredere](../06-CommunityContributions/discover-vs-trust/README.md): descrierea modificată necesită o nouă aprobare, ieșirea rămâne date; verificări de proiectare a instrumentelor | Niciuna |
| Registru/descoperire/publicare | SUPERFICIAL | OK | Local `server.json` validat în raport cu o schemă fixată; identitatea pachetului și spațiul de nume reconciliate; fără trimitere publică | Niciuna |
| Inspector, contracte și regresie | SUPERFICIAL | OK | [`conformance.yml`](../../../.github/workflows/conformance.yml) include acum 32 de scenarii obligatorii pentru clientul SDK și 37 de scenarii obligatorii pentru serverul fixture, înregistrări wire păstrate și controale negative cu eșec exact pentru ambele roluri; [rezultate ulterioare](#conformance-follow-up-december-5) | Serverul canonic păstrează 29 de verificări etichetate `not implemented in lesson scope`; rezultatul curat al fixture-ului nu îl certifică. Un mock upstream al clientului este explicit vechi; șapte scenarii informative nu sunt acceptate de acest driver. Inspector 2.17.0 rămâne NEVERIFICAT |
| Scalare pe mai multe instanțe, serverless și costuri/latență | SUPERFICIAL | OK | [Laborator cu două replici](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md): procese separate, stocare partajată, replică reciclată, latență și urme corelate (7 teste) | Implementarea ACA este o opțiune suplimentară opțională, nu este executată (NEVERIFICAT; cu plată) |
| Proiectarea instrumentelor și rezultate structurate | SUPERFICIAL | OK | [Proiectarea instrumentelor](../08-BestPractices/tool-design/README.md) (37 de teste): ieșiri de tip tablou și scalar, eroare de schemă, compoziție limitată, doar local `$ref` | Selecția instrumentului de către model folosește un stub determinist, nu un model live |
| Cursor de paginare gol | OK | OK | Cursorii goi și cei omiși sunt testați separat în [`test_pagination.py`](../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) | Niciuna |
| Migrare între limbaje | INCONSISTENT | OK | Un [transcript wire partajat](../../../03-GettingStarted/17-stateless-core/wire-transcript.json); [fișe](../../../03-GettingStarted/20-migrate-legacy-peer/cards) pentru fiecare limbaj; [matrice de capabilități](../03-GettingStarted/20-migrate-legacy-peer/capability-matrix.md) cu [capturi Learn datate](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md) și o sondă modernă așteptată ca nesuportată | Go și Ruby sunt doar note de referință; reviziile găzduite Foundry rămân NEVERIFICATE |
| Îndrumări pentru colaboratori și actualitatea dovezilor | ÎNVECHIT | OK | [AGENTS.md](../AGENTS.md) folosește 00–12, rândul C# 2.4.1 și o regulă explicită de înlocuire | Niciuna |

## Acoperirea listei de verificare normative

| Element din listă | Lecție | Test | Rezultat |
| --- | --- | --- | --- |
| M1 Fără sesiuni; handle-urile nu sunt autorizație | [3.17](../03-GettingStarted/17-stateless-core/README.md), [Securitate](../02-Security/README.md) | [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) (apelantului B i se refuză handle-ul apelantului A); [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) | Testat |
| M2 Fără inițializare; per solicitare `_meta`; `-32022` | [3.17](../03-GettingStarted/17-stateless-core/README.md), [primul server](../03-GettingStarted/01-first-server/README.md) | [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py); [`test_transcript.py`](../../../03-GettingStarted/17-stateless-core/test_transcript.py) | Testat |
| M3 `server/discover`; reguli pentru sondarea stdio | [3.20](../03-GettingStarted/20-migrate-legacy-peer/README.md), [3.13](../03-GettingStarted/13-mcp-inspector/README.md) | [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) și porturi | Testat |
| M4 `subscriptions/listen` | [3.19](../03-GettingStarted/19-subscriptions/README.md) | [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) | Testat (Python) |
| M5 Fără `ping`/`logging/setLevel`; per solicitare `logLevel` | [ghidul din 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py); [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py) | Testat |
| M6 Activare opțională Tasks; obține/actualizare/anulare | [laboratorul Tasks](../05-AdvancedTopics/mcp-tasks/README.md) | [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py); [`SelfTest.cs`](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/SelfTest.cs) | Testat |
| M7 MRTR `input_required`, ID nou, stare opacă delimitată | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_protocol.py`](../../../03-GettingStarted/18-multi-round-trip/test_protocol.py); [`test_mrtr.py`](../../../03-GettingStarted/tests/python/test_mrtr.py) | Testat |
| M8 `resultType`; necunoscut este respins; absent doar pentru omologii mai vechi | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_result_type.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_result_type.py) | Testat |
| M9 Fără reluare SSE; ID nou; siguranța reluării la nivel de aplicație | [Laborator gateway](../05-AdvancedTopics/mcp-gateway-policy/README.md), [procese secundare](../08-BestPractices/reliability-sidecars/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) | Testat |
| m1 Negociere a extensiilor | [laboratorul Tasks](../05-AdvancedTopics/mcp-tasks/README.md), [opțiune Beta](../05-AdvancedTopics/mcp-beta-extensions/README.md) | [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py); [`test_events.py`](../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/test_events.py) | Testat |
| m2 Chei de urmărire W3C în `_meta` | [Laborator gateway](../05-AdvancedTopics/mcp-gateway-policy/README.md), [două replici](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`test_two_replicas.py`](../../../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python/test_two_replicas.py) | Testat |
| m3 Deterministă `tools/list` ordine | [3.17](../03-GettingStarted/17-stateless-core/README.md) | [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) | Testat |
| m4 `Mcp-Method`, `Mcp-Name`, `Mcp-Param-*`; `400`/`-32020`; nu sunt acreditări | [Laborator gateway](../05-AdvancedTopics/mcp-gateway-policy/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`gateway.test.ts`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/typescript/test/gateway.test.ts) | Testat |
| m5 `ttlMs`/`cacheScope`; cache-uri private; TTL nu este interogare periodică | [Laborator de memorare în cache](../04-PracticalImplementation/caching/README.md) | [`test_caching.py`](../../../04-PracticalImplementation/samples/python/tests/test_caching.py); [`cache.test.ts`](../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) | Testat |
| m6 Resursă lipsă `-32602`; acceptă versiunea veche `-32002` | [ghidul din 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py); [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) | `-32602` testat; acceptarea `-32002` este predată (fără fixture pentru serverul de resurse vechi) |
| m7 RFC 9207 `iss` | [Securitate](../02-Security/README.md) | `02-Security/samples/cimd-dcr-auth/test/flow.test.ts`; teste pentru companii | Testat |
| m8 DCR `application_type` | [Securitate](../02-Security/README.md), [transcript pentru companii 07](../05-AdvancedTopics/mcp-enterprise-auth/transcripts/07-client-registration.md) | `cimd-dcr-auth` test DCR; [`test_enterprise_auth.py`](../../../05-AdvancedTopics/mcp-enterprise-auth/solution/python/test_enterprise_auth.py) | Testat |
| m9 Acreditări asociate emitentului | [Securitate](../02-Security/README.md) | `flow.test.ts`; teste Python și TypeScript pentru companii | Testat |
| m10 JSON Schema 2020-12; orice valoare JSON; fără rețea `$ref`; compoziție limitată | [Proiectarea instrumentelor](../08-BestPractices/tool-design/README.md) | [`test_tool_design.py`](../../../08-BestPractices/tool-design/solution/python/test_tool_design.py); teste pentru schema de ieșire 3.20 | Testat |
| m11 Nu `elicitation/complete`; modul URL pentru date sensibile | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_url_mode.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_url_mode.py) | Testat |
| m12 Alocarea erorilor | [ghidul din 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | `-32020` gateway, `-32021` Tasks, `-32022` 3.17 | Testat; se predă „nu emiteți niciodată `-32002` sau `-32042`” |
| D1 Roots, eșantionare, jurnalizarea protocolului | [3.14](../03-GettingStarted/14-sampling/README.md), [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md), [5.6](../05-AdvancedTopics/mcp-sampling/README.md) | Înlocuiri testate: refuz explicit al handle-ului în `test_advanced.py`; per solicitare `logLevel` în [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py) | Înlocuiri testate; data de eligibilitate 2027-07-28 este predată, nu este o promisiune de eliminare |
| D2 HTTP+SSE vechi | [ghidul din 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | Legacy bare `404` în `05-AdvancedTopics/tests/conftest.py` | Testat |
| D3 Eșantionare `includeContext` | [5.6](../05-AdvancedTopics/mcp-sampling/README.md) | Niciuna | Se predă: niciun exemplu actual nu trimite Sampling |
| D4 Compatibilitate DCR בלבד | [Securitate](../02-Security/README.md) | Testul de rezervă DCR este păstrat | Testat |
| Limite numerice PR 2710 | [ghidul din 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | Niciuna | Se predă: o remediere a generatorului de scheme, fără suprafață de execuție |
| Ciclul de viață SEP-2596, procesul SEP-1850 | [ghidul din 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | Niciuna | Predat ca proces, nu ca RPC-uri |
| Tokenuri de reîmprospătare SEP-2207 | [Opțional pentru companii](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | Test de token de reîmprospătare refuzat | Testat |
| Acumularea domeniilor de aplicare SEP-2350 | [Laborator gateway](../05-AdvancedTopics/mcp-gateway-policy/README.md) | Teste de autentificare suplimentară | Testat |
| Ordinea metadatelor AS SEP-2351 | [Opțional pentru companii](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | Test al emitentului cu cale | Testat |
| PR 2463: lista = setul autorizat, poate fi goală | [ghidul din 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md), [laborator de caching](../04-PracticalImplementation/caching/README.md) | Comutarea apelantului în `test_caching.py` | Predat; se testează listele per apelant, nu și o listă de autorizare goală |
| Paginare: cursor gol, un domeniu de aplicare, variație aleatorie/retragere exponențială | [Paginare](../04-PracticalImplementation/pagination/README.md) | [`test_pagination.py`](../../../04-PracticalImplementation/samples/python/tests/test_pagination.py); `test_poll_delay_adds_bounded_jitter_and_backs_off_without_a_suggestion` | Testat |
| Anulare și încadrare HTTP | [Funcționalități de protocol](../05-AdvancedTopics/mcp-protocol-features/README.md) | `test_http_request_contract_and_boundary` (`404` + `-32601`, `202` gol) | Testat |
| semnale de menținere a conexiunii SSE, `X-Accel-Buffering: no` | [Funcționalități de protocol](../05-AdvancedTopics/mcp-protocol-features/README.md) | `test_progress_commits_an_unbuffered_sse_response_and_plain_results_stay_json` | Testat |
| durata de viață a stdio, oprire, unicitatea ID-urilor de solicitare | [3.18](../03-GettingStarted/18-multi-round-trip/README.md), [în timp real](../05-AdvancedTopics/mcp-realtimestreaming/README.md) | teste la închiderea stdin; testul ID-ului de solicitare în [`test_traces.py`](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | Testat |
| Fără secrete în formulare; Roots nu impun; completările sunt limitate la 100 | [3.18](../03-GettingStarted/18-multi-round-trip/README.md), [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md) | Teste pentru secrete în cadre în `test_url_mode.py` | Formularele sunt testate; limita de 100 este predată (niciun exemplu de curs nu implementează completări) |
| SEP-2484 este o condiție de admitere SEP | [README de conformitate](../.github/conformance/README.md) | Niciuna | Predat |
| Extensie: Apps (Stabil) | [3.15](../03-GettingStarted/15-mcp-apps/README.md) | Proiect host Apps existent | Predat prin comparația cu un host fără interfață utilizator |
| Extensie: EMA, Client Credentials (Stabil) | [Opțional pentru companii](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | [`test_enterprise_auth.py`](../../../05-AdvancedTopics/mcp-enterprise-auth/solution/python/test_enterprise_auth.py) | Testat (emitenți locali) |
| Extensie: Tasks (Beta) | [Laborator Tasks](../05-AdvancedTopics/mcp-tasks/README.md) | `Mcp-Name` este ID-ul sarcinii; anularea nu înseamnă finalizare | Testat |
| Extensie: Skills, Server Cards, Events (Beta) | [Pagină comparativă](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) | `test_discover_vs_trust.py`; `test_events.py` | Testat (opțional) |
| Extensie: Experimental | [Pagină comparativă](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) | Niciuna | Se predă: fixați reviziile, doar opționale |

## Rezumatul modificărilor

| Secțiune scurtă | Element | Ce s-a schimbat | Fișiere | Teste | Rezultat |
| --- | --- | --- | --- | --- | --- |
| §1, §6.1 | Lacună 1: caching privat | Client cache cu două principii; o `listChanged` invalidare; MRTR nu este niciodată stocat în cache | [`caching/`](../04-PracticalImplementation/caching/README.md) | `test_caching.py` (13), `cache.test.ts` (8) | Reușit |
| §1, §6.2 | Lacună 2: ascultare și recuperare | Lecția 3.19 cu două fluxuri capturate, reascultare și o cheie de operație | [`19-subscriptions/`](../03-GettingStarted/19-subscriptions/README.md) | `test_subscriptions.py` (14) | Reușit |
| §1, §6.3 | Lacună 3: Tasks durabile | Laborator Tasks în Python și C# (pachetul Tasks 2.4.1) | [`mcp-tasks/`](../05-AdvancedTopics/mcp-tasks/README.md) | `test_tasks.py` (21), `SelfTest.cs` | Reușit |
| §1, §6.5 | Lacună 4: gateway | `x-mcp-header` oglindire, politică autentificată, autentificare suplimentară și trasare W3C | [`mcp-gateway-policy/`](../05-AdvancedTopics/mcp-gateway-policy/README.md) | Python 44, TypeScript 27 | Reușit |
| §1, §6.7 | Lacună 5: condiție de migrare | Lecția 3.20 cu versiuni peer înghețate în cinci limbaje | [`20-migrate-legacy-peer/`](../03-GettingStarted/20-migrate-legacy-peer/README.md) | Python 25; TypeScript 30; C# 7; Rust 13; Java 19 | Reușit |
| §2 | Fișe de migrare SDK | Fișe TypeScript, Python, C#, Rust și Java; Go/notă de referință Ruby; note despre niveluri și instrumente | [`cards/`](../../../03-GettingStarted/20-migrate-legacy-peer/cards) | suitele lecției 3.20 | Reușit |
| §2, §4 | C# 2.4.1 | Versiunile fixate au fost mutate de la 2.4.0 după rularea testelor de regresie; s-a adăugat pachetul Tasks | `.csproj` fișierele din modulele 03–05 | suite NuGet | Reușit |
| §3 | Rânduri ale matricei lacunelor | Toate cele 36 de rânduri sunt acum OK, cu note privind aspectele reziduale | Consultați [matricea lacunelor](#updated-gap-matrix) | Conform listei | Reușit |
| §4 | Verificare de disponibilitate 3.18 | Verificarea așteaptă un răspuns real; nicio aserțiune nu a fost slăbită | [`readiness.py`](../../../03-GettingStarted/18-multi-round-trip/readiness.py) | rulare §10 | Reușit |
| §4 | Paritate Java și Rust | Java 3.17, doar cu funcționalitățile de bază/fixture-uri 3.18 și portul Java 3.20 pentru peer-uri vechi; Rust 3.17 cu selecția Discover | `17-stateless-core/solution/{java,rust}`, `18-multi-round-trip/solution/java`, `20-migrate-legacy-peer/solution/java` | suite Maven și Cargo | Reușit |
| §4 | Atenționări privind găzduirea | Paginile Foundry precizează că revizia unui endpoint găzduit nu este atestată | [`16-foundry-toolbox`](../03-GettingStarted/16-foundry-toolbox/README.md), [`mcp-foundry-toolbox`](../05-AdvancedTopics/mcp-foundry-toolbox/README.md) | Niciuna (text) | Finalizat |
| §5 | 3.14, 5.4, 5.6, 3.2, 3.13 | Etichetele vechi de navigare au fost eliminate, URL-urile păstrate; formulările despre ciclul de viață au fost rescrise | Fișierele README ale lecțiilor | Niciuna (text) | Finalizat |
| §5 | În timp real și sidecar-uri | „Întreabă din nou mai târziu”, „anunță-mă când se schimbă”, „spune-mi cum decurge”, prezentate unul lângă altul, câte o urmă de eșec pentru fiecare | [`traces/`](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | `test_traces.py` (20) | Reușit |
| §6.4 | Consimțământ pentru modul URL | Mod formular versus URL, destinație exactă, consimțământ, fără preîncărcare, reîncercare pentru rezultat | `18-multi-round-trip/solution/{python,java}` | `test_url_mode.py` (22), `UrlClientTest` | Reușit |
| §6.6 | Discover nu înseamnă încredere | Registry, Server Cards, `server/discover` și `tools/list` comparate; local `server.json` | [`discover-vs-trust/`](../06-CommunityContributions/discover-vs-trust/README.md) | `test_discover_vs_trust.py` (37) | Reușit |
| §6.8 | Opțional pentru companii | Delegarea utilizatorului, M2M, EMA ID-JAG, trei audiențe, soluție de rezervă | [`mcp-enterprise-auth/`](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | Python 33, TypeScript 13 | Reușit |
| §6.9 | Două replici | Procese separate, stocare partajată, replică reutilizată, latență și urme | [`two-replicas/`](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | `test_two_replicas.py` (7) | Reușit; ACA NEVERIFICAT |
| §3 | Proiectarea instrumentelor | Rezultate structurate și siguranța schemelor | [`tool-design/`](../08-BestPractices/tool-design/README.md) | `test_tool_design.py` (37) | Reușit |
| §3 | Extensii beta | Comparație cu etichete de etapă și o opțiune Events | [`mcp-beta-extensions/`](../05-AdvancedTopics/mcp-beta-extensions/README.md) | `test_events.py` (17) | Reușit |
| §3, §7 | Condiție de conformitate | Suite client și server cu versiuni fixate; controale negative; streaming/identitate/remedierea originii în serverul canonic | [`conformance.yml`](../../../.github/workflows/conformance.yml), [`client.py`](../../../.github/conformance/client.py), [gateway](../../../03-GettingStarted/17-stateless-core/solution/python/server.py) | 32 de scenarii client, 37 de scenarii pentru serverul fixture, ambele controale negative și teste de regresie gateway | Fixture-ul trece fără probleme; exemplul lecției păstrează 29 de verificări de bază cu domeniu explicit |
| §7 Ulterior | Observații la distanță cu dată | A fost capturată o sondă de descoperire din iulie refuzată și o conexiune veche, aleasă independent, care a negociat 2025-06-18; fără acreditări sau apeluri de instrumente | [`remote-observations/`](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md), [`observe_learn.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/observe_learn.py) | Cinci `RemoteObservationTests` în suita de migrare cu 25 de teste; doar peer-uri locale și cadre păstrate | Reușit; nu se afirmă că există suport la distanță pentru iulie |
| §8 | Acoperire | Fiecare element al listei de verificare este asociat | Consultați [acoperirea](#coverage-of-the-normative-checklist) | Conform listei | Finalizat |
| §0.7 | Îndrumări pentru colaboratori | Domeniul 00–12, tabel SDK cu date, regulă de înlocuire | [AGENTS.md](../AGENTS.md), [jurnalul modificărilor](../changelog.md) | Niciuna (text) | Finalizat |
| §10 | Remediere a colecției | Bare `pytest` în modulul 05 rulează doar suita modulului | [`pytest.ini`](../../../05-AdvancedTopics/pytest.ini) | 33 reușite | Reușit |

## Definiții de finalizare ale foii de parcurs

| Etapă | Definiție de finalizare | Stare |
| --- | --- | --- |
| Acum | Nicio afirmație despre o negociere universală sau despre primul apel în parcursul cursantului | Îndeplinit: lecțiile Inspector și client au fost rescrise; transcriptul partajat trimite `tools/list` primul |
| Acum | Testul cache-ului eșuează dacă cheile sunt partajate între principii | Îndeplinit: `test_caching.py` teste de partiționare și comutare a apelantului |
| Acum | CI indică versiunea upstream exactă, revizia și scenariul; un fixture negativ face ca lucrarea să eșueze | Îndeplinit: `conformance.yml` fixează versiunea, revizia și setul de cerințe; `broken_server.py` eșuează `sep-2575`. [Dovezi GitHub Actions](#observed-github-actions) la revizia menționată |
| Acum | Patch-ul .NET evaluat | Îndeplinit: 2.4.1 verificat și versiunile fixate actualizate |
| Urmează | Au fost capturate două fluxuri separate | Îndeplinit: înregistratorul wire 3.19 |
| Urmează | O sarcină supraviețuiește repornirii clientului; Tasks nu sunt folosite fără activare explicită | Îndeplinit: `test_tasks.py` |
| Urmează | Antet/consistența corpului și identitatea au fost verificate | Îndeplinit: teste pentru gateway |
| Urmează | Niciun test nu necesită credențiale de producție | Îndeplinit: doar emitente locale, omologi loopback și date înghețate |
| Mai târziu | Matricea capabilităților, cu dovezi sau un motiv NEVERIFICAT pentru fiecare celulă | Îndeplinit: [matricea capabilităților](../03-GettingStarted/20-migrate-legacy-peer/capability-matrix.md) |
| Mai târziu | Observații la distanță datate | Îndeplinit pentru endpoint-ul public Learn: [cadre datate în UTC și reproducere](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md) separă sondarea din iulie, despre care se știe că nu este acceptată, de catalogul din 2025-06-18. Foundry și gazdele interactive rămân NEVERIFICATE |
| Mai târziu | Verificați din nou extensiile Beta și ținta din martie 2027 după publicare | Amânat până când există o revizie stabilă etichetată, conform cerinței din brief |

### Acceptarea implementării reconciliate

Verificarea rapidă a serverului din faza Acum nu acoperea întreaga recomandare din §3. Activitatea
ulterioară oferă clientul SDK care ține cont de scenarii, toate cele 32 de scenarii necesare pentru client,
un job CI separat pentru client și rezultate păstrate. Limitările de
[conformitate](../.github/conformance/README.md#read-the-results-with-care)
separă în continuare acoperirea completă cu fixture-uri de serverul coșului canonic și
scenariile informative nesuportate de eșecurile obligatorii.

Elementele de implementare deschise anterior au fost reconciliate cu commit-urile lor
și dovezile de execuție. Urmărirea traducerilor este exclusă la cererea utilizatorului,
deoarece traducerile sunt generate automat.

## Decizii deschise și valori implicite

Responsabilii de mentenanță ar trebui să confirme aceste valori implicite.

1. **Poartă de interoperabilitate obligatorie:** Python plus TypeScript. Ținta canonică de
   conformitate este serverul Python din lecția 3.17.
2. **Extensii garantate:** Apps (stabile) și Tasks (Beta). Orice altceva este
   opțional.
3. **Implementare cloud cu plată:** opțională, nu un rezultat evaluat.
4. **Fără promisiuni pentru fiecare celulă:** Limitele extensiilor Java, cele două
   atenționări privind serviciile găzduite și modulul Go lipsă sunt menționate în matricea capabilităților.
5. **Versiunea fixată pentru conformitate:** brief-ul a numit v0.1.16, care precedă setul de cerințe din iulie. Poarta fixează versiunea
   la `0.2.0-alpha.12` cu `c37eec8` Înlocuiți-o cu prima versiune stabilă care include
   `--requirements 2026-07-28`setul din iulie
   .

### Note pentru responsabilii de mentenanță

- TypeScript, C# și Rust `Auto` revin la `initialize` după un transport stdio
  `-32010`. Laboratoarele previn această retrogradare; această protecție este o practică, nu o regulă a
  specificației. Încă nu a fost raportată nicio problemă în amonte.
- Proxy-ul npm intern apare în fișierele lock, în unele `resolved` URL-uri.
- Exemplele Aspire și Foundry încă includ tranzitiv pachete MCP mai vechi.
- `openai==3.61.0` (o versiune fixată de Dependabot în amonte) nu era disponibilă în oglinda
  mașinii de compilare; instalarea CI a modulului 05 nu a putut fi reprodusă local.
- markdownlint (regulile implicite) nu indică încălcări noi ale regulilor față de
  commit-ul de bază, cu excepția lungimii liniei (MD013, deja prezentă în configurația de bază,) și a unui MD034 în
  `08-BestPractices/tool-design/README.md`. Acea adresă de e-mail neînsoțită de alte elemente este păstrată intenționat:
  `test_lesson_readme_lists_every_fixture_request` verifică dacă README-ul
  conține fiecare solicitare de fixture exact așa cum a fost furnizată.

## Elemente NEVERIFICATE

| Element | Motiv |
| --- | --- |
| Rulări locale pe Windows cu Python 3.13.17 | Doar 3.13.14 era disponibil local; fluxul de lucru Linux observat este configurat pentru 3.13.17 |
| Descărcări de pachete publice din npm și PyPI | Descărcările au folosit o oglindă internă |
| Scenarii informative din poarta clientului | Șapte extensii neimplementate/cazurile de după lansare sunt păstrate ca nesuportate, nu sunt evaluate pentru iulie. Scenariile obligatorii sunt testate |
| Inspector 2.17.0 | Necesită o sesiune interactivă de browser |
| Politica APIM | Nu a fost aplicată; ar necesita un gateway cu plată |
| Implementare ACA cu două replici | Opțională, contra cost |
| Entra sau Okta reale, SAML, flux PKCE în browser | Doar emitente locale, în mod intenționat |
| Exemple Rust locale pe Windows care necesită un compilator C | Nu există compilator pe mașina locală; joburile CI pentru exemple au trecut pe Linux la revizia menționată |
| Integrarea gazdei AI Toolkit din modulul 10 | Jobul CI offline al exemplului a trecut; asta nu testează gazda AI Toolkit reală |
| Revizii Foundry găzduite și interoperabilitatea cu gazde interactive | Observația la distanță, datată, acoperă doar endpoint-ul public Learn și clientul SDK Python; nu s-au folosit niciun endpoint de tenant, credențial real, Inspector sau VS Code |
| Java 3.20: Spring AI `protocol: MODERN`; `-32022`, `-32020`, `-32021` de la un omolog real | Suita folosește SDK-ul direct; niciun omolog înghețat nu trimite aceste erori, așa că un transport simulat le acoperă |
| Specificația Tasks dincolo de `ext-tasks@cc9aaac` | Extensia Beta se poate modifica |
| Tasks pentru TypeScript sau Rust; Rust 3.18; abonamente non-Python | În afara limbajelor obligatorii din brief |

## Activități ulterioare pentru traduceri

Exclus la cererea utilizatorului: traducerile sunt generate automat.
Nu au fost modificate fișiere traduse sau configurații de traducere.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->