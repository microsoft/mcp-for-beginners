# Audit de validare a curriculumului MCP

> **Referință istorică, 2 decembrie 2026:** Acest raport parțial păstrează
> instantaneele auditului inițial și rezultatele eșantionului; nu este un raport privind
> starea migrării curente sau o certificare de securitate. Consultați
> [raportul de remediere](./REMEDIATION_REPORT.md) pentru modificările ulterioare, acoperirea verificărilor actuale
> și blocajele rămase. Raportul complementar este
> livrat separat în [PR #1281](https://github.com/microsoft/mcp-for-beginners/pull/1281);
> linkul relativ necesită integrarea acelui PR.
>
> **Corecție, 3 decembrie 2026:** Inspecția auditului coordonator asupra
> stării reale a fiecărei înregistrări a constatat că ambele exporturi cu 185 de înregistrări conțineau
> **184 de alerte deschise** (21 critice, 45 ridicate, 96 medii, 22 scăzute) și o alertă medie
> remediată deja pe 23 octombrie, înainte de acest audit. O interogare independentă
> cu paginare a confirmat aceste stări. Bannerul care indica 184 de alerte era
> corect; faptul că au fost returnate 185 de înregistrări nu însemna 185 de alerte deschise. Nicio închidere în producție
> nu este atribuită patch-urilor propuse. Numărătorile inițiale de mai jos sunt păstrate
> ca raportare istorică, nu ca totaluri corectate ale stării actuale; consultați
> [raportul de remediere](./REMEDIATION_REPORT.md) pentru reconcilierea finală.
> Alertele Dependabot respinse
> alertele de scanare a codului deschise și recomandările de securitate ale depozitului au returnat fiecare
> zero; aceste numărători nu confirmă acoperirea scanerului. Scanarea secretelor
> a returnat HTTP 404, iar setările de securitate au returnat HTTP 403/404, așadar acestea
> rămân **NEVERIFICATE**. Patch-urile din PR-uri deschise nu reprezintă închideri active ale alertelor.

## Rezumat executiv

**Stare: parțială; nu reprezintă o certificare de securitate.** Acest audit a pornit de la
`main` la `216c2875c2d0a25e51d9d7e7b8b3ad262d34559b` din 2 decembrie,
2026. Traducerile generate și imaginile traduse au fost excluse.
Descrierile remedierilor se referă la cererile de tragere pregătite, nu la modificări deja
integrate în `main`.

Specificația actuală este încă **2026-07-28**. Mai multe exemple testate
folosesc acea revizie; opt servere JavaScript/TypeScript testate încă negociază
din 25.11.2025. Acestea sunt exemple de compatibilitate veche, nu implementări
ale protocolului actual.

Ambele instantanee GitHub cu paginare conțin **185 de alerte Dependabot deschise**.
Nicio alertă nu a fost respinsă, niciun PR nu a fost integrat și niciun secret nu a fost
rotit. Scanarea secretelor nu a fost accesibilă; un răspuns gol la alertele de scanare
a codului nu confirmă că CodeQL acoperă depozitul.

| Severitate | Active înainte | Active după | Nou ieșite local din intervalul inițial | Deja remediate în ramura main auditată | Încă afectate sau neactualizate local |
|---|---:|---:|---:|---:|---:|
| Critică | 21 | 21 | 4 | 2 | 15 |
| Ridicată | 45 | 45 | 36 | 0 | 9 |
| Medie | 97 | 97 | 89 | 1 | 7 |
| Scăzută | 22 | 22 | 20 | 0 | 2 |
| Total | 185 | 185 | 149 | 3 | 33 |

Acestea sunt **numărători ale instanțelor de alertă**, nu ale vulnerabilităților unice. Comparațiile locale ale
intervalelor nu reprezintă rezolvări în GitHub, o scanare nouă și cuprinzătoare a recomandărilor
sau o dovadă a posibilității de exploatare. Numărătorile GitHub rămân neschimbate până când
responsabilii integrează modificările aplicabile și GitHub recalculează alertele.

Raportul complementar restricționat conține Registrul alertelor cu 185 de rânduri, comparațiile
versiunilor inițiale și finale, identificatorii recomandărilor, grupurile de remedieri, blocajele
individuale și inventarul complet. Exporturile brute autentificate ale alertelor și
elementele potențiale redactate detectate de scanarea secretelor nu sunt intenționat **incluse în acest
depozit public**, în conformitate cu [SECURITY.md](./SECURITY.md).
Raportul complementar și dovezile comenzilor sunt păstrate împreună cu sesiunea de audit.

## Referință

Sursele oficiale au fost verificate la **2.12.2026 UTC**. Versiunea unui pachet nu este o
versiune de protocol, iar un anunț de lansare nu dovedește că un exemplu se compilează.

| Componentă | Cea mai recentă versiune stabilă observată | Sursă și calificare |
|---|---|---|
| Specificația MCP | 2026-07-28 | [Specificație](https://modelcontextprotocol.io/specification), [note de](https://github.com/modelcontextprotocol/modelcontextprotocol/releases/tag/2026-07-28), [versiune](https://modelcontextprotocol.io/specification/2026-07-28/changelog). Istoricul complet al versiunilor, cu paginare, nu conținea versiuni sau RC-uri mai noi; 2026-07-28-RC precedă versiunea finală. |
| Python `mcp` | 2.3.0 | [Versiune oficială](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0); Python 3.10 sau o versiune ulterioară. |
| SDK-ul TypeScript modular | 2.4.0 | [Versiune oficială](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/v2.4.0); client, server, core și server-legacy sunt pachete separate. Versiunea adaptorului Node este 2.1.2. |
| SDK-ul TypeScript monolitic `@modelcontextprotocol/sdk` | 1.32.2 | [Versiune oficială](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/1.32.2). Nu instalați un SDK monolitic 2.4.0 inexistent. |
| C# `ModelContextProtocol` | 2.4.0 | [Versiune oficială](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.0). Executarea la runtime rămâne neverificată aici. |
| SDK-ul Java | 2.2.0 | [Versiune oficială](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0). |
| Spring AI | 2.1.0 | [Versiune oficială](https://github.com/spring-projects/spring-ai/releases/tag/v2.1.0). Spring AI și SDK-ul Java subiacent au numere de versiune diferite. |
| Rust `rmcp` | 3.12.1 | [Versiune oficială](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.12.1). |
| Go | Nu este prezent | Nu s-au găsit manifeste Go pentru dependențe urmărite în modulele în limba engleză auditate. |
| MCP Inspector | Versiunea 2.17.0 | [Versiune oficială](https://github.com/modelcontextprotocol/inspector/releases/tag/2.17.0). Oglinda npm configurată a raportat 2.16.0; paritatea publicării și executarea Inspector 2.17.0 sunt **NEVERIFICATE**. |
| Autorizare | 2026-07-28 | [Cerințe oficiale de autorizare](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization). |
| Cele mai bune practici de securitate | 2026-07-28 | [Recomandări oficiale de securitate](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices). |

## Registrul alertelor

Registrul restricționat are câte un rând pentru fiecare alertă activă, incluzând sursa,
numărul, GHSA/CVE, severitatea și scorul CVSS furnizat, pachetul, ecosistemul, manifestul,
modulul, intervalul afectat, versiunea cu patch, relația și domeniul dependenței,
PR-ul Dependabot, vechimea în zile UTC, versiunile de referință, versiunile finale și dispoziția.
Câmpurile lipsă sunt marcate **NEVERIFICAT**, și nu sunt deduse.

Exportul include toate paginile alertelor Dependabot deschise și respinse, alertelor de
scanare a codului deschise și recomandărilor de securitate ale depozitului. Ambele instantanee au returnat:

| Sursă | Rezultat observat |
|---|---|
| Alerte Dependabot deschise | 185: 179 npm, 2 pip, 4 Rust |
| Alerte Dependabot respinse | 0 |
| Alerte de scanare a codului deschise | 0; activarea scanerului și acoperirea limbajelor nu au fost verificate |
| Alerte de scanare a secretelor deschise | **NEVERIFICAT: HTTP 404**, dezactivată sau inaccesibilă |
| Recomandări de securitate deschise ale depozitului | 0 |
| PR-uri Dependabot deschise | 0; nu există PR-uri Dependabot de examinat sau integrat |

Trei alerte active sunt învechite față de fișierele `main` lock auditate. Anexa
restricționată consemnează dovezile exacte și recomandă recalcularea înainte de a lua în considerare
respingerea. Acestea nu sunt atribuite acestor `inaccurate` remedieri.
Celelalte grupuri nerezolvate au un rol de responsabil desemnat, un blocaj explicit și
o măsură provizorie de atenuare; depozitul nu a desemnat niciun responsabil individual.

### Cereri de tragere pregătite

| Domeniu | Cerere de tragere | Instanțe de alerte inițiale remediate recent | Limitări |
|---|---|---:|---|
| Modulul 02 npm | [#1278](https://github.com/microsoft/mcp-for-beginners/pull/1278) | 13 | Toate cele 12 teste de autentificare trec; aceasta nu este o afirmație că npm-audit nu a găsit probleme. |
| Modulul 03 npm și calculatoare | [#1279](https://github.com/microsoft/mcp-for-beginners/pull/1279) | 129 | Două comenzi de testare substituente eșuează; instalarea curată basic-host este blocată; migrarea de la SDK-ul vechi este incompletă. |
| Blocările laboratorului modulului 10 | [#1277](https://github.com/microsoft/mcp-for-beginners/pull/1277) | 7 | Au fost eliminate și două intrări orfane din lock, deja actualizate cu patch; acțiunile Git/desktop externe nu au fost executate. |

S-a folosit rezolvarea nativă a managerului de pachete. Valorile SHA512 pentru integritate
au fost păstrate pentru artefactele npm nemodificate. Fișierele lock Python își păstrează URL-urile
și hash-urile originale ale artefactelor publice; grafurile de dependențe corespund regenerării `uv`
native. Nu au fost introduse intenționat URL-uri de registry specifice oglinzii.
Modulul 04 nu are modificări nete ale dependențelor: actualizarea încercată nu a rezolvat
alertele rămase.

## Inventar

Inventarul static conține **77 de rădăcini candidate de exemplu/de laborator** și **46
manifeste de dependențe** în modulele 00–12. Unele rădăcini sunt lecții-umbrela
sau laboratoare cu cod încorporat; aceasta nu este o afirmație că există 77 de
aplicații executabile independent sau o enumerare exhaustivă a fiecărui fragment delimitat.

<!-- audit:inventory-summary -->

| Tip detectat | Rădăcini candidate |
|---|---|
| C# | 10 |
| C#, Java, Python, Rust, TypeScript | 1 |
| Java | 8 |
| JavaScript | 2 |
| Markdown/fragmente încorporate | 16 |
| Notebook | 1 |
| Python | 19 |
| Rust | 6 |
| TypeScript | 14 |

<!-- /audit:inventory-summary -->

Inventarul restricționat furnizează câmpurile solicitate pentru fiecare rădăcină: modul, calea,
limbajul, runtime-ul declarat, declarația SDK-ului MCP și versiunea rezolvată când
sunt disponibile, versiunile de protocol menționate și observate, semnalele de transport, starea
revizuirii autentificării, detectarea testelor, starea revizuirii pașilor de/execuție din README și numărătorile alertelor
după severitate. Potrivirile după cuvinte-cheie nu dovedesc corectitudinea autorizării
sau comportamentul transportului.

### Versiuni fixate și decizii de compatibilitate

- Pachetele TypeScript modulare actuale din exemplul de autentificare rezolvă la SDK 2.4.0;
  intervalele din manifestul său sunt compatibile cu această ramură stabilă.
- Exemplele testate cu SDK-ul monolitic 1.x rămân vechi. Păstrați etichetele până când
  importurile, API-urile, manifestele, clienții și verificările de protocol sunt migrate împreună;
  doar o compilare TypeScript reușită nu este suficientă.
- Exemplul Python din studiul de caz `<2` fixează versiunea pentru a proteja compatibilitatea cu Chainlit/Semantic Kernel
  . O rezolvare nouă, cu constrângeri, a trecut `pip-audit`. Eliminarea
  fixării fără testarea integrării este **NEVERIFICATĂ**.
- Rust `rmcp` Declarațiile 2.1.0 rămân în urma versiunii stabile 3.12.1. Exemplele Java care folosesc Spring
  AI 2.0.2 rămân în urma versiunii 2.1.0. Compatibilitatea și remedierea în aceste condiții
  necesită lanțurile de instrumente care lipsesc; nu s-a aplicat nicio actualizare majoră netestată.
- Declarațiile C# la versiunea 2.4.0 corespund referinței SDK observate, însă restaurarea pachetelor, compilările,
  testele și execuția protocolului rămân **NEVERIFICATE**.
- Dependențele Inspector includ componente SDK mai vechi și pre-lansare. Discrepanța
  oglinzii nu permite să afirmăm că a fost instalată cea mai recentă versiune de Inspector.

Anexa restricționată include indexul fixărilor pentru liniile sursă și deciziile.
Menționările în text nu sunt tratate automat ca limite de dependențe impuse.

## Conformitatea cu specificația

Stările de mai jos se aplică **dovezilor citate**, nu tuturor aparițiilor din
depozit. Documentația corectă nu este același lucru cu respectarea protocolului la runtime.

<!-- audit:conformance -->

| Cerință | Evaluare | Fișier/dovezi cu numerele liniilor | Calificare |
|---|---|---|---|
| Nucleu fără stare și metadate ale cererii | Corect în ghid; codul vechi rămâne | `01-CoreConcepts/mcp-2026-07-28.md:73` | Au trecut șapte verificări moderne de descoperire Python; opt ținte JS/TS testate folosesc încă handshake-ul vechi. |
| Erori de descoperire și de versiune | Corect în ghid și în subsetul modern testat | `01-CoreConcepts/mcp-2026-07-28.md:73` | Șapte ținte au respins o versiune neacceptată cu -32022. |
| Antete de rutare și GET eliminat/reluarea sesiunii | Corect în ghid; alte exemple HTTP NEVERIFICATE | `01-CoreConcepts/mcp-2026-07-28.md:59`; `01-CoreConcepts/mcp-2026-07-28.md:147` | Testele HTTP de autentificare trec; nu există o aserțiune de conformitate HTTP pentru întregul depozit. |
| Cereri și răspunsuri de intrare MRTR | Exemplu incorect corectat | `01-CoreConcepts/mcp-2026-07-28.md:106` | Exemplul folosește acum metoda/params și o schemă de obiect; InputRequiredResult a fost validat față de tipurile MCP 2.3.0. |
| resultType obligatoriu | S-a adăugat explicația lipsă; subsetul testat este corect | `01-CoreConcepts/mcp-2026-07-28.md:135` | Toate răspunsurile observate la testele smoke moderne reușite conțin complete. |
| Ping și setLevel pentru logging eliminate/setLevel | S-a adăugat explicația lipsă | `01-CoreConcepts/mcp-2026-07-28.md:151` | Nivelul de logare per cerere este documentat; absența acestor metode nu a fost testată exhaustiv. |
| Sarcini și extensii | Corect în ghid; etichetele din ghidul de studiu au fost corectate | `01-CoreConcepts/mcp-2026-07-28.md:170` | Integrările experimentale Tasks nu au fost executate complet. |
| Câmpuri cache și liste deterministe | Explicația incompletă a fost corectată; subsetul testat a fost observat | `01-CoreConcepts/mcp-2026-07-28.md:144` | Au fost inspectate răspunsurile smoke moderne care pot fi memorate în cache; listele repetate de instrumente și-au păstrat ordinea în cadrul fiecărui proces. |
| Eroare de resursă lipsă -32602 | Corect în ghid; acoperirea erorilor la runtime NEVERIFICATĂ | `01-CoreConcepts/mcp-2026-07-28.md:225` | Nu se afirmă că a fost testată ramura de resursă lipsă a fiecărui server. |
| 3.14 Eșantionare | Notificarea de depreciere și înlocuitorul sunt corecte | `03-GettingStarted/14-sampling/README.md:4` | Apelurile de înlocuire bazate pe furnizor sunt NEVERIFICATE fără acreditări. |
| 5.4 Rădăcini | Notificarea de depreciere și înlocuitorul sunt corecte | `05-AdvancedTopics/mcp-root-contexts/README.md:4` | Rădăcinile nu sunt în mod explicit un mecanism de control al accesului. |
| 5.6 Eșantionare | Notificarea de depreciere și înlocuitorul sunt corecte | `05-AdvancedTopics/mcp-sampling/README.md:4` | Reglare/exemplele cu furnizorii nu au fost executate exhaustiv. |
| Gestionarea explicită a referințelor între apeluri | Corect în ghid; a fost adăugată o clarificare privind autorizarea | `01-CoreConcepts/mcp-2026-07-28.md:93` | Sunt documentate asocierea cu apelantul, autorizarea per operațiune, expirarea și revocarea. |
| gazdă/client/server/terminologia modelului | Corect în definițiile de bază eșantionate; revizuirea globală este NEVERIFICATĂ | `01-CoreConcepts/README.md:91`; `01-CoreConcepts/README.md:109` | O gazdă creează componente client; intenția modelului nu constituie, prin ea însăși, o implementare de transport MCP. |

<!-- /audit:conformance -->

Șapte ținte Python au acceptat descoperirea din 2026-07-28 și au respins o versiune nesuportată
cu versiunea `-32022`ținte JavaScript/TypeScript au negociat versiunea veche
În schimb, cererile repetate `tools/list` au avut o ordine stabilă în cadrul
fiecărui proces testat. Acest lucru nu demonstrează ordonarea între instanțe sau toate
scenariile suitei de conformitate.

## Rezultatele eșantionului

**TRECUT** mai jos înseamnă că verificarea numită a trecut, nu că a trecut fiecare scenariu solicitat
cap-coadă. **REMEDIAT** identifică un defect reprodus și corectat
. **EȘUAT** înseamnă că o verificare executată a eșuat. **BLOCAT** înseamnă că acoperirea necesară
este incompletă. Urmează matricea completă pentru fiecare rădăcină.

<!-- audit:sample-results -->

| Rădăcină | Verificări executate | Stare | Calificare |
|---|---|---|---|
| `02-Security/samples/cimd-dcr-auth` | Pachet npm TRECUT | BLOCAT | Verificările de compilare și/instalare au trecut; acoperirea completă a integrării/eșantionului rămâne incompletă |
| `03-GettingStarted/01-first-server/solution/dotnet` | Execuție NEVERIFICATĂ; doar inventar static | BLOCAT | Configurarea curată necesară, doar cu README, apelurile de instrumente la execuție/sau integrările nu au fost testate integral |
| `03-GettingStarted/01-first-server/solution/java` | Execuție NEVERIFICATĂ; doar inventar static | BLOCAT | Configurarea curată necesară, doar cu README, apelurile de instrumente la execuție/sau integrările nu au fost testate integral |
| `03-GettingStarted/01-first-server/solution/python` | stdio TRECUT (2026-07-28) | BLOCAT | Testul rapid stdio a trecut; nu este o validare completă a README,/a serviciului cloud/sau HTTP |
| `03-GettingStarted/01-first-server/solution/rust` | Execuție NEVERIFICATĂ; doar inventar static | BLOCAT | Configurarea curată necesară, doar cu README, apelurile de instrumente la execuție/sau integrările nu au fost testate integral |
| `03-GettingStarted/01-first-server/solution/typescript` | Pachet npm TRECUT; stdio TRECUT (2025-11-25) | BLOCAT | Testul rapid stdio a trecut; nu este o validare completă a README,/a serviciului cloud/sau HTTP |
| `03-GettingStarted/02-client` | Execuție NEVERIFICATĂ; doar inventar static | BLOCAT | Configurarea curată necesară, doar cu README, apelurile de instrumente la execuție/sau integrările nu au fost testate integral |
| `03-GettingStarted/02-client/solution/dotnet` | Execuție NEVERIFICATĂ; doar inventar static | BLOCAT | Configurarea curată necesară, doar cu README, apelurile de instrumente la execuție/sau integrările nu au fost testate integral |
| `03-GettingStarted/02-client/solution/java` | Execuție NEVERIFICATĂ; doar inventar static | BLOCAT | Configurarea curată necesară, doar cu README, apelurile de instrumente la execuție/sau integrările nu au fost testate integral |
| `03-GettingStarted/02-client/solution/python` | Execuție NEVERIFICATĂ; doar inventar static | BLOCAT | Configurarea curată necesară, doar cu README, apelurile de instrumente la execuție/sau integrările nu au fost testate integral |
| `03-GettingStarted/02-client/solution/rust` | Execuție NEVERIFICATĂ; doar inventar static | BLOCAT | Configurarea curată necesară, doar cu README, apelurile de instrumente la execuție/sau integrările nu au fost testate integral |
| `03-GettingStarted/02-client/solution/server` | Execuție NEVERIFICATĂ; doar inventar static | BLOCAT | Configurarea curată necesară, doar cu README, apelurile de instrumente la execuție/sau integrările nu au fost testate integral |
| `03-GettingStarted/02-client/solution/typescript` | Pachet npm TRECUT; stdio TRECUT (2025-11-25) | BLOCAT | Testul rapid stdio a trecut; nu este o validare completă a README,/a serviciului cloud/sau HTTP |
| `03-GettingStarted/03-llm-client/solution/dotnet` | Execuție NEVERIFICATĂ; doar inventar static | BLOCAT | Configurarea curată necesară, doar cu README, apelurile de instrumente la execuție/sau integrările nu au fost testate integral |
| `03-GettingStarted/03-llm-client/solution/java` | Execuție NEVERIFICATĂ; doar inventar static | BLOCAT | Configurarea curată necesară, doar cu README, apelurile de instrumente la execuție/sau integrările nu au fost testate integral |
| `03-GettingStarted/03-llm-client/solution/python` | Execuție NEVERIFICATĂ; doar inventar static | BLOCAT | Configurarea curată necesară, doar cu README, apelurile de instrumente la execuție/sau integrările nu au fost testate integral |
| `03-GettingStarted/03-llm-client/solution/rust` | Execuție NEVERIFICATĂ; doar inventar static | BLOCAT | Configurarea curată necesară, doar cu README, apelurile de instrumente la execuție/sau integrările nu au fost testate integral |
| `03-GettingStarted/03-llm-client/solution/typescript` | Pachet npm TRECUT; stdio TRECUT (2025-11-25) | BLOCAT | Testul rapid stdio a trecut; nu este o validare completă a README,/a serviciului cloud/sau HTTP |
| `03-GettingStarted/05-stdio-server/solution/dotnet` | Execuție NEVERIFICATĂ; doar inventar static | BLOCAT | Configurarea curată necesară, doar cu README, apelurile de instrumente la execuție/sau integrările nu au fost testate integral |
| `03-GettingStarted/05-stdio-server/solution/python` | stdio TRECUT (2026-07-28) | BLOCAT | Testul rapid stdio a trecut; nu este o validare completă a README,/a serviciului cloud/sau HTTP |
| `03-GettingStarted/05-stdio-server/solution/typescript` | Pachet npm TRECUT; stdio TRECUT (2025-11-25) | BLOCAT | Testul rapid stdio a trecut; nu este o validare completă a README,/a serviciului cloud/sau HTTP |
| `03-GettingStarted/06-http-streaming/solution/dotnet` | Execuție NEVERIFICATĂ; doar inventar static | BLOCAT | Configurarea curată necesară, doar cu README, apelurile de instrumente la execuție/sau integrările nu au fost testate integral |
| `03-GettingStarted/06-http-streaming/solution/java/calculator-client` | Execuție NEVERIFICATĂ; doar inventar static | BLOCAT | Configurarea curată necesară, doar cu README, apelurile de instrumente la execuție/sau integrările nu au fost testate integral |
| `03-GettingStarted/06-http-streaming/solution/java/calculator-server` | Execuție NEVERIFICATĂ; doar inventar static | BLOCAT | Configurarea curată necesară, doar cu README, apelurile de instrumente la execuție/sau integrările nu au fost testate integral |
| `03-GettingStarted/06-http-streaming/solution/python` | Execuție NEVERIFICATĂ; doar inventar static | BLOCAT | Configurarea curată necesară, doar cu README, apelurile de instrumente la execuție/sau integrările nu au fost testate integral |
| `03-GettingStarted/06-http-streaming/solution/rust/calculator-httpclient` | Execuție NEVERIFICATĂ; doar inventar static | BLOCAT | Configurarea curată necesară, doar cu README, apelurile de instrumente la execuție/sau integrările nu au fost testate integral |
| `03-GettingStarted/06-http-streaming/solution/rust/calculator-httpserver` | Execuție NEVERIFICATĂ; doar inventar static | BLOCAT | Configurarea curată necesară, doar cu README, apelurile de instrumente la execuție/sau integrările nu au fost testate integral |
| `03-GettingStarted/10-advanced/code/python` | stdio TRECUT (2026-07-28) | BLOCAT | Testul rapid stdio a trecut; nu este o validare completă a README,/a serviciului cloud/sau HTTP |
| `03-GettingStarted/10-advanced/code/typescript` | Pachet npm EȘUAT | EȘUAT | Compilarea a trecut; testul declarat este un substituent care eșuează |
| `03-GettingStarted/11-simple-auth/code/basic/python` | Execuție NEVERIFICATĂ; doar inventar static | BLOCAT | Configurarea curată necesară, doar cu README, apelurile de instrumente la execuție/sau integrările nu au fost testate integral |
| `03-GettingStarted/11-simple-auth/code/basic/typescript` | Pachet npm TRECUT | BLOCAT | Verificările de compilare și/instalare au trecut; acoperirea completă a integrării/eșantionului rămâne incompletă |
| `03-GettingStarted/11-simple-auth/code/jwt-lab/python` | Execuție NEVERIFICATĂ; doar inventar static | BLOCAT | Configurarea curată necesară, doar cu README, apelurile de instrumente la execuție/sau integrările nu au fost testate integral |
| `03-GettingStarted/11-simple-auth/code/jwt-lab/typescript` | Pachet npm TRECUT | BLOCAT | Verificările de compilare și/instalare au trecut; acoperirea completă a integrării/eșantionului rămâne incompletă |
| `03-GettingStarted/11-simple-auth/solution/python` | Execuție NEVERIFICATĂ; doar inventar static | BLOCAT | Configurarea curată necesară, doar cu README, apelurile de instrumente la execuție/sau integrările nu au fost testate integral |
| `03-GettingStarted/11-simple-auth/solution/typescript` | Pachet npm TRECUT | BLOCAT | Verificările de compilare și/instalare au trecut; acoperirea completă a integrării/eșantionului rămâne incompletă |
| `03-GettingStarted/14-sampling/code/python` | Execuție NEVERIFICATĂ; doar inventar static | BLOCAT | Configurarea curată necesară, doar cu README, apelurile de instrumente la execuție/sau integrările nu au fost testate integral |
| `03-GettingStarted/14-sampling/solution/python` | Execuție NEVERIFICATĂ; doar inventar static | BLOCAT | Configurarea curată necesară, doar cu README, apelurile de instrumente la execuție/sau integrările nu au fost testate integral |
| `03-GettingStarted/15-mcp-apps/assignment/typescript` | Execuție NEVERIFICATĂ; doar inventar static | BLOCAT | Configurarea curată necesară, doar cu README, apelurile de instrumente la execuție/sau integrările nu au fost testate integral |
| `03-GettingStarted/15-mcp-apps/code/typescript/my-app` | Pachet npm EȘUAT | EȘUAT | Compilarea a trecut; testul declarat este un substituent care eșuează |
| `03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host` | Pachet npm EȘUAT | BLOCAT | Instalarea curată a fost blocată de un artefact indisponibil de pe oglinda necesară |
| `03-GettingStarted/samples/csharp/src` | Execuție NEVERIFICATĂ; doar inventar static | BLOCAT | Configurarea curată necesară, doar cu README, apelurile de instrumente la execuție/sau integrările nu au fost testate integral |
| `03-GettingStarted/samples/java/calculator` | Execuție NEVERIFICATĂ; doar inventar static | BLOCAT | Configurarea curată necesară, doar cu README, apelurile de instrumente la execuție/sau integrările nu au fost testate integral |
| `03-GettingStarted/samples/javascript` | Pachet npm TRECUT; stdio TRECUT (2025-11-25) | REMEDIAT | Eroarea de protocol stdout reprodusă a fost corectată; regresia pentru aritmetică și împărțirea la zero a trecut |
| `03-GettingStarted/samples/python` | stdio TRECUT (2026-07-28); 2 teste pytest și verificările directe ale funcției de protocol/TRECUT | TRECUT | Verificările stdio ale Calculatorului au trecut; nu reprezintă o certificare generală de conformitate |
| `03-GettingStarted/samples/rust` | Execuție NEVERIFICATĂ; doar inventar static | BLOCAT | Configurarea curată necesară, doar cu README, apelurile de instrumente la execuție/sau integrările nu au fost testate integral |
| `03-GettingStarted/samples/typescript` | Pachet npm TRECUT; stdio TRECUT (2025-11-25) | REMEDIAT | Eroarea de protocol stdout reprodusă a fost corectată; regresia pentru aritmetică și împărțirea la zero a trecut |
| `04-PracticalImplementation/samples/csharp/src/AppHost` | Execuție NEVERIFICATĂ; doar inventar static | BLOCAT | Configurarea curată necesară, doar cu README, apelurile de instrumente la execuție/sau integrările nu au fost testate integral |
| `04-PracticalImplementation/samples/csharp/src/Calculator` | Execuție NEVERIFICATĂ; doar inventar static | BLOCAT | Configurarea curată necesară, doar cu README, apelurile de instrumente la execuție/sau integrările nu au fost testate integral |
| `04-PracticalImplementation/samples/csharp/src/ServiceDefaults` | Execuție NEVERIFICATĂ; doar inventar static | BLOCAT | Configurarea curată necesară, doar cu README, apelurile de instrumente la execuție/sau integrările nu au fost testate integral |
| `04-PracticalImplementation/samples/java/containerapp` | Execuție NEVERIFICATĂ; doar inventar static | BLOCAT | Configurarea curată necesară, doar cu README, apelurile de instrumente la execuție/sau integrările nu au fost testate integral |
| `04-PracticalImplementation/samples/javascript` | Pachet npm TRECUT; stdio TRECUT (2025-11-25) | BLOCAT | Testul rapid stdio a trecut; nu este o validare completă a README,/a serviciului cloud/sau HTTP |
| `04-PracticalImplementation/samples/python` | stdio TRECUT (2026-07-28) | BLOCAT | Testul rapid stdio a trecut; nu este o validare completă a README,/a serviciului cloud/sau HTTP |
| `04-PracticalImplementation/samples/typescript` | Pachet npm TRECUT; stdio TRECUT (2025-11-25) | BLOCAT | Testul rapid stdio a trecut; nu este o validare completă a README,/a serviciului cloud/sau HTTP |
| `05-AdvancedTopics` | Execuție NEVERIFICATĂ; doar inventar static | BLOCAT | Configurarea curată necesară, doar cu README, apelurile de instrumente la execuție/sau integrările nu au fost testate integral |
| `05-AdvancedTopics/mcp-foundry-agent-integration` | Execuție NEVERIFICATĂ; doar inventar static | BLOCAT | Configurarea curată necesară, doar cu README, apelurile de instrumente la execuție/sau integrările nu au fost testate integral |
| `05-AdvancedTopics/mcp-oauth2-demo` | Execuție NEVERIFICATĂ; doar inventar static | BLOCAT | Configurarea curată necesară, doar cu README, apelurile de instrumente la execuție/sau integrările nu au fost testate integral |
| `05-AdvancedTopics/web-search-mcp` | Execuție NEVERIFICATĂ; doar inventar static | BLOCAT | Configurarea curată necesară, doar cu README, apelurile de instrumente la execuție/sau integrările nu au fost testate integral |
| `08-BestPractices/reliability-sidecars/python` | 6 cazuri unittest TRECUTE | TRECUT | A fost testat exercițiul documentat de fiabilitate locală; nu se afirmă integrarea cu servicii găzduite |
| `09-CaseStudy/docs-mcp/solution/python` | Execuție NEVERIFICATĂ; doar inventar static | BLOCAT | Configurarea curată necesară, doar cu README, apelurile de instrumente la execuție/sau integrările nu au fost testate integral |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/code` | Execuție NEVERIFICATĂ; doar inventar static | BLOCAT | Configurarea curată necesară, doar cu README, apelurile de instrumente la execuție/sau integrările nu au fost testate integral |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp` | stdio TRECUT (2026-07-28) | BLOCAT | Testul rapid stdio a trecut; nu este o validare completă a README,/a serviciului cloud/sau HTTP |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/inspector` | Pachet npm TRECUT | BLOCAT | Verificările de compilare și/instalare au trecut; acoperirea completă a integrării/eșantionului rămâne incompletă |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server` | stdio BLOCAT (2026-07-28) | BLOCAT | Descoperirea și/verificarea meteo simulată au trecut; instrumentele Git externe și VS Code nu au fost apelate în mod deliberat |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/inspector` | Pachet npm TRECUT | BLOCAT | Verificările de compilare și/instalare au trecut; acoperirea completă a integrării/eșantionului rămâne incompletă |
| `11-MCPServerHandsOnLabs/00-Introduction` | Execuție NEVERIFICATĂ; doar inventar static | BLOCAT | Configurarea curată necesară, doar cu README, apelurile de instrumente la execuție/sau integrările nu au fost testate integral |
| `11-MCPServerHandsOnLabs/01-Architecture` | Execuție NEVERIFICATĂ; doar inventar static | BLOCAT | Configurarea curată necesară, doar cu README, apelurile de instrumente la execuție/sau integrările nu au fost testate integral |
| `11-MCPServerHandsOnLabs/02-Security` | Execuție NEVERIFICATĂ; doar inventar static | BLOCAT | Configurarea curată necesară, doar cu README, apelurile de instrumente la execuție/sau integrările nu au fost testate integral |
| `11-MCPServerHandsOnLabs/03-Setup` | Execuție NEVERIFICATĂ; doar inventar static | BLOCAT | Configurarea curată necesară, doar cu README, apelurile de instrumente la execuție/sau integrările nu au fost testate integral |
| `11-MCPServerHandsOnLabs/04-Database` | Execuție NEVERIFICATĂ; doar inventar static | BLOCAT | Configurarea curată necesară, doar cu README, apelurile de instrumente la execuție/sau integrările nu au fost testate integral |
| `11-MCPServerHandsOnLabs/05-MCP-Server` | Execuție NEVERIFICATĂ; doar inventar static | BLOCAT | Configurarea curată necesară, doar cu README, apelurile de instrumente la execuție/sau integrările nu au fost testate integral |
| `11-MCPServerHandsOnLabs/06-Tools` | Runtime NEVERIFICAT; doar inventar static | BLOCAT | Configurarea curată necesară, doar pe baza README-ului, runtime-ul/apelurile instrumentelor sau integrările nu au fost testate complet |
| `11-MCPServerHandsOnLabs/07-Semantic-Search` | Runtime NEVERIFICAT; doar inventar static | BLOCAT | Configurarea curată necesară, doar pe baza README-ului, runtime-ul/apelurile instrumentelor sau integrările nu au fost testate complet |
| `11-MCPServerHandsOnLabs/08-Testing` | Runtime NEVERIFICAT; doar inventar static | BLOCAT | Configurarea curată necesară, doar pe baza README-ului, runtime-ul/apelurile instrumentelor sau integrările nu au fost testate complet |
| `11-MCPServerHandsOnLabs/09-VS-Code` | Runtime NEVERIFICAT; doar inventar static | BLOCAT | Configurarea curată necesară, doar pe baza README-ului, runtime-ul/apelurile instrumentelor sau integrările nu au fost testate complet |
| `11-MCPServerHandsOnLabs/10-Deployment` | Runtime NEVERIFICAT; doar inventar static | BLOCAT | Configurarea curată necesară, doar pe baza README-ului, runtime-ul/apelurile instrumentelor sau integrările nu au fost testate complet |
| `11-MCPServerHandsOnLabs/11-Monitoring` | Runtime NEVERIFICAT; doar inventar static | BLOCAT | Configurarea curată necesară, doar pe baza README-ului, runtime-ul/apelurile instrumentelor sau integrările nu au fost testate complet |
| `11-MCPServerHandsOnLabs/12-Best-Practices` | Runtime NEVERIFICAT; doar inventar static | BLOCAT | Configurarea curată necesară, doar pe baza README-ului, runtime-ul/apelurile instrumentelor sau integrările nu au fost testate complet |

<!-- /audit:sample-results -->

### Comenzi și rezultate observate

| Verificare | Comenzi | Dovezi observate |
|---|---|---|
| Verificări ale proiectelor npm | În fiecare dintre cele 17 proiecte: `npm ci --ignore-scripts --no-audit --no-fund`, compilarea declarată, testele declarate, dacă există | Au trecut 14 grupuri de comenzi, 3 au eșuat. Majoritatea proiectelor nu au teste. Scripturile din ciclul de viață au fost dezactivate intenționat, deci aceasta nu reprezintă executarea literală a fiecărei proceduri de configurare din README. |
| Test de regresie pentru calculator | JavaScript `npm test`; TypeScript `npm test` compilări, apoi execută testul comun | Ambele au trecut. Înainte de remediere, textul de pornire din stdout provoca eșecul analizei JSON. Sunt verificate toate cele patru instrumente aritmetice și împărțirea la zero. |
| Autentificare TypeScript | `npm run build` și `npm test` | Compilarea și cele 12 teste au trecut. Autentificarea prin furnizorul extern de autorizare nu a fost testată. |
| Calculator Python | `python -m pytest -q`; existente `test_calculator.py` | Două teste pytest și verificări directe ale funcțiilor protocolului/au trecut. |
| Sidecar de fiabilitate | `python -m unittest discover` în directorul său de exemple | Șase teste au trecut, inclusiv cazurile de eșec,/repornire/și concurență. |
| Test rapid al protocolului stdio | La nivel de sesiune `smoke-stdio.py` pornește fiecare server și trimite JSON-RPC | 14 REUȘITE, 1 BLOCAT. Descoperirea sau inițializarea veche, listarea repetată a instrumentelor, apelurile sigure la instrumente examinate, resursele expuse,/șabloanele și solicitările au fost testate. Câmpurile moderne necesare `resultType` și câmpurile cache au fost inspectate. |
| Sintaxa Python | Analizează toate fișierele Python în engleză urmărite cu `ast.parse` | Au fost analizate 39 de fișiere. Aceasta nu confirmă corectitudinea la runtime. |
| Restaurarea blocărilor de laborator | `python -m uv sync --project <lab> --frozen --offline --no-dev --python <audit-python>` | Ambele fișiere canonice de blocare finale au fost restaurate; câte 38 de pachete fiecare. Verificările rapide au folosit exact aceste medii de laborator. |

Proiectele TypeScript avansat și MCP Apps my-app se compilează, dar scripturile lor de test declarate sunt substituenți care eșuează.
Basic-host nu poate finaliza instalarea curată
deoarece oglinda configurată returnează 404 pentru un artefact necesar.
Nu eliminați tacit aceste eșecuri și nu afirmați că exemplele au fost testate complet.

Node 24.23.0 și Python 3.13.14 au fost folosite în instrumente de audit izolate. Gazda
avea un runtime .NET, dar nu avea SDK-ul .NET și nici un lanț de instrumente/Maven pentru Java sau/Cargo pentru Rust.
Aceste compilări, teste, scanări native și verificări live ale protocolului sunt **NEVERIFICATE**.
Nu s-au făcut modificări globale ale runtime-ului pe mașina partajată.

Codul susținut de cloud, retragerea modelelor/disponibilitatea implementării, Azure
configurația, fluxurile live ale furnizorilor OAuth, izolarea RLS a bazei de date, interacțiunea cu VS Code
și comportamentul HTTP în afara testelor de autentificare rămân **NEVERIFICATE**.
Nu au fost furnizate acreditări. Nu trebuie presupus că aliasurile de implementare sunt
ID-uri canonice de model. Nu fiecare fragment din README a fost compilat sau comparat cu
implementarea sa și nu au fost adăugate teste rapide lipsă în toate laboratoarele.

## Constatări de securitate

### Examinarea conținutului

Ghidul [de securitate al sursei](./02-Security/mcp-security-best-practices.md)
acoperă deja validarea audienței tokenului, lipsa retransmiterii, identificatorii asociați apelantului,
privilegiul minim, limitele de intrare, modificările definițiilor instrumentelor și consimțământul pentru proxy.
Exemplul de [autentificare](./02-Security/samples/cimd-dcr-auth/README.md) face distincția între
validarea serverului de resurse și responsabilitățile/serverului de autorizare al clientului,
preferă CIMD, documentează controalele PKCE și SSRF și include teste executate pentru JWT și
scopuri. Aceste observații nu reprezintă o examinare completă a fiecărui fragment de securitate.

<!-- audit:security-coverage -->

| Subiect | Evaluare | Fișier/dovezi privind liniile |
|---|---|---|
| OAuth 2.1 / PKCE | Prezent în configurarea autentificării; fluxul live cu furnizorul NEVERIFICAT | `02-Security/samples/cimd-dcr-auth/README.md:88` |
| Metadate pentru resurse protejate și indicatori de resurse | Prezent în ghidul de autentificare; interoperabilitatea între furnizori NEVERIFICATĂ | `02-Security/samples/cimd-dcr-auth/README.md:25`; `02-Security/samples/cimd-dcr-auth/README.md:160` |
| Validarea audienței / fără retransmitere | Prezent; JWT/testele de scop trec în exemplul de autentificare | `02-Security/mcp-security-best-practices.md:42` |
| Validarea emitentului RFC 9207 | Regula condițională pentru emitentul lipsă a fost corectată; fluxul din browserul clientului NEVERIFICAT | `01-CoreConcepts/mcp-2026-07-28.md:184` |
| CIMD preferat / DCR depreciat | Prezent; clasificarea mecanismului a fost testată | `02-Security/samples/cimd-dcr-auth/README.md:7` |
| Confused deputy | Prezent; implementarea completă a proxy-ului NEVERIFICATĂ | `02-Security/mcp-security-best-practices.md:124` |
| SSRF | Documentat ca responsabilitate a serverului de autorizare; amploarea implementării NEVERIFICATĂ | `02-Security/samples/cimd-dcr-auth/README.md:263` |
| Deturnarea sesiunilor și a identificatorilor | Prezent pentru identificatori; toate sesiunile vechi păstrate NEVERIFICATE | `02-Security/mcp-security-best-practices.md:56` |
| Injectarea de prompturi, otrăvirea și rug pulls | Limite/controalele pentru modificarea metadatelor sunt prezente; eficacitatea NEVERIFICATĂ | `02-Security/mcp-security-best-practices.md:76` |
| Privilegiu minim și validarea intrărilor | Prezent; nu dovedește că fiecare exemplu încorporat le aplică | `02-Security/mcp-security-best-practices.md:83` |
| Loopback / Origin / Rebinding DNS | NEVERIFICAT în toate exemplele HTTP | `03-GettingStarted/11-simple-auth/README.md:235` |
| Gestionarea secretelor și a tokenurilor/Înregistrarea PII | Acoperire parțială a scanerului; istoricul și toate căile de înregistrare NEVERIFICATE | `02-Security/mcp-security-best-practices.md:45` |
| Entra ID și RLS-ul bazei de date | Textul selectat a fost inspectat; izolarea între locatari și fluxul live de identitate NEVERIFICATE | `05-AdvancedTopics/mcp-security-entra/README.md:85`; `11-MCPServerHandsOnLabs/02-Security/README.md:80` |

<!-- /audit:security-coverage -->

Textul didactic corectat explică respingerea condițională a`iss` lipsei,
starea MRTR protejată prin integritate și autorizarea la fiecare operație asupra identificatorilor.
Baza de date, OAuth avansat, Entra ID și celelalte exemple mari încorporate
necesită în continuare testare la runtime și examinare semantică linie cu linie. Nu se afirmă că
toată autorizarea, shell-ul, SQL-ul, căile fișierelor, Origin, înregistrarea tokenurilor sau gestionarea PII
sunt sigure.

### Acoperirea examinării codului

Instrumentul de examinare a securității disponibil în acest mediu accepta doar fișiere modificate
și a refuzat examinarea versiunii de bază când diferența inițială era goală. Prin urmare,
răspunsul pentru diferența goală **nu este** o evaluare a vulnerabilităților din versiunea de bază.
Nu se afirmă aici că a fost confirmată independent vreo vulnerabilitate nouă în sursa de bază.

| # | Severitate | Fișier | Linii | Vulnerabilitate | Încredere |
|---|----------|------|-------|---------------|------------|

Un tabel gol consemnează **examinarea incompletă a versiunii de bază,**, nu absența riscurilor în depozit.
Alertele cunoscute privind dependențele sunt enumerate complet în Registrul restricționat al alertelor.
Constatările potențial sensibile din sursă trebuie raportate către MSRC, nu prin probleme publice.

### Scanere de dependențe și secrete

| Scaner | Rezultat | Limitele acoperirii |
|---|---|---|
| `npm audit --package-lock-only --json` | Încercat pentru toate cele 17 manifeste npm; blocat în mare parte de HTTP 429 la serviciul de audit configurat | Un audit ulterior, reușit, al proiectului de autentificare raportează totuși o alertă cunoscută nerezolvată. Accesul direct la registru a eșuat din cauza TLS. Eșecul nu înseamnă că nu există vulnerabilități; acoperirea noilor alerte rămâne neverificată. |
| `pip-audit` | Nicio vulnerabilitate cunoscută în toate cele cinci ținte de rezolvare/a manifestelor Python examinate | Mediul calculatorului, cerințele avansate, cerințele restricționate ale studiului de caz și ambele medii exacte de laborator înghețate. Versiunea inițială învechită de pip a instrumentelor a fost actualizată în mediul izolat și scanată din nou. Acestea sunt rezolvări proaspete sau verificări ale mediilor exacte, după cum este indicat, nu o scanare a tuturor fișierelor de blocare istorice. |
| Scanare nativă NuGet | **NEVERIFICAT** | `dotnet list package --vulnerable --include-transitive` necesită SDK-ul absent. |
| OWASP dependency-check | **NEVERIFICAT** | Instrumentele Java/și Maven lipsesc. |
| `cargo audit` | **NEVERIFICAT** | Instrumentele Rust/și Cargo lipsesc. Patru alerte Rust rămân documentate. |
| `govulncheck` | Nu se aplică | Nu au fost detectate manifeste Go. |
| Gitleaks 8.30.1 | Trei candidați redactați din arborele de lucru | Triajul privat a identificat o substituție shell care nu este un secret și două JWT-uri expirate din documentație. Validitatea semnăturilor și acceptarea actuală a acestor tokenuri rămân neverificate; niciunul nu este confirmat drept acreditare activă. Traducerile generate, dependențele și compilările au fost excluse. Istoricul Git nu a fost scanat. |

Scanările suplimentare finalizate nu au stabilit nicio alertă nouă confirmată a aplicației, în afara registrului activ
Nu este o dovadă că GitHub a găsit fiecare problemă, având în vedere scanările native incomplete.
Dacă un candidat este o acreditare reală, considerați-o compromisă: proprietarul trebuie
să o rotească imediat și să decidă dacă rescrie istoricul.
Nu copiați valorile tokenurilor în probleme, cereri de modificare sau în acest raport.

### Setările de securitate ale depozitului

Setările au fost doar inspectate; niciuna nu a fost modificată.

| Setare | Observație | Acțiune recomandată |
|---|---|---|
| Alerte Dependabot | Acces funcțional în citire la 185 de alerte active; punctul final al setărilor a returnat HTTP 404 | Un administrator trebuie să confirme setările și să permită recalcularea după îmbinări. |
| Actualizări de securitate | **NEVERIFICAT: HTTP 404** | Este necesară verificarea de către administrator; absența cererilor Dependabot deschise nu dovedește că actualizările sunt dezactivate. |
| Actualizări de versiune | Niciunul urmărit `.github/dependabot.yml` sau `.yaml` găsit | Adăugați acoperire pentru fiecare director de manifeste și ecosistem după examinarea responsabililor proiectului. |
| Configurarea implicită CodeQL/limbile | **NEVERIFICAT: HTTP 403**, este necesară autorizarea administratorului; nu a fost găsit niciun flux de lucru CodeQL urmărit | Confirmați configurația efectivă și acoperirea limbajelor prezente. |
| Scanarea secretelor/protecția la trimitere | **NEVERIFICATĂ**: punctul final al alertelor a returnat 404; setările de securitate ale depozitului lipsesc din răspuns | Administratorul trebuie să facă distincția între funcționalități dezactivate și acces insuficient. |
| Raportarea privată a vulnerabilităților | API-ul a returnat explicit `enabled: false` | Confirmați politica împreună cu responsabilii proiectului; MSRC este canalul de raportare documentat. Nu activați fără aprobare un canal concurent de raportare. |

## Probleme în documentație

Verificatorul de linkuri a analizat **158 de fișiere Markdown în engleză**, și a găsit **599 de apariții de linkuri locale
și** 601 de destinații externe unice **înaintea noului raport.** Au fost găsite 583 de căi locale existente și 16 apariții cu căi lipsă. Dintre destinațiile externe,
530 erau accesibile, iar 34 erau răspunsuri HTTP 404
410 candidați au fost confirmați cu GET,/27 de răspunsuri HTTP neverificate, 9 erori de rețea și 1 exemplu omis
cu URL local./Un răspuns 404 autentificat sau dependent de context poate să nu indice o resursă retrasă.
Sursă

<!-- audit:links -->

| Destinație | Constatare | Cale lipsă |
|---|---|---|
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/README.md` | `.vscode/tasks.json` | 4 apariții (Cale lipsă) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/README.md` | `.vscode/launch.json` | 2 apariții (Cale lipsă) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/README.md` | `.aitk/mcp.json` | 2 apariții (Cale lipsă) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/README.md` | `.vscode/tasks.json` | 4 apariții (Cale lipsă) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/README.md` | `.vscode/launch.json` | 2 apariții (Cale lipsă) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/README.md` | `.aitk/mcp.json` | 2 apariții (GET a returnat 404; înlocuitorul NEVERIFICAT) |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/azure/ai-services/content-safety/concepts/prompt-shield | GET a returnat 404; înlocuitorul NEVERIFICAT |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/rest/api/contentsafety/ | GET a returnat 404; înlocuitorul NEVERIFICAT |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-csharp | GET a returnat 404; înlocuitorul NEVERIFICAT |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-client-libraries-rest-api | GET a returnat 404; înlocuitorul NEVERIFICAT |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/azure/ai-services/content-safety/concepts/best-practices | GET a returnat 404; înlocuitorul NEVERIFICAT |
| `02-Security/mcp-best-practices.md` | https://learn.microsoft.com/azure/architecture/example-scenario/confidential/end-to-end-encryption | GET a returnat 404; înlocuitorul NEVERIFICAT |
| `02-Security/mcp-best-practices.md` | https://learn.microsoft.com/azure/architecture/guide/responsible-ai/responsible-ai-overview | GET a returnat 404; înlocuitorul NEVERIFICAT |
| `02-Security/mcp-best-practices.md` | https://learn.microsoft.com/security/engineering/devsecops | GET a returnat 404; înlocuitorul NEVERIFICAT |
| `02-Security/mcp-best-practices.md` | https://learn.microsoft.com/security/engineering/infrastructure-security | GET a returnat 404; înlocuitorul NEVERIFICAT |
| `03-GettingStarted/01-first-server/README.md`; `03-GettingStarted/README.md` | https://learn.microsoft.com/samples/azure-samples/mcp-container-ts/mcp-container-ts/ | GET a returnat 404; înlocuitorul NEVERIFICAT |
| `03-GettingStarted/01-first-server/README.md`; `03-GettingStarted/README.md` | https://learn.microsoft.com/samples/azure-samples/openai-mcp-agent-dotnet/openai-mcp-agent-dotnet/ | GET a returnat 404; înlocuitorul NEVERIFICAT |
| `03-GettingStarted/02-client/README.md` | https://github.com/modelcontextprotocol/csharp-sdk/blob/main/src/ModelContextProtocol/Client/ | GET a returnat 404; înlocuitorul NEVERIFICAT |
| `03-GettingStarted/03-llm-client/README.md` | https://platform.openai.com/docs/libraries/rust#rust | GET a returnat 404; înlocuitorul NEVERIFICAT |
| `04-PracticalImplementation/README.md` | https://github.com/orgs/modelcontextprotocol/discussions/246 | GET a returnat 404; înlocuitorul NEVERIFICAT |
| `05-AdvancedTopics/README.md` | https://learn.microsoft.com/en-us/ai-services/ | GET 404; înlocuitor NEVERIFICAT |
| `05-AdvancedTopics/mcp-contextengineering/README.md` | https://learn.microsoft.com/en-us/azure/ai-services/openai/concepts/context-window | GET 404; înlocuitor NEVERIFICAT |
| `05-AdvancedTopics/mcp-contextengineering/README.md` | https://www.microsoft.com/en-us/research/blog/retrieval-augmented-generation-rag-and-frontier-models/ | GET 404; înlocuitor NEVERIFICAT |
| `06-CommunityContributions/README.md`; `11-MCPServerHandsOnLabs/README.md`; `11-MCPServerHandsOnLabs/README.md`; `12-tooling/README.md`; `12-tooling/README.md`; `README.md` | https://github.com/orgs/modelcontextprotocol/discussions | GET 404; înlocuitor NEVERIFICAT |
| `07-LessonsfromEarlyAdoption/README.md`; `07-LessonsfromEarlyAdoption/README.md`; `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/README.md` | https://github.com/microsoft/files-mcp-server | GET 404; înlocuitor NEVERIFICAT |
| `07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md`; `07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md` | https://code.visualstudio.com/docs/copilot/copilot-mcp | GET 404; înlocuitor NEVERIFICAT |
| `07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md` | https://devblogs.microsoft.com/azure-sql/introducing-mssql-mcp-server/ | GET 404; înlocuitor NEVERIFICAT |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md`; `11-MCPServerHandsOnLabs/09-VS-Code/README.md` | https://modelcontextprotocol.io/docs/best-practices | GET 404; înlocuitor NEVERIFICAT |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md` | https://modelcontextprotocol.io/docs/sdk/python | GET 404; înlocuitor NEVERIFICAT |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md` | https://code.visualstudio.com/docs/ai/ai-toolkit | GET 404; înlocuitor NEVERIFICAT |
| `11-MCPServerHandsOnLabs/02-Security/README.md`; `11-MCPServerHandsOnLabs/04-Database/README.md`; `11-MCPServerHandsOnLabs/06-Tools/README.md` | https://www.postgresql.org/docs/current/security.html | GET 404; înlocuitor NEVERIFICAT |
| `11-MCPServerHandsOnLabs/02-Security/README.md`; `11-MCPServerHandsOnLabs/04-Database/README.md` | https://docs.microsoft.com/azure/architecture/patterns/multitenancy | GET 404; înlocuitor NEVERIFICAT |
| `11-MCPServerHandsOnLabs/07-Semantic-Search/README.md` | https://platform.openai.com/docs/guides/embeddings/what-are-embeddings | GET 404; înlocuitor NEVERIFICAT |
| `11-MCPServerHandsOnLabs/07-Semantic-Search/README.md` | https://www.pinecone.io/learn/vector-search-optimization/ | GET 404; înlocuitor NEVERIFICAT |
| `11-MCPServerHandsOnLabs/07-Semantic-Search/README.md` | https://weaviate.io/blog/vector-search-best-practices | GET 404; înlocuitor NEVERIFICAT |
| `11-MCPServerHandsOnLabs/07-Semantic-Search/README.md` | https://blog.vespa.ai/hybrid-search/ | GET 404; înlocuitor NEVERIFICAT |
| `11-MCPServerHandsOnLabs/11-Monitoring/README.md` | https://cloud.google.com/architecture/framework/reliability/monitoring-alerting-logging | GET 404; înlocuitor NEVERIFICAT |
| `11-MCPServerHandsOnLabs/12-Best-Practices/README.md`; `12-tooling/01-copilot-app/README.md` | https://github.com/microsoft/MCP-Server-and-PostgreSQL-Sample-Retail/discussions | GET 404; înlocuitor NEVERIFICAT |
| `README.md` | https://GitHub.com/microsoft/mcp-for-beginners/watchers | GET 404; înlocuitor NEVERIFICAT |
| `README.md` | https://GitHub.com/microsoft/mcp-for-beginners/stargazers | GET 404; înlocuitor NEVERIFICAT |

<!-- /audit:links -->

Linkurile HTML brute, ancorele titlurilor, URL-urile generate dinamic și URL-urile din
exemplele delimitate de blocuri de cod nu au fost verificate exhaustiv. Dovezile cu acces restricționat păstrează
toate mapările URL/către surse. Nu s-a ghicit niciun URL de înlocuire doar pentru a elimina o
verificare.

README-ul rădăcină și ghidul de studiu trimit acum la acest audit și disting mostrele vechi
de disponibilitatea actuală a SDK-urilor. Jurnalul de modificări consemnează aceste corecturi.
Fișierele README ale celor două calculatoare documentează protocolul lor vechi efectiv, testarea și cerințele
pentru stderr. Celelalte fragmente și întregul tabel al curriculumului nu au fost
reconciliate exhaustiv cu fiecare dependență modificată.

PR #1279 ridică cerințele minime pentru Node.js din fișierele README TypeScript ale serverului inițial, clientului și clientului LLM
la Node.js 20, în concordanță cu adaptorul Hono blocat, în loc să promită
compatibilitatea cu Node.js 18. Toate intervalele de versiuni Node blocate în acele proiecte
acceptă 20.0.0; aceasta este o verificare a metadatelor, nu o rulare pe Node.js 20.

## Remedieri prioritizate

| Prioritate | Acțiune | Modul responsabil/rol | Efort |
|---|---|---|---|
| Critică | Revizuiți și îmbinați cele trei PR-uri cu domeniu de aplicare limitat, apoi interogați din nou alertele; nu presupuneți că se vor închide automat | Responsabilii modulelor 02, 03, 10 | M |
| Critică | Rezolvați grupurile de recomandări rămase și validați fiecare cale afectată; blocajele sunt în registrul cu acces restricționat | Responsabilii modulelor 03, 04, 10 și ai mostrei Rust | L |
| Ridicată | Triați în privat posibilele secrete și alertele de scanare a secretelor inaccesibile; rotiți acreditările numai dacă este identificată una reală | Responsabilul de securitate al depozitului, proprietarii acreditărilor | M |
| Ridicată | Finalizați revizuirea de bază a securității sursei, scanările ecosistemelor native, verificările HTTP, cele pentru cloud/și baze de date, precum și instalările curate bazate doar pe README | Toți responsabilii mostrelor | L |
| Ridicată | Migrați mostrele vechi de SDK cu teste de regresie la nivel de protocol; păstrați etichetele explicite pentru versiunile vechi până la verificare | Modulele 03, 04, 09, 10 | L |
| Medie | Înlocuiți testele substitutive care eșuează și adăugați testele smoke lipsă; completați dovezile de execuție pentru fiecare mostră | Modulul 03 și laboratoarele rămase | L |
| Medie | Confruntați trei alerte învechite cu grafurile dependențelor din ramura implicită înainte de orice închidere justificată | Administratorul de securitate al depozitului | S |
| Medie | Confirmați setările de securitate și adăugați acoperire pentru actualizările de versiune, sub revizuirea responsabililor | Administratorii depozitului | M |
| Scăzută | Reparați linkurile locale confirmate și verificați înlocuitorii pentru URL-urile externe candidate care returnează 404 | Modulele 02–12 și navigarea rădăcină | M |
| Scăzută | Regenerați traducerile după îmbinarea modificărilor aprobate ale sursei în engleză | Responsabilii automatizării traducerilor | S |

## Decizii umane

- Desemnați responsabili care să răspundă de grupurile de alerte nerezolvate și de execuția incompletă a mostrelor
  ; rolurile responsabile din acest raport nu desemnează persoane nominale.
- Decideți dacă păstrați lecțiile vechi sau finanțați migrări de SDK validate complet.
- Restabiliți accesul la artefactele corectate indisponibile sau alegeți înlocuitori acceptați
  după o revizuire a compatibilității. Nu ocoliți verificările certificatelor.
- Decideți în privința închiderii alertelor numai după examinarea dovezilor restricționate privind aplicabilitatea
  ; aici nu a fost închisă nicio alertă.
- Dacă vreun posibil secret este autentic, rotiți-l și decideți dacă istoricul trebuie
  rescris. Nu s-a încercat nicio rotire a acreditărilor și nicio operațiune distructivă asupra istoricului.
- Solicitați unui administrator să verifice setările inaccesibile ale scanerului și să decidă dacă
  dezactivarea raportării private este intenționată conform politicii MSRC.
- Furnizați medii de testare aprobate pentru cloud/și baze de date, precum și acreditări prin
  canale securizate, pentru validările live rămase.

## Dovezi și verdict

Sesiunea de audit păstrează exporturi ale alertelor, marcate temporal, de dinainte/și de după, erori API,
metadate oficiale ale versiunilor, inventarul și JSON-ul cu versiunile fixate, jurnale de comenzi npm,
`pip-audit` rezultate, rezultatele exacte ale verificărilor cererilor și fluxurilor stdio, rezultatele linkurilor și un raport Gitleaks
redactat. Documentul însoțitor cu acces restricționat face trimitere la aceste artefacte
fără a înregistra acreditări sau date brute de securitate autentificate.

**Actualizat conform celei mai recente specificații MCP: parțial. Toate mostrele funcționează:
nu s-a stabilit. Securizat: nu s-a stabilit.** Baza este actualizată, iar
defectele specifice din materialele didactice și din calculatoare sunt corectate, însă opt servere observate
folosesc în continuare un protocol vechi, iar o parte semnificativă a acoperirii execuției și/a securității
nu este verificată. Ultima interogare live arată încă **185 de alerte Dependabot deschise:
21 critice, 45 ridicate, 97 medii și 22 scăzute**. Trei PR-uri mută acum 149 de instanțe originale
de alerte în afara intervalelor raportate la nivel local; alte trei alerte live erau deja rezolvate în main-ul auditat, iar 33 rămân afectate sau neremediate
la nivel local. Numărul alertelor de scanare a secretelor este necunoscut, nu zero.
la nivel local. Numărul alertelor de scanare a secretelor este necunoscut, nu zero.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->