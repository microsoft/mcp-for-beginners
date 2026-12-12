# Glosar MCP

Folosește acest glosar când întâlnești un termen necunoscut, apoi revino la
[ghidul de studiu](../study_guide.md) sau la [introducere](./README.md).
Definițiile descriu MCP, nu interfața unei anumite aplicații gazdă.
Ultimele trei intrări denumesc produse Microsoft Foundry și un tipar de curs.

Această lecție se referă la [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Referințele la protocol de mai jos au fost verificate la 3 decembrie 2026.

## Găsește un termen

[MCP](#model-context-protocol-mcp), [Gazdă](#host), [Client](#client),
[Server](#server), [LLM](#large-language-model-llm), [Agent](#agent),
[Instrument](#tool), [Resursă](#resource), [Prompt](#prompt),
[Context](#context), [Transport](#transport), [stdio](#stdio),
[HTTP transmisibil în flux](#streamable-http), [SSE](#server-sent-events-sse),
[JSON-RPC](#json-rpc), [Schemă](#schema), [SDK](#software-development-kit-sdk),
[Descoperire](#discovery), [Capacitate](#capability),
[Metadate ale cererii](#request-metadata), [Tipul rezultatului](#result-type),
[Fără stare](#stateless), [Solicitare de informații](#elicitation),
[MRTR](#multi-round-trip-requests-mrtr), [Extensie](#extension),
[Activitate](#task), [Autentificare](#authentication),
[Autorizare](#authorization), [OAuth](#oauth), [Token](#access-token),
[Domeniu de autorizare](#scope), [PKCE](#proof-key-for-code-exchange-pkce),
[JWT](#json-web-token-jwt), [CIMD](#client-id-metadata-document-cimd),
[DCR](#dynamic-client-registration-dcr),
[Injectare de prompt](#prompt-injection), [Adnotare a instrumentului](#tool-annotation),
[Paginare](#pagination), [RAG](#retrieval-augmented-generation-rag),
[Încorporare](#embedding), [Rădăcini](#roots), [Eșantionare](#sampling),
[Foundry Toolkit](#foundry-toolkit), [Foundry Toolbox](#foundry-toolbox),
[Punte MCP](#mcp-bridge)

## Protocolul de context al modelului (MCP)

Un protocol deschis pentru schimbul de context și invocarea capacităților între
aplicații și servere. MCP standardizează granița dintre client și server, nu/interfața
API-ul folosit pentru a apela un model. Începe cu [introducerea](./README.md).

## Gazdă

Aplicația care coordonează interfața cu utilizatorul, accesul la model, permisiunile
și clienții MCP. De exemplu, un editor poate fi o gazdă. Gazda decide dacă
trimite un apel de instrument propus de model; modelul nu este el însuși clientul MCP.

## Client

O componentă de protocol creată de o gazdă pentru a comunica cu un server MCP.
O gazdă poate gestiona mai mulți clienți, fiecare asociat cu un server diferit.
Află care este diferența în [conceptele de bază](../01-CoreConcepts/README.md).

## Server

Un proces local sau un serviciu la distanță care expune capacități MCP, precum instrumente,
resurse și prompturi. Un server de calculator poate oferi un `add` instrument fără să
ruleze un LLM. Încearcă [primul server](../03-GettingStarted/01-first-server/README.md).

## Model lingvistic de mari dimensiuni (LLM)

Un model care procesează și generează limbaj. O aplicație poate oferi unui LLM
descrieri ale instrumentelor și îi poate cere să propună apeluri. Aplicația controlează în continuare
execuția și rezultatele care sunt partajate cu modelul.

## Agent

Un flux de lucru al unei aplicații care folosește un model pentru a ajuta la alegerea acțiunilor în vederea unui obiectiv.
Un agent poate folosi instrumente MCP, dar MCP nu definește bucla sa de planificare și nici
nu îi acordă automat permisiunea de a acționa.

## Instrument

O operație denumită pe care un client o poate invoca cu argumente structurate, cum ar fi
`add(a, b)` sau o căutare în documente. Instrumentele pot avea efecte secundare. O schemă de intrare
descrie argumentele valide; nu stabilește permisiunea de a le executa.

## Resursă

Date expuse de un server printr-un URI, cum ar fi un document sau o schemă de bază de date.
Un șablon de resursă descrie o familie de URI-uri cu parametri. Cunoașterea unui
URI de resursă nu acordă acces la conținutul acesteia.

## Prompt

În utilizarea obișnuită a inteligenței artificiale, intrarea sau instrucțiunile furnizate unui model. Un prompt **MCP**
este un șablon reutilizabil de mesaje furnizat de un server, pe care un client îl poate prelua,
opțional împreună cu argumente. Preluarea unui prompt nu apelează, în sine, un model.
Compară [instrumentele, resursele și prompturile](../04-PracticalImplementation/README.md).

## Context

Informații furnizate pentru a ajuta un model sau o aplicație să îndeplinească o sarcină, precum un
fragment de document sau rezultatul unui instrument. Contextul nu este automat de încredere și
nu prevalează asupra permisiunilor. Explorează
[contextul explicit](../05-AdvancedTopics/mcp-root-contexts/README.md).

## Transport

Mecanismul care transportă mesajele protocolului. MCP definește transporturile stdio și HTTP
transmisibil în flux; ambele transportă aceeași semantică de bază a mesajelor. Consultă prezentarea oficială a
[transporturilor](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports).

## stdio

Intrare standard și ieșire standard, folosite pentru a schimba mesaje cu un subproces
lansat de client. Trimite jurnalele de diagnosticare la ieșirea de eroare standard, (`stderr`),
nu la ieșirea standard a protocolului (`stdout`). Încearcă lecția
[despre stdio](../03-GettingStarted/05-stdio-server/README.md).

## HTTP transmisibil în flux

Transportul HTTP standard pentru MCP. Fiecare mesaj este o solicitare HTTP POST către un
punct final MCP; un răspuns poate fi JSON sau un flux SSE asociat solicitării. Nu
necesită o sesiune de protocol MCP. Încearcă
[transmiterea HTTP în flux](../03-GettingStarted/06-http-streaming/README.md).

## Evenimente trimise de server (SSE)

Un format de răspuns HTTP pentru transmiterea în flux a evenimentelor de la un server. HTTP transmisibil în flux
poate folosi încadrarea SSE; aceasta nu este același lucru cu transportul HTTP+SSE, acum învechit.
Un răspuns SSE nu dovedește că un model transmite în flux text generat.

## JSON-RPC

Un format structurat de mesaje pentru solicitări, răspunsuri, erori și notificări.
MCP folosește JSON-RPC 2.0. O solicitare are un ID pentru a putea fi asociată răspunsului; o
notificare nu solicită un răspuns.

## Schemă

O descriere care poate fi citită automat a unei structuri de date. Schemele de intrare ale instrumentelor folosesc
JSON Schema pentru a descrie argumente, precum proprietățile obligatorii și tipurile numerice.
Validarea verifică structura, nu dacă o operație este autorizată.

## Kit de dezvoltare software (SDK)

O bibliotecă și instrumentele aferente pentru implementarea unui client sau server într-un
limbaj de programare. Versiunile pachetelor SDK și reviziile specificației MCP
sunt identificatori diferiți. Verifică separat dependențele eșantionului și
revizia de protocol acceptată în [Noțiuni introductive](../03-GettingStarted/README.md).

## Descoperire

Găsirea versiunilor și capacităților pe care le anunță un server prin
`server/discover`. Descoperirea nu este autentificare, iar acceptarea declarată a unei funcționalități nu înseamnă
permisiunea de a invoca un instrument. Consultă
[descoperirea serverelor](https://modelcontextprotocol.io/specification/2026-07-28/server/discover).

## Capacitate

O declarație că un client sau server acceptă o funcționalitate. Clienții își includ
capacitățile în fiecare solicitare; serverele și le anunță prin descoperire.
O funcționalitate opțională necesită acceptarea corespunzătoare de ambele părți.
Consultă [arhitectura](https://modelcontextprotocol.io/specification/2026-07-28/architecture).

## Metadate ale cererii

Informații despre protocol transmise într-o solicitare, în `_meta` câmpuri, inclusiv versiunea și capacitățile clientului.
HTTP transmisibil în flux oglindește, de asemenea, anumite câmpuri în antete. Metadatele nu dovedesc identitatea apelantului.
Metadatele nu dovedesc identitatea apelantului.

## Tipul rezultatului

Câmpul `resultType` care identifică tipul rezultatului de protocol reușit,
cum ar fi `complete` sau `input_required`. O eroare JSON-RPC este un răspuns de eroare separat,
nu un rezultat reușit. Află mai multe în
[lecția despre funcționalitățile protocolului](../05-AdvancedTopics/mcp-protocol-features/README.md).

## Fără stare

Fiecare solicitare de protocol este autonomă, fără a depinde de o negociere de inițializare anterioară
sau de o sesiune de protocol. Aplicațiile pot totuși gestiona
explicit starea, de exemplu prin identificatori autorizați. Fără stare nu
înseamnă că fiecare operație poate fi repetată sau că este sigur să o reîncerci.

## Solicitare de informații

O modalitate prin care un server poate solicita informații suplimentare de la utilizator ca parte a unui răspuns.
Gazda prezintă solicitarea și colectează informațiile aprobate. În protocolul actual,
se folosește tiparul MRTR, nu un apel invers nesolicitat de la server.

## Solicitări cu mai multe runde de schimb (MRTR)

Un tipar în care un server returnează `input_required`, clientul obține informațiile
solicitate, iar clientul reîncearcă operația cu răspunsurile la solicitare
și starea opacă a solicitării. Noua solicitare trebuie să fie în continuare autorizată.
Consultă definiția oficială pentru [MRTR](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr).

## Extensie

O completare opțională a MCP care necesită acceptare explicită prin capacități.
Extensiile nu sunt disponibile automat în fiecare gazdă sau server.
Printre exemple se numără Tasks și MCP Apps; consultă prezentarea generală a
[specificației](https://modelcontextprotocol.io/specification/2026-07-28).

## Activitate

În extensia opțională Tasks, o operație de lungă durată reprezentată printr-un
identificator pe care un client îl poate folosi pentru a verifica progresul și a prelua rezultatul.
Nu este același lucru cu un apel obișnuit de instrument sau cu un exercițiu din programă.
Citește [conceptele de bază](../01-CoreConcepts/README.md) înainte de a folosi extensia.

## Autentificare

Stabilirea persoanei sau entității care face o solicitare. De exemplu, validarea unei acreditări
poate stabili identitatea apelantului. Acest lucru este diferit de a decide ce
operație anume poate efectua acea identitate.

## Autorizare

Decizia privind ceea ce poate accesa sau face un apelant autentificat. Aplic-o fiecărei
operații și fiecărei resurse solicitate, nu doar la momentul conectării.
Începe cu [securitatea MCP](../02-Security/README.md).

## OAuth

Un cadru pentru acces delegat prin tokenuri de acces. În fluxul de autorizare HTTP al MCP,
serverul MCP este un server de resurse protejate, iar clientul MCP
obține tokenuri de la un server de autorizare. OAuth, de unul singur, nu este un protocol de
autentificare a utilizatorilor; OpenID Connect adaugă un nivel de identitate.
Consultă [autorizarea MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
și [exercițiul OAuth](../05-AdvancedTopics/mcp-oauth2-demo/README.md).

## Token de acces

O acreditare prezentată unui serviciu protejat. Un server trebuie să valideze
tokenul, inclusiv emitentul, publicul vizat, data expirării și
permisiunile aplicabile. Nu înregistra niciodată tokenurile în jurnale și nu redirecționa
către un alt serviciu, ca scurtătură, un token destinat unui singur serviciu.

## Domeniu de autorizare

O permisiune denumită, solicitată sau acordată printr-un flux de autorizare.
Un domeniu de autorizare limitează accesul; nu înlocuiește verificările pentru anumite date sau
operații. Solicită doar permisiunile necesare.

## Cheie de dovadă pentru schimbul codului (PKCE)

O protecție OAuth care asociază schimbul codului de autorizare cu un secret
generat de client, numit verificator de cod. Solicitarea de autorizare trimite
o provocare derivată; solicitarea de token dovedește cunoașterea verificatorului.
Autorizarea MCP folosește metoda de provocare S256.

## Token web JSON (JWT)

Un format pentru reprezentarea revendicărilor, folosit adesea pentru tokenurile de acces. Un JWT semnat
nu este de încredere doar pentru că poate fi decodificat: verifică-i semnătura, emitentul,
publicul vizat, expirarea și permisiunile aplicabile înainte de a-l accepta.
Consultă [autentificarea simplă](../03-GettingStarted/11-simple-auth/README.md).

## Document de metadate pentru ID-ul clientului (CIMD)

Un document de metadate OAuth al clientului, preluat folosind o adresă URL HTTPS drept ID al clientului.
Serverul de autorizare validează documentul și adresele sale de redirecționare
înregistrate. Documentul descrie un client; nu acordă acces la date.
Consultă [autorizarea MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization).

## Înregistrare dinamică a clientului (DCR)

Un mecanism OAuth pentru înregistrarea programatică a unui client. DCR este învechit
în MCP 2026-07-28; integrările noi ar trebui să folosească documente de metadate pentru ID-ul clientului
sau înregistrarea prealabilă, după caz. Exemplul de
[comparație](../02-Security/samples/cimd-dcr-auth/README.md)
păstrează o cale veche în scop didactic, nu ca opțiune implicită pentru lucrări noi.

## Injectare de prompt

Conținut nedemn de încredere care încearcă să abată un model sau o aplicație de la
instrucțiunile sale prevăzute. O pagină preluată sau rezultatul unui instrument poate conține astfel de
conținut. Tratează textul extern ca date și impune permisiunile în afara modelului.
Explorează [măsurile de securitate](../02-Security/mcp-security-controls.md).

## Adnotare a instrumentului

Indicii de metadate despre un instrument, precum `readOnlyHint`, `destructiveHint`, sau
`idempotentHint`. Indiciile ajută un client să explice sau să gestioneze apelurile; ele nu reprezintă
măsuri de securitate și nici dovada că un instrument este sigur.

## Paginare

Returnarea unei porțiuni limitate dintr-o listă, împreună cu un cursor pentru pagina următoare.
Aceasta limitează dimensiunea răspunsului și le permite clienților să preia restul în mod deliberat.
Încearcă [paginarea](../04-PracticalImplementation/pagination/README.md).

## Generarea augmentată prin recuperare (RAG)

Un tipar de aplicație care preia informații relevante și le furnizează
unui model înainte de a genera un răspuns. MCP poate expune instrumente sau date pentru recuperare,
dar nu definește și nu garantează calitatea unui flux de lucru RAG.
Explorează [laboratoarele despre baze de date și RAG](../11-MCPServerHandsOnLabs/README.md).

## Încorporare vectorială

O reprezentare numerică a conținutului, folosită pentru operațiuni precum căutarea
prin similaritate. Similaritatea nu dovedește corectitudinea și nici permisiunea de a accesa un rezultat.
Încearcă [căutarea semantică](../11-MCPServerHandsOnLabs/07-Semantic-Search/README.md).

## Roots

O funcționalitate MCP depreciată, folosită pentru a descrie locații relevante din sistemul de fișiere.
Roots avea rol informativ, nu era o limită de control al accesului. Pentru lucrări noi, transmite
căi aprobate prin argumentele instrumentelor, URI-uri de resurse sau configurația serverului
și impune controale de acces în mod independent.

## Sampling

O funcționalitate MCP depreciată prin care un server putea solicita generarea de text de la model
de către un client. Aceasta nu înseamnă că generarea obișnuită de text de către model este depreciată.
Pentru integrări noi pe partea de server, folosește un API al unui furnizor de modele
autorizat explicit; consultă [generarea directă prin furnizor](../05-AdvancedTopics/mcp-sampling/README.md).
Registrul oficial al [funcționalităților depreciate](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
face distincția între funcționalitățile depreciate și cele eliminate.

## Foundry Toolkit

Microsoft Foundry Toolkit pentru Visual Studio Code: o extensie pentru construirea
și testarea agenților, modelelor și serverelor MCP în editorul tău. Este un
instrument de dezvoltare, nu un endpoint MCP, deși poate genera cod de pornire
pentru un [Foundry Toolbox](#foundry-toolbox). Nu este un [MCP bridge](#mcp-bridge).
Încearcă lecția despre [Foundry Toolkit](../03-GettingStarted/07-aitk/README.md#toolkit-vs-toolbox-vs-bridge)
sau consultă [prezentarea generală Learn](https://learn.microsoft.com/en-us/azure/foundry/how-to/develop/get-started-projects-visual-studio-code).

## Foundry Toolbox

Un endpoint MCP gestionat într-un proiect Microsoft Foundry. Oferă agenților un singur
endpoint pentru multe instrumente, precum servere MCP, OpenAPI, A2A și căutare web,
și necesită resurse Azure (cu plată)Un instrument marcat `require_approval=always`
nu blochează `tools/call`; codul agentului trebuie să-i ceară mai întâi permisiunea utilizatorului.
Compatibilitatea cu MCP 2026-07-28 nu a fost testată
([#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334)).
Compară [Foundry Toolkit](#foundry-toolkit) și [MCP bridge](#mcp-bridge), sau
consultă [prezentarea generală Toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview).

## MCP bridge

În acest curs, codul gazdă oferă instrumentele unui server MCP unui agent Foundry
sub formă de instrumente de tip funcție. Gazda verifică o listă de permisiuni, îți cere aprobarea pentru fiecare
apel, îl execută cu un client MCP și returnează rezultatul. Acesta este un tipar din curs,
nu un produs Microsoft, și diferă de
[Foundry Toolbox](#foundry-toolbox) și [Foundry Toolkit](#foundry-toolkit).
Consultă [lecția 5.13](../05-AdvancedTopics/mcp-foundry-agent-integration/README.md)
și [apelarea funcțiilor în Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/function-calling).

## Continuă să înveți

Revino la [parcursul de învățare în cinci etape](../study_guide.md#five-stage-learning-path)
sau [conceptele de bază](../01-CoreConcepts/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->