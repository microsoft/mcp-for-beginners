# Jurnalul modificărilor: Programa MCP pentru începători

Acest document ține evidența tuturor modificărilor semnificative aduse (MCP) pentru programa pentru începători. Modificările sunt documentate în ordine cronologică inversă (cele mai recente modificări primele).

## 10 decembrie 2026

### Actualizarea instrumentelor, a exemplelor de modele și a dependențelor

- A fost adăugat un exercițiu opțional de [căutare de cod locală](./03-GettingStarted/02-client/solution/python/code-lookup/README.md)
  folosind un depozit temporar și un client și un server Python stdio. Acesta
  explică permisiunile proceselor, memoria cache locală și expunerea datelor modelului.
- Au fost actualizate instrucțiunile actuale pentru Inspector și comenzile executabile la versiunea corectată
  [Inspector 2.18.0](./03-GettingStarted/13-mcp-inspector/README.md).
  Versiunea anterioară 2.17.0 este afectată de o
  [avertizare din amonte](https://github.com/modelcontextprotocol/inspector/security/advisories/GHSA-2mr9-588x-f57x).
  Înregistrările istorice de validare păstrează versiunile pe care le-au testat.
- Exemplele de modele depreciate din configurația Foundry Toolbox au fost înlocuite
  și [din lecția despre generarea directă](./05-AdvancedTopics/mcp-sampling/README.md)
  cu `gpt-5.6-sol`. Exemplul de generare folosește parametrul de raționare al Responses API
  în locul temperaturii și explică limitele numărului de tokenuri de ieșire.
- Dependențele OpenAI, httpx2 și Azure Identity au fost actualizate în exemplele afectate.
  Acum, Modulul 10 verifică consistența fișierului lock și validează instalările cu `uv` și
  verificarea hash-urilor `pip` în CI.
- A fost fixată versiunea `httpx2` din Modulul 11 la `2.17.1`, compatibilă cu mediul său Python 3.13 documentat
  și a fost adăugat `aiohttp`, necesar pentru Azure Identity asincron.
- Au fost reparate [C# linkurile lecției despre client către exemplele oficiale de prompturi și resurse.](./03-GettingStarted/02-client/README.md)
  linkurile către exemplele oficiale de prompturi și resurse.

## 5 decembrie 2026

### Remedierea constatărilor privind pregătirea pentru lansare publică

- A fost actualizată suprascrierea imuabilă `cross-spawn` la versiunea 7.1.1 din amonte, iar fișierele npm lock afectate au fost actualizate pentru
  commitul și fișierele npm lock afectate au fost actualizate pentru
  [GHSA-w3gc-668g-rf8f](https://github.com/advisories/GHSA-w3gc-668g-rf8f).
  Aceasta înlocuiește măsura anterioară pentru versiunea 7.1.0, ca răspuns la avertizarea nou publicată;
  înregistrarea datată a migrării rămâne neschimbată.
- Proprietățile baggage neaprobate au fost eliminate înainte de redirecționarea cererilor către furnizor,
  iar utilizarea mai multor metode de autentificare a clientului a fost respinsă la ambele endpointuri locale de tokenuri.
  Cazurile de regresie Python și TypeScript acoperă remedierile.
- Șablonul Microsoft pentru raportarea problemelor de securitate a fost actualizat, iar variantele locale
  de mediu, rezultatele imbricate ale procesului de build și cache-urile pytest au fost ignorate, păstrându-se
  șabloanele de mediu.
- Trei fișiere generate pentru MCP Apps au fost eliminate din controlul surselor. Instrucțiunile exemplului
  construiesc acum pachetul UI înainte de pornire; buildul curat și testul de resurse bazat pe SDK regenerează
  fișierele de ieșire necesare.
- Rezumatele actuale de conformitate au fost corectate, iar dovezile README pentru CI-ul exemplului au fost actualizate
  la cea mai recentă execuție 37/37 de pe ramura principală, iar destinațiile a două insigne Watch
  și Star nefuncționale au fost înlocuite. Rezultatele auditurilor datate anterior rămân neschimbate.

### Finalizarea/porții de conformitate client-server

- A fost adăugat un driver Python bazat pe SDK, limitat la loopback, pentru toate cele 32 de scenarii obligatorii de client din amonte, fără un reper de eșec, păstrându-se înregistrările de trafic pentru fiecare scenariu.
  fără un reper de eșec, păstrându-se înregistrările de trafic pentru fiecare scenariu.
- A fost adăugat un client negativ care trebuie să eșueze la verificarea exactă a metadatelor lipsă.
  Testele runnerului resping dovezile lipsă, trecerile neașteptate și eșecurile fără legătură.
- A fost remediată memorarea în buffer a răspunsurilor la abonare de către gateway-ul Python canonic și au fost adăugate
  metadatele de identitate ale replicii. Patru verificări trec acum, reducând reperul de
  la 34 la 30; lacunele rămase sunt explicite și nu se pretinde conformitate completă.
- Remedierea ulterioară a originii loopback reduce reperul la 29 de verificări,
  fiecare etichetată `not implemented in lesson scope`. Setul separat de referință
  trece 37/din cele 37 de scenarii obligatorii de server, fără reper; rezultatul său
  nu certifică exemplul lecției despre coș.
- Au fost actualizate [documentația porții](./.github/conformance/README.md), testarea
  lecției, matricea de capabilități și raportul de implementare. Aceasta înlocuiește
  afirmația anterioară privind poarta exclusiv pentru server; rezultatele istorice rămân în istoricul Git.

### Păstrarea dovezilor datate de interoperabilitate la distanță

- Au fost adăugate [observații de trafic din Microsoft Learn](./03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md):
  o sondă de descoperire din iulie, refuzată, și o conexiune legacy separată și explicită
  care a negociat 2025-06-18 și a enumerat instrumentele. Fără apeluri la instrumente sau acreditări.
- Au fost adăugate un observator opțional și cinci teste offline care resping retrogradarea silențioasă,
  diferențiază erorile de autorizare și împiedică descrierea unui catalog legacy drept
  dovadă din iulie. CI-ul exemplului le execută din nou și atunci când se modifică o captură.
- Matricea de capabilități și raportul de implementare au fost actualizate, păstrându-se
  avertismentele privind endpointul găzduit Foundry și observația din 3 decembrie.

## 4 decembrie 2026

### Închiderea lacunelor de producție din documentul de decizie

- Au fost adăugate laboratoare practice, fiecare cu fixture-uri locale și teste negative:
  - [Sarcini durabile](./05-AdvancedTopics/mcp-tasks/README.md): cu activare opțională,
    handle-uri persistente, `tasks/update` intrare, intenția de anulare și un
    apelant diferit căruia i se refuză accesul.
  - [Politica gateway-ului](./05-AdvancedTopics/mcp-gateway-policy/README.md):
    rutare și `Mcp-Param-*` antete verificate în raport cu corpul, sporirea nivelului de autorizare pentru domeniul de aplicare,
    și context de trasare W3C.
  - [Opțiunea de autentificare pentru întreprinderi](./05-AdvancedTopics/mcp-enterprise-auth/README.md):
    delegarea utilizatorului, acreditările clientului și schimbul EMA ID-JAG, cu
    trei audiențe distincte.
  - [Descoperirea nu înseamnă încredere](./06-CommunityContributions/discover-vs-trust/README.md):
    validare locală `server.json` , extensii Beta etichetate după etapă și o
    opțiune Skills care compară o competență de încredere cu una modificată.
  - [Migrarea unui partener din noiembrie](./03-GettingStarted/20-migrate-legacy-peer/README.md):
    urme vechi și noi, eșec la retrogradarea silențioasă și un card de migrare
    pentru fiecare limbaj. Soluțiile Python, TypeScript, C#, Rust și Java folosesc aceiași parteneri fixați, fiecare cu propriul SDK, și demonstrează
    că o eroare de permisiune nu selectează niciodată revizia mai veche.
    că o eroare de permisiune nu selectează niciodată revizia mai veche.
  - [Două replici reale](./11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md)
    și [proiectarea instrumentelor](./08-BestPractices/tool-design/README.md).
- Lecțiile existente au fost extinse:
  - 3.18 include un flux de consimțământ în modul URL.
  - 3.19 include deduplicare la nivel de aplicație și un înregistrator de trafic.
  - 5.4 pune acum în prim-plan argumentele explicite, URI-urile resurselor și autorizarea.
  - 5.6 a fost redenumită „Apelarea directă a unui model”.
  - Formulările despre ciclul de viață din 3.2 și 3.13 nu mai afirmă că prima
    cerere este întotdeauna aceeași.
- Lecția de bază fără stare a fost portată în Java și Rust, iar lecția cu mai multe dus-întors
  în Java. Toate cele cinci limbaje redau acum o transcriere comună de trafic în
  CI-ul exemplului.
- S-a constatat că `serveStdio` din TypeScript SDK 2.4.0 încetează să verifice protocolul
  versiunii după prima cerere modernă. Exemplul de bază fără stare în TypeScript
  adaugă o verificare etichetată pentru fiecare cerere, care returnează `-32022`, iar
  [cardul de migrare TypeScript](./03-GettingStarted/20-migrate-legacy-peer/cards/typescript.md)
  explică de ce.
- Exemplele și testele C au fost actualizate# de la `ModelContextProtocol` 2.4.0 la 2.4.1.
- A fost adăugat un flux de lucru de conformitate din amonte, fixat la
  `@modelcontextprotocol/conformance@0.2.0-alpha.12`. Acesta rulează serverul lecției 3.17
  față de un reper înregistrat de eșecuri cunoscute, cere unui server fixture
  să treacă toate scenariile obligatorii și cere unui server defectat intenționat
  să eșueze la verificările versiunii.
- A fost actualizat `AGENTS.md`: domeniul de aplicare 00–12, matricea SDK datată și
  distincția dintre Inspector, restaurarea pachetelor și rezultatele de conformitate.
- Au fost adăugate portări TypeScript pentru
  [laboratorul despre caching](./04-PracticalImplementation/caching/typescript/README.md),
  laboratorul despre [politica gateway-ului](./05-AdvancedTopics/mcp-gateway-policy/README.md),
  și nucleul opțiunii de autentificare pentru
  [întreprinderi](./05-AdvancedTopics/mcp-enterprise-auth/solution/typescript/README.md).
  Fiecare rulează în CI-ul exemplului.
- Au fost adăugate urme capturate pentru [transmiterea în flux în timp real](./05-AdvancedTopics/mcp-realtimestreaming/README.md)
  și [modulele auxiliare pentru fiabilitate](./08-BestPractices/reliability-sidecars/README.md):
  „întreabă din nou mai târziu”, „anunță-mă când se schimbă catalogul” și „spune-mi cum decurge această
  cerere”, prezentate alăturat, fiecare cu câte o urmă de eșec.
- A fost adăugată o [matrice de capabilități](./03-GettingStarted/20-migrate-legacy-peer/capability-matrix.md)
  care precizează dovezile sau motivul NEVERIFICAT pentru fiecare celulă de limbaj.

### Adăugarea laboratoarelor despre abonamente și caching

- A fost adăugată [lecția 3.19](./03-GettingStarted/19-subscriptions/README.md) în
  Python: un flux `subscriptions/listen` cu un filtru de resurse, filtrul confirmat și ID-ul abonamentului, eliminarea din cache la
  închiderea controlată a serverului și reluarea ascultării cu o nouă preluare, deoarece evenimentele omise `ResourceUpdated`,
  nu sunt redate. Opt teste SDK rulează în CI, inclusiv EOF abrupt al transportului, o conexiune nouă, reconcilierea memoriei cache învechite și actualizările de după recuperare.
  nu sunt redate. Opt teste SDK rulează în CI, inclusiv EOF abrupt al transportului, o conexiune nouă, reconcilierea memoriei cache învechite și actualizările de după recuperare.
  nu sunt redate. Opt teste SDK rulează în CI, inclusiv EOF abrupt al transportului, o conexiune nouă, reconcilierea memoriei cache învechite și actualizările de după recuperare.
- A fost adăugat [laboratorul despre caching](./04-PracticalImplementation/caching/README.md) în
  modulul 4: `ttlMs` și `cacheScope` indicații, `use`/`refresh`/`bypass` moduri de caching, eliminarea cursorilor învechiți și depozite partajate partiționate. Partițiile private
  ale cache-ului includ acreditarea validată și contextul de autorizare efectiv,
  nu doar un ID de utilizator. Testele de regresie acoperă domenii de autorizare restrânse, rotirea tokenurilor,
  modificările de politică și schimbările de tenant pentru același subiect.
  modificările de politică și schimbările de tenant pentru același subiect.
- A fost corectat jurnalul de mesaje din Inspector (un exemplu care începe cu descoperirea, nu o
  negociere obligatorie), precum și lecția despre client, notele despre `ping` și descoperire, cerințele lecției despre
  securitate `_meta` și elementele de consolidare OAuth, precum și formularea ghidului din 2026-07-28 despre recuperarea abonamentelor și etapele extensiilor.
  și elementele de consolidare OAuth, precum și formularea ghidului din 2026-07-28 despre recuperarea abonamentelor și etapele extensiilor.
  Cele mai bune practici enumeră acum tipul de rezultat `task` din extensia Tasks.

### Redirecționarea cererilor fragmentate prin noul gateway

- A fost remediată problema din gateway-ul TypeScript al lecției 3.17, care returna HTTP 500 pentru cereri fragmentate valide,
  prin eliminarea antetului transfer-encoding de la cererea primită înainte de redirecționarea
  corpului său stocat în buffer. Testele între replici trimit acum cereri fragmentate direct
  prin gateway-ul fiecărui limbaj, fără înregistratorul de teste.

### Corectarea dependenței care pornește procese în exemplele noi

- Dependența tranzitivă a ambelor exemple TypeScript noi a fost fixată `cross-spawn` la
  commitul verificat al versiunii 7.1.0 din amonte, în concordanță cu exemplele existente.
  Aceasta remediază [injectarea comenzilor în fișiere batch Windows](https://github.com/advisories/GHSA-ghv9-86vm-4v8m)
  și [injectarea argumentelor în Windows](https://github.com/advisories/GHSA-m6qr-m48x-3xhh)
  fără a modifica versiunile fixate ale MCP SDK.

### Adăugarea exemplelor de solicitare cu mai multe dus-întors

- A fost adăugată [lecția 3.18](./03-GettingStarted/18-multi-round-trip/README.md) în
  Python, TypeScript și C#: alegerea unui stil neconfidențial, cu decizii explicite ale utilizatorului,
  stare protejată, ID-uri noi pentru reîncercări și redarea exactă a stării.
- Au fost adăugate verificări pentru capabilități, acceptare,/refuz,/anulare, intrare malformată, manipulare neautorizată și expirare,
  legarea argumentelor la apelant/și redarea cererilor, împotriva unor servere și clienți SDK reali. Previzualizarea este doar pentru citire; protejarea stării nu impune utilizarea o singură dată.
  și redarea cererilor, împotriva unor servere și clienți SDK reali. Previzualizarea este doar pentru citire; protejarea stării nu impune utilizarea o singură dată.
- Lecțiile noi despre solicitare și context explicit au fost legate din
  [nota despre înlocuirea Sampling](./03-GettingStarted/14-sampling/README.md).
  Exemplele care folosesc direct furnizorul rămân înlocuitorul recomandat pentru generare.

### Adăugarea exemplelor moderne fără stare

- A fost adăugată [lecția 3.17](./03-GettingStarted/17-stateless-core/README.md) în Python,
  TypeScript și C#: descoperire reală, metadate independente pentru cereri, handle-uri de coș explicite și legate de apelant, documente permise și doi ascultători SDK
  în spatele unui gateway cu distribuție round-robin.
  în spatele unui gateway cu distribuție round-robin.
- Au fost adăugate teste de trafic și de client SDK pentru continuarea între replici, proprietate,
  consistența antetelor, erorile de versiune și indiciile private pentru cache. Exemplul folosește
  identități didactice loopback și stocare partajată în proces, nu autentificare
  pentru producție sau persistență distribuită.

### Corectarea dependențelor dotenv vulnerabile

- Soluțiile Python pentru clientul de model și autentificarea cu domeniu de aplicare au fost actualizate de la
  `python-dotenv==1.2.1` la `1.2.2`, prima versiune corectată pentru
  [CVE-2026-28684](https://github.com/advisories/GHSA-mf9w-mj56-hr94).
  Avertizarea privește urmărirea legăturilor simbolice în timpul `.env` rescrierii; aceste
  exemple încarcă fișiere de mediu, nu apelează API-urile de scriere afectate.
- Celelalte două alerte dotenv se refereau la manifeste ale lecției 3.14, șterse în
  stratul de eliminare. GitHub raportează acum alertele 1602/și 1603 ca remediate după ce eliminările
  au ajuns în ramura implicită; acestea nu au fost închise manual.

### Eliminarea exemplelor MCP autonome nevalide

- A fost eliminată listarea orfană a clientului Rust: ciclul său de viață legacy și calea către un frate inexistent
  sunt înlocuite de clientul Rust modern
  [care poate fi rulat](./03-GettingStarted/02-client/solution/rust/README.md).
- Au fost eliminate codul autonom Sampling din lecția 3.14, tema de produs și
  comparația duplicată cu furnizorul direct. Sampling rămâne depreciat chiar
  și în MRTR; [ce a înlocuit acest conținut](./03-GettingStarted/14-sampling/README.md)
  trimite la clienți care folosesc direct furnizorul, generarea directă și solicitarea actuală.
- Navigarea și apartenența la suita de exemple au fost actualizate. Integritatea continuării,
  expirarea, legarea de apelant/și verificările de replay rămân într-un
  fixture de testare exclusiv pentru elicitation; nu este necesar niciun payload Sampling depreciat.
- A fost păstrată lecția [despre ce s-a schimbat](./01-CoreConcepts/mcp-2026-07-28.md),
  din modulul 05 privind contextul explicit și generarea directă, precum și intrările istorice
  de mai jos. Versiunile SDK nu s-au schimbat și nu a fost adăugat niciun exemplu nou în curriculum.
- Fișierele de traducere nu au fost editate. Eliminările exacte, linkurile de înlocuire,
  limitele validării și sursele pentru regenerare sunt consemnate în
  [registrul de migrare](./working/mcp-2026-07-28-migration.md#removal-ledger).

### Auditul migrației exemplelor MCP din 2026-07-28

Un audit al fiecărui exemplu în raport cu [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28)
a constatat că depozitul utiliza deja SDK-urile țintă, așadar migrarea este restrânsă. Inventarul
complet și rezultatele sunt în
[documentul/mcp-2026-07-28-migration.md](./working/mcp-2026-07-28-migration.md).

- **Serverul pentru laboratoarele cu baze de date (`11-MCPServerHandsOnLabs/solution`)** nu mai apelează
  funcția ajutătoare depreciată de jurnalizare a protocolului din SDK. Instrumentul de raportare jurnalizează un număr de rânduri anonimizat la stderr prin modulul Python
  modulului Python `logging` deoarece capabilitatea Logging
  este depreciată în specificația 2026-07-28. Testele wire și textul laboratorului în limba engleză
  au fost actualizate în consecință, iar suita trece acum cu avertismentele de depreciere
  tratate ca erori.
- **Serverul TypeScript stdio (`03-GettingStarted/05-stdio-server/solution/typescript`)**
  descrierea pachetului menționează acum specificația 2026-07-28 în loc de 2025-11-25.
  Codul folosea deja punctul de intrare `serveStdio` modern.
- Versiunile SDK nu s-au schimbat; versiunile fixate existente corespund deja țintelor actuale.

## 3 decembrie 2026

Intrările pentru această dată sunt enumerate de la cea mai nouă la cea mai veche.

### Acoperirea Microsoft Foundry Toolbox (fazele 1–3)

Fuzionate pe 3 decembrie 2026 ca trei PR-uri suprapuse:
[#1335](https://github.com/microsoft/mcp-for-beginners/pull/1335) (faza 1),
[#1336](https://github.com/microsoft/mcp-for-beginners/pull/1336) (faza 2) și
[#1337](https://github.com/microsoft/mcp-for-beginners/pull/1337) (faza 3),
fiecare construindu-se pe cea anterioară.

- **Au fost explicate diferențele dintre Foundry Toolkit, Toolbox și puntea MCP** în lecția 3.7 și în
  lecția 5.13. Au fost adăugate intrări de glosar cu legături reciproce pentru Foundry Toolkit, Foundry
  Toolbox și puntea MCP, ducând
  [glosarul](./00-Introduction/glossary.md) la 45 de termeni (#1335).
- **A fost adăugată lecția opțională 3.16,
  [Ce este Foundry Toolbox?](./03-GettingStarted/16-foundry-toolbox/README.md)**,
  marcată ca *Opțională – necesită cloud*. Aceasta enumeră instrumentele unui toolbox folosind MCP
  Inspector și un client Python, explică faptul că `require_approval=always`
  nu blochează un apel la endpoint și include pașii de curățare. Testele offline
  se află în `03-GettingStarted/tests/python/test_toolbox.py`; rulările live
  împotriva unui toolbox real nu au fost efectuate (#1336).
- **A fost adăugată lecția opțională 5.18,
  [Agent găzduit cu Foundry Toolbox](./05-AdvancedTopics/mcp-foundry-toolbox/README.md)**,
  marcată ca *Opțională – necesită cloud*, doar cu exemple Python și .NET. Un
  apelant cere utilizatorului aprobarea înainte de orice instrument care o necesită și refuză apelul dacă nu există nimeni care să poată răspunde. Lecția tratează și fixarea versiunilor, căutarea instrumentelor și
  autentificarea în numele utilizatorului, etichetează funcționalitățile Preview și include
  pașii de curățare. Testele offline de aprobare rulează în CI
  — (pytest pentru Python și un
  runner de smoke test .NET); rulările live împotriva unui toolbox real nu au fost efectuate
  (#1337).
- **Ambele lecții au fost listate ca *Opțională – necesită cloud*** în README-ul principal,
  ghidul de studiu și listele de lecții din modulele 03 și 05. Fiecare listare
  precizează că lecția necesită resurse Azure (cu plată). Registrul de validare a exemplelor
  (`.github/samples.json`) include acum exemplul Python din lecția 3.16 și
  proiectele .NET din lecția 5.18, iar Dependabot verifică pachetele NuGet din
  `05-AdvancedTopics`.
- **Validarea ramurii principale:** La `main` commitul `8c13e61`, rularea de
  [validare a exemplelor](https://github.com/microsoft/mcp-for-beginners/actions/runs/47199705659)
  a trecut toate cele 31 de joburi (un job de selecție și 30 de joburi pentru proiectele cu exemple). Acestea
  includ testele Python din modulul 03, care acoperă lecția 3.16, și joburile Python și .NET din lecția 5.18. Rularea
  de
  [CodeQL](https://github.com/microsoft/mcp-for-beginners/actions/runs/47199704093)
  a trecut toate cele șase analize de limbaje. Rulările de validare a exemplelor pentru cele două commituri de fuziune anterioare
  au fost anulate deoarece fluxul de lucru anulează o rulare aflată în curs când sosește o nouă
  împingere. Testele exemplelor rulează offline; niciunul nu a folosit un toolbox live, resurse Azure sau un model implementat.
  Compatibilitatea Toolbox cu MCP
- nu a fost testată în acest `2026-07-28` curs. Problema de urmărire,
  a fost
  [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334)închisă cu o notă că validarea este urmărită în continuare împreună cu echipa Toolbox. Aici nu este consemnat niciun rezultat al unui test de compatibilitate.
  Modificările sursei în limba engleză necesită retraducere automată, inclusiv noua
  lecție și fișierele README ale exemplelor. Traducerile generate și imaginile traduse
- nu au fost editate.
  Parcursul de învățare pentru începători și starea actuală
  Fuzionat în PR-uri

### până la

, câte un [#1318](https://github.com/microsoft/mcp-for-beginners/pull/1318)
PR pentru fiecare domeniu. Acestea au vizat în principal documentația, dar patru PR-uri au modificat și [#1332](https://github.com/microsoft/mcp-for-beginners/pull/1332)cod, notebookuri sau teste
enumerate mai jos
S-a reorientat README-ul principal (spre un ghid de pornire rapidă, obiective de învățare, un parcurs de învățare în cinci etape,).

- **estimări de nivel și durată și cunoștințe preliminare esențiale.** Materialele despre starea de mentenanță au fost scoase din textul destinat cursanților și incluse în acest
  jurnal de modificări și în
  raportul de remediere
  A fost adăugat un glosar [cu 42 de termeni esențiali în](./REMEDIATION_REPORT.md).
- **și a fost actualizat** ghidul
  [`00-Introduction/glossary.md`](./00-Introduction/glossary.md) de studiu
  cu trasee de învățare, inclusiv un [traseu accelerat](./study_guide.md) 00, 01, 03.01, 03.02, 03.13, apoi 02
  cu estimări de durată. (Toate cele 13 module au fost revizuite) pentru începători, cu obiective,
- **cerințe preliminare și pași următori mai clari. PR-ul fiecărui modul enumeră sursele în limba engleză (00-12)** modificate.
  Codul și testele au fost modificate odată cu lecțiile
  Apelurile de instrumente sugerate de model necesită acum aprobare în soluțiile clientului LLM
- **pentru toate cele cinci limbaje, iar lecția MCP Apps etichetează controalele:**
  - Soluția TypeScript simple-auth gestionează fișierele cu tokenuri într-un modul dedicat
    și include teste pentru tokenuri
    (#1332).
  - A fost adăugat un test pentru calculatorul Python
    și un test pentru documentul laboratorului cu baze de date (#1332).
  - Au fost revizuite două notebookuri din modulul 05
    (`03-GettingStarted/samples/python/test_calculator.py`, #1325) și au fost actualizate registrul de validare a exemplelor
    și testele acestuia
    (`11-MCPServerHandsOnLabs/solution/tests/test_documents.py`, #1329).
  - Validarea ramurii principale (#1323) La
    commitul (`.github/samples.json`) , rularea de (#1332).
- **validare a exemplelor:** a trecut toate cele 29 de joburi `main` un job de selecție și 28 de joburi pentru proiectele cu exemple `5fea3b7`, iar rularea
  [CodeQL](https://github.com/microsoft/mcp-for-beginners/actions/runs/47148374840)
  a trecut toate cele șase analize de limbaje. Aceste numărători acoperă doar fluxurile de lucru respective. (Ele nu dovedesc că fiecare fragment de cod din lecții rulează și nu acoperă furnizori live, instrumente grafice sau tehnologii asistive, confidențialitatea fișierelor cu tokenuri în Windows)sau închiderea vreunei alerte de securitate.
  [Modificările sursei în limba engleză necesită retraducere automată. Nu au fost integrate modificări ale traducerilor](https://github.com/microsoft/mcp-for-beginners/actions/runs/47148371357)
  începând cu 2 decembrie, așadar copiile traduse pot să nu reflecte aceste
  actualizări. Traducerile generate și imaginile traduse nu au fost editate.
  Migrarea MCP 2026-07-28, acoperirea CI și actualizările dependențelor
  Fuzionat pe 3 decembrie 2026 în PR-uri
- până la
  Migrarea lecțiilor și exemplelor de primă parte din modulele 00-12
  la MCP

### : cereri fără stare,

metadate de cerere,
[#1277](https://github.com/microsoft/mcp-for-beginners/pull/1277) și îndrumările revizuite privind autorizarea și securitatea. PR-uri
[#1302](https://github.com/microsoft/mcp-for-beginners/pull/1302).

- **pentru module:** , și
  `2026-07-28`Exemplele învechite sau neacceptate au fost înlocuite `server/discover`API-uri inventate, canale secundare
  `resultType`vechi și afirmații nesusținute despre statistici și conformitate
  cu exemple actuale, executabile. [#1293](https://github.com/microsoft/mcp-for-beginners/pull/1293) (00),
  [#1302](https://github.com/microsoft/mcp-for-beginners/pull/1302) (01),
  [#1284](https://github.com/microsoft/mcp-for-beginners/pull/1284) (02),
  [#1289](https://github.com/microsoft/mcp-for-beginners/pull/1289) (03),
  [#1301](https://github.com/microsoft/mcp-for-beginners/pull/1301) (04),
  [#1285](https://github.com/microsoft/mcp-for-beginners/pull/1285) (05),
  [#1296](https://github.com/microsoft/mcp-for-beginners/pull/1296) (06),
  [#1298](https://github.com/microsoft/mcp-for-beginners/pull/1298) (07),
  [#1297](https://github.com/microsoft/mcp-for-beginners/pull/1297) (08),
  [#1286](https://github.com/microsoft/mcp-for-beginners/pull/1286) (09),
  [#1290](https://github.com/microsoft/mcp-for-beginners/pull/1290) (10),
  [#1283](https://github.com/microsoft/mcp-for-beginners/pull/1283) (11)Au fost fuzionate actualizările dependențelor la nivel de module
  [#1288](https://github.com/microsoft/mcp-for-beginners/pull/1288) (12).
- **pentru modulele 02, 03, 04 și** (, și
  . Migrarea completă a modulului 04 din) 1301 înlocuiește actualizarea minimă
  1282.
- **Au fost adăugate validarea exemplelor și acoperirea actualizărilor** în
  10 ([#1278](https://github.com/microsoft/mcp-for-beginners/pull/1278),
  [#1279](https://github.com/microsoft/mcp-for-beginners/pull/1279),
  [#1282](https://github.com/microsoft/mcp-for-beginners/pull/1282)PR
  [#1277](https://github.com/microsoft/mcp-for-beginners/pull/1277)): un registru de exemple, validare nativă filtrată după căi, descoperirea manifestelor și acoperirea Dependabot. A fost adăugat și
  raportul de remediere #Lipsa comenzilor, codurile de ieșire diferite de zero și absența testelor descoperite produc eșec, nu sunt omise. #Au fost fuzionate actualizările documentelor istorice
- **în** PR
  [Au fost fuzionate actualizările obișnuite ale dependențelor #1281](https://github.com/microsoft/mcp-for-beginners/pull/1281)2.1.0 în
  exemplul de autentificare CIMD
  DCR [, Spring Boot starter parent 4.2.0](./REMEDIATION_REPORT.md).
  și pydantic, httpx și python-dotenv
  1314 până la
- **Patch-urile fuzionate nu dovedesc că alertele de securitate GitHub au fost închise.** Mentenanții ar trebui să confirme starea alertelor, scanarea secretelor și setările CodeQL efective, cu acces autorizat la fila Security. Detaliile nu sunt incluse în acest
  [fișier public. #1280](https://github.com/microsoft/mcp-for-beginners/pull/1280).
- **Linia de bază istorică și navigarea remedierilor:** `@modelcontextprotocol/node` Raportul de
  audit/a fost marcat drept (#1304)linie de bază istorică din 2 decembrie (#1313),
  fără rescrierea numărătorilor sau rezultatelor inițiale ale exemplelor. (#A fost adăugat un link către #1317).
- raportul de remediere
  pentru
  modificările ulterioare, acoperirea actuală a verificărilor și obstacolele rămase. Acest document însoțitor a fost fuzionat în
  PR-ul

### Clarificate responsabilitățile gazdei, clientului, serverului și modelului în README-ul principal și în ghidul de studiu. Numai versiunile SDK nu dovedesc conformitatea.

- A fost consemnată ca istorică imaginea instantanee paginată a alertelor Dependabot de la începutul zilei de 3 decembrie [cu înregistrările returnate, dintre care una era deja remediată](./AUDIT_REPORT.md) și nu ca stare actuală a alertelor. Patch-urile deschise nu înseamnă închideri efective; scanarea secretelor și setările de securitate inaccesibile rămân neverificate.
  2 decembrie 2026
- Auditul validării și clarificările protocolului [A fost adăugat un](./REMEDIATION_REPORT.md) raport de audit
  datat, cu o
  linie de bază bazată pe surse oficiale, un inventar al exemplelor, rezultatele observate ale comenzilor, lacunele de acoperire și
  [activități ulterioare prioritizate. Acesta este un audit parțial, nu o atestare de securitate #1281](https://github.com/microsoft/mcp-for-beginners/pull/1281).
- și nici o afirmație că fiecare exemplu funcționează.
  A fost corectat exemplul
- MRTR; au fost impuse câmpurile pentru rezultat și cache, (185
  eliminările de transport, cerințele de descoperire și verificările emitentului răspunsului de autorizare.) Au fost clarificate protecția integrității și legarea de apelant pentru starea reflectată în răspuns.
  Au fost diferențiate exemplele SDK vechi, păstrate în mod intenționat, de
  disponibilitatea SDK-urilor actuale și au fost corectate etichetele Tasks și SSE din ghidul de studiu.

## 12 decembrie 2026

### Auditul validării și clarificările protocolului

- A fost adăugat un [raport de audit](./AUDIT_REPORT.md) datat, cu o
  linie de bază bazată pe surse oficiale, un inventar al exemplelor, rezultatele observate ale comenzilor, lacunele de acoperire și
  activități ulterioare prioritizate. Acesta este un audit parțial, nu o atestare de securitate
  și nici o afirmație că fiecare exemplu funcționează.
- A fost corectat exemplul `2026-07-28` MRTR, au fost impuse câmpurile pentru rezultat și cache,
  eliminările de transport, cerințele de descoperire și verificările emitentului răspunsului de autorizare.
  Au fost clarificate protecția integrității și legarea de apelant pentru starea reflectată în răspuns.
- Au fost diferențiate exemplele SDK vechi, păstrate în mod intenționat, de disponibilitatea SDK-urilor actuale
  și au fost corectate etichetele Tasks și SSE din ghidul de studiu.
- Au fost pregătite remedieri separate pentru dependențe și calculatoare, cu domeniu limitat la module; starea verificării
  și a integrării este consemnată în raportul de audit și, pentru migrarea
  ulterioară, în raportul de [remediere](./REMEDIATION_REPORT.md).
- Integrate tot pe 2 decembrie: clientul Python respectă acum paginarea catalogului de instrumente
  pentru ([#1270](https://github.com/microsoft/mcp-for-beginners/pull/1270)),
  legăturile defecte către resursele de securitate avansată au fost reparate
  ([#1271](https://github.com/microsoft/mcp-for-beginners/pull/1271)), exemplele Python
  au fost aliniate cu versiunile acceptate ale MCP SDK
  ([#1272](https://github.com/microsoft/mcp-for-beginners/pull/1272)), iar
  au fost integrate actualizări obișnuite ale dependențelor (#1257 până la #1269 și #1273 până la
  #1276).
- Modificările sursei în limba engleză necesită retraducere automată. Traducerile generate
  și imaginile traduse nu au fost modificate.

## 9 septembrie 2026

### Alinierea finală la specificația MCP 2026-07-28

Programa în limba engleză a fost actualizată de la orientările pentru versiunea-candidat și `2025-11-25`
versiunea de referință la specificația MCP `2026-07-28` finală.

- **Au fost actualizate**: referințele la versiunea actuală, legăturile către specificații, recomandările privind cererile fără stare,
  antetele cererilor, `server/discover`antetele Streamable HTTP și ciclul de viață al extensiei Tasks în 38 de fișiere de documentație în limba engleză.
  în toate cele 38 de fișiere de documentație în limba engleză.
- **S-a corectat**: Elicitation utilizează acum `elicitation/create`, Sampling utilizează
  `sampling/createMessage`, iar `InputRequiredResult.resultType` utilizează
  `"input_required"`.
- **Înlocuită**: Lecția inexactă despre starea conversației Root Context cu o
  lecție Roots conformă cu protocolul, care acoperă indiciile informaționale despre sistemul de fișiere,
  fluxul actual cu mai multe schimburi și dus-întors, limitele de securitate și opțiunile de migrare.
- **S-a clarificat că**: Roots, Sampling, Logging și Dynamic Client Registration sunt
  depășite în `2026-07-28`, fiind documentate înlocuirile recomandate și cea mai apropiată
  dată de eliminare.
- **Etichetate**: Exemplele care încă depind de MCP `2025-11-25`, HTTP+SSE,
  strângeri de mână pentru inițializare sau sesiuni de protocol sunt păstrate ca exemple de
  compatibilitate cu versiuni vechi, nu sunt prezentate drept implementări actuale.
- **Recomandări de securitate**: Ghidurile de securitate independente au fost actualizate pentru a utiliza
  autorizarea per cerere și identificatori expliciți ai stării aplicației, în locul
  ID-urilor de sesiune de protocol eliminate. Documentele Client ID Metadata sunt acum
  metoda de înregistrare preferată, iar DCR este documentată doar ca opțiune de compatibilitate.
- **Materiale suplimentare**: Au fost actualizate ghidul de studiu, lista de verificare pentru colaboratori,
  studiul de caz Publora și studiul de caz APIM. Ghidul APIM recomandă acum
  punctul său final Streamable HTTP actual `/mcp` în locul celui depășit `/sse`.
- **Legături canonice**: URL-urile retrase și cele pentru versiunile preliminare din sursa Markdown în limba engleză au fost înlocuite cu legături
  cu versiuni explicite, păstrând `2026-07-28` legăturile explicite
  către versiunile vechi acolo unde un exemplu folosește în continuare instrumente mai vechi.
- **Nume de fișiere stabile**: Ghidul pentru specificația finală și două ghiduri de securitate au fost redenumite pentru a elimina sufixele pentru versiunea-candidat și pentru an, apoi toate legăturile
  din limba engleză au fost actualizate
  către căile stabile.
- **Exemplu nou de autorizare**: A fost adăugat un server de resurse
  [MCP în TypeScript `2026-07-28` testat](./02-Security/samples/cimd-dcr-auth/README.md)
  care compară Documentele Client ID Metadata preferate cu opțiunea de rezervă Dynamic Client Registration, care este depășită.
  Exemplul include descoperirea RFC 9728, validarea JWKS, domenii de acces per instrument, douăsprezece teste și un ghid de configurare Auth0.
  și un ghid de configurare Auth0.
- **Domeniul traducerii**: Au fost modificate doar fișierele sursă în limba engleză; traducerile generate
  și imaginile traduse rămân neschimbate, deoarece sunt traduse automat.

## 29 iulie 2026

### Material însoțitor nou pentru Modulul 08: sidecar-uri de fiabilitate și reîncercări sigure

A fost adăugată o lecție însoțitoare, independentă de furnizor, pentru instrumentele MCP care produc efecte în lumea reală,
aliniată cu specificația finală `2026-07-28` .

- **Nou**: Lecția însoțitoare despre [sidecar-ul de fiabilitate][reliability-sidecar]
  folosește o singură poveste despre un tichet de asistență, două diagrame Mermaid și un flux decizional privind reîncercările
  pentru a explica cheile stabile ale operațiunilor, acceptarea atomică a duplicatelor,
  reconcilierea, dovezile și limitele extensiei Tasks.
- **Nou**: Un exercițiu de injectare a defecțiunilor, bazat pe biblioteca standard Python și SQLite,
  utilizează depozite separate pentru operațiuni și tichete, pentru a demonstra pierderea unui răspuns
  după confirmarea unui efect extern. Șase teste deterministe acoperă duplicarea naivă,
  recuperarea controlată după repornire, conflictele între payload-uri, rezultatele memorate în cache,
  revendicările active și acceptarea simultană a duplicatelor.
- **Actualizat**: Modulul 08 trimite acum la lecția însoțitoare, identifică modelul
  final `2026-07-28` de cereri fără stare, distinge observabilitatea OpenTelemetry
  de funcționalitatea de logging MCP depășită și limitează exemplul generic de
  reîncercare la operațiunile doar pentru citire.
- **Opțional**: Lecția corelează conceptele portabile cu o singură implementare a comunității, identificată prin etichetă,
  fără a include serviciul găzduit sau un apel de rețea
  în exercițiu.

[reliability-sidecar]: ./08-BestPractices/reliability-sidecars/README.md

## 2 iulie 2026

### Lecție nouă: versiunea-candidat a specificației MCP 2026-07-28

A fost adăugată o prezentare a viitoarei `2026-07-28` versiuni-candidat a specificației MCP (anunțate la 21 mai 2026; lansarea finală este programată pentru 28 iulie 2026), rezumată pe baza [articolului oficial de anunț](https://blog.modelcontextprotocol.io/posts/2026-07-28-release-candidate/). Versiunea de referință a programei rămâne **Specificația MCP 2025-11-25** până la lansarea noii versiuni, astfel încât această prezentare oferă recomandări pentru viitor, fără a rescrie lecțiile existente.

- **Nou**: [01-CoreConcepts/mcp-2026-07-28.md](./01-CoreConcepts/mcp-2026-07-28.md) — o lecție completă despre nucleul protocolului fără stare (eliminarea `initialize` strângerii de mână și `Mcp-Session-Id`), noile `Mcp-Method`/`Mcp-Name` antete de rutare, `ttlMs`/`cacheScope` metadatele de cache, W3C Trace Context în `_meta`, cadrul formal Extensions (MCP Apps și noua extensie Tasks), șase SEP-uri pentru consolidarea autorizării, deprecierea Roots/Sampling/Logging și trecerea la JSON Schema 2020-12 complet pentru schemele instrumentelor.
- **Actualizate** cu trimiteri orientate spre viitor către noua lecție:
  - [01-CoreConcepts/README.md](./01-CoreConcepts/README.md): notă despre versiunea protocolului, secțiunile Sampling/Roots/Logging/Tasks și „Ce urmează”
  - [02-Security/README.md](./02-Security/README.md): casetă informativă despre consolidarea autorizării
  - [03-GettingStarted/06-http-streaming/README.md](./03-GettingStarted/06-http-streaming/README.md): casetă informativă despre transportul fără stare
  - [03-GettingStarted/14-sampling/README.md](./03-GettingStarted/14-sampling/README.md): casetă informativă despre deprecierea Sampling
  - [05-AdvancedTopics/mcp-protocol-features/README.md](./05-AdvancedTopics/mcp-protocol-features/README.md): casetă informativă despre deprecierea Logging și extensia Tasks
  - [05-AdvancedTopics/mcp-transport/README.md](./05-AdvancedTopics/mcp-transport/README.md): casetă informativă despre rutarea/sesiunilor fără stare
  - [README.md](./README.md): notă „Privind spre viitor” în secțiunea despre specificație și o nouă `1.1` intrare în tabelul modulelor programei
  - [study_guide.md](./study_guide.md): punct orientat spre viitor în prezentarea generală a conceptelor de bază și o notă suplimentară datată
  - [03-GettingStarted/11-simple-auth/README.md](./03-GettingStarted/11-simple-auth/README.md): casetă informativă despre harta `mcp-session-id` transportului, înaintea modelului de cereri fără stare
  - [05-AdvancedTopics/README.md](./05-AdvancedTopics/README.md): casetă informativă de prezentare a modulului despre Root Contexts/deprecierea Sampling și extensia Tasks
  - [05-AdvancedTopics/mcp-security/README.md](./05-AdvancedTopics/mcp-security/README.md): casetă informativă despre consolidarea autorizării

## 24 iunie 2026

### Lecție nouă: Utilizarea MCP în aplicația Copilot

- [secțiunea Instrumente](./12-tooling/README.md) A fost adăugată secțiunea Instrumente.
- [MCP în aplicația Copilot](./12-tooling/01-copilot-app/README.md)

## 16 iunie 2026

### Alinierea la specificația MCP și validarea exemplelor

Programa a fost validată în raport cu **Specificația MCP 2025-11-25** actuală și cele mai recente SDK-uri oficiale; apoi au fost corectate referințele rămase la specificații depășite și s-a confirmat că exemplele de bază se construiesc și rulează în continuare.

#### Corectarea versiunilor specificației (2025-06-18 / 2025-03-26 → 2025-11-25)

Conținutul în limba engleză a fost actualizat acolo unde încă prezenta o versiune mai veche a specificației drept *standardul/actual* și legăturile au fost redirecționate către căile canonice `modelcontextprotocol.io` ale specificațiilor:
- **05-AdvancedTopics/mcp-security/README.md**: Au fost actualizate bannerul „Standard actual”, introducerea, titlul principiilor fundamentale de securitate, titlul cerințelor obligatorii, secțiunea Microsoft Entra ID, legăturile din Referințe și resurse și nota de securitate de la final (8 referințe) la 2025-11-25
- **05-AdvancedTopics/mcp-transport/README.md**: Au fost actualizate legătura către specificație din Resurse suplimentare și bannerul „Standard actual” la 2025-11-25
- **05-AdvancedTopics/mcp-realtimesearch/README.md**: A fost înlocuită legătura depășită `2025-03-26` security-and-trust cu pagina actuală privind cele mai bune practici de securitate 2025-11-25
- **03-GettingStarted/14-sampling/README.md**: Legătura către documentația oficială Sampling a fost actualizată la 2025-11-25
- **03-GettingStarted/05-stdio-server/README.md**: Au fost actualizate referința la specificația MCP „actuală” formulată la timpul prezent și legătura către specificație din Resurse suplimentare la 2025-11-25 (Notele istorice despre deprecierea SSE au fost păstrate pentru acuratețe)

#### Validarea exemplelor cu SDK-urile actuale

- **TypeScript (03-GettingStarted/01-first-server/solution/typescript)**: `npm install` s-au rezolvat `@modelcontextprotocol/sdk@1.29.0`; `tsc --noEmit` cu succes, fără erori de tipuri — API-urile existente `McpServer`/`StdioServerTransport` rămân valide
- **Python (03-GettingStarted/01-first-server/solution/python)**: Validat într-un mediu izolat `.venv` cu `mcp[cli]` (1.27.2); `py_compile` a trecut și `FastMCP.list_tools()` a returnat corect `add` și `subtract` instrumentele
- S-a confirmat că toate intervalele de versiuni ale exemplelor `@modelcontextprotocol/sdk` se rezolvă (`>=1.26.0` / `^1.26.0` / `^1.27.0`) fără probleme la versiunea actuală `1.29.0` și fără modificări incompatibile ale API-urilor

#### Alinierea versiunilor dependențelor (remedierea diferențelor dintre versiuni)

Versiunile SDK depășite au fost actualizate, astfel încât fiecare exemplu folosește versiunea actuală MCP, conform convenției aplicate în întregul depozit:
- **03-GettingStarted/05-stdio-server/solution/typescript/package.json**: A fost actualizat `@modelcontextprotocol/sdk` de la `^1.8.0` → `>=1.26.0` și a fost actualizată descrierea depășită a pachetului la `"updated for MCP 2025-06-18"` și a fost actualizată descrierea pachetului la `"aligned with MCP Specification 2025-11-25"`
- **10-StreamliningAIWorkflows.../lab3/code/weather_mcp/pyproject.toml** și **lab4/code/github_mcp_server/pyproject.toml**: Versiunea fixată exact a fost actualizată `mcp==1.23.0` → `mcp>=1.26.0`; am regenerat ambele `uv.lock` fișiere (`uv lock`) astfel încât fișierele de blocare să folosească versiunea actuală `mcp 1.27.2` și să rămână sincronizate cu fișierele manifest

#### Analiza lacunelor din programă — acoperirea funcționalităților din cea mai recentă specificație

S-a verificat că programa acoperă deja toate primitivele introduse/și extinse în MCP 2025-11-25, deci nu mai există lacune de conținut:
- **Sampling**: Lecția 03-GettingStarted/14-sampling plus 05-AdvancedTopics/mcp-sampling
- **Elicitation (inclusiv modul URL)**: Documentată în 01-CoreConcepts și 05-AdvancedTopics/mcp-protocol-features
- **Roots**: Documentate în 00-Introduction, 01-CoreConcepts și 05-AdvancedTopics/mcp-root-contexts
- **Tasks (operațiuni experimentale, de lungă durată)**: Documentate în 01-CoreConcepts și 05-AdvancedTopics/mcp-protocol-features
- **Adnotări ale instrumentelor** (`readOnlyHint` / `destructiveHint`): Documentate în 01-CoreConcepts și 05-AdvancedTopics/mcp-protocol-features

### Consolidarea securității și remedierea vulnerabilităților dependențelor

A fost efectuată o verificare completă de securitate a tuturor fișierelor manifest ale dependențelor și a codului sursă al exemplelor; apoi au fost remediate toate recomandările npm raportate și o problemă identificată la nivelul codului. După remediere, `npm audit` rapoartele indică **0 vulnerabilități** în fiecare director auditat.

#### Vulnerabilități ale dependențelor npm (tranzitive) — Remediate

Au fost auditate toate cele 15 fișiere `package-lock.json` comise. Vulnerabilitățile erau limitate la dependențele tranzitive preluate de instrumentul MCP Inspector pentru dezvoltare, clientul OpenAI și MCP SDK; toate au fost remediate fără a afecta funcționarea exemplelor:
- **10-StreamliningAIWorkflows.../lab4/code/github_mcp_server/inspector** și **lab3/code/weather_mcp/inspector**: Actualizat `@modelcontextprotocol/inspector` (`0.16.6` / `0.14.1` → `0.22.0`), ceea ce a eliminat `ajv`, `brace-expansion`, `diff`, `path-to-regexp` și `ws` o intrare npm `overrides` pentru a forța versiunea corectată `shell-quote@1.8.4` pentru a elimina vulnerabilitatea critică rămasă, prezentă în `concurrently`; am regenerat ambele fișiere de blocare (acum există 0 vulnerabilități)
- **03-GettingStarted/samples/typescript**: `npm audit fix` a actualizat dependența tranzitivă `qs` (moderată) la o versiune corectată
- **03-GettingStarted/samples/javascript**: `npm audit fix` a actualizat dependența tranzitivă `hono` (moderată) la o versiune corectată
- **03-GettingStarted/03-llm-client/solution/typescript**: `npm audit fix` a actualizat dependența tranzitivă `form-data` (ridicată) la o versiune corectată
- **03-GettingStarted/11-simple-auth/solution/typescript**: A generat fișierul lipsă `package-lock.json` astfel încât proiectul să poată fi reprodus și auditat (0 vulnerabilități)

#### Remediere de securitate la nivel de cod (OWASP A03: Injection)

- **10-StreamliningAIWorkflows.../lab4/code/github_mcp_server/src/server.py**: A eliminat `shell=True` din `open_in_vscode` instrument. Implementarea anterioară `subprocess.run(["start", "", vscode_path, folder_path], shell=True)` permitea interpretarea metacaracterelor shell dintr-o cale de dosar de către `cmd.exe` (vector de injectare de comenzi). Acum lansează fișierul rezolvat `Code.exe` direct, cu dosarul ca argument — fără shell — o soluție echivalentă funcțional și sigură

#### Auditul dependențelor Python

- A auditat toate seturile de cerințe Python folosind `pip-audit`. `05-AdvancedTopics` și `03-GettingStarted/samples/python` a raportat **nicio vulnerabilitate cunoscută** (intervalele lor `mcp` / `httpx` / `pydantic` / `python-dotenv` se rezolvă la versiuni corectate actuale)
- **09-CaseStudy/docs-mcp/solution/python/requirements.txt**: `pip-audit` a semnalat dependența tranzitivă **`werkzeug` 3.1.1** cu trei avertizări `safe_join` privind atacurile DoS prin nume de dispozitive Windows — `CVE-2025-66221`, `CVE-2026-21860`, iar `CVE-2026-27199` (toate au fost remediate în 3.1.6). A adăugat o fixare de securitate explicită `werkzeug>=3.1.6` pentru a obține versiunea corectată; a verificat că restricția se rezolvă corect cu stiva `chainlit` / `mcp` / `semantic-kernel` de tehnologii

### Rebrandingul numelui produsului

A actualizat întregul conținut al programei pentru a reflecta rebrandingul produsului Microsoft:

#### Azure AI Foundry → Microsoft Foundry
- **SUPPORT.md**: A actualizat linkul comunității Discord
- **AGENTS.md**: A actualizat referința la serverul Discord
- **README.md**: A actualizat referințele la ecosistemul tehnologic
- **study_guide.md**: A actualizat referințele la studiile de caz
- **05-AdvancedTopics/README.md**: A actualizat titlul și descrierea Modulului 5.13
- **05-AdvancedTopics/mcp-integration/README.md**: A actualizat antetul secțiunii și descrierea
- **05-AdvancedTopics/mcp-foundry-agent-integration/README.md**: A actualizat titlul complet al modulului și conținutul
- **05-AdvancedTopics/mcp-security-entra/README.md**: A actualizat linkul de referință încrucișată
- **07-LessonsfromEarlyAdoption/README.md**: A actualizat referințele la studiile de caz
- **07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md**: A actualizat antetul, insignele și capabilitățile secțiunii 9
- **08-BestPractices/README.md**: A actualizat linkul comunității Discord
- **09-CaseStudy/docs-mcp/solution/scenario3/README.md**: A actualizat referința la canalul Discord
- **09-CaseStudy/docs-mcp/solution/python/README.md**: A actualizat referința la implementarea modelului
- **11-MCPServerHandsOnLabs/00-Introduction/README.md**: A actualizat tabelul Servicii AI
- **11-MCPServerHandsOnLabs/03-Setup/README.md**: A actualizat referințele la resurse

#### AI Toolkit / AITK → Extensia Microsoft Foundry Toolkit pentru VS Code
- **README.md**: A actualizat referințele principale din programă
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md**: A actualizat titlul modulului, prezentarea generală și toate anteturile modulului
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab1/README.md**: A actualizat titlul, obiectivele de învățare, instrucțiunile de configurare și resursele
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/README.md**: A actualizat titlul, obiectivele de învățare, tabelul gazdelor MCP și referințele încrucișate
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md**: A actualizat titlul, insignele, cerințele preliminare și resursele
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/README.md**: A actualizat referințele la Agent Builder și linkul pentru feedback
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/README.md**: A actualizat cerințele preliminare și referințele la extensii

---

## 11 aprilie 2026

### Lecție nouă, corecturi documentare și actualizări ale dependențelor

#### Conținut nou adăugat în programă

**Modulul 05 - Subiecte avansate**
- **Lecția 5.17: Raționament adversarial multi-agent cu MCP** (`05-AdvancedTopics/mcp-adversarial-agents/README.md`): Ghid cuprinzător nou despre tiparul dezbaterii adversariale pentru sistemele multi-agent
  - Diagramă de arhitectură Mermaid: doi agenți → server MCP partajat → transcrierea dezbaterii → arbitru → verdict
  - Server de instrumente MCP partajat (`web_search` + `run_python`) implementat în Python și TypeScript
  - Mesaje de sistem opuse (PENTRU / ÎMPOTRIVĂ / Arbitru) cu cerințe explicite privind utilizarea instrumentelor
  - Orchestrator de dezbateri în Python, TypeScript și C# pentru gestionarea rundelor și direcționarea argumentelor
  - Conectarea MCP `ClientSession` a orchestratorului la apeluri reale de instrumente
  - Tabel cu exemple de utilizare (detectarea halucinațiilor, modelarea amenințărilor, revizuirea proiectării API-urilor, verificarea faptelor, selectarea tehnologiilor)
  - Considerații de securitate: execuție izolată, validarea apelurilor de instrumente, limitarea ratei, jurnalizarea auditurilor
  - Exercițiu structurat cu trei scenarii practice (revizuirea codului, decizia de arhitectură, moderarea conținutului)

#### Corecturi documentare

**Modulul 03 - Noțiuni introductive**
- **05-stdio-server/README.md**: A corectat exemplul incomplet de server TypeScript stdio — a adăugat instanțierea lipsă a transportului (`new StdioServerTransport()`) și `server.connect(transport)` apelul, pentru a corespunde exemplelor Python și .NET din aceeași secțiune
- **14-sampling/README.md**: A corectat o greșeală de scriere — a corectat `"Sampling is an davanced features"` → `"Sampling is an advanced feature"`

#### Actualizări ale programei

**README.md principal**
- A adăugat intrarea 5.17 (Raționament adversarial multi-agent cu MCP) în tabelul programei, cu un link direct la noua lecție

**05-AdvancedTopics/README.md**
- A adăugat rândul Lecției 5.17 în tabelul lecțiilor

**study_guide.md**
- A adăugat subiectul raționamentului adversarial multi-agent în harta mentală și în descrierea textuală a subiectelor avansate

#### Corecturi de cod și securitate

**Modulul 05 - Agenți adversariali (`mcp-adversarial-agents`)**
- **Remediere de securitate — injectarea de comenzi**: A înlocuit `execSync` interpolarea shell cu `execFile` + `promisify` în instrumentul TypeScript `run_python` eliminând suprafața de atac pentru injectarea de comenzi (Codul controlat de LLM este acum transmis ca element literal argv, fără a implica shell-ul)
- **Conectarea buclei de instrumente MCP**: A actualizat orchestratorul de dezbateri Python pentru a utiliza clientul `AsyncAnthropic` client (înlocuind apelurile sincrone blocante `Anthropic`), transmitând un `ClientSession` direct fiecărei ture a agentului, preluând definițiile instrumentelor prin `session.list_tools()` la fiecare tură și expediind blocurile `tool_use` prin `session.call_tool()` într-o buclă până când modelul emite un răspuns textual final

#### Actualizări ale dependențelor

- A actualizat `hono` la 4.12.12 în mai multe pachete (03-GettingStarted, 04-PracticalImplementation, 10-StreamliningAIWorkflows)
- A actualizat `@hono/node-server` de la 1.19.11 la 1.19.13 în pachetele TypeScript
- A actualizat `cryptography` de la 46.0.5 la 46.0.7 în pachetele Python (laboratoarele 3 și 4 din 10-StreamliningAIWorkflows)
- A actualizat `lodash` de la 4.17.23 la 4.18.1 în inspectorul din 10-StreamliningAIWorkflows

#### Traduceri

- A sincronizat traducerile pentru peste 48 de limbi cu cele mai recente modificări ale sursei (actualizarea i18n)

---

## 5 februarie 2026

### Validare la nivelul întregului depozit și îmbunătățiri de navigare

#### Conținut nou adăugat în programă

**Modulul 03 - Noțiuni introductive**
- **12-mcp-hosts/README.md**: Ghid cuprinzător nou pentru configurarea gazdelor MCP
  - Exemple de configurare pentru Claude Desktop, VS Code, Cursor, Cline și Windsurf
  - Șabloane de configurare JSON pentru toate gazdele importante
  - Tabel comparativ al tipurilor de transport (stdio, SSE/HTTP, WebSocket)
  - Depanarea problemelor frecvente de conexiune
  - Cele mai bune practici de securitate pentru configurarea gazdelor

- **13-mcp-inspector/README.md**: Ghid nou de depanare pentru MCP Inspector
  - Metode de instalare (npx, instalare globală npm, din sursă)
  - Conectarea la servere prin stdio și HTTP/SSE
  - Testarea fluxurilor de lucru pentru instrumente, resurse și mesaje
  - Integrarea VS Code cu MCP Inspector
  - Scenarii obișnuite de depanare și soluțiile aferente

**Modulul 04 - Implementare practică**
- **pagination/README.md**: Ghid nou de implementare a paginării
  - Tipare de paginare bazată pe cursor în Python, TypeScript și Java
  - Gestionarea paginării pe partea clientului
  - Strategii de proiectare a cursorului (opac versus structurat)
  - Recomandări de optimizare a performanței

**Modulul 05 - Subiecte avansate**
- **mcp-protocol-features/README.md**: Analiză aprofundată nouă a funcționalităților protocolului
  - Implementarea notificărilor de progres
  - Tipare de anulare a solicitărilor
  - Șabloane de resurse cu tipare URI
  - Gestionarea ciclului de viață al serverului
  - Controlul nivelului de jurnalizare
  - Tipare de tratare a erorilor cu coduri JSON-RPC

#### Corecturi de navigare (Peste 24 de fișiere actualizate)

**Fișierele README principale ale modulelor**
 Acum conțin linkuri atât către prima lecție, cât și către modulul următor

**Fișiere secundare din 02-Security**
- Toate cele 5 documente suplimentare de securitate au acum navigarea „Ce urmează”:

**Fișierele din 09-CaseStudy**
- Toate fișierele studiilor de caz au acum navigare secvențială:

**Laboratoarele din 10-StreamliningAI**
A adăugat secțiunea „Ce urmează” în prezentarea generală a Modulului 10 și în Modulul 11

#### Corecturi de cod și conținut

**Actualizări SDK și ale dependențelor**
A corectat versiunea openai goală la `^4.95.0`
A actualizat SDK-ul de la `^1.8.0` la `>=1.26.0`
A actualizat fixările versiunii mcp la `>=1.26.0`

**Corecturi de cod**
A corectat modelul nevalid `gpt-4o-mini` la `gpt-4.1-mini`

**Corecturi de conținut**
A corectat linkul defect `READMEmd` → `README.md`, a corectat antetul programei `Module 1-3` → `Module 0-3`, a corectat calea sensibilă la majuscule și minuscule
A eliminat conținutul duplicat deteriorat al Studiului de caz 5

**Îmbunătățiri pentru îndrumarea începătorilor**
A adăugat o introducere adecvată, obiective de învățare și cerințe preliminare pentru începători

#### Actualizări ale programei

**README.md principal**
- A adăugat intrările 3.12 (Gazde MCP), 3.13 (MCP Inspector), 4.1 (Paginare), 5.16 (Funcționalități ale protocolului) în tabelul programei

**Fișierele README ale modulelor**
A adăugat lecțiile 12 și 13 la lista de lecții
A adăugat secțiunea Ghiduri practice cu link către paginare
A adăugat lecțiile 5.15 (Transport personalizat) și 5.16 (Funcționalități ale protocolului)

**study_guide.md**
- A actualizat harta mentală cu toate subiectele noi: configurarea gazdelor MCP, MCP Inspector, strategii de paginare, analiză aprofundată a funcționalităților protocolului

## 28 ianuarie 2026

### Revizuirea conformității cu specificația MCP 2025-11-25

#### Îmbunătățirea conceptelor de bază (01-CoreConcepts/)
- **Primitivă nouă a clientului - Roots**: A adăugat documentație cuprinzătoare despre primitiva Roots a clientului, care permite serverelor să înțeleagă limitele sistemului de fișiere și permisiunile de acces
- **Adnotări ale instrumentelor**: A adăugat documentație despre adnotările comportamentale ale instrumentelor (`readOnlyHint`, `destructiveHint`) pentru a lua decizii mai bune privind executarea instrumentelor
- **Apelarea instrumentelor în Sampling**: A actualizat documentația Sampling pentru a include `tools` și `toolChoice` parametrii pentru invocarea instrumentelor de către model în timpul solicitărilor de sampling
- **Solicitarea de informații în modul URL**: A adăugat documentație despre solicitarea de informații prin URL pentru interacțiuni web externe inițiate de server
- **Sarcini (Experimentală)**: A fost adăugată o nouă secțiune care documentează funcționalitatea experimentală Tasks pentru învelișuri de execuție durabilă și recuperarea amânată a rezultatelor
- **Suport pentru pictograme**: S-a menționat că instrumentele, resursele, șabloanele de resurse și prompturile pot include acum pictograme ca metadate suplimentare

#### Actualizări ale documentației
- **README.md**: A fost adăugată referința la versiunea MCP Specification 2025-11-25 și explicația privind versionarea bazată pe dată
- **study_guide.md**: Harta curriculară a fost actualizată pentru a include Tasks și Adnotări ale instrumentelor în secțiunea Concepte de bază; data documentului a fost actualizată

#### Verificarea conformității cu specificația
- **Versiunea protocolului**: S-a verificat că toate referințele din documentație indică versiunea actuală MCP Specification 2025-11-25
- **Alinierea arhitecturii**: S-a confirmat arhitectura cu două niveluri (Stratul de date + Stratul de transport) acuratețea documentației
- **Documentația primitivelor**: S-au validat primitivele serverului (Resurse, prompturi, instrumente) și primitivele clientului (Eșantionare, solicitare de informații, jurnalizare, rădăcini)
- **Mecanisme de transport**: S-a verificat acuratețea documentației privind transportul STDIO și Streamable HTTP
- **Recomandări de securitate**: S-a confirmat alinierea cu documentația actuală MCP Security Best Practices

#### Funcționalități-cheie MCP 2025-11-25 documentate
- **Descoperire OpenID Connect**: Descoperirea serverului de autorizare prin OIDC
- **Documente de metadate pentru ID-ul clientului OAuth**: Mecanism recomandat de înregistrare a clientului
- **JSON Schema 2020-12**: Dialect implicit pentru definițiile schemelor MCP
- **Sistem de niveluri SDK**: Au fost formalizate cerințele pentru suportul funcționalităților și întreținerea SDK-urilor
- **Structura de guvernanță**: Au fost formalizate grupurile de lucru și grupurile de interes în guvernanța MCP

### Actualizare majoră a documentației de securitate (02-Security/)

#### Atelierul MCP Security Summit (Sherpa) Integrare
- **Nouă resursă de instruire practică**: A fost adăugată o integrare cuprinzătoare a [atelierului MCP Security Summit (Sherpa)](https://azure-samples.github.io/sherpa/) în întreaga documentație de securitate
- **Acoperirea traseului expediției**: A fost documentată întreaga progresie de la o tabără la alta, de la Tabăra de bază până la Vârf
- **Aliniere la OWASP**: Toate recomandările de securitate sunt acum corelate cu riscurile din OWASP MCP Azure Security Guide

#### Integrarea OWASP MCP Top 10
- **Secțiune nouă**: A fost adăugat în README-ul principal un tabel cu riscurile OWASP MCP Top 10 și măsurile de atenuare Azure
- **Documentație bazată pe riscuri**: mcp-security-controls-2025.md a fost actualizat cu referințe la riscurile OWASP MCP pentru fiecare domeniu de securitate
- **Arhitectură de referință**: Legătură către arhitectura de referință și tiparele de implementare din OWASP MCP Azure Security Guide

#### Fișiere de securitate actualizate
- **README.md**: Au fost adăugate prezentarea generală a atelierului Sherpa, tabelul traseului expediției, rezumatul riscurilor OWASP MCP Top 10 și secțiunea de instruire practică
- **mcp-security-controls-2025.md**: Antetul a fost actualizat la februarie 2026 și au fost adăugate referințe la riscurile OWASP (MCP01-MCP08), iar neconcordanța versiunii specificației a fost corectată
- **mcp-security-best-practices-2025.md**: A fost adăugată o secțiune cu resurse Sherpa și OWASP, iar marcajul temporal a fost actualizat
- **mcp-best-practices.md**: A fost adăugată o secțiune de instruire practică, cu linkuri către Sherpa și OWASP
- **azure-content-safety-implementation.md**: Au fost adăugate referința OWASP MCP06, alinierea la Sherpa Camp 3 și o secțiune cu resurse suplimentare

#### Au fost adăugate linkuri către resurse noi
- [Atelierul MCP Security Summit (Sherpa)](https://azure-samples.github.io/sherpa/)
- [OWASP MCP Azure Security Guide](https://microsoft.github.io/mcp-azure-security-guide/)
- [OWASP MCP Top 10](https://owasp.org/www-project-mcp-top-10/)
- Pagini individuale privind riscurile OWASP MCP (MCP01-MCP10)

### Alinierea întregii programe curriculare la MCP Specification 2025-11-25

#### Modulul 03 - Noțiuni introductive
- **Documentația SDK-urilor**: Go SDK a fost adăugat la lista oficială de SDK-uri; toate referințele la SDK-uri au fost actualizate pentru a se alinia la MCP Specification 2025-11-25
- **Clarificarea transportului**: Descrierile transporturilor STDIO și HTTP Streaming au fost actualizate cu referințe explicite la specificație

#### Modulul 04 - Implementare practică
- **Actualizări SDK**: A fost adăugat Go SDK; lista SDK-urilor a fost actualizată cu referința la versiunea specificației
- **Specificația de autorizare**: Linkul către specificația MCP Authorization a fost actualizat la versiunea curentă 2025-11-25

#### Modulul 05 - Subiecte avansate
- **Funcționalități noi**: A fost adăugată o notă despre noile funcționalități din MCP Specification 2025-11-25 (Tasks, adnotări ale instrumentelor, solicitare de informații în modul URL, rădăcini)
- **Resurse de securitate**: Au fost adăugate linkuri către OWASP MCP Top 10 și atelierul Sherpa în referințele suplimentare

#### Modulul 06 - Contribuții comunitare
- **Lista SDK-urilor**: Au fost adăugate Swift și Rust SDK; linkul către specificație a fost actualizat la versiunea 2025-11-25
- **Referință la specificație**: Linkul către MCP Specification a fost actualizat la URL-ul direct al specificației

#### Modulul 07 - Lecții din adoptarea timpurie
- **Actualizări ale resurselor**: Au fost adăugate linkul către MCP Specification 2025-11-25 și OWASP MCP Top 10 la resursele suplimentare

#### Modulul 08 - Cele mai bune practici
- **Versiunea specificației**: Referința la MCP Specification a fost actualizată la versiunea 2025-11-25
- **Resurse de securitate**: Au fost adăugate OWASP MCP Top 10 și atelierul Sherpa la referințele suplimentare

#### Modulul 10 - Optimizarea fluxurilor de lucru AI
- **Actualizarea insignăi**: Insigna versiunii MCP a fost schimbată din versiunea SDK (1.9.3) în versiunea specificației (2025-11-25)
- **Linkuri către resurse**: Linkul către MCP Specification a fost actualizat; a fost adăugat OWASP MCP Top 10

#### Modulul 11 - Laboratoare practice pentru servere MCP
- **Referință la specificație**: Linkul către MCP Specification a fost actualizat la versiunea 2025-11-25
- **Resurse de securitate**: OWASP MCP Top 10 a fost adăugat la resursele oficiale

## 18 decembrie 2025

### Actualizarea documentației de securitate - MCP Specification 2025-11-25

#### Cele mai bune practici de securitate MCP (02-Security/mcp-best-practices.md) - Actualizarea versiunii specificației
- **Actualizarea versiunii protocolului**: A fost actualizată referința pentru a indica cea mai recentă MCP Specification 2025-11-25 (lansată la 25 noiembrie 2025)
  - Toate referințele la versiunile specificației au fost actualizate de la 2025-06-18 la 2025-11-25
  - Referințele la data documentului au fost actualizate de la 18 august 2025 la 18 decembrie 2025
  - S-a verificat că toate URL-urile specificației indică documentația actuală
- **Validarea conținutului**: Validare cuprinzătoare a celor mai bune practici de securitate în raport cu cele mai recente standarde
  - **Soluții de securitate Microsoft**: S-au verificat terminologia și linkurile actuale pentru Prompt Shields (denumit anterior „Detectarea riscului de jailbreak”), Azure Content Safety, Microsoft Entra ID și Azure Key Vault
  - **Securitatea OAuth 2.1**: S-a confirmat alinierea la cele mai recente bune practici de securitate OAuth
  - **Standarde OWASP**: S-a validat că referințele la OWASP Top 10 for LLMs sunt actuale
  - **Servicii Azure**: S-a verificat că toate linkurile către documentația Microsoft Azure și bunele practici sunt actuale
- **Alinierea la standarde**: S-a confirmat că toate standardele de securitate menționate sunt actuale
  - Cadrul NIST pentru gestionarea riscurilor AI
  - ISO 27001:2022
  - Cele mai bune practici de securitate OAuth 2.1
  - Cadre Azure pentru securitate și conformitate
- **Resurse de implementare**: S-au validat toate linkurile și resursele ghidurilor de implementare
  - Tipare de autentificare Azure API Management
  - Ghiduri de integrare Microsoft Entra ID
  - Gestionarea secretelor cu Azure Key Vault
  - Soluții DevSecOps pentru pipeline-uri și monitorizare

### Asigurarea calității documentației
- **Conformitatea cu specificația**: S-a asigurat că toate cerințele obligatorii de securitate MCP (TREBUIE/NU TREBUIE) sunt aliniate la cea mai recentă specificație
- **Actualitatea resurselor**: S-au verificat toate linkurile externe către documentația Microsoft, standardele de securitate și ghidurile de implementare
- **Acoperirea bunelor practici**: S-a confirmat acoperirea cuprinzătoare a autentificării, autorizării, amenințărilor specifice AI, securității lanțului de aprovizionare și tiparelor pentru companii

## 6 octombrie 2025

### Extinderea secțiunii Noțiuni introductive – Utilizarea avansată a serverului și autentificarea simplă

#### Utilizarea avansată a serverului (03-GettingStarted/10-advanced)
- **A fost adăugat un capitol nou**: A fost introdus un ghid cuprinzător privind utilizarea avansată a serverelor MCP, care acoperă atât arhitecturile de server obișnuite, cât și pe cele de nivel inferior.
  - **Server obișnuit vs. server de nivel inferior**: Comparație detaliată și exemple de cod în Python și TypeScript pentru ambele abordări.
  - **Proiectare bazată pe gestionare**: Explicații privind gestionarea instrumentelor/resurselor/și a prompturilor pentru implementări de server scalabile și flexibile.
  - **Tipare practice**: Scenarii din lumea reală în care tiparele de server de nivel inferior sunt utile pentru funcționalități și arhitecturi avansate.

#### Autentificare simplă (03-GettingStarted/11-simple-auth)
- **A fost adăugat un capitol nou**: Ghid pas cu pas pentru implementarea autentificării simple în serverele MCP.
  - **Concepte de autentificare**: Explicație clară a diferenței dintre autentificare și autorizare, precum și a gestionării acreditărilor.
  - **Implementarea autentificării de bază**: Tipare de autentificare bazate pe middleware în Python (Starlette) și TypeScript (Express), cu exemple de cod.
  - **Trecerea la securitate avansată**: Îndrumări pentru a începe cu autentificarea simplă și a avansa la OAuth 2.1 și RBAC, cu referințe la modulele de securitate avansată.

Aceste completări oferă îndrumări practice, aplicate, pentru construirea unor implementări de server MCP mai robuste, mai sigure și mai flexibile, făcând legătura între conceptele fundamentale și tiparele avansate pentru mediile de producție.

## 29 septembrie 2025

### Laboratoare de integrare a bazelor de date pentru servere MCP - Parcurs practic de învățare cuprinzător

#### 11-MCPServerHandsOnLabs - Un curriculum complet nou pentru integrarea bazelor de date
- **Parcurs complet de învățare cu 13 laboratoare**: A fost adăugat un curriculum practic cuprinzător pentru construirea unor servere MCP pregătite pentru producție, cu integrare cu baze de date PostgreSQL
  - **Implementare din lumea reală**: Studiu de caz privind analiza retailului Zava, care demonstrează tipare de nivel enterprise
  - **Progresie structurată a învățării**:
    - **Laboratoarele 00-03: Fundamente** - Introducere, arhitectură de bază, securitate și multi-tenancy, configurarea mediului
    - **Laboratoarele 04-06: Construirea serverului MCP** - Proiectarea bazei de date și a schemei, implementarea serverului MCP, dezvoltarea instrumentelor  
    - **Laboratoarele 07-09: Funcționalități avansate** - Integrarea căutării semantice, testare și depanare, integrare cu VS Code
    - **Laboratoarele 10-12: Producție și bune practici** - Strategii de implementare, monitorizare și observabilitate, bune practici și optimizare
  - **Tehnologii enterprise**: Cadrul FastMCP, PostgreSQL cu pgvector, încorporări Azure OpenAI, Azure Container Apps, Application Insights
  - **Funcționalități avansate**: Securitate la nivel de rând (RLS), căutare semantică, acces la date multi-tenant, încorporări vectoriale, monitorizare în timp real

#### Standardizarea terminologiei - conversia modulelor în laboratoare
- **Actualizare cuprinzătoare a documentației**: Toate fișierele README din 11-MCPServerHandsOnLabs au fost actualizate sistematic pentru a folosi termenul „Laborator” în loc de „Modul”
  - **Antete de secțiune**: „Ce acoperă acest modul” a fost înlocuit cu „Ce acoperă acest laborator” în toate cele 13 laboratoare
  - **Descrierea conținutului**: „Acest modul oferă...” a fost înlocuit cu „Acest laborator oferă...” în întreaga documentație
  - **Obiective de învățare**: „La finalul acestui modul...” a fost înlocuit cu „La finalul acestui laborator...” 
  - **Linkuri de navigare**: Toate referințele „Modulul XX:” din trimiterile încrucișate și navigare au fost convertite în „Laboratorul XX:”
  - **Urmărirea finalizării**: „După finalizarea acestui modul...” a fost înlocuit cu „După finalizarea acestui laborator...”
  - **Referințe tehnice păstrate**: Referințele la modulele Python din fișierele de configurare au fost păstrate (de exemplu, `"module": "mcp_server.main"`)

#### Îmbunătățirea ghidului de studiu (study_guide.md)
- **Hartă vizuală a programei curriculare**: A fost adăugată o nouă secțiune „11. Laboratoare de integrare a bazelor de date”, cu o vizualizare cuprinzătoare a structurii laboratoarelor
- **Structura depozitului**: A fost extinsă de la zece la unsprezece secțiuni principale, cu o descriere detaliată a 11-MCPServerHandsOnLabs
- **Îndrumări privind parcursul de învățare**: Instrucțiunile de navigare au fost îmbunătățite pentru a acoperi secțiunile 00-11
- **Acoperirea tehnologiilor**: Au fost adăugate detalii despre FastMCP, PostgreSQL și integrarea serviciilor Azure
- **Rezultatele învățării**: Au fost evidențiate dezvoltarea serverelor pregătite pentru producție, tiparele de integrare a bazelor de date și securitatea enterprise

#### Îmbunătățirea structurii README-ului principal
- **Terminologie bazată pe laboratoare**: README.md principal din 11-MCPServerHandsOnLabs a fost actualizat pentru a folosi consecvent structura bazată pe „Laborator”
- **Organizarea parcursului de învățare**: Progresie clară, de la conceptele fundamentale, prin implementarea avansată, până la implementarea în producție
- **Orientare către scenarii reale**: Accent pe învățarea practică și aplicată, cu tipare și tehnologii de nivel enterprise

### Îmbunătățiri ale calității și consecvenței documentației
- **Accent pe învățarea practică**: Abordarea practică, bazată pe laboratoare, a fost consolidată în întreaga documentație
- **Accent pe tiparele enterprise**: Au fost evidențiate implementările pregătite pentru producție și aspectele de securitate enterprise
- **Integrarea tehnologiilor**: Acoperire cuprinzătoare a serviciilor Azure moderne și a tiparelor de integrare AI
- **Progresia învățării**: Parcurs clar și structurat, de la conceptele de bază până la implementarea în producție

## 26 septembrie 2025

### Îmbunătățirea studiilor de caz - Integrarea cu GitHub MCP Registry

#### Studii de caz (09-CaseStudy/) - Accent pe dezvoltarea ecosistemului
- **README.md**: Extindere majoră, cu un studiu de caz cuprinzător despre GitHub MCP Registry
  - **Studiu de caz GitHub MCP Registry**: Un nou studiu de caz cuprinzător care analizează lansarea GitHub MCP Registry în septembrie 2025
    - **Analiza problemei**: Analiză detaliată a dificultăților legate de descoperirea serverelor MCP fragmentate și implementarea acestora
    - **Arhitectura soluției**: Abordarea GitHub bazată pe un registru centralizat, cu instalare cu un singur clic în VS Code
    - **Impactul asupra afacerii**: Îmbunătățiri măsurabile ale integrării dezvoltatorilor și productivității
    - **Valoare strategică**: Accent pe implementarea modulară a agenților și interoperabilitatea între instrumente
    - **Dezvoltarea ecosistemului**: Poziționare ca platformă fundamentală pentru integrarea agentică
  - **Structură îmbunătățită a studiilor de caz**: Toate cele șapte studii de caz au fost actualizate cu formatare consecventă și descrieri cuprinzătoare
    - Azure AI Travel Agents: accent pe orchestrarea multi-agent
    - Azure DevOps Integration: accent pe automatizarea fluxurilor de lucru
    - Real-Time Documentation Retrieval: implementarea unui client de consolă Python
    - Interactive Study Plan Generator: aplicație web conversațională Chainlit
    - In-Editor Documentation: VS Code and GitHub Copilot integration
    - Azure API Management: Enterprise API integration patterns
    - GitHub MCP Registry: Ecosystem development and community platform
  - **Concluzie cuprinzătoare**: Secțiune de concluzie rescrisă, care evidențiază șapte studii de caz ce acoperă mai multe dimensiuni ale implementării MCP
    - Integrare enterprise, orchestrare multi-agent, productivitatea dezvoltatorilor
    - Dezvoltarea ecosistemului, clasificarea aplicațiilor educaționale
    - Perspective îmbunătățite asupra modelelor arhitecturale, strategiilor de implementare și celor mai bune practici
    - Accent pe MCP ca protocol matur, pregătit pentru producție

#### Actualizări ale ghidului de studiu (study_guide.md)
- **Hartă vizuală a curriculumului**: Hartă mentală actualizată pentru a include GitHub MCP Registry în secțiunea Studii de caz
- **Descrierea studiilor de caz**: Descrierile generice au fost înlocuite cu o prezentare detaliată a celor șapte studii de caz cuprinzătoare
- **Structura depozitului**: Secțiunea 10 a fost actualizată pentru a reflecta acoperirea cuprinzătoare a studiilor de caz, cu detalii specifice despre implementare
- **Integrarea jurnalului de modificări**: Adăugată o înregistrare din 26 septembrie 2025, care documentează adăugarea GitHub MCP Registry și îmbunătățirile aduse studiilor de caz
- **Actualizări de dată**: Marcajul temporal din subsol a fost actualizat pentru a reflecta cea mai recentă revizie (26 septembrie 2025)

### Îmbunătățiri ale calității documentației
- **Îmbunătățirea consecvenței**: Formatul și structura studiilor de caz au fost standardizate în toate cele șapte exemple
- **Acoperire cuprinzătoare**: Studiile de caz acoperă acum scenarii enterprise, de productivitate a dezvoltatorilor și de dezvoltare a ecosistemului
- **Poziționare strategică**: Accent sporit pe MCP ca platformă fundamentală pentru implementarea sistemelor agentice
- **Integrarea resurselor**: Resursele suplimentare au fost actualizate pentru a include linkul GitHub MCP Registry

## 15 septembrie 2025

### Extinderea subiectelor avansate - Transporturi personalizate și ingineria contextului

#### Transporturi personalizate MCP (05-AdvancedTopics/mcp-transport/) - Ghid nou de implementare avansată
- **README.md**: Ghid complet de implementare a mecanismelor de transport MCP personalizate
  - **Transport Azure Event Grid**: Implementare cuprinzătoare a unui transport fără server, bazat pe evenimente
    - Exemple în C#, TypeScript și Python cu integrare Azure Functions
    - Modele de arhitectură bazate pe evenimente pentru soluții MCP scalabile
    - Receivere webhook și gestionarea mesajelor bazată pe push
  - **Transport Azure Event Hubs**: Implementarea unui transport de streaming cu debit ridicat
    - Capacități de streaming în timp real pentru scenarii cu latență redusă
    - Strategii de partiționare și gestionarea punctelor de control
    - Gruparea mesajelor în loturi și optimizarea performanței
  - **Modele de integrare enterprise**: Exemple arhitecturale pregătite pentru producție
    - Procesare MCP distribuită între mai multe instanțe Azure Functions
    - Arhitecturi de transport hibride care combină mai multe tipuri de transport
    - Durabilitatea, fiabilitatea și strategiile de tratare a erorilor mesajelor
  - **Securitate și monitorizare**: Integrarea Azure Key Vault și modele de observabilitate
    - Autentificare cu identitate gestionată și acces cu privilegii minime
    - Telemetrie Application Insights și monitorizarea performanței
    - Întrerupătoare de circuit și modele de toleranță la erori
  - **Cadre de testare**: Strategii cuprinzătoare de testare pentru transporturile personalizate
    - Testare unitară cu obiecte de test și cadre de simulare
    - Testare de integrare cu Azure Test Containers
    - Considerații privind testarea performanței și a încărcării

#### Ingineria contextului (05-AdvancedTopics/mcp-contextengineering/) - Domeniu emergent al inteligenței artificiale
- **README.md**: Explorare cuprinzătoare a ingineriei contextului ca domeniu emergent
  - **Principii de bază**: Partajarea completă a contextului, conștientizarea deciziilor privind acțiunile și gestionarea ferestrei de context
  - **Alinierea la protocolul MCP**: Cum abordează proiectarea MCP provocările ingineriei contextului
    - Limitările ferestrei de context și strategiile de încărcare progresivă
    - Determinarea relevanței și recuperarea dinamică a contextului
    - Gestionarea contextului multimodal și considerații de securitate
  - **Abordări de implementare**: Arhitecturi cu un singur fir de execuție față de cele multi-agent
    - Tehnici de fragmentare și prioritizare a contextului
    - Încărcarea progresivă și strategiile de comprimare a contextului
    - Abordări stratificate ale contextului și optimizarea recuperării
  - **Cadru de măsurare**: Valori emergente pentru evaluarea eficacității contextului
    - Eficiența intrărilor, performanță, calitate și considerații privind experiența utilizatorului
    - Abordări experimentale pentru optimizarea contextului
    - Analiza eșecurilor și metodologii de îmbunătățire

#### Actualizări ale navigării în curriculum (README.md)
- **Structură îmbunătățită a modulelor**: Tabelul curriculumului a fost actualizat pentru a include noile subiecte avansate
  - Adăugată Ingineria contextului (5.14) și Transportul personalizat (5.15) înregistrări
  - Formatare consecventă și linkuri de navigare în toate modulele
  - Descrieri actualizate pentru a reflecta domeniul actual al conținutului

### Îmbunătățiri ale structurii directoarelor
- **Standardizarea denumirilor**: „mcp transport” a fost redenumit „mcp-transport” pentru consecvență cu celelalte dosare de subiecte avansate
- **Organizarea conținutului**: Toate dosarele 05-AdvancedTopics urmează acum un model consecvent de denumire (mcp-[topic])

### Îmbunătățiri ale calității documentației
- **Alinierea la specificația MCP**: Tot conținutul nou face referire la specificația MCP actuală, 2025-06-18
- **Exemple în mai multe limbaje**: Exemple de cod cuprinzătoare în C#, TypeScript și Python
- **Orientare enterprise**: Modele pregătite pentru producție și integrare în cloudul Azure în întregul material
- **Documentație vizuală**: Diagrame Mermaid pentru vizualizarea arhitecturii și a fluxurilor

## 18 august 2025

### Actualizare cuprinzătoare a documentației - standardele MCP 2025-06-18

#### Cele mai bune practici de securitate MCP (02-Security/) - Modernizare completă
- **MCP-SECURITY-BEST-PRACTICES-2025.md**: Rescriere completă, aliniată la specificația MCP 2025-06-18
  - **Cerințe obligatorii**: Au fost adăugate cerințe explicite MUST/și MUST NOT din specificația oficială, cu indicatoare vizuale clare
  - **12 practici de bază în materie de securitate**: Lista cu 15 puncte a fost restructurată în domenii de securitate cuprinzătoare
    - Securitatea tokenurilor și autentificarea, cu integrarea furnizorilor externi de identitate
    - Gestionarea sesiunilor și securitatea transportului, cu cerințe criptografice
    - Protecție împotriva amenințărilor specifice IA, cu integrarea Microsoft Prompt Shields
    - Controlul accesului și permisiunile, cu aplicarea principiului privilegiilor minime
    - Siguranța și monitorizarea conținutului, cu integrarea Azure Content Safety
    - Securitatea lanțului de aprovizionare, cu verificarea cuprinzătoare a componentelor
    - Securitatea OAuth și prevenirea problemei confused deputy, cu implementarea PKCE
    - Răspunsul la incidente și recuperarea, cu capacități automatizate
    - Conformitate și guvernanță, aliniate la reglementări
    - Controale avansate de securitate, cu arhitectură zero trust
    - Integrarea ecosistemului Microsoft Security, cu soluții cuprinzătoare
    - Evoluția continuă a securității, prin practici adaptative
  - **Soluții Microsoft Security**: Ghiduri de integrare îmbunătățite pentru Prompt Shields, Azure Content Safety, Entra ID și GitHub Advanced Security
  - **Resurse de implementare**: Linkuri cuprinzătoare către resurse, clasificate în documentația oficială MCP, soluțiile Microsoft Security, standardele de securitate și ghidurile de implementare

#### Controale avansate de securitate (02-Security/) - Implementare enterprise
- **MCP-SECURITY-CONTROLS-2025.md**: Revizuire completă cu un cadru de securitate de nivel enterprise
  - **9 domenii cuprinzătoare de securitate**: Extindere de la controale de bază la un cadru enterprise detaliat
    - Autentificare și autorizare avansate, cu integrarea Microsoft Entra ID
    - Securitatea tokenurilor și controale împotriva retransmiterii, cu validare cuprinzătoare
    - Controale de securitate a sesiunilor, cu prevenirea deturnării
    - Controale de securitate specifice IA, cu prevenirea injectării de prompturi și a otrăvirii instrumentelor
    - Prevenirea atacurilor de tip confused deputy, cu securizarea proxy-ului OAuth
    - Securitatea execuției instrumentelor, prin izolarea în sandbox
    - Controale de securitate a lanțului de aprovizionare, cu verificarea dependențelor
    - Controale de monitorizare și detectare, cu integrare SIEM
    - Răspunsul la incidente și recuperarea, cu capacități automatizate
  - **Exemple de implementare**: Au fost adăugate blocuri detaliate de configurare YAML și exemple de cod
  - **Integrarea soluțiilor Microsoft**: Acoperire cuprinzătoare a serviciilor de securitate Azure, GitHub Advanced Security și gestionării identităților enterprise

#### Securitatea subiectelor avansate (05-AdvancedTopics/mcp-security/) - Implementare pregătită pentru producție
- **README.md**: Rescriere completă pentru implementarea securității enterprise
  - **Aliniere la specificația actuală**: Actualizat la specificația MCP 2025-06-18, cu cerințe obligatorii de securitate
  - **Autentificare îmbunătățită**: Integrarea Microsoft Entra ID, cu exemple cuprinzătoare pentru .NET și Java Spring Security
  - **Integrarea securității IA**: Implementarea Microsoft Prompt Shields și Azure Content Safety, cu exemple Python detaliate
  - **Atenuarea avansată a amenințărilor**: Exemple cuprinzătoare de implementare pentru
    - Prevenirea atacurilor de tip confused deputy, cu PKCE și validarea consimțământului utilizatorului
    - Prevenirea retransmiterii tokenurilor, cu validarea audienței și gestionarea securizată a tokenurilor
    - Prevenirea deturnării sesiunilor, cu asociere criptografică și analiză comportamentală
  - **Integrarea securității enterprise**: Monitorizarea Azure Application Insights, conducte de detectare a amenințărilor și securitatea lanțului de aprovizionare
  - **Listă de verificare pentru implementare**: Distincție clară între controalele de securitate obligatorii și cele recomandate, cu beneficiile ecosistemului Microsoft Security

### Calitatea documentației și alinierea la standarde
- **Referințe la specificații**: Toate referințele au fost actualizate la specificația MCP actuală, 2025-06-18
- **Ecosistemul Microsoft Security**: Ghiduri de integrare îmbunătățite în întreaga documentație de securitate
- **Implementare practică**: Au fost adăugate exemple detaliate de cod în .NET, Java și Python, cu modele enterprise
- **Organizarea resurselor**: Clasificare cuprinzătoare a documentației oficiale, standardelor de securitate și ghidurilor de implementare
- **Indicatoare vizuale**: Marcarea clară a cerințelor obligatorii față de practicile recomandate


#### Concepte de bază (01-CoreConcepts/) - Modernizare completă
- **Actualizarea versiunii protocolului**: Actualizat pentru a face referire la specificația MCP actuală, 2025-06-18, cu numerotare bazată pe dată (formatul YYYY-MM-DD)
- **Rafinarea arhitecturii**: Descrieri îmbunătățite ale gazdelor, clienților și serverelor, pentru a reflecta modelele actuale de arhitectură MCP
  - Gazdele sunt acum definite clar drept aplicații IA care coordonează mai multe conexiuni de client MCP
  - Clienții sunt descriși drept conectori de protocol care mențin relații unu-la-unu cu serverele
  - Serverele sunt prezentate mai detaliat în scenarii de implementare locală și la distanță
- **Restructurarea primitivelor**: Revizuire completă a primitivelor serverului și clientului
  - Primitivele serverului: resurse (surse de date), prompturi (șabloane), instrumente (funcții executabile) cu explicații și exemple detaliate
  - Primitivele clientului: eșantionare (completări LLM), solicitare de informații (intrare de la utilizator), jurnalizare (depanare/monitorizare)
  - Actualizat cu modelele actuale de descoperire (`*/list`), recuperare (`*/get`)și execuție (`*/call`) metodelor
- **Arhitectura protocolului**: A fost introdus un model arhitectural cu două straturi
  - Stratul de date: fundație JSON-RPC 2.0, cu gestionarea ciclului de viață și primitive
  - Stratul de transport: STDIO (local) și Streamable HTTP cu SSE (la distanță) mecanisme de transport
- **Cadru de securitate**: Principii cuprinzătoare de securitate, inclusiv consimțământul explicit al utilizatorului, protecția confidențialității datelor, siguranța execuției instrumentelor și securitatea stratului de transport
- **Modele de comunicare**: Mesajele protocolului au fost actualizate pentru a ilustra fluxurile de inițializare, descoperire, execuție și notificare
- **Exemple de cod**: Exemple actualizate pentru mai multe limbaje (.NET, Java, Python, JavaScript) pentru a reflecta modelele actuale ale SDK-ului MCP

#### Securitate (02-Security/) - Revizuire cuprinzătoare a securității  
- **Alinierea la standarde**: Aliniere completă la cerințele de securitate ale specificației MCP 2025-06-18
- **Evoluția autentificării**: Documentată evoluția de la servere OAuth personalizate la delegarea către furnizori externi de identitate (Microsoft Entra ID)
- **Analiza amenințărilor specifice IA**: Acoperire extinsă a vectorilor moderni de atac asupra IA
  - Scenarii detaliate de atac prin injectarea de prompturi, cu exemple din lumea reală
  - Mecanisme de otrăvire a instrumentelor și tipare de atac de tip „rug pull”
  - Atacuri de otrăvire a ferestrei de context și de confuzie a modelului
- **Soluții Microsoft pentru securitatea IA**: Acoperire cuprinzătoare a ecosistemului de securitate Microsoft
  - AI Prompt Shields, cu tehnici avansate de detectare, evidențiere și delimitare
  - Modele de integrare Azure Content Safety
  - GitHub Advanced Security pentru protecția lanțului de aprovizionare
- **Atenuarea avansată a amenințărilor**: Controale de securitate detaliate pentru
  - Deturnarea sesiunilor, cu scenarii de atac specifice MCP și cerințe criptografice pentru ID-urile sesiunilor
  - Probleme de tip confused deputy în scenarii proxy MCP, cu cerințe explicite de consimțământ
  - Vulnerabilități de retransmitere a tokenurilor, cu controale obligatorii de validare
- **Securitatea lanțului de aprovizionare**: Acoperire extinsă a lanțului de aprovizionare IA, incluzând modele fundamentale, servicii de încorporări, furnizori de context și API-uri terțe
- **Securitatea fundației**: Integrare îmbunătățită cu modele de securitate enterprise, inclusiv arhitectura zero trust și ecosistemul Microsoft Security
- **Organizarea resurselor**: Linkuri cuprinzătoare către resurse, clasificate după tip (Documentație oficială, standarde, cercetare, soluții Microsoft, ghiduri de implementare)

### Îmbunătățiri ale calității documentației
- **Obiective de învățare structurate**: Obiective de învățare îmbunătățite, cu rezultate specifice și aplicabile 
- **Referințe încrucișate**: Au fost adăugate linkuri între subiectele conexe de securitate și conceptele de bază
- **Informații actuale**: Toate referințele la date și linkurile către specificații au fost actualizate la standardele actuale
- **Ghid de implementare**: Au fost adăugate îndrumări specifice și aplicabile privind implementarea în ambele secțiuni

## 16 iulie 2025

### Îmbunătățiri ale README-ului și ale navigării
- Navigarea în curriculum din README.md a fost complet reproiectată
- Au fost înlocuite etichetele `<details>` cu un format mai accesibil, bazat pe tabele
- Au fost create opțiuni alternative de aspect în noul dosar „alternative_layouts”
- Au fost adăugate exemple de navigare cu carduri, file și acordeoane
- Secțiunea despre structura depozitului a fost actualizată pentru a include toate fișierele recente
- Secțiunea „Cum se utilizează acest curriculum” a fost îmbunătățită cu recomandări clare
- Linkurile către specificația MCP au fost actualizate pentru a indica adresele URL corecte
- A fost adăugată secțiunea Ingineria contextului (5.14) în structura curriculumului

### Actualizări ale ghidului de studiu
- Ghidul de studiu a fost revizuit complet pentru a se alinia la structura actuală a depozitului
- Au fost adăugate secțiuni noi despre clienții și instrumentele MCP, precum și despre serverele MCP populare
- Harta vizuală a curriculumului a fost actualizată pentru a reflecta cu exactitate toate subiectele
- Descrierile subiectelor avansate au fost îmbunătățite pentru a acoperi toate domeniile de specialitate
- Secțiunea Studii de caz a fost actualizată pentru a reflecta exemplele reale
- A fost adăugat acest jurnal cuprinzător de modificări

### Contribuții ale comunității (06-CommunityContributions/)
- Au fost adăugate informații detaliate despre serverele MCP pentru generarea de imagini
- A fost adăugată o secțiune cuprinzătoare despre utilizarea Claude în VSCode
- Au fost adăugate instrucțiuni de configurare și utilizare pentru clientul de terminal Cline
- Secțiunea despre clienții MCP a fost actualizată pentru a include toate opțiunile populare de client
- Exemplele de contribuții au fost îmbunătățite cu mostre de cod mai precise

### Subiecte avansate (05-AdvancedTopics/)
- Toate dosarele cu subiecte de specialitate au fost organizate folosind denumiri consecvente
- Au fost adăugate materiale și exemple despre ingineria contextului
- A fost adăugată documentația privind integrarea agenților Foundry
- A fost îmbunătățită documentația privind integrarea de securitate Entra ID

## 11 iunie 2025

### Crearea inițială
- Am lansat prima versiune a programei MCP pentru începători
- Am creat structura de bază pentru toate cele 10 secțiuni principale
- Am implementat Harta vizuală a programei pentru navigare
- Am adăugat proiecte demonstrative inițiale în mai multe limbaje de programare

### Noțiuni introductive (03-GettingStarted/)
- Am creat primele exemple de implementare a serverului
- Am adăugat îndrumări pentru dezvoltarea clientului
- Am inclus instrucțiuni pentru integrarea clientului LLM
- Am adăugat documentație despre integrarea cu VS Code
- Am implementat evenimente trimise de server (SSE) exemple de servere

### Concepte fundamentale (01-CoreConcepts/)
- Am adăugat o explicație detaliată a arhitecturii client-server
- Am creat documentație despre componentele esențiale ale protocolului
- Am documentat tiparele de mesagerie din MCP

## 23 mai 2025

### Structura depozitului
- Am inițializat depozitul cu o structură de directoare de bază
- Am creat fișiere README pentru fiecare secțiune principală
- Am configurat infrastructura de traducere
- Am adăugat resurse grafice și diagrame

### Documentație
- Am creat fișierul README.md inițial, cu o prezentare generală a programei
- Am adăugat CODE_OF_CONDUCT.md și SECURITY.md
- Am configurat SUPPORT.md cu îndrumări pentru a obține ajutor
- Am creat structura preliminară a ghidului de studiu

## 15 aprilie 2025

### Planificare și cadru de lucru
- Planificarea inițială a programei MCP pentru începători
- Am definit obiectivele de învățare și publicul-țintă
- Am conturat structura programei în 10 secțiuni
- Am elaborat cadrul conceptual pentru exemple și studii de caz
- Am creat exemple-prototip inițiale pentru conceptele esențiale

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->