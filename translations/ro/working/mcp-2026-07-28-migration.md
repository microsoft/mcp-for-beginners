# Inventarul migrării MCP 2026-07-28

Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Data inventarului:** 2026-12-04.
**Referință de bază:** `752147d06c4577ba597d187625e29159ffa7b783`.
**Stare:** inventar cu migrare la nivelul 1, eliminare la nivelul 2 și rezultate ale exemplelor la nivelul 3;
nu este un certificat de finalizare la nivelul întregului depozit.
Rezultatele (migrării) de nivel 1 sunt consemnate în
[Rezultatele nivelului 1](#layer-1-outcomes-migration-pr). Ștergerile efective sunt consemnate
în [registrul eliminărilor](#removal-ledger) iar
[rezultatele nivelului 2](#layer-2-outcomes-removal-pr). Exemplele noi executabile și
lacunele rămase sunt consemnate în [rezultatele nivelului 3](#layer-3-outcomes-feature-pr).

## Domeniu și metodă

Înainte de editarea oricărui fișier din depozit, au fost enumerate toate cele 13.887 de căi urmărite.
Fișierele text, inclusiv fiecare traducere urmărită, au fost căutate pentru tiparele asociate cu
versiunea, ciclul de viață, Roots, Sampling, Logging, transportul, Tasks și progresul.
Manifestele dependențelor au fost inventariate separat, fără a depinde de rezultatele căutării cuvintelor-cheie.
Inventarul a identificat 77 de manifeste, 160 de lecții în limba engleză/fișiere README sau module cu exemple
Markdown, 156 de fișiere în limba engleză care corespund unor termeni de protocol vechi sau noi și
2.896 de fișiere traduse corespunzătoare în 55 de directoare lingvistice.
Acestea sunt numărători de fișiere, nu numărători ale exemplelor defecte.

Căutările au inclus `2025-11-25`, `protocolVersion`, `MCP-Protocol-Version`,
`initialize`, `notifications/initialized`, `Mcp-Session-Id`, magazine de sesiuni,
rutare persistentă, `roots/list`, `list_roots`, `listRoots`, apeluri inverse Roots/de modificare,
notificări, `sampling/createMessage`, `create_message`, `createMessage`,
`sampling_callback`, `logging/setLevel`, `set_logging_level`,
`ctx.log/debug/info/warning/error`, `send_log_message`, `notifications/message`,
`ping`, `send_ping`, abonamente la resurse, `Last-Event-ID`, `tasks/result`,
`tasks/list`, `-32002`și progres de la client la server.
Setul de extensii a inclus și notebook-uri, scripturi, manifeste și fișiere de blocare.

Majoritatea exemplelor au fost deja portate în modificări anterioare. Un cuvânt găsit nu este
o dovadă a unui comportament vechi pe fir. De exemplu, testele negative verifică faptul că un antet eliminat
lipsește; lecția Apps are un instrument obișnuit numit `ping`; iar Java
folosește `initialize` pentru un generator de chei. Niciunul nu este un semnal de menținere a conexiunii la nivel de protocol.

## Surse cu autoritate și diferențe față de solicitare

Consultați înainte de a clasifica exemplele:

- [Jurnalul final al modificărilor](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
- [Registrul funcționalităților depreciate](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
- [Articolul de blog despre versiunea-candidat](https://blog.modelcontextprotocol.io/posts/2026-07-28-release-candidate/)
- [Funcționalități depreciate din SDK-ul Python](https://py.sdk.modelcontextprotocol.io/deprecated/)
- [Lecția de migrare existentă](../01-CoreConcepts/mcp-2026-07-28.md)
- [Regulile finale de versionare](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)
- [Regulile finale MRTR](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr)
- [Extensia Tasks](https://modelcontextprotocol.io/extensions/tasks)

| Grupul de funcționalități solicitat | Starea verificată și consecința asupra implementării |
| --- | --- |
| Handshake, antetul sesiunii de protocol, semnalul de menținere a conexiunii la nivel de protocol | Eliminate din nucleul modern; păstrați testele negative și documentația intenționată privind compatibilitatea, nu utilizarea activă recomandată. |
| Capabilități Roots, Sampling, Logging | Depreciate, nu eliminate; cea mai timpurie eliminare eligibilă este o revizie din 2027-07-28 sau ulterioară. Nu le introduceți în exemple noi. |
| Înlocuirea Sampling | Registrul normativ recomandă API-urile directe ale furnizorilor. MRTR modifică livrarea încărcăturii Sampling, care rămâne depreciată; nu transformă Sampling într-o funcționalitate activă și nedepreciată. Preferați exemplele existente cu furnizori direcți. |
| Elicitation | Folosiți MRTR. Valorile finale `inputRequests` conțin `method` și `params`; nu copiați structura învechită din `type`/`schema` articolul de blog RC. |
| Înlocuirea Roots | Folosiți argumente explicite ale instrumentelor, URI-uri de resurse sau configurația serverului. O solicitare Roots încorporată este compatibilitate, nu proiectarea nouă preferată. |
| Metadatele solicitării | Versiunea protocolului și capabilitățile clientului sunt obligatorii; identitatea clientului este RECOMANDATĂ, nu OBLIGATORIE. Includeți identitatea în aceste exemple. Aceasta nu este autentificare. |
| Descoperire și rutare HTTP | Implementați descoperirea; reflectați metoda și versiunea protocolului în antetele HTTP. `Mcp-Name` se aplică operațiunilor cu nume, nu fără discriminare fiecărui RPC. |
| Rezultate și indicii de cache | Rezultatele obișnuite ale nucleului folosesc `complete`; MRTR folosește `input_required`. Rezultatele de descoperire finalizate și stocabile în cache/de listare/și de citire necesită `ttlMs` și `cacheScope`; nu toate rezultatele pot fi stocate în cache. |
| Tasks | Extensia introduce `resultType: "task"`. Păstrați-l în loc să forțați fiecare răspuns să fie `complete`obțineți/actualizați/anulați; operațiunile de rezultat pentru lista eliminată/nu sunt înlocuitori. |
| Notificări și streaming | Folosiți abonamente POST cu răspunsuri pentru modificări, numai dacă s-au activat. Progresul este de la server la client și are domeniul de aplicare al solicitării. Nu există GET independent sau reluarea redării evenimentelor/după întrerupere. |
| Jurnale | Preferați înregistrarea în jurnal specifică limbajului către stderr și OpenTelemetry. Înregistrarea în jurnal de protocol per solicitare rămâne un comportament depreciat de compatibilitate, nu un exemplu nou de observabilitate. |
| Autorizare și scheme | Validați emitentul dacă este prezent înainte de valorificarea codului; asociați acreditările cu emitentul; preferați CIMD/în locul preînregistrării DCR. Folosiți suport real pentru JSON Schema 2020-12, inclusiv referințe locale și validare cu limite. |
| Audit literal al potrivirilor zero | Incompatibil cu traducerile păstrate, raportul istoric de migrare obligatoriu/cu notele explicative, testele negative și încărcăturile valide de compatibilitate încorporate. Raportați potrivirile brute și clasificați fiecare excepție; nu ștergeți teste utile și nu rescrieți istoricul pentru a obține artificial zero. |

Afirmația din registrul funcționalităților depreciate că nu au fost eliminate funcționalități *conform
politicii ciclului de viață* nu anulează eliminările incompatibile din jurnalul modificărilor.
Se aplică specificația finală, nu articolul istoric de blog despre versiunea-candidat.

## Suportul SDK

Notele de lansare au fost verificate, în loc să se deducă suportul protocolului dintr-o versiune majoră.
Pragul minim de suport și versiunea/fixată și testată în depozit sunt separate.
Păstrați versiunile-țintă actuale cerute de [AGENTS.md](../AGENTS.md), în loc să
retrogradați exemplele deja migrate la prima versiune cu suport.
Niciun exemplu nu este LEGACY doar pentru că lipsește un compilator local sau o oglindă de pachete.

| SDK | Primul suport stabil confirmat de notele de lansare | Ținta existentă în depozit | Observații |
| --- | --- | --- | --- |
| Python | [2.0.0](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.0.0) | 2.3.0 | Folosiți `MCPServer` și modern `Client`; inspectați traficul real de descoperire. |
| TypeScript/SDK modular JavaScript | [nucleul 2.0.0](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/%40modelcontextprotocol%2Fcore%402.0.0) și pachetele modulare corespunzătoare | 2.4.0; adaptor Node 2.1.2 | Adaptorul monolitic vechi/legacy nu este ținta. Pachetele au versiuni de adaptor independente. |
| C# | [2.0.0](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.0.0) | 2.4.0, net10.0 | Verificați descoperirea/negocierea per solicitare, nu doar referințele pachetelor. |
| Java | [2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0) | 2.2.0 | Folosiți `io.modelcontextprotocol.modern`. Notele de lansare spun explicit că extensiile moderne ale clientului nu sunt încă acceptate. |
| Spring AI | [versiunea 2.1.0 verificată cu suport](https://github.com/spring-projects/spring-ai/releases/tag/v2.1.0) | 2.1.0 | Explicit `MODERN` este prezent în configurațiile serverului. Cea mai timpurie versiune cu suport nu a fost stabilită independent. |
| Rust | [rmcp 3.0.0](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0) | 3.12.1 | `serve()` singur selectează în continuare ciclul de viață vechi; folosiți ciclul de viață explicit de descoperire. |
| Inspector | [2.17.0, versiunea stabilă actuală](https://github.com/modelcontextprotocol/inspector/releases/tag/2.17.0) | 2.17.0 | Lansarea include remedieri de securitate. Nu o înlocuiți cu o valoare implicită mai veche dintr-o oglindă. |

## Inventarul exemplelor și deciziile

Căile cu acolade enumeră directoare-surori, nu proiecte suplimentare neexaminate.
`ok` înseamnă că inventarul static nu a identificat utilizări interzise active; execuția
rămâne **NEVERIFICATĂ** până la consemnarea de mai jos. O versiune SDK compatibilă nu înseamnă
că fiecare extensie opțională este implementată. Manifestele de testare partajate moștenesc
SDK-ul exemplului pe care îl dețin; exemplele care folosesc doar SDK-uri cloud nu sunt SDK-uri de server MCP.

| fișier/director | lecție | limbaj/SDK | funcționalități utilizate | stare (eliminat/depreciat/ok) | SDK-ul acceptă 2026-07-28? (Da/Nu + versiune) | decizie (MIGREAZĂ / ELIMINĂ / LEGACY / PĂSTREAZĂ) |
| --- | --- | --- | --- | --- | --- | --- |
| `02-Security/samples/cimd-dcr-auth` | Securitate | SDK modular TypeScript | HTTP modern, CIMD, verificări de emitent, compatibilitate DCR explicită | ok | Da, 2.4.0 | PĂSTREAZĂ |
| `03-GettingStarted/01-first-server/solution/{dotnet,java,python,rust,typescript}` | Primul server | C#, Spring AI, Python, Rust, TypeScript | Descoperire, instrumente, stdio/HTTP, metadate | ok | Da, 2.4.0 / 2.1.0 cu Java 2.2.0 / 2.3.0 / 3.12.1 / 2.4.0 | PĂSTREAZĂ |
| `03-GettingStarted/02-client/solution/{dotnet,java,python,rust,server,typescript}` | Client | C#, Java, Python, Rust, TypeScript | Descoperire modernă și apeluri către calculator | ok | Da, 2.4.0 / 2.2.0 / 2.3.0 / 3.12.1 / 2.4.0 | PĂSTREAZĂ |
| `03-GettingStarted/02-client/client_example_{csharp.cs,java.java,python.py,typescript.ts}` | Listări de client | C#, Java, Python, TypeScript | Exemplele moderne de client acoperite de suite | ok | Da, versiunile sunt fixate de suita deținătoare | PĂSTREAZĂ |
| `03-GettingStarted/02-client/client_example_rust.rs` | Listare orfană de client | Rust | Legacy `serve()` și cale inexistentă către un calculator-soră | eliminat | Da, rmcp 3.12.1 acceptă înlocuitorul | ELIMINĂ: finalizat la nivelul 2; duplicat al soluției Rust executabile |
| `03-GettingStarted/03-llm-client/solution/{dotnet,java,python,rust,typescript}` | Client de model | C#, Java, Python, Rust, TypeScript | Integrare directă cu furnizorul și distribuirea apelurilor către instrumente | ok | Da, manifestele deținătorilor folosesc țintele actuale | PĂSTREAZĂ |
| `03-GettingStarted/04-vscode/solution` | VS Code | Configurația gazdei | Lansare calculator local | ok | Da, serverele moderne referite; suportul gazdei este separat | PĂSTREAZĂ |
| `03-GettingStarted/05-stdio-server/solution/{dotnet,python}` | Stdio | C#, Python | Transport local modern | ok | Da, 2.4.0 / 2.3.0 | PĂSTREAZĂ |
| `03-GettingStarted/05-stdio-server/solution/typescript` | Stdio | TypeScript | Server modular actual, dar descriere de pachet învechită | ok | Da, 2.4.0 | MIGREAZĂ: corectați eticheta specificației și verificați executabilul. **Finalizat la nivelul 1:** `package.json` descrierea indică acum 2026-07-28; compilarea, protocolul stdio brut și Inspector 2.17.0 au fost verificate (consultați rezultatele) |
| `03-GettingStarted/06-http-streaming/solution/{dotnet,python}` | HTTP cu streaming | C#, Python | Progres cu domeniul de aplicare al solicitării și apeluri fără stare | ok | Da, 2.4.0 / 2.3.0 | PĂSTREAZĂ |
| `03-GettingStarted/06-http-streaming/solution/java/{calculator-client,calculator-server}` | HTTP cu streaming | Java/Spring AI | Client modern, server MODERN, progres | ok | Da, 2.2.0 / Spring AI 2.1.0 | PĂSTREAZĂ |
| `03-GettingStarted/06-http-streaming/solution/rust/{calculator-httpclient,calculator-httpserver}` | HTTP cu streaming | Rust | Descoperire explicită, HTTP fără stare | ok | Da, 3.12.1 | PĂSTREAZĂ |
| `03-GettingStarted/07-aitk/solution` | Atribuire de set de instrumente | Listare Python | Instrument de calcul al rădăcinii pătrate | ok | Da, soluția Python 2.3.0 referită | PĂSTREAZĂ |
| `03-GettingStarted/10-advanced/code/{python,typescript}` | Server avansat | Python/TypeScript | Scheme și gestionare de nivel inferior a instrumentelor | ok | Da, 2.3.0 / 2.4.0 | PĂSTREAZĂ |
| `03-GettingStarted/11-simple-auth/code/basic/{python,typescript}` | Autentificare locală cu bearer | Python/TypeScript | Punct final modern protejat | ok | Da, 2.3.0 / 2.4.0 | PĂSTREAZĂ |
| `03-GettingStarted/11-simple-auth/code/jwt-lab/{python,typescript}` | Laborator JWT | Biblioteci JWT, fără SDK MCP | Exerciții de verificare a tokenurilor | ok | Da, prin exemplele de autentificare moderne însoțitoare; fără dependență MCP independentă | PĂSTREAZĂ |
| `03-GettingStarted/11-simple-auth/solution/{python,typescript}` | Autentificare cu domeniu de aplicare | Python/TypeScript | Tokenuri de acces JWT și instrumente moderne | ok | Da, 2.3.0 / 2.4.0 | PĂSTREAZĂ |
| `03-GettingStarted/14-sampling/code/python` | Solicitări de model controlate de client | Python | MRTR încorporează Sampling depreciat, apel invers al furnizorului, comparație cu LLM direct | depreciat | Da, 2.3.0; nu este o excepție pentru SDK fără suport | ELIMINĂ: finalizat la nivelul 2; înlocuitorii cu furnizor direct și elicitation sunt legați |
| `03-GettingStarted/14-sampling/solution/python` | Atribuirea descrierii produsului | Python | Aceeași sarcină Sampling depreciată prin MRTR | depreciat | Y, 2.3.0 | ELIMINARE: realizată în stratul 2; punctele utile de învățare sunt păstrate în nota de înlocuire |
| `03-GettingStarted/15-mcp-apps/{assignment/typescript/my-app,code/typescript/my-app,ext-apps/examples/basic-host}` | MCP Apps | TypeScript; ext-apps | Resurse UI, gazdă izolată, apeluri de instrumente ale aplicației | ok | Y, core 2.4.0; ext-apps 2.0.4 | PĂSTREAZĂ; distinge numele instrumentului aplicației de RPC-ul core eliminat |
| `03-GettingStarted/15-mcp-apps/code/typescript` | Lansatorul Apps | Înveliș npm | Lansarea proiectului copil | ok | Y prin manifestul copil | PĂSTREAZĂ |
| `03-GettingStarted/16-foundry-toolbox/python` | Foundry Toolbox | Python/SDK-ul furnizorului | Descoperirea Toolbox pentru un serviciu extern | ok | Y, MCP 2.3.0; serviciul activ nu a fost verificat | PĂSTREAZĂ |
| `03-GettingStarted/samples/{csharp,java/calculator,javascript,python,rust,typescript}` | Calculatoare | Toate cele șase limbaje principale | Instrumente, descoperire, transporturi moderne | ok | Y, versiunile fixate pentru ținta curentă | PĂSTREAZĂ |
| `03-GettingStarted/tests/{dotnet,javascript,python}` | Verificări comune | C#, Node, Python | Comportament modern pozitiv și aserțiuni negative pentru metodele eliminate | ok | Y, versiunile fixate de exemplul responsabil | MIGREAZĂ numai testele dependente de/mostrele eliminate; păstrează aserțiunile negative |
| `04-PracticalImplementation/samples/csharp/{src/AppHost,src/Calculator,src/ServiceDefaults,tests}` | Implementare practică | C#/Aspire | HTTP modern și valori implicite pentru servicii | ok | Y, MCP 2.4.0; proiectele de infrastructură nu au dependență de MCP | PĂSTREAZĂ |
| `04-PracticalImplementation/samples/java/containerapp` | Siguranța conținutului | Java/LangChain4j | Apeluri moderne de instrumente și furnizor extern de siguranță | ok | Y, client modern configurat; furnizorul necesită acreditări | PĂSTREAZĂ |
| `04-PracticalImplementation/samples/{javascript,typescript,python}` | Servere practice | JavaScript, TypeScript, Python | Instrumente moderne/resurse/prompturi | ok | Y, 2.4.0 / 2.3.0 | PĂSTREAZĂ |
| `04-PracticalImplementation/pagination` | Paginare | Python | Listare limitată și cursoare | ok | Y, suita Python comună 2.3.0 | PĂSTREAZĂ |
| `05-AdvancedTopics/samples` și cerințele din rădăcină | Suita avansată comună | Python | Mânere explicite, solicitări MRTR, progres, furnizor direct, transport cu coadă | ok | Y, 2.3.0 | PĂSTREAZĂ; extinde separat acoperirea limbajelor |
| `05-AdvancedTopics/mcp-root-contexts` | Context explicit | Suita Python comună | Argumente explicite/resurse și mânere autorizate, nu capabilitatea Roots | ok | Y, 2.3.0 | PĂSTREAZĂ: este deja o înlocuire utilă |
| `05-AdvancedTopics/mcp-sampling` | Generare directă prin furnizor | Suita Python comună | API-ul Responses al furnizorului, nu Sampling din protocol | ok | Y, 2.3.0 | PĂSTREAZĂ: înlocuirea recomandată de registry |
| `05-AdvancedTopics/mcp-oauth2-demo` | OAuth | Java/Spring AI | Server protejat MODERN | ok | Y, 2.2.0 / 2.1.0 | PĂSTREAZĂ |
| `05-AdvancedTopics/web-search-mcp` | Căutare pe web | Suita Python comună | Instrumente de căutare și apeluri directe către furnizor | ok | Y, 2.3.0 | PĂSTREAZĂ |
| `05-AdvancedTopics/mcp-foundry-agent-integration` | Integrarea agentului | Python/notebook | Punte MCP locală și limită cloud | ok | Y, versiunea comună fixată 2.3.0; serviciul activ nu a fost verificat | PĂSTREAZĂ |
| `05-AdvancedTopics/mcp-foundry-toolbox/{python,dotnet/Caller,dotnet/HostedAgent,dotnet/tests}` | Agent găzduit | SDK-uri pentru/agenți ai furnizorului | Aprobarea toolbox-ului extern și căutarea instrumentelor | ok | Fără SDK direct pentru serverul MCP; protocolul extern nu a fost verificat | PĂSTREAZĂ, menționând explicit rezervele privind versiunea serviciului |
| `06-CommunityContributions/samples/python` | Contribuție CSV | Python | Instrumente moderne și intrare CSV limitată | ok | Y, 2.3.0 | PĂSTREAZĂ |
| `07-LessonsfromEarlyAdoption/samples/python` | Scenarii de adoptare timpurie | Python | Instrumente moderne și teste izolate de furnizor | ok | Y, 2.3.0 | PĂSTREAZĂ |
| `08-BestPractices/samples/python` | Cele mai bune practici | Python | Validarea instrumentelor, comportament limitat, metadate moderne | ok | Y, 2.3.0 | PĂSTREAZĂ |
| `08-BestPractices/reliability-sidecars/python` | Sidecar de fiabilitate | Python, fără dependență de MCP | Reîncercări și idempotență la nivelul aplicației | ok | Fără SDK pentru protocolul de transport; utilizabil alături de servere moderne | PĂSTREAZĂ |
| `09-CaseStudy/docs-mcp/solution/python` | Regăsirea documentației | Python | Instrumente moderne pentru documentație și planuri de studiu | ok | Y, 2.3.0 | PĂSTREAZĂ |
| `09-CaseStudy/docs-mcp/solution/scenario3` | Documentația editorului | Configurarea gazdei | Server extern în VS Code | ok | Gazdă externă/comportamentul serverului nu a fost verificat | PĂSTREAZĂ |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/{lab2/code,lab3/code/weather_mcp,lab4/code/github_mcp_server}` și pyproject din rădăcină | Laboratoare de fluxuri de lucru | Python | Browser/vreme/Instrumente GitHub, descoperire, aprobări explicite | ok | Y, 2.3.0 | PĂSTREAZĂ |
| `11-MCPServerHandsOnLabs/solution` și requirements-test | Bază de date/Laboratoare RAG | Python | Instrumente moderne, MRTR, apel depreciat de înregistrare a protocolului | depreciat | Y, 2.3.0 | MIGREAZĂ emiterea jurnalelor către stderr și actualizează verificările dependente/documente. **Realizat în stratul 1:** `sales_summary` jurnale către stderr prin `logging`; testul de protocol, cele cinci fișiere README ale laboratoarelor și `VALIDATION.md` actualizat (consultă rezultatele) |
| `00-Introduction`, `01-CoreConcepts`, `02-Security`, `03-GettingStarted`, `04-PracticalImplementation`, `05-AdvancedTopics`, `06-CommunityContributions`, `07-LessonsfromEarlyAdoption`, `08-BestPractices`, `09-CaseStudy`, `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit`, `11-MCPServerHandsOnLabs`, `12-tooling` Textul lecțiilor în engleză | Curriculum | Documentație și fragmente inline | Explicații actuale plus referințe istorice la/depreciere | ok | Aplică tabelul SDK-ului responsabil fragmentelor | MIGREAZĂ recomandările rămase/numai pentru navigare; păstrează avertismentele corecte |
| `01-CoreConcepts/mcp-2026-07-28.md` | Ce s-a schimbat | Comparație istorică | Exemple intenționat anterioare/și ulterioare pentru protocolul de transport | ok | Nu este un exemplu legacy executabil | PĂSTREAZĂ; nu șterge niciodată |
| `AUDIT_REPORT.md`, `REMEDIATION_REPORT.md`, `changelog.md` | Dovezi istorice | Documentație | Revizii anterioare și limitări consemnate | ok | Nu sunt exemple executabile | PĂSTREAZĂ istoricul; adaugă rezultatele actuale |
| `translations/**`, `translated_images/**` | Curriculum generat | Copii generate | Referințe mai vechi la protocol, inclusiv lecții în engleză deja eliminate | depreciate/referințe eliminate | Nu deduce compatibilitatea SDK-ului din proza tradusă | PĂSTREAZĂ neschimbat; regenerează din sursele engleze afectate |

În acest inventar inițial nu există exemple LEGACY confirmate cu SDK-uri incompatibile.
Nu adăuga un banner legacy fals unui SDK compatibil cu versiunea modernă doar pentru că execuția eșuează
pe această mașină. Lipsa suportului pentru o funcționalitate trebuie menționată în tabelul lacunelor.

## Registrul eliminărilor

Stratul 2 șterge următoarele fișiere din baza stratului 1. Căile de mai jos sunt
înregistrări istorice, nu linkuri către fișiere care nu mai există. Lecția protejată
„Ce s-a schimbat” și traducerile generate rămân neschimbate.

| Zonă eliminată sau păstrată efectiv | Motiv | Ce o înlocuiește |
| --- | --- | --- |
| ȘTERGE `03-GettingStarted/02-client/client_example_rust.rs` | Ciclu de viață legacy; duplică clientul Rust modern și executabil și nu are un manifest independent/de testare; face referire la un server-soră inexistent | [Soluția Rust modernă](../03-GettingStarted/02-client/solution/rust/README.md); lecția clientului păstrează acel link și adaugă o notă de înlocuire |
| ȘTERGE `03-GettingStarted/14-sampling/code/python/{.env.example,README.md,client.py,provider.py,requirements.txt,server.py,server_direct_llm.py}` | Transportul MRTR este modern, dar Sampling rămâne depreciat; comparația cu furnizorul direct dublează lecțiile existente despre generare | [Clienți de modele cu furnizor direct](../03-GettingStarted/03-llm-client/README.md), [generare directă](../05-AdvancedTopics/mcp-sampling/README.md), și [solicitare MRTR](../05-AdvancedTopics/mcp-protocol-features/README.md) |
| ȘTERGE `03-GettingStarted/14-sampling/solution/README.md` și `solution/python/{.env.example,README.md,client.py,requirements.txt,server.py}` | Atribuirea produsului repetă aceeași capabilitate depreciată și depinde de ajutorul furnizorului șters | [Notă de înlocuire a lecției](../03-GettingStarted/14-sampling/README.md); fără atribuiri duplicate sau linkuri către exemple viitoare defecte |
| ELIMINĂ secțiunile tutorialului și fragmentele din `03-GettingStarted/14-sampling/README.md` | Textul vechi prezenta incorect MRTR ca făcând Sampling actual | Notă scurtă de înlocuire la ruta existentă, cu linkuri către furnizor direct,/solicitare actuală și deprecierea normativă/și jurnalul modificărilor |
| ȘTERGE `03-GettingStarted/tests/python/test_sampling.py`; înlocuiește numai verificările de protecție independente de capabilitate | Catalog specific mostrelor/verificările furnizorului nu mai au o mostră asociată; ștergerea protecției fără legătură privind continuarea ar reduce acoperirea | [Fixture de solicitare exclusiv pentru teste](../../../03-GettingStarted/tests/python/mrtr_fixture.py), [Regresii MRTR](../../../03-GettingStarted/tests/python/test_mrtr.py), și testele existente pentru [furnizorul direct](../../../03-GettingStarted/tests/python/test_llm.py); `test_auth.py` păstrează asocierea cu subiectul autentificat |
| Rădăcini autonome/Numele dosarelor lecției Sampling din modulul 05 | Nu sunt candidate la eliminare: conținutul predă deja context explicit/API-uri directe | Păstrează înlocuirile actuale și clarifică notele despre depreciere |
| Instrumentul aplicației Apps numit `ping` | Nu este un RPC core eliminat; numele obișnuite `tools/call` sunt definite de aplicație | Păstrează funcționalitatea Apps; clarifică sau redenumește numai dacă este necesar pentru a evita confuzia |

Au fost eliminate în total 15 fișiere: listarea Rust, 13 fișiere cu cod și/documentație pentru lecția 14 și fișierul de testare Sampling.
Ruta lecției rămâne o notă scurtă.
Nu s-au schimbat versiunile SDK; eliminarea a două manifeste învechite nu reprezintă o creștere de versiune.

Reparările navigării de intrare acoperă rădăcina `README.md`, `study_guide.md`,
`03-GettingStarted/README.md`, lecțiile despre client și servere avansate, navigarea Apps
comună pentru documentația testelor Python și intrarea curentă `changelog.md`
Mențiunile din calea de audit a jurnalului modificărilor/rămân istoric, nu linkuri sau instrucțiuni active.
nu mai înregistrează niciunul dintre exemplele `.github/samples.json` șterse
verificările fragmentelor din documentație nu mai așteaptă blocuri Python în nota de înlocuire
iar testele de regresie pentru selecția CI resping rădăcinile retrase.

Integritatea continuării, expirarea, asocierea cererii/cu apelantul și reluarea identică
rămân acoperite prin solicitarea SDK-ului real. Fixture-ul folosit numai pentru teste nu reprezintă un
nou exemplu de lacună, un sistem de aprobare pentru producție sau un înlocuitor pentru stratul 3.

## Harta curriculumului

Limbajele indică sursa executabilă sau fragmentele demonstrate, nu traducerile.
Modulul 03 oferă în mod obișnuit suport pentru Python, TypeScript, C#, Java și Rust; exemplul calculatorului în JavaScript
este, de asemenea, un exemplu de prim rang. Modulul 05 este în mare parte Python, plus Java
pentru OAuth și Python/pentru# agenți găzduiți. Omisiunile de limbaje de mai jos nu indică defecțiuni ale SDK-urilor.

| Modul/lecție | Concepte | Limbaje sau format |
| --- | --- | --- |
| 00 Introducere; glosar | Gazde, clienți, servere, terminologie | Conceptual |
| 01 Concepte de bază; ce s-a schimbat | Instrumente/resurse/prompturi, metadate, descoperire, diferențe istorice | Python, JavaScript, C#, fragmente Java; diagrame de migrare |
| 02 Securitate; controale de securitate; cele mai bune practici și pagini de referință rapidă | Limite de autorizare, injectarea prompturilor, încredere, domenii de aplicare | Concepte, exemplu CIMD în TypeScript |
| 02 Azure Content Safety și ghid de implementare | Limita de siguranță a furnizorului | Concepte legate de exemple practice |
| 03.01 Primul server | Instrumente și transporturi | Python, TypeScript, C#, Java, Rust |
| 03.02 Client | Descoperire, listarea instrumentelor/apelare | Python, TypeScript, C#, Java, Rust |
| 03.03 Client LLM | Integrare directă cu furnizorul, gestionată de client | Python, TypeScript, C#, Java, Rust |
| 03.04 VS Code | Configurarea gazdei | JSON și linkuri către servere executabile |
| 03.05 Stdio | Transport prin proces local, disciplină pentru stderr | Python, TypeScript, C# |
| 03.06 HTTP cu flux continuu | HTTP fără stare, progres asociat cererii | Python, C#, Java, Rust |
| 03.07 Toolkit | Gazdă/experimente cu modele | Temă Python și îndrumări pentru gazdă |
| 03.08 Testare | Asserțiuni de protocol și mock-uri pentru furnizori | Suite comune pentru Python, Node, C#, Java, Rust |
| 03.09 Implementare | Implementare fără stare și autorizare | Conceptual |
| 03.10 Avansat | Instrumente de nivel inferior și validare | Python, TypeScript |
| 03.11 Autentificare simplă | Tokenuri de acces Bearer/JWT, domenii de aplicare | Python, TypeScript |
| 03.12 Gazde | Configurare specifică gazdei | JSON și îndrumări |
| 03.13 Inspector | Descoperirea, executarea și depanarea instrumentelor | Comenzi Inspector |
| 03.14 Notă de înlocuire pentru Sampling | Indicații privind furnizorul direct și solicitările; tutorialul depreciat a fost eliminat în stratul 2 | Numai referință; fără demonstrație Sampling executabilă |
| 03.15 Apps | Resursă UI, instrumente, gazdă izolată | Numai TypeScript |
| 03.16 Foundry Toolbox | Instrumente toolbox externe | Python; necesită cloud |
| 03.17 Nucleu fără stare | Descoperire, metadate, mânere explicite, ascultători round-robin, sugestii de cache privat | Python, TypeScript, C# |
| 03.18 Intrare cu mai multe dus-întors | Solicitare, decizii ale utilizatorului, stare protejată, ID-uri de reîncercare, limite de reluare | Python, TypeScript, C# |
| 03 Calculatoare | Implementări de instrumente, erori, verificări moderne ale protocolului | Python, TypeScript, JavaScript, C#, Java, Rust |
| 04 Implementare practică; paginare | Instrumente/resurse/prompturi, siguranța conținutului, implementare, paginare | Python, TypeScript, JavaScript, C#, Java; paginare în Python |
| 05.01 Integrare | Limite între furnizori | Python comun |
| 05.02 Multimodal | Conținut imagine/audio/text tipizat | Python comun |
| 05.03 OAuth | MCP modern protejat prin OAuth | Java/Spring AI |
| 05.04 Context explicit | Argumente permise, URI-uri de resurse, mânere cu expirare | Python comun |
| 05.05 Rutare | Rutare la nivelul aplicației; îndrumări pentru antete | Python comun; fără gateway de antete executabil |
| 05.06 Generare directă | API direct al furnizorului, bugete, gestionarea eșecurilor | Python comun |
| 05.07 Scalare | Replici și starea aplicației | Conceptual; fără exemplu executabil de distribuire round-robin |
| 05.08 Securitate | Autorizare pentru fiecare operațiune | Linkuri și îndrumări Python |
| 05.09 Căutare web | Instrumente bazate pe furnizori | Python |
| 05.10 Streaming în timp real | Progres limitat/anulare | Python partajat; fără exemplu executabil de abonare |
| 05.11 Căutare în timp real | Interogări sensibile la context | Python partajat |
| 05.12 Entra | Identitate și autorizare | Îndrumări; delimitare pentru cloud |
| 05.13 Integrarea agentului Foundry | Punte MCP și izolarea furnizorilor | Python/notebook |
| 05.14 Ingineria contextului | Bugete de context și regăsire | Python partajat |
| 05.15 Transport personalizat | Coadă în proces care transportă mesaje MCP reale | Python |
| 05.16 Funcționalități de protocol | Descoperire, solicitare MRTR, progres, indicii de cache | Python partajat |
| 05.17 Agenți adversariali | Instrumente partajate, roluri de raționament opuse | Python partajat |
| 05.18 Agent găzduit | Descoperirea Toolbox, aprobări, căutarea instrumentelor | Python, C#; este necesar cloud |
| 06 Comunitate | Proiectarea contribuțiilor și instrumente CSV cu limite | Python |
| 07 Adoptare timpurie; servere Microsoft | Compromisuri ale scenariilor și limitele gazdei/serviciilor | Scenarii Python și îndrumări conceptuale |
| 08 Bune practici; componente auxiliare pentru fiabilitate | Validare, reîncercări, idempotență, anulare | Python |
| 09 Index de studii de caz | Tipare de producție și rezerve | Conceptual |
| 09 Azure DevOps/YouTube | Automatizare externă și aprobare pentru scriere | Conceptual/externă |
| 09 API Management | Gateway de la API la instrument | Extern/îndrumări pentru cloud |
| 09 Docs MCP, scenariile 1-3 | Regăsire, planuri de studiu, integrare cu editorul | Python și configurarea gazdei |
| 09 Publora | Publicare de la distanță și autorizare | Îndrumări pentru servicii externe |
| 09 Agenți de călătorie | Orchestrarea agenților | Îndrumări pentru exemple externe |
| 10 Laboratorul 1 | Modele și gazde | Configurarea setului de instrumente |
| 10 Laboratorul 2 | Instrumente de browser și client de model | Python |
| 10 Laboratorul 3 | Server meteo și Inspector | Python |
| 10 Laboratorul 4 | GitHub autorizat/Automatizare VS Code | Python |
| 11.00 Introducere | Integrarea bazei de date | Soluție retail partajată în Python |
| 11.01 Arhitectură | Depozit/limitele furnizorilor | Soluție retail partajată în Python |
| 11.02 Securitate | Autorizarea magazinelor și multi-tenancy | Soluție retail partajată în Python |
| 11.03 Configurare | Dependențe și servicii locale | Python, SQL, containere |
| 11.04 Bază de date | Schemă, securitate la nivel de rând, vectori | SQL |
| 11.05 Server MCP | Ciclu de viață modern și MRTR | Python |
| 11.06 Instrumente | Interogări retail cu limite | Python |
| 11.07 Căutare semantică | Limita de embedding și regăsire | Python, PostgreSQL/pgvector |
| 11.08 Testare | Protocol și integrare cu baza de date | Python |
| 11.09 VS Code | Configurarea gazdei locale | JSON |
| 11.10 Implementare | Limită la distanță protejată | Îndrumări; exemplul local folosește stdio |
| 11.11 Monitorizare | Jurnale și metrici ale aplicației | Python; jurnalizarea protocolului necesită migrare |
| 11.12 Bune practici | Autorizare, gestionarea erorilor, operațiuni | Soluție partajată în Python |
| 12 Instrumente; 12.01 Aplicația Copilot | Configurarea gazdei și aprobarea instrumentelor | Configurare și îndrumări |

## Analiza lacunelor

P1 reprezintă serverul de bază/corectitudinea clientului și înlocuirea materialelor didactice eliminate.
P2 reprezintă extensiile opționale, profunzimea operațională și paritatea suplimentară între limbaje.
P3 reprezintă materiale pedagogice suplimentare. Căile propuse nu sunt linkuri până când nu există.
O căutare în întregul depozit nu a găsit nicio variantă executabilă explicită pentru `subscriptions/listen`,
`tasks/get`, `tasks/update`, `traceparent`, sau pentru JSON Schema `2020-12` exercițiu.
Suportul implicit în SDK nu echivalează cu o lecție care exersează funcționalitatea respectivă.

| concept | acoperit în prezent? (unde) | lacuna | exemplu propus | modul țintă | limbaje | prioritate (P1/P2/P3) |
| --- | --- | --- | --- | --- | --- | --- |
| Solicitări fără stare și identificatori expliciți | [03.17](../03-GettingStarted/17-stateless-core/README.md), adăugate în stratul 3 | Închis pentru trei limbaje; persistența distribuită nu intră în domeniul de aplicare | Magazin de aplicație partajat, identificator explicit al coșului, doi ascultători, fără afinitate | 03 | Python, TypeScript, C# | P1 |
| Descoperire și selectarea versiunii | [03.17](../03-GettingStarted/17-stateless-core/README.md), adăugate în stratul 3 | Închis pentru trei limbaje; versiunile exacte Python sunt verificate în CI | Descoperire STDIO reală, erori pentru versiuni de deschidere neacceptate, recuperare HTTP, clienți SDK exclusiv moderni | 03 | Python, TypeScript, C# | P1 |
| Solicitare MRTR | [03.18](../03-GettingStarted/18-multi-round-trip/README.md), adăugată în stratul 3 | Închis pentru trei limbaje; versiunile exacte Python sunt verificate în CI | Date de intrare nesensibile de la utilizator, acceptare/refuz/anulare, stare protejată, ecou exact și ID-uri noi | 03 | Python, TypeScript, C# | P1 |
| Înlocuirea Roots | [03.17](../03-GettingStarted/17-stateless-core/README.md), adăugată în stratul 3 | Închis pentru trei limbaje | Chei de documente din lista de permisiuni, ca argumente obișnuite; fără căi arbitrare sau capabilitatea Roots | 03 | Python, TypeScript, C# | P1 |
| Înlocuirea Sampling | Clienți direcți ai furnizorilor în 03.03; generare în 05.06; [notă despre înlocuire](../03-GettingStarted/14-sampling/README.md) | Închis prin reutilizare și linkuri noi către contextul de intrare al utilizatorului/în mai multe limbaje | Fără exemplu duplicat pentru payload-ul Sampling; MRTR nu anulează deprecierea Sampling | 03 și 05 | Clienți Python, TypeScript, C existenți#, Java, Rust | P1 |
| Abonamente la modificări | Text explicativ în lecțiile/de streaming ale protocolului | Fără flux opțional executabil, confirmare, etichetarea notificărilor sau curățare la deconectare | `mcp-subscriptions` | 05 | Python, TypeScript, C# după verificarea sursei | P2 |
| Extensia Tasks | Text explicativ în lecțiile despre conceptele de bază și migrare | Fără ciclu de viață executabil pentru sarcini durabile/obținere/actualizare/anulare | `mcp-tasks` cu negociere explicită a extensiei și erori terminale | 05 | Python, TypeScript, C# după verificarea sursei; lacuna extensiei pentru clientul modern Java 2.2 a fost confirmată | P2 |
| MCP Apps | Server TypeScript executabil/gazdă în 03.15 | Python/C# paritate și matricea gazdelor | Extindeți lecția existentă, nu creați încă o copie TypeScript | 03.15 | Python, C# numai dacă API-urile SDK ale extensiei sunt verificate | P2 |
| Domeniul cache-ului și antetele de rutare | [03.17](../03-GettingStarted/17-stateless-core/README.md) gateway și verificări pe fir | Consistența antetelor/Indicii private cu TTL zero sunt acoperiți; izolarea cache-ului la accesările din cache rămâne amânată | Fără implementare de cache sau afirmații despre reutilizarea cache-ului testată | 03/05 | Python, TypeScript, C# | P2 |
| OpenTelemetry și stderr | Jurnalizatoare stderr și text explicativ despre monitorizare | Fără exercițiu de propagare a contextului de urmărire; retail încă emite jurnale de protocol depreciate | `mcp-observability`, explicit `_meta` context plus capturarea stderr | 05 | Python, TypeScript, C# după verificarea sursei | P2 |
| Întărirea autorizării | Exemplu TypeScript CIMD și teste pentru emitent | Paritate suplimentară între limbaje; nu se poate presupune că serviciul extern de autentificare a fost testat | Extindeți lecția existentă despre autentificare, în loc să o duplicați | 02 | Python, C# după verificarea suportului SDK pentru autentificare | P2 |
| JSON Schema 2020-12 complet | Scheme generate obișnuite | Fără demonstrație concentrată despre `$defs`/`$ref`/compunere și rezultate non-obiect | `mcp-json-schema` cu rezolvarea referințelor exclusiv locală și limite de validare | 05 | Python, TypeScript, C# după verificarea sursei | P2 |
| Înainte/după migrare | Lecția protejată 01 despre noutăți | Fără diferență de migrare executabilă, alăturată | Adăugați o diferență adnotată la lecția existentă după validarea exemplelor de înlocuire | 01 | Mai întâi Python; nu reactivați recomandările vechi | P3 |

## Planul și dovezile de verificare

**Inventarul a fost finalizat:** scanarea completă a fișierelor urmărite, manifestele SDK, harta subiectelor în engleză,
compararea cu specificația oficială și verificările de suport din notele de lansare.
**Dovezile de execuție pentru stratul 1:** sunt înregistrate în
[Rezultatele stratului 1](#layer-1-outcomes-migration-pr). Mostrele pe care stratul 1 nu le-a
modificat nu au fost executate din nou, iar afirmațiile anterioare despre testele depozitului nu constituie dovezi actualizate
.

Analiza inițială a mediului a găsit doar un lansator Python din Windows Store, fără
Node/npm/Java/Maven/sau comenzi Rust în PATH, și un lansator .NET fără un
SDK instalat. Încercarea de inventariere Python nu a pornit un proces Python și
a fost oprită; inventarul finalizat a folosit PowerShell/în loc de .NET.
Încercați să instalați instrumente izolat după eșecuri concrete cauzate de instrumente lipsă, fără
a modifica setările partajate ale mașinii. Nu atribuiți indisponibilitatea unui mediu de execuție unui
sandbox și nu etichetați greșit exemplul drept LEGACY.

Pentru fiecare/exemplu nou sau modificat, înregistrați exact: SDK-ul,/mediul de execuție, comanda de compilare,/comanda de testare,
codul de ieșire, erorile versiunii/protocolului, metadatele solicitării, `resultType`indicii de cache,
funcționalitățile expuse și rezultatul Inspector 2.17.0. Opriți la avertismentele de depreciere.
Pentru HTTP brut, validați antetele obligatorii și absența stării sesiunii de protocol.
Simulați limitele furnizorilor numai în teste; raportați separat verificările cu furnizori reali.
Curățați toate procesele pornite pentru verificare.

Rulați validarea țintelor linkurilor locale și a fragmentelor în engleză și traduceri,
separând problemele preexistente din traduceri de regresii. Fișierele de traducere
nu pot fi reparate manual. Disponibilitatea linkurilor externe este o verificare de rețea separată;
o căutare Markdown care verifică doar sintaxa nu verifică linkurile.
Nu afirmați că nu există linkuri defecte cât timp orice categorie rămâne neverificată sau cu erori.

## Rezultatele stratului 1 (PR de migrare)

Dată: 2026-12-04. Ramură `leestott-migrate-samples-mcp-2026-07-28`.

### Modificări efectuate

| Cale | Modificare | Motiv |
| --- | --- | --- |
| `11-MCPServerHandsOnLabs/solution/server.py` | `sales_summary` jurnalele `sales_summary row_count=<n>` prin Python `logging` (stderr) în loc de `ctx.session.send_log_message` | Capabilitatea Logging a protocolului este depreciată în 2026-07-28; funcția auxiliară SDK a generat `MCPDeprecationWarning` (4 avertismente în rularea inițială) |
| `11-MCPServerHandsOnLabs/solution/tests/stdio_server.py` | Apelurile `logging.basicConfig(level=logging.INFO)` din punctul de intrare al serverului de testare | Fac linia stderr observabilă în testul pe fir |
| `11-MCPServerHandsOnLabs/solution/tests/test_stdio.py` | `wire` fixture capturează stderr; `test_wire_mrtr_and_stderr_logging` verifică absența `notifications/message` chiar și cu `io.modelcontextprotocol/logLevel: info`, verifică linia stderr și confirmă că reîncercarea nu trimite nicio notificare de jurnal | Înlocuiește verificarea că sosește o notificare de jurnal de protocol |
| `11-MCPServerHandsOnLabs/{README.md,01-Architecture,05-MCP-Server,08-Testing,11-Monitoring}/README.md` | Textul lecției precizează acum că jurnalele operatorului se trimit la stderr și că nu se emit notificări de jurnal de protocol; `08-Testing` afișează o `-W error` comandă pytest | Păstrează lecțiile în engleză în concordanță cu codul |
| `11-MCPServerHandsOnLabs/solution/VALIDATION.md` | Rânduri actualizate plus o subsecțiune „revalidare 2026-12-04” | Înregistrează abaterea și dovezile |
| `03-GettingStarted/05-stdio-server/solution/typescript/package.json` | `description` indică 2026-07-28 (era 2025-11-25) | Etichetă învechită; codul folosea deja `serveStdio` cu `legacy: "reject"` |
| `changelog.md` | Intrare nouă „4 decembrie 2026” | Convenția depozitului pentru modificări semnificative |

### Actualizări ale versiunilor SDK

Niciuna. Fiecare manifest corespunde deja versiunilor fixate vizate în AGENTS.md (Python `mcp`
2.3.0, TypeScript 2.4.0 cu adaptorul Node 2.1.2, C# 2.4.0 pe net10.0, SDK Java
2.2.0 cu Spring AI 2.1.0, `rmcp` 3.12.1, Inspector 2.17.0). Pragurile minime de suport din tabelul SDK de mai sus sunt raportate separat și nimic nu a fost retrogradat.
Tabelul de mai sus raportează separat pragurile minime de suport ale SDK-urilor; nicio versiune nu a fost retrogradată.

### Puncte de intrare verificate (revizuire statică, nu sunt necesare modificări)

| Zonă | Dovezi | Rezultat |
| --- | --- | --- |
| TypeScript/Clienți JavaScript | `versionNegotiation` fixați la 2026-07-28 | Modern; nicio modificare |
| TypeScript/Servere stdio JavaScript | `serveStdio(..., { legacy: "reject" })` | Modern; nicio modificare |
| TypeScript/Servere HTTP JavaScript | `createMcpHandler` transport per solicitare | Modern; nicio modificare |
| C# | Fiecare client setează `McpClientOptions { ProtocolVersion = "2026-07-28" }`; serverele HTTP folosesc `WithHttpTransport(o => o.Stateless = true)` | Modern; nicio modificare |
| Java | Fiecare import este `io.modelcontextprotocol.modern.*`; serverele Spring AI selectează `MODERN` | Modern; nicio modificare |
| Servere stdio Rust (`01-first-server/solution/rust`, `samples/rust`) | Apelează `.serve(stdio())` dar suprascriu `supported_protocol_versions()` cu `[V_2026_07_28]` numai. În rmcp 3.12.1, `serve_server_with_ct_inner` răspunde `server/discover`, acceptă prima solicitare cu `_meta`în linie completă și respinge `initialize` deoarece `negotiate_protocol_version` nu găsește nicio versiune cu negociere inițială. Avertismentul din inventar despre `serve()` se aplică părții clientului. | Modern conform examinării sursei; **NEVERIFICAT prin execuție** (nu a fost instalat un lanț de instrumente Rust; niciun fișier Rust nu a fost modificat) |
| Python `docs_client.py` | Valoarea implicită este `PROTOCOL_VERSION` cu un `send_discover`; `--legacy-server` este opțional pentru un endpoint extern explicit, afișează un mesaj pe stderr și este respins pentru demonstrația inclusă | Opțiune de compatibilitate intenționată; nicio modificare |
| Python `ClientSession(*streams)` în `05-AdvancedTopics/samples/queue_transport.py` | Rulat cu `python -W error`: descoperirea listează 2026-07-28, `tools/list` și `tools/call` reușesc, cod de ieșire 0 | Modern; nicio modificare |
| Orfan `client_example_rust.rs`, directoarele de eșantionare lesson-14 | Nu a fost atins | Face parte din stratul de eliminare |

### Dovezi de validare

Mediile de execuție ale gazdei au fost instalate într-un director de sesiune izolat; niciun
mediu partajat nu a fost modificat. Python 3.13.17 (pachetul NuGet oficial), Node 26.14.0
(verificat prin SHA-256 în raport cu sursa oficială `SHASUMS256.txt`) și npm 11.21.3.

| Verificare | Comandă (din directorul indicat) | Rezultat |
| --- | --- | --- |
| Rezultatul de referință al Labs înainte de remediere | `pytest -q -W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning` în `11-MCPServerHandsOnLabs/solution` | 39 au trecut, 1 omis, 4 `MCPDeprecationWarning` din `server.py:99` |
| Filtrul detectează codul vechi | Aceeași comandă cu codul vechi `server.py` restaurat | 4 au eșuat |
| Labs după remediere | Aceeași comandă | 39 au trecut, 1 omis, fără avertismente (rularea finală 2026-12-04 16:42 UTC) |
| Instalarea și compilarea Labs (`.github/samples.json`) | `pip check`; `python -m compileall -q .` | Nicio cerință cu probleme; cod de ieșire 0 |
| Compilarea stdio TypeScript | `npm ci` apoi `npm run build` în `03-GettingStarted/05-stdio-server/solution/typescript` | Cod de ieșire 0 |
| Protocolul stdio TypeScript | JSON-RPC brut prin stdio | `server/discover` returnează `resultType: "complete"` cu `supportedVersions: ["2026-07-28"]`; `tools/list` și `tools/call` reușesc; `ping` și `initialize` returnează -32601; stdout conține exclusiv JSON-RPC |
| Inspector stdio TypeScript | CLI-ul Inspector 2.17.0, `--protocol-era modern`, `tools/list` și `tools/call` | Reușește |
| Exemplu de transport cu coadă | `python -W error queue_transport.py` în `05-AdvancedTopics/samples` | Cod de ieșire 0 |
| Lint Markdown | `markdownlint-cli2` pentru cele 7 fișiere Markdown modificate, comparativ cu baza | 351 de constatări înainte și după; nicio constatare nouă (toate preexistente, în principal MD013/MD022/MD032 în intrările vechi `changelog.md` intrări) |
| Linkuri locale și fragmente | Script aplicat celor 7 fișiere Markdown modificate | 80 de linkuri locale verificate, 0 lipsă, 0 fragmente invalide |

### Elemente NEVERIFICATE și blocaje

- **Teste ale bazei de date Labs.** Un test este omis deoarece `TEST_DATABASE_URL` nu este setat. Nu a fost disponibil PostgreSQL activ/sau pgvector.
- **Fixare locală `httpx2` a versiunii.** `requirements-test.txt` fixează versiunea 2.17.0; singurul index accesibil (este un proxy Microsoft învechit pentru pachete) care ajunge doar până la 2.16.2 și `files.pythonhosted.org` eșuează la negocierea TLS de pe această gazdă. Suita locală Labs a rulat cu versiunea 2.16.2. Nu au fost folosite opțiuni de ocolire TLS și nu s-au efectuat instalări globale. **Actualizare CI în amonte raportată de coordonator:** [jobul Labs Linux al stratului 1](https://github.com/microsoft/mcp-for-beginners/actions/runs/47380283122/job/145206990877) a instalat versiunea exactă `mcp==2.3.0` și `httpx2==2.17.0`; `python -m pytest -q` a returnat `39 passed, 1 skipped in 3.00s` la `2026-12-04T16:51:34.6614726Z`. Astfel se rezolvă rularea offline în CI a Labs cu versiunea fixată exact, nu limitarea oglinzii locale.
- **Inspector pentru serverul Labs.** Nu a fost rerulat pentru această modificare; rularea anterioară consemnată este în `VALIDATION.md`. Testul protocolului stdio verifică același comportament.
- **Modul web al Inspector.** Inspector 2.17.0 folosește implicit protocolul vechi, astfel că rulările CLI ad-hoc cu servere care acceptă doar versiuni moderne sunt respinse dacă nu `--protocol-era modern` este transmisă. Scripturile și fișierele README existente `npm run inspector` nu au fost modificate; utilizatorii selectează versiunea modernă în interfața de utilizare. Înregistrat doar ca observație.
- **Fixarea versiunii pentru stdio TypeScript.** `serveStdio` fixează conexiunea la versiunea primei cereri. Un `protocolVersion` ca primă cerere returnează -32022, însă o versiune diferită după o primă cerere validă nu este respinsă. Acest lucru corespunde notei de migrare TypeScript SDK 2.4.0 și nu reprezintă un defect al exemplului.
- **Nu a fost executat în stratul 1:** eșantioanele Java, C# și Rust (nu au fost instalate JDK/Maven, .NET SDK sau instrumentele Rust, iar codul respectiv nu a fost modificat), nici suitele de exemple pe care stratul 1 nu le-a atins. Nu interpretați acestea ca lacune de compatibilitate sau ca stare LEGACY.
- **Rezultatul de referință al linkurilor din repository (raportat de coordonator).** Au fost examinate 8.375 de fișiere Markdown urmărite și 36.470 de posibile ținte locale, după filtrarea a 56 de false pozitive din codul inline. Ținte locale lipsă: engleză 0, traduceri generate 2.413 (de exemplu `translations/ar/01-CoreConcepts/README.md:71` către `./mcp-2026-07-28-release-candidate.md`, iar `translations/ar/02-Security/README.md:492` către `./mcp-security-best-practices-2025.md`). Acestea sunt anterioare acestei lucrări și nu pot fi editate manual. Linkurile HTTP externe (54.630 de apariții) și cele 973 de linkuri cu fragmente nu au fost verificate, așadar nu se afirmă că „nu există linkuri invalide” la nivelul întregului repository.

### Excepții ale căutării clasificate

Nu se produce intenționat un grep cu zero rezultate literale. Rezultatele rămase în afara
lecției de migrare protejate sunt:

- Afirmații negative conform cărora `Mcp-Session-Id` lipsește: `03-GettingStarted/tests/*`, `02-Security/samples/cimd-dcr-auth/test/server.test.ts`, `05-AdvancedTopics/tests/test_advanced.py`, `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/.../test_protocol.py`, `09-CaseStudy/docs-mcp/.../test_scenarios.py`, precum și testele Java și Rust.
- `05-AdvancedTopics/tests/test_advanced.py:195`, care afirmă că `ping` și `logging/setLevel` sunt respinse.
- Text istoric sau explicativ `2025-11-25` în `01-CoreConcepts/mcp-2026-07-28.md`, `01-CoreConcepts/README.md`, `08-BestPractices/README.md`, `changelog.md`, `AUDIT_REPORT.md` și `05-AdvancedTopics/mcp-foundry-toolbox/README.md`.
- Lesson-14 `sampling_callback` și `03-GettingStarted/tests/python/test_sampling.py` erau prezente în stratul 1; ambele sunt eliminate în stratul 2.
- Tot `translations/` conținutul, care este regenerat, nu editat.

### Fișiere în engleză care necesită regenerarea traducerilor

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

## Rezultatele stratului 2 (PR-ul de eliminare)

Data: 2026-12-04. Ramura `leestott-mcp-invalid-sample-removals`.
Baza: `leestott-migrate-samples-mcp-2026-07-28` la
`1b97fd49ed6dfffbc6413ac81d1bd95d509f9261`.

Registrul [eliminărilor](#removal-ledger) consemnează fiecare ștergere efectivă și înlocuitorul acesteia. Nicio actualizare SDK, niciun exemplu nou în programa de învățare și nicio editare manuală a traducerilor.
Nicio actualizare SDK, niciun exemplu nou în programa de învățare și nicio editare manuală a traducerilor.

### Dovezi de validare pentru eliminări

Mediu de execuție local: CPython 3.13.17 izolat; MCP 2.3.0, pytest 9.2.0,
PyJWT 2.15.1, python-dotenv 1.2.2, OpenAI **3.60.0**, și httpx2 **2.16.2**.
Versiunea furnizorului este un substitut de diagnostic, nu versiunea
OpenAI 3.61.0 fixată în repository; consultați limitarea de mai jos. Niciun manifest nu a fost retrogradat.
Node 26.14.0 rulează direct lansatorul Inspector 2.17.0 din memoria cache, cu
`MCP_CATALOG_PATH` fișierele limitate la artefactele sesiunii, nu la directorul personal al utilizatorului.
Toate comenzile de mai jos sunt rulate din rădăcina repository-ului, dacă nu se precizează altfel.

| Verificare | Comandă sau dovadă | Rezultat |
| --- | --- | --- |
| Continuarea testelor vizate/regresii de autentificare | `python -m pytest -q -W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning 03-GettingStarted/tests/python/test_mrtr.py 03-GettingStarted/tests/python/test_auth.py --tb=short` | 11 au trecut în 4,20 s; fără avertismente |
| Suita Python rămasă din Module 03 | Aceleași opțiuni pentru avertismente cu `03-GettingStarted/tests/python 03-GettingStarted/samples/python --tb=short` | 47 au trecut în 39,72 s; stdio SDK real/HTTP, limita furnizorului direct simulată, fără avertismente |
| Colectare, dependențe, sintaxă | `python -m pytest -q --collect-only 03-GettingStarted/tests/python 03-GettingStarted/samples/python`; `python -m pip check`; `python -m compileall -q 03-GettingStarted` | 47 colectate; nicio cerință cu probleme; cod de ieșire 0 |
| Selectarea suitei și registrul | `python -m unittest discover -s .github/scripts -p "test_*.py" -v`; `python .github/scripts/samples_ci.py --full --report <session-artifact>` | 51 au trecut; au fost selectate 30 de rădăcini de suită executabile; nicio rădăcină de exemplu retrasă |
| Înlocuitorul MRTR actual existent | `python -W error 05-AdvancedTopics/samples/advanced_client.py` | Cod de ieșire 0; `Protocol: 2026-07-28 complete`, șapte instrumente, rezultate pentru resurse/solicitări, `beginner brief about weather`, trei observații |
| Inspector, fixture doar pentru teste | `node $Inspector --cli --protocol-era modern --transport stdio --method tools/list $Python 03-GettingStarted/tests/python/mrtr_fixture.py`; repetat cu `--method tools/call --tool-name list_records` | Listează `record` și `list_records`; returnează o listă goală, `isError: false`; cod de ieșire 0 |
| Inspector, serverul MRTR rămas | Aceeași `tools/list` comandă cu `05-AdvancedTopics/samples/advanced_server.py` | Șapte instrumente actuale; cod de ieșire 0. Elicitarea interactivă a fost testată de testele clientului SDK/nu de acest apel CLI |
| Toate linkurile și ancorele locale în engleză | Verificare doar în citire `md_link_audit.py --english` din sesiunea stratului 1, cu raport JSON în această sesiune | 177 de fișiere Markdown în engleză, 1.696 de linkuri locale, 0 ținte lipsă, 0 fragmente invalide; 1.061 de linkuri externe care nu au fost accesate |
| Ținte locale din întregul repository | Auditul PowerShell inline de referință al/coordonatorului, după pregătirea ștergerilor | 8.372 de fișiere Markdown, 36.370 de posibile destinații locale, engleză: 0 lipsă; traduceri generate: 2.468 lipsă |
| Fișiere protejate și ștergeri | `git diff --cached --exit-code` pentru traduceri, imagini traduse, lecția „What's changed” și ambele lecții înlocuitoare din Module 05; verificări ale existenței în sistemul de fișiere pentru toate căile șterse | Conținut protejat nemodificat; țintele șterse sunt absente |

Acoperire păstrată: rezultatele `input_required` intermediare și finale, descoperire,
indicii din cache, erori pentru versiuni neacceptate, capacitate de elicitare lipsă,
stare/expirată, argumente modificate, reutilizare cu instrument greșit, legare la subiectul autentificat,
acceptat/refuzat/intrare anulată și reluare identică.
Reîncercările brute de autorizare folosesc acum ID-uri JSON-RPC noi. Afirmațiile negative existente
din verificările protocolului pentru antetele eliminate/și metodele eliminate rămân intacte.

### Limitări rămase privind eliminările

- **Lintul Markdown nu este curat.** Implicit `markdownlint-cli2` pentru cele zece
  fișiere Markdown modificate raportează 757 de constatări, față de 747 în baza stratului 1
  Doar MD013 (lungimea liniilor de 80 de coloane) apare pe liniile adăugate, în principal în
  tabelele de inventar/necesare; nicio încălcare nouă a regulilor care nu țin de lungime.
  Repository-ul recomandă lungimi rezonabile, nu o limită strictă. Formatarea existentă
  nu a fost rescrisă ca parte a acestui strat de eliminare.
- **Setul exact de dependențe locale: NEVERIFICAT.** Proxy-ul de pachete configurat
  are OpenAI doar până la versiunea 3.60.0, așadar instalarea cerinței neschimbate
  `openai==3.61.0` eșuează. PyPI direct eșuează la negocierea TLS către
  `files.pythonhosted.org`. Rularea celor 47 de teste folosește OpenAI 3.60.0 ca versiune de diagnostic;
  nu confirmă versiunea exactă a furnizorului. Nu s-a folosit nicio suprascriere TLS nesigură,
  modificare a setărilor mașinii partajate sau schimbare a versiunii fixate în repository.
- **Traducerile generate trebuie regenerate.** Cele 2.468 de
  ținte locale lipsă includ cele 2.413 de ținte din baza de referință plus **55 de linkuri noi devenite nevalide**:
  `translations/<language>/03-GettingStarted/02-client/README.md` încă trimite la
  către `../../../../03-GettingStarted/02-client/client_example_rust.rs`.
  Sursa clientului în engleză indică acum soluția executabilă. Regenerați
  toate cele 55 de versiuni corespunzătoare, în loc să le editați manual sau să păstrați un substitut de cod fictiv.
- **Domeniul verificării linkurilor.** Auditul regex la nivelul întregului repository nu accesează cele 54.491 de posibile
  linkuri externe și nu validează cele 981 de posibile linkuri cu fragmente.
  Auditul separat al versiunii în engleză validează fragmentele Markdown locale, nu toate
  ancorele traduse sau un site randat complet. Numărătorile posibilelor ținte diferă de
  cele din auditul inițial, deoarece falsele pozitive din codul inline sunt filtrate mai devreme.
  Acesta este rezultatul zero referințe locale invalide în engleză, nu zero la nivelul întregului repository.
- **Mediile de execuție ale exemplelor nemodificate.** Rust, Java și C# nu au fost executate local;
  nu este instalat niciun SDK corespunzător, iar sursa lor nu a fost modificată.
  Apelurile active către furnizori și autorizarea în cloud rămân **NEVERIFICATE** în absența
  acreditărilor. Noul fixture este doar pentru teste, nu o lecție nouă gata de implementare.
- **Nu se afirmă în mod intenționat un rezultat literal de zero pentru grep.** Cuvintele despre funcționalitățile eliminate
  rămân în testele negative, în înregistrările istorice, în explicațiile despre depreciere,
  în lecția protejată „What's Changed”, în traducerile imuabile și în numele
  instrumentului Apps. Implementările active de eșantionare din lecția 14 sunt șterse; numele
  nu au fost ascunse pentru a obține artificial un număr zero.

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

Reconciliați sau eliminați, prin fluxul de lucru pentru traduceri, copiile generate vechi ale acestor surse șterse
prin fluxul de lucru pentru traduceri:

- `03-GettingStarted/14-sampling/code/python/README.md`
- `03-GettingStarted/14-sampling/solution/README.md`
- `03-GettingStarted/14-sampling/solution/python/README.md`

Acest raport de lucru și fișierul de test/de configurare/non-Markdown nu
necesită regenerarea traducerilor. Linkurile generate existente pot rămâne învechite
până când rulează acel flux de lucru; în acest PR nu se pretinde că au fost remediate.

### Solicitare de curățare a traducerilor: blocată

O solicitare ulterioară a cerut ștergerea traducerilor vechi. O verificare a căilor urmărite
a identificat **165 de fișiere traduse realmente orfane**: cele trei căi README în engleză șterse
au fiecare copii în toate cele 55 de limbi generate.
Cele 55 de fișiere README traduse din rădăcina lecției 14 au acum o sursă în engleză (care este
nota înlocuitoare), la fel ca cele 55 de lecții client care conțin linkuri Rust învechite
Aceste 110 fișiere trebuie regenerate, nu șterse în întregime.

Fluxul de lucru Co-op Translator documentat nu este disponibil în această ramură:
`.github/workflows/` conține doar `samples-ci.yml`. Lista fluxurilor de lucru active din depozit
nu include niciun flux de lucru pentru curățarea traducerilor. Prin urmare,/curățarea
automată nu a putut fi rulată. Nu s-au făcut editări manuale ale fișierelor generate și nu s-a folosit
o soluție de ocolire prin script de ștergere. Administratorii depozitului trebuie să restaureze
procesul de traducere aprobat pentru a reconcilia cele 165 de fișiere orfane și
a regenera sursele afectate; acest PR nu pretinde că acest lucru s-a întâmplat.

## Rezultatele nivelului 3 (PR de funcționalitate)

Data: 2026-12-04. Eșantioanele noi folosesc versiunile țintă existente ale depozitului, nu
versiuni minime care să fie primele compatibile. Nu se editează traduceri generate.

### Eșantion de bază fără stare

Adăugat [03.17](../03-GettingStarted/17-stateless-core/README.md) cu servere Python,
TypeScript și C# și clienți SDK. Două ascultătoare HTTP independente
folosesc în comun un depozit în proces cu limite; un al treilea ascultător redirecționează round-robin.
Acest lucru demonstrează handle-uri partajate între ascultătoare, nu stocare durabilă în procese separate.
Toate ascultătoarele sunt accesibile doar prin loopback. Credențialele demonstrative publice nu reprezintă o
autentificare reală, iar `clientInfo` nu furnizează niciodată proprietarul.

| Implementare | Versiuni fixate noi | Dovezi de compilare/și rulare | Inspector 2.17.0, STDIO modern |
| --- | --- | --- | --- |
| Python | mcp 2.3.0; uvicorn 0.54.0; httpx2 2.17.0 | Cinci teste au trecut cu Python 3.13.17 și `-W error`; httpx2 local era 2.16.2, astfel că validarea HTTP cu versiunea fixată exact este **NEVERIFICATĂ** | `tools/list` și `tools/call create_basket` a trecut în același mediu de diagnosticare |
| TypeScript | client modular/server/core 2.4.0; node adapter 2.1.2; zod 4.6.7; TypeScript 6.0.3 | `npm run build`; cinci teste au trecut pe Node 26.14.0 | `tools/list` și `tools/call create_basket` au trecut |
| C# | ModelContextProtocol / AspNetCore 2.4.0; net10.0 | Compilarea cu SDK 10.0.404: zero avertismente/erori; cinci teste au trecut | `tools/list` și `tools/call create_basket` au trecut |

Comenzile se află în README-ul fiecărei limbi. Driverul comun de testare, bazat pe biblioteca standard,
execută implementări SDK reale și înregistrează traficul HTTP real al clientului SDK.
Verifică descoperirea, metadatele pentru fiecare solicitare, rutarea corespunzătoare
a antetelor, `complete`, indicii private pentru lista de instrumente cu TTL zero, ordonarea stabilă a instrumentelor,/antetele de rutare,
versiunea nesuportată (`-32022`), metadate lipsă (`-32602`), antetul numit
nepotrivit (`-32020`), continuarea între replici, refuzul pentru proprietarul greșit, cheile de document nepermise, adăugările
idempotente și respingerea la limita HTTP locală.
Procese STDIO noi verifică independent respingerea versiunii la deschidere.

Revizuirea a identificat o eroare în gateway-ul TypeScript, mascată de normalizarea antetelor făcută de înregistratorul testelor.
Solicitările chunked directe au reprodus HTTP 500 înainte
de remediere. Gateway-ul elimină acum antetul `Transfer-Encoding` primit
alături de `Content-Length` înainte de a redirecționa corpul tamponat folosind `fetch`.
Testul comun între replici trimite solicitări reale chunked de creare și continuare
direct prin toate cele trei gateway-uri, fără înregistrator.

Restaurarea Python cu versiunea fixată exact a eșuat prin proxy-ul configurat, deoarece acesta se oprește
la httpx2 2.16.2. O nouă încercare securizată către PyPI a găsit 2.17.0, dar handshake-ul TLS
către files.pythonhosted.org a eșuat. Versiunile fixate nu au fost reduse și verificarea TLS
nu a fost dezactivată. Ulterior, CI cu versiunile fixate exact a trecut, conform celor consemnate mai jos. Jurnalele de închidere ale C din Inspector# includ anularea abonamentului automat; comenzile se încheie cu codul zero.
Acesta nu este un avertisment de depreciere și nici o lecție despre abonamente testată.
Eșantion cu mai multe schimburi

### Adăugat

în aceleași trei [03.18](../03-GettingStarted/18-multi-round-trip/README.md) limbi, cu aceleași versiuni fixate pentru SDK
și runtime. Instrumentul doar pentru citire/instrument `preview_note` solicită o preferință de stil care nu este sensibilă. Python
și TypeScript afișează reîncercări explicite;/C
folosește gestionarul de intrări al SDK-ului. Toți clienții așteaptă o decizie.# Implementare

| Protecția stării și gestionarea capabilităților | Dovezi de compilare | și rulare/Inspector 2.17.0 | Python |
| --- | --- | --- | --- |
| SDK | , cheie aleatorie, asocierea solicitării cu apelantul `RequestStateSecurity`și termen de expirare de zece minute; verificare explicită a capabilității formularului/Cinci teste au trecut cu | ; httpx2 local 2.16.2 înseamnă că validarea exactă cu 2.17.0 este `-W error`NEVERIFICATĂ **Descoperire STDIO modernă și** | a trecut `tools/list` TypeScript |
| codec semnat al SDK-ului, cheie aleatorie, asocierea metodei cu apelantul | , subiectul instrumentului verificat/și TTL; SDK-ul verifică fiecare nouă solicitare de intrare/Compilarea a trecut; cinci teste au trecut | Descoperire STDIO modernă și | a trecut `tools/list` C |
| Protecția datelor temporară, cu limită de timp; asocierea apelantului# | și metodei/cu instrumentul/și subiectul; excepție explicită pentru capabilitate/Compilare: zero avertismente | erori; cinci teste au trecut/Descoperire STDIO modernă și | a trecut `tools/list` Acoperirea include rezultate |

brute `input_required` și `complete` , capabilitatea formularului lipsă/doar prin URL
, verificările capabilităților la solicitarea din nou, acceptarea/și refuzul/, anularea, stilul invalid
, răspunsul lipsă, starea modificată, expirarea, apelantul diferit, subiectul/și
redarea în siguranță a previzualizării doar pentru citire. Clienții SDK reali sunt testați prin
STDIO și HTTP, inclusiv refuzul/și anularea/intrării nerecunoscute. Traficul HTTP înregistrat
demonstrează ID-uri noi pentru reîncercări, reflectarea exactă a stării, argumente nemodificate,
`inputResponses`capabilități ale formularului, metadate și antete de rutare.
Rulările Inspector demonstrează doar descoperirea, **nu și** finalizarea interactivă.

Python și C# resping lipsa capabilității formularului la fiecare apel de instrument. TypeScript
verifică o nouă solicitare de intrare; un rezultat complet după un răspuns existent nu
necesită o altă verificare a capabilității de intrare. Nicio limbă nu tratează integritatea stării drept
impunere a utilizării unice. Tokenurile TypeScript sunt semnate, nu criptate. Toate cheile
sunt locale procesului; nu se pretinde că au fost testate identitatea de producție, stocarea durabilă a nonce-urilor, un serviciu
distribuit de chei sau un furnizor extern.

### Lacune rămase și limitele validării

- Implementarea P1 și paritatea limbilor principale sunt prezente. Execuția Python cu dependența exactă
  rămâne blocată de mediul local, nu de o lacună a SDK-ului;
  ulterior, CI Linux cu versiunile fixate exact a trecut pentru ambele eșantioane Python noi.
  CI Linux pentru nivelul 2 a instalat separat mcp 2.3.0 și a trecut 47 de teste comune
  ([rularea 47383895934](https://github.com/microsoft/mcp-for-beginners/actions/runs/47383895934));
  ceea ce nu reprezintă o dovadă pentru aceste eșantioane noi sau pentru httpx2 2.17.0.
- P2: abonamente, Tasks, propagarea OpenTelemetry, exerciții avansate cu JSON Schema,
  izolarea rezultatelor obținute din cache și paritatea suplimentară a limbilor de autentificare/pentru Apps
  sunt amânate. Exemplele Apps existente în TypeScript/și CIMD în C nu sunt duplicate.
  Limitarea extensiei clientului modern din Java 2.2 rămâne lacuna documentată separat
  în notele de versiune; nu au fost deduse afirmații noi despre SDK-uri nesuportate.
- Ambele familii sunt înregistrate în mecanismul CI existent pentru eșantioane. Modificările driverului comun
  selectează toate cele șase eșantioane; testele specifice lecției selectează cele
  trei variante corespunzătoare limbilor. Suita selectorului trece 53 de teste.
- Toate cele opt fișiere README noi trec markdownlint-cli2 0.24.2 cu MD013 dezactivat,
  deoarece acest depozit nu impune o limită strictă a lungimii liniilor. Documentația dependențelor
  `node_modules` este exclusă.
- Țintele locale în engleză și fragmentele de titlu sunt verificate separat de
  URL-urile externe și traducerile generate. Auditul surselor etapizate a verificat
  185 de fișiere în engleză și 1.748 de linkuri locale: zero ținte lipsă și zero
  fragmente incorecte; cele 1.087 de linkuri externe nu au fost accesate. Disponibilitatea HTTP externă și
  remedierea traducerilor generate rămân **NEVERIFICATE** aici; blocajul de curățare al nivelului 2
  se aplică în continuare. Nu se afirmă că nu există linkuri defecte la nivelul întregului depozit.
- Auditul repetat al tiparelor din fișierele urmărite găsește în continuare explicații istorice,
  teste negative, conținut de compatibilitate existent și traduceri generate.
  Serverele noi nu implementează operațiunile eliminate; aserțiunile de absență din
  driverul comun sunt intenționate. Inventarul istoric nu este șters pentru a
  fabrica un rezultat literal cu zero potriviri.

### Urmărire de securitate

Analiza problemelor deschise nu a găsit nicio problemă obișnuită deschisă care să raporteze un defect de securitate.
Alertele Dependabot 1599/și 1601 identifică `python-dotenv==1.2.1` probleme în soluțiile Python
pentru model-client și autentificare cu domeniu de aplicare. Un commit separat fixează ambele la 1.2.2,
prima versiune corectată pentru
[GHSA-mf9w-mj56-hr94 / CVE-2026-28684](https://github.com/advisories/GHSA-mf9w-mj56-hr94).
Cele șase teste specifice pentru model-client și/autentificare au trecut cu avertismentele tratate ca erori.
Aceste eșantioane încarcă fișiere dotenv; nu s-a găsit utilizarea API-urilor de rescriere afectate din aviz,
așadar nu se afirmă că eșantioanele pot fi exploatate.

Verificările GitHub în timp real raportează că 1599/și 1601 sunt încă deschise până când această remediere ajunge în ramura implicită
și se rulează din nou scanarea. Alertele 1602/și 1603 sunt acum remediate după ce eliminarea din lecția 14
a ajuns în main; 1310 era deja remediată. Nicio alertă nu a fost închisă manual.

Ultima restaurare npm a scos la iveală și două `cross-spawn` avize tranzitive în
ambele fișiere de blocare TypeScript noi: unul critic
[GHSA-ghv9-86vm-4v8m](https://github.com/advisories/GHSA-ghv9-86vm-4v8m)
și unul cu severitate ridicată [GHSA-m6qr-m48x-3xhh](https://github.com/advisories/GHSA-m6qr-m48x-3xhh).
Ambele afectează versiunea rezolvată 7.0.6 și sunt remediate în 7.1.0. Clienții eșantion
lansează executabile fixate, în loc să accepte comenzi arbitrare; constatarea despre dependență
nu reprezintă o afirmație că s-a demonstrat exploatarea eșantionului.

Oglinda npm configurată nu are versiunea 7.1.0, iar TLS direct către registrul npm a eșuat.
Urmând convenția existentă din lecția 3.05, ambele manifeste noi înlocuiesc acum
`cross-spawn` dependența cu arhiva versiunii upstream 7.1.0 de la commitul imuabil
`515dc55a97592a3d96745b8ed47d084baff00f1f`. Eticheta de versiune adnotată a fost verificată
prin GitHub; eticheta nu este verificată GPG. npm a generat intrările din fișierul de blocare și
valorile de integritate SHA-512, iar `npm ci` a verificat arhiva. `npm ls cross-spawn`
raportează numai 7.1.0 în fiecare eșantion. Ambele compilări și toate cele zece teste TypeScript
au trecut din nou. Versiunile fixate ale MCP SDK nu s-au schimbat.

O `npm audit --json` ulterioară a eșuat cu HTTP 429 la proxy-ul de audit
configurat. Auditul duplicat al celui de-al doilea eșantion nu a fost încercat după atingerea limitei
de solicitări. Prin urmare, un audit npm complet nou este **NEVERIFICAT**, și nu reprezintă o afirmație privind zero vulnerabilități
; intervalele specifice ale celor două avize și versiunea upstream corectată au fost
verificate independent prin GitHub.

### Dovezi CI după deschiderea PR-ului de funcționalitate

[Rularea 47389520063](https://github.com/microsoft/mcp-for-beginners/actions/runs/47389520063)
s-a încheiat cu succes la revizia `271314b463f09e460101b68ab10130c1373491f5`,
dinaintea urmăririi separate pentru cross-spawn. Toate cele șase sarcini pentru eșantioanele noi au trecut.
Sarcina Python fără stare `145239511138` a instalat `httpx2==2.17.0` și a trecut
cinci teste în 5.978s; sarcina MRTR `145239511018` a instalat aceeași versiune fixată exact și
a trecut cinci teste în 9.536s. Astfel se rezolvă execuția cu versiunea fixată exact pentru acele surse Python
nemodificate, fără a ascunde limitarea oglinzii locale.
Sarcina Python comună `145239515462` a instalat dotenv 1.2.2 și a trecut 47 de teste.
Modificările ulterioare exclusiv la dependențele TypeScript au fost recompilate și retestate
local; această rulare CI anterioară nu reprezintă o dovadă pentru fișierele de blocare finale.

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

Raportul de lucru și codul/configurație/fișierele de testare nu necesită traducere.
Stratul de eliminare a fost deja integrat prin PR 1353; PR-ul pentru funcționalitate vizează main
fără rebase sau includerea din nou a acelor eliminări.

## Separarea PR-urilor și regenerarea traducerilor

1. `chore(samples): migrate to MCP spec 2026-07-28`: acest inventar, reziduale
   migrări, teste dependente/documentație și dovezi efective de validare.
2. `chore(content): remove samples invalid under MCP 2026-07-28`: eliminări din domeniul aprobat
   note despre înlocuiri, linkuri și înregistrări în suită; enumerați motivele.
3. `feat(samples): add MCP 2026-07-28 samples`: mai întâi mostrele P1, câte un commit pentru fiecare
   mostră nouă, paritate între limbaje care pot fi rulate, apoi P2 numai acolo unde există suport și verificare.

Fiecare PR trebuie să includă tabelele relevante, modificările efective de versiune (inclusiv
„niciuna” dacă versiunile fixate corespund deja), dovezi de execuție, lacune nerezolvate și
fișierele exacte în engleză care necesită regenerarea traducerilor.
PR-urile ulterioare depind de stratul precedent; nu integrați conținut nou înainte ca
stratul de eliminare să fie revizuit. Nu integrați automat niciun PR.

Lista efectivă a surselor în engleză din stratul 1 se află la
[Rezultatele stratului 1](#english-files-needing-translation-regeneration); cea a stratului 2 se află la
lista [Rezultatele stratului 2](#english-sources-for-layer-2-regeneration).
Stratul 3 trebuie să adauge propria `git diff --name-only` listă. Limbile generate corespunzătoare sunt:
ar, bg, bn, cs, da, de, el, en, es, et, fa, fi, fr, he, hi, hr,
hu, id, it, ja, km, kn, ko, lt, ml, mr, ms, my, ne, nl, no, pa, pcm, pl, pt-BR,
pt-PT, ro, ru, sk, sl, sr, sv, sw, ta, te, th, tl, tr, uk, ur, vi, zh-CN,
zh-HK, zh-MO, zh-TW.

Poate fi necesară regenerarea și pentru migrările în engleză anterioare acestui instantaneu:
2.896 de traduceri corespunzătoare conțin încă terminologie de protocol. Acest număr este
un indicator de inventariere, nu o dovadă că toate acele traduceri sunt incorecte.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->