# Audit de validare a curriculumului MCP

> **Referință istorică, 2 decembrie 2026:** Acest raport parțial păstrează
> instantaneele auditului inițial și rezultatele eșantionului; nu este un raport privind stadiul actual al migrării
> sau o certificare de securitate. Consultați
> [raportul de remediere](./REMEDIATION_REPORT.md) pentru modificările ulterioare,
> acoperirea actuală a verificărilor și blocajele rămase. Documentul însoțitor este
> livrat separat în [PR #1281](https://github.com/microsoft/mcp-for-beginners/pull/1281);
> linkul relativ necesită integrarea acelui PR.
>
> **Corecție, 3 decembrie 2026:** Inspecția auditului de coordonare asupra
> stării efective a fiecărei înregistrări a constatat că ambele exporturi cu 185 de înregistrări conțineau
> **184 de alerte deschise** (21 critice, 45 ridicate, 96 medii, 22 scăzute) și o alertă medie
> deja remediată pe 23 octombrie, înainte de acest audit. O interogare independentă
> cu paginare a confirmat aceste stări. Bannerul care indica 184 de alerte push era
> corect; 185 de înregistrări returnate nu însemna 185 de alerte deschise. Nicio închidere în producție
> nu este atribuită patch-urilor propuse. Numărătorile inițiale de mai jos sunt păstrate
> ca raportare istorică, nu ca totaluri corectate ale stării actuale; consultați
> [raportul de remediere](./REMEDIATION_REPORT.md) pentru reconcilierea finală.
> Alertele Dependabot respinse
> alertele deschise de scanare a codului și recomandările de securitate ale depozitului au returnat fiecare
> zero; aceste valori nu stabilesc acoperirea scanerului. Scanarea secretelor
> a returnat HTTP 404, iar setările de securitate au returnat HTTP 403/404, așadar acestea
> rămân **NEVERIFICATE**. Patch-urile din PR-urile deschise nu sunt închideri de alerte în producție.

## Rezumat executiv

**Stare: parțială; nu este o certificare de securitate.** Acest audit a pornit de la
`main` la `216c2875c2d0a25e51d9d7e7b8b3ad262d34559b` pe 2 decembrie,
2026. Traducerile generate și imaginile traduse au fost excluse.
Descrierile remedierilor se referă la cererile de tragere pregătite, nu la modificări deja
integrate în `main`.

Specificația actuală este încă **2026-07-28**. Mai multe exemple testate
folosesc acea revizie; opt servere JavaScript/TypeScript testate negociază încă
2025-11-25. Acestea sunt exemple de compatibilitate veche, nu implementări ale protocolului actual.
implementări.

Ambele instantanee GitHub paginate conțin **185 de alerte Dependabot deschise**.
Nicio alertă nu a fost respinsă, niciun PR nu a fost integrat și niciun secret nu a fost
rotit. Scanarea secretelor nu a fost accesibilă; un răspuns gol privind alertele de scanare a codului
nu demonstrează că CodeQL acoperă depozitul.

| Severitate | Active înainte | Active după | Nou în afara intervalului inițial, local | Deja remediat în ramura principală auditată | Încă afectat sau neactualizat local |
|---|---:|---:|---:|---:|---:|
| Critică | 21 | 21 | 4 | 2 | 15 |
| Ridicată | 45 | 45 | 36 | 0 | 9 |
| Medie | 97 | 97 | 89 | 1 | 7 |
| Scăzută | 22 | 22 | 20 | 0 | 2 |
| Total | 185 | 185 | 149 | 3 | 33 |

Acestea sunt **numărători ale instanțelor de alertă**, nu vulnerabilități unice. Comparațiile locale ale
intervalelor nu sunt rezolvări GitHub, o nouă scanare cuprinzătoare a recomandărilor
sau dovezi privind posibilitatea de exploatare. Numărătorile GitHub rămân neschimbate până când
responsabilii integrează modificările aplicabile, iar GitHub recalculează alertele.

Raportul însoțitor cu acces restricționat conține registrul celor 185 de alerte, comparațiile inițiale
și finale ale versiunilor, identificatorii recomandărilor, grupurile de remedieri, blocajele individuale
și inventarul complet. Exporturile brute autentificate ale alertelor și
candidații redactați identificați prin scanarea secretelor nu sunt **comise în acest
depozit public**, în conformitate cu [SECURITY.md](./SECURITY.md).
Documentul însoțitor și dovezile comenzilor sunt păstrate împreună cu sesiunea de audit.

## Referință de bază

Sursele oficiale au fost verificate la **2026-12-02 UTC**. Versiunea unui pachet nu este o
versiune de protocol, iar un anunț de lansare nu dovedește că un exemplu se construiește.

| Componentă | Cea mai recentă versiune stabilă observată | Sursă și calificări |
|---|---|---|
| Specificația MCP | 2026-07-28 | [Specificație](https://modelcontextprotocol.io/specification), [jurnalul](https://github.com/modelcontextprotocol/modelcontextprotocol/releases/tag/2026-07-28), [modificărilor](https://modelcontextprotocol.io/specification/2026-07-28/changelog). Istoricul complet, paginat, al lansărilor nu conținea nicio versiune sau RC mai nouă; 2026-07-28-RC precedă versiunea finală. |
| Python `mcp` | 2.3.0 | [Versiune oficială](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0); Python 3.10 sau o versiune ulterioară. |
| SDK TypeScript modular | 2.4.0 | [Versiune oficială](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/v2.4.0); client, server, core și server-legacy sunt pachete separate. Versiunea lansată a adaptorului Node este 2.1.2. |
| SDK TypeScript monolitic `@modelcontextprotocol/sdk` | 1.32.2 | [Versiune oficială](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/1.32.2). Nu instalați un SDK monolitic 2.4.0 inexistent. |
| C# `ModelContextProtocol` | 2.4.0 | [Versiune oficială](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.0). Executarea în runtime rămâne neverificată aici. |
| SDK Java | 2.2.0 | [Versiune oficială](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0). |
| Spring AI | 2.1.0 | [Versiune oficială](https://github.com/spring-projects/spring-ai/releases/tag/v2.1.0). Spring AI și SDK-ul Java subiacent au numere de versiune diferite. |
| Rust `rmcp` | 3.12.1 | [Versiune oficială](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.12.1). |
| Go | Nu este prezent | Nu s-au găsit fișiere manifeste Go urmărite în modulele în limba engleză auditate. |
| MCP Inspector | Versiunea 2.17.0 | [Versiune oficială](https://github.com/modelcontextprotocol/inspector/releases/tag/2.17.0). Oglinda npm configurată a raportat 2.16.0; paritatea publicării și executarea Inspector 2.17.0 sunt **NEVERIFICATE**. |
| Autorizare | 2026-07-28 | [Cerințe oficiale de autorizare](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization). |
| Cele mai bune practici de securitate | 2026-07-28 | [Îndrumări oficiale de securitate](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices). |

## Registrul alertelor

Registrul cu acces restricționat conține câte un rând pentru fiecare alertă activă, inclusiv sursa,
numărul, GHSA/CVE, severitatea și scorul CVSS furnizat, pachetul, ecosistemul, manifestul,
modulul, intervalul afectat, versiunea cu patch, relația și domeniul dependenței,
PR-ul Dependabot, vechimea în zile UTC, versiunile de referință, versiunile finale și rezoluția.
Câmpurile lipsă sunt etichetate **NEVERIFICATE**, nu sunt deduse.

Exportul include toate paginile alertelor Dependabot deschise și respinse, alertelor deschise
de scanare a codului și recomandărilor de securitate ale depozitului. Ambele instantanee au returnat:

| Sursă | Rezultat observat |
|---|---|
| Alerte Dependabot deschise | 185: 179 npm, 2 pip, 4 Rust |
| Alerte Dependabot respinse | 0 |
| Alerte deschise de scanare a codului | 0; activarea scanerului și acoperirea limbajelor neverificate |
| Alerte deschise de scanare a secretelor | **NEVERIFICAT: HTTP 404**, dezactivat sau inaccesibil |
| Recomandări de securitate ale depozitului | 0 |
| PR-uri Dependabot deschise | 0; nu există PR-uri Dependabot de revizuit sau integrat |

Trei alerte active sunt învechite în raport cu fișierele `main` lock auditate. Anexa
cu acces restricționat consemnează dovezile exacte și recomandă recalcularea înainte de a lua în considerare
o `inaccurate` respingere. Acestea nu sunt atribuite acestor remedieri.
Celelalte grupuri nerezolvate au un rol de responsabil desemnat, un blocaj explicit și
o măsură de atenuare interimară; depozitul nu a desemnat niciun responsabil individual.

### Cereri de tragere pregătite

| Domeniu | Cerere de tragere | Număr de instanțe de alerte inițiale remediate | Limite |
|---|---|---:|---|
| Modulul 02 npm | [#1278](https://github.com/microsoft/mcp-for-beginners/pull/1278) | 13 | Toate cele 12 teste de autentificare trec; aceasta nu înseamnă că auditul npm este curat. |
| Modulul 03 npm și calculatoare | [#1279](https://github.com/microsoft/mcp-for-beginners/pull/1279) | 129 | Două comenzi de test cu substituenți eșuează; instalarea curată pe basic-host este blocată; migrarea SDK-ului vechi este incompletă. |
| Fișierele lock ale laboratorului din modulul 10 | [#1277](https://github.com/microsoft/mcp-for-beginners/pull/1277) | 7 | Au fost eliminate și două intrări orfane din fișierele lock, deja actualizate; acțiunile Git/desktop externe nu au fost executate. |

S-a folosit rezolvarea nativă a managerului de pachete. Valorile SHA512 de integritate existente
au fost păstrate pentru artefactele npm nemodificate. Fișierele lock Python păstrează URL-urile și hash-urile
originale ale artefactelor publice; grafurile dependențelor corespund `uv`
regenerării native. Nu au fost introduse intenționat URL-uri de registry specifice oglinzii.
Modulul 04 nu are modificări nete ale dependențelor: actualizarea încercată nu a rezolvat
alertele rămase.

## Inventar

Inventarul static conține **77 de rădăcini candidate de eșantioane/de laborator** și **46
fișiere manifeste de dependențe** în modulele 00–12. Unele rădăcini sunt lecții umbrelă
sau laboratoare cu cod încorporat; aceasta nu înseamnă că există 77 de
aplicații independente executabile sau o enumerare exhaustivă a fiecărui fragment de cod delimitat.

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

Inventarul cu acces restricționat furnizează câmpurile solicitate pentru fiecare rădăcină: modulul, calea,
limbajul, runtime-ul declarat, declararea SDK-ului MCP și versiunea rezolvată când
este disponibilă, versiunile de protocol menționate și observate, semnalele de transport, starea revizuirii
autentificării, detectarea testelor, starea revizuirii pașilor de rulare din README/și numărul alertelor
pe severitate. Potrivirile de cuvinte-cheie nu dovedesc că autorizarea
sau comportamentul de transport sunt corecte.

### Fixări de versiune și decizii de compatibilitate

- Pachetele TypeScript modulare actuale din eșantionul de autentificare se rezolvă la SDK 2.4.0;
  intervalele din manifestul său sunt compatibile cu acea versiune stabilă.
- Exemplele testate cu SDK monolitic 1.x rămân vechi. Păstrați etichetele până când
  importurile, API-urile, manifeste, clienții și verificările de protocol sunt migrate împreună; o compilare TypeScript
  reușită nu este suficientă.
- Limita din studiul de caz Python `<2` protejează compatibilitatea cu Chainlit/Semantic Kernel
  O rezolvare nouă cu constrângeri a trecut `pip-audit`. Eliminarea
  limitei fără a testa integrarea este **NEVERIFICATĂ**.
- Declarațiile Rust `rmcp` 2.1.0 sunt în urma versiunii stabile 3.12.1. Exemplele Java care folosesc Spring
  AI 2.0.2 sunt în urma versiunii 2.1.0. Compatibilitatea și remedierea în aceste condiții
  necesită lanțurile de instrumente care lipsesc; nu s-a aplicat nicio actualizare majoră netestată.
- Declarațiile C# la versiunea 2.4.0 corespund versiunii de referință observate a SDK-ului, dar restaurarea pachetelor,
  compilările, testele și executarea protocolului rămân **NEVERIFICATE**.
- Dependențele Inspector includ componente SDK mai vechi și versiuni preliminare. Diferența dintre
  oglinzi împiedică afirmarea faptului că a fost instalată cea mai recentă versiune Inspector.

Anexa cu acces restricționat include indexul fixărilor pe linie-sursă și deciziile aferente.
Menționările în text nu sunt considerate automat limite de dependențe aplicate.

## Conformitatea cu specificația

Stările de mai jos se aplică **dovezilor citate**, nu fiecărei apariții din
depozit. Documentația corectă nu este același lucru cu respectarea protocolului la runtime.

<!-- audit:conformance -->

| Cerință | Evaluare | Dovezi privind fișierul/și linia | Calificare |
|---|---|---|---|
| Nucleu fără stare și metadate ale cererii | Corect în ghid; codul vechi rămâne | `01-CoreConcepts/mcp-2026-07-28.md:73` | Au trecut șapte verificări moderne de descoperire Python; opt ținte JS/TS testate folosesc încă handshake-ul vechi. |
| Erori de descoperire și de versiune | Corect în ghid și în subsetul modern testat | `01-CoreConcepts/mcp-2026-07-28.md:73` | Șapte ținte au respins o versiune nesuportată cu -32022. |
| Antete de rutare și GET eliminat/reluarea sesiunii | Corect în ghid; alte exemple HTTP NEVERIFICATE | `01-CoreConcepts/mcp-2026-07-28.md:59`; `01-CoreConcepts/mcp-2026-07-28.md:147` | Testele HTTP de autentificare trec; nu există o aserțiune privind conformitatea HTTP la nivelul întregului depozit. |
| Cereri și răspunsuri de intrare MRTR | Exemplu greșit corectat | `01-CoreConcepts/mcp-2026-07-28.md:106` | Exemplul folosește acum metoda/params și o schemă de obiect; InputRequiredResult a fost validat în raport cu tipurile MCP 2.3.0. |
| resultType obligatoriu | Explicația lipsă a fost adăugată; subsetul testat este corect | `01-CoreConcepts/mcp-2026-07-28.md:135` | Toate răspunsurile moderne observate cu succes în testele smoke conțin complete. |
| Ping-ul și logging-ul eliminate/setLevel | Explicația lipsă a fost adăugată | `01-CoreConcepts/mcp-2026-07-28.md:151` | Nivelul de jurnalizare per cerere este documentat; absența acestor metode nu a fost testată exhaustiv. |
| Taskuri și extensii | Corect în ghid; etichetele din ghidul de studiu au fost corectate | `01-CoreConcepts/mcp-2026-07-28.md:170` | Integrările experimentale Tasks nu au fost executate complet. |
| Câmpuri cache și liste deterministe | Explicația incompletă a fost corectată; observații conforme în subsetul testat | `01-CoreConcepts/mcp-2026-07-28.md:144` | Au fost inspectate răspunsurile moderne cacheable din testele smoke; listele repetate de instrumente și-au păstrat ordinea în cadrul fiecărui proces. |
| Eroare -32602 pentru resursă lipsă | Corect în ghid; acoperirea erorilor la runtime NEVERIFICATĂ | `01-CoreConcepts/mcp-2026-07-28.md:225` | Nu se afirmă că ramura pentru resurse lipsă a fiecărui server a fost testată. |
| 3.14 Eșantionare | Notificare corectă de depreciere și înlocuitor | `03-GettingStarted/14-sampling/README.md:4` | Apelurile către înlocuitorul bazat pe furnizor sunt NEVERIFICATE fără credențiale. |
| 5.4 Rădăcini | Notificare corectă de depreciere și înlocuitor | `05-AdvancedTopics/mcp-root-contexts/README.md:4` | Rădăcinile nu sunt în mod explicit un mecanism de control al accesului. |
| 5.6 Eșantionare | Notificare corectă de depreciere și înlocuitor | `05-AdvancedTopics/mcp-sampling/README.md:4` | Ajustare/exemplele de furnizori nu au fost executate exhaustiv. |
| Identificatori expliciți între apeluri | Corect în ghid; a fost adăugată o clarificare privind autorizarea | `01-CoreConcepts/mcp-2026-07-28.md:93` | Asocierea cu apelantul, autorizarea per operație, expirarea și revocarea sunt documentate. |
| gazdă/client/server/terminologia modelului | Corecte în definițiile centrale eșantionate; revizuirea globală este NEVERIFICATĂ | `01-CoreConcepts/README.md:91`; `01-CoreConcepts/README.md:109` | O gazdă creează componente client; intenția modelului nu constituie în sine o implementare de transport MCP. |

<!-- /audit:conformance -->

Șapte ținte Python au acceptat descoperirea din 2026-07-28 și au respins o versiune neacceptată
cu `-32022`; opt ținte JavaScript/TypeScript au negociat versiunea moștenită
echivalentă. Cererile repetate `tools/list` au avut o ordine stabilă în cadrul
fiecărui proces testat. Acest lucru nu dovedește ordonarea între instanțe sau toate
scenariile suitei de conformitate.

## Rezultatele eșantionului

**REUȘIT** de mai jos înseamnă că verificarea numită a trecut, nu că fiecare scenariu solicitat
cap-coadă a trecut. **CORECTAT** identifică un defect reprodus și corectat
. **EȘUAT** înseamnă că o verificare executată a eșuat. **BLOCAT** înseamnă că acoperirea necesară
este incompletă. Urmează matricea completă pentru fiecare rădăcină.

<!-- audit:sample-results -->

| Rădăcină | Verificări executate | Stare | Calificare |
|---|---|---|---|
| `02-Security/samples/cimd-dcr-auth` | pachetul npm REUȘIT | BLOCAT | Verificările de compilare și/instalare au trecut; acoperirea completă a integrării/eșantionului rămâne incompletă |
| `03-GettingStarted/01-first-server/solution/dotnet` | Execuție NEVERIFICATĂ; doar inventar static | BLOCAT | Configurarea curată necesară, doar pe baza README, execuția/apelurile instrumentelor sau integrările nu au fost testate complet |
| `03-GettingStarted/01-first-server/solution/java` | Execuție NEVERIFICATĂ; doar inventar static | BLOCAT | Configurarea curată necesară, doar pe baza README, execuția/apelurile instrumentelor sau integrările nu au fost testate complet |
| `03-GettingStarted/01-first-server/solution/python` | stdio REUȘIT (2026-07-28) | BLOCAT | Testul rapid stdio a trecut; nu este o validare completă a README/cloud/HTTP |
| `03-GettingStarted/01-first-server/solution/rust` | Execuție NEVERIFICATĂ; doar inventar static | BLOCAT | Configurarea curată necesară, doar pe baza README, execuția/apelurile instrumentelor sau integrările nu au fost testate complet |
| `03-GettingStarted/01-first-server/solution/typescript` | pachetul npm REUȘIT; stdio REUȘIT (2025-11-25) | BLOCAT | Testul rapid stdio a trecut; nu este o validare completă a README/cloud/HTTP |
| `03-GettingStarted/02-client` | Execuție NEVERIFICATĂ; doar inventar static | BLOCAT | Configurarea curată necesară, doar pe baza README, execuția/apelurile instrumentelor sau integrările nu au fost testate complet |
| `03-GettingStarted/02-client/solution/dotnet` | Execuție NEVERIFICATĂ; doar inventar static | BLOCAT | Configurarea curată necesară, doar pe baza README, execuția/apelurile instrumentelor sau integrările nu au fost testate complet |
| `03-GettingStarted/02-client/solution/java` | Execuție NEVERIFICATĂ; doar inventar static | BLOCAT | Configurarea curată necesară, doar pe baza README, execuția/apelurile instrumentelor sau integrările nu au fost testate complet |
| `03-GettingStarted/02-client/solution/python` | Execuție NEVERIFICATĂ; doar inventar static | BLOCAT | Configurarea curată necesară, doar pe baza README, execuția/apelurile instrumentelor sau integrările nu au fost testate complet |
| `03-GettingStarted/02-client/solution/rust` | Execuție NEVERIFICATĂ; doar inventar static | BLOCAT | Configurarea curată necesară, doar pe baza README, execuția/apelurile instrumentelor sau integrările nu au fost testate complet |
| `03-GettingStarted/02-client/solution/server` | Execuție NEVERIFICATĂ; doar inventar static | BLOCAT | Configurarea curată necesară, doar pe baza README, execuția/apelurile instrumentelor sau integrările nu au fost testate complet |
| `03-GettingStarted/02-client/solution/typescript` | pachetul npm REUȘIT; stdio REUȘIT (2025-11-25) | BLOCAT | Testul rapid stdio a trecut; nu este o validare completă a README/cloud/HTTP |
| `03-GettingStarted/03-llm-client/solution/dotnet` | Execuție NEVERIFICATĂ; doar inventar static | BLOCAT | Configurarea curată necesară, doar pe baza README, execuția/apelurile instrumentelor sau integrările nu au fost testate complet |
| `03-GettingStarted/03-llm-client/solution/java` | Execuție NEVERIFICATĂ; doar inventar static | BLOCAT | Configurarea curată necesară, doar pe baza README, execuția/apelurile instrumentelor sau integrările nu au fost testate complet |
| `03-GettingStarted/03-llm-client/solution/python` | Execuție NEVERIFICATĂ; doar inventar static | BLOCAT | Configurarea curată necesară, doar pe baza README, execuția/apelurile instrumentelor sau integrările nu au fost testate complet |
| `03-GettingStarted/03-llm-client/solution/rust` | Execuție NEVERIFICATĂ; doar inventar static | BLOCAT | Configurarea curată necesară, doar pe baza README, execuția/apelurile instrumentelor sau integrările nu au fost testate complet |
| `03-GettingStarted/03-llm-client/solution/typescript` | pachetul npm REUȘIT; stdio REUȘIT (2025-11-25) | BLOCAT | Testul rapid stdio a trecut; nu este o validare completă a README/cloud/HTTP |
| `03-GettingStarted/05-stdio-server/solution/dotnet` | Execuție NEVERIFICATĂ; doar inventar static | BLOCAT | Configurarea curată necesară, doar pe baza README, execuția/apelurile instrumentelor sau integrările nu au fost testate complet |
| `03-GettingStarted/05-stdio-server/solution/python` | stdio REUȘIT (2026-07-28) | BLOCAT | Testul rapid stdio a trecut; nu este o validare completă a README/cloud/HTTP |
| `03-GettingStarted/05-stdio-server/solution/typescript` | pachetul npm REUȘIT; stdio REUȘIT (2025-11-25) | BLOCAT | Testul rapid stdio a trecut; nu este o validare completă a README/cloud/HTTP |
| `03-GettingStarted/06-http-streaming/solution/dotnet` | Execuție NEVERIFICATĂ; doar inventar static | BLOCAT | Configurarea curată necesară, doar pe baza README, execuția/apelurile instrumentelor sau integrările nu au fost testate complet |
| `03-GettingStarted/06-http-streaming/solution/java/calculator-client` | Execuție NEVERIFICATĂ; doar inventar static | BLOCAT | Configurarea curată necesară, doar pe baza README, execuția/apelurile instrumentelor sau integrările nu au fost testate complet |
| `03-GettingStarted/06-http-streaming/solution/java/calculator-server` | Execuție NEVERIFICATĂ; doar inventar static | BLOCAT | Configurarea curată necesară, doar pe baza README, execuția/apelurile instrumentelor sau integrările nu au fost testate complet |
| `03-GettingStarted/06-http-streaming/solution/python` | Execuție NEVERIFICATĂ; doar inventar static | BLOCAT | Configurarea curată necesară, doar pe baza README, execuția/apelurile instrumentelor sau integrările nu au fost testate complet |
| `03-GettingStarted/06-http-streaming/solution/rust/calculator-httpclient` | Execuție NEVERIFICATĂ; doar inventar static | BLOCAT | Configurarea curată necesară, doar pe baza README, execuția/apelurile instrumentelor sau integrările nu au fost testate complet |
| `03-GettingStarted/06-http-streaming/solution/rust/calculator-httpserver` | Execuție NEVERIFICATĂ; doar inventar static | BLOCAT | Configurarea curată necesară, doar pe baza README, execuția/apelurile instrumentelor sau integrările nu au fost testate complet |
| `03-GettingStarted/10-advanced/code/python` | stdio REUȘIT (2026-07-28) | BLOCAT | Testul rapid stdio a trecut; nu este o validare completă a README/cloud/HTTP |
| `03-GettingStarted/10-advanced/code/typescript` | pachetul npm EȘUAT | EȘUAT | Compilarea a trecut; testul declarat este un substituent care eșuează |
| `03-GettingStarted/11-simple-auth/code/basic/python` | Execuție NEVERIFICATĂ; doar inventar static | BLOCAT | Configurarea curată necesară, doar pe baza README, execuția/apelurile instrumentelor sau integrările nu au fost testate complet |
| `03-GettingStarted/11-simple-auth/code/basic/typescript` | pachetul npm REUȘIT | BLOCAT | Verificările de compilare și/instalare au trecut; acoperirea completă a integrării/eșantionului rămâne incompletă |
| `03-GettingStarted/11-simple-auth/code/jwt-lab/python` | Execuție NEVERIFICATĂ; doar inventar static | BLOCAT | Configurarea curată necesară, doar pe baza README, execuția/apelurile instrumentelor sau integrările nu au fost testate complet |
| `03-GettingStarted/11-simple-auth/code/jwt-lab/typescript` | pachetul npm REUȘIT | BLOCAT | Verificările de compilare și/instalare au trecut; acoperirea completă a integrării/eșantionului rămâne incompletă |
| `03-GettingStarted/11-simple-auth/solution/python` | Execuție NEVERIFICATĂ; doar inventar static | BLOCAT | Configurarea curată necesară, doar pe baza README, execuția/apelurile instrumentelor sau integrările nu au fost testate complet |
| `03-GettingStarted/11-simple-auth/solution/typescript` | pachetul npm REUȘIT | BLOCAT | Verificările de compilare și/instalare au trecut; acoperirea completă a integrării/eșantionului rămâne incompletă |
| `03-GettingStarted/14-sampling/code/python` | Execuție NEVERIFICATĂ; doar inventar static | BLOCAT | Configurarea curată necesară, doar pe baza README, execuția/apelurile instrumentelor sau integrările nu au fost testate complet |
| `03-GettingStarted/14-sampling/solution/python` | Execuție NEVERIFICATĂ; doar inventar static | BLOCAT | Configurarea curată necesară, doar pe baza README, execuția/apelurile instrumentelor sau integrările nu au fost testate complet |
| `03-GettingStarted/15-mcp-apps/assignment/typescript` | Execuție NEVERIFICATĂ; doar inventar static | BLOCAT | Configurarea curată necesară, doar pe baza README, execuția/apelurile instrumentelor sau integrările nu au fost testate complet |
| `03-GettingStarted/15-mcp-apps/code/typescript/my-app` | pachetul npm EȘUAT | EȘUAT | Compilarea a trecut; testul declarat este un substituent care eșuează |
| `03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host` | pachetul npm EȘUAT | BLOCAT | Instalarea curată este blocată de indisponibilitatea unui artefact necesar din oglindă |
| `03-GettingStarted/samples/csharp/src` | Execuție NEVERIFICATĂ; doar inventar static | BLOCAT | Configurarea curată necesară, doar pe baza README, execuția/apelurile instrumentelor sau integrările nu au fost testate complet |
| `03-GettingStarted/samples/java/calculator` | Execuție NEVERIFICATĂ; doar inventar static | BLOCAT | Configurarea curată necesară, doar pe baza README, execuția/apelurile instrumentelor sau integrările nu au fost testate complet |
| `03-GettingStarted/samples/javascript` | pachetul npm REUȘIT; stdio REUȘIT (2025-11-25) | CORECTAT | Eșecul de protocol stdout reprodus a fost corectat; testul de regresie pentru aritmetică și împărțirea la zero a trecut |
| `03-GettingStarted/samples/python` | stdio REUȘIT (2026-07-28); 2 teste pytest și verificările directe ale funcției de protocol/REUȘIT | REUȘIT | Verificările stdio ale Calculatorului au trecut; aceasta nu este o certificare generală de conformitate |
| `03-GettingStarted/samples/rust` | Execuție NEVERIFICATĂ; doar inventar static | BLOCAT | Configurarea curată necesară, doar pe baza README, execuția/apelurile instrumentelor sau integrările nu au fost testate complet |
| `03-GettingStarted/samples/typescript` | pachetul npm REUȘIT; stdio REUȘIT (2025-11-25) | CORECTAT | Eșecul de protocol stdout reprodus a fost corectat; testul de regresie pentru aritmetică și împărțirea la zero a trecut |
| `04-PracticalImplementation/samples/csharp/src/AppHost` | Execuție NEVERIFICATĂ; doar inventar static | BLOCAT | Configurarea curată necesară, doar pe baza README, execuția/apelurile instrumentelor sau integrările nu au fost testate complet |
| `04-PracticalImplementation/samples/csharp/src/Calculator` | Execuție NEVERIFICATĂ; doar inventar static | BLOCAT | Configurarea curată necesară, doar pe baza README, execuția/apelurile instrumentelor sau integrările nu au fost testate complet |
| `04-PracticalImplementation/samples/csharp/src/ServiceDefaults` | Execuție NEVERIFICATĂ; doar inventar static | BLOCAT | Configurarea curată necesară, doar pe baza README, execuția/apelurile instrumentelor sau integrările nu au fost testate complet |
| `04-PracticalImplementation/samples/java/containerapp` | Execuție NEVERIFICATĂ; doar inventar static | BLOCAT | Configurarea curată necesară, doar pe baza README, execuția/apelurile instrumentelor sau integrările nu au fost testate complet |
| `04-PracticalImplementation/samples/javascript` | pachetul npm REUȘIT; stdio REUȘIT (2025-11-25) | BLOCAT | Testul rapid stdio a trecut; nu este o validare completă a README/cloud/HTTP |
| `04-PracticalImplementation/samples/python` | stdio REUȘIT (2026-07-28) | BLOCAT | Testul rapid stdio a trecut; nu este o validare completă a README/cloud/HTTP |
| `04-PracticalImplementation/samples/typescript` | pachetul npm REUȘIT; stdio REUȘIT (2025-11-25) | BLOCAT | Testul rapid stdio a trecut; nu este o validare completă a README/cloud/HTTP |
| `05-AdvancedTopics` | Execuție NEVERIFICATĂ; doar inventar static | BLOCAT | Configurarea curată necesară, doar pe baza README, execuția/apelurile instrumentelor sau integrările nu au fost testate complet |
| `05-AdvancedTopics/mcp-foundry-agent-integration` | Execuție NEVERIFICATĂ; doar inventar static | BLOCAT | Configurarea curată necesară, doar pe baza README, execuția/apelurile instrumentelor sau integrările nu au fost testate complet |
| `05-AdvancedTopics/mcp-oauth2-demo` | Execuție NEVERIFICATĂ; doar inventar static | BLOCAT | Configurarea curată necesară, doar pe baza README, execuția/apelurile instrumentelor sau integrările nu au fost testate complet |
| `05-AdvancedTopics/web-search-mcp` | Execuție NEVERIFICATĂ; doar inventar static | BLOCAT | Configurarea curată necesară, doar pe baza README, execuția/apelurile instrumentelor sau integrările nu au fost testate complet |
| `08-BestPractices/reliability-sidecars/python` | 6 cazuri unittest REUȘITE | REUȘIT | A fost testat exercițiul documentat de fiabilitate locală; nu se afirmă nicio integrare cu servicii găzduite |
| `09-CaseStudy/docs-mcp/solution/python` | Execuție NEVERIFICATĂ; doar inventar static | BLOCAT | Configurarea curată necesară, doar pe baza README, execuția/apelurile instrumentelor sau integrările nu au fost testate complet |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/code` | Execuție NEVERIFICATĂ; doar inventar static | BLOCAT | Configurarea curată necesară, doar pe baza README, execuția/apelurile instrumentelor sau integrările nu au fost testate complet |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp` | stdio REUȘIT (2026-07-28) | BLOCAT | Testul rapid stdio a trecut; nu este o validare completă a README/cloud/HTTP |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/inspector` | pachetul npm REUȘIT | BLOCAT | Verificările de compilare și/instalare au trecut; acoperirea completă a integrării/eșantionului rămâne incompletă |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server` | stdio BLOCAT (2026-07-28) | BLOCAT | Descoperirea și/vremea simulată au trecut; instrumentele externe Git și VS Code nu au fost invocate în mod intenționat |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/inspector` | pachetul npm REUȘIT | BLOCAT | Verificările de compilare și/instalare au trecut; acoperirea completă a integrării/eșantionului rămâne incompletă |
| `11-MCPServerHandsOnLabs/00-Introduction` | Execuție NEVERIFICATĂ; doar inventar static | BLOCAT | Configurarea curată necesară, doar pe baza README, execuția/apelurile instrumentelor sau integrările nu au fost testate complet |
| `11-MCPServerHandsOnLabs/01-Architecture` | Execuție NEVERIFICATĂ; doar inventar static | BLOCAT | Configurarea curată necesară, doar pe baza README, execuția/apelurile instrumentelor sau integrările nu au fost testate complet |
| `11-MCPServerHandsOnLabs/02-Security` | Execuție NEVERIFICATĂ; doar inventar static | BLOCAT | Configurarea curată necesară, doar pe baza README, execuția/apelurile instrumentelor sau integrările nu au fost testate complet |
| `11-MCPServerHandsOnLabs/03-Setup` | Execuție NEVERIFICATĂ; doar inventar static | BLOCAT | Configurarea curată necesară, doar pe baza README, execuția/apelurile instrumentelor sau integrările nu au fost testate complet |
| `11-MCPServerHandsOnLabs/04-Database` | Execuție NEVERIFICATĂ; doar inventar static | BLOCAT | Configurarea curată necesară, doar pe baza README, execuția/apelurile instrumentelor sau integrările nu au fost testate complet |
| `11-MCPServerHandsOnLabs/05-MCP-Server` | Execuție NEVERIFICATĂ; doar inventar static | BLOCAT | Configurarea curată necesară, doar pe baza README, execuția/apelurile instrumentelor sau integrările nu au fost testate complet |
| `11-MCPServerHandsOnLabs/06-Tools` | RUNTIME NEVERIFICAT; doar inventar static | BLOCAT | Configurarea obligatorie, curată, doar din README, apelurile/de instrumente runtime sau integrările nu au fost exercitate complet |
| `11-MCPServerHandsOnLabs/07-Semantic-Search` | RUNTIME NEVERIFICAT; doar inventar static | BLOCAT | Configurarea obligatorie, curată, doar din README, apelurile/de instrumente runtime sau integrările nu au fost exercitate complet |
| `11-MCPServerHandsOnLabs/08-Testing` | RUNTIME NEVERIFICAT; doar inventar static | BLOCAT | Configurarea obligatorie, curată, doar din README, apelurile/de instrumente runtime sau integrările nu au fost exercitate complet |
| `11-MCPServerHandsOnLabs/09-VS-Code` | RUNTIME NEVERIFICAT; doar inventar static | BLOCAT | Configurarea obligatorie, curată, doar din README, apelurile/de instrumente runtime sau integrările nu au fost exercitate complet |
| `11-MCPServerHandsOnLabs/10-Deployment` | RUNTIME NEVERIFICAT; doar inventar static | BLOCAT | Configurarea obligatorie, curată, doar din README, apelurile/de instrumente runtime sau integrările nu au fost exercitate complet |
| `11-MCPServerHandsOnLabs/11-Monitoring` | RUNTIME NEVERIFICAT; doar inventar static | BLOCAT | Configurarea obligatorie, curată, doar din README, apelurile/de instrumente runtime sau integrările nu au fost exercitate complet |
| `11-MCPServerHandsOnLabs/12-Best-Practices` | RUNTIME NEVERIFICAT; doar inventar static | BLOCAT | Configurarea obligatorie, curată, doar din README, apelurile/de instrumente runtime sau integrările nu au fost exercitate complet |

<!-- /audit:sample-results -->

### Comenzi și rezultate observate

| Verificare | Comenzi | Dovezi observate |
|---|---|---|
| Verificări ale proiectelor npm | În fiecare dintre cele 17 proiecte: `npm ci --ignore-scripts --no-audit --no-fund`, compilarea declarată, testele declarate, dacă există | Au trecut 14 seturi de comenzi, 3 au eșuat. Majoritatea proiectelor nu au teste. Scripturile de ciclu de viață au fost dezactivate intenționat, deci nu este vorba despre executarea literală a tuturor procedurilor de configurare din README. |
| Test de regresie pentru calculator | JavaScript `npm test`; TypeScript `npm test` compilează, apoi rulează testul comun | Ambele au trecut. Înainte de remediere, textul de la pornire din stdout provoca eșecul analizei JSON. Sunt verificate toate cele patru instrumente aritmetice și împărțirea la zero. |
| Autentificare TypeScript | `npm run build` și `npm test` | Compilarea și cele 12 teste au trecut. Autentificarea prin furnizor extern nu a fost exercitată. |
| Calculator Python | `python -m pytest -q`; existente `test_calculator.py` | Două teste pytest și verificări directe ale funcțiilor de protocol/au trecut. |
| Sidecar de fiabilitate | `python -m unittest discover` în directorul său de exemple | Șase teste au trecut, inclusiv cazuri de eșec,/repornire/și concurență. |
| Test rapid al protocolului Stdio | Locale sesiunii `smoke-stdio.py` pornește fiecare server și trimite JSON-RPC | 14 PASS, 1 BLOCAT. Au fost exercitate descoperirea sau inițializarea moștenită, listarea repetată a instrumentelor, apelurile sigure ale instrumentelor examinate, resursele expuse,/șabloanele și solicitările. Câmpurile moderne obligatorii `resultType` și câmpurile cache au fost inspectate. |
| Sintaxa Python | Analizează toate fișierele Python în engleză urmărite cu `ast.parse` | Au fost analizate 39 de fișiere. Acest lucru nu demonstrează corectitudinea la runtime. |
| Restaurarea lock-urilor de laborator | `python -m uv sync --project <lab> --frozen --offline --no-dev --python <audit-python>` | Ambele lock-uri canonice finale au fost restaurate; câte 38 de pachete. Verificările rapide au folosit exact aceste medii de laborator. |

Proiectele avansate TypeScript și MCP Apps my-app se compilează, dar scripturile de
test declarate sunt substituenți care eșuează. Basic-host nu poate finaliza o instalare
curată, deoarece oglinda configurată returnează 404 pentru un artefact obligatoriu.
Nu eliminați tacit aceste eșecuri și nu declarați exemplele complet testate.

Node 24.23.0 și Python 3.13.14 au fost folosite în instrumente de audit izolate. Gazda
avea un runtime .NET, dar nu avea SDK-ul .NET, nici lanțul de instrumente/Java Maven sau/Rust Cargo.
Aceste compilări, teste, scanere native și verificări de protocol live sunt **NEVERIFICATE**.
Nu s-au făcut modificări globale ale runtime-ului pe mașina partajată.

Codul bazat pe cloud, retragerea modelelor,/disponibilitatea implementării, Azure,
configurarea, fluxurile OAuth live ale furnizorilor, izolarea RLS a bazei de date, interacțiunea cu VS Code
și comportamentul HTTP în afara testelor de autentificare rămân **NEVERIFICATE**.
Nu au fost furnizate acreditări. Nu presupuneți că aliasurile de implementare sunt
ID-uri canonice de modele. Nu toate fragmentele din README au fost compilate sau comparate cu
implementarea lor și nu au fost adăugate teste rapide lipsă în toate laboratoarele.

## Constatări de securitate

### Examinarea conținutului

Ghidul de securitate din [sursa](./02-Security/mcp-security-best-practices.md)
acoperă deja validarea audienței tokenului, lipsa retransmiterii, handle-uri legate de apelant,
privilegiul minim, limitele de intrare, modificările definițiilor instrumentelor și consimțământul pentru proxy.
Exemplul de [autentificare](./02-Security/samples/cimd-dcr-auth/README.md) face distincția între
validarea serverului de resurse și responsabilitățile/serverului de autorizare al clientului,
preferă CIMD, documentează PKCE și controalele SSRF și include teste exercitate pentru JWT și
scopes. Aceste observații nu reprezintă o examinare completă a fiecărui fragment de securitate.

<!-- audit:security-coverage -->

| Subiect | Evaluare | Fișier/dovezi privind liniile |
|---|---|---|
| OAuth 2.1 / PKCE | Prezent în configurarea autentificării; fluxul live cu furnizorul NEVERIFICAT | `02-Security/samples/cimd-dcr-auth/README.md:88` |
| Metadatele resurselor protejate și indicatorii de resurse | Prezent în îndrumările de autentificare; interoperabilitatea între furnizori NEVERIFICATĂ | `02-Security/samples/cimd-dcr-auth/README.md:25`; `02-Security/samples/cimd-dcr-auth/README.md:160` |
| Validarea audienței / fără retransmitere | Prezentă; teste JWT/pentru scope trecute în exemplul de autentificare | `02-Security/mcp-security-best-practices.md:42` |
| Validarea emitentului RFC 9207 | Regula condițională pentru emitentul lipsă a fost corectată; fluxul browserului clientului NEVERIFICAT | `01-CoreConcepts/mcp-2026-07-28.md:184` |
| CIMD preferat / DCR depreciat | Prezent; clasificarea mecanismului a fost testată | `02-Security/samples/cimd-dcr-auth/README.md:7` |
| Confused deputy | Prezent; implementarea completă a proxy-ului NEVERIFICATĂ | `02-Security/mcp-security-best-practices.md:124` |
| SSRF | Documentat ca responsabilitate a serverului de autorizare; amploarea implementării NEVERIFICATĂ | `02-Security/samples/cimd-dcr-auth/README.md:263` |
| Deturnarea sesiunilor și a handle-urilor | Prezentă pentru handle-uri; toate sesiunile moștenite păstrate NEVERIFICATE | `02-Security/mcp-security-best-practices.md:56` |
| Injectarea de prompturi, otrăvirea și rug pulls | Limitele/controalele privind modificările metadatelor sunt prezente; eficacitatea NEVERIFICATĂ | `02-Security/mcp-security-best-practices.md:76` |
| Principiul privilegiului minim și validarea intrărilor | Prezent; nu demonstrează că fiecare exemplu încorporat le aplică | `02-Security/mcp-security-best-practices.md:83` |
| Loopback / Origine / Relegare DNS | NEVERIFICAT în toate exemplele HTTP | `03-GettingStarted/11-simple-auth/README.md:235` |
| Gestionarea secretelor și a tokenurilor/Înregistrarea PII | Acoperire parțială a scanerului; istoricul și toate căile de înregistrare NEVERIFICATE | `02-Security/mcp-security-best-practices.md:45` |
| Entra ID și RLS pentru baza de date | Textul selectat a fost inspectat; izolarea locatarilor și fluxul live de identitate NEVERIFICATE | `05-AdvancedTopics/mcp-security-entra/README.md:85`; `11-MCPServerHandsOnLabs/02-Security/README.md:80` |

<!-- /audit:security-coverage -->

Textul didactic corectat explică respingerea condiționată a emitentului`iss` lipsă,
starea MRTR protejată de integritate și autorizarea la fiecare operațiune cu handle.
Exemplele încorporate mari privind baza de date, OAuth avansat, Entra ID și altele
necesită în continuare verificare la runtime și semantică, linie cu linie. Nu se afirmă că
toată gestionarea autorizării, a shell-ului, a SQL-ului, a căilor de fișiere, a antetului Origin, a înregistrării tokenurilor sau a PII
este sigură.

### Acoperirea revizuirii codului

Asistentul de revizuire a securității disponibil în acest mediu accepta doar fișiere modificate
și a refuzat revizuirea stării de bază când diferența inițială era goală. Prin urmare,
răspunsul său privind diferența goală **nu este** o evaluare a vulnerabilităților din starea de bază.
Nu se afirmă aici că a fost confirmată independent vreo vulnerabilitate nouă în codul sursă al stării de bază.

| # | Severitate | Fișier | Linii | Vulnerabilitate | Grad de încredere |
|---|----------|------|-------|---------------|------------|

Un tabel gol consemnează **o revizuire incompletă a stării de bază,**, nu absența riscurilor în depozit.
Alertele cunoscute privind dependențele sunt enumerate integral în Registrul de alerte cu acces restricționat.
Constatările sensibile privind sursa trebuie raportate conform MSRC, nu prin probleme publice.

### Scanere de dependențe și secrete

| Scaner | Rezultat | Limite de acoperire |
|---|---|---|
| `npm audit --package-lock-only --json` | Încercat pentru toate cele 17 manifeste npm; în mare parte blocat de HTTP 429 la serviciul de audit configurat | Un audit ulterior reușit al proiectului de autentificare raportează totuși un aviz cunoscut nerezolvat. Accesul direct la registry a eșuat din cauza TLS. Eșecul nu înseamnă zero vulnerabilități; acoperirea noilor avize rămâne neverificată. |
| `pip-audit` | Nicio vulnerabilitate cunoscută în toate cele cinci ținte de rezolvare ale manifestelor/Python examinate | Mediul calculatorului, cerințele avansate, cerințele restricționate ale studiului de caz și ambele medii de laborator exacte, înghețate. Versiunea pip inițial învechită a instrumentului a fost actualizată în mediul izolat și scanată din nou. Acestea sunt rezolvări proaspete sau verificări ale mediilor exacte, conform indicațiilor, nu o scanare a tuturor lock-urilor istorice. |
| Scanare nativă NuGet | **NEVERIFICAT** | `dotnet list package --vulnerable --include-transitive` necesită SDK-ul absent. |
| OWASP dependency-check | **NEVERIFICAT** | Java/Instrumentele Maven lipsesc. |
| `cargo audit` | **NEVERIFICAT** | Rust/Instrumentele Cargo lipsesc. Patru alerte Rust rămân documentate. |
| `govulncheck` | Nu se aplică | Nu au fost detectate manifeste Go. |
| Gitleaks 8.30.1 | Trei rezultate candidate, redactate, din arborele de lucru | Analiza privată a identificat o substituție shell care nu este un secret și două JWT-uri expirate din documentație. Validitatea semnăturilor și acceptarea curentă a acelor tokenuri rămân neverificate; niciunul nu este confirmat drept acreditare activă. Traducerile generate, dependențele și compilările au fost excluse. Istoricul Git nu a fost scanat. |

Scanările suplimentare finalizate nu au stabilit nicio nouă alertă confirmată privind aplicația, în afara registrului activ
. Scanările native incomplete înseamnă că aceasta nu este
o dovadă că GitHub a găsit toate problemele. Dacă un rezultat candidat este o acreditare reală, tratați-l
ca fiind compromis: proprietarul trebuie să-l rotească imediat și să decidă asupra rescrierii
istoricului. Nu copiați valorile tokenurilor în probleme, PR-uri sau în acest raport.

### Setări de securitate ale depozitului

Setările au fost doar inspectate; niciuna nu a fost modificată.

| Setare | Observație | Acțiune recomandată |
|---|---|---|
| Alerte Dependabot | Acces funcțional de citire la 185 de alerte active; endpoint-ul setărilor a returnat HTTP 404 | Un administrator trebuie să confirme setările și să permită recalcularea după îmbinări. |
| Actualizări de securitate | **NEVERIFICAT: HTTP 404** | Este necesară verificarea de către un administrator; absența PR-urilor Dependabot deschise nu dovedește că actualizările sunt dezactivate. |
| Actualizări de versiuni | Nu au fost găsite fișiere urmărite `.github/dependabot.yml` nici `.yaml` identificate | Adăugați acoperire pentru fiecare director de manifeste și ecosistem, după examinarea de către responsabilii proiectului. |
| Configurare implicită CodeQL/limbaje | **NEVERIFICAT: HTTP 403**, este necesară autorizarea administratorului; nu a fost găsit niciun flux de lucru CodeQL urmărit | Confirmați configurația reală și acoperirea limbajelor prezente. |
| Scanarea secretelor/protecția la push | **NEVERIFICATĂ**: endpoint-ul alertelor a returnat 404; setările de securitate ale depozitului lipsesc din răspuns | Administratorul trebuie să distingă între funcționalități dezactivate și acces insuficient. |
| Raportarea privată a vulnerabilităților | API-ul a returnat explicit `enabled: false` | Confirmați politica împreună cu responsabilii proiectului; MSRC este ruta de raportare documentată. Nu activați o rută de raportare concurentă fără aprobare. |

## Probleme de documentație

Verificatorul de linkuri a analizat **158 de fișiere Markdown în engleză**, identificând **599 de apariții de linkuri locale
și** 601 de ținte externe unice **înainte de noul raport.** A găsit 583 de căi locale existente și 16 apariții cu căi lipsă. Pentru linkurile externe,
rezultatele au fost: 530 accesibile, 34 răspunsuri HTTP 404
410 candidați confirmați cu GET,/27 de răspunsuri HTTP neverificate, 9 eșecuri de rețea și 1 exemplu omis
de URL local./Un răspuns 404 care depinde de autentificare sau de context poate să nu indice o resursă retrasă.
Sursă

<!-- audit:links -->

| Țintă | Constatare | Cale lipsă |
|---|---|---|
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/README.md` | `.vscode/tasks.json` | 4 apariții (Cale lipsă) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/README.md` | `.vscode/launch.json` | 2 apariții (Cale lipsă) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/README.md` | `.aitk/mcp.json` | 2 apariții (Cale lipsă) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/README.md` | `.vscode/tasks.json` | 4 apariții (Cale lipsă) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/README.md` | `.vscode/launch.json` | 2 apariții (Cale lipsă) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/README.md` | `.aitk/mcp.json` | 2 apariții (GET 404; înlocuitor NEVERIFICAT) |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/azure/ai-services/content-safety/concepts/prompt-shield | GET 404; înlocuitor NEVERIFICAT |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/rest/api/contentsafety/ | GET 404; înlocuitor NEVERIFICAT |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-csharp | GET 404; înlocuitor NEVERIFICAT |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-client-libraries-rest-api | GET 404; înlocuitor NEVERIFICAT |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/azure/ai-services/content-safety/concepts/best-practices | GET 404; înlocuitor NEVERIFICAT |
| `02-Security/mcp-best-practices.md` | https://learn.microsoft.com/azure/architecture/example-scenario/confidential/end-to-end-encryption | GET 404; înlocuitor NEVERIFICAT |
| `02-Security/mcp-best-practices.md` | https://learn.microsoft.com/azure/architecture/guide/responsible-ai/responsible-ai-overview | GET 404; înlocuitor NEVERIFICAT |
| `02-Security/mcp-best-practices.md` | https://learn.microsoft.com/security/engineering/devsecops | GET 404; înlocuitor NEVERIFICAT |
| `02-Security/mcp-best-practices.md` | https://learn.microsoft.com/security/engineering/infrastructure-security | GET 404; înlocuitor NEVERIFICAT |
| `03-GettingStarted/01-first-server/README.md`; `03-GettingStarted/README.md` | https://learn.microsoft.com/samples/azure-samples/mcp-container-ts/mcp-container-ts/ | GET 404; înlocuitor NEVERIFICAT |
| `03-GettingStarted/01-first-server/README.md`; `03-GettingStarted/README.md` | https://learn.microsoft.com/samples/azure-samples/openai-mcp-agent-dotnet/openai-mcp-agent-dotnet/ | GET 404; înlocuitor NEVERIFICAT |
| `03-GettingStarted/02-client/README.md` | https://github.com/modelcontextprotocol/csharp-sdk/blob/main/src/ModelContextProtocol/Client/ | GET 404; înlocuitor NEVERIFICAT |
| `03-GettingStarted/03-llm-client/README.md` | https://platform.openai.com/docs/libraries/rust#rust | GET 404; înlocuitor NEVERIFICAT |
| `04-PracticalImplementation/README.md` | https://github.com/orgs/modelcontextprotocol/discussions/246 | GET 404; înlocuitor NEVERIFICAT |
| `05-AdvancedTopics/README.md` | https://learn.microsoft.com/en-us/ai-services/ | GET 404; înlocuire NEVERIFICATĂ |
| `05-AdvancedTopics/mcp-contextengineering/README.md` | https://learn.microsoft.com/en-us/azure/ai-services/openai/concepts/context-window | GET 404; înlocuire NEVERIFICATĂ |
| `05-AdvancedTopics/mcp-contextengineering/README.md` | https://www.microsoft.com/en-us/research/blog/retrieval-augmented-generation-rag-and-frontier-models/ | GET 404; înlocuire NEVERIFICATĂ |
| `06-CommunityContributions/README.md`; `11-MCPServerHandsOnLabs/README.md`; `11-MCPServerHandsOnLabs/README.md`; `12-tooling/README.md`; `12-tooling/README.md`; `README.md` | https://github.com/orgs/modelcontextprotocol/discussions | GET 404; înlocuire NEVERIFICATĂ |
| `07-LessonsfromEarlyAdoption/README.md`; `07-LessonsfromEarlyAdoption/README.md`; `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/README.md` | https://github.com/microsoft/files-mcp-server | GET 404; înlocuire NEVERIFICATĂ |
| `07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md`; `07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md` | https://code.visualstudio.com/docs/copilot/copilot-mcp | GET 404; înlocuire NEVERIFICATĂ |
| `07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md` | https://devblogs.microsoft.com/azure-sql/introducing-mssql-mcp-server/ | GET 404; înlocuire NEVERIFICATĂ |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md`; `11-MCPServerHandsOnLabs/09-VS-Code/README.md` | https://modelcontextprotocol.io/docs/best-practices | GET 404; înlocuire NEVERIFICATĂ |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md` | https://modelcontextprotocol.io/docs/sdk/python | GET 404; înlocuire NEVERIFICATĂ |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md` | https://code.visualstudio.com/docs/ai/ai-toolkit | GET 404; înlocuire NEVERIFICATĂ |
| `11-MCPServerHandsOnLabs/02-Security/README.md`; `11-MCPServerHandsOnLabs/04-Database/README.md`; `11-MCPServerHandsOnLabs/06-Tools/README.md` | https://www.postgresql.org/docs/current/security.html | GET 404; înlocuire NEVERIFICATĂ |
| `11-MCPServerHandsOnLabs/02-Security/README.md`; `11-MCPServerHandsOnLabs/04-Database/README.md` | https://docs.microsoft.com/azure/architecture/patterns/multitenancy | GET 404; înlocuire NEVERIFICATĂ |
| `11-MCPServerHandsOnLabs/07-Semantic-Search/README.md` | https://platform.openai.com/docs/guides/embeddings/what-are-embeddings | GET 404; înlocuire NEVERIFICATĂ |
| `11-MCPServerHandsOnLabs/07-Semantic-Search/README.md` | https://www.pinecone.io/learn/vector-search-optimization/ | GET 404; înlocuire NEVERIFICATĂ |
| `11-MCPServerHandsOnLabs/07-Semantic-Search/README.md` | https://weaviate.io/blog/vector-search-best-practices | GET 404; înlocuire NEVERIFICATĂ |
| `11-MCPServerHandsOnLabs/07-Semantic-Search/README.md` | https://blog.vespa.ai/hybrid-search/ | GET 404; înlocuire NEVERIFICATĂ |
| `11-MCPServerHandsOnLabs/11-Monitoring/README.md` | https://cloud.google.com/architecture/framework/reliability/monitoring-alerting-logging | GET 404; înlocuire NEVERIFICATĂ |
| `11-MCPServerHandsOnLabs/12-Best-Practices/README.md`; `12-tooling/01-copilot-app/README.md` | https://github.com/microsoft/MCP-Server-and-PostgreSQL-Sample-Retail/discussions | GET 404; înlocuire NEVERIFICATĂ |
| `README.md` | https://GitHub.com/microsoft/mcp-for-beginners/watchers | GET 404; înlocuire NEVERIFICATĂ |
| `README.md` | https://GitHub.com/microsoft/mcp-for-beginners/stargazers | GET 404; înlocuire NEVERIFICATĂ |

<!-- /audit:links -->

Linkurile HTML brute, ancorele titlurilor, URL-urile generate dinamic și URL-urile din
exemplele delimitate de blocuri de cod nu au fost verificate exhaustiv. Dovezile cu acces restricționat păstrează
toate mapările sursă ale URL-urilor/. Nu s-a ghicit niciun URL de înlocuire doar pentru a reduce numărul de
erori.

README-ul rădăcină și ghidul de studiu trimit acum la acest audit și disting exemplele vechi
de disponibilitatea actuală a SDK-urilor. Jurnalul de modificări consemnează aceste corecții.
README-urile celor două calculatoare documentează protocolul lor vechi real, testarea și cerințele pentru
stderr. Celelalte fragmente și tabelul complet al programei nu au fost
reconciliate exhaustiv cu fiecare dependență modificată.

PR #1279 ridică cerințele minime TypeScript din README-urile pentru primul server, client și clientul LLM
la Node.js 20, în concordanță cu adaptorul Hono blocat, în loc să promită
compatibilitate cu Node.js 18. Toate intervalele de versiuni Node declarate în proiectele respective
acceptă 20.0.0; aceasta este o verificare a metadatelor, nu o execuție pe Node.js 20.

## Remedieri prioritizate

| Prioritate | Acțiune | Modul responsabil/rol | Efort |
|---|---|---|---|
| Critică | Revizuiți și îmbinați cele trei PR-uri cu domeniu restrâns, apoi interogați din nou alertele; nu presupuneți închiderea automată | Responsabilii modulelor 02, 03 și 10 | M |
| Critică | Rezolvați grupurile de avertizări rămase și validați fiecare cale afectată; blocajele sunt în registrul cu acces restricționat | Responsabilii modulelor 03, 04 și 10 și ai exemplului Rust | L |
| Ridicată | Triați în mod privat posibilele secrete și alertele de scanare a secretelor inaccesibile; rotiți acreditările numai dacă este identificată una reală | Responsabilul de securitate al depozitului, responsabilii acreditărilor | M |
| Ridicată | Finalizați revizuirea de bază a securității sursei, scanările ecosistemelor native, verificările HTTP, verificările pentru cloud/și baze de date, precum și instalările curate numai pe baza README-urilor | Toți responsabilii exemplelor | L |
| Ridicată | Migrați exemplele SDK vechi cu teste de regresie la nivel de protocol; păstrați etichetele explicite de versiune veche până la verificare | Modulele 03, 04, 09, 10 | L |
| Medie | Înlocuiți testele placeholder care eșuează și adăugați testele smoke lipsă; completați dovezile de execuție pentru fiecare exemplu | Modulul 03 și laboratoarele rămase | L |
| Medie | Reconciliați trei alerte învechite cu grafurile dependențelor din ramura implicită înainte de orice respingere justificată | Administratorul de securitate al depozitului | S |
| Medie | Confirmați setările de securitate și adăugați acoperire pentru actualizările de versiune, cu revizuirea responsabililor | Administratorii depozitului | M |
| Scăzută | Reparați linkurile locale confirmate și verificați înlocuitorii pentru posibilele erori 404 externe | Modulele 02–12 și navigarea rădăcină | M |
| Scăzută | Regenerați traducerile după îmbinarea modificărilor aprobate ale sursei în engleză | Responsabilii automatizării traducerilor | S |

## Decizii umane

- Desemnați responsabili pentru grupurile de alerte nerezolvate și pentru execuția incompletă a
  exemplelor; rolurile din acest raport nu sunt atribuite unor persoane nominalizate.
- Decideți dacă păstrați lecțiile vechi sau finanțați migrări SDK validate complet.
- Restabiliți accesul la artefactele cu remedieri indisponibile sau alegeți înlocuitori compatibili
  după evaluarea compatibilității. Nu ocoliți verificările certificatelor.
- Decideți dacă respingeți alerte numai după examinarea dovezilor privind aplicabilitatea, cu acces restricționat
  ; aici nu a fost respinsă nicio alertă.
- Dacă vreun posibil secret este autentic, rotiți-l și decideți dacă este necesară
  rescrierea istoricului. Nu s-a încercat rotirea acreditărilor sau vreo operațiune distructivă asupra istoricului.
- Solicitați unui administrator să verifice setările inaccesibile ale scanerului și să decidă dacă
  dezactivarea raportării private este intenționată conform politicii MSRC.
- Furnizați medii de testare cloud și pentru/baze de date, precum și acreditările aferente, prin
  canale securizate pentru validările live rămase.

## Dovezi și concluzie

Sesiunea de audit păstrează exporturi ale alertelor, cu marcaje temporale, de dinainte/și de după, erori API,
metadate oficiale despre versiuni, inventarul și JSON-ul de fixare a versiunilor, jurnalele comenzilor npm,
`pip-audit` rezultatele, rezultatele exacte ale verificărilor cererilor stdio, rezultatele verificărilor linkurilor și un
raport Gitleaks redactat. Documentul însoțitor cu acces restricționat face referire la aceste artefacte
fără a include acreditări sau înregistrări de securitate autentificate în formă brută.

**Actualizate conform celei mai recente specificații MCP: parțial. Toate exemplele funcționează:
nu s-a stabilit. Securizate: nu s-a stabilit.** Baza de referință este actualizată, iar
anumite defecte didactice și ale calculatoarelor au fost corectate, însă opt servere observate
folosesc în continuare un protocol vechi, iar o parte substanțială a acoperirii de securitate a execuției/nu este verificată
. Ultima interogare live indică în continuare **185 de alerte Dependabot deschise:
21 critice, 45 ridicate, 97 medii și 22 scăzute**. Trei PR-uri mută acum 149 de instanțe de alerte inițiale în afara intervalelor raportate, local; alte trei alerte live
erau deja rezolvate în ramura main auditată, iar 33 rămân afectate sau neremediate
local.
Numărul alertelor de scanare a secretelor este necunoscut, nu zero.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->