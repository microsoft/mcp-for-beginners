<!-- markdownlint-configure-file { "MD013": { "tables": false } } -->

# Raport privind remedierea curriculumului MCP

## Verdict și domeniu de aplicare

**Starea actualizată la 3 decembrie 2026, pe baza `main` la
`5fea3b7f8d0919dd089a52c916daa0c89d44602c`.** PR-urile de migrare descrise mai jos
(#1277 până la #1302) și PR-urile privind parcursul pentru începători (#1318 până la #1332) sunt
integrate în `main`; nu erau deschise alte PR-uri la verificarea acestei stări. Exemplele first-party vizează MCP
cu `2026-07-28`, cu dovezi native de execuție offline pentru
domeniile de mai jos. Acesta **nu este o autorizare de securitate sau o certificare a fiecărui
SDK, implementări, integrări externe sau fragment de documentație**.

Auditul inițial a început la `216c2875c2d0a25e51d9d7e7b8b3ad262d34559b`. Revizia
combinată de validare a sursei este
`a76d99d1aab0efa8b4cfeb7089c8808d2970fd81`. Dovezile pentru fiecare modul de mai jos au fost
înregistrate pe baza acelor revizii anterioare integrării și sunt **istorice**; ; dovezile
curente găzduite sunt în [CI, acoperirea actualizărilor și
reproducere](#ci-update-coverage-and-reproduction). Acest raport înlocuiește
afirmațiile privind starea migrării din [auditul istoric](AUDIT_REPORT.md)datat
; nu rescrie rezultatele inițiale ale acelui audit.

Sunt acoperite modulele **00 până la 12** . Elementele generate `translations/` și
`translated_images/` nu au fost nici editate, nici numărate ca programe first-party.
Exporturile brute de securitate autentificate, registrul complet al alertelor, dovezile de securitate ale sursei
și jurnalele detaliate ale comenzilor rămân în artefactele sesiunii cu acces restricționat, nu în
acest depozit public.

## Referință oficială

Versiunile oficiale ale/specificației au fost verificate în perioada 2–3 decembrie 2026. Istoricul complet al versiunilor specificației nu conținea nicio revizie stabilă mai nouă sau
un RC mai nou. Versiunea mai veche
este `2026-07-28-RC` nu este revizia finală.

| Componentă                            | Țintă observată                                          | Dovezi oficiale                                                                          |
| ------------------------------------ | -------------------------------------------------------- | ------------------------------------------------------------------------------------------ |
| MCP                                  | `2026-07-28`, finală                                      | [Specificație][spec], [versiune][spec-release], [jurnalul modificărilor][spec-changelog]                |
| SDK Python                           | `mcp==2.3.0`                                             | [Versiune][python-release]                                                                  |
| SDK TypeScript                       | Client modular/server/core `2.4.0`; adaptor Node `2.1.2` | [Versiune][typescript-release]                                                              |
| Pachet TypeScript monolitic vechi | `@modelcontextprotocol/sdk` versiune `1.32.2`             | [Versiune][legacy-typescript-release]; nu este un SDK monolitic `2.4.0`                         |
| SDK# C                               | `ModelContextProtocol` `2.4.0`                           | [Versiune][csharp-release]                                                                  |
| SDK Java / Spring AI                 | `2.2.0` / `2.1.0`                                        | [Java][java-release], [Spring AI][spring-release]                                          |
| SDK Rust                             | `rmcp` `3.12.1`                                          | [Versiune][rust-release]                                                                    |
| Go                                   | Nu se aplică                                           | Nu există cod Go urmărit sau `go.mod` în domeniul de aplicare                                                  |
| MCP Inspector                        | Versiunea oficială a sursei `2.17.0`                         | [Versiune][inspector-release]; execuția sursei, nu o instalare reușită a artefactului npm |
| Securitate / autorizare             | Revizie `2026-07-28`                                    | [Îndrumări de securitate][security-spec], [autorizare][authorization-spec]                    |

Lanțurile de instrumente testate au fost Node `26.14.0`, CPython `3.13.17`, .NET SDK `10.0.404` /
runtime `10.0.15`, Temurin `25.0.5.1+2`, Maven `3.9.16`și Rust `1.100.1`.
Acestea sunt **versiuni testate**, nu dovezi că funcționează fiecare runtime minim declarat
Instrumentele și mediile au fost izolate; nu au fost modificate runtime-uri globale, acreditări,
setări de securitate sau validarea certificatelor.

## Instantaneu istoric al alertelor de securitate și aplicabilitate locală

> **Instantaneu istoric, nu starea actuală a alertelor.** Tot ce apare în această secțiune
> a fost colectat la 3 decembrie 2026, aproximativ între 02:00 și 02:32 UTC, înainte de
> integrarea PR-urilor de migrare. Starea actuală a alertelor nu a fost verificată din nou pentru acest
> raport și nu este afirmată aici. Modificările integrate nu demonstrează că vreo
> alertă GitHub a fost închisă. Un maintainer autorizat ar trebui să verifice fila Security
> și să ruleze din nou interogările paginate (consultați [acțiunile rămase pentru operator
> î](#documentation-and-remaining-operator-work)).

Colectarea finală paginată prin API, la **3 decembrie 2026, aproximativ la 02:00
UTC**, a returnat inițial aceleași **185 de ID-uri de înregistrare** ca și colectarea
inițială. Au fost colectate toate paginile. Important, endpointul interogat cu
`state=open` a inclus **o înregistrare marcată deja ca remediată pe 23 octombrie**. O
interogare repetată independentă a confirmat această discrepanță. Numărarea stărilor reale ale înregistrărilor a indicat
184 de alerte deschise **nu 185. Exportul istoric este păstrat**, fără a șterge pe ascuns înregistrarea remediată. O interogare finală la
02:32 UTC **a returnat**
182 de înregistrări deschise plus acea înregistrare deja remediată **Citirile individuale directe**. prin API au confirmat că celelalte două înregistrări critice învechite de la referință au devenit remediate
la 02:28 UTC. Nicio închidere nu este atribuită PR-urilor de migrare, care încă nu fuseseră
integrate la acel moment.
Gravitate

| Deschise anterior  | Deschise la final | Nou ieșite local din intervalul inițial | Remediate învechite de la referință în timpul auditului | Încă în intervalul inițial la nivel local | Critică |
| --------- | -----------: | ---------: | -----------------------------------: | --------------------------------: | ------------------------------: |
| Ridicată  |           21 |         19 |                                   19 |                                 2 |                               0 |
| Medie      |           45 |         45 |                                   45 |                                 0 |                               0 |
| Scăzută    |           96 |         96 |                                   96 |                                 0 |                               0 |
| Total       |           22 |         22 |                                   22 |                                 0 |                               0 |
| **Acestea sunt** |      **184** |    **182** |                              **182** |                             **2** |                           **0** |

numărători ale instanțelor de alertă **nu recomandări unice sau căi de exploatare dovedite**, Reconcilierii i s-au comparat intervalele furnizate pentru fiecare recomandare cu fișierele lock originale
și integrate ale dependențelor:
instanțele au pachete păstrate în afara intervalelor lor originale.

- **75** instanțe au pachete absente din arborii de dependențe regenerați.
- **98** instanțe privesc manifeste de dependențe incluse, obsolete și eliminate.
- **9** 2 înregistrări deschise inițial
- **erau deja remediate la versiunea de referință și au fost** marcate ca remediate de GitHub în timpul instantaneului.
  1 înregistrare suplimentară remediată
- **era, de asemenea, deja remediată la versiunea de referință.** Absența nu este un rezultat de testare: dovezile privind programele înlocuitoare sunt înregistrate

separat. O comparație locală a intervalelor nu este o nouă scanare a tuturor recomandărilor, o respingere a alertei
sau o închidere pe GitHub. Numărătorile din bannerul push au corespuns
stărilor efectiv deschise respective, nu numărului de rânduri returnate nefiltrate.
Sursă sau setare

| Rezultatul observat                  | instantaneu (Acțiunea rămasă)                   | Alerte Dependabot deschise                                                                          |
| ---------------------------------- | -------------------------------------------- | ----------------------------------------------------------------------------------------- |
| respinse / ; a fost returnată o înregistrare remediată suplimentară        | `182` / `0`Rulați din nou interogarea paginată și inspectați stările acum că PR-urile sunt integrate | Alerte deschise de scanare a codului                  |
| Nu deduceți configurația completă a scanerului dintr-o listă goală          | `0`                                          | Recomandări ale depozitului                            |
| Nu reprezintă dovada absenței defectelor nedezvăluite              | `0`                                          | Alerte de scanare a secretelor                                               |
| NEVERIFICAT             | **HTTP**, Administratorul trebuie să distingă între accesul indisponibil și scanarea dezactivată `404`                   | PR-uri deschise create de Dependabot                  |
| PR-urile de remediere au fost pregătite manual, nu sunt PR-uri ale botului       | `0`                                          | Configurarea setării implicite CodeQL                                   |
| NEVERIFICAT | **HTTP**, Administratorul trebuie să inspecteze setările efective `403`                   | Actualizări de securitate                                             |
| setări pentru alerte / NEVERIFICAT | **HTTP**, Nu au fost modificate setări `404`                   | Raportare privată                                                                  |
| API-ul a returnat                  | Urmați `enabled: false`                | SECURITY.md [și MSRC; nu activați o alternativă fără aprobare](SECURITY.md) Registrul privat al |

celor 185 de alerte **păstrează toate cele 182 de înregistrări deschise la** momentul instantaneului și cele trei înregistrări remediate învechite de la versiunea de referință. Include ID-ul
sursei,/GHSA
CVE, CVSS, pachet/ecosistem, manifest și linii de referință, eșantion, interval afectat,/prima versiune cu remediere, relația de dependență, starea PR-ului botului, vechimea în UTC,
versiunile de referință și curente, starea pe GitHub, grupul de remedieri și dispoziția. Datele API
lipsă sunt marcate explicit/NEVERIFICAT
Cele trei intrări remediate învechite de la versiunea de referință nu sunt **atribuite acestor modificări și nu au fost respinse. Nicio închidere în timp real nu este atribuită**. acestei activități.
Grupuri de remediere a dependențelor
Toate cele opt PR-uri de mai jos au fost integrate în

### la 3 decembrie 2026.

Domeniu `main` Instanțe originale abordate recent

| PR de securitate                     | Migrarea curentă | Modulul 02     | Modulul 03, inclusiv Rust |
| ------------------------- | ---------------------------------: | --------------- | ----------------- |
| Modulul 04                 |                                 14 | [#1278][pr1278] | [#1284][pr1284]   |
| Modulul 10 |                                156 | [#1279][pr1279] | [#1289][pr1289]   |
| Migrarea completă a modulului 04                 |                                  3 | [#1282][pr1282] | [#1301][pr1301]   |
| înlocuiește actualizarea minimală a dependenței vechi                 |                                  9 | [#1277][pr1277] | [#1290][pr1290]   |

; ambele au fost integrate. Numărul de instanțe reprezintă reconcilierea intervalului original (#1301) înregistrată în instantaneul de mai sus, nu numărul actual de alerte.
Urmărirea migrării și a execuției native (#1282)Toate PR-urile din acest tabel au fost integrate în
la 3 decembrie 2026

## . Dovezile locale

au fost înregistrate pentru sursa fiecărui PR înainte de integrare, nu pentru `main` (; rularea găzduită ulterioară)din
este descrisă în `main`CI, acoperirea actualizărilor și
reproducere `main` PASS [înseamnă că verificarea numită
a trecut local pe sursa înregistrată. Simulările furnizorilor testează integrarea SDK-ului](#ci-update-coverage-and-reproduction). **fără a dovedi accesul la furnizori în timp real. Suitele partajate și verificările native** suprapuse ale Inspector nu trebuie însumate ca numărători independente ale aplicațiilor.
Modul
Acțiune și dovezi
PR integrat/Limitare explicită
Gazdă corectată

| client | roluri de model, descoperire, MRTR, federație și afirmații privind controlul datelor; patru referințe locale și verificarea scoped Markdown lint au trecut                                                                                                                                                                                                                   | Trei diagrame au fost revizuite la nivel de sursă, nu randate       | Au fost înlocuite API-urile fabricate și învechite pentru patru limbaje; compilarea C                                                                                                             |
| ------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------- | ----------------------------------------------------------------------------------------------------------------------------- |
| 00     | Java, încărcarea Python/și verificarea sintaxei JS au trecut; 36 de schimburi limitate pe fir real; verificări finale ale schemei JSON/Exemplele încorporate au fost testate separat; conformitatea completă din amonte nu este certificată                                                                                           | [#1293][pr1293] | Lecții actuale privind securitatea OAuth și exemplu protejat cu SDK oficial; instalare npm curată                                                                                  |
| 01     | compilare, 21 de teste, listă Inspector protejată separată/două apeluri#/Browser/furnizor/CIMD                                                                                | [#1302][pr1302] | integrarea în cloud și actualizarea finală a recomandărilor rămân neverificate                                                    |
| 02     | Toate cele 14 rădăcini npm au fost restaurate; 13 compilări plus sintaxa JS, șase suite punctuale și 14 verificări centrale ale protocolului; șapte compilări .NET/test smoke partajat; șase rădăcini Java/19 teste; șase grupuri native Rust; 46 de verificări Python/A avut loc un timeout la pornirea unui proces copil Python; rerularea completă neschimbată a trecut; modele live                                                                                      | [#1284][pr1284] | identitate/editor/implementarea rămâne neverificată/JS                                          |
| 03     | TS: patru teste de protocol real; Python/cinci teste de paginare și ambii clienți documentați; test smoke HTTP .NET autonom și gestionat de Aspire; trei teste Java și verificarea curată; opt operațiuni Inspector/Datele de finalizare sunt explicit simulate; implementarea în cloud și actualizarea finală a npm-audit rămân neverificate                              | [#1289][pr1289] | Au fost înlocuite canalele laterale vechi cu fluxuri explicite actuale, apeluri gestionate de furnizori și exemple executabile; 31 de verificări Python, patru teste Java, verificări offline pentru notebook și cinci operațiuni Inspector/Azure live/Foundry/căutare |
| 04     | brokeri/calitatea și scanarea NVD rămân neverificate/Au fost înlocuite API-urile inventate din biblioteca standard                                | [#1301][pr1301] | pentru contribuții cu un server CSV real, cu limite stabilite; șase teste, client documentat și apeluri list și filter în Inspector au trecut                              |
| 05     | Fără acces la URL-uri                                      | [#1285][pr1285] | sau fișiere; publicarea și alte platforme rămân neverificate/și alte platforme rămân neverificate/calitatea și scanarea NVD rămân neverificate/căutare/brokeri                                                             |
| 06     | Au fost înlocuite API-urile inventate din biblioteca standard/pentru contribuții cu un server CSV real, cu limite stabilite; șase teste, client documentat și apeluri list și filter în Inspector au trecut/filtrare au trecut                                                                                   | [#1296][pr1296] | Fără acces la URL-uri/sau fișiere; publicarea și alte platforme rămân neverificate                                                                 |
| 07     | S-au înlocuit API-urile neacceptate/statisticile/afirmațiile de conformitate cu trei scenarii sintetice, fundamentate pe surse; nouă teste, clientul și lista Inspector/apelul trece verificarea pierderilor zecimale                                                                  | [#1298][pr1298] | Fără validitate clinică sau EHR activ/financiară/afirmația furnizorului; suportul pentru revizuirea serverului extern nu a fost verificat                          |
| 08     | S-a înlocuit pseudocodul incomplet cu căutarea actuală a documentelor și fluxul de lucru al clientului; șapte teste noi, șase teste păstrate pentru sidecar-ul SQLite și lista Inspector/apelul de căutare trece verificarea                                                               | [#1297][pr1297] | Sidecar-ul este un helper Python obișnuit, nu un endpoint MCP                                                                     |
| 09     | S-a eliminat Chainlit/Semantic Kernel `mcp<2` blocajul; stdio local actual/HTTP este implicit, iar CLI-ul pentru planuri de studiu este limitat; cele 11 verificări unittest, compilarea și comenzile documentate trec                                                           | [#1286][pr1286] | Endpointul public Learn a respins descoperirea modernă; interoperabilitatea veche, activată explicit, este separată                        |
| 10     | S-au unificat laboratoarele SDK actuale și s-au eliminat arborii Inspector învechiți incluși în pachet; 17 teste în medii pip cu hash-uri blocate și uv înghețate; listener-e reale, Chromium, Git temporar și lansarea editorului capturată; CLI-ul și dovada efectivă din GUI-ul Inspector | [#1290][pr1290] | Inferența activă, Toolkit autentificat/Interfața Copilot, clonarea externă și GUI-ul editorului efectiv nu au fost verificate                             |
| 11     | S-a adăugat o bază de date canonică/aplicație RAG pentru cele 13 lecții; 39 de teste trec, un test cu baza de date activă este omis; verificarea regresiei pentru descoperirea efectivă și verificările instrumentelor Inspector                                                                                 | [#1283][pr1283] | PostgreSQL activ/RLS, identitatea, încorporările, implementarea și încărcarea nu au fost verificate                                                     |
| 12     | S-au corectat configurarea instrumentelor și compatibilitatea/limitele de securitate; destinațiile locale și externe trec; verificările existente pentru calculator și cele moderne brute trec                                                                                   | [#1288][pr1288] | Interfața actuală a aplicației/OAuth/pașii pentru cloud nu au fost executați                                                                                 |

Inventarul actual restrâns completează cele 77 de rădăcini candidate inițiale
cu suite comune nou introduse și exemple de înlocuire. Înregistrează
dependențele declarate separat de mediile de execuție testate și de comportamentul
wire observat. Lecțiile documentare, rădăcinile agregate, notebook-urile, helper-ele, clienții și
pachetele de lansare eliminate nu sunt raportate ca servere care rulează independent.
Declarațiile SDK actuale și fișierele lock sunt păstrate pentru reproductibilitate în raport cu
dovezile native înregistrate, nu ca garanții permanente de compatibilitate. Constrângerea
veche a valorii implicite din modulul 09 `mcp<2` a fost eliminată. Nicio declarație păstrată
nu împiedică remedierea intervalelor inițiale de alertă; această concluzie nu înlocuiește
scanările noi de advisories blocate. Inventarul privat al deciziilor privind fixarea versiunilor
distinge declarațiile SDK efective de rezultatele false ale căutării generale după numele proiectelor sau
proprietăți.

## Modificări ale protocolului și îndrumărilor de securitate

| Cerință             | Implementat sau testat                                                                                                             | Limitare                                                                                                       |
| ----------------------- | ------------------------------------------------------------------------------------------------------------------------------------ | ----------------------------------------------------------------------------------------------------------- |
| Nucleu fără stare          | Descoperire reală; cerere `_meta`, identitatea serverului, rezultate complete; fără negociere veche/antet de sesiune în căile moderne testate        | Nu este o suită exhaustivă de conformitate cu SDK-ul din amonte                                                            |
| Transport               | Clienți nativi stdio și Streamable HTTP/servere; rutare HTTP modernă/verificări ale rezultatelor                                                  | Proxy-ul de producție, browserul, implementarea și politicile de origine necesită validare specifică mediului              |
| MRTR                    | Rezolvarea efectivă a intrărilor controlată de client/integrarea furnizorului, răspunsuri tipizate și stare protejată în exemplele aplicabile                 | Integritatea nu înseamnă consum de unică folosință sau idempotența efectelor; reluarea exactă autorizată poate repeta un efect |
| Dovezi privind descoperirea      | Clienții Python trimit explicit cererea de descoperire, validează `DiscoverResult`, apoi o adoptă                                                   | Modul forțat `discover()` singur poate returna date sintetice memorate în cache și nu constituie dovadă pe fir                       |
| Comportamentul/cache-ului pentru rezultate   | Verificările brute acoperă `resultType`, câmpurile cache-ului, identitatea serverului, listarea deterministă și intrările/lipsă nevalide în suitele nominalizate       | Normalizarea Inspector nu este o dovadă pentru fiecare câmp brut                                                 |
| Paginare              | Catalog imuabil cu 12 resurse, pagini de câte patru elemente, validarea cursorului, intrări lizibile și erori pentru cursor/invalid și învechit                  | Nu se afirmă semantica de snapshot pentru mai mulți scriitori în producție                                                      |
| Funcționalități depreciate     | Eșantionare/Rădăcini/Distincții de înregistrare, înlocuitori actuali, abonamente opționale/etichetarea progresului și a extensiei Tasks                | Nu se afirmă că fiecare extensie opțională a fost implementată sau testată                                            |
| OAuth și autorizare | Responsabilitățile serverului de resurse față de cele ale clientului/furnizor, audiență/emitent/verificări ale domeniului de aplicare, fără transmiterea tokenului, CIMD/PKCE/îndrumări SSRF | Integrarea interactivă cu emitentul și controalele multi-tenant de producție nu au fost verificate                              |
| Încredere și efecte secundare  | Îndrumări privind autorizarea legată de apelant, intrările limitate, privilegiile minime, conținutul instrumentelor de neîncredere și reconcilierea                      | Nu se afirmă generic că handle-urile, adnotările sau filtrele de conținut impun autorizarea                         |

O căutare a tiparelor învechite în sursele urmărite a găsit **19** potriviri, clasificate și nu eliminate orbește: patru apeluri C valide
ale constructorului stdio, șase aserțiuni care verifică absența# antetelor de sesiune, o aserțiune încorporată despre metoda de eșantionare MRTR, un apel de inițializare a generatorului de chei RSA și șapte utilizări
în testele SDK-ului
clasei. Acestea nu stabilesc comportamentul vechi pe fir. Comparațiile istorice,/modurile explicite de compatibilitate externă, aliasurile CLI și explicațiile privind funcționalitățile `ClientSession`
depreciate rămân etichetate intenționat.
O analiză statică independentă și concentrată a limitelor de încredere din producție modificate
a raportat

că nu au fost identificate vulnerabilități noi ale sursei, cu încredere ridicată, în aria analizată
de analiză **Aceasta nu a fost o evaluare de securitate generală, la nivel de bază, în execuție, a dependențelor, a implementării sau formală.
Dovezile restrânse păstrează limitările cazurilor marginale ale SDK-ului; nicio**. constatare sensibilă nu a fost publicată ca advisory public.
Dovezi ale scanerelor și lacune
Verificare

## Dovezi actuale

| Calificare                           | Intervalele alertelor GitHub inițiale                                                                                                              | Toate cele 185 de ID-uri inițiale reconciliate la instantaneul din 3 decembrie: 182 deschise și trei remediate, dar deja învechite în versiunea de bază; 182 au fost eliminate local                                                                                                |
| ------------------------------- | ----------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------ |
| Istoric, nu starea actuală a alertelor; nu reprezintă acoperirea noilor advisories și nu se consideră că lucrarea a închis alerte active    | Audituri npm       | Mai multe audituri cu domeniu de aplicare restrâns au trecut; mai multe actualizări finale au returnat HTTP         |
| ; erorile TLS ale endpointului direct au fost păstrate                      | NEVERIFICAT `429`în cazurile eșuate; grafurile anterioare, doar de securitate, nu sunt rezultate de audit pentru migrarea modernă            | **NuGet** Douăsprezece scanări de proiect nu au raportat vulnerabilități cunoscute în verificările compilate ale proprietarilor             |
| Nu reprezintă o dovadă a securității tuturor aplicațiilor                           | Cargo                                           | Șase audituri native au trecut după remediere; au fost păstrate avertismentele informative privind mentenanța                                                                        |
| Potrivirile cu advisories și numărul instanțelor de alerte GitHub sunt măsuri diferite                           | Java dependency-check                                       | Baza de date NVD                                     |
| Accesul la API incomplet           | NEVERIFICAT/nu este o scanare curată                                                                                            | **Python**, Dovezile auditului nativ anterior au fost păstrate; mediile noi cu versiuni fixate se restaurează și trec                                                                             |
| Consecvența dependențelor nu este scanare de vulnerabilități; rezultatele anterioare nu certifică fiecare mediu final                          | Compilarea opțională a sursei Inspector `pip check`                                  | Suprascrierile explicite ale modulului 10: auditurile root, web și launcher au returnat zero; actualizarea separată a subproiectului CLI a eșuat |
| TLS | Versiunea sursă, publicarea npm, CLI-ul, GUI-ul și auditul întregului arbore sunt afirmații distincte `429`/CodeQL | Verificările PR-ului pentru modulul 03 au trecut cinci analize de limbaj; execuția de la                           |
| la                          | a trecut toate cele șase [`main` include Actions `5fea3b7`][main-codeql] Execuțiile observate nu dovedesc configurația la nivelul întregului depozit; setările configurației implicite sunt (NEVERIFICAT)   | Secrete **Scanarea finală, cu secretele redactate, a arborelui de lucru a găsit un JWT de laborator neschimbat și expirat; niciun secret activ confirmat; API-ul inaccesibil**       |
| Nu este o verificare a valabilității unui secret activ sau o scanare completă a istoricului; fără rotație sau rescrierea istoricului                         | Verificările CLI ale Inspector au folosit commit-ul sursă oficial         | . Execuția versiunii                      |

a fost
`2069a1a4d8c777360621f4c90c04017012bd5fae`stabilită pe baza acelei surse. Paritatea publicării npm a rămas indisponibilă. `2.17.0` Modulul 10 documentează suprascrieri restrânse și reproductibile pentru instrumente opționale și dovezi GUI distincte; aceste rezultate nu certifică arborele CLI pristine folosit în altă parte.
CI, acoperirea actualizărilor și reproducerea
PR-ul
a adăugat validare nativă cu filtrare după căi, descoperirea manifestelor,

## dependențe pentru suitele comune și acoperirea Dependabot. Este îmbinat în

[Dovezi actuale găzduite la #1281][pr1281] La
commit-ul
`main`.

### , care include toate `main`

PR-urile de migrare și de parcurs pentru începători: `main` Execuția de validare a `5fea3b7f8d0919dd089a52c916daa0c89d44602c`exemplului
eveniment push; definiția fluxului de lucru

- a reușit: 29 din 29 de joburi [au trecut][main-ci] (Acestea includ jobul de selecție plus [28 de unități native de execuție
  6 Cargo, 8 Maven, 3 npm, 2 NuGet și 9 pip](.github/workflows/samples-ci.yml)) **. Niciunul nu a fost omis.
  Execuția**. CodeQL **a trecut toate cele**
  (șase)joburi de analiză: Rust,
- Actions, Python, JavaScript [TypeScript, Java][main-codeql] Kotlin și C **. GitHub a raportat** evenimentul său drept
  ; configurația efectivă cu setările implicite rămâne/NEVERIFICAT/consultați tabelul#cu setări
  O reexecutare locală la același commit a trecut `dynamic`regresiile infrastructurii
  **instantaneul anterior de mai jos înregistra 49** (. Raportul complet de selecție a descoperit din nou [intrări de directoare din ecosisteme](#historical-security-alert-snapshot-and-local-applicability)).
- care acoperă fișierele manifest și lock **50** urmărite
  (unități executabile și)elemente acoperite
  de o suită comună. **71** PR-urile ulterioare pentru parcursul începătorilor sunt în mare parte documentație, dar patru dintre ele/1329 și **99** au modificat și notebook-uri, cod sau teste, iar
  PR-ul **28** 1332 a modificat registrul de exemple. Aceste modificări sunt ulterioare dovezilor **43** din trackerul modulelor, colectate înainte de îmbinare; execuția găzduită reușită la
  le acoperă.

Acea execuție nu stabilește accesul la furnizori activi, comportamentul instrumentelor grafice sau
(#1323, #1325, #al tehnologiilor de asistare, confidențialitatea fișierelor cu tokenuri în Windows sau fiecare exemplu #1332) inline din documentație.
Modulele 00, 01 și 12 nu au unitate de execuție găzduită; dovezile lor sunt #verificările locale și inline anterioare înregistrate mai sus, nu matricea găzduită.
Dovezi istorice anterioare îmbinării `main` La instantaneul anterior al sursei integrate
candidații auditului inițial păstrează clasificări explicite.
s-au descoperit intrări de directoare din ecosisteme
care acoperă fișierele manifest
și lock urmărite.
unitățile native de execuție se acoperă pe ele însele și pe membrii

### suitei comune; niciuna dintre cele 71 de intrări nu este eliminată tacit.

regresiile infrastructurii au trecut, inclusiv verificarea acoperirii efective a YAML-ului Dependabot, (`a76d99d1…`):

- **77** clientul autonom
- **71** paginarea/rutarea helper-ului și căile urmărite **99** din soluții.
  Inventarul static regenerat a găsit
- **28** declarații de dependențe și **43** fișiere Python
  analizate sintactic. Analiza sintactică nu este execuție de program.
- **49** Numărătorile folosesc numitori diferiți și expliciți. O suită comună nu se repetă
  pentru fiecare proiect de producție. Nu toate exemplele inline din Markdown sunt executate de/fluxul de lucru; dovezile separate în patru limbaje ale modulului 01 nu trebuie/prezentate ca acoperire a matricei găzduite.
  Listele exacte de argumente pentru instalare
- compilare **72** și testare pentru fiecare unitate sunt păstrate în
  registrul de exemple **96** și explicate în

documentația runner-ului
. Comenzile lipsă, codurile de ieșire diferite de zero
și descoperirea goală a testelor duc la eșec, nu la omiterea testelor.
Comanda de mai sus creează un raport local de selecție; nu comiteți jurnalele generate

sau exporturile autentificate. Compilarea sintaxei Python nu este o compilare de pachet,/iar un selector reușit nu înseamnă o matrice reușită a aplicației./Execuția
[inițială de integrare](../../.github/samples.json) a eșuat din cauza unei căi incorecte către soluția modulului 04
[și a manifestelor anterioare lipsă pentru modulele 08](.github/scripts/README.md)și 10. Acestea din urmă au fost furnizate de
migrările lor. A doua execuție a confirmat defectul căii către soluție. Acesta a fost

```powershell
python -m unittest discover -s .github/scripts -p "test_*.py" -v
python .github/scripts/samples_ci.py --full --report sample-selection.json
python .github/scripts/samples_ci.py --run 03-GettingStarted/tests/python
```

corectat în PR-ul
1281, cu o regresie care eșuează înainte de corectare. A doua
execuție a trecut celelalte 28 de joburi, inclusiv înlocuirile pentru modulele 08

și 10. [Execuția][initial-ci] combinată, corectată, cu sursele
a validat revizia anterioară îmbinării/REUȘIT, au trecut 29 din 29 de joburi
Acestea au cuprins jobul de descoperire
și infrastructură, plus toate cele #28 de unități native de execuție
Niciun job nu era/în așteptare, anulat, eșuat sau omis când a fost citit rezultatul final. Omiterile documentate
ale cazurilor de testare, precum cel cu baza de date activă, rămân valabile; joburile reușite nu [stabilesc acoperirea integrării active sau fiecare exemplu inline din documentație.][final-ci] Istoricul integrării
`a76d99d1…`: **PR-urile modulelor au fost pregătite ca stive native și PR-uri independente, apoi îmbinate**. în
la 3 decembrie 2026. Ordinea anterioară a revizuirii este păstrată pentru **referință:**. Stivă nativă
apoi
Stivă nativă
, apoi

### Suita .NET a modulului 04 folosește helper-ul modulului 03.

Stivă nativă
apoi `main` PR-urile modulelor rămase au fost independente. Actualizările documentului istoric din rădăcină
sunt în

- ; acest raport și infrastructura CI sunt în **1287**: [#1278][pr1278] Bază stivei [#1284][pr1284].
- ordinea **1299**: [#1279][pr1279], [#1289][pr1289]capului [#1301][pr1301];
  au fost verificate înainte de înregistrare, iar condițiile exacte ulterioare au fost confirmate. Înregistrarea stivei nu a
- îmbinat **1300**: [#1277][pr1277] PR-urile, activat îmbinarea automată, închis alertele, rebazat ramurile altor proprietari sau modificat [#1290][pr1290].
- conținutul acestora.
  conținutul acestora [#1280][pr1280]conținutul acestora
  [#1281][pr1281].

Baza stivei/ordinea/capul/coada
au fost verificate înainte de înregistrare, iar condițiile exacte ulterioare au fost confirmate. Înregistrarea stivei nu a **îmbinat** în sine
PR-urile, activat îmbinarea automată, închis alertele, rebazat ramurile altor proprietari sau modificat
setărilor. Fuziunile ulterioare sunt consemnate în istoricul PR-urilor.

## Documentația și activitățile rămase pentru operatori

Referințele locale inițial confirmate ca lipsă și destinațiile retrase au fost
reparate sau eliminate prin PR-urile modulelor care le dețin. Linkurile de înlocuire au fost
cu acces restricționat/condiționale rămân
explicit neverificate. Dovezile lintului cu domeniu limitat nu reprezintă o afirmație că întregul depozit este curat
afirmație: constatările de formatare păstrate, în special liniile lungi din Modulele 01/02/04 și
unele materiale avansate, sunt dezvăluite în PR-urile individuale. O verificare completă a linkurilor Markdown înainte de fuziune a identificat
818 referințe locale **818 referințe locale** în **174
documente**. Dintre **449 de destinații externe**, **441** au răspuns cu succes; opt rămân
neverificate din cauza răspunsurilor refuzate/condiționale, a expirărilor conexiunii la rețea sau a două
pagini de navigare socială GitHub care au returnat HTTP 404 pentru utilizatorii anonimi. Ancorele, HTML-ul brut,
URL-urile de execuție și comportamentul interfeței UI după autentificare nu au fost certificate. O verificare separată, doar locală,
a documentelor în limba engleză la această actualizare (în afara `translations/` și
`translated_images/`) a găsit **1.520 de referințe locale la fișiere** în **175 de documente**
și nicio destinație cu adevărat lipsă; singurul element semnalat este un rezultat fals pozitiv pentru un bloc de cod
în `03-GettingStarted/10-advanced/README.md`. A folosit o metodă de
numărare diferită de cea pentru cifrele istorice de mai sus, așadar cele două seturi nu sunt
comparabile și nu a reverificat linkurile externe, care rămân **NEVERIFICATE**
în starea rezultată după fuziune.

Fiecare sursă Markdown în engleză modificată trebuie retradusă după revizuire. Fiecare
PR de modul și de parcurs pentru începători listează căile exacte ale surselor; cel restricționat
final `retranslation-paths.json` furnizează reuniunea pentru PR-urile de migrare. Această
actualizare modifică și `README.md`, `changelog.md` și `REMEDIATION_REPORT.md`.
Nu editați manual traducerile generate. La `main` commit `5fea3b7`, niciun commit nu
a modificat `translations/` din 2 decembrie 2026, așadar copiile traduse sunt în urma modificărilor fuzionate în engleză. Doar
este urmărit în `samples-ci.yml` este urmărit în
`.github/workflows/`; fluxul de lucru pentru traduceri care `AGENTS.md` face referire la
nu este prezent în acest checkout. Responsabilii trebuie să confirme procesul Co-op Translator întreținut, nu să presupună că regenerarea a avut loc.
nu este prezent în acest checkout. Responsabilii trebuie să confirme procesul Co-op Translator întreținut, nu să presupună că regenerarea a avut loc.

Acțiunile rămase necesită un responsabil autorizat sau un mediu aprobat:

1. Acum că PR-urile au fost fuzionate, rulați din nou toate exporturile paginate de alerte și scanările native actualizate ale recomandărilor de securitate,
   apoi comparați-le cu instantaneul istoric de mai sus.
   Nu considerați patch-urile fuzionate drept alerte închise. Reconciliați cele trei
   înregistrări învechite din baza de referință înainte de a respinge vreo alertă.
2. Confirmați scanarea secretelor, protecția la push, setările actualizărilor de securitate și
   acoperirea efectivă CodeQL. Pentru raportările sensibile, urmați MSRC.
3. Finalizați verificările live pentru emitent,/PKCE,/CIMD, baza de date,/RLS, model, cloud,/proxy, UI și
   implementare folosind resurse și acreditări aprobate. Nu considerați simulările
   sau fixture-urile loopback drept aceste integrări.
4. Examinați limitările SDK-urilor din amonte și dovezile scanerelor blocate și verificați
   întreaga suită de conformitate înainte de a declara conformitatea completă.
5. Regenerați traducerile prin procesul întreținut și confirmați că acesta
   a fost rulat, deoarece modificările fuzionate în engleză nu se reflectă încă.

**Concluzia:** modificările de migrare și de parcurs pentru începători au fost fuzionate în
`main`În `5fea3b7`validarea Sample găzduită, (29 din 29 de sarcini) și CodeQL,
(șase din șase analize) au fost executate cu succes; exemplele de instruire de primă parte au acum înlocuitori funcționali offline
iar lacunele rămase sunt consemnate. Starea actuală a filei Security nu a fost reverificată pentru acest raport: cele 182 de alerte deschise
din instantaneul istoric precedă fuziunile și nu reprezintă o cifră actuală.
din instantaneul istoric precedă fuziunile și nu reprezintă o cifră actuală.
Certificarea completă a implementării, a scanerelor și a protocoalelor nu este **stabilită.**.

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