# Inventarul migrării MCP 2026-07-28

Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Data inventarului:** 2026-12-04.
**Linie de bază:** `752147d06c4577ba597d187625e29159ffa7b783`.
**Stare:** inventar cu migrări de nivelul 1, eliminări de nivelul 2 și rezultate ale exemplelor de nivelul 3;
nu este o certificare a finalizării la nivelul întregului depozit.
Rezultatele nivelului 1 (de migrare) sunt consemnate în
[Rezultatele nivelului 1](#layer-1-outcomes-migration-pr). Ștergerile efective sunt consemnate
în [registrul eliminărilor](#removal-ledger) iar
[rezultatele nivelului 2](#layer-2-outcomes-removal-pr). Exemplele noi care pot fi rulate și
lacunele rămase sunt consemnate în [rezultatele nivelului 3](#layer-3-outcomes-feature-pr).

## Domeniu de aplicare și metodă

Înainte de editarea oricărui fișier din depozit, au fost enumerate toate cele 13.887 de căi urmărite.
Fișierele text, inclusiv fiecare traducere urmărită, au fost căutate după tiparele
de versiune, ciclu de viață, Roots, Sampling, Logging, transport, Tasks și progres.
Manifestele dependențelor au fost inventariate separat de rezultatele căutării după cuvinte-cheie.
Inventarul a identificat 77 de manifeste, 160 de lecții în limba engleză/de exemplu README-uri sau module
în format Markdown, 156 de fișiere în limba engleză care corespund termenilor vechi sau noi ai protocolului și
2.896 de fișiere traduse corespunzătoare în 55 de directoare de limbi.
Acestea sunt numărători de fișiere, nu numărători de exemple defecte.

Căutările au inclus `2025-11-25`, `protocolVersion`, `MCP-Protocol-Version`,
`initialize`, `notifications/initialized`, `Mcp-Session-Id`, depozite de sesiuni,
rutare persistentă, `roots/list`, `list_roots`, `listRoots`, callback-uri Roots/de modificare
a notificărilor, `sampling/createMessage`, `create_message`, `createMessage`,
`sampling_callback`, `logging/setLevel`, `set_logging_level`,
`ctx.log/debug/info/warning/error`, `send_log_message`, `notifications/message`,
`ping`, `send_ping`, abonamente la resurse, `Last-Event-ID`, `tasks/result`,
`tasks/list`, `-32002`și progres de la client la server.
Setul de extensii a inclus și notebook-uri, scripturi, manifeste și fișiere de blocare.

Majoritatea exemplelor au fost deja portate în modificări anterioare. Prezența unui cuvânt potrivit nu
dovedește un comportament vechi pe firul protocolului. De exemplu, testele negative confirmă că un antet eliminat
lipsește; lecția Apps are un instrument obișnuit numit `ping`; iar Java
folosește `initialize` pentru un generator de chei. Niciunul nu este un mecanism keep-alive al protocolului.

## Surse autoritative și diferențe față de solicitare

Consultați înainte de clasificarea exemplelor:

- [Jurnalul final al modificărilor](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
- [Registrul funcționalităților depreciate](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
- [Articolul de blog privind candidatul la lansare](https://blog.modelcontextprotocol.io/posts/2026-07-28-release-candidate/)
- [Deprecieri SDK Python](https://py.sdk.modelcontextprotocol.io/deprecated/)
- [Lecția de migrare existentă](../01-CoreConcepts/mcp-2026-07-28.md)
- [Regulile finale de versionare](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)
- [Regulile finale MRTR](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr)
- [Extensia Tasks](https://modelcontextprotocol.io/extensions/tasks)

| Grupul de funcționalități solicitat | Stare verificată și consecință asupra implementării |
| --- | --- |
| Handshake, antetul sesiunii protocolului, mecanismul keep-alive al protocolului | Eliminate din nucleul modern; păstrați testele negative și documentația intenționată privind compatibilitatea, nu utilizarea activă recomandată. |
| Capabilitățile Roots, Sampling, Logging | Depreciate, nu eliminate; cea mai timpurie eliminare eligibilă este într-o revizie din 2027-07-28 sau ulterioară. Nu le introduceți în exemple noi. |
| Înlocuitor pentru Sampling | Registrul normativ recomandă API-uri directe ale furnizorilor. MRTR modifică livrarea payloadului Sampling încă depreciat; nu transformă Sampling într-o funcționalitate activă și nedepreciată. Preferați exemplele existente bazate direct pe furnizor. |
| Elicitation | Folosiți MRTR. Valorile finale `inputRequests` conțin `method` și `params`; nu copiați forma învechită a articolului de blog RC `type`/`schema` . |
| Înlocuitor pentru Roots | Folosiți argumente explicite ale instrumentelor, URI-uri de resurse sau configurarea serverului. O solicitare Roots încorporată este suport pentru compatibilitate, nu designul nou preferat. |
| Metadatele solicitării | Versiunea protocolului și capabilitățile clientului sunt obligatorii; identitatea clientului este RECOMANDATĂ, nu OBLIGATORIE. Trimiteți identitatea în aceste exemple. Nu este autentificare. |
| Descoperire și rutare HTTP | Implementați descoperirea; reflectați metoda și versiunea protocolului în antetele HTTP. `Mcp-Name` se aplică operațiunilor numite, nu nediscriminatoriu fiecărui RPC. |
| Rezultate și indicii de cache | Rezultatele obișnuite ale nucleului folosesc `complete`; MRTR folosește `input_required`. Descoperirea finalizată care poate fi memorată în cache/listarea/rezultatelor de citire necesită `ttlMs` și `cacheScope`; nu orice rezultat poate fi memorat în cache. |
| Tasks | Extensia introduce `resultType: "task"`. Păstrați acest lucru în loc să impuneți fiecărui răspuns să folosească `complete`operațiuni de obținere/și actualizare/și anulare; operațiunile de rezultat listare eliminate/nu sunt înlocuitori. |
| Notificări și transmisie în flux | Folosiți abonamente la modificări cu POST și răspunsuri la care s-a optat. Progresul este de la server la client și asociat solicitării. Nu există reluare autonomă prin GET sau redare a evenimentelor/. |
| Jurnale | Preferați înregistrarea în jurnal a limbajului către stderr și OpenTelemetry. Înregistrarea protocolului per solicitare rămâne un comportament de compatibilitate depreciat, nu un exemplu nou de observabilitate. |
| Autorizare și scheme | Validați emitentul, dacă este prezent, înainte de valorificarea codului; legați acreditările de emitent; preferați CIMD/înregistrării prealabile față de DCR. Folosiți suport efectiv pentru JSON Schema 2020-12, inclusiv referințe locale și validare cu limite. |
| Audit literal cu zero potriviri | Incompatibil cu traducerile păstrate, raportul istoric de migrare solicitat/și notele de atenționare, testele negative și payloadurile de compatibilitate încorporate valide. Raportați potrivirile brute și clasificați fiecare excepție; nu ștergeți teste utile și nu rescrieți istoricul pentru a obține artificial zero. |

Afirmația registrului funcționalităților depreciate că nu au fost eliminate funcționalități *conform
politicii privind ciclul de viață* nu anulează eliminările incompatibile din jurnalul modificărilor.
Specificația finală, nu articolul istoric de blog privind candidatul la lansare, este cea care prevalează.

## Suport SDK

Au fost verificate notele de lansare, în loc să se deducă suportul protocolului dintr-o versiune majoră
de versiune. Pragul minim de suport și ținta/fixată și testată de depozit sunt distincte.
Păstrați țintele actuale impuse de [AGENTS.md](../AGENTS.md), în loc să
retrogradați exemplele deja migrate la prima versiune care oferă suport.
Niciun exemplu nu este LEGACY doar pentru că lipsește un compilator local sau o oglindă de pachete.

| SDK | Primul suport stabil confirmat de dovezile din versiunile lansate | Ținta existentă a depozitului | Observații |
| --- | --- | --- | --- |
| Python | [2.0.0](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.0.0) | 2.3.0 | Folosiți `MCPServer` și moderne `Client`; examinați traficul real de descoperire. |
| TypeScript/SDK modular JavaScript | [nucleu 2.0.0](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/%40modelcontextprotocol%2Fcore%402.0.0) și pachete modulare corespunzătoare | 2.4.0; adaptor Node 2.1.2 | Adaptorul vechi monolitic/legacy nu este ținta. Pachetele au versiuni de adaptor independente. |
| C# | [2.0.0](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.0.0) | 2.4.0, net10.0 | Verificați descoperirea/negociere per solicitare, nu doar referințele la pachete. |
| Java | [2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0) | 2.2.0 | Folosiți `io.modelcontextprotocol.modern`. Notele de lansare afirmă explicit că extensiile moderne ale clientului nu sunt încă acceptate. |
| Spring AI | [Versiune cu suport verificat: 2.1.0](https://github.com/spring-projects/spring-ai/releases/tag/v2.1.0) | 2.1.0 | Explicit `MODERN` este prezent în configurațiile serverului. Cea mai timpurie versiune cu suport nu a fost stabilită independent. |
| Rust | [rmcp 3.0.0](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0) | 3.12.1 | `serve()` singur selectează în continuare ciclul de viață vechi; folosiți ciclul de viață cu descoperire explicită. |
| Inspector | [2.17.0, versiunea stabilă actuală](https://github.com/modelcontextprotocol/inspector/releases/tag/2.17.0) | 2.17.0 | Versiunea include remedieri de securitate. Nu o înlocuiți cu valoarea implicită a unei oglinzi mai vechi. |

## Inventarul exemplelor și deciziile

Căile cu acolade enumeră dosare înrudite, nu proiecte suplimentare neverificate.
`ok` înseamnă că inventarul static nu a identificat utilizări interzise active; execuția
rămâne **NEVERIFICATĂ** până când este consemnată mai jos. O versiune SDK cu suport nu înseamnă
că fiecare extensie opțională este implementată. Manifestele de testare partajate moștenesc
SDK-ul exemplului de care aparțin; exemplele care folosesc doar SDK-uri cloud nu sunt SDK-uri de server MCP.

| fișier/dosar | lecție | limbă/SDK | funcționalități utilizate | stare (eliminată/depreciată/în regulă) | SDK-ul acceptă 2026-07-28? (Da/Nu + versiune) | decizie (MIGRARE / ELIMINARE / LEGACY / PĂSTRARE) |
| --- | --- | --- | --- | --- | --- | --- |
| `02-Security/samples/cimd-dcr-auth` | Securitate | SDK modular TypeScript | HTTP modern, CIMD, verificări ale emitentului, compatibilitate DCR explicită | în regulă | Da, 2.4.0 | PĂSTRARE |
| `03-GettingStarted/01-first-server/solution/{dotnet,java,python,rust,typescript}` | Primul server | C#, Spring AI, Python, Rust, TypeScript | Descoperire, instrumente, stdio/HTTP, metadate | în regulă | Da, 2.4.0 / 2.1.0 cu Java 2.2.0 / 2.3.0 / 3.12.1 / 2.4.0 | PĂSTRARE |
| `03-GettingStarted/02-client/solution/{dotnet,java,python,rust,server,typescript}` | Client | C#, Java, Python, Rust, TypeScript | Descoperire modernă și apeluri către calculator | în regulă | Da, 2.4.0 / 2.2.0 / 2.3.0 / 3.12.1 / 2.4.0 | PĂSTRARE |
| `03-GettingStarted/02-client/client_example_{csharp.cs,java.java,python.py,typescript.ts}` | Listări ale clientului | C#, Java, Python, TypeScript | Exemple moderne de client acoperite de suite | în regulă | Da, versiunile fixate de suita aferentă | PĂSTRARE |
| `03-GettingStarted/02-client/client_example_rust.rs` | Listare de client orfană | Rust | Vechi `serve()` și cale inexistentă către dosarul asociat al calculatorului | eliminat | Da, rmcp 3.12.1 acceptă înlocuitorul | ELIMINARE: efectuată la nivelul 2; duplicat al soluției Rust care poate fi rulată |
| `03-GettingStarted/03-llm-client/solution/{dotnet,java,python,rust,typescript}` | Client de model | C#, Java, Python, Rust, TypeScript | Integrare directă a furnizorului și distribuirea instrumentelor | în regulă | Da, manifestele aferente folosesc ținte actuale | PĂSTRARE |
| `03-GettingStarted/04-vscode/solution` | VS Code | Configurarea gazdei | Lansare calculator local | în regulă | Da, serverele moderne la care se face referire; suportul gazdei este separat | PĂSTRARE |
| `03-GettingStarted/05-stdio-server/solution/{dotnet,python}` | Stdio | C#, Python | Transport local modern | în regulă | Da, 2.4.0 / 2.3.0 | PĂSTRARE |
| `03-GettingStarted/05-stdio-server/solution/typescript` | Stdio | TypeScript | Server modular actual, dar descriere învechită a pachetului | în regulă | Da, 2.4.0 | MIGRARE: corectați eticheta specificației și verificați executabilul. **Efectuată la nivelul 1:** `package.json` descrierea menționează acum 2026-07-28; compilarea, protocolul stdio brut și Inspector 2.17.0 au fost verificate (consultați rezultatele) |
| `03-GettingStarted/06-http-streaming/solution/{dotnet,python}` | HTTP cu transmisie în flux | C#, Python | Progres asociat solicitării și apeluri fără stare | în regulă | Da, 2.4.0 / 2.3.0 | PĂSTRARE |
| `03-GettingStarted/06-http-streaming/solution/java/{calculator-client,calculator-server}` | HTTP cu transmisie în flux | Java/Spring AI | Client modern, server MODERN, progres | în regulă | Da, 2.2.0 / Spring AI 2.1.0 | PĂSTRARE |
| `03-GettingStarted/06-http-streaming/solution/rust/{calculator-httpclient,calculator-httpserver}` | HTTP cu transmisie în flux | Rust | Descoperire explicită, HTTP fără stare | în regulă | Da, 3.12.1 | PĂSTRARE |
| `03-GettingStarted/07-aitk/solution` | Atribuirea setului de instrumente | Listare Python | Instrument de rădăcină pătrată pentru calculator | în regulă | Da, soluția Python 2.3.0 la care se face referire | PĂSTRARE |
| `03-GettingStarted/10-advanced/code/{python,typescript}` | Server avansat | Python/TypeScript | Scheme și gestionare de nivel inferior a instrumentelor | în regulă | Da, 2.3.0 / 2.4.0 | PĂSTRARE |
| `03-GettingStarted/11-simple-auth/code/basic/{python,typescript}` | Autentificare locală cu bearer | Python/TypeScript | Punct final modern protejat | în regulă | Da, 2.3.0 / 2.4.0 | PĂSTRARE |
| `03-GettingStarted/11-simple-auth/code/jwt-lab/{python,typescript}` | Laborator JWT | Biblioteci JWT, fără SDK MCP | Exerciții de verificare a tokenurilor | în regulă | Da, prin exemplele de autentificare moderne aferente; fără dependență MCP autonomă | PĂSTRARE |
| `03-GettingStarted/11-simple-auth/solution/{python,typescript}` | Autentificare cu domeniu de aplicare | Python/TypeScript | Tokenuri de acces JWT și instrumente moderne | în regulă | Da, 2.3.0 / 2.4.0 | PĂSTRARE |
| `03-GettingStarted/14-sampling/code/python` | Solicitări de model controlate de client | Python | Încorporarea MRTR a Sampling depreciat, callback-ul furnizorului, comparație cu LLM direct | depreciată | Da, 2.3.0; nu este o excepție de SDK fără suport | ELIMINARE: efectuată la nivelul 2; înlocuitori direcți bazate pe furnizor și Elicitation la care se face trimitere |
| `03-GettingStarted/14-sampling/solution/python` | Atribuire de descriere a produsului | Python | Aceeași sarcină utilă Sampling depreciată prin MRTR | depreciat | Y, 2.3.0 | REMOVE: realizat în stratul 2; punctele de învățare utile sunt păstrate în nota de înlocuire |
| `03-GettingStarted/15-mcp-apps/{assignment/typescript/my-app,code/typescript/my-app,ext-apps/examples/basic-host}` | MCP Apps | TypeScript; ext-apps | Resurse UI, gazdă izolată, apeluri de instrumente ale aplicației | ok | Y, core 2.4.0; ext-apps 2.0.4 | KEEP; distingeți numele instrumentului aplicației de RPC-ul core eliminat |
| `03-GettingStarted/15-mcp-apps/code/typescript` | Lansatorul Apps | Înveliș npm | Lansarea proiectului copil | ok | Y prin manifestul copilului | KEEP |
| `03-GettingStarted/16-foundry-toolbox/python` | Foundry Toolbox | Python/SDK-ul furnizorului | Descoperirea Toolbox pentru un serviciu extern | ok | Y, MCP 2.3.0; serviciul live neverificat | KEEP |
| `03-GettingStarted/samples/{csharp,java/calculator,javascript,python,rust,typescript}` | Calculatoare | Toate cele șase limbaje principale | Instrumente, descoperire, transporturi moderne | ok | Y, versiunile fixate pentru țintele actuale | KEEP |
| `03-GettingStarted/tests/{dotnet,javascript,python}` | Verificări comune | C#, Node, Python | Comportament modern pozitiv și aserțiuni negative pentru metodele eliminate | ok | Y, versiunile fixate de exemplul aferent | MIGRATE numai testele cuplate la exemple/eliminate; păstrați aserțiunile negative |
| `04-PracticalImplementation/samples/csharp/{src/AppHost,src/Calculator,src/ServiceDefaults,tests}` | Implementare practică | C#/Aspire | HTTP modern și valori implicite pentru servicii | ok | Y, MCP 2.4.0; proiectele de infrastructură nu au dependență MCP | KEEP |
| `04-PracticalImplementation/samples/java/containerapp` | Siguranța conținutului | Java/LangChain4j | Apeluri moderne de instrumente și furnizor extern de siguranță | ok | Y, clientul modern este configurat; furnizorul necesită acreditări | KEEP |
| `04-PracticalImplementation/samples/{javascript,typescript,python}` | Servere practice | JavaScript, TypeScript, Python | Instrumente moderne/resurse/prompturi | ok | Y, 2.4.0 / 2.3.0 | KEEP |
| `04-PracticalImplementation/pagination` | Paginare | Python | Listare cu limite și cursoare | ok | Y, suita Python comună 2.3.0 | KEEP |
| `05-AdvancedTopics/samples` și cerințele rădăcină | Suită avansată comună | Python | Mânere explicite, elicitare MRTR, progres, furnizor direct, transport cu coadă | ok | Y, 2.3.0 | KEEP; extindeți separat acoperirea limbajelor |
| `05-AdvancedTopics/mcp-root-contexts` | Context explicit | Suită Python comună | Argumente explicite/resurse și mânere autorizate, nu capacitatea Roots | ok | Y, 2.3.0 | KEEP: deja este un înlocuitor util |
| `05-AdvancedTopics/mcp-sampling` | Generare directă prin furnizor | Suită Python comună | API-ul Responses al furnizorului, nu Sampling de protocol | ok | Y, 2.3.0 | KEEP: înlocuitor recomandat de registru |
| `05-AdvancedTopics/mcp-oauth2-demo` | OAuth | Java/Spring AI | Server modern protejat | ok | Y, 2.2.0 / 2.1.0 | KEEP |
| `05-AdvancedTopics/web-search-mcp` | Căutare web | Suită Python comună | Instrumente de căutare și apeluri directe către furnizor | ok | Y, 2.3.0 | KEEP |
| `05-AdvancedTopics/mcp-foundry-agent-integration` | Integrarea agentului | Python/notebook | Punte MCP locală și limită cloud | ok | Y, versiune fixată comună 2.3.0; serviciu live neverificat | KEEP |
| `05-AdvancedTopics/mcp-foundry-toolbox/{python,dotnet/Caller,dotnet/HostedAgent,dotnet/tests}` | Agent găzduit | Furnizor/SDK-uri de agent | Aprobarea toolbox-ului extern și căutarea instrumentelor | ok | Fără SDK direct pentru server MCP; protocol extern neverificat | KEEP, păstrați explicit mențiunile privind versiunile serviciului |
| `06-CommunityContributions/samples/python` | Contribuția CSV | Python | Instrumente moderne și intrare CSV cu limite | ok | Y, 2.3.0 | KEEP |
| `07-LessonsfromEarlyAdoption/samples/python` | Scenarii de adoptare timpurie | Python | Instrumente moderne și teste izolate de furnizor | ok | Y, 2.3.0 | KEEP |
| `08-BestPractices/samples/python` | Practici recomandate | Python | Validarea instrumentelor, comportament cu limite, metadate moderne | ok | Y, 2.3.0 | KEEP |
| `08-BestPractices/reliability-sidecars/python` | Sidecar de fiabilitate | Python, fără dependență MCP | Reîncercări la nivel de aplicație și idempotență | ok | Fără SDK wire; poate fi folosit alături de servere moderne | KEEP |
| `09-CaseStudy/docs-mcp/solution/python` | Preluarea documentației | Python | Instrumente moderne pentru documentație și planuri de studiu | ok | Y, 2.3.0 | KEEP |
| `09-CaseStudy/docs-mcp/solution/scenario3` | Documentație pentru editor | Configurarea gazdei | Server extern în VS Code | ok | Gazdă externă/comportamentul serverului neverificat | KEEP |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/{lab2/code,lab3/code/weather_mcp,lab4/code/github_mcp_server}` și pyproject rădăcină | Laboratoare de fluxuri de lucru | Python | Browser/vreme/Instrumente GitHub, descoperire, aprobări explicite | ok | Y, 2.3.0 | KEEP |
| `11-MCPServerHandsOnLabs/solution` și requirements-test | Bază de date/Laboratoare RAG | Python | Instrumente moderne, MRTR, apel de înregistrare în protocol depreciat | depreciat | Y, 2.3.0 | MIGRATE emiterea jurnalelor către stderr și actualizați verificările dependente/documentație. **Realizat în stratul 1:** `sales_summary` jurnalele către stderr prin `logging`; test wire, cinci fișiere README de laborator și `VALIDATION.md` actualizat (consultați rezultatele) |
| `00-Introduction`, `01-CoreConcepts`, `02-Security`, `03-GettingStarted`, `04-PracticalImplementation`, `05-AdvancedTopics`, `06-CommunityContributions`, `07-LessonsfromEarlyAdoption`, `08-BestPractices`, `09-CaseStudy`, `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit`, `11-MCPServerHandsOnLabs`, `12-tooling` Textul lecțiilor în engleză | Programă | Documentație și fragmente inline | Explicații actuale plus referințe istorice la/depreciere | ok | Aplicați tabelul SDK-ului aferent fragmentelor | MIGRATE recomandările rămase/doar navigare; păstrați avertismentele corecte |
| `01-CoreConcepts/mcp-2026-07-28.md` | Ce s-a schimbat | Comparație istorică | Exemple wire intenționate înainte/și după | ok | Nu este un exemplu legacy executabil | KEEP; nu ștergeți niciodată |
| `AUDIT_REPORT.md`, `REMEDIATION_REPORT.md`, `changelog.md` | Dovezi istorice | Documentație | Revizii anterioare și limitări consemnate | ok | Nu sunt exemple executabile | Păstrați istoricul; adăugați rezultatele actuale |
| `translations/**`, `translated_images/**` | Programă generată | Copii generate | Referințe mai vechi la protocol, inclusiv lecții în engleză deja eliminate | depreciat/referințe eliminate | Nu deduceți suportul SDK din proza tradusă | KEEP nemodificat; regenerați din sursele afectate în engleză |

În acest inventar inițial nu există exemple LEGACY confirmate care să folosească SDK-uri fără suport.
Nu adăugați un banner legacy fals unui SDK capabil de funcții moderne doar pentru că execuția eșuează
pe această mașină. Suportul lipsă pentru funcții trebuie consemnat în tabelul lacunelor.

## Registrul eliminărilor

Stratul 2 șterge următoarele fișiere din baza stratului 1. Căile de mai jos sunt
înregistrări istorice, nu linkuri către fișiere care nu mai există. Lecția protejată
„Ce s-a schimbat” și traducerile generate rămân neschimbate.

| Zonă efectiv eliminată sau păstrată | Motiv | Ce o înlocuiește |
| --- | --- | --- |
| DELETE `03-GettingStarted/02-client/client_example_rust.rs` | Ciclu de viață legacy; dublează clientul Rust modern, executabil, și nu are un manifest de testare independent; face referire la un server-soră inexistent/intrare de testare; face referire la un server-soră inexistent | [Soluția Rust modernă](../03-GettingStarted/02-client/solution/rust/README.md); lecția clientului păstrează acel link și adaugă o notă de înlocuire |
| DELETE `03-GettingStarted/14-sampling/code/python/{.env.example,README.md,client.py,provider.py,requirements.txt,server.py,server_direct_llm.py}` | Transportul MRTR este modern, dar Sampling rămâne depreciat; comparația cu furnizorul direct dublează lecțiile existente despre generare | [Clienți de modele cu furnizor direct](../03-GettingStarted/03-llm-client/README.md), [generare directă](../05-AdvancedTopics/mcp-sampling/README.md), și [elicitarea MRTR](../05-AdvancedTopics/mcp-protocol-features/README.md) |
| DELETE `03-GettingStarted/14-sampling/solution/README.md` și `solution/python/{.env.example,README.md,client.py,requirements.txt,server.py}` | Atribuirea produsului repetă aceeași funcție depreciată și depinde de helper-ul furnizorului șters | [Nota de înlocuire a lecției](../03-GettingStarted/14-sampling/README.md); fără atribuire duplicată sau link către un exemplu viitor defect |
| ELIMINAȚI secțiunile tutorialului și fragmentele din `03-GettingStarted/14-sampling/README.md` | Textul vechi prezenta în mod greșit MRTR ca făcând Sampling actual | Notă scurtă de înlocuire la ruta existentă, cu referințe către furnizorul direct/elicitarea actuală și deprecierea normativă/linkuri către jurnalul modificărilor |
| DELETE `03-GettingStarted/tests/python/test_sampling.py`; înlocuiți doar verificările de protecție independente de capabilități | Catalog specific exemplelor/verificările furnizorului nu mai au un exemplu asociat; ștergerea protecției de continuare fără legătură ar reduce acoperirea | [Fixture de elicitare doar pentru teste](../../../03-GettingStarted/tests/python/mrtr_fixture.py), [Regresii MRTR](../../../03-GettingStarted/tests/python/test_mrtr.py), și testele existente pentru [furnizor direct](../../../03-GettingStarted/tests/python/test_llm.py); `test_auth.py` păstrează asocierea subiectului autentificat |
| Roots autonom/Numele dosarelor lecției Sampling din modulul 05 | Nu sunt candidați la eliminare: conținutul predă deja contextul explicit/API-uri directe | Păstrați înlocuitorii actuali și clarificați notele de depreciere |
| Instrumentul aplicației Apps numit `ping` | Nu este un RPC core eliminat; numele obișnuite `tools/call` sunt definite de aplicație | Păstrați funcționalitatea Apps; clarificați sau redenumiți numai dacă este necesar pentru evitarea confuziei |

Au fost eliminate în total 15 fișiere: listarea Rust, 13 fișiere de cod și/documentație
pentru lecția 14 și fișierul de testare Sampling. Ruta lecției rămâne o notă scurtă.
Versiunile SDK nu s-au schimbat; eliminarea a două manifeste învechite nu reprezintă o actualizare de versiune.

Reparațiile navigării de intrare acoperă rădăcina `README.md`, `study_guide.md`,
`03-GettingStarted/README.md`, lecțiile despre client și server avansat, Apps
navigarea, documentația pentru testele Python comune și intrarea `changelog.md`
actuală. Mențiunile din traseul/de audit al jurnalului modificărilor istorice rămân istoric, nu
linkuri sau instrucțiuni active. `.github/samples.json` nu mai înregistrează niciunul dintre exemplele
șterse, verificările fragmentelor din documentație nu mai așteaptă blocuri de cod Python
în nota de înlocuire, iar testele de regresie pentru selecția CI resping rădăcinile retrase.

Integritatea continuării, expirarea, asocierea solicitării/cu apelantul și reluarea identică
rămân acoperite prin elicitarea SDK reală. Fixture-ul doar pentru teste nu este un
nou exemplu de lacună, un sistem de aprobare pentru producție sau un înlocuitor pentru stratul 3.

## Harta programei

Limbajele indică sursa executabilă sau fragmentele demonstrate, nu traducerile.
Modulul 03 acceptă în mod normal Python, TypeScript, C#, Java și Rust; calculatorul JavaScript
este și el un exemplu de prim rang. Modulul 05 este în mare parte Python, plus Java
OAuth și agenți găzduiți în Python/C# . Omisiunile de limbaj de mai jos nu indică deficiențe ale SDK-urilor.

| Modul/lecție | Concepte | Limbaje sau format |
| --- | --- | --- |
| 00 Introducere; glosar | Gazde, clienți, servere, terminologie | Conceptual |
| 01 Concepte de bază; ce s-a schimbat | Instrumente/resurse/prompturi, metadate, descoperire, diferențe istorice | Python, JavaScript, C#, fragmente Java; diagrame de migrare |
| 02 Securitate; controale de securitate; bune practici și pagini de referință rapidă | Limite de autorizare, injectarea prompturilor, încredere, scope-uri | Concepte, exemplu CIMD în TypeScript |
| 02 Azure Content Safety și ghid de implementare | Limita de siguranță a furnizorului | Concepte asociate cu exemple practice |
| 03.01 Primul server | Instrumente și transporturi | Python, TypeScript, C#, Java, Rust |
| 03.02 Client | Descoperire, listarea instrumentelor/apelare | Python, TypeScript, C#, Java, Rust |
| 03.03 Client LLM | Integrare directă cu furnizorul, gestionată de client | Python, TypeScript, C#, Java, Rust |
| 03.04 VS Code | Configurarea gazdei | JSON și linkuri către servere executabile |
| 03.05 Stdio | Transport de proces local, disciplină stderr | Python, TypeScript, C# |
| 03.06 HTTP cu streaming | HTTP fără stare, progres cu domeniu de aplicare per solicitare | Python, C#, Java, Rust |
| 03.07 Toolkit | Gazdă/experimente cu modele | Atribuire Python și îndrumări pentru gazdă |
| 03.08 Testare | Aserțiuni wire și mock-uri pentru furnizori | Suite comune Python, Node, C#, Java, Rust |
| 03.09 Implementare | Implementare fără stare și autorizare | Conceptual |
| 03.10 Avansat | Instrumente low-level și validare | Python, TypeScript |
| 03.11 Autentificare simplă | Bearer/tokenuri de acces JWT, scope-uri | Python, TypeScript |
| 03.12 Gazde | Configurare specifică gazdei | JSON și îndrumări |
| 03.13 Inspector | Descoperirea instrumentelor, execuție, depanare | Comenzi Inspector |
| 03.14 Notă de înlocuire pentru Sampling | Indicații privind furnizorul direct și elicitarea; tutorialul depreciat a fost eliminat în stratul 2 | Doar referință; fără demonstrație Sampling executabilă |
| 03.15 Apps | Resursă UI, instrumente, gazdă izolată | Numai TypeScript |
| 03.16 Foundry Toolbox | Instrumente de toolbox externe | Python; este necesar cloud |
| 03.17 Nucleu fără stare | Descoperire, metadate, mânere explicite, ascultători round-robin, indicii de cache private | Python, TypeScript, C# |
| 03.18 Intrare cu mai multe dus-întors | Elicitare, decizii ale utilizatorului, stare protejată, ID-uri de reîncercare, limite de reluare | Python, TypeScript, C# |
| 03 Calculatoare | Implementări de instrumente, erori, verificări wire moderne | Python, TypeScript, JavaScript, C#, Java, Rust |
| 04 Implementare practică; paginare | Instrumente/resurse/prompturi, siguranța conținutului, implementare, paginare | Python, TypeScript, JavaScript, C#, Java; paginare în Python |
| 05.01 Integrare | Limite între furnizori | Python comun |
| 05.02 Multimodal | Imagine tipizată/audio/conținut text | Python comun |
| 05.03 OAuth | MCP modern protejat prin OAuth | Java/Spring AI |
| 05.04 Context explicit | Argumente allowlist, URI-uri de resurse, mânere cu expirare | Python comun |
| 05.05 Rutare | Rutare la nivel de aplicație; îndrumări pentru antet | Python comun; fără gateway de antet executabil |
| 05.06 Generare directă | API-ul furnizorului direct, bugete, tratarea erorilor | Python comun |
| 05.07 Scalare | Replici și starea aplicației | Conceptual; fără exemplu executabil de distribuire round-robin |
| 05.08 Securitate | Autorizare per operație | Linkuri și îndrumări Python |
| 05.09 Căutare web | Instrumente susținute de furnizori | Python |
| 05.10 Streaming în timp real | Progres limitat/anulare | Python partajat; fără exemplu executabil de abonare |
| 05.11 Căutare în timp real | Interogări adaptate contextului | Python partajat |
| 05.12 Entra | Identitate și autorizare | Îndrumări; limită cloud |
| 05.13 Integrarea agenților Foundry | Punte MCP și izolarea furnizorilor | Python/notebook |
| 05.14 Ingineria contextului | Bugete de context și regăsire | Python partajat |
| 05.15 Transport personalizat | Coadă în proces care transportă mesaje MCP reale | Python |
| 05.16 Funcționalități ale protocolului | Descoperire, solicitare MRTR, progres, indicii de cache | Partajat în Python |
| 05.17 Agenți adversariali | Instrumente partajate, roluri de raționare opuse | Partajat în Python |
| 05.18 Agent găzduit | Descoperirea toolbox-ului, aprobări, căutare de instrumente | Python, C#; este necesar cloud-ul |
| 06 Comunitate | Proiectarea contribuțiilor și instrumente CSV cu limite | Python |
| 07 Adoptare timpurie; servere Microsoft | Compromisuri între scenarii și limitele/serviciilor gazdă | Scenarii Python și îndrumări conceptuale |
| 08 Bune practici; procese secundare pentru fiabilitate | Validare, reîncercări, idempotență, anulare | Python |
| 09 Indexul studiilor de caz | Tipare de producție și precauții | Conceptual |
| 09 Azure DevOps/YouTube | Automatizare externă și aprobare pentru scriere | Conceptual/extern |
| 09 API Management | Gateway API-instrument | Extern/îndrumări cloud |
| 09 Docs MCP, scenarii 1-3 | Regăsire, planuri de studiu, integrare în editor | Python și configurarea gazdei |
| 09 Publora | Publicare la distanță și autorizare | Îndrumări pentru servicii externe |
| 09 Agenți de călătorie | Orchestrarea agenților | Îndrumări pentru exemple externe |
| 10 Laboratorul 1 | Modele și gazde | Configurarea toolkit-ului |
| 10 Laboratorul 2 | Instrumente de browser și client de model | Python |
| 10 Laboratorul 3 | Server meteo și Inspector | Python |
| 10 Laboratorul 4 | GitHub autorizat/Automatizare VS Code | Python |
| 11.00 Introducere | Integrarea bazelor de date | Soluție comună Python pentru retail |
| 11.01 Arhitectură | Depozit/limitele furnizorilor | Soluție comună Python pentru retail |
| 11.02 Securitate | Autorizarea magazinului și multi-tenancy | Soluție comună Python pentru retail |
| 11.03 Configurare | Dependențe și servicii locale | Python, SQL, containere |
| 11.04 Bază de date | Schemă, securitate la nivel de rând, vectori | SQL |
| 11.05 Server MCP | Ciclu de viață modern și MRTR | Python |
| 11.06 Instrumente | Interogări retail cu limite | Python |
| 11.07 Căutare semantică | Limita embeddingului și regăsire | Python, PostgreSQL/pgvector |
| 11.08 Testare | Integrare de protocol și bază de date | Python |
| 11.09 VS Code | Configurarea gazdei locale | JSON |
| 11.10 Implementare | Limită la distanță protejată | Îndrumări; exemplul local folosește stdio |
| 11.11 Monitorizare | Jurnale și metrici ale aplicației | Python; jurnalizarea protocolului necesită migrare |
| 11.12 Bune practici | Autorizare, gestionarea erorilor, operațiuni | Soluție comună Python |
| 12 Instrumente; 12.01 Aplicația Copilot | Configurarea gazdei și aprobarea instrumentelor | Configurare și îndrumări |

## Analiza lacunelor

P1 reprezintă nucleul serverului/corectitudinea clientului și înlocuirea materialelor didactice eliminate.
P2 reprezintă extensii opționale, profunzime operațională și paritate suplimentară între limbaje.
P3 reprezintă materiale pedagogice suplimentare. Căile propuse nu sunt linkuri până când nu există.
O căutare în întregul depozit nu a găsit niciun `subscriptions/listen`,
`tasks/get`, `tasks/update`, `traceparent`, niciun exercițiu cu JSON Schema `2020-12` executabil explicit.
Suportul implicit în SDK nu este același lucru cu o lecție care exersează acea funcționalitate.

| concept | acoperit în prezent? (unde) | lacune | exemplu propus | modul țintă | limbaje | prioritate (P1/P2/P3) |
| --- | --- | --- | --- | --- | --- | --- |
| Cereri fără stare și handle-uri explicite | [03.17](../03-GettingStarted/17-stateless-core/README.md), adăugate în stratul 3 | Încheiat pentru trei limbaje; persistența distribuită nu intră în domeniu | Magazin de aplicație partajat, handle explicit pentru coș, doi ascultători, fără afinitate | 03 | Python, TypeScript, C# | P1 |
| Descoperire și selectarea versiunii | [03.17](../03-GettingStarted/17-stateless-core/README.md), adăugate în stratul 3 | Încheiat pentru trei limbaje; versiunile exacte Python sunt verificate în CI | Descoperire STDIO reală, erori pentru versiuni de deschidere nesuportate, recuperare HTTP, clienți SDK doar moderni | 03 | Python, TypeScript, C# | P1 |
| Solicitare MRTR | [03.18](../03-GettingStarted/18-multi-round-trip/README.md), adăugată în stratul 3 | Încheiat pentru trei limbaje; versiunile exacte Python sunt verificate în CI | Date de intrare nesensibile de la utilizator, acceptare/refuz/anulare, stare protejată, ecou exact și ID-uri noi | 03 | Python, TypeScript, C# | P1 |
| Înlocuirea Roots | [03.17](../03-GettingStarted/17-stateless-core/README.md), adăugată în stratul 3 | Încheiat pentru trei limbaje | Chei de document permise ca argumente obișnuite; fără căi arbitrare sau capabilitatea Roots | 03 | Python, TypeScript, C# | P1 |
| Înlocuirea Sampling | Clienți direcți ai furnizorului în 03.03; generare în 05.06; [notă despre înlocuire](../03-GettingStarted/14-sampling/README.md) | Încheiat prin reutilizare și linkuri noi către contextul/de intrare de la utilizator, între limbaje | Fără exemplu duplicat de payload Sampling; MRTR nu anulează deprecierea Sampling | 03 și 05 | Clienți Python, TypeScript, C existenți#, Java, Rust | P1 |
| Abonamente la modificări | Text explicativ în lecțiile despre/protocol și streaming | Fără flux opțional executabil, confirmare, etichetarea notificărilor sau curățarea la deconectare | `mcp-subscriptions` | 05 | Python, TypeScript, C# după verificarea sursei | P2 |
| Extensia Tasks | Text explicativ în lecțiile despre concepte de bază și migrare | Fără ciclu de viață executabil pentru sarcini durabile:/obținere/actualizare/anulare | `mcp-tasks` cu negocierea explicită a extensiei și erori terminale | 05 | Python, TypeScript, C# după verificarea sursei; lacuna extensiei clientului modern Java 2.2 a fost confirmată | P2 |
| Aplicații MCP | Server TypeScript executabil/gazdă în 03.15 | Python/C# paritate și matrice de gazde | Extinde lecția existentă, nu crea o altă copie TypeScript | 03.15 | Python, C# numai dacă API-urile SDK ale extensiei sunt verificate | P2 |
| Domeniul cache-ului și antetele de rutare | [03.17](../03-GettingStarted/17-stateless-core/README.md) gateway și verificări pe fir | Consecvența antetelor/indicii private cu TTL zero sunt acoperite; izolarea cache-ului la accesarea hit-urilor rămâne amânată | Fără implementare de cache sau afirmații despre reutilizarea cache-ului testată | 03/05 | Python, TypeScript, C# | P2 |
| OpenTelemetry și stderr | Jurnalizatoare stderr și text explicativ despre monitorizare | Fără exercițiu de propagare a contextului de trasare; aplicația retail încă emite jurnale de protocol depreciate | `mcp-observability`, explicit `_meta` context plus capturarea stderr | 05 | Python, TypeScript, C# după verificarea sursei | P2 |
| Consolidarea autorizării | Exemplu TypeScript CIMD și teste pentru emitent | Paritate suplimentară între limbaje; nu se poate presupune că serviciul extern de autentificare a fost testat | Extinde lecția de autentificare existentă, nu o duplica | 02 | Python, C# după verificarea suportului SDK pentru autentificare | P2 |
| JSON Schema 2020-12 complet | Scheme generate obișnuite | Fără demonstrație specifică pentru `$defs`/`$ref`/compunere și ieșire non-obiect | `mcp-json-schema` cu rezoluție de referințe doar locală și limite de validare | 05 | Python, TypeScript, C# după verificarea sursei | P2 |
| Înainte de/după migrare | Lecția protejată 01 despre ce s-a schimbat | Fără diferență de migrare executabilă, una lângă alta | Adaugă o diferență adnotată la lecția existentă după ce exemplele de înlocuire sunt validate | 01 | Mai întâi Python; nu reactiva recomandările vechi | P3 |

## Plan de verificare și dovezi

**Inventarierea a fost finalizată:** scanarea completă a fișierelor urmărite, manifestele SDK, harta subiectelor în engleză,
compararea cu specificația oficială și verificările de suport din notele de lansare.
**Dovezile de execuție pentru stratul 1:** sunt consemnate în
[Rezultatele stratului 1](#layer-1-outcomes-migration-pr). Eșantioanele pe care stratul 1 nu le-a
modificat nu au fost executate din nou, iar afirmațiile anterioare privind testele din depozit nu constituie dovezi
recente.

Inventarierea inițială a mediului a găsit doar un lansator Python din Windows Store, fără comenzile
Node/npm/Java/Maven/Rust disponibile în PATH și un lansator .NET fără niciun
SDK instalat. Încercarea de inventariere Python nu a pornit un proces Python și
a fost oprită; inventarierea finalizată a folosit PowerShell/în loc de .NET.
Încearcă furnizarea izolată a instrumentelor după eșecuri concrete din cauza lipsei lor, fără
a modifica setările comune ale mașinii. Nu atribui indisponibilitatea unui runtime
sandboxului și nu eticheta greșit exemplul drept LEGACY.

Pentru fiecare exemplu/nou modificat, consemnează: SDK-ul exact,/runtime-ul, comanda de compilare/și testare,
codul de ieșire, erorile de versiune/ale protocolului, metadatele cererii, `resultType`, indiciile de cache,
funcționalitățile expuse și rezultatul Inspector 2.17.0. Eșuează la avertismentele de depreciere.
Pentru HTTP brut, validează antetele obligatorii și absența stării de sesiune a protocolului.
Simulează limitele furnizorilor doar în teste; raportează separat verificările cu furnizori reali.
Curăță toate procesele pornite pentru verificare.

Execută validarea țintelor linkurilor locale și a fragmentelor în engleză și traduceri,
separând problemele traduse preexistente de regresii. Fișierele de traducere
nu pot fi reparate manual. Disponibilitatea linkurilor externe este o verificare de rețea
separată; o verificare grep doar sintactică a Markdown-ului nu verifică linkurile.
Nu afirma că nu există linkuri defecte cât timp vreo categorie rămâne neverificată sau eșuează.

## Rezultatele stratului 1 (PR de migrare)

Data: 2026-12-04. Ramură `leestott-migrate-samples-mcp-2026-07-28`.

### Modificări efectuate

| Cale | Modificare | Motiv |
| --- | --- | --- |
| `11-MCPServerHandsOnLabs/solution/server.py` | `sales_summary` jurnale `sales_summary row_count=<n>` prin Python `logging` (stderr) în loc de `ctx.session.send_log_message` | Capabilitatea Logging a protocolului este depreciată din 2026-07-28; funcția ajutătoare a SDK-ului a generat `MCPDeprecationWarning` (4 avertismente în execuția de referință) |
| `11-MCPServerHandsOnLabs/solution/tests/stdio_server.py` | Apelurile `logging.basicConfig(level=logging.INFO)` din punctul de intrare al serverului de test | Fac vizibilă linia stderr în testul de protocol |
| `11-MCPServerHandsOnLabs/solution/tests/test_stdio.py` | `wire` fixture-ul captează stderr; `test_wire_mrtr_and_stderr_logging` verifică absența `notifications/message` chiar și cu `io.modelcontextprotocol/logLevel: info`, verifică linia stderr și verifică dacă reîncercarea nu trimite nicio notificare de jurnal | Înlocuiește verificarea care presupunea sosirea unei notificări de jurnal a protocolului |
| `11-MCPServerHandsOnLabs/{README.md,01-Architecture,05-MCP-Server,08-Testing,11-Monitoring}/README.md` | Textul lecției spune acum că jurnalele operatorilor se trimit la stderr și că nu se emit notificări de jurnal ale protocolului; `08-Testing` afișează o comandă `-W error` pytest | Menține lecțiile în engleză consecvente cu codul |
| `11-MCPServerHandsOnLabs/solution/VALIDATION.md` | Rânduri actualizate plus o subsecțiune „revalidare 2026-12-04” | Consemnează abaterea și dovezile |
| `03-GettingStarted/05-stdio-server/solution/typescript/package.json` | `description` indică 2026-07-28 (era 2025-11-25) | Etichetă învechită; codul folosea deja `serveStdio` cu `legacy: "reject"` |
| `changelog.md` | Noua intrare „4 decembrie 2026” | Convenție a depozitului pentru modificări semnificative |

### Actualizări ale versiunilor SDK

Niciuna. Fiecare manifest corespunde deja versiunilor țintă din AGENTS.md (Python `mcp`
2.3.0, TypeScript 2.4.0 cu adaptor Node 2.1.2, C# 2.4.0 pe net10.0, SDK Java
2.2.0 cu Spring AI 2.1.0, `rmcp` 3.12.1, Inspector 2.17.0). Pragurile minime de suport din
tabelul SDK de mai sus sunt raportate separat și nimic nu a fost retrogradat.

### Puncte de intrare verificate (revizuire statică, nu sunt necesare modificări)

| Domeniu | Dovezi | Rezultat |
| --- | --- | --- |
| TypeScript/Clienții JavaScript | `versionNegotiation` fixați la 2026-07-28 | Modern; nicio modificare |
| TypeScript/Serverele stdio JavaScript | `serveStdio(..., { legacy: "reject" })` | Modern; nicio modificare |
| TypeScript/Serverele HTTP JavaScript | `createMcpHandler` transport per cerere | Modern; nicio modificare |
| C# | Fiecare client setează `McpClientOptions { ProtocolVersion = "2026-07-28" }`; serverele HTTP folosesc `WithHttpTransport(o => o.Stateless = true)` | Modern; nicio modificare |
| Java | Fiecare import este `io.modelcontextprotocol.modern.*`; serverele Spring AI selectează `MODERN` | Modern; nicio modificare |
| Servere stdio Rust (`01-first-server/solution/rust`, `samples/rust`) | Apelează `.serve(stdio())` dar suprascriu `supported_protocol_versions()` cu `[V_2026_07_28]` doar. În rmcp 3.12.1, `serve_server_with_ct_inner` răspunsurile `server/discover`, acceptă prima cerere cu `_meta`inline completă și resping `initialize` deoarece `negotiate_protocol_version` nu găsește nicio versiune cu handshake. Avertismentul inventarului privind `serve()` se aplică părții clientului. | Modern conform examinării sursei; **NEVERIFICAT prin execuție** (nu a fost furnizat niciun toolchain Rust; niciun fișier Rust nu a fost modificat) |
| Python `docs_client.py` | Valoarea implicită este `PROTOCOL_VERSION` cu un real `send_discover`; `--legacy-server` este opțional pentru un punct final extern explicit, afișează o notificare în stderr și este respins pentru demonstrația inclusă | Opțiune intenționată de compatibilitate; nicio modificare |
| Python `ClientSession(*streams)` în `05-AdvancedTopics/samples/queue_transport.py` | Rulat cu `python -W error`: descoperirea listează 2026-07-28, `tools/list` și `tools/call` reușesc, cod de ieșire 0 | Modern; nicio modificare |
| Orfan `client_example_rust.rs`, folderele de eșantionare lesson-14 | Neatinse | Aparțin stratului de eliminare |

### Dovezi de validare

Mediile de execuție gazdă au fost furnizate într-un folder de sesiune izolat; niciun
mediu partajat nu a fost modificat. Python 3.13.17 (pachetul NuGet oficial), Node 26.14.0
(SHA-256 verificat față de cel oficial `SHASUMS256.txt`) și npm 11.21.3.

| Verificare | Comandă (din directorul specificat) | Rezultat |
| --- | --- | --- |
| Starea inițială Labs înainte de remediere | `pytest -q -W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning` în `11-MCPServerHandsOnLabs/solution` | 39 reușite, 1 omis, 4 `MCPDeprecationWarning` din `server.py:99` |
| Filtrul detectează codul vechi | Aceeași comandă cu cel vechi `server.py` restaurat | 4 eșecuri |
| Labs după remediere | Aceeași comandă | 39 reușite, 1 omis, fără avertismente (rularea finală 2026-12-04 16:42 UTC) |
| Instalarea și compilarea Labs (`.github/samples.json`) | `pip check`; `python -m compileall -q .` | Fără cerințe defectuoase; cod de ieșire 0 |
| Compilarea stdio TypeScript | `npm ci` apoi `npm run build` în `03-GettingStarted/05-stdio-server/solution/typescript` | Cod de ieșire 0 |
| Protocolul stdio TypeScript | JSON-RPC brut prin stdio | `server/discover` returnează `resultType: "complete"` cu `supportedVersions: ["2026-07-28"]`; `tools/list` și `tools/call` reușesc; `ping` și `initialize` returnează -32601; stdout conține exclusiv JSON-RPC |
| Inspector stdio TypeScript | CLI Inspector 2.17.0, `--protocol-era modern`, `tools/list` și `tools/call` | Reușește |
| Exemplu de transport Queue | `python -W error queue_transport.py` în `05-AdvancedTopics/samples` | Cod de ieșire 0 |
| Lint Markdown | `markdownlint-cli2` pentru cele 7 fișiere Markdown modificate, comparativ cu baza | 351 constatări înainte și după; nicio constatare nouă (toate preexistente, în principal MD013/MD022/MD032 în intrările vechi `changelog.md` intrări) |
| Linkuri locale și fragmente | Script pentru cele 7 fișiere Markdown modificate | 80 de linkuri locale verificate, 0 lipsă, 0 fragmente incorecte |

### Elemente NEVERIFICATE și blocaje

- **Teste pentru baza de date Labs.** Un test este omis deoarece `TEST_DATABASE_URL` nu este setat. Nu era disponibil PostgreSQL activ/sau pgvector.
- **Fixare locală `httpx2` de versiune.** `requirements-test.txt` fixează versiunea 2.17.0; singurul index accesibil (este un proxy Microsoft învechit pentru pachete) care ajunge cel mult la versiunea 2.16.2 și `files.pythonhosted.org` eșuează la negocierea TLS de la această gazdă. Suita locală Labs a fost rulată cu versiunea 2.16.2. Nu au fost folosite opțiuni de ocolire TLS și nici instalări globale. **Actualizare CI din amonte raportată de coordonator:** [jobul Labs Linux din stratul 1](https://github.com/microsoft/mcp-for-beginners/actions/runs/47380283122/job/145206990877) a instalat versiunea exactă `mcp==2.3.0` și `httpx2==2.17.0`; `python -m pytest -q` a returnat `39 passed, 1 skipped in 3.00s` la `2026-12-04T16:51:34.6614726Z`. Astfel se rezolvă executarea offline în CI a suitei Labs cu versiunea exactă fixată, nu limitarea oglinzii locale.
- **Inspector pentru serverul Labs.** Nu a fost rulat din nou pentru această modificare; rularea anterioară înregistrată este în `VALIDATION.md`. Testul protocolului stdio verifică același comportament.
- **Modul web al Inspectorului.** Inspector 2.17.0 folosește implicit protocolul din era veche, așadar rulările CLI ad-hoc către servere care acceptă doar versiuni moderne sunt respinse dacă nu `--protocol-era modern` este transmis. Scripturile și fișierele README existente `npm run inspector` nu au fost modificate; utilizatorii selectează era modernă în interfață. Înregistrat doar ca observație.
- **Fixarea versiunii stdio TypeScript.** `serveStdio` fixează conexiunea la versiunea primei cereri. O `protocolVersion` ca primă cerere returnează -32022, însă o versiune diferită după o primă cerere validă nu este respinsă. Acest comportament corespunde notei de migrare TypeScript SDK 2.4.0 și nu reprezintă un defect al exemplului.
- **Nerulat în stratul 1:** eșantioanele Java, C# și Rust (nu au fost furnizate JDK/Maven, .NET SDK sau lanțul de instrumente Rust, iar niciunul dintre aceste coduri nu a fost modificat), plus suitele de eșantioane pe care stratul 1 nu le-a atins. Nu interpretați acest lucru drept lacune de suport sau stare LEGACY.
- **Linia de bază a linkurilor din depozit (raportată de coordonator).** Au fost examinate 8.375 de fișiere Markdown urmărite și 36.470 de ținte locale candidate, filtrându-se 56 de rezultate fals pozitive din codul inline. Ținte locale lipsă: engleză 0, traduceri generate 2.413 (de exemplu `translations/ar/01-CoreConcepts/README.md:71` la `./mcp-2026-07-28-release-candidate.md`, iar `translations/ar/02-Security/README.md:492` la `./mcp-security-best-practices-2025.md`). Acestea sunt anterioare acestei lucrări și nu pot fi editate manual. Linkurile HTTP externe (54.630 de apariții) și 973 de linkuri cu fragmente nu au fost verificate, deci nu se afirmă că „nu există linkuri defecte” la nivelul întregului depozit.

### Excepții clasificate pentru grep

În mod intenționat, nu se produce un grep cu zero rezultate literale. Rezultatele rămase în afara
lecției de migrare protejate sunt:

- Afirmații negative care indică absența lui `Mcp-Session-Id` : `03-GettingStarted/tests/*`, `02-Security/samples/cimd-dcr-auth/test/server.test.ts`, `05-AdvancedTopics/tests/test_advanced.py`, `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/.../test_protocol.py`, `09-CaseStudy/docs-mcp/.../test_scenarios.py`, precum și testele Java și Rust.
- `05-AdvancedTopics/tests/test_advanced.py:195`, care afirmă că `ping` și `logging/setLevel` sunt respinse.
- Text istoric sau explicativ `2025-11-25` în `01-CoreConcepts/mcp-2026-07-28.md`, `01-CoreConcepts/README.md`, `08-BestPractices/README.md`, `changelog.md`, `AUDIT_REPORT.md` și `05-AdvancedTopics/mcp-foundry-toolbox/README.md`.
- Lesson-14 `sampling_callback` și `03-GettingStarted/tests/python/test_sampling.py` erau prezente în stratul 1; ambele sunt eliminate în stratul 2.
- Tot `translations/` conținutul, care este regenerat, nu editat.

### Fișierele în engleză care necesită regenerarea traducerilor

Se traduce doar Markdown. `translations/` nu a fost modificat.

- `11-MCPServerHandsOnLabs/README.md`
- `11-MCPServerHandsOnLabs/01-Architecture/README.md`
- `11-MCPServerHandsOnLabs/05-MCP-Server/README.md`
- `11-MCPServerHandsOnLabs/08-Testing/README.md`
- `11-MCPServerHandsOnLabs/11-Monitoring/README.md`
- `11-MCPServerHandsOnLabs/solution/VALIDATION.md`
- `changelog.md`

Modificările non-Markdown (`server.py`, `tests/stdio_server.py`, `tests/test_stdio.py`,
`package.json`) și acest raport de lucru nu necesită regenerare.

## Rezultatele stratului 2 (PR de eliminare)

Data: 2026-12-04. Ramura `leestott-mcp-invalid-sample-removals`.
Baza: `leestott-migrate-samples-mcp-2026-07-28` la
`1b97fd49ed6dfffbc6413ac81d1bd95d509f9261`.

Registrul [eliminărilor](#removal-ledger) înregistrează fiecare ștergere efectivă și înlocuitorul ei
. Fără actualizare SDK, eșantion nou în programa de curs sau modificare manuală a traducerilor.

### Dovezi de validare pentru eliminări

Mediu local: CPython 3.13.17 izolat; MCP 2.3.0, pytest 9.2.0,
PyJWT 2.15.1, python-dotenv 1.2.2, OpenAI **3.60.0**, și httpx2 **2.16.2**.
Versiunea furnizorului este un substitut de diagnostic, nu versiunea
OpenAI 3.61.0 fixată în depozit; consultați limitarea de mai jos. Niciun manifest nu a fost retrogradat.
Node 26.14.0 rulează direct lansatorul Inspector 2.17.0 din memoria cache, cu
`MCP_CATALOG_PATH` limitat la artefactele sesiunii, nu la directorul personal al utilizatorului.
Toate comenzile de mai jos sunt rulate din rădăcina depozitului, dacă nu se precizează altfel.

| Verificare | Comandă sau dovezi | Rezultat |
| --- | --- | --- |
| Continuarea țintită/regresii de autentificare | `python -m pytest -q -W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning 03-GettingStarted/tests/python/test_mrtr.py 03-GettingStarted/tests/python/test_auth.py --tb=short` | 11 reușite în 4,20 s; fără avertismente |
| Suita Python rămasă din Module 03 | Aceleași opțiuni de avertizare cu `03-GettingStarted/tests/python 03-GettingStarted/samples/python --tb=short` | 47 reușite în 39,72 s; stdio SDK real/HTTP, limita furnizorului direct simulată, fără avertismente |
| Colectare, dependențe, sintaxă | `python -m pytest -q --collect-only 03-GettingStarted/tests/python 03-GettingStarted/samples/python`; `python -m pip check`; `python -m compileall -q 03-GettingStarted` | 47 colectate; fără cerințe defectuoase; cod de ieșire 0 |
| Selectarea suitei și registrul | `python -m unittest discover -s .github/scripts -p "test_*.py" -v`; `python .github/scripts/samples_ci.py --full --report <session-artifact>` | 51 reușite; au fost selectate 30 de rădăcini de suite executabile; nicio rădăcină pentru eșantioanele retrase |
| Înlocuitorul MRTR actual existent | `python -W error 05-AdvancedTopics/samples/advanced_client.py` | Cod de ieșire 0; `Protocol: 2026-07-28 complete`, șapte instrumente, rezultate pentru resurse/prompt `beginner brief about weather`, trei observații |
| Inspector, dispozitiv de testare | `node $Inspector --cli --protocol-era modern --transport stdio --method tools/list $Python 03-GettingStarted/tests/python/mrtr_fixture.py`; repetat cu `--method tools/call --tool-name list_records` | Listează `record` și `list_records`; returnează o listă goală, `isError: false`; cod de ieșire 0 |
| Inspector, serverul MRTR rămas | Aceeași `tools/list` comandă cu `05-AdvancedTopics/samples/advanced_server.py` | Șapte instrumente actuale; cod de ieșire 0. Solicitarea interactivă a fost exercitată de testele clientului SDK/, nu de acest apel CLI |
| Toate linkurile locale și ancorele în engleză | Audit doar pentru citire `md_link_audit.py --english` din sesiunea stratului 1, cu raport JSON în această sesiune | 177 de fișiere Markdown în engleză, 1.696 de linkuri locale, 0 ținte lipsă, 0 fragmente incorecte; 1.061 de linkuri externe nu au fost preluate |
| Ținte locale pentru întregul depozit | Auditul PowerShell de referință inline al coordonatorului/, după pregătirea ștergerilor | 8.372 de fișiere Markdown, 36.370 de ținte locale candidate, zero ținte lipsă în engleză; 2.468 de ținte lipsă în traducerile generate |
| Fișiere protejate și ștergeri | `git diff --cached --exit-code` pentru traduceri, imagini traduse, lecția „ce s-a schimbat” și ambele lecții înlocuitoare din Module 05; verificări de existență în sistemul de fișiere pentru toate căile șterse | Conținutul protejat a rămas neschimbat; țintele șterse nu mai există |

Acoperire păstrată: rezultate intermediare `input_required` și rezultate finalizate, descoperire,
indicii despre cache, erori de versiune nesuportată, funcționalitate de solicitare lipsă,
stare/alterată sau expirată, argumente modificate, reutilizare cu instrumentul greșit, asociere autentificată
a subiectului, intrare/respinsă/anulată și reluare identică.
Reîncercările brute de autorizare folosesc acum ID-uri JSON-RPC noi. Afirmațiile negative existente
din protocol pentru antete eliminate/și metode rămân intacte.

### Limitări rămase pentru eliminări

- **Lintul Markdown nu este curat.** Rularea implicită a `markdownlint-cli2` pe cele zece fișiere Markdown
  modificate raportează 757 de constatări, față de 747 în baza stratului 1.
  Doar MD013 (lungimea liniei de 80 de coloane) apare pe liniile adăugate, în principal în
  tabelele obligatorii de inventar/și dovezi; nicio încălcare nouă a regulilor non-lungime.
  Depozitul recomandă lungimi rezonabile, nu o limită strictă. Formatarea existentă
  nu a fost rescrisă ca parte a acestui strat de eliminare.
- **Setul exact de dependențe locale: NEVERIFICAT.** Proxy-ul de pachete configurat
  oferă doar OpenAI până la versiunea 3.60.0, așadar instalarea cerinței neschimbate eșuează. PyPI direct eșuează la negocierea TLS către
  `openai==3.61.0` PyPI direct eșuează la negocierea TLS către
  `files.pythonhosted.org`. Rularea celor 47 de teste folosește OpenAI 3.60.0 pentru diagnostic;
  nu stabilește versiunea exactă fixată a furnizorului. Nu s-a folosit nicio suprascriere TLS nesigură,
  modificare a setărilor mașinii partajate sau modificare a versiunii fixate în depozit.
- **Traducerile generate trebuie regenerate.** Cele 2.468 de ținte locale lipsă
  includ baza de 2.413 ținte plus **55 de linkuri învechite noi**:
  `translations/<language>/03-GettingStarted/02-client/README.md` încă trimite la
  către `../../../../03-GettingStarted/02-client/client_example_rust.rs`.
  Sursa clientului în engleză indică acum soluția executabilă. Regenerați
  toate cele 55 de variante, în loc să le editați manual sau să păstrați un substitut de cod fictiv.
- **Domeniul linkurilor.** Auditul regex pentru întregul depozit nu preia cele 54.491 de
  linkuri externe candidate și nu validează cele 981 de fragmente candidate.
  Auditul separat în engleză validează fragmentele Markdown locale, nu toate
  ancorele traduse sau un site complet randat. Numerele candidaților diferă de
  cele din auditul inițial deoarece rezultatele fals pozitive din codul inline sunt filtrate mai devreme.
  Acestea sunt zero referințe locale englezești defecte, nu zero la nivelul întregului depozit.
- **Mediile de execuție ale eșantioanelor neschimbate.** Rust, Java și C# nu au fost executate local;
  nu este instalat niciun SDK corespunzător, iar sursa lor nu a fost modificată.
  Apelurile active către furnizor și autorizarea în cloud rămân **NEVERIFICATE** în lipsa
  acreditărilor. Noul dispozitiv de testare este destinat exclusiv testelor, nu este o lecție nouă care poate fi implementată.
- **Nu se pretinde în mod intenționat un rezultat literal de zero potriviri grep.** Cuvintele despre funcționalitățile eliminate
  apar în continuare în testele negative, în înregistrările istorice, în explicațiile despre depreciere,
  în lecția protejată despre ce s-a schimbat, în traducerile imuabile și în numele
  instrumentului Apps. Implementările active de eșantionare din lecția 14 au fost șterse; numele
  nu au fost ascunse pentru a obține artificial un număr zero de potriviri.

### Surse în engleză pentru regenerarea nivelului 2

Regenerați aceste surse în engleză în limbile generate enumerate
mai jos; nu editați manual fișierele traduse:

- `README.md`
- `study_guide.md`
- `changelog.md`
- `03-GettingStarted/README.md`
- `03-GettingStarted/02-client/README.md`
- `03-GettingStarted/10-advanced/README.md`
- `03-GettingStarted/14-sampling/README.md`
- `03-GettingStarted/15-mcp-apps/README.md`
- `03-GettingStarted/tests/python/README.md`

Reconciliați sau eliminați, prin fluxul de lucru pentru traduceri, copiile generate învechite ale acestor surse șterse:
prin fluxul de lucru pentru traduceri:

- `03-GettingStarted/14-sampling/code/python/README.md`
- `03-GettingStarted/14-sampling/solution/README.md`
- `03-GettingStarted/14-sampling/solution/python/README.md`

Acest raport de lucru și fișierul-fixtură non-Markdown/de configurare/și fișierele de test nu
necesită regenerarea traducerilor. Legăturile generate existente pot rămâne învechite
până la rularea fluxului de lucru; în acest PR nu se pretinde că au fost reparate.

### Solicitare de curățare a traducerilor: blocată

O solicitare ulterioară a cerut ștergerea traducerilor învechite. O verificare a căilor urmărite
a găsit **165 de fișiere traduse cu adevărat orfane**: cele trei căi README în engleză șterse
au fiecare copii în toate cele 55 de limbi generate.
Cele 55 de fișiere README traduse pentru rădăcina lecției 14 au acum o sursă în engleză (și anume
nota de înlocuire), la fel ca cele 55 de lecții pentru client care conțin legături Rust învechite
. Aceste 110 fișiere trebuie regenerate, nu șterse în întregime.

Fluxul de lucru documentat Co-op Translator nu este disponibil pe această ramură:
`.github/workflows/` conține doar `samples-ci.yml`. Lista fluxurilor de lucru active din depozit
nu include niciun flux de lucru pentru curățarea traducerilor. Prin urmare,/curățarea automată nu a putut fi efectuată.
Nu s-au făcut editări manuale ale fișierelor generate și nu s-a folosit o soluție alternativă prin script de ștergere.
Responsabilii depozitului trebuie să restabilească
procesul de traducere aprobat pentru a reconcilia cele 165 de fișiere orfane și
a regenera sursele afectate; acest PR nu pretinde că acest lucru s-a întâmplat.

## Rezultatele nivelului 3 (PR cu funcționalități)

Data: 2026-12-04. Eșantioanele noi folosesc fixările de versiuni existente pentru țintele depozitului, nu retrogradarea la versiunile minime de la prima compatibilitate. Nu sunt editate traduceri generate.
Nu sunt editate traduceri generate.

### Eșantion de bază fără stare

Adăugat [03.17](../03-GettingStarted/17-stateless-core/README.md) cu servere Python,
TypeScript și C# și clienți SDK. Două ascultătoare HTTP independente
partajează un depozit în memorie cu limite; o a treia ascultătoare redirecționează cererile în mod round-robin.
Acest lucru demonstrează gestionarea identificatorilor între ascultătoare, nu stocarea durabilă în procese separate.
Toate ascultătoarele sunt limitate la loopback. Datele de autentificare demonstrative publice nu sunt reale,
iar `clientInfo` nu furnizează niciodată proprietarul.

| Implementare | Noi fixări de versiune | Dovezi de compilare/și rulare | Inspector 2.17.0, STDIO modern |
| --- | --- | --- | --- |
| Python | mcp 2.3.0; uvicorn 0.54.0; httpx2 2.17.0 | Cinci teste au trecut cu Python 3.13.17, având `-W error`; versiunea locală httpx2 a fost 2.16.2, deci validarea HTTP cu fixarea exactă este **NEVERIFICATĂ** | `tools/list` și `tools/call create_basket` a trecut în același mediu de diagnosticare |
| TypeScript | client modular/server/core 2.4.0; node adapter 2.1.2; zod 4.6.7; TypeScript 6.0.3 | `npm run build`; cinci teste au trecut pe Node 26.14.0 | `tools/list` și `tools/call create_basket` a trecut |
| C# | ModelContextProtocol / AspNetCore 2.4.0; net10.0 | Compilarea cu SDK 10.0.404: zero avertismente/erori; cinci teste au trecut | `tools/list` și `tools/call create_basket` a trecut |

Comenzile sunt în README-ul fiecărei limbi. Driverul comun de teste, bazat pe biblioteca standard,
execută implementări SDK reale și înregistrează traficul HTTP real al clientului SDK.
Verifică descoperirea, metadatele la fiecare solicitare, rutarea corespunzătoare
antetele, `complete`, indicii private/pentru lista de instrumente cu TTL zero, ordonarea stabilă a instrumentelor,
versiunea nesuportată (`-32022`), metadatele lipsă (`-32602`), antetul denumit
nepotrivit (`-32020`), continuarea între replici, refuzul proprietarului incorect, cheile de document nepermise, adăugările idempotente și respingerea la limita HTTP locală.
și respingerea la limita HTTP locală.
Procese STDIO noi testează independent respingerea versiunii de deschidere.

Revizuirea a identificat o eroare în gateway-ul TypeScript, mascată de normalizarea antetelor din înregistratorul de teste.
Solicitările fragmentate directe au reprodus HTTP 500 înainte
de remediere. Gateway-ul elimină acum antetul de intrare `Transfer-Encoding` antet
împreună cu `Content-Length` înainte de a redirecționa corpul său tamponat folosind `fetch`.
Testul comun între replici trimite solicitări reale fragmentate de creare și continuare
direct prin toate cele trei gateway-uri, fără înregistrator.

Restaurarea fixării exacte Python a eșuat prin proxy-ul configurat, deoarece acesta se oprește
la httpx2 2.16.2. O reîncercare securizată către PyPI a găsit versiunea 2.17.0, dar negocierea TLS
cu files.pythonhosted.org a eșuat. Fixările nu au fost coborâte și verificarea TLS
nu a fost dezactivată. Ulterior, CI cu fixarea exactă a trecut, conform consemnării de mai jos. Jurnalele de oprire C ale Inspectorului# includ
anularea abonamentului automat; comenzile se încheie cu codul zero.
Acesta nu este un avertisment de depreciere și nici o lecție despre abonamente testată.

### Eșantion cu mai multe schimburi

Adăugat [03.18](../03-GettingStarted/18-multi-round-trip/README.md) în aceleași trei
limbi, cu aceleași fixări de SDK/și de execuție. Instrumentul doar pentru citire `preview_note` instrument
solicită o opțiune de stil care nu este sensibilă. Python/și TypeScript prezintă reîncercări explicite;
C# folosește handler-ul de intrare al SDK-ului. Toți clienții așteaptă o decizie.

| Implementare | Protejarea stării și gestionarea capabilităților | Dovezi de compilare/și rulare | Inspector 2.17.0 |
| --- | --- | --- | --- |
| Python | SDK `RequestStateSecurity`, cheie aleatorie, asocierea solicitării cu apelantul/TTL de zece minute; condiție explicită pentru capabilitatea formularului | Cinci teste au trecut cu `-W error`; httpx2 local 2.16.2 înseamnă că validarea exactă cu 2.17.0 este **NEVERIFICATĂ** | Descoperire STDIO modernă și `tools/list` a trecut |
| TypeScript | codec semnat SDK, cheie aleatorie, asocierea metodei cu apelantul/subiect al instrumentului verificat/TTL; SDK-ul verifică fiecare solicitare nouă de intrare | Compilarea a trecut; cinci teste au trecut | Descoperire STDIO modernă și `tools/list` a trecut |
| C# | Protecție a datelor temporară, cu durată limitată, asocierea apelantului cu/metoda/instrumentului/și subiectul; excepție explicită pentru capabilitate | Compilare: zero avertismente/erori; cinci teste au trecut | Descoperire STDIO modernă și `tools/list` a trecut |

Acoperirea include rezultate brute `input_required` și `complete` , lipsa capabilității/doar URL
, verificări ale capabilității la solicitarea din nou, acceptare/refuz/anulare, stil nevalid
, răspuns lipsă, stare modificată, expirare, apelant diferit/subiect, precum și
reluarea în siguranță a previzualizării doar pentru citire. Clienții SDK reali sunt testați prin
STDIO și HTTP, inclusiv refuzul/anularea/și o intrare nerecunoscută. Traficul HTTP înregistrat
demonstrează ID-uri noi pentru reîncercări, ecoul exact al stării, argumente nemodificate,
`inputResponses`, capabilități ale formularului, metadate și antete de rutare.
Rulările Inspectorului stabilesc doar descoperirea, **nu** finalizarea interactivă.

Python și C# resping lipsa capabilității formularului la fiecare apel de instrument. TypeScript
verifică o solicitare nouă de intrare; un rezultat complet după un răspuns existent nu
necesită o altă verificare a capabilității de intrare. Nicio limbă nu tratează integritatea stării ca
mecanism de aplicare a utilizării unice. Tokenurile TypeScript sunt semnate, nu criptate. Toate cheile
sunt locale procesului; nu se pretinde că au fost testate identitatea de producție, stocarea durabilă a valorilor nonce, serviciul de chei distribuit
sau un furnizor extern.

### Lacune rămase și limitele validării

- Implementarea P1 și paritatea în limbile principale sunt prezente. Execuția Python cu dependența exactă
  rămâne blocată de mediul local, nu de un deficit al SDK-ului;
  ulterior, CI Linux cu fixarea exactă a trecut pentru ambele eșantioane Python noi.
  CI Linux pentru nivelul 2 a instalat separat mcp 2.3.0 și a trecut 47 de teste comune
  ([rularea 47383895934](https://github.com/microsoft/mcp-for-beginners/actions/runs/47383895934));
  ceea ce nu constituie dovadă pentru aceste eșantioane noi sau pentru httpx2 2.17.0.
- Sunt amânate abonamentele P2, Tasks, propagarea OpenTelemetry,
  exercițiile avansate JSON Schema, izolarea rezultatelor din cache și limbile suplimentare pentru autentificarea Apps/și paritatea
  în Apps existente pentru TypeScript/Exemplele CIMD din C nu sunt duplicate.
  Limitarea extensiei clientului modern Java 2.2 rămâne lacuna privind notele de lansare stabilită separat;
  nu s-au dedus afirmații noi despre SDK-uri nesuportate.
- Ambele familii sunt înregistrate în mecanismul CI existent pentru eșantioane. Modificările driverului comun
  selectează toate cele șase eșantioane; testele specifice lecției selectează cele
  trei variante corespunzătoare limbilor. Suita selectorului trece 53 de teste.
- Toate cele opt fișiere README noi trec markdownlint-cli2 0.24.2 cu MD013 dezactivat,
  deoarece acest depozit nu impune o limită strictă de lungime a liniilor. Documentația dependențelor
  `node_modules` este exclusă.
- Țintele locale în limba engleză și fragmentele de titluri sunt verificate separat de
  URL-urile externe și traducerile generate. Auditul surselor pregătite a verificat
  185 de fișiere în engleză și 1.748 de legături locale: zero ținte lipsă și zero
  fragmente nevalide; cele 1.087 de legături externe nu au fost accesate. Disponibilitatea HTTP externă și
  repararea traducerilor generate rămân **NEVERIFICATE** aici; blocajul curățării nivelului 2
  se aplică în continuare. Nu se afirmă că întregul depozit nu conține legături defecte.
- Auditul repetat al tiparelor din fișierele urmărite găsește în continuare explicații istorice,
  teste negative, conținut de compatibilitate existent și traduceri generate.
  Serverele noi nu implementează operațiuni eliminate; aserțiunile de absență din
  driverul comun sunt intenționate. Inventarul istoric nu este șters pentru a
  obține artificial un rezultat literal de zero potriviri.

### Urmărire de securitate

Triajul problemelor deschise nu a găsit nicio problemă deschisă obișnuită care să semnaleze un defect de securitate.
Alertele Dependabot 1599/și 1601 identifică probleme `python-dotenv==1.2.1` în clientul de modele Python
și soluțiile de autentificare cu domeniu de aplicare. Un commit separat fixează ambele la 1.2.2,
prima versiune corectată pentru
[GHSA-mf9w-mj56-hr94 / CVE-2026-28684](https://github.com/advisories/GHSA-mf9w-mj56-hr94).
Cele șase teste specifice pentru clientul de modele/și autentificare au trecut cu avertismentele tratate ca erori.
Aceste eșantioane încarcă fișiere dotenv; nu s-au găsit indicii privind utilizarea API-urilor de rescriere afectate din aviz,
așadar nu se afirmă că eșantioanele pot fi exploatate.

Verificările live GitHub raportează că 1599/și 1601 rămân deschise până când această remediere ajunge în ramura implicită
și este reanalizată. Alertele 1602/și 1603 sunt acum remediate după ce eliminarea din lecția 14
a ajuns în main; 1310 era deja remediată. Nicio alertă nu a fost închisă manual.

Restaurarea finală npm a scos la iveală și două probleme de securitate tranzitive `cross-spawn` în
ambele fișiere de blocare TypeScript noi: una critică
[GHSA-ghv9-86vm-4v8m](https://github.com/advisories/GHSA-ghv9-86vm-4v8m)
și una cu severitate ridicată [GHSA-m6qr-m48x-3xhh](https://github.com/advisories/GHSA-m6qr-m48x-3xhh).
Ambele afectează versiunea rezolvată 7.0.6 și sunt remediate în 7.1.0. Clienții eșantionului
lansează executabile fixate, în loc să accepte comenzi arbitrare; constatarea privind dependența
nu afirmă că a fost demonstrată exploatarea eșantionului.

Oglinda npm configurată nu conține versiunea 7.1.0, iar TLS direct către registrul npm a eșuat.
Urmând convenția existentă din lecția 3.05, ambele manifesturi noi suprascriu acum
`cross-spawn` cu arhiva versiunii 7.1.0 din amonte, la commitul imuabil
`515dc55a97592a3d96745b8ed47d084baff00f1f`. Eticheta de lansare adnotată a fost verificată
prin GitHub; semnătura GPG a etichetei nu a fost verificată. npm a generat intrările din fișierul de blocare și
valorile de integritate SHA-512, iar `npm ci` a verificat arhiva. `npm ls cross-spawn`
raportează doar versiunea 7.1.0 în fiecare eșantion. Ambele compilări și toate cele zece teste TypeScript
au trecut din nou. Fixările SDK MCP sunt neschimbate.

O solicitare ulterioară `npm audit --json` a eșuat cu HTTP 429 la proxy-ul de audit configurat
Limita de rată a făcut ca auditul duplicat al celui de-al doilea eșantion să nu fie încercat.
Prin urmare, un audit npm complet și nou este **NEVERIFICAT**, și nu se pretinde că nu există vulnerabilități;
intervalele celor două avize specifice și versiunea corectată din amonte au fost
verificate independent cu GitHub.

### Dovezi CI după deschiderea PR-ului cu funcționalități

[Rularea 47389520063](https://github.com/microsoft/mcp-for-beginners/actions/runs/47389520063)
s-a încheiat cu succes la revizia `271314b463f09e460101b68ab10130c1373491f5`,
dinaintea remedierii separate pentru cross-spawn. Toate cele șase lucrări noi pentru eșantioane au trecut.
Lucrarea Python fără stare `145239511138` a instalat `httpx2==2.17.0` și a trecut
cinci teste în 5,978 s; lucrarea MRTR `145239511018` a instalat aceeași fixare exactă și
a trecut cinci teste în 9,536 s. Acest lucru confirmă execuția cu fixarea exactă pentru aceste surse Python
neschimbate, fără a ascunde limitarea oglinzii locale.
Lucrarea Python comună `145239515462` a instalat dotenv 1.2.2 și a trecut 47 de teste.
Modificările ulterioare exclusiv pentru dependențe TypeScript au fost recompilate și retestate
local; această rulare CI anterioară nu constituie dovadă pentru fișierele de blocare finale.

### Surse în engleză pentru regenerarea nivelului 3

- `README.md`
- `03-GettingStarted/README.md`
- `03-GettingStarted/14-sampling/README.md`
- `03-GettingStarted/17-stateless-core/README.md`
- `03-GettingStarted/17-stateless-core/solution/python/README.md`
- `03-GettingStarted/17-stateless-core/solution/typescript/README.md`
- `03-GettingStarted/17-stateless-core/solution/dotnet/README.md`
- `03-GettingStarted/18-multi-round-trip/README.md`
- `03-GettingStarted/18-multi-round-trip/solution/python/README.md`
- `03-GettingStarted/18-multi-round-trip/solution/typescript/README.md`
- `03-GettingStarted/18-multi-round-trip/solution/dotnet/README.md`
- `study_guide.md`
- `changelog.md`

Raportul de lucru și codul/configurația/fișierele de testare nu necesită traducere.
Stratul de eliminare a fost deja integrat prin PR 1353; PR-ul pentru funcționalitate vizează main
fără rebase și fără a include din nou acele ștergeri.

## Separarea PR-urilor și regenerarea traducerilor

1. `chore(samples): migrate to MCP spec 2026-07-28`: acest inventar, migrările reziduale
   migrări, teste dependente/documentație și dovezi reale de validare.
2. `chore(content): remove samples invalid under MCP 2026-07-28`: eliminările din domeniul aprobat
   note de înlocuire, linkuri și înregistrări în suite; enumerați motivele.
3. `feat(samples): add MCP 2026-07-28 samples`: mai întâi eșantioanele P1, un commit pentru fiecare
   eșantion nou, paritate executabilă între limbaje, apoi P2 doar acolo unde este acceptat și verificat.

Fiecare PR trebuie să includă tabelele relevante, modificările efective ale versiunilor (inclusiv
„niciuna” dacă versiunile fixate corespund deja), dovezi de execuție, lacune nerezolvate și
fișierele exacte în engleză care necesită regenerarea traducerilor.
PR-urile ulterioare depind de stratul precedent; nu integrați conținut nou înainte ca
stratul de eliminare să fie revizuit. Nu integrați automat niciun PR.

Lista efectivă a surselor în engleză din stratul 1 se află la
[Rezultatele stratului 1](#english-files-needing-translation-regeneration); lista stratului 2 se află la
Lista stratului 2 se află la [Rezultatele stratului 2](#english-sources-for-layer-2-regeneration).
Stratul 3 trebuie să adauge propria sa `git diff --name-only` listă. Limbile generate corespunzătoare sunt:
ar, bg, bn, cs, da, de, el, en, es, et, fa, fi, fr, he, hi, hr,
hu, id, it, ja, km, kn, ko, lt, ml, mr, ms, my, ne, nl, no, pa, pcm, pl, pt-BR,
pt-PT, ro, ru, sk, sl, sr, sv, sw, ta, te, th, tl, tr, uk, ur, vi, zh-CN,
zh-HK, zh-MO, zh-TW.

Este posibil să fie necesară regenerarea și pentru migrările în engleză anterioare acestui instantaneu:
2.896 de traduceri corespunzătoare conțin încă terminologie de protocol. Acest număr este
un indicator de inventar, nu o dovadă că toate acele traduceri sunt incorecte.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->