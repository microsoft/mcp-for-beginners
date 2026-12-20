# Ghid de studiu MCP pentru începători

Parcurge cinci etape, de la înțelegerea MCP la crearea, securizarea și aplicarea
propriei integrări. Începe cu [README-ul principal](./README.md), folosește harta lecțiilor
de mai jos pentru a-ți planifica studiul și ține
[glosarul](./00-Introduction/glossary.md) la îndemână pentru termenii necunoscuți.

Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Specificația și punctele de intrare ale programei asociate au fost verificate pe
3 decembrie 2026. Revizia vizată de o lecție nu garantează că fiecare
gazdă sau serviciu extern o acceptă; consultă notele de compatibilitate ale lecției.

## Alege-ți traseul

- **Ești nou în MCP:** Începe cu [Înțelegerea](#stage-1-understand), apoi parcurge
  [Crearea](#stage-2-build), [Securizarea](#stage-3-secure), și
  [Aplicarea](#stage-4-apply) înainte de a alege un subiect din [Aprofundare](#stage-5-go-further) .
- **Traseu rapid opțional:** [00](./00-Introduction/README.md) ->
  [01](./01-CoreConcepts/README.md) ->
  [03.01](./03-GettingStarted/01-first-server/README.md) ->
  [03.02](./03-GettingStarted/02-client/README.md) ->
  [03.13](./03-GettingStarted/13-mcp-inspector/README.md) ->
  [02](./02-Security/README.md).
  **Timp estimat: 180–345 de minute (aproximativ 3–6 ore), fără timpul de configurare.** Acest traseu
  omite lecțiile de creare; revino la ele din [Etapa 2](#stage-2-build) înainte de a
  te baza pe clienți LLM, integrări cu gazde sau transporturi la distanță.
- **Ai creat deja un server local:** Verifică etapele de referință Înțelegerea și Crearea,
  apoi începe cu Securizarea. Alege un singur limbaj, nu toate implementările.
- **Explorezi fără acces la cloud:** Parcurge exercițiile Înțelegerea și cele pentru serverul
  local/și clientul din Crearea. Exercițiile pentru furnizori de modele, furnizori de identitate și
  implementare au condiții prealabile separate; nu configura servicii
  doar pentru a parcurge programa.

## Înainte de a începe

Etapa Înțelegerea nu necesită experiență cu MCP sau un cont cloud. Pentru Crearea, trebuie să te simți confortabil
cu editarea unui fișier și rularea unei comenzi în terminal într-un limbaj acceptat.
Folosește [Noțiuni introductive](./03-GettingStarted/README.md) pentru a pregăti
mediul de execuție, managerul de pachete și editorul limbajului respectiv. Fiecare README de exemplu include propriile
dependențe și comenzi.

O [gazdă](./00-Introduction/glossary.md#host) gestionează accesul la modele și permisiunile;
clienții săi [comunică](./00-Introduction/glossary.md#client) cu
[serverele](./00-Introduction/glossary.md#server). Modelul poate propune un
[apel de instrument](./00-Introduction/glossary.md#tool) , dar nu este clientul MCP.
Începe cu un calculator local înainte de a conecta date reale sau instrumente care pot scrie.

**Nivelurile descriu competențele necesare pentru a începe:** Începător înseamnă că nu ai mai lucrat cu MCP;
intermediar înseamnă că poți crea și inspecta un instrument local; avansat înseamnă că poți
să îl și testezi și să explici limitele autorizării sale.

**Toate duratele sunt estimări de planificare, nu durate măsurate de parcurgere.** Alocă
20–40 de minute pentru lectura unui concept sau studiu de caz, 45–90 de minute pentru o lecție practică obișnuită și
60–120 de minute pentru o integrare avansată. Excepțiile sunt
indicate mai jos. Duratele nu includ instalarea mediului de execuție, descărcările, configurarea serviciilor cloud
și depanarea. Indicii de navigare și soluțiile pentru limbaje alternative
nu sunt lecții suplimentare cu durată estimată.

## Traseu de învățare în cinci etape

| Etapă | Obiectiv | Ești gata să continui când poți... |
| --- | --- | --- |
| [1. Înțelegerea](#stage-1-understand) | Explica protocolul și limitele sale | Să deosebești gazda, clientul, serverul, instrumentul, resursa și promptul. |
| [2. Crearea](#stage-2-build) | Rulezi și inspectezi un server și un client local | Să apelezi un instrument, să-i inspectezi argumentele și rezultatul și să explici transportul. |
| [3. Securizarea](#stage-3-secure) | Protejezi accesul înainte de a partaja o integrare | Să deosebești autentificarea de autorizare și să respingi o operațiune neautorizată. |
| [4. Aplicarea](#stage-4-apply) | Testezi și folosești integrarea într-un scenariu real | Să demonstrezi un test reușit, să explici o eroare și să justifici controalele de implementare. |
| [5. Aprofundare](#stage-5-go-further) | Alegi o specializare sau contribui | Să finalizezi o ramură aleasă și să-i documentezi ipotezele și limitările. |

Fiecare lecție are o singură **etapă principală** mai jos. Numerele folderelor rămân stabile:
ordinea de învățare nu corespunde pur și simplu ordinii directoarelor. Fișierele README cu exemple și soluții
de sprijin aparțin aceleiași etape ca lecția părinte. Referințele și
glosarul pot fi consultate din nou în orice etapă.

## Etapa 1: Înțelegerea

**Condiții de intrare:** Nu este necesară experiență cu MCP. **Nivel:** Începător.
Citește în această ordine; folosește glosarul ca material de referință, nu ca listă de memorat.

| Ordine | Lecție | Timp estimat |
| --- | --- | --- |
| 1 | [00 Introducere](./00-Introduction/README.md) | 20–40 min |
| 2 | [01 Concepte de bază](./01-CoreConcepts/README.md) | 20–40 min |
| 3 | [Specificația 2026-07-28](./01-CoreConcepts/mcp-2026-07-28.md) | 20–40 min |

**Etapă de referință:** Descrie cum folosește o gazdă un client pentru a apela un server și oferă
câte un exemplu de [resursă](./00-Introduction/glossary.md#resource),
[prompt](./00-Introduction/glossary.md#prompt)și instrument. Explică de ce o
descriere a instrumentului nu acordă permisiunea de a-l executa. Continuă cu etapa Crearea.

## Etapa 2: Crearea

**Condiții de intrare:** Etapa de referință Înțelegerea și un mediu de programare configurat.
**Nivel:** Începător. Începe cu
[configurarea mediului](./03-GettingStarted/README.md), apoi urmează ordinea de bază.
Clientul LLM necesită configurația furnizorului descrisă în acea lecție;
nu introduce acreditările în fișierele sursă.

| Ordine | Lecție | Timp estimat |
| --- | --- | --- |
| 1 | [03.01 Primul tău server](./03-GettingStarted/01-first-server/README.md) | 45–90 min |
| 2 | [03.02 Client](./03-GettingStarted/02-client/README.md) | 45–90 min |
| 3 | [03.03 Client cu LLM](./03-GettingStarted/03-llm-client/README.md) | 45–90 min |
| 4 | [03.04 Integrarea cu VS Code](./03-GettingStarted/04-vscode/README.md) | 45–90 min |
| 5 | [03.05 Transport stdio](./03-GettingStarted/05-stdio-server/README.md) | 45–90 min |
| 6 | [03.06 Streamable HTTP](./03-GettingStarted/06-http-streaming/README.md) | 45–90 min |
| 7 | [03.13 MCP Inspector](./03-GettingStarted/13-mcp-inspector/README.md) | 30–45 min |
| Opțional | [03.07 Microsoft Foundry Toolkit](./03-GettingStarted/07-aitk/README.md) | 45–90 min |
| Opțional | [03.12 Configurarea gazdelor MCP](./03-GettingStarted/12-mcp-hosts/README.md) | 45–90 min |
| Opțional – necesită cloud | [03.16 Ce este Foundry Toolbox?](./03-GettingStarted/16-foundry-toolbox/README.md) (Azure, resurse cu plată) | 30–45 min |

Pentru 03.02, [exemplele complete de client](./03-GettingStarted/02-client/complete_examples.md)
sunt materiale de sprijin opționale, nu încă o etapă de bază cu timp estimat.

Lecțiile opționale sunt exerciții alternative de utilizare a/instrumentelor gazdei, nu condiții prealabile
pentru toate lecțiile ulterioare. Respectă cerințele indicate privind editorul și contul.
Dacă nu ai un cont la un furnizor de modele, parcurge mai întâi exercițiile pentru serverul local și/client
și lucrul cu transportul, apoi revino mai târziu la exercițiul LLM.

Pentru Inspector, folosește versiunea corectată 2.18.0 și selectează protocolul modern.
Dacă registrul tău nu are această versiune,
[ghidul Inspector](./03-GettingStarted/13-mcp-inspector/README.md) include un link către o alternativă CLI
compilată din sursă. Nu o înlocui cu versiunea afectată 2.17.0.

**Etapă de referință:** Efectuează un apel de calculator prin clientul tău, inspectează rezultatul
și explică diferența dintre [stdio](./00-Introduction/glossary.md#stdio) și
[Streamable HTTP](./00-Introduction/glossary.md#streamable-http).
Dacă dorești, exersează acum verificările locale din [03.08 Testare](./03-GettingStarted/08-testing/README.md)
; etapa principală a acestei lecții este Aplicarea. Păstrează local exemplele fără autentificare,
apoi continuă cu Securizarea înainte de a folosi date sensibile sau de a partaja un server.

## Etapa 3: Securizarea

**Condiții de intrare:** Etapa de referință Crearea. **Nivel:** Intermediar pentru activitățile practice;
prezentarea generală a securității este accesibilă începătorilor. Lecturile de sprijin au
nivelurile lor indicate mai jos.
Citește prezentarea generală înainte de a adăuga acreditări aplicației tale.

| Ordine | Lecție | Timp estimat |
| --- | --- | --- |
| 1 | [02 Prezentare generală a securității](./02-Security/README.md) | 20–40 min |
| 2 | [03.11 Autentificare simplă](./03-GettingStarted/11-simple-auth/README.md) | 60–120 min |
| 3 | [05 Autorizare OAuth](./05-AdvancedTopics/mcp-oauth2-demo/README.md) | 60–120 min |
| 4 | [05 Microsoft Entra ID](./05-AdvancedTopics/mcp-security-entra/README.md) | 60–120 min |

Exercițiul Entra necesită configurația aplicației/închiriantului, descrisă în fișierul
README. Dacă nu ai acest acces, poți citi despre proiectare fără să configurezi nimic.
Autentificarea de bază sau o demonstrație independentă cu
[JWT](./00-Introduction/glossary.md#json-web-token-jwt) nu înlocuiește
fluxul de autorizare HTTP al MCP.

Folosește la nevoie aceste lecturi de sprijin; toate aparțin etapei Securizarea. Listele de verificare pentru
mediul enterprise sunt referințe opționale, nu condiții prealabile pentru un prim server local.

| Lectură sau exercițiu | Nivel | Timp estimat |
| --- | --- | --- |
| [Cele mai bune practici de securitate](./02-Security/mcp-security-best-practices.md) | Intermediar până la avansat | 30 min |
| [Controale de securitate](./02-Security/mcp-security-controls.md) | Avansat | 40 min |
| [Ghid de referință rapidă pentru cele mai bune practici](./02-Security/mcp-best-practices.md) | Intermediar | 30 min |
| [Concepte Azure Content Safety](./02-Security/azure-content-safety.md) | Începător până la intermediar | 20 min |
| [Implementarea Azure Content Safety](./02-Security/azure-content-safety-implementation.md) (referință de proiectare) | Intermediar | 20 min |
| [Comparație între CIMD și DCR vechi](./02-Security/samples/cimd-dcr-auth/README.md) | Avansat | 60–120 min |

[CIMD](./00-Introduction/glossary.md#client-id-metadata-document-cimd) descrie
metadatele clientului; [DCR](./00-Introduction/glossary.md#dynamic-client-registration-dcr)
este alternativa de înregistrare învechită.

**Etapă de referință:** Explică diferența dintre [autentificare](./00-Introduction/glossary.md#authentication)
și [autorizare](./00-Introduction/glossary.md#authorization), identifică
serviciul pentru care este destinat un token de acces și demonstrează respingerea unei solicitări
neautorizate în exercițiul local. Lecțiile OAuth și Entra sunt incluse
aici, deși sunt stocate în modulul 05. Revino la ele înainte de lecția despre
implementare și de orice integrare de aprofundare care depinde de identitate.

## Etapa 4: Aplicarea

**Condiții de intrare:** Etapa de referință Securizarea. **Nivel:** Intermediar.
Revino la modulul 03 pentru testare și implementare, apoi aplică aceste competențe în
modulul 04, consultă modulul 08 despre fiabilitate și alege un studiu de caz din modulul 09.
Implementarea necesită condițiile prealabile specifice platformei, menționate în lecția respectivă, și poate
implica taxe; un proiect de implementare nu dovedește că un mediu este pregătit.

| Ordine | Lecție | Timp estimat |
| --- | --- | --- |
| 1 | [03.08 Testare](./03-GettingStarted/08-testing/README.md) | 45–90 min |
| 2 | [03.09 Implementare](./03-GettingStarted/09-deployment/README.md) | 60–120 min |
| 3 | [04 Implementare practică](./04-PracticalImplementation/README.md) | 60–120 min |
| 4 | [04 Paginare](./04-PracticalImplementation/pagination/README.md) | 45–90 min |
| Exercițiu opțional | [04 Memorare în cache](./04-PracticalImplementation/caching/README.md) | 30–45 min |
| 5 | [08 Cele mai bune practici](./08-BestPractices/README.md) | 20–40 min |
| Exercițiu opțional | [08 Sidecar-uri pentru fiabilitate](./08-BestPractices/reliability-sidecars/README.md) | 60–120 min |
| Exercițiu opțional | [08 Proiectarea instrumentelor](./08-BestPractices/tool-design/README.md) | 60–90 min |
| 6 | [09 Prezentare generală a studiilor de caz](./09-CaseStudy/README.md) | 20–40 min |

Alege un studiu de caz după exercițiile de bază. Acestea sunt alternative, nu o
cerință de a implementa fiecare serviciu menționat:

| Studiu de caz | Timp estimat |
| --- | --- |
| [Agenți de turism](./09-CaseStudy/travelagentsample.md) | 20–40 min |
| [Azure DevOps și YouTube](./09-CaseStudy/UpdateADOItemsFromYT.md) | 20–40 min |
| [Preluarea documentației, planuri de studiu și integrarea cu editorul](./09-CaseStudy/docs-mcp/README.md) | 45–90 min |
| [Azure API Management](./09-CaseStudy/apimsample.md) | 20–40 min |
| [Registrul MCP GitHub](./09-CaseStudy/README.md#7-github-mcp-registry--accelerating-agentic-integration) | 20–40 min |
| [Publicare pe rețelele sociale](./09-CaseStudy/publora-social-publishing.md) | 20–40 min |

**Punct de verificare:** Execută verificările pentru exemplul ales, explică o
eroare așteptată și identifică cerințele privind serviciile externe și permisiunile.
Înainte de a-l partaja, revino la Securitate și repetă Testarea după modificările
de configurare. Continuă cu o ramură de aprofundare; nu trebuie să parcurgi toate ramurile.

## Etapa 5: Aprofundare

**Nivel de intrare:** Aplică punctul de verificare, plus condițiile preliminare de mai jos pentru ramură.
Alege subiectele care îți susțin obiectivul, în loc să parcurgi toate lecțiile avansate
în ordinea din director. Indexul [subiectelor avansate](./05-AdvancedTopics/README.md)
și [indexul exemplelor](./05-AdvancedTopics/samples/README.md) fac legătura dintre lecturi și
implementările acestora. OAuth și Entra rămân incluse în Securitate.

### Extinde-ți implementarea

**Nivel:** Avansat. Folosește serverul local testat ca punct de plecare.
Subiectele care folosesc furnizori necesită acreditările și resursele menționate în fiecare
lecție; generarea directă de către furnizor nu este caracteristica MCP Sampling depreciată.
Pentru exercițiul de generare directă, alege o implementare acceptată, compatibilă
cu Responses API și setările pentru efortul de raționare. Verifică cerințele preliminare și
costurile lecției; testele locale nu necesită un cont cloud.

| Lecție | Cerințe preliminare sau subiect suplimentar | Durată estimată |
| --- | --- | --- |
| [03.10 Utilizare avansată a serverului](./03-GettingStarted/10-advanced/README.md) | Instrumente, resurse și prompturi | 60–120 min |
| [03.14 Întreabă un utilizator sau un model (mutată)](./03-GettingStarted/14-sampling/README.md) | Păstrată pentru marcajele vechi; trimite la 3.18 (întreabă un utilizator) și 5.6 sau 3.3 (întreabă un model) | 5 min |
| [03.15 Aplicații MCP](./03-GettingStarted/15-mcp-apps/README.md) | Gazdă compatibilă cu suport pentru aplicații | 60–120 min |
| [03.16 Ce este Foundry Toolbox?](./03-GettingStarted/16-foundry-toolbox/README.md) (opțional – necesită cloud) | Abonament Azure și un proiect Foundry cu un toolbox (resurse plătite) | 30–45 min |
| [03.17 Cereri fără stare și handle-uri explicite](./03-GettingStarted/17-stateless-core/README.md) | Primele lecții despre server și/client; Python, TypeScript sau C# (Portările pentru Java și Rust acoperă doar schimbul de bază); fără dependență de cloud | 45–60 min |
| [03.18 Intrare de la utilizator în mai multe runde](./03-GettingStarted/18-multi-round-trip/README.md) | Cereri fără stare; Python, TypeScript sau C#; intrare locală nesensibilă; modul URL în Python, cu un client Java echivalent pentru modul URL | 45–60 min |
| [03.19 Abonamente și evenimente de modificare](./03-GettingStarted/19-subscriptions/README.md) | Cereri fără stare și laboratorul de memorare în cache; doar Python; fără dependență de cloud | 30–45 min |
| [03.20 Migrează un peer din noiembrie și demonstrează ce protocol a rulat](./03-GettingStarted/20-migrate-legacy-peer/README.md) | Cereri fără stare; laborator Python, cu fișe de migrare pentru Python, TypeScript, C#, Java și Rust; fără dependență de cloud | 60–75 min |
| [05 Integrarea cu Azure](./05-AdvancedTopics/mcp-integration/README.md) | Configurarea Azure pentru lucrul în timp real | 60–120 min |
| [05 Multimodalitate](./05-AdvancedTopics/mcp-multi-modality/README.md) | Suportul furnizorului de/modele pentru mediile selectate | 60–120 min |
| [05 Anexă privind proiectarea implementării OAuth](./05-AdvancedTopics/mcp-oauth2-demo/apimoauth.md) (opțional) | [Lecție OAuth locală](./05-AdvancedTopics/mcp-oauth2-demo/README.md) și [studii de caz](./09-CaseStudy/README.md) | 60–120 min |
| [05 Context explicit](./05-AdvancedTopics/mcp-root-contexts/README.md) | URI-uri de resurse și autorizare | 60–120 min |
| [05 Rutare](./05-AdvancedTopics/mcp-routing/README.md) | Gestionarea cererilor și schemele instrumentelor | 60–120 min |
| [05 Apelează direct un model](./05-AdvancedTopics/mcp-sampling/README.md) | Configurarea explicită a furnizorului de modele, limite de cost și consimțământ | 60–120 min |
| [05 Scalare](./05-AdvancedTopics/mcp-scaling/README.md) | Aplică lecțiile despre fiabilitate și implementare | 60–120 min |
| [05 Consolidarea securității](./05-AdvancedTopics/mcp-security/README.md) | Revino mai întâi la Securitate | 60–120 min |
| [05 Exemplu de instrument pentru căutare web](./05-AdvancedTopics/web-search-mcp/README.md) | Acreditări SerpAPI pentru căutare în timp real | 60–120 min |
| [05 Transmitere în flux în timp real](./05-AdvancedTopics/mcp-realtimestreaming/README.md) | HTTP transmisibil în flux și anulare | 60–120 min |
| [05 Căutare în timp real](./05-AdvancedTopics/mcp-realtimesearch/README.md) | Flux de lucru pentru căutare și gestionarea rezultatelor | 60–120 min |
| [05 Integrarea agentului Foundry](./05-AdvancedTopics/mcp-foundry-agent-integration/README.md) | Configurarea Foundry pentru integrarea în timp real | 60–120 min |
| [05 Ingineria contextului](./05-AdvancedTopics/mcp-contextengineering/README.md) | Context explicit și rezultate ale instrumentelor | 60–120 min |
| [05 Transporturi personalizate](./05-AdvancedTopics/mcp-transport/README.md) | Transporturi standard și JSON-RPC | 60–120 min |
| [05 Funcționalități ale protocolului](./05-AdvancedTopics/mcp-protocol-features/README.md) | Descoperire, metadate și erori | 60–120 min |
| [05 Raționament adversarial multi-agent](./05-AdvancedTopics/mcp-adversarial-agents/README.md) | Orchestrarea agenților și acces limitat la instrumente | 60–120 min |
| [05.18 Agent găzduit cu Foundry Toolbox](./05-AdvancedTopics/mcp-foundry-toolbox/README.md) (opțional – necesită cloud) | Lecția 03.16; abonament Azure, proiect Foundry cu un toolbox și un model implementat (resurse plătite); doar Python sau .NET | 60–90 min |
| [05.19 Extensii beta: Skills, Server Cards și Events](./05-AdvancedTopics/mcp-beta-extensions/README.md) (opțional) | Funcționalități ale protocolului; doar Python; dispozitiv local de testare Events în modul de interogare | 45–60 min |
| [05.20 Extensia Tasks: returnează o sarcină, nu o promisiune](./05-AdvancedTopics/mcp-tasks/README.md) | Funcționalități ale protocolului; Python sau C#; depozit local de sarcini | 60–75 min |
| [05.21 Politica gateway-ului: autorizează cererea pe care gateway-ul o transmite efectiv](./05-AdvancedTopics/mcp-gateway-policy/README.md) | Cereri fără stare și noțiuni de bază OAuth; Python sau TypeScript; emitent local; politica APIM opțională nu se aplică | 75–90 min |
| [05.22 Autentificare pentru întreprinderi: cine a emis acest token și pentru cine?](./05-AdvancedTopics/mcp-enterprise-auth/README.md) | Noțiuni de bază OAuth și lecția despre [securitate](./02-Security/README.md); Python sau TypeScript; doar emitenți locali, fără tenant Entra sau Okta | 60–90 min |

### Învață de la comunitate

**Nivel:** Intermediar. Vino cu o întrebare concretă sau o mică modificare de discutat.
Citește 06, apoi 07; folosește ghidul serverelor ca referință, nu ca o aprobare
a fiecărei integrări enumerate.

| Lecție | Durată estimată |
| --- | --- |
| [06 Contribuții ale comunității](./06-CommunityContributions/README.md) | 20–40 min |
| [06 Descoperirea nu înseamnă încredere](./06-CommunityContributions/discover-vs-trust/README.md) | 45–60 min |
| [07 Lecții din adoptarea timpurie](./07-LessonsfromEarlyAdoption/README.md) | 20–40 min |
| [07 Ghidul Microsoft pentru serverele MCP](./07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md) | 20–40 min |

### Construiește un flux de lucru complet

**Nivel:** Intermediar. Urmează condițiile preliminare pentru
[modulul 10](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md)
pentru Python, Git, editor și exercițiile cu/modelul de browser selectat.
Parcurge aceste laboratoare în ordine:

| Laborator | Durată estimată |
| --- | --- |
| [10.1 Explorează modele și agenți](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab1/README.md) | 45–90 min |
| [10.2 Conectează un agent de browser](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/README.md) | 45–90 min |
| [10.3 Construiește un server meteo](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md) | 45–90 min |
| [10.4 Automatizează un flux de lucru pentru dezvoltare](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/README.md) | 45–90 min |

### Adaugă recuperarea datelor din baza de date

**Nivel:** Avansat. Folosește prezentarea generală a laboratorului despre
[baze de date și RAG](./11-MCPServerHandsOnLabs/README.md)
pentru a alege exercițiile offline sau lucrul cu PostgreSQL configurat și/Azure.
Învață despre [RAG](./00-Introduction/glossary.md#retrieval-augmented-generation-rag)
și [înglobări](./00-Introduction/glossary.md#embedding) ca noțiuni pentru aplicații,
nu ca primitive MCP suplimentare. Urmează laboratoarele în ordine; acestea construiesc o singură aplicație.

| Laborator | Durată estimată |
| --- | --- |
| [11.00 Introducere](./11-MCPServerHandsOnLabs/00-Introduction/README.md) | 45–90 min |
| [11.01 Arhitectură](./11-MCPServerHandsOnLabs/01-Architecture/README.md) | 45–90 min |
| [11.02 Securitate](./11-MCPServerHandsOnLabs/02-Security/README.md) | 45–90 min |
| [11.03 Configurare](./11-MCPServerHandsOnLabs/03-Setup/README.md) | 45–90 min |
| [11.04 Bază de date](./11-MCPServerHandsOnLabs/04-Database/README.md) | 45–90 min |
| [11.05 Server MCP](./11-MCPServerHandsOnLabs/05-MCP-Server/README.md) | 45–90 min |
| [11.06 Instrumente](./11-MCPServerHandsOnLabs/06-Tools/README.md) | 45–90 min |
| [11.07 Căutare semantică](./11-MCPServerHandsOnLabs/07-Semantic-Search/README.md) | 45–90 min |
| [11.08 Testare](./11-MCPServerHandsOnLabs/08-Testing/README.md) | 45–90 min |
| [11.09 VS Code](./11-MCPServerHandsOnLabs/09-VS-Code/README.md) | 45–90 min |
| [11.10 Implementare](./11-MCPServerHandsOnLabs/10-Deployment/README.md) | 45–90 min |
| [11.10 Opțional: două replici reale](./11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | 45–60 min |
| [11.11 Monitorizare](./11-MCPServerHandsOnLabs/11-Monitoring/README.md) | 45–90 min |
| [11.12 Practici recomandate](./11-MCPServerHandsOnLabs/12-Best-Practices/README.md) | 45–90 min |

### Explorează o altă gazdă

**Nivel:** Intermediar. Consultă prezentarea generală a
[instrumentelor](./12-tooling/README.md) și verifică revizia protocolului acceptată de gazdă și
modelul de permisiuni înainte de a conecta un server.

| Lecție | Durată estimată |
| --- | --- |
| [12.01 MCP în aplicația GitHub Copilot](./12-tooling/01-copilot-app/README.md) | 45–90 min |

**Punct de verificare:** Explică ce adaugă ramura selectată, reproduce exercițiul
local, dacă este disponibil, și deosebește dispozitivele locale de testare de comportamentul
furnizorului în timp real. Revino la Testare și Securitate ori de câte ori modifici transporturile,
acreditările, accesul la date sau efectele secundare.

## Continuă să înveți

Folosește [glosarul](./00-Introduction/glossary.md) pentru definiții,
[documentația oficială MCP](https://modelcontextprotocol.io/) pentru îndrumări despre protocol,
iar [organizația MCP de pe GitHub](https://github.com/modelcontextprotocol)
pentru dezvoltarea SDK-urilor și a specificației.

Pentru a contribui cu o mică îmbunătățire, urmează
[Contribuții ale comunității](./06-CommunityContributions/README.md).
Programa include exemple specifice fiecărui limbaj, ilustrații ale codului sursă și
traduceri generate automat; folosește lecția în limba engleză și fișierul README al exemplului
ca punct de plecare pentru o modificare a codului sursă.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->