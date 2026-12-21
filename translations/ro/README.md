# Protocolul Model Context (MCP) pentru începători

![MCP pentru începători](../../translated_images/ro/mcp-beginners.2ce2b317996369ff.webp) 

[![Contributori GitHub](https://img.shields.io/github/contributors/microsoft/mcp-for-beginners.svg)](https://GitHub.com/microsoft/mcp-for-beginners/graphs/contributors)
[![Probleme GitHub](https://img.shields.io/github/issues/microsoft/mcp-for-beginners.svg)](https://GitHub.com/microsoft/mcp-for-beginners/issues)
[![Pull request-uri GitHub](https://img.shields.io/github/issues-pr/microsoft/mcp-for-beginners.svg)](https://GitHub.com/microsoft/mcp-for-beginners/pulls)
[![PR-urile sunt binevenite](https://img.shields.io/badge/PRs-welcome-brightgreen.svg?style=flat-square)](http://makeapullrequest.com)
[![Clasamentul MCP](https://mcptoplist.com/badge/mcp.so%2Fmcp-for-beginners%2Fmicrosoft.svg)](https://mcptoplist.com/server/mcp.so%2Fmcp-for-beginners%2Fmicrosoft)

[![Urmăritori GitHub](https://img.shields.io/github/watchers/microsoft/mcp-for-beginners.svg?style=social&label=Watch)](https://github.com/microsoft/mcp-for-beginners)
[![Fork-uri GitHub](https://img.shields.io/github/forks/microsoft/mcp-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/mcp-for-beginners/fork)
[![Stele GitHub](https://img.shields.io/github/stars/microsoft/mcp-for-beginners?style=social&label=Star)](https://github.com/microsoft/mcp-for-beginners)


[![Discord Microsoft Foundry](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

Acest curriculum open-source prezintă fundamentele Protocolului Model Context (MCP) prin exemple practice, multilingve, în .NET (C#), Java, TypeScript, JavaScript, Rust și Python. Este conceput pentru dezvoltatori și se concentrează pe tehnici practice de creare a fluxurilor de lucru AI modulare, scalabile și sigure, de la primul server bazat pe solicitări până la descoperire, autorizare, testare, implementare, rutare și scalare.

## Ce veți învăța

- Să explicați gazdele, clienții și serverele MCP, precum și capabilitățile acestora.
- Să explicați cum funcționează modelul MCP fără stare, bazat pe solicitări: nu este necesară configurarea unei sesiuni, serverele se descriu singure prin `server/discover`, iar fiecare solicitare include propriile metadate.
- Să creați și să testați un server MCP și să conectați un client.
- Să aplicați practici de securitate în aplicațiile MCP.
- Să folosiți MCP în proiecte practice și să explorați modele avansate.

## Pornire rapidă

Veți avea nevoie de cunoștințe de bază de programare, [Git](https://git-scm.com/downloads), [Visual Studio Code](https://code.visualstudio.com/)și [Node.js 26.14.0 LTS](https://nodejs.org/dist/v26.14.0/), care include npm.

1. Clonați depozitul și deschideți-l în VS Code:

   ```bash
   git clone https://github.com/microsoft/mcp-for-beginners.git
   cd mcp-for-beginners
   code .
   ```

   Pentru a descărca fără traduceri, folosiți instrucțiunile sparse-checkout din [Suport multilingv](#multi-language-support).
2. Instalați și compilați exemplul [primului server TypeScript](./03-GettingStarted/01-first-server/solution/typescript/README.md):

   ```bash
   cd 03-GettingStarted/01-first-server/solution/typescript
   npm ci
   npm run build
   ```

3. Rulați `npm run inspector` conform descrierii din exemplu. Folosiți versiunea corectată 2.18.0 a Inspectorului, selectați protocolul modern, conectați-vă și apelați `add` cu `1` și `2`; rezultatul ar trebui să fie `3`. Ghidul [Inspectorului](./03-GettingStarted/13-mcp-inspector/README.md) explică instrumentul și avertismentul de securitate din versiunea 2.17.0.

   Dacă pachetul Inspector nu este disponibil în registrul dvs., urmați [instrucțiunile de compilare din sursă](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md), apoi rulați această comandă din directorul exemplului, înlocuind `<inspector-cli-path>` cu calea către CLI compilat:

   ```bash
   node "<inspector-cli-path>" node build/index.js stdio --method tools/call --tool-name add --tool-arg a=1 b=2 --protocol-era modern
   ```
4. Continuați cu lecția [primului server](./03-GettingStarted/01-first-server/README.md) și [parcursul de învățare](#your-learning-journey). Pentru a folosi alt limbaj, alegeți un exemplu de [calculator](#basic-mcp-calculator-samples), cum ar fi [calculatorul Python](./03-GettingStarted/samples/python/README.md).

## Versiunea MCP

Acest curriculum vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28). MCP folosește versiuni de protocol bazate pe date; consultați [versionarea specificației](https://modelcontextprotocol.io/specification/versioning) și [Noutățile din MCP](./01-CoreConcepts/mcp-2026-07-28.md) pentru detalii.

Versiunea `2026-07-28` elimină `initialize` handshake-ul și `Mcp-Session-Id` sesiunea de protocol. Nu deschideți o sesiune înainte de a apela un instrument: fiecare solicitare include versiunea protocolului și capabilitățile clientului, iar un client poate apela mai întâi `server/discover` pentru a afla ce acceptă un server. Aplicațiile își pot păstra în continuare propria stare; MCP doar nu impune ca protocolul să o transporte. Lecțiile care păstrează în mod deliberat comportamentul mai vechi îl marchează drept vechi.

## Starea actuală

La 4 decembrie 2026, lecțiile și exemplele oficiale din modulele 00-12 vizează MCP `2026-07-28`. Serverele, gazdele și furnizorii externi menționați în lecții pot accepta alte revizii.

- **Verificări automate:** Fluxul de lucru pentru [validarea exemplelor](https://github.com/microsoft/mcp-for-beginners/actions/runs/48531343374) ([a trecut](../../.github/workflows/samples-ci.yml)) 60 de sarcini `main` la commitul `7977ad14`; o sarcină condiționată a fost omisă. Sunt incluse Rust, Java, JavaScript și TypeScript, .NET și Python. Unele sarcini sunt suite de teste comune care acoperă mai multe exemple. Modificările ulterioare sunt validate în propriile cereri pull.
- **Ce nu dovedesc verificările:** Acestea rulează compilări și teste offline. Nu execută fiecare fragment de cod din lecții și nu testează furnizori activi de modele sau de servicii cloud, fluxuri de autentificare ori instrumente grafice. Consultați cerințele preliminare ale fiecărei lecții pentru pașii care necesită propriile conturi sau resurse.
- **Detalii și istoric:** Jurnalul [modificărilor](./changelog.md) enumeră modificările curriculumului în ordine cronologică. Raportul de [remediere](./REMEDIATION_REPORT.md) documentează aria verificărilor și lacunele rămase, iar [raportul de audit](./AUDIT_REPORT.md) reprezintă baza istorică din 2 decembrie.
- **Traduceri:** Doar fișierele în limba engleză sunt actualizate manual. Copiile traduse sunt generate și pot rămâne în urmă față de cele mai recente modificări în engleză.

## Parcursul de învățare

Urmați aceste etape în ordine sau folosiți tabelul curriculumului pentru a alege un subiect.

1. **Înțelegeți:** Începeți cu [introducerea](./00-Introduction/README.md) și [conceptele de bază](./01-CoreConcepts/README.md).
2. **Construiți:** Creați un [prim server](./03-GettingStarted/01-first-server/README.md), [client](./03-GettingStarted/02-client/README.md), precum și un [client LLM](./03-GettingStarted/03-llm-client/README.md). Apoi explorați [VS Code](./03-GettingStarted/04-vscode/README.md), [stdio](./03-GettingStarted/05-stdio-server/README.md), [HTTP cu flux continuu](./03-GettingStarted/06-http-streaming/README.md), precum și [Inspectorul](./03-GettingStarted/13-mcp-inspector/README.md). Opțional, încercați [Foundry Toolkit](./03-GettingStarted/07-aitk/README.md) și alte [gazde MCP](./03-GettingStarted/12-mcp-hosts/README.md).
3. **Securizați:** Studiați [securitatea](./02-Security/README.md), [autentificarea simplă](./03-GettingStarted/11-simple-auth/README.md), [OAuth](./05-AdvancedTopics/mcp-oauth2-demo/README.md)și [Microsoft Entra ID](./05-AdvancedTopics/mcp-security-entra/README.md).
4. **Aplicați:** Explorați [testarea](./03-GettingStarted/08-testing/README.md), [implementarea](./03-GettingStarted/09-deployment/README.md), [implementarea practică](./04-PracticalImplementation/README.md), [cele mai bune practici](./08-BestPractices/README.md)și [studii de caz](./09-CaseStudy/README.md).
5. **Aprofundați:** Alegeți dintre celelalte subiecte [avansate](./05-AdvancedTopics/README.md), [contribuțiile comunității](./06-CommunityContributions/README.md), [lecțiile de adoptare timpurie](./07-LessonsfromEarlyAdoption/README.md), [atelierul](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md), [laboratoarele de baze de date](./11-MCPServerHandsOnLabs/README.md), precum și [instrumentele](./12-tooling/README.md). Opțional, explorați [utilizarea avansată a serverelor](./03-GettingStarted/10-advanced/README.md), [elicitatea MRTR](./05-AdvancedTopics/mcp-protocol-features/README.md)și [aplicațiile MCP](./03-GettingStarted/15-mcp-apps/README.md).

## Curriculum complet

Duratele sunt estimări aproximative pentru planificare, nu durate măsurate, și nu includ configurarea, descărcările și furnizarea resurselor cloud. Indexurile sunt pentru navigare, nu reprezintă lecții suplimentare cu durată alocată. **Începător** presupune că nu aveți experiență cu MCP; **intermediar** presupune că puteți construi un instrument local; **avansat** presupune că puteți securiza și testa un astfel de instrument. Fiecare lecție asociată își precizează propriile cerințe preliminare.

| Modul | Subiect | Descriere | Link | Nivel | Durată estimată |
|--------|-------|-------------|------|-------|----------------|
| 00 | Introducere în MCP | Prezentare generală a Protocolului Model Context și a importanței sale în fluxurile de lucru AI | [Citiți mai multe](./00-Introduction/README.md) | Începător | 20–40 min |
| 0.1 | Glosar MCP | Definiții în limbaj simplu pentru gazde, clienți, servere, descoperire, autorizare și alți termeni de bază | [Glosar](./00-Introduction/glossary.md) | Începător | Referință |
| 01 | Explicarea conceptelor de bază | Explorare aprofundată a conceptelor de bază ale MCP | [Citiți mai multe](./01-CoreConcepts/README.md) | Începător | 20–40 min |
| 1.1 | Noutățile din MCP (2026-07-28) | Protocol fără stare, cadrul Extensions și funcționalități depreciate în specificația actuală | [Ghid](./01-CoreConcepts/mcp-2026-07-28.md) | Începător | 20–40 min |
| 02 | Securitatea în MCP | Amenințări de securitate și bune practici; listele de verificare pentru companii sunt opționale | [Citiți mai multe](./02-Security/README.md) | Începător | 20–40 min |
| 2.1 | Autorizare CIMD și DCR | Comparați înregistrarea CIMD preferată cu alternativa DCR depreciată, folosind un server MCP protejat | [Exemplu](./02-Security/samples/cimd-dcr-auth/README.md) | Avansat | 60–120 min |
| 03 | Noțiuni introductive despre MCP | Configurarea mediului, servere de bază,/clienți, integrare | [Citiți mai multe](./03-GettingStarted/README.md) | Începător | Navigare |
| 3.1 | Primul server | Creați primul server MCP | [Ghid](./03-GettingStarted/01-first-server/README.md) | Începător | 45–90 min |
| 3.2 | Primul client | Dezvoltați un client MCP de bază | [Ghid](./03-GettingStarted/02-client/README.md) | Începător | 45–90 min |
| 3.3 | Client cu LLM | Integrați modele lingvistice mari | [Ghid](./03-GettingStarted/03-llm-client/README.md) | Începător | 45–90 min |
| 3.4 | Integrarea cu VS Code | Folosiți servere MCP în VS Code | [Ghid](./03-GettingStarted/04-vscode/README.md) | Începător | 45–90 min |
| 3.5 | Server stdio | Creați servere folosind transportul stdio | [Ghid](./03-GettingStarted/05-stdio-server/README.md) | Începător | 45–90 min |
| 3.6 | HTTP cu flux continuu | Implementați streaming HTTP în MCP | [Ghid](./03-GettingStarted/06-http-streaming/README.md) | Începător | 45–90 min |
| 3.7 | Microsoft Foundry Toolkit | Folosiți Microsoft Foundry Toolkit cu MCP | [Ghid](./03-GettingStarted/07-aitk/README.md) | Începător | 45–90 min |
| 3.8 | Testare | Testați implementarea serverului MCP | [Ghid](./03-GettingStarted/08-testing/README.md) | Intermediar | 45–90 min |
| 3.9 | Implementare | Implementați servere MCP în producție | [Ghid](./03-GettingStarted/09-deployment/README.md) | Intermediar | 60–120 min |
| 3.10 | Utilizarea avansată a serverelor | Folosiți servere avansate pentru funcționalități avansate și o arhitectură îmbunătățită | [Ghid](./03-GettingStarted/10-advanced/README.md) | Avansat | 60–120 min |
| 3.11 | Autentificare simplă | Un capitol care prezintă autentificarea de la zero și RBAC | [Ghid](./03-GettingStarted/11-simple-auth/README.md) | Intermediar | 60–120 min |
| 3.12 | Gazde MCP | Configurați Claude Desktop, Cursor, Cline și alte gazde MCP | [Ghid](./03-GettingStarted/12-mcp-hosts/README.md) | Începător | 45–90 min |
| 3.13 | MCP Inspector | Depanați și testați servere MCP cu instrumentul Inspector | [Ghid](./03-GettingStarted/13-mcp-inspector/README.md) | Începător | 30–45 min |
| 3.14 | Întrebați un utilizator sau un model (mutat) | Păstrat pentru marcajele vechi: întrebați un utilizator în 3.18, întrebați un model în 5.6 sau 3.3 | [Unde să mergeți acum](./03-GettingStarted/14-sampling/README.md) | Referință | 5 min |
| 3.15 | Aplicații MCP | Creați aplicații MCP | [Ghid](./03-GettingStarted/15-mcp-apps/README.md) | Avansat | 60–120 min |
| 3.16 | Ce este Foundry Toolbox? | **Opțional – necesită cloud.** Enumerați instrumentele dintr-o casetă de instrumente Microsoft Foundry cu MCP Inspector și Python; necesită Azure (resurse cu plată) | [Ghid](./03-GettingStarted/16-foundry-toolbox/README.md) | Intermediar | 30–45 min |
| 3.17 | Cereri fără stare și handle-uri explicite | Descoperire, metadate, coșuri legate de apelant și două replici în spatele unei rutări round-robin; Python, TypeScript, C#, plus portări Java și Rust ale schimbului de bază | [Ghid](./03-GettingStarted/17-stateless-core/README.md) | Intermediar | 45–60 min |
| 3.18 | Introducerea datelor de către utilizator în mai multe runde | Elicitare, consimțământ explicit, stare de continuare protejată și reîncercări sigure; modul URL solicită datele în browser fără a expune acreditările; Python, TypeScript, C#, plus un client Java cu paritate pentru modul URL | [Ghid](./03-GettingStarted/18-multi-round-trip/README.md) | Intermediar | 45–60 min |
| 3.19 | Abonamente și evenimente de modificare | Ascultă modificările, confirmă-le, filtrează, reia ascultarea după întreruperea unui flux și elimină duplicatele reîncercărilor cu o cheie de operațiune; Python | [Ghid](./03-GettingStarted/19-subscriptions/README.md) | Intermediar | 30–45 min |
| 3.20 | Migrarea unui peer din noiembrie | Testează peer-urile vechi și noi, revino la cel vechi numai când este permis și niciodată în cazul unei erori de autorizare și demonstrează ce revizie a rulat cu o trasă de protocol; laborator Python cu carduri de migrare pentru Python, TypeScript, C#, Java și Rust | [Ghid](./03-GettingStarted/20-migrate-legacy-peer/README.md) | Avansat | 60–75 min |
| 04 | Implementare practică | SDK-uri, depanare, testare, șabloane de prompt reutilizabile | [Citește mai mult](./04-PracticalImplementation/README.md) | Intermediar | 60–120 min |
| 4.1 | Paginare | Gestionează seturi mari de rezultate cu paginare bazată pe cursor | [Ghid](./04-PracticalImplementation/pagination/README.md) | Intermediar | 45–90 min |
| 4.2 | Memorare în cache | Memorează în cache un catalog fără a partaja datele unui client: `ttlMs`, `cacheScope`, cache-uri private pentru fiecare context de autorizare și invalidare la modificări | [Ghid](./04-PracticalImplementation/caching/README.md) | Intermediar | 30–45 min |
| 05 | Subiecte avansate în MCP | AI multimodală, scalare, utilizare în întreprinderi | [Citește mai mult](./05-AdvancedTopics/README.md) | Avansat | Navigare |
| 5.1 | Integrare Azure | Integrare MCP cu Azure | [Ghid](./05-AdvancedTopics/mcp-integration/README.md) | Avansat | 60–120 min |
| 5.2 | Multimodalitate | Lucrul cu mai multe modalități | [Ghid](./05-AdvancedTopics/mcp-multi-modality/README.md) | Avansat | 60–120 min |
| 5.3 | Demonstrație OAuth2 | Implementează autentificarea OAuth2 | [Ghid](./05-AdvancedTopics/mcp-oauth2-demo/README.md) | Intermediar | 60–120 min |
| 5.4 | Context explicit | Folosește argumente, URI-uri de resurse și handle-uri emise de server; Roots vechi este depreciat în MCP `2026-07-28` | [Ghid](./05-AdvancedTopics/mcp-root-contexts/README.md) | Avansat | 60–120 min |
| 5.5 | Rutare | Strategii de rutare MCP | [Ghid](./05-AdvancedTopics/mcp-routing/README.md) | Avansat | 60–120 min |
| 5.6 | Apelează direct un model | Generează direct cu un furnizor de modele, cu limite de cost și consimțământ separat; Sampling vechi este depreciat în MCP `2026-07-28` | [Ghid](./05-AdvancedTopics/mcp-sampling/README.md) | Avansat | 60–120 min |
| 5.7 | Scalare | Scalează implementările MCP | [Ghid](./05-AdvancedTopics/mcp-scaling/README.md) | Avansat | 60–120 min |
| 5.8 | Securitate | Considerații avansate privind securitatea | [Ghid](./05-AdvancedTopics/mcp-security/README.md) | Avansat | 60–120 min |
| 5.9 | Căutare web | Implementează funcționalități de căutare web | [Ghid](./05-AdvancedTopics/web-search-mcp/README.md) | Avansat | 60–120 min |
| 5.10 | Flux de date în timp real | Construiește funcționalități de flux de date în timp real | [Ghid](./05-AdvancedTopics/mcp-realtimestreaming/README.md) | Avansat | 60–120 min |
| 5.11 | Căutare în timp real | Implementează căutarea în timp real | [Ghid](./05-AdvancedTopics/mcp-realtimesearch/README.md) | Avansat | 60–120 min |
| 5.12 | Autentificare Entra ID | Autentificare cu Microsoft Entra ID | [Ghid](./05-AdvancedTopics/mcp-security-entra/README.md) | Intermediar | 60–120 min |
| 5.13 | Integrare Foundry | Integrează cu Microsoft Foundry | [Ghid](./05-AdvancedTopics/mcp-foundry-agent-integration/README.md) | Avansat | 60–120 min |
| 5.14 | Ingineria contextului | Tehnici pentru o inginerie eficientă a contextului | [Ghid](./05-AdvancedTopics/mcp-contextengineering/README.md) | Avansat | 60–120 min |
| 5.15 | Transport MCP personalizat | Implementări de transport personalizat | [Ghid](./05-AdvancedTopics/mcp-transport/README.md) | Avansat | 60–120 min |
| 5.16 | Funcționalități ale protocolului | Notificări de progres, anulare, șabloane de resurse | [Ghid](./05-AdvancedTopics/mcp-protocol-features/README.md) | Avansat | 60–120 min |
| 5.17 | Raționament adversarial multi-agent | Doi agenți susțin poziții opuse folosind instrumente MCP partajate, iar un agent evaluator le evaluează | [Ghid](./05-AdvancedTopics/mcp-adversarial-agents/README.md) | Avansat | 60–120 min |
| 5.18 | Agent găzduit cu Foundry Toolbox | **Opțional – necesită cloud.** Agent găzduit în Python sau .NET care utilizează un Foundry Toolbox, cu verificarea aprobării de către apelant, fixarea versiunii și căutarea instrumentelor; necesită Azure (resurse cu plată) | [Ghid](./05-AdvancedTopics/mcp-foundry-toolbox/README.md) | Avansat | 60–90 min |
| 5.19 | Extensii beta | **Opțional.** Compară Skills, Server Cards și Events în funcție de etapa ciclului de viață; rulează un fixture Events local în modul de interogare periodică | [Ghid](./05-AdvancedTopics/mcp-beta-extensions/README.md) | Avansat | 45–60 min |
| 5.20 | Extensia Tasks | Returnează o sarcină, nu o promisiune: activează opțiunea, interoghează periodic, furnizează date de intrare, anulează și reia după o repornire (Extensie beta); Python, C# | [Ghid](./05-AdvancedTopics/mcp-tasks/README.md) | Avansat | 60–75 min |
| 5.21 | Politica gateway-ului | Autorizează cererea pe care gateway-ul o redirecționează efectiv: verifică rutarea și `Mcp-Param-*` antetele în raport cu corpul, autorizează pe baza tokenului, solicită niveluri suplimentare de acces, propagă contextul de trasare W3C și reîncearcă în siguranță scrierile pierdute; Python, TypeScript; politică APIM opțională | [Ghid](./05-AdvancedTopics/mcp-gateway-policy/README.md) | Avansat | 75–90 min |
| 5.22 | Autentificare pentru întreprinderi (opțional) | Cine a emis acest token și pentru cine? Compară delegarea utilizatorului, acreditările clientului (M2M) și schimbul ID-JAG Enterprise-Managed Authorization în funcție de emitent și publicul-țintă, folosind doar emitenți locali; Python, TypeScript | [Ghid](./05-AdvancedTopics/mcp-enterprise-auth/README.md) | Avansat | 60–90 min |
| 06 | Contribuții ale comunității | Cum să contribui la ecosistemul MCP | [Ghid](./06-CommunityContributions/README.md) | Intermediar | 20–40 min |
| 6.1 | Descoperirea nu este același lucru cu încrederea | Validează o înregistrare din registru, fixează definițiile instrumentelor și separă descoperirea de permisiuni | [Ghid](./06-CommunityContributions/discover-vs-trust/README.md) | Intermediar | 45–60 min |
| 07 | Perspective din adoptarea timpurie | Povești din implementări reale | [Ghid](./07-LessonsfromEarlyAdoption/README.md) | Intermediar | 20–40 min |
| 7.1 | Servere MCP Microsoft | Explorează exemple de servere MCP Microsoft | [Ghid](./07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md) | Intermediar | 20–40 min |
| 08 | Cele mai bune practici pentru MCP | Performanță, toleranță la erori, reziliență | [Ghid](./08-BestPractices/README.md) | Intermediar | 20–40 min |
| 8.1 | Procese sidecar pentru fiabilitate | Explorează modele de fiabilitate | [Ghid](./08-BestPractices/reliability-sidecars/README.md) | Intermediar | 60–120 min |
| 8.2 | Proiectarea instrumentelor | Proiectează instrumente pe care un model le poate alege și în care un client poate avea încredere: rezultate structurate, limite pentru scheme, definiții fixate | [Ghid](./08-BestPractices/tool-design/README.md) | Intermediar | 60–90 min |
| 09 | Studii de caz MCP | Exemple de implementări practice | [Ghid](./09-CaseStudy/README.md) | Intermediar | 20–40 min |
| 9.1 | Studiu de caz MCP pentru documentație | Explorează un scenariu cu un server de documentație | [Ghid](./09-CaseStudy/docs-mcp/README.md) | Intermediar | 45–90 min |
| 10 | Atelier practic | Construirea unui server MCP cu Microsoft Foundry Toolkit | [Atelier](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md) | Intermediar | Navigare |
| 10.1 | Modele și agenți | Explorează modele și agenți | [Laboratorul 1](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab1/README.md) | Intermediar | 45–90 min |
| 10.2 | Agent de browser | Conectează un agent de browser | [Laboratorul 2](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/README.md) | Intermediar | 45–90 min |
| 10.3 | Server meteo | Construiește un server meteo | [Laboratorul 3](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md) | Intermediar | 45–90 min |
| 10.4 | Flux de lucru pentru dezvoltare | Automatizează un flux de lucru Git și editor | [Laboratorul 4](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/README.md) | Intermediar | 45–90 min |
| 11 | Integrarea serverului MCP cu baza de date | Parcurs practic cu 13 laboratoare pentru învățarea integrării PostgreSQL | [Laboratoare](./11-MCPServerHandsOnLabs/README.md) | Avansat | Navigare |
| 11.1 | Introducere | Prezentare generală a integrării MCP cu baze de date și a cazului de utilizare pentru analiza comerțului cu amănuntul | [Laboratorul 00](./11-MCPServerHandsOnLabs/00-Introduction/README.md) | Avansat | 45–90 min fiecare |
| 11.2 | Arhitectură de bază | Înțelegerea arhitecturii serverului MCP, a straturilor bazei de date și a modelelor de securitate | [Laboratorul 01](./11-MCPServerHandsOnLabs/01-Architecture/README.md) | Avansat | 45–90 min fiecare |
| 11.3 | Securitate și multi-tenancy | Row Level Security, autentificare și acces la date multi-tenant | [Laboratorul 02](./11-MCPServerHandsOnLabs/02-Security/README.md) | Avansat | 45–90 min fiecare |
| 11.4 | Configurarea mediului | Configurarea mediului de dezvoltare, Docker și resurselor Azure | [Laboratorul 03](./11-MCPServerHandsOnLabs/03-Setup/README.md) | Avansat | 45–90 min fiecare |
| 11.5 | Proiectarea bazei de date | Configurarea PostgreSQL, proiectarea schemei pentru comerțul cu amănuntul și date de exemplu | [Laboratorul 04](./11-MCPServerHandsOnLabs/04-Database/README.md) | Avansat | 45–90 min fiecare |
| 11.6 | Implementarea serverului MCP | Construirea unui server cu integrare de baze de date | [Laboratorul 05](./11-MCPServerHandsOnLabs/05-MCP-Server/README.md) | Avansat | 45–90 min fiecare |
| 11.7 | Dezvoltarea instrumentelor | Crearea instrumentelor de interogare a bazei de date și de introspecție a schemei | [Laboratorul 06](./11-MCPServerHandsOnLabs/06-Tools/README.md) | Avansat | 45–90 min fiecare |
| 11.8 | Căutare semantică | Implementarea încorporărilor vectoriale cu Azure OpenAI și pgvector | [Laboratorul 07](./11-MCPServerHandsOnLabs/07-Semantic-Search/README.md) | Avansat | 45–90 min fiecare |
| 11.9 | Testare și depanare | Strategii de testare, instrumente de depanare și metode de validare | [Laboratorul 08](./11-MCPServerHandsOnLabs/08-Testing/README.md) | Avansat | 45–90 min fiecare |
| 11.10 | Integrare VS Code | Configurarea integrării MCP în VS Code și utilizarea AI Chat | [Laboratorul 09](./11-MCPServerHandsOnLabs/09-VS-Code/README.md) | Avansat | 45–90 min fiecare |
| 11.11 | Strategii de implementare | Implementare Docker, Azure Container Apps și considerații privind scalarea | [Laboratorul 10](./11-MCPServerHandsOnLabs/10-Deployment/README.md) | Avansat | 45–90 min fiecare |
| 11.11a | Două replici reale | **Opțional.** Execută același apel pe două procese replică cu un spațiu de stocare partajat, repornește unul, reîncearcă în siguranță și corelează trasele; șablon Azure opțional, cu buget limitat | [Ghid](./11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | Avansat | 45–60 min |
| 11.12 | Monitorizare | Application Insights, înregistrarea în jurnal, monitorizarea performanței | [Laboratorul 11](./11-MCPServerHandsOnLabs/11-Monitoring/README.md) | Avansat | 45–90 min fiecare |
| 11.13 | Cele mai bune practici | Optimizarea performanței, consolidarea securității și sfaturi pentru producție | [Laboratorul 12](./11-MCPServerHandsOnLabs/12-Best-Practices/README.md) | Avansat | 45–90 min fiecare |
| 12 | Instrumente | Conectează servere MCP la aplicațiile gazdă | [Ghid](./12-tooling/README.md) | Intermediar | 20–40 min |
| 12.1 | Aplicația Copilot | Folosește servere MCP în aplicația Copilot | [Ghid](./12-tooling/01-copilot-app/README.md) | Intermediar | 45–90 min |

## Proiecte cu cod exemplu

Alege un exemplu de calculator pentru a începe, apoi explorează implementările practice.

### Exemple de calculatoare MCP de bază

| Limbaj | Descriere | Link |
|----------|-------------|------|
| C# | Exemplu de server MCP | [Vezi codul](./03-GettingStarted/samples/csharp/README.md) |
| Java | Calculator MCP | [Vezi codul](./03-GettingStarted/samples/java/calculator/README.md) |
| JavaScript | Demo MCP | [Vezi codul](./03-GettingStarted/samples/javascript/README.md) |
| Python | Server MCP | [Vezi codul](./03-GettingStarted/samples/python/README.md) |
| TypeScript | Exemplu MCP | [Vezi codul](./03-GettingStarted/samples/typescript/README.md) |
| Rust | Exemplu MCP | [Vezi codul](./03-GettingStarted/samples/rust/README.md) |

### Implementări MCP avansate

| Limbaj | Descriere | Link |
|----------|-------------|------|
| C# | Exemplu avansat | [Vezi codul](./04-PracticalImplementation/samples/csharp/README.md) |
| Java cu Spring | Exemplu de aplicație containerizată | [Vezi codul](./04-PracticalImplementation/samples/java/containerapp/README.md) |
| JavaScript | Exemplu avansat | [Vezi codul](./04-PracticalImplementation/samples/javascript/README.md) |
| Python | Implementare complexă | [Vezi codul](./04-PracticalImplementation/samples/python/README.md) |
| TypeScript | Exemplu de container | [Vezi codul](./04-PracticalImplementation/samples/typescript/README.md) |

## Informații esențiale

MCP este un protocol: un set comun de reguli pentru schimbul de informații. O **gazdă** este o aplicație care gestionează interacțiunile cu un model și creează un **client MCP** pentru fiecare **server MCP** la care se conectează. Fiecare client comunică cu exact un server. Serverele expun capabilități precum instrumente, resurse și prompturi. Modelul în sine nu este clientul MCP.

## Ajutor și resurse

- Folosiți [ghidul de studiu](./study_guide.md) pentru o hartă vizuală și trasee de învățare sugerate, [glosarul](./00-Introduction/glossary.md) pentru termenii nefamiliari și [jurnalul modificărilor](./changelog.md) pentru actualizările programei.
- Alăturați-vă serverului [Microsoft Foundry Discord](https://discord.gg/nTYy5BXMWG) pentru a discuta despre MCP sau vizitați [forumul dezvoltatorilor Microsoft Foundry](https://aka.ms/foundry/forum) pentru feedback și raportarea erorilor legate de produs.
- Explorați [documentația MCP](https://modelcontextprotocol.io/) și [comunitatea MCP](https://modelcontextprotocol.io/community/communication).

### Asistență multilingvă

#### Traduceri întreținute cu ajutorul [Co-op Translator](https://github.com/Azure/co-op-translator)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[Arabă](../ar/README.md) | [Bengaleză](../bn/README.md) | [Bulgară](../bg/README.md) | [Birmană (Myanmar)](../my/README.md) | [Chineză (simplificată)](../zh-CN/README.md) | [Chineză (tradițională, Hong Kong)](../zh-HK/README.md) | [Chineză (tradițională, Macao)](../zh-MO/README.md) | [Chineză (tradițională, Taiwan)](../zh-TW/README.md) | [Croată](../hr/README.md) | [Cehă](../cs/README.md) | [Daneză](../da/README.md) | [Neerlandeză](../nl/README.md) | [Estonă](../et/README.md) | [Finlandeză](../fi/README.md) | [Franceză](../fr/README.md) | [Germană](../de/README.md) | [Greacă](../el/README.md) | [Ebraică](../he/README.md) | [Hindi](../hi/README.md) | [Maghiară](../hu/README.md) | [Indoneziană](../id/README.md) | [Italiană](../it/README.md) | [Japoneză](../ja/README.md) | [Kannada](../kn/README.md) | [Khmeră](../km/README.md) | [Coreeană](../ko/README.md) | [Lituaniană](../lt/README.md) | [Malaeză](../ms/README.md) | [Malayalam](../ml/README.md) | [Marathi](../mr/README.md) | [Nepaleză](../ne/README.md) | [Engleză pidgin nigeriană](../pcm/README.md) | [Norvegiană](../no/README.md) | [Persană (Farsi)](../fa/README.md) | [Poloneză](../pl/README.md) | [Portugheză (Brazilia)](../pt-BR/README.md) | [Portugheză (Portugalia)](../pt-PT/README.md) | [Punjabi (Gurmukhi)](../pa/README.md) | [Română](./README.md) | [Rusă](../ru/README.md) | [Sârbă (Chirilic)](../sr/README.md) | [Slovacă](../sk/README.md) | [Slovenă](../sl/README.md) | [Spaniolă](../es/README.md) | [Swahili](../sw/README.md) | [Suedeză](../sv/README.md) | [Tagalog (Filipineză)](../tl/README.md) | [Tamilă](../ta/README.md) | [Telugu](../te/README.md) | [Thailandeză](../th/README.md) | [Turcă](../tr/README.md) | [Ucraineană](../uk/README.md) | [Urdu](../ur/README.md) | [Vietnameză](../vi/README.md)

> **Preferi să clonezi local??**
>
> Acest depozit include traduceri în peste 50 de limbi, ceea ce mărește semnificativ dimensiunea descărcării. Pentru a clona fără traduceri, folosește checkout parțial:
>
> **Bash / macOS / Linux:**
> ```bash
> git clone --filter=blob:none --sparse https://github.com/microsoft/mcp-for-beginners.git
> cd mcp-for-beginners
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
>
> **CMD (Windows):**
> ```cmd
> git clone --filter=blob:none --sparse https://github.com/microsoft/mcp-for-beginners.git
> cd mcp-for-beginners
> git sparse-checkout set --no-cone "/*" "!translations" "!translated_images"
> ```
>
> Astfel vei obține tot ce ai nevoie pentru a parcurge cursul, beneficiind de o descărcare mult mai rapidă.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

## 🤝 Contribuie la comunitatea de învățare

Această programă devine mai bună datorită contribuțiilor cursanților ca tine! Fie că îndrepți o greșeală de tipar, propui o explicație mai clară sau adaugi un exemplu nou, contribuțiile tale îi ajută pe alți începători să reușească.

Mulțumiri Microsoft Valued Professional [Shivam Goyal](https://www.linkedin.com/in/shivam2003/) pentru contribuția cu exemple de cod.

Procesul de contribuție este conceput pentru a fi primitor și încurajator. Pentru majoritatea contribuțiilor este necesar un (CLA), însă instrumentele automatizate te vor ghida cu ușurință pe parcursul procesului.

## 📜 Învățare cu sursă deschisă

Întreaga programă este disponibilă sub licența MIT [LICENSE](../../LICENSE), ceea ce înseamnă că o poți folosi, modifica și distribui liber. Astfel ne susții misiunea de a face cunoștințele despre MCP accesibile dezvoltatorilor de pretutindeni.
## 🤝 Ghid de contribuție

Acest proiect primește cu plăcere contribuții și sugestii. Pentru majoritatea contribuțiilor, trebuie să accepți un
Acord de licență pentru contribuitori (CLA) care declară că ai dreptul de a ne acorda și că ne acorzi efectiv
drepturile de utilizare a contribuției tale. Pentru detalii, vizitează <https://cla.opensource.microsoft.com>.

Când trimiți o cerere de integrare, un bot CLA va stabili automat dacă trebuie să furnizezi
un CLA și va adăuga marcajele corespunzătoare cererii de integrare (de exemplu, o verificare de stare sau un comentariu). Urmează pur și simplu instrucțiunile
furnizate de bot. Va trebui să faci acest lucru o singură dată pentru toate depozitele care utilizează CLA-ul nostru.

Acest proiect a adoptat [Codul de conduită pentru surse deschise Microsoft](https://opensource.microsoft.com/codeofconduct/).
Pentru mai multe informații, consultă [Întrebările frecvente despre Codul de conduită](https://opensource.microsoft.com/codeofconduct/faq/) sau
contactează [opencode@microsoft.com](mailto:opencode@microsoft.com) dacă ai întrebări sau comentarii suplimentare.

---

*Ești gata să pornești în călătoria ta MCP? Începe cu [Modulul 00 - Introducere în MCP](./00-Introduction/README.md) și fă primii pași în lumea dezvoltării cu Model Context Protocol!*



## 🎒 Alte cursuri
Echipa noastră creează și alte cursuri! Descoperă:

<!-- CO-OP TRANSLATOR OTHER COURSES START -->
### LangChain
[![LangChain4j pentru începători](https://img.shields.io/badge/LangChain4j%20for%20Beginners-22C55E?style=for-the-badge&&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchain4j-for-beginners)
[![LangChain.js pentru începători](https://img.shields.io/badge/LangChain.js%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchainjs-for-beginners?WT.mc_id=m365-94501-dwahlin)
[![LangChain pentru începători](https://img.shields.io/badge/LangChain%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://github.com/microsoft/langchain-for-beginners?WT.mc_id=m365-94501-dwahlin)
---

### Azure / Edge / MCP / Agenți
[![AZD pentru începători](https://img.shields.io/badge/AZD%20for%20Beginners-0078D4?style=for-the-badge&labelColor=E5E7EB&color=0078D4)](https://github.com/microsoft/AZD-for-beginners?WT.mc_id=academic-105485-koreyst)
[![IA Edge pentru începători](https://img.shields.io/badge/Edge%20AI%20for%20Beginners-00B8E4?style=for-the-badge&labelColor=E5E7EB&color=00B8E4)](https://github.com/microsoft/edgeai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![MCP pentru începători](https://img.shields.io/badge/MCP%20for%20Beginners-009688?style=for-the-badge&labelColor=E5E7EB&color=009688)](https://github.com/microsoft/mcp-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Agenți IA pentru începători](https://img.shields.io/badge/AI%20Agents%20for%20Beginners-00C49A?style=for-the-badge&labelColor=E5E7EB&color=00C49A)](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Seria despre IA generativă
[![IA generativă pentru începători](https://img.shields.io/badge/Generative%20AI%20for%20Beginners-8B5CF6?style=for-the-badge&labelColor=E5E7EB&color=8B5CF6)](https://github.com/microsoft/generative-ai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![IA generativă (.NET)](https://img.shields.io/badge/Generative%20AI%20(.NET)-9333EA?style=for-the-badge&labelColor=E5E7EB&color=9333EA)](https://github.com/microsoft/Generative-AI-for-beginners-dotnet?WT.mc_id=academic-105485-koreyst)
[![IA generativă (Java)](https://img.shields.io/badge/Generative%20AI%20(Java)-C084FC?style=for-the-badge&labelColor=E5E7EB&color=C084FC)](https://github.com/microsoft/generative-ai-for-beginners-java?WT.mc_id=academic-105485-koreyst)
[![IA generativă (JavaScript)](https://img.shields.io/badge/Generative%20AI%20(JavaScript)-E879F9?style=for-the-badge&labelColor=E5E7EB&color=E879F9)](https://github.com/microsoft/generative-ai-with-javascript?WT.mc_id=academic-105485-koreyst)

---
 
### Învățare de bază
[![Învățare automată pentru începători](https://img.shields.io/badge/ML%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=22C55E)](https://aka.ms/ml-beginners?WT.mc_id=academic-105485-koreyst)
[![Știința datelor pentru începători](https://img.shields.io/badge/Data%20Science%20for%20Beginners-84CC16?style=for-the-badge&labelColor=E5E7EB&color=84CC16)](https://aka.ms/datascience-beginners?WT.mc_id=academic-105485-koreyst)
[![IA pentru începători](https://img.shields.io/badge/AI%20for%20Beginners-A3E635?style=for-the-badge&labelColor=E5E7EB&color=A3E635)](https://aka.ms/ai-beginners?WT.mc_id=academic-105485-koreyst)
[![Securitate cibernetică pentru începători](https://img.shields.io/badge/Cybersecurity%20for%20Beginners-F97316?style=for-the-badge&labelColor=E5E7EB&color=F97316)](https://github.com/microsoft/Security-101?WT.mc_id=academic-96948-sayoung)
[![Dezvoltare web pentru începători](https://img.shields.io/badge/Web%20Dev%20for%20Beginners-EC4899?style=for-the-badge&labelColor=E5E7EB&color=EC4899)](https://aka.ms/webdev-beginners?WT.mc_id=academic-105485-koreyst)
[![IoT pentru începători](https://img.shields.io/badge/IoT%20for%20Beginners-14B8A6?style=for-the-badge&labelColor=E5E7EB&color=14B8A6)](https://aka.ms/iot-beginners?WT.mc_id=academic-105485-koreyst)
[![Dezvoltare XR pentru începători](https://img.shields.io/badge/XR%20Development%20for%20Beginners-38BDF8?style=for-the-badge&labelColor=E5E7EB&color=38BDF8)](https://github.com/microsoft/xr-development-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Seria Copilot
[![Copilot pentru programare în pereche cu IA](https://img.shields.io/badge/Copilot%20for%20AI%20Paired%20Programming-FACC15?style=for-the-badge&labelColor=E5E7EB&color=FACC15)](https://aka.ms/GitHubCopilotAI?WT.mc_id=academic-105485-koreyst)
[![Copilot pentru C#/.NET](https://img.shields.io/badge/Copilot%20for%20C%23/.NET-FBBF24?style=for-the-badge&labelColor=E5E7EB&color=FBBF24)](https://github.com/microsoft/mastering-github-copilot-for-dotnet-csharp-developers?WT.mc_id=academic-105485-koreyst)
[![Aventura Copilot](https://img.shields.io/badge/Copilot%20Adventure-FDE68A?style=for-the-badge&labelColor=E5E7EB&color=FDE68A)](https://github.com/microsoft/CopilotAdventures?WT.mc_id=academic-105485-koreyst)
<!-- CO-OP TRANSLATOR OTHER COURSES END -->

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->