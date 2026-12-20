# Jurnal de modificări: programa MCP pentru începători

Acest document consemnează toate modificările semnificative aduse programei Model Context Protocol (MCP) pentru începători. Modificările sunt documentate în ordine cronologică inversă (cele mai recente modificări primele).

## 10 decembrie 2026

### Actualizarea instrumentelor, exemplelor de modele și dependențelor

- A fost adăugat un [exercițiu opțional de căutare locală în cod](./03-GettingStarted/02-client/solution/python/code-lookup/README.md)
  care folosește un depozit temporar și un client și un server Python stdio. Acesta
  explică permisiunile proceselor, cache-urile locale și expunerea datelor modelului.
- Au fost actualizate îndrumările curente pentru Inspector și comenzile executabile la versiunea corectată
  [Inspector 2.18.0](./03-GettingStarted/13-mcp-inspector/README.md).
  Versiunea anterioară 2.17.0 este afectată de o
  [alertă de securitate din proiectul upstream](https://github.com/modelcontextprotocol/inspector/security/advisories/GHSA-2mr9-588x-f57x).
  Înregistrările istorice de validare păstrează versiunile pe care le-au testat.
- Au fost înlocuite exemplele de modele depreciate din configurația Foundry Toolbox
  și din [lecția despre generarea directă](./05-AdvancedTopics/mcp-sampling/README.md)
  cu `gpt-5.6-sol`. Exemplul de generare folosește nivelul de raționament din Responses API
  în locul temperaturii și explică limitele de tokenuri de ieșire.
- Au fost actualizate dependențele OpenAI, httpx2 și Azure Identity în exemplele afectate.
  Modulul 10 verifică acum consistența fișierelor lockfile și validează în CI instalările cu versiuni fixate pentru `uv` și pentru
  verificate prin hash `pip` .
- A fost fixată dependența `httpx2` din modulul 11 la `2.17.1`, compatibilă cu
  mediul de execuție Python 3.13 documentat pentru acesta, și a fost adăugată `aiohttp`, necesară pentru Azure Identity asincron.
- Au fost reparate linkurile din [lecția despre clientul C# către](./03-GettingStarted/02-client/README.md)
  exemplele oficiale de prompturi și resurse.

## 5 decembrie 2026

### Remedierea problemelor identificate pentru pregătirea lansării publice

- A fost actualizată suprascrierea imuabilă pentru `cross-spawn` la commitul versiunii upstream 7.1.1
  și au fost actualizate fișierele lockfile npm afectate pentru
  [GHSA-w3gc-668g-rf8f](https://github.com/advisories/GHSA-w3gc-668g-rf8f).
  Aceasta înlocuiește măsura anterioară de atenuare 7.1.0 pentru alerta nou publicată;
  înregistrarea datată a migrării rămâne neschimbată.
- Au fost eliminate proprietățile baggage neaprobate înainte de redirecționarea cererilor către furnizor
  și au fost respinse metodele multiple de autentificare a clientului la ambele
  endpointuri locale de token. Testele de regresie Python și TypeScript acoperă remedierile.
- A fost actualizat șablonul Microsoft pentru raportarea problemelor de securitate și au fost ignorate variantele locale
  de mediu, rezultatele de compilare imbricate și cache-urile pytest, păstrându-se
  șabloanele de mediu.
- Au fost eliminate trei fișiere MCP Apps generate din sistemul de control al versiunilor. Instrucțiunile
  exemplului construiesc acum pachetul UI înainte de pornire; compilarea curată și
  testul resursei bazat pe SDK regenerează rezultatele necesare.
- Au fost corectate rezumatele curente de conformitate, au fost actualizate dovezile pentru CI-ul exemplelor din README
  la cea mai recentă rulare pe ramura principală, cu 37/37, și au fost înlocuite două destinații nefuncționale ale insignelor Watch
  și Star. Rezultatele auditurilor datate anterior rămân neschimbate.

### Finalizarea verificării de conformitate pentru client/server

- A fost adăugat un driver Python SDK limitat la loopback pentru toate cele 32 de scenarii obligatorii
  pentru client din upstream, fără o listă de bază a eșecurilor, și au fost păstrate înregistrările traficului pentru fiecare scenariu.
- A fost adăugat un client pentru test negativ, care trebuie să eșueze exact la verificarea metadatelor lipsă.
  Testele executorului resping dovezile lipsă, testele trecute neașteptat și eșecurile fără legătură.
- A fost remediat gateway-ul Python canonic care stoca în buffer răspunsurile la abonare și au fost adăugate
  metadate de identitate pentru replici. Patru verificări trec acum, reducând lista de bază de la
  34 la 30; lacunele rămase sunt explicite și nu reprezintă o declarație de conformitate deplină.
- Remedierea ulterioară a originii loopback reduce lista de bază la 29 de verificări,
  fiecare etichetată `not implemented in lesson scope`. Fixture-ul de referință
  separat trece 37/37 de scenarii obligatorii pentru server, fără o listă de bază a eșecurilor;
  rezultatul său nu certifică exemplul din lecția despre coș.
- Au fost actualizate [documentația verificării de conformitate](./.github/conformance/README.md), lecția de
  testare, matricea de capabilități și raportul de implementare. Aceasta înlocuiește
  declarația anterioară privind verificarea exclusivă a serverului; rezultatele istorice rămân în istoricul Git.

### Păstrarea dovezilor datate de interoperabilitate la distanță

- Au fost adăugate [observații ale traficului Microsoft Learn](./03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md):
  o sondare de descoperire din iulie care a fost refuzată și o conexiune separată, explicită, pentru versiunea veche,
  care a negociat 2025-06-18 și a enumerat instrumentele. Fără apeluri de instrumente sau acreditări.
- Au fost adăugate un observator activat opțional și cinci teste offline care resping retrogradarea implicită,
  disting eșecurile de autorizare și împiedică prezentarea unui catalog vechi
  drept dovadă pentru iulie. CI-ul exemplelor le rulează din nou și când se schimbă o captură.
- Au fost actualizate matricea de capabilități și raportul de implementare, păstrându-se
  avertismentele privind endpointul găzduit Foundry și observația din 3 decembrie.

## 4 decembrie 2026

### Eliminarea lacunelor pentru producție din documentul de decizie

- Au fost adăugate laboratoare practice, fiecare cu fixture-uri locale și teste negative:
  - [Durable Tasks](./05-AdvancedTopics/mcp-tasks/README.md): activare opțională,
    handle-uri persistente, intrare `tasks/update` , intenție de anulare și
    respingerea unui apelant diferit.
  - [Politica gateway-ului](./05-AdvancedTopics/mcp-gateway-policy/README.md):
    verificarea rutării și a antetelor `Mcp-Param-*` în raport cu corpul cererii, escaladarea domeniilor de autorizare
    și contextul de trasare W3C.
  - [Modul opțional de autentificare enterprise](./05-AdvancedTopics/mcp-enterprise-auth/README.md):
    delegarea utilizatorului, acreditările clientului și schimbul EMA ID-JAG, cu
    trei destinatari distincți.
  - [Descoperirea nu înseamnă încredere](./06-CommunityContributions/discover-vs-trust/README.md):
    validare locală `server.json` , extensii Beta etichetate după stadiu și un
    modul opțional Skills care compară o abilitate de încredere cu una modificată.
  - [Migrarea unui peer din noiembrie](./03-GettingStarted/20-migrate-legacy-peer/README.md):
    urme vechi și noi, un eșec la retrogradarea implicită și un ghid de migrare
    pentru fiecare limbaj. Soluțiile Python, TypeScript, C#, Rust și Java folosesc
    aceiași peeri fixați cu propriul SDK și fiecare demonstrează că o eroare de permisiune
    nu selectează niciodată versiunea mai veche.
  - [Două replici reale](./11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md)
    și [proiectarea instrumentelor](./08-BestPractices/tool-design/README.md).
- Au fost extinse lecțiile existente:
  - 3.18 primește un flux de consimțământ în modul URL.
  - 3.19 primește deduplicare la nivel de aplicație și un instrument de înregistrare a traficului.
  - 5.4 începe acum cu argumente explicite, URI-uri de resurse și autorizare.
  - 5.6 este redenumită „Apelarea directă a unui model”.
  - Enunțurile despre ciclul de viață din 3.2 și 3.13 nu mai afirmă existența unei prime
    cereri universale.
- Lecția de bază fără stare a fost portată în Java și Rust, iar lecția despre mai multe schimburi
  de mesaje în Java. Toate cele cinci limbaje redau acum o singură transcriere comună a traficului în
  CI-ul exemplelor.
- S-a constatat că `serveStdio` din TypeScript SDK 2.4.0 încetează să verifice versiunea
  protocolului după prima cerere modernă. Exemplul TypeScript de bază fără stare
  adaugă o verificare etichetată pentru fiecare cerere, care returnează `-32022`, iar
  [ghidul de migrare TypeScript](./03-GettingStarted/20-migrate-legacy-peer/cards/typescript.md)
  explică de ce.
- Au fost actualizate exemplele și testele C# de la `ModelContextProtocol` 2.4.0 la 2.4.1.
- A fost adăugat un flux de lucru de conformitate upstream fixat la
  `@modelcontextprotocol/conformance@0.2.0-alpha.12`. Acesta rulează serverul din lecția 3.17
  comparându-l cu o listă înregistrată a eșecurilor cunoscute, cere ca un server fixture
  să treacă toate scenariile obligatorii și ca un server defect în mod intenționat
  să eșueze la verificările de versiune.
- A fost actualizat `AGENTS.md`: domeniul 00–12, matricea SDK datată și
  distincția dintre rezultatele Inspector, restaurării pachetelor și conformității.
- Au fost adăugate portări TypeScript ale
  [laboratorului de cache](./04-PracticalImplementation/caching/typescript/README.md),
  ale [laboratorului de politici pentru gateway](./05-AdvancedTopics/mcp-gateway-policy/README.md),
  și ale contractului de bază din
  [modulul opțional de autentificare enterprise](./05-AdvancedTopics/mcp-enterprise-auth/solution/typescript/README.md).
  Fiecare rulează în CI-ul exemplelor.
- Au fost adăugate urme capturate la [streamingul în timp real](./05-AdvancedTopics/mcp-realtimestreaming/README.md)
  și la [sidecar-urile de fiabilitate](./08-BestPractices/reliability-sidecars/README.md):
  „întreabă din nou mai târziu”, „anunță-mă când se schimbă catalogul” și „spune-mi cum evoluează această
  cerere”, alăturate, fiecare cu câte o urmă de eșec.
- A fost adăugată o [matrice de capabilități](./03-GettingStarted/20-migrate-legacy-peer/capability-matrix.md)
  care indică dovezile sau un motiv UNVERIFIED pentru fiecare celulă de limbaj.

### Adăugarea laboratoarelor de abonare și cache

- A fost adăugată [lecția 3.19](./03-GettingStarted/19-subscriptions/README.md) în
  Python: un flux `subscriptions/listen` cu un filtru de resurse,
  filtrul confirmat și ID-ul abonării, eliminarea din cache la `ResourceUpdated`,
  închiderea normală a serverului și reluarea ascultării cu o nouă preluare, deoarece evenimentele ratate
  nu sunt redate. Opt teste SDK rulează în CI, inclusiv pentru EOF brusc la nivelul transportului,
  o conexiune nouă, reconcilierea cache-ului învechit și actualizările după recuperare.
- A fost adăugat [laboratorul de cache](./04-PracticalImplementation/caching/README.md) în
  modulul 4: indicii `ttlMs` și `cacheScope` , moduri de cache `use`/`refresh`/`bypass` ,
  eliminarea cursorilor învechiți și stocări partajate partiționate. Partițiile private ale cache-ului
  includ acreditarea validată și contextul efectiv de autorizare,
  nu doar un ID de utilizator. Testele de regresie acoperă reducerea domeniilor de autorizare, rotația tokenurilor,
  modificările de politică și schimbările de tenant pentru același subiect.
- Au fost corectate jurnalul de mesaje Inspector (un exemplu care începe cu descoperirea, nu un
  handshake obligatoriu), `ping` și notele despre descoperire din lecția despre client,
  cerințele pentru `_meta` și elementele de consolidare OAuth din lecția de securitate, precum și
  formularea privind recuperarea abonărilor și stadiile extensiilor din ghidul din 2026-07-28.
  Bunele practici enumeră acum tipul de rezultat `task` din extensia Tasks.

### Redirecționarea cererilor fragmentate prin noul gateway

- A fost remediat gateway-ul TypeScript din lecția 3.17, care returna HTTP 500 pentru cereri fragmentate
  valide, prin eliminarea antetului transfer-encoding de intrare înainte de redirecționarea
  corpului stocat în buffer. Testele între replici trimit acum cereri fragmentate direct
  prin gateway-ul fiecărui limbaj, fără instrumentul de înregistrare a testelor.

### Corectarea dependenței de lansare a proceselor din noile exemple

- Dependența tranzitivă `cross-spawn` a ambelor exemple TypeScript noi a fost fixată la
  commitul verificat al versiunii upstream 7.1.0, în concordanță cu exemplele existente.
  Aceasta remediază [injectarea de comenzi prin fișiere batch Windows](https://github.com/advisories/GHSA-ghv9-86vm-4v8m)
  și [injectarea de argumente Windows](https://github.com/advisories/GHSA-m6qr-m48x-3xhh)
  fără a modifica versiunile fixate ale MCP SDK.

### Adăugarea exemplelor de elicitare cu mai multe schimburi de mesaje

- A fost adăugată [lecția 3.18](./03-GettingStarted/18-multi-round-trip/README.md) în
  Python, TypeScript și C#: selectarea unui stil fără date sensibile, cu decizii
  explicite ale utilizatorului, stare protejată, ID-uri noi pentru reîncercări și redarea exactă a stării.
- Au fost adăugate verificări ale capabilităților, ale acceptării/refuzului/anulării, intrărilor malformate, manipulării, expirării,
  asocierii apelantului/argumentelor și redării, folosind servere și
  clienți SDK reali. Previzualizarea este doar pentru citire; protecția stării nu impune utilizarea unică.
- Au fost adăugate linkuri către noile lecții despre elicitare și context explicit din
  [nota privind înlocuirea Sampling](./03-GettingStarted/14-sampling/README.md).
  Exemplele cu furnizori direcți rămân alternativa recomandată pentru generare.

### Adăugarea exemplelor moderne fără stare

- A fost adăugată [lecția 3.17](./03-GettingStarted/17-stateless-core/README.md) în Python,
  TypeScript și C#: descoperire reală, metadate independente pentru cereri,
  handle-uri explicite de coș asociate apelantului, documente din lista de permise și doi ascultători SDK
  în spatele unui gateway round-robin.
- Au fost adăugate teste de trafic și de client SDK pentru continuarea între replici, proprietate,
  consistența antetelor, erori de versiune și indicii pentru cache privat. Exemplul folosește
  identități didactice loopback și stocare partajată în proces, nu autentificare
  de producție sau persistență distribuită.

### Corectarea dependențelor dotenv vulnerabile

- Au fost actualizate soluțiile Python pentru clientul de model și autentificarea cu domenii de autorizare de la
  `python-dotenv==1.2.1` la `1.2.2`, prima versiune corectată pentru
  [CVE-2026-28684](https://github.com/advisories/GHSA-mf9w-mj56-hr94).
  Alerta privește urmărirea legăturilor simbolice în timpul rescrierii `.env` ; aceste
  exemple încarcă fișiere de mediu, în loc să apeleze API-urile de scriere afectate.
- Celelalte două alerte dotenv se refereau la manifestele lecției 3.14 șterse în
  stratul de eliminare. GitHub raportează acum alertele 1602/1603 ca remediate după ce eliminările
  au ajuns în ramura implicită; acestea nu au fost închise manual.

### Eliminarea exemplelor MCP independente nevalide

- A fost eliminat codul clientului Rust rămas orfan: ciclul său de viață vechi și calea
  inexistentă către un element înrudit sunt înlocuite de
  [clientul Rust modern executabil](./03-GettingStarted/02-client/solution/rust/README.md).
- Au fost eliminate codul Sampling independent al lecției 3.14, tema de produs și
  comparația duplicată între furnizorii direcți. Sampling rămâne depreciat chiar
  și în MRTR; [ce l-a înlocuit](./03-GettingStarted/14-sampling/README.md)
  conține linkuri către clienți pentru furnizori direcți, generare directă și elicitarea actuală.
- Navigarea și includerea în sample-suite au fost actualizate. Integritatea continuării,
  expirarea, legarea solicitării/de apelant și verificările de redare rămân într-un
  fixture de testare exclusiv pentru elicitation; nu este necesar niciun payload Sampling depreciat.
- Am păstrat [lecția despre noutăți](./01-CoreConcepts/mcp-2026-07-28.md),
  lecțiile din Modulul 05 despre contextul explicit și generarea directă, precum și
  intrările istorice de mai jos. Nu s-au schimbat versiunile SDK și nu s-a adăugat niciun exemplu nou în programa de studiu.
- Fișierele de traducere nu au fost editate. Eliminările exacte, linkurile înlocuitoare,
  limitele validării și sursele de regenerare sunt consemnate în
  [registrul de migrare](./working/mcp-2026-07-28-migration.md#removal-ledger).

### Auditul migrării exemplelor MCP din 2026-07-28

Un audit al fiecărui exemplu în raport cu [specificația MCP din 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28)
a constatat că depozitul folosea deja SDK-urile țintă, așadar migrarea este redusă. Inventarul
complet și rezultatele sunt în
[fișierul de lucru/mcp-2026-07-28-migration.md](./working/mcp-2026-07-28-migration.md).

- **Serverul pentru laboratoarele de baze de date (`11-MCPServerHandsOnLabs/solution`)** nu mai apelează
  funcția ajutătoare depreciată de jurnalizare a protocolului din SDK. Instrumentul de raportare înregistrează un număr de rânduri anonimizat
  la stderr prin modulul Python `logging` deoarece capabilitatea Logging
  este depreciată în specificația din 2026-07-28. Testele wire și textul în limba engleză al laboratorului
  au fost actualizate în consecință, iar suita trece acum cu avertismentele de depreciere
  tratate drept erori.
- **Serverul TypeScript stdio (`03-GettingStarted/05-stdio-server/solution/typescript`)**
  descrierea pachetului menționează acum specificația 2026-07-28 în loc de 2025-11-25.
  Codul folosea deja punctul de intrare `serveStdio` modern.
- Nu s-au schimbat versiunile SDK; versiunile fixate existente corespund deja țintelor actuale.

## 3 decembrie 2026

Intrările pentru această dată sunt enumerate începând cu cele mai recente.

### Acoperirea Microsoft Foundry Toolbox (etapele 1–3)

Fuzionat la 3 decembrie 2026 ca trei PR-uri succesive:
[#1335](https://github.com/microsoft/mcp-for-beginners/pull/1335) (etapa 1),
[#1336](https://github.com/microsoft/mcp-for-beginners/pull/1336) (etapa 2) și
[#1337](https://github.com/microsoft/mcp-for-beginners/pull/1337) (etapa 3),
fiecare construită pe cea anterioară.

- **Am explicat diferențele dintre Foundry Toolkit, Toolbox și puntea MCP** în lecția 3.7 și
  lecția 5.13. Am adăugat intrări de glosar interconectate pentru Foundry Toolkit, Foundry
  Toolbox și puntea MCP, ducând
  [glosarul](./00-Introduction/glossary.md) la 45 de termeni (#1335).
- **Am adăugat lecția opțională 3.16,
  [Ce este Foundry Toolbox?](./03-GettingStarted/16-foundry-toolbox/README.md)**,
  marcată *Opțională – necesită cloud*. Aceasta enumeră instrumentele unui toolbox cu MCP
  Inspector și un client Python, explică faptul că `require_approval=always`
  nu blochează un apel la endpoint și include pași de curățare. Testele offline
  se găsesc în `03-GettingStarted/tests/python/test_toolbox.py`; testele live
  cu un toolbox real nu au fost efectuate (#1336).
- **Am adăugat lecția opțională 5.18,
  [Agent găzduit cu Foundry Toolbox](./05-AdvancedTopics/mcp-foundry-toolbox/README.md)**,
  marcată *Opțională – necesită cloud*, cu exemple doar în Python și .NET. Un
  apelant îi cere utilizatorului aprobarea înainte de orice instrument care o necesită și refuză apelul dacă nimeni nu poate răspunde. Lecția tratează și fixarea versiunilor, căutarea instrumentelor și
  autentificarea în numele utilizatorului, etichetează funcționalitățile Preview și include
  pași de curățare. Testele offline de aprobare rulează în CI
  cu pytest pentru Python și un executor de teste rapide (pentru .NET
  ; testele live cu un toolbox real nu au fost efectuate)Au fost enumerate ambele lecții ca
  (#1337).
- **Opțională – necesită cloud *în README-ul rădăcină,*** ghidul de studiu și listele de lecții din Modulele 03 și 05. Fiecare intrare
  precizează că lecția necesită resurse Azure
  cu plată (. Registrul de validare a exemplelor)include acum exemplul Python din lecția 3.16 și proiectele .NET din lecția
  (`.github/samples.json`) 5.18, iar Dependabot verifică pachetele NuGet din
  Validarea ramurii principale
  `05-AdvancedTopics`.
- **La:** commitul `main` , `8c13e61`rularea de validare a exemplelor
  [a trecut toate cele 31 de joburi](https://github.com/microsoft/mcp-for-beginners/actions/runs/47199705659)
  un job de selecție și 30 de joburi pentru proiectele cu exemple (. Acestea)includ testele Python din Modulul 03, care acoperă lecția 3.16, precum și joburile Python și .NET pentru lecția 5.18. Rularea
  CodeQL
  a trecut toate cele șase analize de limbaje. Rulările de validare a exemplelor pentru cele două commituri de îmbinare anterioare au fost anulate deoarece fluxul de lucru anulează o rulare în curs
  [când sosește un push mai nou. Testele exemplelor rulează offline; niciunul nu a folosit un toolbox live, resurse Azure sau un model implementat.](https://github.com/microsoft/mcp-for-beginners/actions/runs/47199704093)
  Compatibilitatea Toolbox cu MCP
  nu a fost testată în acest
  curs. Problema de urmărire,
  , a fost
- închisă cu o notă că validarea este urmărită împreună cu echipa Toolbox. Aici nu este consemnat niciun rezultat al unui test de compatibilitate. `2026-07-28` Modificările sursei în limba engleză necesită retraducere automată, inclusiv pentru noua
  lecție și fișierele README ale exemplelor. Traducerile generate și imaginile traduse
  [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334)nu au fost editate.
  Parcursul de învățare pentru începători și starea actuală
  Îmbinat în PR-uri
- până la
  , câte un
  PR pentru fiecare domeniu. A fost în principal o modificare de documentație, dar patru dintre PR-uri au modificat și cod, notebookuri sau teste

### enumerate mai jos

Am reorientat README-ul rădăcină [#1318](https://github.com/microsoft/mcp-for-beginners/pull/1318)
către un ghid de pornire rapidă, obiective de învățare, un parcurs de învățare în cinci etape, nivelul și estimările de timp, precum și cunoștințele de bază necesare. [#1332](https://github.com/microsoft/mcp-for-beginners/pull/1332)Materialele despre starea mentenanței au fost mutate din textul destinat cursanților în acest
jurnal de modificări și în
raportul de remediere (Am adăugat un glosar).

- **cu 42 de termeni de bază în** și am actualizat
  ghidul de studiu
  cu parcursuri de învățare, inclusiv o
  rută accelerată [00, 01, 03.01, 03.02, 03.13, apoi 02](./REMEDIATION_REPORT.md).
- **cu estimări de timp.** Am revizuit toate cele 13 module
  [`00-Introduction/glossary.md`](./00-Introduction/glossary.md) pentru începători, cu obiective,
  cerințe preliminare și pași următori mai clari. PR-ul fiecărui modul enumeră sursele în limba engleză [modificate.](./study_guide.md) Am modificat codul și testele odată cu lecțiile
  Apelurile de instrumente sugerate de model necesită acum aprobare în soluțiile pentru clientul LLM (pentru toate cele cinci limbaje, iar lecția MCP Apps etichetează controalele) Soluția TypeScript simple-auth gestionează fișierele cu tokenuri într-un modul dedicat
- **și include teste pentru tokenuri (00-12)** Am adăugat un test pentru calculatorul Python
  și un
  test documentar pentru laboratorul de baze de date
- **Am revizuit două notebookuri din Modulul 05:**
  - și am actualizat registrul de validare a exemplelor
    și testele aferente
    (#1332).
  - Validarea ramurii principale
    La (#1332).
  - commitul
    (`03-GettingStarted/samples/python/test_calculator.py`, #1325) ,
    rularea de validare a exemplelor
    (`11-MCPServerHandsOnLabs/solution/tests/test_documents.py`, #1329).
  - a trecut toate cele 29 de joburi (#1323) un job de selecție și 28 de joburi pentru proiectele cu exemple
    , iar (`.github/samples.json`) rularea CodeQL (#1332).
- **a trecut toate cele șase analize de limbaje. Aceste numărători acoperă doar fluxurile de lucru respective.:** Ele nu dovedesc că fiecare fragment de cod din lecții rulează și nu acoperă furnizori live, instrumente grafice sau tehnologii de asistare, confidențialitatea fișierelor cu tokenuri în Windows `main` sau închiderea vreunei alerte de securitate. `5fea3b7`Modificările sursei în limba engleză necesită retraducere automată. Nu au fost publicate modificări de traducere
  [de la 2 decembrie, așadar copiile traduse ar putea să nu reflecte aceste](https://github.com/microsoft/mcp-for-beginners/actions/runs/47148374840)
  actualizări. Traducerile generate și imaginile traduse nu au fost editate. (Migrarea MCP din 2026-07-28, acoperirea CI și actualizările dependențelor)Îmbinat la 3 decembrie 2026 în PR-uri
  [până la](https://github.com/microsoft/mcp-for-beginners/actions/runs/47148371357)
  Am migrat lecțiile și exemplele proprii din modulele 00-12
  la MCP
  : solicitări fără stare,
  metadatele solicitării,
- și îndrumările revizuite privind autorizarea și securitatea. PR-urile modulelor:
  , și
  Am înlocuit exemplele învechite sau nesuportate

### API-uri inventate, canale secundare vechi

și afirmații nesuportate despre statistici și conformitate
[#1277](https://github.com/microsoft/mcp-for-beginners/pull/1277) cu exemple actuale executabile.
[#1302](https://github.com/microsoft/mcp-for-beginners/pull/1302).

- **Am îmbinat actualizările dependențelor specifice modulelor** pentru modulele 02, 03, 04 și
  `2026-07-28`, și `server/discover`. Migrarea
  `resultType`completă din Modulul 04 în
  1301 înlocuiește actualizarea minimală [#1293](https://github.com/microsoft/mcp-for-beginners/pull/1293) (00),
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
  [#1283](https://github.com/microsoft/mcp-for-beginners/pull/1283) (11)1282.
  [#1288](https://github.com/microsoft/mcp-for-beginners/pull/1288) (12).
- **Am adăugat validarea exemplelor și acoperirea actualizărilor** (în
  PR) : un registru de exemple, validare nativă filtrată după căile modificate, detectarea manifestelor și acoperire Dependabot. A fost adăugat și
  raportul de remediere
- **Comenzile lipsă, codurile de ieșire diferite de zero și descoperirea unui set gol de teste duc la eșec, nu la omiterea testelor.** Am îmbinat actualizările documentelor istorice
  10 ([#1278](https://github.com/microsoft/mcp-for-beginners/pull/1278),
  [#1279](https://github.com/microsoft/mcp-for-beginners/pull/1279),
  [#1282](https://github.com/microsoft/mcp-for-beginners/pull/1282)în
  [#1277](https://github.com/microsoft/mcp-for-beginners/pull/1277))PR
  Am îmbinat actualizările de rutină ale dependențelor #2.1.0 în #exemplul de autentificare DCR CIMD
- **, părintele starter Spring Boot 4.2.0** și pydantic, httpx și python-dotenv
  [1314 până la #1281](https://github.com/microsoft/mcp-for-beginners/pull/1281)Patch-urile îmbinate nu demonstrează că alertele de securitate GitHub sunt închise.
  Mentenanții ar trebui să confirme starea alertelor, scanarea secretelor și setările CodeQL efective cu acces autorizat la fila Security. Detaliile nu sunt incluse în acest
  fișier public. [Linie de bază istorică și navigare pentru remediere](./REMEDIATION_REPORT.md).
  Am marcat
  raportul de audit
- **drept o linie de bază istorică din 2 decembrie** fără a rescrie numărătorile sau rezultatele originale ale exemplelor.
  [Am adăugat un link către #1280](https://github.com/microsoft/mcp-for-beginners/pull/1280).
- **raportul de remediere:** `@modelcontextprotocol/node` pentru modificările ulterioare, acoperirea actuală a verificărilor și blocajele rămase. Acest
  document complementar a fost îmbinat în/PR (#1304)Am clarificat responsabilitățile gazdei, clientului, serverului și modelului în README-ul rădăcină și în ghidul de studiu. Versiunile SDK singure nu demonstrează conformitatea. (#1313),
  Am consemnat ca informație istorică instantaneul paginat al alertelor Dependabot de la începutul zilei de 3 decembrie (#înregistrări returnate, dintre care una era deja remediată #1317).
- nu starea actuală a alertelor. Patch-urile deschise nu înseamnă închiderea efectivă a alertelor; setările de scanare a secretelor și de securitate, la care nu s-a putut accesa, rămân neverificate.
  2 decembrie 2026
  Auditul validării și clarificări de protocol
  Am adăugat un

### raport de audit

- datat, cu o [linie de bază din surse oficiale, inventarul exemplelor, rezultatele observate ale comenzilor, lacunele de acoperire și](./AUDIT_REPORT.md) acțiuni ulterioare prioritizate. Acesta este un audit parțial, nu o certificare de securitate
  și nici o afirmație că fiecare exemplu funcționează.
- Am corectat exemplul [MRTR, câmpurile obligatorii pentru rezultat și cache,](./REMEDIATION_REPORT.md) eliminările transportului, cerințele de descoperire și verificările emitentului răspunsului de autorizare. Am clarificat protecția integrității și legarea de apelant pentru starea reflectată.
  Am diferențiat exemplele SDK vechi păstrate intenționat de disponibilitatea SDK-urilor actuale și am corectat etichetele Tasks și SSE din ghidul de studiu.
  Am corectat etichetele Tasks și SSE din ghidul de studiu.
  [Am diferențiat exemplele SDK vechi păstrate intenționat de disponibilitatea SDK-urilor actuale și am corectat etichetele Tasks și SSE din ghidul de studiu. #1281](https://github.com/microsoft/mcp-for-beginners/pull/1281).
- Am diferențiat exemplele SDK vechi păstrate intenționat de disponibilitatea SDK-urilor actuale și am corectat etichetele Tasks și SSE din ghidul de studiu.
  Am diferențiat exemplele SDK vechi păstrate intenționat de disponibilitatea SDK-urilor actuale și am corectat etichetele Tasks și SSE din ghidul de studiu.
- Am diferențiat exemplele SDK vechi păstrate intenționat de disponibilitatea SDK-urilor actuale și am corectat etichetele Tasks și SSE din ghidul de studiu. (185
  Am diferențiat exemplele SDK vechi păstrate intenționat de disponibilitatea SDK-urilor actuale și am corectat etichetele Tasks și SSE din ghidul de studiu.) Am diferențiat exemplele SDK vechi păstrate intenționat de disponibilitatea SDK-urilor actuale și am corectat etichetele Tasks și SSE din ghidul de studiu.
  Am diferențiat exemplele SDK vechi păstrate intenționat de disponibilitatea SDK-urilor actuale și am corectat etichetele Tasks și SSE din ghidul de studiu.
  Am diferențiat exemplele SDK vechi păstrate intenționat de disponibilitatea SDK-urilor actuale și am corectat etichetele Tasks și SSE din ghidul de studiu.

## 2 decembrie 2026

### Auditul validării și clarificări de protocol

- Am adăugat un [raport de audit](./AUDIT_REPORT.md) datat, cu o
  linie de bază din surse oficiale, inventarul exemplelor, rezultatele observate ale comenzilor, lacunele de acoperire și
  acțiuni ulterioare prioritizate. Acesta este un audit parțial, nu o certificare de securitate
  și nici o afirmație că fiecare exemplu funcționează.
- Am corectat exemplul `2026-07-28` MRTR, câmpurile obligatorii pentru rezultat și cache,
  eliminările transportului, cerințele de descoperire și verificările emitentului răspunsului de autorizare. Am clarificat protecția integrității și legarea de apelant pentru starea reflectată.
  Am diferențiat exemplele SDK vechi păstrate intenționat de disponibilitatea SDK-urilor actuale și am corectat etichetele Tasks și SSE din ghidul de studiu.
- Am diferențiat exemplele SDK vechi păstrate intenționat de disponibilitatea SDK-urilor actuale și am corectat etichetele Tasks și SSE din ghidul de studiu.
  Am diferențiat exemplele SDK vechi păstrate intenționat de disponibilitatea SDK-urilor actuale și am corectat etichetele Tasks și SSE din ghidul de studiu.
- Au fost pregătite remedieri separate, cu dependențe și calculatoare specifice fiecărui modul; starea
  verificării și a integrării lor este consemnată în raportul de audit și, pentru
  migrarea ulterioară, în [raportul de remediere](./REMEDIATION_REPORT.md).
- Tot pe 2 decembrie a fost integrată și o modificare: clientul Python urmează acum
  paginarea catalogului de instrumente ([#1270](https://github.com/microsoft/mcp-for-beginners/pull/1270)),
  legăturile defecte către resursele de securitate avansată au fost reparate
  ([#1271](https://github.com/microsoft/mcp-for-beginners/pull/1271)), exemplele Python
  au fost aliniate la versiunile acceptate ale SDK-ului MCP
  ([#1272](https://github.com/microsoft/mcp-for-beginners/pull/1272)), iar
  au fost integrate actualizări de rutină ale dependențelor (#1257 până la #1269 și #1273 până la
  #1276).
- Modificările sursei în limba engleză necesită retraducere automată. Traducerile generate
  și imaginile traduse nu au fost modificate.

## 9 septembrie 2026

### Alinierea finală la specificația MCP din 2026-07-28

Curriculumul în limba engleză a fost actualizat de la îndrumările pentru versiunea-candidat și `2025-11-25`
versiunea de bază la specificația MCP `2026-07-28` finală.

- **S-au actualizat**: referințele la versiunea curentă, linkurile către specificație, recomandările pentru
  cereri fără stare, `server/discover`antetele Streamable HTTP și ciclul de viață al extensiei Tasks în 38 de fișiere de documentație în limba engleză.
  extensiei în 38 de fișiere de documentație în limba engleză.
- **S-a corectat**: Elicitation folosește acum `elicitation/create`, Sampling folosește
  `sampling/createMessage`, iar `InputRequiredResult.resultType` folosește
  `"input_required"`.
- **S-a înlocuit**: lecția inexactă despre starea conversației Root Context cu o
  lecție despre Roots, conformă protocolului, care abordează indiciile informative despre sistemul de fișiere,
  fluxul actual cu mai multe schimburi, limitele de securitate și opțiunile de migrare.
- **S-a clarificat**: că Roots, Sampling, Logging și Dynamic Client Registration sunt
  învechite în `2026-07-28`, iar înlocuitorii recomandați și cea mai apropiată
  dată de eliminare sunt documentate.
- **S-au etichetat**: mostrele care încă depind de MCP `2025-11-25`, HTTP+SSE,
  schimburile de inițializare sau sesiunile de protocol sunt păstrate ca exemple de
  compatibilitate cu versiuni anterioare, nu sunt prezentate drept implementări actuale.
- **Îndrumări de securitate**: Ghidurile de securitate independente au fost actualizate pentru a utiliza
  autorizarea per cerere și identificatori expliciți ai stării aplicației, în locul
  ID-urilor de sesiune de protocol eliminate. Client ID Metadata Documents sunt acum
  metoda de înregistrare preferată, iar DCR este documentată doar pentru compatibilitate.
- **Materiale de sprijin**: Au fost actualizate ghidul de studiu, lista de verificare pentru colaboratori,
  studiul de caz Publora și studiul de caz APIM. Ghidul APIM recomandă acum
  punctul final Streamable HTTP actual `/mcp` în locul celui învechit `/sse`.
- **Linkuri canonice**: Adresele URL retrase și preliminare ale specificațiilor din fișierele Markdown sursă în limba engleză au fost înlocuite
  cu linkuri către versiuni, păstrând `2026-07-28` linkurile explicite
  către versiunile vechi acolo unde un exemplu este fixat la instrumente mai vechi.
- **Nume de fișiere stabile**: Ghidul pentru specificația finală și două ghiduri de securitate au fost redenumite pentru a elimina sufixele aferente versiunilor-candidat și anilor, apoi
  toate hyperlinkurile în limba engleză au fost actualizate
  către căile stabile.
- **Exemplu nou de autorizare**: A fost adăugat un server de resurse MCP
  [TypeScript `2026-07-28` testat](./02-Security/samples/cimd-dcr-auth/README.md)
  care compară Client ID Metadata Documents, metoda preferată, cu alternativa Dynamic
  Client Registration învechită. Exemplul include descoperirea RFC 9728, validarea JWKS,
  domenii de aplicare per instrument, douăsprezece teste și un ghid de configurare Auth0.
- **Domeniul traducerii**: Au fost editate doar fișierele sursă în limba engleză; traducerile generate
  și imaginile traduse rămân neschimbate, deoarece sunt traduse automat.

## 29 iulie 2026

### Însoțitor nou pentru modulul 08: sidecar-uri de fiabilitate și reîncercări sigure

A fost adăugată o lecție însoțitoare, independentă de furnizor, pentru instrumentele MCP care produc efecte în lumea reală,
aliniată la specificația `2026-07-28` finală.

- **Nou**: Lecția însoțitoare despre [sidecar-ul de fiabilitate][reliability-sidecar]
  folosește o singură poveste despre un tichet de asistență, două diagrame Mermaid și un flux decizional pentru reîncercări
  ca să explice cheile stabile ale operațiilor, admiterea atomică a duplicatelor,
  reconcilierea, dovezile și limitele extensiei Tasks.
- **Nou**: Un exercițiu Python cu biblioteca standard și SQLite, bazat pe injectarea defecțiunilor,
  folosește depozite separate pentru operații și tichete pentru a demonstra pierderea unui răspuns
  după confirmarea unui efect extern. Șase teste deterministe acoperă duplicarea naivă,
  recuperarea controlată după repornire, conflictele dintre încărcături, rezultatele memorate în cache,
  revendicările active și admiterea concurentă a duplicatelor.
- **Actualizat**: Modulul 08 face acum trimitere la lecția însoțitoare, identifică modelul
  final `2026-07-28` de cereri fără stare, diferențiază observabilitatea OpenTelemetry
  de funcționalitatea de jurnalizare MCP învechită și limitează exemplul său generic
  de reîncercare la operațiile doar pentru citire.
- **Opțional**: Lecția asociază conceptele portabile cu o singură
  implementare comunitară etichetată, fără a include serviciul găzduit sau apelurile de rețea ca parte a
  exercițiului.

[reliability-sidecar]: ./08-BestPractices/reliability-sidecars/README.md

## 2 iulie 2026

### Lecție nouă: versiunea-candidat a specificației MCP 2026-07-28

A fost adăugată o prezentare a viitoarei `2026-07-28` versiuni-candidat a specificației MCP (anunțate pe 21 mai 2026; lansarea finală este programată pentru 28 iulie 2026), rezumată pe baza [articolului oficial de pe blog cu anunțul](https://blog.modelcontextprotocol.io/posts/2026-07-28-release-candidate/). Versiunea de bază a curriculumului rămâne **Specificarea MCP 2025-11-25** până la lansarea noii versiuni, așadar aceasta este prezentată ca îndrumare pentru viitor, nu ca rescriere a lecțiilor existente.

- **Nou**: [01-CoreConcepts/mcp-2026-07-28.md](./01-CoreConcepts/mcp-2026-07-28.md) — o lecție completă despre nucleul protocolului fără stare (eliminarea schimbului de `initialize` handshake și `Mcp-Session-Id`), noile antete de `Mcp-Method`/`Mcp-Name` rutare, `ttlMs`/`cacheScope` metadatele de memorare în cache, W3C Trace Context în `_meta`, cadrul formal pentru extensii, (MCP Apps și noua extensie Tasks), șase SEP-uri de consolidare a autorizării, deprecierea Roots/Sampling/și Logging, precum și trecerea la JSON Schema 2020-12 completă pentru schemele instrumentelor.
- **Actualizat** cu note despre evoluțiile viitoare, care trimit la noua lecție:
  - [01-CoreConcepts/README.md](./01-CoreConcepts/README.md): nota privind versiunea protocolului, secțiunile Sampling/Roots/Logging/Tasks și „Ce urmează”
  - [02-Security/README.md](./02-Security/README.md): notă despre consolidarea autorizării
  - [03-GettingStarted/06-http-streaming/README.md](./03-GettingStarted/06-http-streaming/README.md): notă despre transportul fără stare
  - [03-GettingStarted/14-sampling/README.md](./03-GettingStarted/14-sampling/README.md): notă despre deprecierea Sampling
  - [05-AdvancedTopics/mcp-protocol-features/README.md](./05-AdvancedTopics/mcp-protocol-features/README.md): notă despre deprecierea Logging și extensia Tasks
  - [05-AdvancedTopics/mcp-transport/README.md](./05-AdvancedTopics/mcp-transport/README.md): notă despre rutarea/sesiunilor fără stare
  - [README.md](./README.md): notă „Privind în perspectivă” în secțiunea despre specificație și o nouă `1.1` intrare în tabelul modulelor curriculumului
  - [study_guide.md](./study_guide.md): punct cu informații despre evoluțiile viitoare în prezentarea generală a noțiunilor de bază și o notă datată ca addendum
  - [03-GettingStarted/11-simple-auth/README.md](./03-GettingStarted/11-simple-auth/README.md): notă despre `mcp-session-id` harta transportului, înaintea modelului de cereri fără stare
  - [05-AdvancedTopics/README.md](./05-AdvancedTopics/README.md): notă în prezentarea generală a modulului despre Root Contexts/și deprecierea Sampling, precum și extensia Tasks
  - [05-AdvancedTopics/mcp-security/README.md](./05-AdvancedTopics/mcp-security/README.md): notă despre consolidarea autorizării

## 24 iunie 2026

### Lecție nouă: utilizarea MCP în aplicația Copilot

- [Secțiunea Instrumente](./12-tooling/README.md) A fost adăugată secțiunea despre instrumente.
- [MCP în aplicația Copilot](./12-tooling/01-copilot-app/README.md)

## 16 iunie 2026

### Alinierea la specificația MCP și validarea exemplelor

Curriculumul a fost validat în raport cu **Specificarea MCP 2025-11-25** actuală și cu cele mai recente SDK-uri oficiale; apoi, referințele rămase la specificații învechite au fost corectate și s-a confirmat că exemplele de bază încă se construiesc și rulează.

#### Corectarea versiunilor specificației (2025-06-18 / 2025-03-26 → 2025-11-25)

Conținutul în limba engleză a fost actualizat acolo unde încă prezenta o revizie mai veche a specificației drept *versiunea/cea mai recentă* standardă, iar linkurile au fost redirecționate către căile canonice `modelcontextprotocol.io` ale specificațiilor:
- **05-AdvancedTopics/mcp-security/README.md**: Au fost actualizate bannerul „Standardul actual”, introducerea, titlul principiilor de bază de securitate, titlul cerințelor obligatorii, secțiunea Microsoft Entra ID, linkurile din Referințe și resurse și notificarea finală de securitate (8 referințe) la 2025-11-25
- **05-AdvancedTopics/mcp-transport/README.md**: Au fost actualizate linkul către specificație din Resurse suplimentare și bannerul „Standardul actual” la 2025-11-25
- **05-AdvancedTopics/mcp-realtimesearch/README.md**: A fost înlocuit linkul învechit către `2025-03-26` security-and-trust cu pagina actuală de bune practici de securitate 2025-11-25
- **03-GettingStarted/14-sampling/README.md**: Linkul către documentația oficială Sampling a fost actualizat la 2025-11-25
- **03-GettingStarted/05-stdio-server/README.md**: Au fost actualizate referința la specificația MCP actuală, formulată la timpul prezent, și linkul către specificație din Resurse suplimentare la 2025-11-25 (notele istorice despre deprecierea SSE au fost păstrate pentru acuratețe)

#### Validarea exemplelor în raport cu SDK-urile actuale

- **TypeScript (03-GettingStarted/01-first-server/solution/typescript)**: `npm install` a fost rezolvat `@modelcontextprotocol/sdk@1.29.0`; `tsc --noEmit` a trecut fără erori de tip — API-urile existente `McpServer`/`StdioServerTransport` rămân valide
- **Python (03-GettingStarted/01-first-server/solution/python)**: A fost validat într-un mediu izolat `.venv` cu `mcp[cli]` (1.27.2); `py_compile` a trecut și `FastMCP.list_tools()` a returnat corect `add` și `subtract` instrumentele
- S-a confirmat că toate intervalele de versiuni ale `@modelcontextprotocol/sdk` exemplelor (`>=1.26.0` / `^1.26.0` / `^1.27.0`) se rezolvă fără probleme la versiunea curentă a `1.29.0` fără modificări incompatibile ale API-ului

#### Alinierea versiunilor dependențelor (remedierea diferențelor dintre versiuni)

Versiunile fixate învechite ale SDK-urilor au fost actualizate, astfel încât fiecare exemplu să utilizeze versiunea curentă MCP, conform convenției la nivelul întregului depozit:
- **03-GettingStarted/05-stdio-server/solution/typescript/package.json**: S-a actualizat `@modelcontextprotocol/sdk` din `^1.8.0` → `>=1.26.0` și s-a actualizat descrierea învechită a pachetului la `"updated for MCP 2025-06-18"` descrierea pachetului la `"aligned with MCP Specification 2025-11-25"`
- **10-StreamliningAIWorkflows.../lab3/code/weather_mcp/pyproject.toml** și **lab4/code/github_mcp_server/pyproject.toml**: S-a actualizat versiunea fixată exactă `mcp==1.23.0` → `mcp>=1.26.0`; s-au regenerat ambele `uv.lock` fișiere (`uv lock`) astfel încât fișierele de blocare a versiunilor să folosească versiunea curentă a `mcp 1.27.2` și să rămână sincronizate cu fișierele manifest

#### Analiza lacunelor din curriculum — acoperirea celor mai recente funcționalități ale specificației

S-a verificat că curriculumul acoperă deja toate primitivele introduse/sau extinse în MCP 2025-11-25, deci nu mai există lacune de conținut:
- **Sampling**: Lecția 03-GettingStarted/14-sampling și 05-AdvancedTopics/mcp-sampling
- **Elicitation (inclusiv modul URL)**: Documentat în 01-CoreConcepts și 05-AdvancedTopics/mcp-protocol-features
- **Roots**: Documentat în 00-Introduction, 01-CoreConcepts și 05-AdvancedTopics/mcp-root-contexts
- **Tasks (operații experimentale, de lungă durată)**: Documentate în 01-CoreConcepts și 05-AdvancedTopics/mcp-protocol-features
- **Adnotări ale instrumentelor** (`readOnlyHint` / `destructiveHint`): documentate în 01-CoreConcepts și 05-AdvancedTopics/mcp-protocol-features

### Consolidarea securității și remedierea vulnerabilităților dependențelor

A fost efectuată o verificare completă de securitate pentru fiecare manifest de dependențe și codul sursă al exemplelor, apoi au fost remediate toate avertizările npm raportate și o problemă la nivel de cod. După remediere, `npm audit` rapoartele indică **0 vulnerabilități** în fiecare director auditat.

#### Vulnerabilități ale dependențelor npm (tranzitive) — remediate

Au fost auditate toate cele 15 `package-lock.json` fișiere incluse în depozit. Vulnerabilitățile erau limitate la dependențele tranzitive aduse de instrumentul MCP Inspector pentru dezvoltare, clientul OpenAI și SDK-ul MCP; toate au fost remediate fără a afecta exemplele:
- **10-StreamliningAIWorkflows.../lab4/code/github_mcp_server/inspector** și **lab3/code/weather_mcp/inspector**: Actualizat `@modelcontextprotocol/inspector` (`0.16.6` / `0.14.1` → `0.22.0`), ceea ce a eliminat vulnerabilitățile incluse în pachetul `ajv`, `brace-expansion`, `diff`, `path-to-regexp` și `ws` o intrare npm `overrides` pentru a impune versiunea corectată `shell-quote@1.8.4` și a elimina vulnerabilitatea critică rămasă semnalată de `concurrently`; am regenerat ambele fișiere de blocare (acum 0 vulnerabilități)
- **03-GettingStarted/samples/typescript**: `npm audit fix` a actualizat dependența tranzitivă `qs` (moderată) la o versiune corectată
- **03-GettingStarted/samples/javascript**: `npm audit fix` a actualizat dependența tranzitivă `hono` (moderată) la o versiune corectată
- **03-GettingStarted/03-llm-client/solution/typescript**: `npm audit fix` a actualizat dependența tranzitivă `form-data` (ridicată) la o versiune corectată
- **03-GettingStarted/11-simple-auth/solution/typescript**: Am generat fișierul lipsă `package-lock.json` astfel încât proiectul să poată fi reprodus și auditat (0 vulnerabilități)

#### Remediere de securitate la nivel de cod (OWASP A03: Injection)

- **10-StreamliningAIWorkflows.../lab4/code/github_mcp_server/src/server.py**: S-a eliminat `shell=True` din instrumentul `open_in_vscode` anterior. Acesta `subprocess.run(["start", "", vscode_path, folder_path], shell=True)` permitea interpretarea metacaracterelor shell dintr-o cale de dosar de către `cmd.exe` (vector de injectare a comenzilor). Acum lansează fișierul rezolvat `Code.exe` direct, cu dosarul ca argument — fără shell — ceea ce este echivalent funcțional și sigur

#### Auditul dependențelor Python

- S-au auditat toate seturile de cerințe Python cu `pip-audit`. `05-AdvancedTopics` și `03-GettingStarted/samples/python` s-a raportat **nicio vulnerabilitate cunoscută** (intervalele lor `mcp` / `httpx` / `pydantic` / `python-dotenv` se rezolvă la versiuni corectate actuale)
- **09-CaseStudy/docs-mcp/solution/python/requirements.txt**: `pip-audit` a semnalat dependența tranzitivă **`werkzeug` 3.1.1** cu trei avertismente `safe_join` de tip DoS prin nume de dispozitive Windows — `CVE-2025-66221`, `CVE-2026-21860`, iar `CVE-2026-27199` (toate au fost remediate în 3.1.6). S-a adăugat o constrângere explicită de securitate `werkzeug>=3.1.6` pentru a obține versiunea corectată; s-a verificat că acea constrângere se rezolvă fără probleme cu `chainlit` / `mcp` / `semantic-kernel` stiva

### Rebrandingul numelui produsului

Tot conținutul programului a fost actualizat pentru a reflecta rebrandingul produsului Microsoft:

#### Azure AI Foundry → Microsoft Foundry
- **SUPPORT.md**: Linkul comunității Discord actualizat
- **AGENTS.md**: Referința la serverul Discord actualizată
- **README.md**: Referințele la ecosistemul tehnologic actualizate
- **study_guide.md**: Referințele la studiile de caz actualizate
- **05-AdvancedTopics/README.md**: Titlul și descrierea Modulului 5.13 actualizate
- **05-AdvancedTopics/mcp-integration/README.md**: Antetul secțiunii și descrierea actualizate
- **05-AdvancedTopics/mcp-foundry-agent-integration/README.md**: Titlul complet al modulului și conținutul actualizate
- **05-AdvancedTopics/mcp-security-entra/README.md**: Linkul de referință încrucișată actualizat
- **07-LessonsfromEarlyAdoption/README.md**: Referințele la studiile de caz actualizate
- **07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md**: Antetul, insignele și capabilitățile Secțiunii 9 actualizate
- **08-BestPractices/README.md**: Linkul comunității Discord actualizat
- **09-CaseStudy/docs-mcp/solution/scenario3/README.md**: Referința la canalul Discord actualizată
- **09-CaseStudy/docs-mcp/solution/python/README.md**: Referința la implementarea modelului actualizată
- **11-MCPServerHandsOnLabs/00-Introduction/README.md**: Tabelul Servicii AI actualizat
- **11-MCPServerHandsOnLabs/03-Setup/README.md**: Referințele la resurse actualizate

#### AI Toolkit / AITK → Extensia Microsoft Foundry Toolkit pentru VS Code
- **README.md**: Referințele principale din programa de studiu actualizate
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md**: Titlul modulului, prezentarea generală și toate antetele modulului actualizate
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab1/README.md**: Titlul, obiectivele de învățare, instrucțiunile de configurare și resursele actualizate
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/README.md**: Titlul, obiectivele de învățare, tabelul gazdelor MCP și referințele încrucișate actualizate
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md**: Titlul, insignele, cerințele preliminare și resursele actualizate
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/README.md**: Referințele la Agent Builder și linkul pentru feedback actualizate
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/README.md**: Cerințele preliminare și referințele la extensii actualizate

---

## 11 aprilie 2026

### Lecție nouă, remedieri ale documentației și actualizări ale dependențelor

#### Conținut nou adăugat în programa de studiu

**Modulul 05 - Subiecte avansate**
- **Lecția 5.17: Raționament adversarial cu mai mulți agenți folosind MCP** (`05-AdvancedTopics/mcp-adversarial-agents/README.md`): Ghid cuprinzător nou despre modelul dezbaterii adversariale pentru sisteme cu mai mulți agenți
  - Diagramă de arhitectură Mermaid: doi agenți → server MCP partajat → transcrierea dezbaterii → arbitru → verdict
  - Server MCP partajat de instrumente (`web_search` + `run_python`) implementat în Python și TypeScript
  - Mesaje de sistem opuse (PENTRU / ÎMPOTRIVĂ / Arbitru) cu cerințe explicite privind utilizarea instrumentelor
  - Orchestratorul dezbaterii în Python, TypeScript și C# care gestionează rundele și direcționează argumentele
  - MCP `ClientSession` integrarea orchestratorului cu apeluri reale către instrumente
  - Tabel cu cazuri de utilizare (detectarea halucinațiilor, modelarea amenințărilor, revizuirea proiectării API-urilor, verificarea faptelor, selectarea tehnologiei)
  - Considerații de securitate: execuție izolată, validarea apelurilor la instrumente, limitarea frecvenței, înregistrarea auditului
  - Exercițiu structurat cu trei scenarii practice (revizuirea codului, decizia de arhitectură, moderarea conținutului)

#### Remedieri ale documentației

**Modulul 03 - Noțiuni introductive**
- **05-stdio-server/README.md**: Exemplul incomplet de server TypeScript stdio a fost remediat — s-a adăugat instanțierea lipsă a transportului (`new StdioServerTransport()`) și `server.connect(transport)` apelul, pentru a corespunde exemplelor Python și .NET din aceeași secțiune
- **14-sampling/README.md**: Greșeala de tipar a fost remediată — s-a corectat `"Sampling is an davanced features"` → `"Sampling is an advanced feature"`

#### Actualizări ale programei de studiu

**README.md principal**
- S-a adăugat intrarea 5.17 (Raționament adversarial cu mai mulți agenți folosind MCP) în tabelul programei de studiu, cu un link direct la noua lecție

**05-AdvancedTopics/README.md**
- S-a adăugat rândul Lecției 5.17 în tabelul lecțiilor

**study_guide.md**
- S-a adăugat subiectul raționamentului adversarial cu mai mulți agenți la harta mentală și la descrierea în proză a subiectelor avansate

#### Remedieri de cod și securitate

**Modulul 05 - Agenți adversariali (`mcp-adversarial-agents`)**
- **Remediere de securitate — injectarea comenzilor**: S-a înlocuit `execSync` interpolarea shell cu `execFile` + `promisify` în instrumentul TypeScript `run_python` eliminând astfel suprafața de injectare a comenzilor (Codul controlat de LLM este transmis acum ca element literal argv, fără implicarea shell-ului)
- **Conectarea buclei de instrumente MCP**: Orchestratorul dezbaterii Python a fost actualizat pentru a utiliza `AsyncAnthropic` client (înlocuind apelurile sincrone blocante `Anthropic`), a transmite un `ClientSession` activ direct fiecărei ture a agentului, a prelua definițiile instrumentelor folosind `session.list_tools()` la fiecare tură și a expedia `tool_use` blocurile prin `session.call_tool()` într-o buclă până când modelul emite un răspuns text final

#### Actualizări ale dependențelor

- Actualizat `hono` la 4.12.12 în mai multe pachete (03-GettingStarted, 04-PracticalImplementation, 10-StreamliningAIWorkflows)
- Actualizat `@hono/node-server` de la 1.19.11 la 1.19.13 în pachetele TypeScript
- Actualizat `cryptography` de la 46.0.5 la 46.0.7 în pachetele Python (laboratoarele 3 și 4 din 10-StreamliningAIWorkflows)
- Actualizat `lodash` de la 4.17.23 la 4.18.1 în inspectorul din 10-StreamliningAIWorkflows

#### Traduceri

- Traducerile pentru peste 48 de limbi au fost sincronizate cu cele mai recente modificări sursă (actualizare i18n)

---

## 5 februarie 2026

### Validare la nivelul întregului depozit și îmbunătățiri de navigare

#### Conținut nou adăugat în programa de studiu

**Modulul 03 - Noțiuni introductive**
- **12-mcp-hosts/README.md**: Ghid cuprinzător nou pentru configurarea gazdelor MCP
  - Exemple de configurare pentru Claude Desktop, VS Code, Cursor, Cline și Windsurf
  - Șabloane de configurare JSON pentru toate gazdele importante
  - Tabel de comparare a tipurilor de transport (stdio, SSE/HTTP, WebSocket)
  - Depanarea problemelor obișnuite de conexiune
  - Cele mai bune practici de securitate pentru configurarea gazdelor

- **13-mcp-inspector/README.md**: Ghid nou de depanare pentru MCP Inspector
  - Metode de instalare (npx, global prin npm, din sursă)
  - Conectarea la servere prin stdio și HTTP/SSE
  - Testarea fluxurilor de lucru pentru instrumente, resurse și solicitări
  - Integrarea MCP Inspector cu VS Code
  - Scenarii obișnuite de depanare și soluțiile aferente

**Modulul 04 - Implementare practică**
- **pagination/README.md**: Ghid nou de implementare a paginării
  - Modele de paginare bazate pe cursor în Python, TypeScript și Java
  - Gestionarea paginării pe partea clientului
  - Strategii de proiectare a cursorului (opac vs. structurat)
  - Recomandări de optimizare a performanței

**Modulul 05 - Subiecte avansate**
- **mcp-protocol-features/README.md**: Analiză aprofundată nouă a funcționalităților protocolului
  - Implementarea notificărilor de progres
  - Modele de anulare a solicitărilor
  - Șabloane de resurse cu modele URI
  - Gestionarea ciclului de viață al serverului
  - Controlul nivelului de jurnalizare
  - Modele de gestionare a erorilor cu coduri JSON-RPC

#### Remedieri de navigare (peste 24 de fișiere actualizate)

**Fișierele README principale ale modulelor**
 Acum includ linkuri atât la prima lecție, CÂT ȘI la modulul următor

**Fișiere secundare din 02-Security**
- Toate cele 5 documente suplimentare despre securitate au acum navigarea „Ce urmează”:

**Fișierele din 09-CaseStudy**
- Toate fișierele studiilor de caz au acum navigare secvențială:

**Laboratoarele 10-StreamliningAI**
S-a adăugat secțiunea Ce urmează la prezentarea generală a Modulului 10 și la Modulul 11

#### Remedieri de cod și conținut

**Actualizări SDK și dependențe**
Versiunea openai goală a fost remediată și setată la `^4.95.0`
SDK-ul a fost actualizat de la `^1.8.0` la `>=1.26.0`
Versiunile fixate ale mcp au fost actualizate la `>=1.26.0`

**Remedieri de cod**
Modelul nevalid a fost remediat și înlocuit cu `gpt-4o-mini` cu `gpt-4.1-mini`

**Remedieri de conținut**
Linkul defect a fost remediat `READMEmd` → `README.md`, antetul programei de studiu a fost corectat `Module 1-3` → `Module 0-3`, calea cu majuscule/minuscule a fost corectată
Conținutul duplicat și corupt al Studiului de caz 5 a fost eliminat

**Îmbunătățiri ale îndrumării pentru începători**
S-au adăugat o introducere adecvată, obiective de învățare și cerințe preliminare pentru începători

#### Actualizări ale programei de studiu

**README.md principal**
- S-au adăugat intrările 3.12 (Gazde MCP), 3.13 (MCP Inspector), 4.1 (Paginare), 5.16 (Funcționalități ale protocolului) în tabelul programei de studiu

**Fișierele README ale modulelor**
S-au adăugat lecțiile 12 și 13 la lista lecțiilor
S-a adăugat secțiunea Ghiduri practice cu linkul despre paginare
S-au adăugat lecțiile 5.15 (Transport personalizat) și 5.16 (Funcționalități ale protocolului)

**study_guide.md**
- Harta mentală a fost actualizată cu toate subiectele noi: Configurarea gazdelor MCP, MCP Inspector, Strategii de paginare, Analiză aprofundată a funcționalităților protocolului

## 28 ianuarie 2026

### Revizuirea conformității cu specificația MCP 2025-11-25

#### Îmbunătățirea conceptelor de bază (01-CoreConcepts/)
- **Noua primitivă client — Roots**: S-a adăugat documentație cuprinzătoare despre primitiva client Roots, care permite serverelor să înțeleagă limitele sistemului de fișiere și permisiunile de acces
- **Adnotări pentru instrumente**: S-a adăugat documentație despre adnotările comportamentale ale instrumentelor (`readOnlyHint`, `destructiveHint`) pentru a lua decizii mai bune privind executarea instrumentelor
- **Apelarea instrumentelor în eșantionare**: Documentația despre eșantionare a fost actualizată pentru a include `tools` și `toolChoice` parametrii pentru invocarea instrumentelor de către model în timpul solicitărilor de eșantionare
- **Solicitarea de informații în modul URL**: S-a adăugat documentație despre solicitarea de informații bazată pe URL pentru interacțiuni web externe inițiate de server
- **Sarcini (Experimentale)**: S-a adăugat o secțiune nouă care documentează funcționalitatea experimentală Tasks pentru wrappere de execuție durabilă și recuperarea amânată a rezultatelor
- **Suport pentru pictograme**: S-a menționat că instrumentele, resursele, șabloanele de resurse și prompturile pot include acum pictograme ca metadate suplimentare

#### Actualizări ale documentației
- **README.md**: S-a adăugat o referință la versiunea MCP Specification 2025-11-25 și o explicație despre numerotarea versiunilor pe bază de dată
- **study_guide.md**: S-a actualizat harta programei pentru a include Tasks și Tool Annotations în secțiunea Concepte de bază; s-a actualizat marcajul temporal al documentului

#### Verificarea conformității cu specificațiile
- **Versiunea protocolului**: S-a verificat că toate referințele din documentație indică MCP Specification 2025-11-25, versiunea actuală
- **Alinierea arhitecturii**: S-a confirmat arhitectura pe două niveluri (Nivelul de date + Nivelul de transport) acuratețea documentației
- **Documentația primitivelor**: S-au validat primitivele serverului (Resurse, prompturi, instrumente) și primitivele clientului (Eșantionare, solicitare de informații, jurnalizare, rădăcini)
- **Mecanisme de transport**: S-a verificat acuratețea documentației despre transportul STDIO și Streamable HTTP
- **Îndrumări de securitate**: S-a confirmat alinierea cu documentația actuală MCP Security Best Practices

#### Funcționalități cheie MCP 2025-11-25 documentate
- **Descoperire OpenID Connect**: Descoperirea serverului de autentificare prin OIDC
- **Documente de metadate pentru ID-ul clientului OAuth**: Mecanism de înregistrare a clientului recomandat
- **JSON Schema 2020-12**: Dialect implicit pentru definițiile schemelor MCP
- **Sistem de niveluri SDK**: S-au formalizat cerințele privind suportul și întreținerea funcționalităților SDK
- **Structura de guvernanță**: S-au formalizat grupurile de lucru și grupurile de interes în guvernanța MCP

### Actualizare majoră a documentației de securitate (02-Security/)

#### Atelierul MCP Security Summit (Sherpa) Integrare
- **Resursă nouă de instruire practică**: S-a adăugat o integrare cuprinzătoare a [Atelierul MCP Security Summit (Sherpa)](https://azure-samples.github.io/sherpa/) în întreaga documentație de securitate
- **Acoperirea traseului expediției**: S-a documentat progresia completă de la tabără la tabără, de la tabăra de bază până la vârf
- **Aliniere OWASP**: Toate îndrumările de securitate corespund acum riscurilor din OWASP MCP Azure Security Guide

#### Integrarea OWASP MCP Top 10
- **Secțiune nouă**: S-a adăugat în README-ul principal de securitate un tabel cu riscurile OWASP MCP Top 10 și măsuri de atenuare Azure
- **Documentație bazată pe riscuri**: S-a actualizat mcp-security-controls-2025.md cu referințe la riscurile OWASP MCP pentru fiecare domeniu de securitate
- **Arhitectură de referință**: S-au adăugat linkuri către arhitectura de referință și modelele de implementare din OWASP MCP Azure Security Guide

#### Fișiere de securitate actualizate
- **README.md**: S-au adăugat prezentarea generală a atelierului Sherpa, tabelul traseului expediției, rezumatul riscurilor OWASP MCP Top 10 și o secțiune de instruire practică
- **mcp-security-controls-2025.md**: S-a actualizat antetul la februarie 2026 și s-au adăugat referințe la riscurile OWASP (MCP01-MCP08), s-a corectat neconcordanța versiunii specificației
- **mcp-security-best-practices-2025.md**: S-au adăugat secțiunea cu resurse Sherpa și OWASP și marcajul temporal actualizat
- **mcp-best-practices.md**: S-a adăugat o secțiune de instruire practică, cu linkuri Sherpa și OWASP
- **azure-content-safety-implementation.md**: S-au adăugat referința OWASP MCP06, alinierea la Sherpa Camp 3 și o secțiune cu resurse suplimentare

#### Linkuri noi către resurse
- [Atelierul MCP Security Summit (Sherpa)](https://azure-samples.github.io/sherpa/)
- [OWASP MCP Azure Security Guide](https://microsoft.github.io/mcp-azure-security-guide/)
- [OWASP MCP Top 10](https://owasp.org/www-project-mcp-top-10/)
- Pagini individuale despre riscurile OWASP MCP (MCP01-MCP10)

### Alinierea întregii programe la MCP Specification 2025-11-25

#### Modulul 03 - Noțiuni introductive
- **Documentația SDK**: S-a adăugat Go SDK la lista oficială de SDK-uri; s-au actualizat toate referințele la SDK-uri pentru a fi aliniate la MCP Specification 2025-11-25
- **Clarificarea transportului**: S-au actualizat descrierile transporturilor STDIO și HTTP Streaming cu referințe explicite la specificație

#### Modulul 04 - Implementare practică
- **Actualizări SDK**: S-a adăugat Go SDK; s-a actualizat lista SDK-urilor cu referința la versiunea specificației
- **Specificația de autorizare**: S-a actualizat linkul către specificația MCP Authorization la versiunea curentă 2025-11-25

#### Modulul 05 - Subiecte avansate
- **Funcționalități noi**: S-a adăugat o notă despre noile funcționalități din MCP Specification 2025-11-25 (Tasks, Tool Annotations, URL Mode Elicitation, Roots)
- **Resurse de securitate**: S-au adăugat linkuri către OWASP MCP Top 10 și atelierul Sherpa în referințele suplimentare

#### Modulul 06 - Contribuții comunitare
- **Lista SDK-urilor**: S-au adăugat Swift și Rust SDKs; s-a actualizat linkul către specificație la versiunea 2025-11-25
- **Referință la specificație**: S-a actualizat linkul MCP Specification pentru a indica direct URL-ul specificației

#### Modulul 07 - Lecții din adoptarea timpurie
- **Actualizări ale resurselor**: S-au adăugat linkul către MCP Specification 2025-11-25 și OWASP MCP Top 10 la resursele suplimentare

#### Modulul 08 - Cele mai bune practici
- **Versiunea specificației**: S-a actualizat referința MCP Specification la versiunea 2025-11-25
- **Resurse de securitate**: S-au adăugat OWASP MCP Top 10 și atelierul Sherpa la referințele suplimentare

#### Modulul 10 - Optimizarea fluxurilor de lucru AI
- **Actualizarea insignelor**: S-a schimbat insigna versiunii MCP din versiunea SDK (1.9.3) în versiunea specificației (2025-11-25)
- **Linkuri către resurse**: S-a actualizat linkul MCP Specification; s-a adăugat OWASP MCP Top 10

#### Modulul 11 - Laboratoare practice pentru servere MCP
- **Referință la specificație**: S-a actualizat linkul MCP Specification la versiunea 2025-11-25
- **Resurse de securitate**: S-a adăugat OWASP MCP Top 10 la resursele oficiale

## 18 decembrie 2025

### Actualizarea documentației de securitate - MCP Specification 2025-11-25

#### MCP Security Best Practices (02-Security/mcp-best-practices.md) - Actualizarea versiunii specificației
- **Actualizarea versiunii protocolului**: S-a actualizat referința pentru a indica cea mai recentă MCP Specification 2025-11-25 (lansată la 25 noiembrie 2025)
  - S-au actualizat toate referințele la versiunea specificației din 2025-06-18 în 2025-11-25
  - S-au actualizat referințele la data documentului din 18 august 2025 în 18 decembrie 2025
  - S-a verificat că toate URL-urile specificației indică documentația actuală
- **Validarea conținutului**: Validare cuprinzătoare a celor mai bune practici de securitate în raport cu cele mai recente standarde
  - **Soluții de securitate Microsoft**: S-au verificat terminologia actuală și linkurile pentru Prompt Shields (numit anterior „Jailbreak risk detection”), Azure Content Safety, Microsoft Entra ID și Azure Key Vault
  - **Securitate OAuth 2.1**: S-a confirmat alinierea la cele mai recente bune practici de securitate OAuth
  - **Standarde OWASP**: S-a validat că referințele la OWASP Top 10 for LLMs sunt actuale
  - **Servicii Azure**: S-au verificat toate linkurile către documentația Microsoft Azure și bunele practici
- **Alinierea la standarde**: S-a confirmat că toate standardele de securitate menționate sunt actuale
  - NIST AI Risk Management Framework
  - ISO 27001:2022
  - OAuth 2.1 Security Best Practices
  - Cadre de securitate și conformitate Azure
- **Resurse de implementare**: S-au validat toate linkurile și resursele ghidurilor de implementare
  - Modele de autentificare Azure API Management
  - Ghiduri de integrare Microsoft Entra ID
  - Gestionarea secretelor în Azure Key Vault
  - Pipeline-uri DevSecOps și soluții de monitorizare

### Asigurarea calității documentației
- **Conformitatea cu specificația**: S-a asigurat că toate cerințele obligatorii de securitate MCP (MUST/MUST NOT) sunt aliniate la cea mai recentă specificație
- **Actualitatea resurselor**: S-au verificat toate linkurile externe către documentația Microsoft, standardele de securitate și ghidurile de implementare
- **Acoperirea bunelor practici**: S-a confirmat acoperirea cuprinzătoare a autentificării, autorizării, amenințărilor specifice AI, securității lanțului de aprovizionare și modelelor de nivel enterprise

## 6 octombrie 2025

### Extinderea secțiunii Noțiuni introductive – Utilizarea avansată a serverelor și autentificarea simplă

#### Utilizarea avansată a serverelor (03-GettingStarted/10-advanced)
- **S-a adăugat un capitol nou**: S-a introdus un ghid cuprinzător privind utilizarea avansată a serverelor MCP, care acoperă atât arhitecturile obișnuite, cât și pe cele de nivel inferior.
  - **Server obișnuit vs. server de nivel inferior**: Comparație detaliată și exemple de cod în Python și TypeScript pentru ambele abordări.
  - **Proiectare bazată pe gestionari**: Explicație privind gestionarea instrumentelor/resurselor/și a prompturilor pentru implementări de server scalabile și flexibile.
  - **Modele practice**: Scenarii din lumea reală în care modelele de server de nivel inferior sunt utile pentru funcționalități și arhitecturi avansate.

#### Autentificare simplă (03-GettingStarted/11-simple-auth)
- **S-a adăugat un capitol nou**: Ghid pas cu pas pentru implementarea autentificării simple în serverele MCP.
  - **Concepte de autentificare**: Explicație clară a diferenței dintre autentificare și autorizare, precum și a gestionării acreditărilor.
  - **Implementarea autentificării de bază**: Modele de autentificare bazate pe middleware în Python (Starlette) și TypeScript (Express), cu exemple de cod.
  - **Progresie către securitate avansată**: Îndrumări pentru a începe cu autentificarea simplă și a avansa către OAuth 2.1 și RBAC, cu referințe la modulele de securitate avansată.

Aceste completări oferă îndrumări practice, concrete, pentru construirea unor implementări de server MCP mai robuste, mai sigure și mai flexibile, făcând legătura dintre conceptele fundamentale și modelele avansate destinate mediilor de producție.

## 29 septembrie 2025

### Laboratoare de integrare a bazelor de date pentru servere MCP - parcurs practic cuprinzător

#### 11-MCPServerHandsOnLabs - Un nou curriculum complet de integrare a bazelor de date
- **Parcurs de învățare complet, cu 13 laboratoare**: S-a adăugat un curriculum practic cuprinzător pentru construirea unor servere MCP pregătite pentru producție, cu integrare de baze de date PostgreSQL
  - **Implementare din lumea reală**: Un caz de utilizare pentru analiza vânzărilor Zava Retail, care demonstrează modele de nivel enterprise
  - **Progresie structurată a învățării**:
    - **Laboratoarele 00-03: Fundamente** - Introducere, arhitectură de bază, securitate și multi-tenancy, configurarea mediului
    - **Laboratoarele 04-06: Construirea serverului MCP** - Proiectarea bazei de date și a schemei, implementarea serverului MCP, dezvoltarea instrumentelor  
    - **Laboratoarele 07-09: Funcționalități avansate** - Integrarea căutării semantice, testare și depanare, integrarea cu VS Code
    - **Laboratoarele 10-12: Producție și bune practici** - Strategii de implementare, monitorizare și observabilitate, bune practici și optimizare
  - **Tehnologii enterprise**: Cadrul FastMCP, PostgreSQL cu pgvector, reprezentări vectoriale Azure OpenAI, Azure Container Apps, Application Insights
  - **Funcționalități avansate**: Securitate la nivel de rând (RLS), căutare semantică, acces la date multi-tenant, reprezentări vectoriale, monitorizare în timp real

#### Standardizarea terminologiei - conversia modulelor în laboratoare
- **Actualizare cuprinzătoare a documentației**: S-au actualizat sistematic toate fișierele README din 11-MCPServerHandsOnLabs pentru a folosi termenul „Laborator” în loc de „Modul”
  - **Antete de secțiune**: S-a înlocuit „Ce acoperă acest modul” cu „Ce acoperă acest laborator” în toate cele 13 laboratoare
  - **Descrierea conținutului**: S-a înlocuit „Acest modul oferă...” cu „Acest laborator oferă...” în întreaga documentație
  - **Obiective de învățare**: S-a înlocuit „La finalul acestui modul...” cu „La finalul acestui laborator...” 
  - **Linkuri de navigare**: S-au înlocuit toate referințele „Modulul XX:” cu „Laboratorul XX:” în referințe încrucișate și în navigare
  - **Urmărirea progresului**: S-a înlocuit „După finalizarea acestui modul...” cu „După finalizarea acestui laborator...”
  - **Referințe tehnice păstrate**: S-au păstrat referințele la modulele Python din fișierele de configurare (de exemplu, `"module": "mcp_server.main"`)

#### Îmbunătățirea ghidului de studiu (study_guide.md)
- **Hartă vizuală a programei**: S-a adăugat secțiunea „11. Laboratoare de integrare a bazelor de date”, cu o reprezentare vizuală cuprinzătoare a structurii laboratoarelor
- **Structura depozitului**: S-a actualizat structura de la zece la unsprezece secțiuni principale, cu o descriere detaliată a 11-MCPServerHandsOnLabs
- **Îndrumări privind parcursul de învățare**: S-au îmbunătățit instrucțiunile de navigare pentru a acoperi secțiunile 00-11
- **Acoperirea tehnologiilor**: S-au adăugat detalii despre FastMCP, PostgreSQL și integrarea serviciilor Azure
- **Rezultatele învățării**: S-a pus accentul pe dezvoltarea de servere pregătite pentru producție, modelele de integrare a bazelor de date și securitatea enterprise

#### Îmbunătățirea structurii README-ului principal
- **Terminologie bazată pe laboratoare**: S-a actualizat README.md principal din 11-MCPServerHandsOnLabs pentru a folosi consecvent structura bazată pe „Laborator”
- **Organizarea parcursului de învățare**: Progresie clară de la conceptele fundamentale, prin implementarea avansată, până la implementarea în producție
- **Accent pe aplicații din lumea reală**: Accent pe învățarea practică, concretă, cu modele și tehnologii de nivel enterprise

### Îmbunătățiri ale calității și consecvenței documentației
- **Accent pe învățarea practică**: S-a consolidat abordarea practică, bazată pe laboratoare, în întreaga documentație
- **Accent pe modelele enterprise**: S-au evidențiat implementările pregătite pentru producție și considerentele de securitate enterprise
- **Integrarea tehnologiilor**: Acoperire cuprinzătoare a serviciilor Azure moderne și a modelelor de integrare AI
- **Progresia învățării**: Parcurs clar și structurat, de la conceptele de bază până la implementarea în producție

## 26 septembrie 2025

### Îmbunătățirea studiilor de caz - integrarea GitHub MCP Registry

#### Studii de caz (09-CaseStudy/) - Accent pe dezvoltarea ecosistemului
- **README.md**: Extindere majoră cu un studiu de caz cuprinzător despre GitHub MCP Registry
  - **Studiu de caz GitHub MCP Registry**: Studiu de caz cuprinzător nou, care analizează lansarea GitHub MCP Registry în septembrie 2025
    - **Analiza problemei**: Analiză detaliată a provocărilor privind fragmentarea descoperirii și implementării serverelor MCP
    - **Arhitectura soluției**: Abordarea GitHub de registru centralizat, cu instalare în VS Code printr-un singur clic
    - **Impactul asupra afacerii**: Îmbunătățiri măsurabile în integrarea dezvoltatorilor și productivitate
    - **Valoare strategică**: Accent pe implementarea modulară a agenților și interoperabilitatea între instrumente
    - **Dezvoltarea ecosistemului**: Poziționarea ca platformă fundamentală pentru integrarea agentică
  - **Structură îmbunătățită a studiilor de caz**: S-au actualizat toate cele șapte studii de caz cu formatare consecventă și descrieri cuprinzătoare
    - Azure AI Travel Agents: accent pe orchestrarea mai multor agenți
    - Azure DevOps Integration: accent pe automatizarea fluxurilor de lucru
    - Real-Time Documentation Retrieval: implementarea unui client de consolă Python
    - Interactive Study Plan Generator: aplicație web conversațională Chainlit
    - In-Editor Documentation: VS Code and GitHub Copilot integration
    - Azure API Management: Enterprise API integration patterns
    - GitHub MCP Registry: Ecosystem development and community platform
  - **Concluzie cuprinzătoare**: Secțiune de concluzii rescrisă, care evidențiază șapte studii de caz ce acoperă mai multe dimensiuni ale implementării MCP
    - Integrare enterprise, orchestrarea mai multor agenți, productivitatea dezvoltatorilor
    - Dezvoltarea ecosistemului, categorizarea aplicațiilor educaționale
    - Perspective îmbunătățite asupra tiparelor arhitecturale, strategiilor de implementare și celor mai bune practici
    - Accent pe MCP ca protocol matur, gata pentru producție

#### Actualizări ale ghidului de studiu (study_guide.md)
- **Hartă vizuală a curriculumului**: Hartă mentală actualizată pentru a include GitHub MCP Registry în secțiunea Studii de caz
- **Descrierea studiilor de caz**: Descrierile generice au fost înlocuite cu o prezentare detaliată a șapte studii de caz cuprinzătoare
- **Structura depozitului**: Secțiunea 10 a fost actualizată pentru a reflecta acoperirea cuprinzătoare a studiilor de caz, cu detalii specifice despre implementare
- **Integrarea jurnalului de modificări**: A fost adăugată o intrare datată 26 septembrie 2025, care documentează adăugarea GitHub MCP Registry și îmbunătățirile studiilor de caz
- **Actualizări de dată**: Marcajul temporal din subsol a fost actualizat pentru a reflecta cea mai recentă revizie (26 septembrie 2025)

### Îmbunătățiri ale calității documentației
- **Îmbunătățirea consecvenței**: Formatul și structura studiilor de caz au fost standardizate în toate cele șapte exemple
- **Acoperire cuprinzătoare**: Studiile de caz acoperă acum scenarii enterprise, de productivitate a dezvoltatorilor și de dezvoltare a ecosistemului
- **Poziționare strategică**: Accent sporit pe MCP ca platformă fundamentală pentru implementarea sistemelor agentice
- **Integrarea resurselor**: Resursele suplimentare au fost actualizate pentru a include linkul către GitHub MCP Registry

## 15 septembrie 2025

### Extinderea subiectelor avansate - Transporturi personalizate și ingineria contextului

#### Transporturi MCP personalizate (05-AdvancedTopics/mcp-transport/) - Ghid nou de implementare avansată
- **README.md**: Ghid complet de implementare a mecanismelor de transport MCP personalizate
  - **Transport Azure Event Grid**: Implementare cuprinzătoare a unui transport fără server, bazat pe evenimente
    - C#, exemple TypeScript și Python cu integrare Azure Functions
    - Tipare de arhitectură bazată pe evenimente pentru soluții MCP scalabile
    - Receptoare webhook și gestionarea mesajelor bazată pe push
  - **Transport Azure Event Hubs**: Implementarea unui transport de streaming cu debit ridicat
    - Capabilități de streaming în timp real pentru scenarii cu latență redusă
    - Strategii de partiționare și gestionarea punctelor de control
    - Gruparea mesajelor și optimizarea performanței
  - **Tipare de integrare enterprise**: Exemple arhitecturale gata pentru producție
    - Procesare MCP distribuită între mai multe instanțe Azure Functions
    - Arhitecturi hibride de transport care combină mai multe tipuri de transport
    - Durabilitatea mesajelor, fiabilitatea și strategiile de tratare a erorilor
  - **Securitate și monitorizare**: Integrare Azure Key Vault și tipare de observabilitate
    - Autentificare cu identitate gestionată și acces cu privilegii minime
    - Telemetrie Application Insights și monitorizarea performanței
    - Întrerupătoare de circuit și tipare de toleranță la erori
  - **Cadre de testare**: Strategii cuprinzătoare de testare pentru transporturi personalizate
    - Testare unitară cu obiecte substitutive și cadre de simulare
    - Testare de integrare cu Azure Test Containers
    - Considerații privind testarea performanței și a încărcării

#### Ingineria contextului (05-AdvancedTopics/mcp-contextengineering/) - Disciplină emergentă în domeniul IA
- **README.md**: Analiză cuprinzătoare a ingineriei contextului ca domeniu emergent
  - **Principii de bază**: Partajarea completă a contextului, conștientizarea deciziilor de acțiune și gestionarea ferestrei de context
  - **Alinierea la protocolul MCP**: Cum abordează proiectarea MCP provocările ingineriei contextului
    - Limitările ferestrei de context și strategiile de încărcare progresivă
    - Determinarea relevanței și recuperarea dinamică a contextului
    - Gestionarea contextului multimodal și considerații de securitate
  - **Abordări de implementare**: Arhitecturi cu un singur fir de execuție versus arhitecturi cu mai mulți agenți
    - Tehnici de segmentare și prioritizare a contextului
    - Încărcarea progresivă a contextului și strategiile de comprimare
    - Abordări stratificate ale contextului și optimizarea recuperării
  - **Cadru de măsurare**: Valori emergente pentru evaluarea eficacității contextului
    - Eficiența intrărilor, performanța, calitatea și considerații privind experiența utilizatorului
    - Abordări experimentale pentru optimizarea contextului
    - Analiza defecțiunilor și metodologii de îmbunătățire

#### Actualizări pentru navigarea în curriculum (README.md)
- **Structură îmbunătățită a modulelor**: Tabelul curriculumului a fost actualizat pentru a include noile subiecte avansate
  - A fost adăugată ingineria contextului (5.14) și transportul personalizat (5.15) intrări
  - Formatare consecventă și linkuri de navigare în toate modulele
  - Descrieri actualizate pentru a reflecta sfera actuală a conținutului

### Îmbunătățiri ale structurii directoarelor
- **Standardizarea denumirilor**: „mcp transport” a fost redenumit „mcp-transport” pentru consecvență cu celelalte directoare de subiecte avansate
- **Organizarea conținutului**: Toate directoarele din 05-AdvancedTopics urmează acum un tipar consecvent de denumire (mcp-[topic])

### Îmbunătățiri ale calității documentației
- **Alinierea la specificația MCP**: Toate materialele noi fac referire la specificația MCP actuală, 2025-06-18
- **Exemple în mai multe limbaje**: Exemple de cod cuprinzătoare în C#, TypeScript și Python
- **Accent pe mediul enterprise**: Tipare gata pentru producție și integrare cu cloudul Azure în întregul material
- **Documentație vizuală**: Diagrame Mermaid pentru vizualizarea arhitecturii și a fluxurilor

## 18 august 2025

### Actualizare cuprinzătoare a documentației - standardele MCP 2025-06-18

#### Cele mai bune practici de securitate MCP (02-Security/) - Modernizare completă
- **MCP-SECURITY-BEST-PRACTICES-2025.md**: Rescriere completă, aliniată la specificația MCP 2025-06-18
  - **Cerințe obligatorii**: Au fost adăugate cerințele explicite MUST/și MUST NOT din specificația oficială, cu indicatoare vizuale clare
  - **12 practici fundamentale de securitate**: Lista cu 15 elemente a fost restructurată în domenii de securitate cuprinzătoare
    - Securitatea tokenurilor și autentificarea, cu integrarea furnizorilor externi de identitate
    - Gestionarea sesiunilor și securitatea transportului, cu cerințe criptografice
    - Protecție împotriva amenințărilor specifice IA, cu integrarea Microsoft Prompt Shields
    - Controlul accesului și permisiuni, pe baza principiului privilegiilor minime
    - Siguranța și monitorizarea conținutului, cu integrarea Azure Content Safety
    - Securitatea lanțului de aprovizionare, cu verificarea cuprinzătoare a componentelor
    - Securitatea OAuth și prevenirea problemei confused deputy, cu implementarea PKCE
    - Răspunsul la incidente și recuperarea, cu funcționalități automatizate
    - Conformitate și guvernanță, aliniate la reglementări
    - Măsuri avansate de securitate, cu arhitectură zero trust
    - Integrarea ecosistemului de securitate Microsoft, cu soluții cuprinzătoare
    - Evoluția continuă a securității, cu practici adaptative
  - **Soluții de securitate Microsoft**: Ghid de integrare îmbunătățit pentru Prompt Shields, Azure Content Safety, Entra ID și GitHub Advanced Security
  - **Resurse de implementare**: Linkuri cuprinzătoare către resurse, clasificate după documentația oficială MCP, soluțiile de securitate Microsoft, standardele de securitate și ghidurile de implementare

#### Măsuri avansate de securitate (02-Security/) - Implementare enterprise
- **MCP-SECURITY-CONTROLS-2025.md**: Revizuire completă, cu un cadru de securitate de nivel enterprise
  - **9 domenii cuprinzătoare de securitate**: Extindere de la măsuri de bază la un cadru enterprise detaliat
    - Autentificare și autorizare avansate, cu integrarea Microsoft Entra ID
    - Securitatea tokenurilor și măsuri împotriva redirecționării, cu validare cuprinzătoare
    - Măsuri de securitate a sesiunilor, cu prevenirea deturnării
    - Măsuri de securitate specifice IA, cu prevenirea injectării de prompturi și a otrăvirii instrumentelor
    - Prevenirea atacurilor confused deputy, cu securitatea proxy-ului OAuth
    - Securitatea executării instrumentelor, cu izolarea în medii sandbox
    - Măsuri de securitate a lanțului de aprovizionare, cu verificarea dependențelor
    - Măsuri de monitorizare și detectare, cu integrare SIEM
    - Răspunsul la incidente și recuperarea, cu funcționalități automatizate
  - **Exemple de implementare**: Au fost adăugate blocuri detaliate de configurare YAML și exemple de cod
  - **Integrarea soluțiilor Microsoft**: Acoperire cuprinzătoare a serviciilor de securitate Azure, GitHub Advanced Security și gestionării identității enterprise

#### Securitatea subiectelor avansate (05-AdvancedTopics/mcp-security/) - Implementare gata pentru producție
- **README.md**: Rescriere completă pentru implementarea securității enterprise
  - **Alinierea la specificația actuală**: Actualizat la specificația MCP 2025-06-18, cu cerințe obligatorii de securitate
  - **Autentificare îmbunătățită**: Integrare Microsoft Entra ID, cu exemple cuprinzătoare de .NET și Java Spring Security
  - **Integrarea securității IA**: Implementarea Microsoft Prompt Shields și Azure Content Safety, cu exemple Python detaliate
  - **Măsuri avansate de atenuare a amenințărilor**: Exemple cuprinzătoare de implementare pentru
    - Prevenirea atacurilor confused deputy cu PKCE și validarea consimțământului utilizatorului
    - Prevenirea redirecționării tokenurilor, cu validarea audienței și gestionarea securizată a tokenurilor
    - Prevenirea deturnării sesiunilor, cu legare criptografică și analiză comportamentală
  - **Integrarea securității enterprise**: Monitorizarea Azure Application Insights, fluxuri de detectare a amenințărilor și securitatea lanțului de aprovizionare
  - **Listă de verificare pentru implementare**: Distincție clară între măsurile de securitate obligatorii și cele recomandate, cu beneficiile ecosistemului de securitate Microsoft

### Calitatea documentației și alinierea la standarde
- **Referințe la specificații**: Toate referințele au fost actualizate la specificația MCP actuală, 2025-06-18
- **Ecosistemul de securitate Microsoft**: Ghid de integrare îmbunătățit în întreaga documentație de securitate
- **Implementare practică**: Au fost adăugate exemple detaliate de cod în .NET, Java și Python, cu tipare enterprise
- **Organizarea resurselor**: Clasificare cuprinzătoare a documentației oficiale, standardelor de securitate și ghidurilor de implementare
- **Indicatoare vizuale**: Marcarea clară a cerințelor obligatorii față de practicile recomandate


#### Concepte fundamentale (01-CoreConcepts/) - Modernizare completă
- **Actualizarea versiunii protocolului**: Actualizat pentru a face referire la specificația MCP actuală, 2025-06-18, cu versiuni datate (formatul YYYY-MM-DD)
- **Rafinarea arhitecturii**: Descrieri îmbunătățite ale gazdelor, clienților și serverelor, pentru a reflecta tiparele actuale ale arhitecturii MCP
  - Gazdele sunt acum definite clar ca aplicații IA care coordonează mai multe conexiuni de client MCP
  - Clienții sunt descriși ca adaptoare de protocol care mențin relații unu-la-unu cu serverele
  - Descrierea serverelor a fost îmbunătățită pentru a include scenarii de implementare locale și la distanță
- **Restructurarea primitivelor**: Revizuire completă a primitivelor de server și de client
  - Primitive de server: resurse (surse de date), prompturi (șabloane), instrumente (funcții executabile) cu explicații și exemple detaliate
  - Primitive de client: eșantionare (completări LLM), solicitare de informații (intrări de utilizator), înregistrare în jurnal (depanare/monitorizare)
  - Actualizat cu descoperirea (`*/list`), recuperarea (`*/get`)și executarea (`*/call`) actuale ale tiparelor de metode
- **Arhitectura protocolului**: A fost introdus un model arhitectural cu două straturi
  - Stratul de date: fundație JSON-RPC 2.0, cu gestionarea ciclului de viață și primitive
  - Stratul de transport: STDIO (local) și Streamable HTTP cu SSE (la distanță) mecanisme de transport
- **Cadru de securitate**: Principii de securitate cuprinzătoare, inclusiv consimțământul explicit al utilizatorului, protecția confidențialității datelor, siguranța executării instrumentelor și securitatea stratului de transport
- **Tipare de comunicare**: Mesajele protocolului au fost actualizate pentru a ilustra fluxurile de inițializare, descoperire, execuție și notificare
- **Exemple de cod**: Exemple actualizate în mai multe limbaje (.NET, Java, Python, JavaScript) pentru a reflecta tiparele actuale ale SDK-ului MCP

#### Securitate (02-Security/) - Revizuire cuprinzătoare a securității  
- **Alinierea la standarde**: Aliniere completă la cerințele de securitate ale specificației MCP 2025-06-18
- **Evoluția autentificării**: Documentarea evoluției de la servere OAuth personalizate la delegarea către furnizori externi de identitate (Microsoft Entra ID)
- **Analiza amenințărilor specifice IA**: Acoperire extinsă a vectorilor moderni de atac asupra IA
  - Scenarii detaliate de atac prin injectarea prompturilor, cu exemple din lumea reală
  - Mecanisme de otrăvire a instrumentelor și tipare de atac „rug pull”
  - Otrăvirea ferestrei de context și atacuri de confuzie a modelului
- **Soluții Microsoft de securitate pentru IA**: Acoperire cuprinzătoare a ecosistemului de securitate Microsoft
  - AI Prompt Shields, cu tehnici avansate de detectare, evidențiere și delimitare
  - Tipare de integrare Azure Content Safety
  - GitHub Advanced Security pentru protecția lanțului de aprovizionare
- **Măsuri avansate de atenuare a amenințărilor**: Măsuri de securitate detaliate pentru
  - deturnarea sesiunilor, cu scenarii de atac specifice MCP și cerințe criptografice pentru ID-urile sesiunilor
  - problemele confused deputy în scenariile proxy MCP, cu cerințe explicite de consimțământ
  - vulnerabilitățile de redirecționare a tokenurilor, cu măsuri de validare obligatorii
- **Securitatea lanțului de aprovizionare**: Acoperire extinsă a lanțului de aprovizionare pentru IA, incluzând modele fundamentale, servicii de embedding, furnizori de context și API-uri terțe
- **Securitate fundamentală**: Integrare îmbunătățită cu tipare de securitate enterprise, inclusiv arhitectura zero trust și ecosistemul de securitate Microsoft
- **Organizarea resurselor**: Linkuri cuprinzătoare către resurse, clasificate după tip (Documentație oficială, standarde, cercetare, soluții Microsoft, ghiduri de implementare)

### Îmbunătățiri ale calității documentației
- **Obiective de învățare structurate**: Obiective de învățare îmbunătățite, cu rezultate specifice și concrete 
- **Referințe încrucișate**: Au fost adăugate linkuri între subiecte conexe de securitate și concepte fundamentale
- **Informații actuale**: Toate referințele la date și linkurile către specificații au fost actualizate conform standardelor actuale
- **Ghid de implementare**: Au fost adăugate instrucțiuni de implementare specifice și concrete în ambele secțiuni

## 16 iulie 2025

### Îmbunătățiri ale README-ului și ale navigării
- Navigarea în curriculum din README.md a fost complet reproiectată
- S-au înlocuit etichetele `<details>` cu un format bazat pe tabele, mai accesibil
- Au fost create opțiuni alternative de aspect în noul director „alternative_layouts”
- Au fost adăugate exemple de navigare bazate pe carduri, cu file și de tip acordeon
- Secțiunea despre structura depozitului a fost actualizată pentru a include toate fișierele recente
- Secțiunea „Cum să folosiți acest curriculum” a fost îmbunătățită cu recomandări clare
- Linkurile către specificația MCP au fost actualizate pentru a indica URL-urile corecte
- A fost adăugată secțiunea Ingineria contextului (5.14) în structura curriculumului

### Actualizări ale ghidului de studiu
- Ghidul de studiu a fost revizuit complet pentru a se alinia la structura actuală a depozitului
- Au fost adăugate secțiuni noi despre clienții și instrumentele MCP, precum și despre serverele MCP populare
- Harta vizuală a curriculumului a fost actualizată pentru a reflecta cu precizie toate subiectele
- Descrierile subiectelor avansate au fost îmbunătățite pentru a acoperi toate domeniile specializate
- Secțiunea Studii de caz a fost actualizată pentru a reflecta exemplele reale
- A fost adăugat acest jurnal de modificări cuprinzător

### Contribuții ale comunității (06-CommunityContributions/)
- Au fost adăugate informații detaliate despre serverele MCP pentru generarea de imagini
- A fost adăugată o secțiune cuprinzătoare despre utilizarea Claude în VSCode
- Au fost adăugate instrucțiuni pentru configurarea și utilizarea clientului terminal Cline
- Secțiunea despre clienții MCP a fost actualizată pentru a include toate opțiunile populare de client
- Exemplele de contribuții au fost îmbunătățite cu mostre de cod mai precise

### Subiecte avansate (05-AdvancedTopics/)
- Toate directoarele cu subiecte specializate au fost organizate folosind denumiri consecvente
- Au fost adăugate materiale și exemple despre ingineria contextului
- A fost adăugată documentația despre integrarea agenților Foundry
- Documentația despre integrarea de securitate Entra ID a fost îmbunătățită

## 11 iunie 2025

### Crearea inițială
- A fost lansată prima versiune a curriculumului MCP pentru începători
- A fost creată structura de bază pentru toate cele 10 secțiuni principale
- A fost implementată Harta vizuală a curriculumului pentru navigare
- Au fost adăugate proiecte demonstrative inițiale în mai multe limbaje de programare

### Noțiuni introductive (03-GettingStarted/)
- Au fost create exemple pentru prima implementare de server
- Au fost adăugate îndrumări pentru dezvoltarea clienților
- Au fost incluse instrucțiuni de integrare a clientului LLM
- A fost adăugată documentația privind integrarea cu VS Code
- Au fost implementate evenimentele trimise de server (SSE) exemple de server

### Concepte fundamentale (01-CoreConcepts/)
- A fost adăugată o explicație detaliată a arhitecturii client-server
- A fost creată documentația privind componentele-cheie ale protocolului
- Au fost documentate modelele de mesagerie din MCP

## 23 mai 2025

### Structura depozitului
- Depozitul a fost inițializat cu o structură de directoare de bază
- Au fost create fișiere README pentru fiecare secțiune principală
- A fost configurată infrastructura de traducere
- Au fost adăugate resurse vizuale și diagrame

### Documentație
- A fost creat fișierul README.md inițial, cu prezentarea generală a curriculumului
- A fost adăugat CODE_OF_CONDUCT.md și SECURITY.md
- A fost configurat SUPPORT.md cu îndrumări pentru obținerea ajutorului
- A fost creată structura preliminară a ghidului de studiu

## 15 aprilie 2025

### Planificare și cadru de lucru
- Planificarea inițială a curriculumului MCP pentru începători
- Au fost definite obiectivele de învățare și publicul-țintă
- A fost schițată structura curriculumului în 10 secțiuni
- A fost dezvoltat cadrul conceptual pentru exemple și studii de caz
- Au fost create exemple prototip inițiale pentru conceptele-cheie

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->