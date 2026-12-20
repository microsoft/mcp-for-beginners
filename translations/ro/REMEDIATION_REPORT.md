<!-- markdownlint-configure-file { "MD013": { "tables": false } } -->

# Raport privind remedierea curriculumului MCP

## Verdict și domeniu

**Stare actualizată la 3 decembrie 2026, pe baza `main` la
`5fea3b7f8d0919dd089a52c916daa0c89d44602c`.** PR-urile de migrare descrise mai jos
(#1277 până la #1302) și PR-urile pentru parcursul începătorilor (#1318 până la #1332) sunt
integrate în `main`; nu existau alte PR-uri deschise la verificarea acestei stări. Exemplele primare vizează MCP
Exemplele `2026-07-28`, cu dovezi de execuție nativă offline pentru
domeniile de mai jos. Acesta **nu reprezintă o autorizare de securitate sau o certificare a fiecărui
SDK, implementări, integrări externe sau fragment de documentație**.

Auditul inițial a început la `216c2875c2d0a25e51d9d7e7b8b3ad262d34559b`. Revizia
combinată pentru validarea sursei este
`a76d99d1aab0efa8b4cfeb7089c8808d2970fd81`. Dovezile pentru fiecare modul de mai jos au fost
înregistrate pentru acele revizii anterioare integrării și sunt **istorice**; ; dovezile actuale
găzduite sunt în [CI, acoperirea actualizărilor și
reproducerea](#ci-update-coverage-and-reproduction). Acest raport înlocuiește
afirmațiile despre starea migrării din [auditul istoric](AUDIT_REPORT.md)datat
; nu rescrie rezultatele originale ale acelui audit.

Modulele **00 până la 12** sunt acoperite. Fișierele generate `translations/` și
`translated_images/` nu au fost nici editate, nici numărate ca programe primare.
Exporturile brute de securitate autentificate, registrul complet de alerte, dovezile de securitate ale sursei și jurnalele detaliate de comenzi rămân în artefactele restricționate ale sesiunii, nu în
acest
depozit public.

## Baza oficială

Sursele specificațiilor oficiale/de lansare
au fost verificate în 2-3 decembrie 2026. Istoricul complet al lansărilor specificației nu conținea nicio revizie stabilă mai nouă sau
niciun RC mai nou. Versiunea mai veche `2026-07-28-RC` nu este revizia finală.

| Componentă                            | Ținta observată                                          | Dovezi oficiale                                                                          |
| ------------------------------------ | -------------------------------------------------------- | ------------------------------------------------------------------------------------------ |
| Specificația MCP                                  | `2026-07-28`, finală                                      | [Specificație][spec], [lansare][spec-release], [jurnalul modificărilor][spec-changelog]                |
| SDK Python                           | `mcp==2.3.0`                                             | [Lansare][python-release]                                                                  |
| SDK TypeScript                       | clientul modular/serverul/de bază `2.4.0`; adaptor Node `2.1.2` | [Lansare][typescript-release]                                                              |
| Pachetul TypeScript monolitic vechi | `@modelcontextprotocol/sdk` lansare `1.32.2`             | [Lansare][legacy-typescript-release]; nu este un SDK monolitic `2.4.0`                         |
| SDK C# SDK                               | `ModelContextProtocol` `2.4.0`                           | [Lansare][csharp-release]                                                                  |
| SDK Java / Spring AI                 | `2.2.0` / `2.1.0`                                        | [Java][java-release], [Spring AI][spring-release]                                          |
| SDK Rust                             | `rmcp` `3.12.1`                                          | [Lansare][rust-release]                                                                    |
| Go                                   | Nu se aplică                                           | Niciun cod sursă Go sau `go.mod` în domeniu                                                  |
| MCP Inspector                        | Lansare oficială a sursei `2.17.0`                         | [Lansare][inspector-release]; execuție din sursă, nu o instalare reușită a artefactului npm |
| Securitate / autorizare             | Revizie `2026-07-28`                                    | [Recomandări de securitate][security-spec], [autorizare][authorization-spec]                    |

Lanțurile de instrumente testate au fost Node `26.14.0`, CPython `3.13.17`, .NET SDK `10.0.404` /
runtime `10.0.15`, Temurin `25.0.5.1+2`, Maven `3.9.16`și Rust `1.100.1`.
Acestea sunt **versiuni testate**, nu dovezi că fiecare versiune minimă de runtime declarată
funcționează. Instrumentele și mediile au fost izolate; nu au fost modificate runtime-uri globale, acreditări, setări de securitate sau validarea certificatelor.
Toate verificările au fost efectuate fără modificări ale sistemului.

## Instantaneu istoric al alertelor de securitate și aplicabilitate locală

> **Instantaneu istoric, nu starea actuală a alertelor.** Tot ce apare în această secțiune
> a fost colectat la 3 decembrie 2026, aproximativ între 02:00 și 02:32 UTC, înainte ca PR-urile de migrare să fie integrate. Starea actuală a alertelor nu a fost consultată din nou pentru acest
> raport și nu este afirmată aici. Modificările integrate nu demonstrează că vreo alertă GitHub este închisă. Un administrator autorizat ar trebui să inspecteze fila Security și să reexecute interogările paginate
> pentru această verificare.
> Acest raport nu afirmă că alertele au fost închise.
> Rulați din nou interogările paginate (consultați [lucrările rămase pentru
> operatori](#documentation-and-remaining-operator-work)).

Colectarea finală paginată prin API, la **3 decembrie 2026, aproximativ la 02:00
UTC**, a returnat inițial aceleași **185 de ID-uri de înregistrare** ca și colectarea originală
. Au fost colectate toate paginile. Important, endpointul interogat cu
`state=open` a inclus **o înregistrare deja marcată ca remediată pe 23 octombrie**. . O
interogare repetată, independentă, a confirmat această discrepanță. Numărarea stărilor efective ale înregistrărilor a indicat
184 de alerte deschise **și nu 185. Exportul istoric este păstrat**, fără a șterge în mod tacit înregistrarea remediată. O interogare finală la
02:32 UTC **a returnat**
182 de înregistrări deschise, plus înregistrarea deja remediată **Citirile individuale directe prin API**. au confirmat că celelalte două înregistrări critice, învechite față de baza inițială, au fost remediate la 02:28 UTC. Nicio închidere nu este atribuită PR-urilor de migrare, care încă nu fuseseră
integrate la acel moment.
Niciuna dintre remedieri nu este atribuită PR-urilor de migrare.
Acestea nu erau încă integrate atunci.

| Severitate  | Deschise anterior | Deschise la final | Nou în afara intervalului inițial, local | Remediate, învechite față de baza inițială, în timpul auditului | Încă în intervalul inițial, local |
| --------- | -----------: | ---------: | -----------------------------------: | --------------------------------: | ------------------------------: |
| Critice  |           21 |         19 |                                   19 |                                 2 |                               0 |
| Ridicate      |           45 |         45 |                                   45 |                                 0 |                               0 |
| Medii    |           96 |         96 |                                   96 |                                 0 |                               0 |
| Scăzute       |           22 |         22 |                                   22 |                                 0 |                               0 |
| **Total** |      **184** |    **182** |                              **182** |                             **2** |                           **0** |

Acestea sunt **numărători ale instanțelor de alertă**, nu avize unice sau căi de exploatare dovedite
Reconcilierea a comparat intervalul furnizat pentru fiecare aviz cu fișierele lock de integrare originale și comise:
pachetele aveau versiuni în afara intervalelor inițiale.

- **75** instanțe aveau pachete absente din arborii de dependențe regenerați.
- **98** instanțe țineau de manifeste de dependențe învechite, incluse în pachete și eliminate.
- **9** 2 înregistrări deschise inițial
- **erau deja remediate în baza inițială și au fost** marcate ca remediate de GitHub în timpul instantaneului.
  O înregistrare remediată suplimentară
- **era, de asemenea, deja remediată în baza inițială.** Absența nu constituie un rezultat de testare: dovezile pentru programele înlocuitoare sunt înregistrate separat. O comparație locală a intervalelor nu reprezintă o nouă scanare a tuturor avizelor, o respingere a unei alerte sau o închidere în GitHub. Numărătorile din bannerele push corespundeau stărilor efectiv deschise respective, nu numărului nefiltrat de rânduri returnate.

Dovezile pentru programele înlocuitoare sunt consemnate separat.
O comparație locală a intervalelor nu reprezintă o nouă scanare a tuturor avizelor.
Numărătorile din bannerele push corespundeau stărilor deschise efective respective, nu numărului nefiltrat de rânduri returnate.
Acestea nu sunt numărători de rânduri returnate nefiltrate.

| Sursă sau setare                  | Rezultat observat (instantaneu)                   | Acțiune rămasă                                                                          |
| ---------------------------------- | -------------------------------------------- | ----------------------------------------------------------------------------------------- |
| Alerte Dependabot deschise / respinse        | `182` / `0`; a fost returnată o înregistrare remediată suplimentară | Rulați din nou interogarea paginată și inspectați stările acum, după integrarea PR-urilor                  |
| Alerte de scanare a codului deschise          | `0`                                          | Nu deduceți configurația completă a scanerului dintr-o listă goală                            |
| Avize ale depozitului              | `0`                                          | Nu reprezintă dovada absenței defectelor nedezvăluite                                               |
| Alerte de scanare a secretelor             | **NEVERIFICAT**, HTTP `404`                   | Administratorul trebuie să distingă între accesul indisponibil și scanarea dezactivată                  |
| PR-uri deschise create de Dependabot       | `0`                                          | PR-urile de remediere au fost pregătite manual, nu de bot                                   |
| Configurarea implicită a CodeQL | **NEVERIFICAT**, HTTP `403`                   | Administratorul trebuie să inspecteze setările efective                                             |
| Actualizări de securitate / setări pentru alerte | **NEVERIFICAT**, HTTP `404`                   | Nu au fost modificate setări                                                                  |
| Raportare privată                  | API-ul a returnat `enabled: false`                | Urmați [SECURITY.md](SECURITY.md) și MSRC; nu activați o alternativă fără aprobare |

Registrul privat de **185 de rânduri pentru alerte** păstrează toate cele 182 de înregistrări care erau deschise la
momentul instantaneului, precum și cele trei înregistrări remediate, învechite față de baza inițială. Include ID-ul sursei,/GHSA,
CVE, CVSS, pachetul,/ecosistemul, manifestul și liniile bazei inițiale, exemplul, intervalul afectat, prima versiune cu remediere, relația de dependență, starea PR-ului botului, vechimea în UTC, versiunile/din baza inițială și actuale, starea GitHub, grupul de remedieri și dispoziția. Datele API lipsă sunt marcate explicit ca
NEVERIFICAT
Cele trei intrări remediate, învechite față de baza inițială, nu sunt/atribuite acestor modificări și nu au fost respinse. Nicio închidere în timp real nu este atribuită acestei lucrări.
Datele API lipsă sunt marcate explicit ca **NEVERIFICAT**. Cele trei intrări remediate, învechite față de baza inițială, nu sunt atribuite acestor modificări
și nu au fost respinse. Nicio închidere în timp real nu este atribuită acestei lucrări.
Nicio închidere în timp real nu este atribuită acestei lucrări.

### Grupuri de remediere a dependențelor

Toate cele opt PR-uri de mai jos au fost integrate în `main` la 3 decembrie 2026.

| Domeniu                     | Instanțe inițiale remediate suplimentar | PR de securitate     | Migrare actuală |
| ------------------------- | ---------------------------------: | --------------- | ----------------- |
| Modulul 02                 |                                 14 | [#1278][pr1278] | [#1284][pr1284]   |
| Modulul 03, inclusiv Rust |                                156 | [#1279][pr1279] | [#1289][pr1289]   |
| Modulul 04                 |                                  3 | [#1282][pr1282] | [#1301][pr1301]   |
| Modulul 10                 |                                  9 | [#1277][pr1277] | [#1290][pr1290]   |

Migrarea completă a modulului 04 (#1301) înlocuiește actualizarea minimală a dependenței
vechi (#1282); ambele au fost integrate. Numărătorile instanțelor reprezintă reconcilierea intervalelor inițiale
consemnată în instantaneul de mai sus, nu o numărătoare actuală a alertelor.

## Tracker pentru migrare și execuție nativă

Toate PR-urile din acest tabel au fost integrate în `main` (la 3 decembrie 2026). Dovezile locale
au fost înregistrate pentru sursa fiecărui PR înainte de integrare, nu pentru `main`; execuția găzduită ulterioară
din `main` este descrisă la secțiunea [CI, acoperirea actualizărilor și
reproducerea](#ci-update-coverage-and-reproduction). **REUȘIT** înseamnă că verificarea indicată
a trecut local pe sursa pentru care a fost înregistrată. Simulările furnizorului testează integrarea SDK fără a dovedi accesul real la furnizor. Suitele comune și verificările Inspector native suprapuse
nu trebuie însumate ca aplicații independente.
verificările Inspector native/nu trebuie însumate ca verificări independente ale aplicațiilor.
Verificările Inspector native suprapuse nu trebuie însumate.

| Modul | Acțiune și dovezi                                                                                                                                                                                                                   | PR integrat       | Limitare explicită                                                                                                             |
| ------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------- | ----------------------------------------------------------------------------------------------------------------------------- |
| 00     | Gazda corectată/client/roluri de model, descoperire, MRTR, federație și afirmații despre controlul datelor; patru referințe locale și verificarea lint Markdown limitată au trecut                                                                                           | [#1293][pr1293] | Cele trei diagrame au fost revizuite la nivel de sursă, nu randate                                                                                  |
| 01     | Au fost înlocuite API-urile fabricate/și învechite pentru patru limbaje; C#/compilare Java, Python/încărcare JS/verificarea sintaxei a trecut; 36 de schimburi delimitate pe firul real; verificări finale ale schemei JSON                                                                                | [#1302][pr1302] | Exemplele inline au fost testate separat; conformitatea completă în amonte nu este certificată                                                    |
| 02     | Lecții actuale despre securitatea OAuth/și exemplu protejat folosind SDK-ul oficial; instalare npm curată/compilare, 21 de teste, listare separată și protejată în Inspector/două apeluri                                                                                      | [#1284][pr1284] | Browser/furnizor/CIMD/integrarea în cloud și reîmprospătarea finală a avizelor rămân neverificate                                          |
| 03     | Toate cele 14 rădăcini npm se restaurează; 13 compilări plus verificarea sintaxei JS, șase suite specifice și 14 verificări centrale de protocol; șapte compilări .NET/testare smoke comună; șase rădăcini Java/19 teste; șase grupuri native Rust; 46 de verificări Python                              | [#1289][pr1289] | A avut loc o expirare a timpului la pornirea unui proces copil Python; reluarea completă, fără modificări, a trecut; modelele live/identitate/editor/implementarea neverificată |
| 04     | JS/patru teste de protocol reale pentru TS; Python/cinci teste de paginare și ambii clienți documentați; testare smoke HTTP pentru .NET autonom și gestionat de Aspire; trei teste Java și verificare curată; opt operațiuni Inspector                                | [#1301][pr1301] | Datele de finalizare sunt explicit simulate; implementarea în cloud și reîmprospătarea finală a auditului npm nu sunt verificate                              |
| 05     | Au fost înlocuite canalele laterale vechi cu fluxuri explicite actuale, apeluri gestionate de furnizor și exemple executabile; 31 de verificări Python, patru teste Java, verificări offline pentru notebook și cinci operațiuni Inspector                                      | [#1285][pr1285] | Live Azure/Foundry/căutare/brokeri/calitatea și scanarea NVD nu sunt verificate                                                             |
| 06     | Au fost înlocuite API-urile inventate din biblioteca standard pentru/contribuții cu un server CSV real, cu domeniu limitat; șase teste, clientul documentat și listarea Inspector/și apelul de filtrare au trecut                                                                                   | [#1296][pr1296] | Acces URL sau/la fișiere; publicarea și alte platforme nu sunt verificate                                                                 |
| 07     | API-uri neacceptate înlocuite/statistici/afirmații privind conformitatea cu trei scenarii sintetice bazate pe surse; nouă teste, client și listă Inspector/apel de trecere fără pierderi zecimale                                                                  | [#1298][pr1298] | Fără validitate clinică sau EHR activ/financiară/afirmație a furnizorului; suportul pentru revizii ale serverelor externe nu a fost verificat                          |
| 08     | Pseudocodul incomplet a fost înlocuit cu căutarea actuală a documentelor și fluxul de lucru al clientului; șapte teste noi, șase teste păstrate pentru sidecar-ul SQLite și listă Inspector/apel de căutare trecut                                                               | [#1297][pr1297] | Sidecar-ul este un ajutor Python obișnuit, nu un endpoint MCP                                                                     |
| 09     | Eliminat Chainlit/Semantic Kernel `mcp<2` blocant; stdio local actual/HTTP implicit și CLI limitat pentru planul de studiu; 11 verificări unittest, compilarea și comenzile documentate trec                                                           | [#1286][pr1286] | Endpoint-ul public Learn a respins descoperirea modernă; interoperabilitatea opțională explicită cu versiunea veche este separată                        |
| 10     | Laboratoare SDK actualizate unificate și arbori Inspector grupați, învechiți, eliminați; 17 teste în medii pip cu hash-uri blocate și uv înghețat; ascultători reali, Chromium, Git temporar și lansare capturată din editor; CLI și dovadă din GUI-ul Inspector real | [#1290][pr1290] | inferință live, Toolkit autentificat/interfața Copilot, clonarea externă și GUI-ul editorului real neverificate                             |
| 11     | A fost adăugată o bază de date canonică/aplicație RAG pentru cele 13 lecții; 39 de teste trec, un caz omis pentru baza de date live; regresia descoperirii reale și verificările instrumentelor Inspector                                                                                 | [#1283][pr1283] | PostgreSQL live/RLS, identitate, încorporări, implementare și încărcare neverificate                                                     |
| 12     | Configurarea instrumentelor și compatibilitatea au fost corectate/limite de securitate; destinațiile locale și externe trec; verificările existente pentru calculator și raw modern trec                                                                                   | [#1288][pr1288] | Interfața actuală a aplicației/OAuth/pașii pentru cloud nu au fost executați                                                                                 |

Inventarul actual restrâns completează cele 77 de rădăcini candidate originale
cu suite partajate nou introduse și exemple de înlocuire. Înregistrează
dependențele declarate separat de mediile de execuție testate și comportamentul
observat pe fir. Lecțiile documentare, rădăcinile agregate, notebook-urile, ajutoarele, clienții și
pachetele de lansare eliminate nu sunt raportate ca servere care rulează independent.
Declarațiile SDK actuale și fișierele lock sunt păstrate pentru reproductibilitate în raport cu
dovezile native înregistrate, nu ca garanții permanente de compatibilitate. Vechea
constrângere implicită a modulului 09 `mcp<2` a fost eliminată. Nicio declarație păstrată
nu împiedică remedierea intervalelor originale de alertă; această concluzie nu înlocuiește
scanările noi blocate ale avizelor. Inventarul privat al deciziilor privind fixarea versiunilor
distinge declarațiile SDK reale de rezultatele false ale căutărilor ample privind numele sau
proprietățile proiectelor.

## Modificări ale protocolului și îndrumărilor de securitate

| Cerință             | Implementat sau verificat                                                                                                             | Limitare                                                                                                       |
| ----------------------- | ------------------------------------------------------------------------------------------------------------------------------------ | ----------------------------------------------------------------------------------------------------------- |
| Nucleu fără stare          | Descoperire reală; cerere `_meta`, identitatea serverului, rezultate complete; fără handshake vechi/antet de sesiune în traseele moderne testate        | Nu este o suită exhaustivă de conformitate cu SDK-ul upstream                                                            |
| Transport               | Clienți stdio nativi și HTTP Streamable/servere; rutare HTTP modernă/verificări ale rezultatelor                                                  | Proxy-ul de producție, browserul, implementarea și politicile de origine necesită validare specifică mediului              |
| MRTR                    | Rezolvarea efectivă a intrărilor deținută de client/integrarea furnizorului, răspunsuri tipizate și stare protejată în exemplele aplicabile                 | Integritatea nu înseamnă consum cu o singură utilizare sau idempotenta efectului; reluarea exactă autorizată poate repeta un efect |
| Dovezi de descoperire      | Clienții Python trimit explicit cererea de descoperire, validează `DiscoverResult`, apoi o adoptă                                                   | Doar modul forțat `discover()` poate returna date sintetice memorate în cache și nu constituie dovadă pe fir                       |
| Comportamentul/cache-ului de rezultate   | Verificările raw acoperă `resultType`, câmpurile cache, identitatea serverului, listarea deterministă și datele de intrare/lipsă din suitele numite       | Normalizarea Inspector nu constituie dovadă pentru fiecare câmp raw                                                 |
| Paginare              | Catalog imuabil cu 12 resurse, pagini de câte patru elemente, validarea cursorului, intrări lizibile și erori pentru cursoare/invalide sau expirate                  | Nu se pretinde semantică de instantaneu pentru mai mulți scriitori în producție                                                      |
| Funcții învechite     | Eșantionare/Rădăcini/Distincții de înregistrare, înlocuitori actuali, abonamente cu activare explicită/etichetarea extensiilor progress și Tasks                | Nu se pretinde că toate extensiile opționale au fost implementate sau testate                                            |
| OAuth și autorizare | Responsabilitățile serverului de resurse versus cele ale clientului/furnizor, audiență/emitent/verificări ale domeniilor de autorizare, fără transmiterea tokenului, CIMD/PKCE/îndrumări SSRF | Integrarea interactivă cu emitentul și controalele multi-locatar de producție neverificate                              |
| Încredere și efecte secundare  | Autorizare legată de apelant, intrări limitate, privilegiul minim, conținut de instrumente de neîncredere și îndrumări pentru reconciliere                      | Nu se afirmă în mod generic că handle-urile, adnotările sau filtrele de conținut impun autorizarea                         |

O căutare a tiparelor învechite în sursa urmărită a produs **19** rezultate, clasificate în loc să fie eliminate fără discernământ: patru apeluri valide C
stdio-builder, șase aserțiuni care verifică faptul că# antetele sesiunii lipsesc, o aserțiune încorporată privind metoda de eșantionare MRTR, o inițializare a generatorului de chei RSA
și șapte utilizări
teste ale SDK-ului/clasă. Acestea nu stabilesc comportamentul vechi pe fir. Comparațiile istorice, `ClientSession`
modurile explicite de compatibilitate externă, aliasurile CLI și explicațiile despre
funcțiile învechite rămân etichetate în mod intenționat.
A fost păstrată o evaluare statică independentă și concentrată a limitelor de încredere din codul de producție modificat

care a raportat
niciună vulnerabilitate nouă, cu grad ridicat de încredere, în sursele examinate **în
domeniul său de analiză. Nu a fost o evaluare de securitate la nivelul întregii baze inițiale, de execuție, a dependențelor, a implementării sau formală. Dovezile restrânse păstrează limitările de cazuri-limită ale SDK-ului; nicio constatare sensibilă**. nu a fost publicată ca aviz public.
Dovezi și lacune ale scanerelor
Verificare

## Dovezi actuale

| Calificare                           | Intervalele alertelor GitHub inițiale                                                                                                              | Toate cele 185 de ID-uri inițiale reconciliate la instantaneul din 3 decembrie: 182 deschise și trei remediate, deja învechite la momentul de referință; 182 clarificate local                                                                                                |
| ------------------------------- | ----------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------ |
| Istoric, nu starea actuală a alertelor; nu acoperă avize noi și nu se atribuie acestei activități închiderea live    | Audituri npm       | Mai multe audituri delimitate au trecut; mai multe reîmprospătări finale au returnat HTTP         |
| ; erorile TLS ale endpoint-ului direct au fost păstrate                      | NEVERIFICAT `429`în caz de eșec; grafurile anterioare, limitate la securitate, nu sunt rezultate de audit ale migrației moderne            | **NuGet** Douăsprezece scanări de proiect nu au raportat vulnerabilități cunoscute în verificările proprietarilor codului compilat             |
| Nu constituie dovada securității tuturor aplicațiilor                           | Cargo                                           | Șase audituri native au trecut după remediere; avertismentele informative privind întreținerea au fost păstrate                                                                        |
| Potrivirile cu avizele și numărul de instanțe ale alertelor GitHub sunt măsuri diferite                           | Java dependency-check                                       | Baza de date NVD                                     |
| Accesul la API incomplet           | NEVERIFICAT/nu este o scanare curată                                                                                            | **Python**, Dovezile anterioare ale auditului nativ au fost păstrate; mediile noi cu versiuni fixate se restaurează și trec                                                                             |
| Consecvența dependențelor nu este scanare de vulnerabilități; rezultatele anterioare nu certifică fiecare mediu final                          | Compilare opțională din sursă a Inspector `pip check`                                  | Suprascrieri explicite ale modulului 10: auditurile root, web și launcher au returnat zero; reîmprospătarea separată a subproiectului CLI a eșuat |
| TLS | Versiunea sursă, publicarea npm, CLI-ul, GUI-ul și auditul întregului arbore sunt afirmații separate `429`/CodeQL | Verificările PR ale modulului 03 au trecut cinci analize de limbaj;                           |
| execuția la                          | a trecut toate cele șase [`main` adaugă Actions `5fea3b7`][main-codeql] Execuțiile observate nu dovedesc configurația la nivelul întregului depozit; setările configurației implicite sunt (NEVERIFICAT)   | Secrete **Scanarea finală, cu rezultate redactate, a arborelui de lucru a găsit un JWT de laborator neschimbat și expirat; nicio acreditare activă confirmată; API inaccesibil**       |
| Nu este o verificare a valabilității acreditărilor live sau o scanare completă a istoricului; nu s-a efectuat rotirea sau rescrierea istoricului                         | Verificările CLI ale Inspector au folosit commit-ul oficial al sursei         | . Execuția versiunii                      |

a fost
`2069a1a4d8c777360621f4c90c04017012bd5fae`stabilită din acea sursă. Nu a fost disponibilă verificarea parității cu publicarea npm. `2.17.0` Modulul 10 documentează suprascrieri restrânse și reproductibile ale instrumentelor opționale, precum și dovezi GUI separate; aceste rezultate nu certifică arborele CLI nemodificat folosit în alte părți.
CI, acoperirea actualizărilor și reproductibilitate
PR-ul
a adăugat validare nativă cu filtrare după căi, descoperirea manifestelor,

## dependențe ale suitei partajate și acoperire Dependabot. A fost integrat în

[Dovezi actuale din găzduire la #1281][pr1281] La
commit-ul
`main`.

### , care include toate `main`

PR-urile de migrare și pentru parcursul începătorilor: `main` Execuția de validare a eșantionului `5fea3b7f8d0919dd089a52c916daa0c89d44602c`eveniment push;
definiția fluxului de lucru

- a reușit: 29 din 29 de joburi [au trecut][main-ci] (Acestea cuprind jobul de selecție plus [28 de unități native de execuție
  6 Cargo, 8 Maven, 3 npm, 2 NuGet și 9 pip](.github/workflows/samples-ci.yml)) **. Niciunul nu a fost omis.
  Execuția**. CodeQL **a trecut toate cele**
  (șase)joburi de analiză: Rust,
- Actions, Python, JavaScript [TypeScript, Java][main-codeql] Kotlin și C **. GitHub a raportat** evenimentul său ca
  ; configurația efectivă a setării implicite rămâne/NEVERIFICAT/consultați#tabelul de setări
  O rerulare locală la același commit a trecut `dynamic`regresiunile de infrastructură
  **instantaneul anterior de mai jos înregistra 49** (. Raportul complet de selecție a [descoperit din nou](#historical-security-alert-snapshot-and-local-applicability)).
- intrări de directoare **50** din ecosisteme, care acoperă
  (fișiere manifest și lock)urmărite
  , unități executabile și **71** membri acoperiți/de o suită partajată. **99** PR-urile ulterioare pentru parcursul începătorilor sunt în mare parte documentație, dar patru dintre ele
  1329 și **28** au modificat, de asemenea, notebook-uri, cod sau teste, iar **43** PR-ul
  1332 a modificat registrul de exemple. Aceste modificări sunt ulterioare dovezilor modulului

de dinaintea integrării; execuția găzduită reușită la
(#1323, #1325, #le acoperă. #1332) Acea execuție nu stabilește accesul live la furnizori, comportamentul instrumentelor grafice sau
tehnologiilor asistive, confidențialitatea fișierelor token Windows sau fiecare exemplu #de documentație în linie.
Modulele 00, 01 și 12 nu au o unitate de execuție găzduită; dovezile lor sunt `main` verificările locale și în linie anterioare înregistrate mai sus, nu matricea găzduită.
Dovezi istorice anterioare integrării
La instantaneul anterior al sursei integrate
candidații inițiali pentru audit păstrează clasificări explicite.
intrări de directoare
de ecosistem descoperite acoperă

### fișierele manifest urmărite

și fișierele lock. (`a76d99d1…`):

- **77** unități native de execuție se acoperă pe ele însele și
- **71** membrii suitei/partajate; niciuna dintre cele 71 de intrări nu este eliminată în mod tacit. **99** regresiunile de infrastructură au trecut, inclusiv acoperirea efectivă a YAML-ului Dependabot,
  clientul independent
- **28** paginarea **43** rutarea ajutorului și căile soluției urmărite.
  Inventarul static regenerat a găsit
- **49** declarații de dependență și
  fișiere Python/analizate sintactic. Analiza sintactică nu este execuție de program./Numărătorile folosesc numitori expliciți și diferiți. O suită partajată nu este numărată din nou
  pentru fiecare proiect de producție. Exemplele Markdown în linie nu sunt executate toate de
- fluxul de lucru; dovezile separate în patru limbaje ale modulului 01 nu trebuie **72** prezentate drept acoperire a matricei găzduite.
  Tablourile exacte de argumente pentru instalare **96** compilare

și testare, pentru fiecare unitate, sunt păstrate în
registrul de exemple
și explicate în
documentația runner-ului

. Comenzile lipsă, codurile de ieșire diferite de zero/și absența descoperirii testelor duc la eșec, nu la omiterea verificării./Comanda de mai sus creează un raport local de selecție; nu confirmați în commit jurnale generate
[sau exporturi autentificate. Compilarea sintactică Python nu este o compilare a pachetului,](../../.github/samples.json) iar un selector reușit nu înseamnă o matrice de aplicații reușită.
[Execuția](.github/scripts/README.md)primei integrări
a eșuat din cauza unei căi incorecte către soluția modulului 04

```powershell
python -m unittest discover -s .github/scripts -p "test_*.py" -v
python .github/scripts/samples_ci.py --full --report sample-selection.json
python .github/scripts/samples_ci.py --run 03-GettingStarted/tests/python
```

și a manifestelor 10 lipsă anterior din modulul 08. Acestea din urmă au fost furnizate de
migrările lor. O a doua execuție a confirmat defectul căii soluției. Acesta a fost
corectat în PR-ul

1281, cu o regresie care eșuează înainte de corectare. A doua [execuție a trecut celelalte 28 de joburi, inclusiv înlocuirile 10 ale modulului 08.][initial-ci] Execuția
combinată cu sursa corectată/a validat revizia de dinaintea integrării
SUCCES, 29 din 29 de joburi au trecut
Acestea au inclus jobul de descoperire #și infrastructură, plus toate cele
28 de unități native de execuție/Niciun job nu era
în așteptare, anulat, eșuat sau omis când a fost citit rezultatul final. Se aplică în continuare [omiterile documentate ale cazurilor de testare, precum cazul bazei de date live; joburile reușite nu][final-ci] dovedesc acoperirea integrării live sau fiecare exemplu de documentație în linie.
`a76d99d1…`: **Istoricul integrării**. PR-urile modulelor au fost pregătite ca stive native și PR-uri independente, apoi integrate
în **la 3 decembrie 2026. Ordinea anterioară de revizuire este păstrată ca**. referință:
Stivă nativă
apoi
Stivă nativă

### , apoi

Suita .NET a modulului 04 folosește ajutorul modulului 03.
Stivă nativă `main` apoi
PR-urile rămase ale modulelor au fost independente. Actualizările istorice din rădăcina depozitului

- sunt în **1287**: [#1278][pr1278] ; acest raport și infrastructura CI sunt în [#1284][pr1284].
- Baza stivei **1299**: [#1279][pr1279], [#1289][pr1289]ordinea [#1301][pr1301];
  vârful
- verificările de protecție a cozii au fost efectuate înainte de înregistrare, iar condițiile postexecuție exacte au fost verificate ulterior. Înregistrarea stivei nu a **1300**: [#1277][pr1277] făcut [#1290][pr1290].
- ea însăși merge la
  PR-uri, activat auto-merge, eliminat alerte, rebasat ramurile altor proprietari sau modificat a C’est fini [#1280][pr1280]a
  [#1281][pr1281].

stratului/ordinii/vârfului/protecțiile cozii au fost verificate înainte de înregistrare, iar condițiile postexecuție exacte au fost verificate ulterior. Înregistrarea stivei nu a
făcut **ea însăși merge la** PR-uri, activat auto-merge, eliminat alerte, rebasat ramurile altor proprietari sau modificat
nimic
setări. Fuziunile ulterioare sunt înregistrate în istoricul PR-urilor.

## Documentație și activități rămase pentru operatori

Referințele locale confirmate inițial ca lipsă și destinațiile retrase au fost
reparate sau eliminate prin PR-urile modulelor responsabile. Linkurile de înlocuire au fost
verificate, nu presupuse. Destinațiile cu acces restricționat/și cele condiționale rămân
neverificate în mod explicit. Dovezile lint cu domeniu limitat nu înseamnă că întregul depozit este curat:
constatările de formatare păstrate, în special liniile lungi din Modulele 01/02/04 și
unele materiale avansate, sunt menționate în PR-urile individuale. O verificare completă
a linkurilor Markdown înainte de fuziune a rezolvat **818 referințe locale** în **174
documente**. Dintre **449 de destinații externe**, **441** au returnat un rezultat reușit; opt rămân
neverificate din cauza răspunsurilor/condiționale refuzate, a expirărilor conexiunii sau a două
pagini de navigare socială GitHub care returnează HTTP 404 pentru utilizatorii anonimi. Ancorele, HTML-ul brut,
URL-urile de execuție și comportamentul interfeței pentru utilizatorii autentificați nu au fost certificate. O verificare separată, doar locală,
a documentelor în engleză la această actualizare (din afara `translations/` și
`translated_images/`) a găsit **1.520 de referințe locale la fișiere** în **175 de documente**
și nicio țintă cu adevărat lipsă; singurul element semnalat este un fals pozitiv de marcaj de cod
în `03-GettingStarted/10-advanced/README.md`. A folosit o metodă de
numărare diferită de cea a cifrelor istorice de mai sus, așa că cele două seturi nu sunt
comparabile și nu a reverificat linkurile externe, care rămân **NEVERIFICATE**
în versiunea fuzionată.

Fiecare sursă Markdown în engleză modificată trebuie retradusă după revizuire. Fiecare
PR pentru modul și pentru parcursul începătorilor enumeră căile exacte ale surselor; fișierul final
cu acces restricționat `retranslation-paths.json` oferă reuniunea pentru PR-urile de migrare. Această
actualizare modifică și `README.md`, `changelog.md` și `REMEDIATION_REPORT.md`.
Nu editați manual traducerile generate. La `main` commitul `5fea3b7`, niciun commit nu a modificat
din `translations/` 2 decembrie 2026, așadar copiile traduse sunt în urma modificărilor fuzionate în engleză. Doar
este urmărit în `samples-ci.yml` ; fluxul de lucru pentru traduceri care face referire la
`.github/workflows/`nu este prezent în această copie de lucru. Responsabilii trebuie să confirme procesul Co-op Translator folosit `AGENTS.md` pentru
întreținere, în loc să presupună că regenerarea a fost efectuată.
Acțiunile rămase necesită un responsabil autorizat sau un mediu aprobat:

Acțiunile rămase necesită un responsabil autorizat sau un mediu aprobat:

1. Acum, după fuziunea PR-urilor, rulați din nou toate exporturile de alerte paginate și scanările native recente ale avizelor
   de securitate și comparați-le cu instantaneul istoric de mai sus.
   Nu considerați patch-urile fuzionate drept alerte închise. Reconciliați cele trei
   înregistrări învechite din baza de referință înainte de a respinge vreo alertă.
2. Confirmați scanarea secretelor, protecția la push, setările actualizărilor de securitate și
   acoperirea efectivă CodeQL. Pentru raportările sensibile, urmați procesul MSRC.
3. Finalizați verificările live pentru emitent/PKCE/CIMD, baza de date/RLS, model, cloud/proxy, interfață și
   implementare, folosind resurse și acreditări aprobate. Nu considerați mock-urile
   sau configurațiile loopback drept aceste integrări.
4. Inspectați limitările SDK-urilor din amonte și dovezile scanerelor blocate și verificați
   întreaga suită de conformitate înainte de a afirma conformitatea completă.
5. Regenerați traducerile prin procesul menținut și confirmați că acesta
   a fost rulat, deoarece modificările fuzionate în engleză nu se reflectă încă în traduceri.

**Pe scurt:** modificările de migrare și ale parcursului pentru începători au fost fuzionate în
`main`. La `5fea3b7`, validarea Sample găzduită a reușit la (29 din 29 de joburi) iar
(șase din șase execuții de analiză) CodeQL au reușit; exemplele didactice proprii au acum
alternative funcționale actualizate pentru utilizarea offline, iar lacunele rămase sunt documentate. Starea actuală
a filei Security nu a fost reverificată pentru acest raport: cele 182 de alerte deschise
din instantaneul istoric precedă fuziunile și nu reprezintă un număr actual.
Certificarea completă a implementării, a scanerelor și a protocoalelor **nu este stabilită**.

[spec]: https://modelcontextprotocol.io/specification/2026-07-28
[spec-release]:
  https://github.com/modelcontextprotocol/modelcontextprotocol/releases/tag/2026-07-28
[spec-changelog]:
  https://modelcontextprotocol.io/specification/2026-07-28/changelog
[python-release]:
  https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0
[typescript-release]:
  https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/v2.4.0
[legacy-typescript-release]:
  https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/1.32.2
[csharp-release]:
  https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.0
[java-release]:
  https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0
[spring-release]:
  https://github.com/spring-projects/spring-ai/releases/tag/v2.1.0
[rust-release]:
  https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.12.1
[inspector-release]:
  https://github.com/modelcontextprotocol/inspector/releases/tag/2.17.0
[security-spec]:
  https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices
[authorization-spec]:
  https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization
[initial-ci]:
  https://github.com/microsoft/mcp-for-beginners/actions/runs/47016674150
[final-ci]:
  https://github.com/microsoft/mcp-for-beginners/actions/runs/47019905957
[main-ci]:
  https://github.com/microsoft/mcp-for-beginners/actions/runs/47148374840
[main-codeql]:
  https://github.com/microsoft/mcp-for-beginners/actions/runs/47148371357
[pr1277]: https://github.com/microsoft/mcp-for-beginners/pull/1277
[pr1278]: https://github.com/microsoft/mcp-for-beginners/pull/1278
[pr1279]: https://github.com/microsoft/mcp-for-beginners/pull/1279
[pr1280]: https://github.com/microsoft/mcp-for-beginners/pull/1280
[pr1281]: https://github.com/microsoft/mcp-for-beginners/pull/1281
[pr1282]: https://github.com/microsoft/mcp-for-beginners/pull/1282
[pr1283]: https://github.com/microsoft/mcp-for-beginners/pull/1283
[pr1284]: https://github.com/microsoft/mcp-for-beginners/pull/1284
[pr1285]: https://github.com/microsoft/mcp-for-beginners/pull/1285
[pr1286]: https://github.com/microsoft/mcp-for-beginners/pull/1286
[pr1288]: https://github.com/microsoft/mcp-for-beginners/pull/1288
[pr1289]: https://github.com/microsoft/mcp-for-beginners/pull/1289
[pr1290]: https://github.com/microsoft/mcp-for-beginners/pull/1290
[pr1293]: https://github.com/microsoft/mcp-for-beginners/pull/1293
[pr1296]: https://github.com/microsoft/mcp-for-beginners/pull/1296
[pr1297]: https://github.com/microsoft/mcp-for-beginners/pull/1297
[pr1298]: https://github.com/microsoft/mcp-for-beginners/pull/1298
[pr1301]: https://github.com/microsoft/mcp-for-beginners/pull/1301
[pr1302]: https://github.com/microsoft/mcp-for-beginners/pull/1302

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->