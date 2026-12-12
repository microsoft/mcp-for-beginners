# Model Context Protocol (MCP) pentru începători

![MCP-pentru-începători](../../translated_images/ro/mcp-beginners.2ce2b317996369ff.webp) 

[![Contributori GitHub](https://img.shields.io/github/contributors/microsoft/mcp-for-beginners.svg)](https://GitHub.com/microsoft/mcp-for-beginners/graphs/contributors)
[![Probleme GitHub](https://img.shields.io/github/issues/microsoft/mcp-for-beginners.svg)](https://GitHub.com/microsoft/mcp-for-beginners/issues)
[![Solicitări de extragere GitHub](https://img.shields.io/github/issues-pr/microsoft/mcp-for-beginners.svg)](https://GitHub.com/microsoft/mcp-for-beginners/pulls)
[![Contribuțiile sunt binevenite](https://img.shields.io/badge/PRs-welcome-brightgreen.svg?style=flat-square)](http://makeapullrequest.com)
[![Clasamentul MCP](https://mcptoplist.com/badge/mcp.so%2Fmcp-for-beginners%2Fmicrosoft.svg)](https://mcptoplist.com/server/mcp.so%2Fmcp-for-beginners%2Fmicrosoft)

[![Observatori GitHub](https://img.shields.io/github/watchers/microsoft/mcp-for-beginners.svg?style=social&label=Watch)](https://github.com/microsoft/mcp-for-beginners)
[![Fork-uri GitHub](https://img.shields.io/github/forks/microsoft/mcp-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/mcp-for-beginners/fork)
[![Stele GitHub](https://img.shields.io/github/stars/microsoft/mcp-for-beginners?style=social&label=Star)](https://github.com/microsoft/mcp-for-beginners)


[![Discord Microsoft Foundry](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

Acest curriculum open-source prezintă elementele de bază ale Model Context Protocol (MCP) prin exemple practice, în mai multe limbaje, în .NET (C#), Java, TypeScript, JavaScript, Rust și Python. Este conceput pentru dezvoltatori și se concentrează pe tehnici practice pentru crearea unor fluxuri de lucru AI modulare, scalabile și sigure, de la primul server bazat pe solicitări până la descoperire, autorizare, testare, implementare, rutare și scalare.

## Ce vei învăța

- Să explici gazdele, clienții și serverele MCP, precum și capacitățile acestora.
- Să explici cum funcționează modelul MCP fără stare, bazat pe solicitări: nu este necesară configurarea unei sesiuni, serverele se descriu singure cu ajutorul `server/discover`, iar fiecare solicitare poartă propriile metadate.
- Să construiești și să testezi un server MCP și să conectezi un client.
- Să aplici practici de securitate pentru aplicațiile MCP.
- Să folosești MCP în proiecte practice și să explorezi modele avansate.

## Pornire rapidă

Vei avea nevoie de cunoștințe de bază de programare, de [Git](https://git-scm.com/downloads), [Visual Studio Code](https://code.visualstudio.com/)și de [Node.js 26.14.0 LTS](https://nodejs.org/dist/v26.14.0/), care include npm.

1. Clonează depozitul și deschide-l în VS Code:

   ```bash
   git clone https://github.com/microsoft/mcp-for-beginners.git
   cd mcp-for-beginners
   code .
   ```

   Pentru a descărca fără traduceri, urmează instrucțiunile pentru sparse-checkout din [Asistență multilingvă](#multi-language-support).
2. Instalează și construiește exemplul [primului server TypeScript](./03-GettingStarted/01-first-server/solution/typescript/README.md):

   ```bash
   cd 03-GettingStarted/01-first-server/solution/typescript
   npm ci
   npm run build
   ```

3. Rulează `npm run inspector` conform descrierii din exemplu. Folosește versiunea corectată 2.18.0 a Inspectorului, selectează protocolul modern, conectează-te și invocă `add` cu `1` și `2`; rezultatul ar trebui să fie `3`. Ghidul [Inspectorului](./03-GettingStarted/13-mcp-inspector/README.md) explică instrumentul și recomandarea de securitate pentru versiunea 2.17.0.

   Dacă pachetul Inspectorului nu este disponibil în registrul tău, urmează [instrucțiunile de compilare din sursă](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md), apoi rulează această comandă din directorul exemplului, înlocuind `<inspector-cli-path>` cu calea către CLI compilat:

   ```bash
   node "<inspector-cli-path>" node build/index.js stdio --method tools/call --tool-name add --tool-arg a=1 b=2 --protocol-era modern
   ```
4. Continuă cu lecția [primului server](./03-GettingStarted/01-first-server/README.md) și [parcursul de învățare](#your-learning-journey). Pentru a folosi un alt limbaj, alege un exemplu de [calculator](#basic-mcp-calculator-samples), precum [calculatorul Python](./03-GettingStarted/samples/python/README.md).

## Versiunea MCP

Acest curriculum vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28). MCP folosește versiuni de protocol bazate pe date; consultă [versionarea specificațiilor](https://modelcontextprotocol.io/specification/versioning) și [Noutăți în MCP](./01-CoreConcepts/mcp-2026-07-28.md) pentru detalii.

Versiunea `2026-07-28` elimină `initialize` handshake-ul și `Mcp-Session-Id` sesiunea de protocol. Nu deschizi o sesiune înainte de a apela un instrument: fiecare solicitare include versiunea protocolului și capabilitățile clientului, iar un client poate apela mai întâi `server/discover` pentru a afla ce acceptă un server. Aplicațiile își pot păstra în continuare propria stare; MCP doar nu impune ca protocolul să o transporte. Lecțiile care păstrează în mod deliberat comportamentul mai vechi îl etichetează drept moștenit.

## Starea actuală

La 4 decembrie 2026, lecțiile și exemplele oficiale din modulele 00-12 vizează MCP `2026-07-28`. Serverele, gazdele și furnizorii externi menționați în lecții pot accepta alte revizii.

- **Verificări automate:** Fluxul de lucru pentru [validarea exemplelor](https://github.com/microsoft/mcp-for-beginners/actions/runs/48531343374) ([a trecut](../../.github/workflows/samples-ci.yml)) 60 de sarcini `main` la trimiterea `7977ad14`; o sarcină condiționată a fost omisă. Acesta include Rust, Java, JavaScript și TypeScript, .NET și Python. Unele sarcini sunt suite de teste comune care acoperă mai multe exemple. Modificările ulterioare sunt validate în propriile solicitări de extragere.
- **Ce nu demonstrează verificările:** Acestea rulează compilări și teste offline. Nu rulează fiecare fragment de cod din lecții și nu testează furnizorii activi de modele sau servicii cloud, fluxurile de autentificare ori instrumentele grafice. Consultă cerințele preliminare ale fiecărei lecții pentru pașii care necesită propriile conturi sau resurse.
- **Detalii și istoric:** Jurnalul [modificărilor](./changelog.md) enumeră modificările curriculumului după dată. Raportul de [remediere](./REMEDIATION_REPORT.md) consemnează domeniul verificării și lacunele rămase, iar raportul de [audit](./AUDIT_REPORT.md) reprezintă situația istorică de referință din 2 decembrie.
- **Traduceri:** Doar fișierele în limba engleză sunt actualizate manual. Copiile traduse sunt generate și pot rămâne în urma celor mai recente modificări în engleză.

## Parcursul tău de învățare

Urmează aceste etape în ordine sau folosește tabelul curriculumului pentru a alege o temă.

1. **Înțelege:** Începe cu [introducerea](./00-Introduction/README.md) și [conceptele de bază](./01-CoreConcepts/README.md).
2. **Construiește:** Creează un [prim server](./03-GettingStarted/01-first-server/README.md), [client](./03-GettingStarted/02-client/README.md)și un [client LLM](./03-GettingStarted/03-llm-client/README.md). Apoi explorează [VS Code](./03-GettingStarted/04-vscode/README.md), [stdio](./03-GettingStarted/05-stdio-server/README.md), [Streamable HTTP](./03-GettingStarted/06-http-streaming/README.md)și [Inspectorul](./03-GettingStarted/13-mcp-inspector/README.md). Opțional, încearcă [Foundry Toolkit](./03-GettingStarted/07-aitk/README.md) și alte [gazde MCP](./03-GettingStarted/12-mcp-hosts/README.md).
3. **Securizează:** Studiază [securitatea](./02-Security/README.md), [autentificarea simplă](./03-GettingStarted/11-simple-auth/README.md), [OAuth](./05-AdvancedTopics/mcp-oauth2-demo/README.md)și [Microsoft Entra ID](./05-AdvancedTopics/mcp-security-entra/README.md).
4. **Aplică:** Explorează [testarea](./03-GettingStarted/08-testing/README.md), [implementarea](./03-GettingStarted/09-deployment/README.md), [implementarea practică](./04-PracticalImplementation/README.md), [cele mai bune practici](./08-BestPractices/README.md)și [studiile de caz](./09-CaseStudy/README.md).
5. **Aprofundează:** Alege dintre celelalte subiecte [avansate](./05-AdvancedTopics/README.md), [contribuțiile comunității](./06-CommunityContributions/README.md), [lecțiile despre adoptarea timpurie](./07-LessonsfromEarlyAdoption/README.md), [atelierul](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md), [laboratoarele pentru baze de date](./11-MCPServerHandsOnLabs/README.md)și [instrumentele](./12-tooling/README.md). Opțional, explorează [utilizarea avansată a serverelor](./03-GettingStarted/10-advanced/README.md), [elicitația MRTR](./05-AdvancedTopics/mcp-protocol-features/README.md)și [MCP Apps](./03-GettingStarted/15-mcp-apps/README.md).

## Curriculum complet

Duratele sunt estimări aproximative pentru planificare, nu durate măsurate, și exclud configurarea, descărcările și furnizarea resurselor cloud. Indicii servesc la navigare, nu reprezintă lecții suplimentare cu durată estimată. **Începător** presupune că nu ai experiență cu MCP; nivelul **intermediar** presupune că poți construi un instrument local; nivelul **avansat** presupune că poți securiza și testa unul. Fiecare lecție asociată oferă propriile cerințe preliminare.

| Modul | Subiect | Descriere | Link | Nivel | Durată estimată |
|--------|-------|-------------|------|-------|----------------|
| 00 | Introducere în MCP | Prezentare generală a Model Context Protocol și a importanței sale în fluxurile de lucru AI | [Citește mai mult](./00-Introduction/README.md) | Începător | 20–40 min |
| 0.1 | Glosar MCP | Definiții în limbaj simplu pentru gazde, clienți, servere, descoperire, autorizare și alți termeni de bază | [Glosar](./00-Introduction/glossary.md) | Începător | Referință |
| 01 | Conceptele de bază explicate | Explorare aprofundată a conceptelor de bază MCP | [Citește mai mult](./01-CoreConcepts/README.md) | Începător | 20–40 min |
| 1.1 | Noutăți în MCP (2026-07-28) | Protocol fără stare, cadrul Extensions și funcționalitățile eliminate din specificația actuală | [Ghid](./01-CoreConcepts/mcp-2026-07-28.md) | Începător | 20–40 min |
| 02 | Securitatea în MCP | Amenințări la adresa securității și cele mai bune practici; listele de verificare pentru întreprinderi sunt opționale | [Citește mai mult](./02-Security/README.md) | Începător | 20–40 min |
| 2.1 | Autorizare CIMD și DCR | Compară înregistrarea CIMD preferată cu soluția de rezervă DCR depreciată folosind un server MCP protejat | [Exemplu](./02-Security/samples/cimd-dcr-auth/README.md) | Avansat | 60–120 min |
| 03 | Primii pași cu MCP | Configurarea mediului, servere de bază/clienți, integrare | [Citește mai mult](./03-GettingStarted/README.md) | Începător | Navigare |
| 3.1 | Primul server | Creează primul tău server MCP | [Ghid](./03-GettingStarted/01-first-server/README.md) | Începător | 45–90 min |
| 3.2 | Primul client | Dezvoltă un client MCP de bază | [Ghid](./03-GettingStarted/02-client/README.md) | Începător | 45–90 min |
| 3.3 | Client cu LLM | Integrează modele lingvistice mari | [Ghid](./03-GettingStarted/03-llm-client/README.md) | Începător | 45–90 min |
| 3.4 | Integrarea cu VS Code | Folosește servere MCP în VS Code | [Ghid](./03-GettingStarted/04-vscode/README.md) | Începător | 45–90 min |
| 3.5 | Server stdio | Creează servere folosind transportul stdio | [Ghid](./03-GettingStarted/05-stdio-server/README.md) | Începător | 45–90 min |
| 3.6 | Streaming HTTP | Implementează streaming HTTP în MCP | [Ghid](./03-GettingStarted/06-http-streaming/README.md) | Începător | 45–90 min |
| 3.7 | Microsoft Foundry Toolkit | Folosește Microsoft Foundry Toolkit cu MCP | [Ghid](./03-GettingStarted/07-aitk/README.md) | Începător | 45–90 min |
| 3.8 | Testare | Testează implementarea serverului MCP | [Ghid](./03-GettingStarted/08-testing/README.md) | Intermediar | 45–90 min |
| 3.9 | Implementare | Implementează servere MCP în producție | [Ghid](./03-GettingStarted/09-deployment/README.md) | Intermediar | 60–120 min |
| 3.10 | Utilizarea avansată a serverelor | Folosește servere avansate pentru funcționalități avansate și o arhitectură îmbunătățită | [Ghid](./03-GettingStarted/10-advanced/README.md) | Avansat | 60–120 min |
| 3.11 | Autentificare simplă | Un capitol care te învață autentificarea de la zero și RBAC | [Ghid](./03-GettingStarted/11-simple-auth/README.md) | Intermediar | 60–120 min |
| 3.12 | Gazde MCP | Configurează Claude Desktop, Cursor, Cline și alte gazde MCP | [Ghid](./03-GettingStarted/12-mcp-hosts/README.md) | Începător | 45–90 min |
| 3.13 | MCP Inspector | Depanează și testează servere MCP cu instrumentul Inspector | [Ghid](./03-GettingStarted/13-mcp-inspector/README.md) | Începător | 30–45 min |
| 3.14 | Întreabă un utilizator sau un model (mutat) | Păstrat pentru marcajele vechi: întreabă un utilizator în 3.18, întreabă un model în 5.6 sau 3.3 | [Ce urmează](./03-GettingStarted/14-sampling/README.md) | Referință | 5 min |
| 3.15 | MCP Apps | Construiește MCP Apps | [Ghid](./03-GettingStarted/15-mcp-apps/README.md) | Avansat | 60–120 min |
| 3.16 | Ce este Foundry Toolbox? | **Opțional – necesită cloud.** Enumeră instrumentele dintr-o casetă de instrumente Microsoft Foundry folosind MCP Inspector și Python; necesită Azure (resurse cu plată) | [Ghid](./03-GettingStarted/16-foundry-toolbox/README.md) | Intermediar | 30–45 min |
| 3.17 | Cereri fără stare și identificatori expliciți | Descoperire, metadate, coșuri asociate apelantului și două replici în spatele rutării round-robin; Python, TypeScript, C#, plus portări Java și Rust ale schimbului de bază | [Ghid](./03-GettingStarted/17-stateless-core/README.md) | Intermediar | 45–60 min |
| 3.18 | Intrare de la utilizator în mai multe runde | Solicitare de informații, consimțământ explicit, stare de continuare protejată și reîncercări sigure; modul URL solicită informații în browser fără a expune acreditările; Python, TypeScript, C#, plus un client Java cu paritate pentru modul URL | [Ghid](./03-GettingStarted/18-multi-round-trip/README.md) | Intermediar | 45–60 min |
| 3.19 | Abonamente și evenimente de modificare | Ascultă modificările, confirmă primirea, filtrează, reascultă după întreruperea fluxului și elimină duplicatele la reîncercări folosind o cheie de operațiune; Python | [Ghid](./03-GettingStarted/19-subscriptions/README.md) | Intermediar | 30–45 min |
| 3.20 | Migrarea unui peer din noiembrie | Testează peer-urile vechi și noi, revino la cel vechi numai dacă este permis și niciodată în cazul unei erori de autorizare și demonstrează printr-o urmărire la nivel de protocol ce revizie a rulat; laborator Python cu fișe de migrare pentru Python, TypeScript, C#, Java și Rust | [Ghid](./03-GettingStarted/20-migrate-legacy-peer/README.md) | Avansat | 60–75 min |
| 04 | Implementare practică | SDK-uri, depanare, testare, șabloane de prompt reutilizabile | [Află mai multe](./04-PracticalImplementation/README.md) | Intermediar | 60–120 min |
| 4.1 | Paginare | Gestionează seturi mari de rezultate folosind paginarea bazată pe cursor | [Ghid](./04-PracticalImplementation/pagination/README.md) | Intermediar | 45–90 min |
| 4.2 | Memorare în cache | Memorează în cache un catalog fără a partaja datele unui locatar: `ttlMs`, `cacheScope`, cache-uri private pentru fiecare context de autorizare și invalidare la modificare | [Ghid](./04-PracticalImplementation/caching/README.md) | Intermediar | 30–45 min |
| 05 | Subiecte avansate în MCP | IA multimodală, scalare, utilizare în companii | [Află mai multe](./05-AdvancedTopics/README.md) | Avansat | Navigare |
| 5.1 | Integrare cu Azure | Integrarea MCP cu Azure | [Ghid](./05-AdvancedTopics/mcp-integration/README.md) | Avansat | 60–120 min |
| 5.2 | Multimodalitate | Lucrul cu mai multe modalități | [Ghid](./05-AdvancedTopics/mcp-multi-modality/README.md) | Avansat | 60–120 min |
| 5.3 | Demonstrație OAuth2 | Implementează autentificarea OAuth2 | [Ghid](./05-AdvancedTopics/mcp-oauth2-demo/README.md) | Intermediar | 60–120 min |
| 5.4 | Context explicit | Folosește argumente, URI-uri de resurse și identificatori generați de server; Roots, mecanism vechi, este învechit în MCP `2026-07-28` | [Ghid](./05-AdvancedTopics/mcp-root-contexts/README.md) | Avansat | 60–120 min |
| 5.5 | Rutare | Strategii de rutare MCP | [Ghid](./05-AdvancedTopics/mcp-routing/README.md) | Avansat | 60–120 min |
| 5.6 | Apelează direct un model | Generează direct printr-un furnizor de modele, cu limite de cost și consimțământ separat; Sampling, mecanism vechi, este învechit în MCP `2026-07-28` | [Ghid](./05-AdvancedTopics/mcp-sampling/README.md) | Avansat | 60–120 min |
| 5.7 | Scalare | Scalează implementările MCP | [Ghid](./05-AdvancedTopics/mcp-scaling/README.md) | Avansat | 60–120 min |
| 5.8 | Securitate | Considerații avansate privind securitatea | [Ghid](./05-AdvancedTopics/mcp-security/README.md) | Avansat | 60–120 min |
| 5.9 | Căutare pe web | Implementează funcționalități de căutare pe web | [Ghid](./05-AdvancedTopics/web-search-mcp/README.md) | Avansat | 60–120 min |
| 5.10 | Streaming în timp real | Construiește funcționalitatea de streaming în timp real | [Ghid](./05-AdvancedTopics/mcp-realtimestreaming/README.md) | Avansat | 60–120 min |
| 5.11 | Căutare în timp real | Implementează căutarea în timp real | [Ghid](./05-AdvancedTopics/mcp-realtimesearch/README.md) | Avansat | 60–120 min |
| 5.12 | Autentificare Entra ID | Autentificare cu Microsoft Entra ID | [Ghid](./05-AdvancedTopics/mcp-security-entra/README.md) | Intermediar | 60–120 min |
| 5.13 | Integrare cu Foundry | Integrează cu Microsoft Foundry | [Ghid](./05-AdvancedTopics/mcp-foundry-agent-integration/README.md) | Avansat | 60–120 min |
| 5.14 | Ingineria contextului | Tehnici pentru ingineria eficientă a contextului | [Ghid](./05-AdvancedTopics/mcp-contextengineering/README.md) | Avansat | 60–120 min |
| 5.15 | Transport MCP personalizat | Implementări de transport personalizat | [Ghid](./05-AdvancedTopics/mcp-transport/README.md) | Avansat | 60–120 min |
| 5.16 | Funcționalități ale protocolului | Notificări de progres, anulare, șabloane de resurse | [Ghid](./05-AdvancedTopics/mcp-protocol-features/README.md) | Avansat | 60–120 min |
| 5.17 | Raționament adversarial cu mai mulți agenți | Doi agenți susțin poziții opuse folosind instrumente MCP comune; rezultatele sunt evaluate de un agent arbitru | [Ghid](./05-AdvancedTopics/mcp-adversarial-agents/README.md) | Avansat | 60–120 min |
| 5.18 | Agent găzduit cu Foundry Toolbox | **Opțional – este necesar cloud.** Agent găzduit în Python sau .NET care folosește un set de instrumente Foundry, cu o verificare a aprobării din partea apelantului, fixarea versiunilor și căutarea instrumentelor; necesită Azure (resurse cu plată) | [Ghid](./05-AdvancedTopics/mcp-foundry-toolbox/README.md) | Avansat | 60–90 min |
| 5.19 | Extensii beta | **Opțional.** Compară Skills, Server Cards și Events în funcție de etapa ciclului de viață; rulează local un exemplu Events în modul de interogare periodică | [Ghid](./05-AdvancedTopics/mcp-beta-extensions/README.md) | Avansat | 45–60 min |
| 5.20 | Extensia Tasks | Returnează o sarcină, nu o promisiune: activează opțiunea, interoghează periodic, furnizează date de intrare, anulează și reia după o repornire (Extensie beta); Python, C# | [Ghid](./05-AdvancedTopics/mcp-tasks/README.md) | Avansat | 60–75 min |
| 5.21 | Politica gateway-ului | Autorizează solicitarea pe care gateway-ul o redirecționează efectiv: verifică rutarea și `Mcp-Param-*` antetele în raport cu corpul, autorizează pe baza tokenului, solicită permisiuni suplimentare, propagă contextul de urmărire W3C și reîncearcă în siguranță scrierile pierdute; Python, TypeScript; politică APIM opțională | [Ghid](./05-AdvancedTopics/mcp-gateway-policy/README.md) | Avansat | 75–90 min |
| 5.22 | Autentificare pentru companii (opțional) | Cine a emis acest token și pentru cine? Compară delegarea utilizatorului, acreditările clientului (M2M) și schimbul Enterprise-Managed Authorization ID-JAG în funcție de emitent și audiență, folosind numai emitenți locali; Python, TypeScript | [Ghid](./05-AdvancedTopics/mcp-enterprise-auth/README.md) | Avansat | 60–90 min |
| 06 | Contribuții ale comunității | Cum să contribui la ecosistemul MCP | [Ghid](./06-CommunityContributions/README.md) | Intermediar | 20–40 min |
| 6.1 | Descoperirea nu este același lucru cu încrederea | Validează o listare din registru, fixează definițiile instrumentelor și separă descoperirea de permisiuni | [Ghid](./06-CommunityContributions/discover-vs-trust/README.md) | Intermediar | 45–60 min |
| 07 | Perspective din adoptarea timpurie | Povești despre implementări din lumea reală | [Ghid](./07-LessonsfromEarlyAdoption/README.md) | Intermediar | 20–40 min |
| 7.1 | Servere MCP Microsoft | Explorează exemple de servere MCP Microsoft | [Ghid](./07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md) | Intermediar | 20–40 min |
| 08 | Cele mai bune practici pentru MCP | Performanță, toleranță la erori, reziliență | [Ghid](./08-BestPractices/README.md) | Intermediar | 20–40 min |
| 8.1 | Sidecar-uri pentru fiabilitate | Explorează modele de fiabilitate | [Ghid](./08-BestPractices/reliability-sidecars/README.md) | Intermediar | 60–120 min |
| 8.2 | Proiectarea instrumentelor | Proiectează instrumente pe care un model le poate selecta și în care un client poate avea încredere: rezultate structurate, limite pentru schemă, definiții fixate | [Ghid](./08-BestPractices/tool-design/README.md) | Intermediar | 60–90 min |
| 09 | Studii de caz MCP | Exemple de implementări practice | [Ghid](./09-CaseStudy/README.md) | Intermediar | 20–40 min |
| 9.1 | Studiu de caz MCP pentru documentație | Explorează un scenariu cu un server de documentație | [Ghid](./09-CaseStudy/docs-mcp/README.md) | Intermediar | 45–90 min |
| 10 | Atelier practic | Construirea unui server MCP cu Microsoft Foundry Toolkit | [Atelier](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md) | Intermediar | Navigare |
| 10.1 | Modele și agenți | Explorează modele și agenți | [Laboratorul 1](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab1/README.md) | Intermediar | 45–90 min |
| 10.2 | Agent de browser | Conectează un agent de browser | [Laboratorul 2](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/README.md) | Intermediar | 45–90 min |
| 10.3 | Server meteo | Construiește un server meteo | [Laboratorul 3](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md) | Intermediar | 45–90 min |
| 10.4 | Flux de lucru pentru dezvoltare | Automatizează un flux de lucru Git și editor | [Laboratorul 4](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/README.md) | Intermediar | 45–90 min |
| 11 | Integrarea serverului MCP cu bazele de date | Traseu de învățare practic și cuprinzător, format din 13 laboratoare, pentru integrarea cu PostgreSQL | [Laboratoare](./11-MCPServerHandsOnLabs/README.md) | Avansat | Navigare |
| 11.1 | Introducere | Prezentare generală a MCP cu integrare de baze de date și un caz de utilizare pentru analiza datelor din retail | [Laboratorul 00](./11-MCPServerHandsOnLabs/00-Introduction/README.md) | Avansat | 45–90 min fiecare |
| 11.2 | Arhitectura de bază | Înțelegerea arhitecturii serverului MCP, a straturilor bazei de date și a modelelor de securitate | [Laboratorul 01](./11-MCPServerHandsOnLabs/01-Architecture/README.md) | Avansat | 45–90 min fiecare |
| 11.3 | Securitate și multi-tenancy | Securitatea la nivel de rând, autentificare și acces la date pentru mai mulți locatari | [Laboratorul 02](./11-MCPServerHandsOnLabs/02-Security/README.md) | Avansat | 45–90 min fiecare |
| 11.4 | Configurarea mediului | Configurarea mediului de dezvoltare, Docker și a resurselor Azure | [Laboratorul 03](./11-MCPServerHandsOnLabs/03-Setup/README.md) | Avansat | 45–90 min fiecare |
| 11.5 | Proiectarea bazei de date | Configurarea PostgreSQL, proiectarea schemei pentru retail și date de exemplu | [Laboratorul 04](./11-MCPServerHandsOnLabs/04-Database/README.md) | Avansat | 45–90 min fiecare |
| 11.6 | Implementarea serverului MCP | Construirea unui server cu integrare de baze de date | [Laboratorul 05](./11-MCPServerHandsOnLabs/05-MCP-Server/README.md) | Avansat | 45–90 min fiecare |
| 11.7 | Dezvoltarea instrumentelor | Crearea instrumentelor de interogare a bazei de date și inspectarea schemei | [Laboratorul 06](./11-MCPServerHandsOnLabs/06-Tools/README.md) | Avansat | 45–90 min fiecare |
| 11.8 | Căutare semantică | Implementarea încorporărilor vectoriale cu Azure OpenAI și pgvector | [Laboratorul 07](./11-MCPServerHandsOnLabs/07-Semantic-Search/README.md) | Avansat | 45–90 min fiecare |
| 11.9 | Testare și depanare | Strategii de testare, instrumente de depanare și metode de validare | [Laboratorul 08](./11-MCPServerHandsOnLabs/08-Testing/README.md) | Avansat | 45–90 min fiecare |
| 11.10 | Integrarea cu VS Code | Configurarea integrării MCP cu VS Code și utilizarea AI Chat | [Laboratorul 09](./11-MCPServerHandsOnLabs/09-VS-Code/README.md) | Avansat | 45–90 min fiecare |
| 11.11 | Strategii de implementare | Implementare Docker, Azure Container Apps și considerații privind scalarea | [Laboratorul 10](./11-MCPServerHandsOnLabs/10-Deployment/README.md) | Avansat | 45–90 min fiecare |
| 11.11a | Două replici reale | **Opțional.** Rulează aceeași apelare pe două procese de replică cu un depozit partajat, repornește unul dintre ele, reîncearcă în siguranță și corelează urmele; șablon Azure opțional, cu buget limitat | [Ghid](./11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | Avansat | 45–60 min |
| 11.12 | Monitorizare | Application Insights, înregistrarea în jurnale, monitorizarea performanței | [Laboratorul 11](./11-MCPServerHandsOnLabs/11-Monitoring/README.md) | Avansat | 45–90 min fiecare |
| 11.13 | Cele mai bune practici | Optimizarea performanței, consolidarea securității și sfaturi pentru producție | [Laboratorul 12](./11-MCPServerHandsOnLabs/12-Best-Practices/README.md) | Avansat | 45–90 min fiecare |
| 12 | Instrumente | Conectează serverele MCP la aplicațiile gazdă | [Ghid](./12-tooling/README.md) | Intermediar | 20–40 min |
| 12.1 | Aplicația Copilot | Folosește servere MCP în aplicația Copilot | [Ghid](./12-tooling/01-copilot-app/README.md) | Intermediar | 45–90 min |

## Proiecte de cod exemplu

Alege un exemplu de calculator pentru a începe, apoi explorează implementările practice.

### Exemple de bază pentru calculatorul MCP

| Limbaj | Descriere | Link |
|----------|-------------|------|
| C# | Exemplu de server MCP | [Vezi codul](./03-GettingStarted/samples/csharp/README.md) |
| Java | Calculator MCP | [Vezi codul](./03-GettingStarted/samples/java/calculator/README.md) |
| JavaScript | Demonstrație MCP | [Vezi codul](./03-GettingStarted/samples/javascript/README.md) |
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

MCP este un protocol: un set comun de reguli pentru schimbul de informații. O aplicație MCP **gazdă** este o aplicație care gestionează interacțiunile cu un model și creează un **client** MCP pentru fiecare **server MCP** la care se conectează. Fiecare client comunică cu exact un server. Serverele oferă funcționalități precum instrumente, resurse și prompturi. Modelul în sine nu este clientul MCP.

## Ajutor și resurse

- Folosește [ghidul de studiu](./study_guide.md) pentru o hartă vizuală și trasee de învățare recomandate, [glosarul](./00-Introduction/glossary.md) pentru termenii nefamiliari și [jurnalul modificărilor](./changelog.md) pentru actualizări ale curriculumului.
- Alătură-te [serverului Discord Microsoft Foundry](https://discord.gg/nTYy5BXMWG) pentru a discuta despre MCP sau vizitează [Forumului pentru dezvoltatori Microsoft Foundry](https://aka.ms/foundry/forum) pentru a oferi feedback despre produse și a raporta erori.
- Explorează [documentația MCP](https://modelcontextprotocol.io/) și [comunitatea MCP](https://modelcontextprotocol.io/community/communication).

### Suport pentru mai multe limbi

#### Traduceri întreținute cu ajutorul [Co-op Translator](https://github.com/Azure/co-op-translator)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[Arabă](../ar/README.md) | [Bengaleză](../bn/README.md) | [Bulgară](../bg/README.md) | [Birmaneză (Myanmar)](../my/README.md) | [Chineză (Simplificată)](../zh-CN/README.md) | [Chineză (Tradițională, Hong Kong)](../zh-HK/README.md) | [Chineză (Tradițională, Macao)](../zh-MO/README.md) | [Chineză (Tradițională, Taiwan)](../zh-TW/README.md) | [Croată](../hr/README.md) | [Cehă](../cs/README.md) | [Daneză](../da/README.md) | [Neerlandeză](../nl/README.md) | [Estonă](../et/README.md) | [Finlandeză](../fi/README.md) | [Franceză](../fr/README.md) | [Germană](../de/README.md) | [Greacă](../el/README.md) | [Ebraică](../he/README.md) | [Hindi](../hi/README.md) | [Maghiară](../hu/README.md) | [Indoneziană](../id/README.md) | [Italiană](../it/README.md) | [Japoneză](../ja/README.md) | [Kannada](../kn/README.md) | [Khmeră](../km/README.md) | [Coreeană](../ko/README.md) | [Lituaniană](../lt/README.md) | [Malaeză](../ms/README.md) | [Malayalam](../ml/README.md) | [Marathi](../mr/README.md) | [Nepaleză](../ne/README.md) | [Pidgin nigerian](../pcm/README.md) | [Norvegiană](../no/README.md) | [Persană (Farsi)](../fa/README.md) | [Poloneză](../pl/README.md) | [Portugheză (Brazilia)](../pt-BR/README.md) | [Portugheză (Portugalia)](../pt-PT/README.md) | [Punjabi (Gurmukhi)](../pa/README.md) | [Română](./README.md) | [Rusă](../ru/README.md) | [Sârbă (Chirilică)](../sr/README.md) | [Slovacă](../sk/README.md) | [Slovenă](../sl/README.md) | [Spaniolă](../es/README.md) | [Swahili](../sw/README.md) | [Suedeză](../sv/README.md) | [Tagalog (Filipineză)](../tl/README.md) | [Tamilă](../ta/README.md) | [Telugu](../te/README.md) | [Thailandeză](../th/README.md) | [Turcă](../tr/README.md) | [Ucraineană](../uk/README.md) | [Urdu](../ur/README.md) | [Vietnameză](../vi/README.md)

> **Preferi să clonezi local?**
>
> Acest depozit include traduceri în peste 50 de limbi, ceea ce mărește semnificativ dimensiunea descărcării. Pentru a clona fără traduceri, folosește checkout-ul sparse:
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
> Astfel vei obține tot ce îți trebuie pentru a parcurge cursul, cu o descărcare mult mai rapidă.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

## 🤝 Contribuie la comunitatea de învățare

Acest curriculum devine mai bun datorită contribuțiilor cursanților ca tine! Fie că remediezi o greșeală de scriere, propui o explicație mai clară sau adaugi un exemplu nou, contribuțiile tale îi ajută pe alți începători să reușească.

Mulțumiri Microsoft Valued Professional [Shivam Goyal](https://www.linkedin.com/in/shivam2003/) pentru contribuția cu exemple de cod.

Procesul de contribuție este conceput să fie primitor și să ofere sprijin. Pentru majoritatea contribuțiilor este necesar un Acord de licență pentru contribuitori (CLA), însă instrumentele automate te vor ghida cu ușurință pe parcursul procesului.

## 📜 Învățare cu sursă deschisă

Întregul curriculum este disponibil sub licența MIT [LICENȚĂ](../../LICENSE), ceea ce înseamnă că îl poți folosi, modifica și distribui liber. Astfel ne susții misiunea de a face cunoștințele despre MCP accesibile dezvoltatorilor de pretutindeni.
## 🤝 Ghid de contribuție

Acest proiect primește cu plăcere contribuții și sugestii. Pentru majoritatea contribuțiilor trebuie să accepți un
Acord de licență pentru contribuitori (CLA) prin care declari că ai dreptul să ne acorzi și că ne acorzi efectiv
drepturile de a folosi contribuția ta. Pentru detalii, vizitează <https://cla.opensource.microsoft.com>.

Când trimiți o solicitare de tragere, un bot CLA va stabili automat dacă trebuie să furnizezi
un CLA și va marca solicitarea de tragere în mod corespunzător (de exemplu, verificare de stare, comentariu). Urmează pur și simplu instrucțiunile
furnizate de bot. Va trebui să faci acest lucru o singură dată pentru toate depozitele care folosesc CLA-ul nostru.

Acest proiect a adoptat [Codul de conduită pentru surse deschise Microsoft](https://opensource.microsoft.com/codeofconduct/).
Pentru mai multe informații, consultă [Întrebările frecvente despre Codul de conduită](https://opensource.microsoft.com/codeofconduct/faq/) sau
contactează [opencode@microsoft.com](mailto:opencode@microsoft.com) dacă ai întrebări sau comentarii suplimentare.

---

*Ești gata să începi călătoria MCP? Începe cu [Modulul 00 - Introducere în MCP](./00-Introduction/README.md) și fă primii pași în lumea dezvoltării cu Model Context Protocol!*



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
[![Inteligență artificială Edge pentru începători](https://img.shields.io/badge/Edge%20AI%20for%20Beginners-00B8E4?style=for-the-badge&labelColor=E5E7EB&color=00B8E4)](https://github.com/microsoft/edgeai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![MCP pentru începători](https://img.shields.io/badge/MCP%20for%20Beginners-009688?style=for-the-badge&labelColor=E5E7EB&color=009688)](https://github.com/microsoft/mcp-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Agenți AI pentru începători](https://img.shields.io/badge/AI%20Agents%20for%20Beginners-00C49A?style=for-the-badge&labelColor=E5E7EB&color=00C49A)](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Seria despre inteligența artificială generativă
[![Inteligență artificială generativă pentru începători](https://img.shields.io/badge/Generative%20AI%20for%20Beginners-8B5CF6?style=for-the-badge&labelColor=E5E7EB&color=8B5CF6)](https://github.com/microsoft/generative-ai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Inteligență artificială generativă (.NET)](https://img.shields.io/badge/Generative%20AI%20(.NET)-9333EA?style=for-the-badge&labelColor=E5E7EB&color=9333EA)](https://github.com/microsoft/Generative-AI-for-beginners-dotnet?WT.mc_id=academic-105485-koreyst)
[![Inteligență artificială generativă (Java)](https://img.shields.io/badge/Generative%20AI%20(Java)-C084FC?style=for-the-badge&labelColor=E5E7EB&color=C084FC)](https://github.com/microsoft/generative-ai-for-beginners-java?WT.mc_id=academic-105485-koreyst)
[![Inteligență artificială generativă (JavaScript)](https://img.shields.io/badge/Generative%20AI%20(JavaScript)-E879F9?style=for-the-badge&labelColor=E5E7EB&color=E879F9)](https://github.com/microsoft/generative-ai-with-javascript?WT.mc_id=academic-105485-koreyst)

---
 
### Învățare fundamentală
[![Învățarea automată pentru începători](https://img.shields.io/badge/ML%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=22C55E)](https://aka.ms/ml-beginners?WT.mc_id=academic-105485-koreyst)
[![Știința datelor pentru începători](https://img.shields.io/badge/Data%20Science%20for%20Beginners-84CC16?style=for-the-badge&labelColor=E5E7EB&color=84CC16)](https://aka.ms/datascience-beginners?WT.mc_id=academic-105485-koreyst)
[![Inteligență artificială pentru începători](https://img.shields.io/badge/AI%20for%20Beginners-A3E635?style=for-the-badge&labelColor=E5E7EB&color=A3E635)](https://aka.ms/ai-beginners?WT.mc_id=academic-105485-koreyst)
[![Securitate cibernetică pentru începători](https://img.shields.io/badge/Cybersecurity%20for%20Beginners-F97316?style=for-the-badge&labelColor=E5E7EB&color=F97316)](https://github.com/microsoft/Security-101?WT.mc_id=academic-96948-sayoung)
[![Dezvoltare web pentru începători](https://img.shields.io/badge/Web%20Dev%20for%20Beginners-EC4899?style=for-the-badge&labelColor=E5E7EB&color=EC4899)](https://aka.ms/webdev-beginners?WT.mc_id=academic-105485-koreyst)
[![Internetul obiectelor pentru începători](https://img.shields.io/badge/IoT%20for%20Beginners-14B8A6?style=for-the-badge&labelColor=E5E7EB&color=14B8A6)](https://aka.ms/iot-beginners?WT.mc_id=academic-105485-koreyst)
[![Dezvoltare XR pentru începători](https://img.shields.io/badge/XR%20Development%20for%20Beginners-38BDF8?style=for-the-badge&labelColor=E5E7EB&color=38BDF8)](https://github.com/microsoft/xr-development-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Seria Copilot
[![Programare în pereche cu AI și Copilot](https://img.shields.io/badge/Copilot%20for%20AI%20Paired%20Programming-FACC15?style=for-the-badge&labelColor=E5E7EB&color=FACC15)](https://aka.ms/GitHubCopilotAI?WT.mc_id=academic-105485-koreyst)
[![Copilot pentru C#/.NET](https://img.shields.io/badge/Copilot%20for%20C%23/.NET-FBBF24?style=for-the-badge&labelColor=E5E7EB&color=FBBF24)](https://github.com/microsoft/mastering-github-copilot-for-dotnet-csharp-developers?WT.mc_id=academic-105485-koreyst)
[![Aventura Copilot](https://img.shields.io/badge/Copilot%20Adventure-FDE68A?style=for-the-badge&labelColor=E5E7EB&color=FDE68A)](https://github.com/microsoft/CopilotAdventures?WT.mc_id=academic-105485-koreyst)
<!-- CO-OP TRANSLATOR OTHER COURSES END -->

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->