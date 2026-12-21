# Glosar MCP

Folosește acest glosar când întâlnești un termen necunoscut, apoi revino la
[ghidul de studiu](../study_guide.md) sau la [introducere](./README.md).
Definițiile descriu MCP, nu interfața unei anumite aplicații gazdă.
Ultimele trei intrări denumesc produse Microsoft Foundry și un tipar de curs.

Această lecție se referă la [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Referințele de protocol de mai jos au fost verificate la 3 decembrie 2026.

## Găsește un termen

[MCP](#model-context-protocol-mcp), [Gazdă](#host), [Client](#client),
[Server](#server), [LLM](#large-language-model-llm), [Agent](#agent),
[Instrument](#tool), [Resursă](#resource), [Prompt](#prompt),
[Context](#context), [Transport](#transport), [stdio](#stdio),
[HTTP cu flux continuu](#streamable-http), [SSE](#server-sent-events-sse),
[JSON-RPC](#json-rpc), [Schemă](#schema), [SDK](#software-development-kit-sdk),
[Descoperire](#discovery), [Capacitate](#capability),
[Metadate ale cererii](#request-metadata), [Tipul rezultatului](#result-type),
[Fără stare](#stateless), [Solicitare de informații](#elicitation),
[MRTR](#multi-round-trip-requests-mrtr), [Extensie](#extension),
[Sarcină](#task), [Autentificare](#authentication),
[Autorizare](#authorization), [OAuth](#oauth), [Token](#access-token),
[Domeniu de autorizare](#scope), [PKCE](#proof-key-for-code-exchange-pkce),
[JWT](#json-web-token-jwt), [CIMD](#client-id-metadata-document-cimd),
[DCR](#dynamic-client-registration-dcr),
[Injectare de prompt](#prompt-injection), [Adnotare a instrumentului](#tool-annotation),
[Paginare](#pagination), [RAG](#retrieval-augmented-generation-rag),
[Încorporare](#embedding), [Rădăcini](#roots), [Eșantionare](#sampling),
[Foundry Toolkit](#foundry-toolkit), [Foundry Toolbox](#foundry-toolbox),
[Punte MCP](#mcp-bridge)

## Model Context Protocol (MCP)

Un protocol deschis pentru schimbul de context și invocarea capacităților între
aplicații și servere. MCP standardizează limita dintre client și/server, nu
API-ul folosit pentru a apela un model. Începe cu [introducere](./README.md).

## Gazdă

Aplicația care coordonează interfața utilizatorului, accesul la model, permisiunile
și clienții MCP. De exemplu, un editor poate fi o gazdă. Gazda decide dacă
trimite un apel de instrument propus de model; modelul nu este el însuși clientul MCP.

## Client

O componentă de protocol creată de o gazdă pentru a comunica cu un server MCP.
O gazdă poate gestiona mai mulți clienți, fiecare asociat unui server diferit.
Află care este distincția în [conceptele de bază](../01-CoreConcepts/README.md).

## Server

Un proces local sau un serviciu la distanță care expune capacități MCP, precum instrumente,
resurse și prompturi. Un server de calculator poate oferi un `add` instrument fără
să ruleze un LLM. Încearcă [primul server](../03-GettingStarted/01-first-server/README.md).

## Model lingvistic de mari dimensiuni (LLM)

Un model care procesează și generează limbaj. O aplicație îi poate furniza unui LLM
descrieri ale instrumentelor și îi poate cere să propună apeluri. Aplicația controlează în continuare
execuția și informațiile partajate cu modelul.

## Agent

Un flux de lucru al unei aplicații care folosește un model pentru a ajuta la alegerea acțiunilor necesare atingerii unui obiectiv.
Un agent poate folosi instrumente MCP, dar MCP nu definește bucla sa de planificare și nici nu îi
acordă automat permisiunea de a acționa.

## Instrument

O operație denumită pe care un client o poate invoca cu argumente structurate, precum
`add(a, b)` sau o căutare de documente. Instrumentele pot avea efecte secundare. O schemă de intrare
descrie argumentele valide; nu stabilește permisiunea de a le executa.

## Resursă

Date expuse de un server printr-un URI, precum un document sau o schemă de bază de date.
Un șablon de resursă descrie o familie de URI-uri cu parametri. Cunoașterea unui
URI de resursă nu acordă acces la conținutul acesteia.

## Prompt

În utilizarea obișnuită a inteligenței artificiale, intrarea sau instrucțiunile furnizate unui model. Un **prompt MCP**
este un șablon reutilizabil de mesaj, furnizat de server, pe care un client îl poate prelua,
eventual împreună cu argumente. Preluarea unui prompt nu apelează, prin ea însăși, un model.
Compară [instrumentele, resursele și prompturile](../04-PracticalImplementation/README.md).

## Context

Informații furnizate pentru a ajuta un model sau o aplicație să îndeplinească o sarcină, precum un
extras dintr-un document sau rezultatul unui instrument. Contextul nu este automat de încredere și
nu prevalează asupra permisiunilor. Explorează
[contextul explicit](../05-AdvancedTopics/mcp-root-contexts/README.md).

## Transport

Mecanismul care transportă mesajele de protocol. MCP definește legăturile stdio și HTTP cu flux continuu;
ambele transportă aceeași semantică de bază a mesajelor. Consultă prezentarea generală oficială a
[transportului](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports).

## stdio

Intrarea standard și ieșirea standard, folosite pentru schimbul de mesaje cu un
subproces lansat de client. Trimite jurnalele de diagnosticare la ieșirea standard de eroare, (`stderr`),
nu la ieșirea standard a protocolului (`stdout`). Încearcă lecția despre
[stdio](../03-GettingStarted/05-stdio-server/README.md).

## HTTP cu flux continuu

Transportul HTTP standard pentru MCP. Fiecare mesaj este o cerere HTTP POST către un
punct final MCP; răspunsul poate fi JSON sau un flux SSE asociat cererii. Nu
necesită o sesiune de protocol MCP. Încearcă
[fluxul HTTP](../03-GettingStarted/06-http-streaming/README.md).

## Evenimente trimise de server (SSE)

Un format de răspuns HTTP pentru transmiterea în flux a evenimentelor de la un server. HTTP cu flux continuu
poate folosi încadrarea SSE; aceasta nu este același lucru cu transportul HTTP+SSE, acum învechit.
Un răspuns SSE nu dovedește că un model transmite în flux text generat.

## JSON-RPC

Un format de mesaj structurat pentru cereri, răspunsuri, erori și notificări.
MCP folosește JSON-RPC 2.0. O cerere are un ID pentru a putea asocia răspunsul cu aceasta; o
notificare nu solicită un răspuns.

## Schemă

O descriere care poate fi citită automat a unei structuri de date. Schemele de intrare ale instrumentelor folosesc
JSON Schema pentru a descrie argumente, precum proprietățile obligatorii și tipurile numerice.
Validarea verifică structura, nu dacă o operație este autorizată.

## Kit de dezvoltare software (SDK)

O bibliotecă și instrumentele aferente pentru implementarea unui client sau server într-un
limbaj de programare. Versiunile pachetelor SDK și reviziile specificației MCP
sunt identificatori diferiți. Verifică separat dependențele exemplului și revizia de protocol
acceptată în [Noțiuni introductive](../03-GettingStarted/README.md).

## Descoperire

Identificarea versiunilor și capacităților anunțate de un server prin
`server/discover`. Descoperirea nu este autentificare, iar compatibilitatea anunțată nu înseamnă că există
permisiunea de a invoca un instrument. Consultă
[descoperirea serverelor](https://modelcontextprotocol.io/specification/2026-07-28/server/discover).

## Capacitate

O declarație că un client sau server acceptă o funcționalitate. Clienții își includ
capacitățile în fiecare cerere; serverele și le anunță prin procesul de descoperire.
O funcționalitate opțională necesită suportul corespunzător de ambele părți.
Consultă [arhitectura](https://modelcontextprotocol.io/specification/2026-07-28/architecture).

## Metadate ale cererii

Informații de protocol transmise într-o cerere, în `_meta` câmpuri, inclusiv
versiunea și capacitățile clientului. HTTP cu flux continuu reflectă și anumite câmpuri
în anteturi. Metadatele nu dovedesc identitatea apelantului.

## Tipul rezultatului

Câmpul `resultType` care identifică tipul rezultatului de protocol obținut cu succes,
precum `complete` sau `input_required`. O eroare JSON-RPC este o eroare separată
de răspuns, nu un rezultat reușit. Află mai multe în
[lecția despre funcționalitățile protocolului](../05-AdvancedTopics/mcp-protocol-features/README.md).

## Fără stare

Fiecare cerere de protocol este autonomă, fără să depindă de o inițializare anterioară
sau de o sesiune de protocol. Aplicațiile pot gestiona totuși explicit
starea, de exemplu prin identificatori autorizați. Fără stare nu înseamnă
că orice operație poate fi repetată sau reîncercată în siguranță.

## Solicitare de informații

O modalitate prin care un server solicită informații suplimentare de la utilizator în cadrul unui răspuns.
Gazda prezintă solicitarea și colectează informațiile aprobate. În protocolul actual,
se folosește tiparul MRTR, nu un apel invers nesolicitat de la server.

## Cereri cu mai multe dus-întors (MRTR)

Un tipar în care un server returnează `input_required`, clientul obține
informațiile solicitate, iar clientul reîncearcă operația cu răspunsurile la solicitări
și starea opacă a cererii. Noua cerere trebuie în continuare autorizată.
Consultă [definiția MRTR](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr).

## Extensie

O adăugire opțională la MCP care necesită suport explicit prin capacități.
Extensiile nu sunt disponibile automat în fiecare gazdă sau server.
Printre exemple se numără Tasks și MCP Apps; consultă
[prezentarea generală a specificației](https://modelcontextprotocol.io/specification/2026-07-28).

## Sarcină

În extensia opțională Tasks, o operație de lungă durată reprezentată printr-un
identificator pe care un client îl poate folosi pentru a verifica progresul și a prelua rezultatul.
Aceasta nu este același lucru cu un apel obișnuit de instrument sau un exercițiu din programă.
Citește [conceptele de bază](../01-CoreConcepts/README.md) înainte de a folosi extensia.

## Autentificare

Stabilirea identității persoanei sau entității care face o cerere. De exemplu, validarea unei acreditări
poate stabili identitatea apelantului. Acest lucru diferă de stabilirea operației
pe care acea identitate o poate efectua.

## Autorizare

Stabilirea resurselor sau acțiunilor la care un apelant autentificat poate avea acces. Aplică autorizarea fiecărei
operații și resurse solicitate, nu doar la momentul conectării.
Începe cu [securitatea MCP](../02-Security/README.md).

## OAuth

Un cadru pentru acces delegat, bazat pe tokenuri de acces. În fluxul de
autorizare HTTP din MCP, serverul MCP este un server de resurse protejate, iar clientul MCP
obține tokenuri de la un server de autorizare. OAuth nu este, prin el însuși, un protocol de
autentificare a utilizatorilor; OpenID Connect adaugă un nivel de identitate.
Consultă [autorizarea MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
și [exercițiul OAuth](../05-AdvancedTopics/mcp-oauth2-demo/README.md).

## Token de acces

O acreditare prezentată unui serviciu protejat. Un server trebuie să valideze
tokenul, inclusiv emitentul, publicul vizat, expirarea și
permisiunile aplicabile. Nu înregistra niciodată tokenuri în jurnale și nu redirecționa ca soluție rapidă un token destinat unui serviciu către
un alt serviciu.

## Domeniu de autorizare

O permisiune denumită, solicitată sau acordată printr-un flux de autorizare.
Un domeniu de autorizare limitează accesul; nu înlocuiește verificările pentru datele sau
operația concretă. Solicită doar permisiunile necesare.

## Cheie de verificare pentru schimbul de cod (PKCE)

O protecție OAuth care asociază schimbul codului de autorizare cu un secret
generat de client, numit verificator de cod. Cererea de autorizare trimite
o provocare derivată; cererea de token dovedește că solicitantul cunoaște verificatorul.
Autorizarea MCP folosește metoda de provocare S256.

## Token web JSON (JWT)

Un format pentru reprezentarea revendicărilor, folosit adesea pentru tokenuri de acces. Un JWT semnat
nu este de încredere doar pentru că poate fi decodat: verifică semnătura, emitentul,
publicul vizat, expirarea și permisiunile aplicabile înainte de a-l accepta.
Consultă [autentificarea simplă](../03-GettingStarted/11-simple-auth/README.md).

## Document de metadate pentru ID-ul clientului (CIMD)

Un document cu metadatele clientului OAuth, preluat folosind un URL HTTPS drept ID al clientului.
Serverul de autorizare validează documentul și locațiile de redirecționare
înregistrate. Documentul descrie un client; nu acordă acces la date.
Consultă [autorizarea MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization).

## Înregistrare dinamică a clientului (DCR)

Un mecanism OAuth pentru înregistrarea programatică a unui client. DCR este învechit
în MCP 2026-07-28; integrările noi ar trebui să folosească documente de metadate pentru ID-ul clientului
sau preînregistrarea, după caz. Exemplul de
[comparație](../02-Security/samples/cimd-dcr-auth/README.md)
păstrează o cale veche în scopuri de învățare, nu ca opțiune implicită pentru lucrările noi.

## Injectare de prompt

Conținut nedemn de încredere care încearcă să îndepărteze un model sau o aplicație de la
instrucțiunile sale intenționate. O pagină preluată sau rezultatul unui instrument poate conține astfel de
conținut. Tratează textul extern ca date și impune permisiunile în afara modelului.
Explorează [controalele de securitate](../02-Security/mcp-security-controls.md).

## Adnotare a instrumentului

Indicii de metadate despre un instrument, precum `readOnlyHint`, `destructiveHint`, sau
`idempotentHint`. Indiciile ajută un client să explice sau să gestioneze apelurile; ele nu sunt
măsuri de aplicare a securității și nici dovezi că un instrument este sigur.

## Paginare

Returnarea unei porțiuni limitate dintr-o listă, împreună cu un cursor pentru pagina următoare.
Aceasta limitează dimensiunea răspunsului și le permite clienților să preia restul în mod deliberat.
Încearcă [paginarea](../04-PracticalImplementation/pagination/README.md).

## Generare augmentată prin recuperare (RAG)

Un model de aplicație care recuperează informații relevante și le furnizează unui
model înainte de a genera un răspuns. MCP poate expune instrumente sau date pentru recuperare,
dar nu definește și nu garantează calitatea unui flux RAG.
Explorează [laboratoarele despre baze de date și RAG](../11-MCPServerHandsOnLabs/README.md).

## Încorporare vectorială

O reprezentare numerică a conținutului, folosită pentru operații precum căutarea
similară. Similaritatea nu dovedește corectitudinea sau permisiunea de a accesa un rezultat.
Încearcă [căutarea semantică](../11-MCPServerHandsOnLabs/07-Semantic-Search/README.md).

## Roots

O funcționalitate MCP depreciată, folosită pentru descrierea locațiilor relevante din sistemul de fișiere.
Roots aveau rol informativ, nu reprezentau o limită de control al accesului. Pentru proiectele noi, transmite
căile aprobate prin argumentele instrumentelor, URI-urile resurselor sau configurația serverului
și aplică independent controlul accesului.

## Sampling

O funcționalitate MCP depreciată prin care un server putea solicita generarea de text de la model
prin intermediul unui client. Asta nu înseamnă că generarea obișnuită de text de către model este depreciată.
Pentru integrările noi de pe partea serverului, folosește un API al furnizorului de modele
autorizat în mod explicit; consultă [generarea directă de la furnizor](../05-AdvancedTopics/mcp-sampling/README.md).
Registrul oficial de [deprecări](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
face distincția între funcționalitățile depreciate și cele eliminate.

## Foundry Toolkit

Microsoft Foundry Toolkit pentru Visual Studio Code: o extensie pentru crearea
și testarea agenților, modelelor și serverelor MCP în editorul tău. Este un
instrument de dezvoltare, nu un endpoint MCP, deși poate genera cod de pornire
pentru un [Foundry Toolbox](#foundry-toolbox). Nu este un [bridge MCP](#mcp-bridge).
Încearcă [lecția Foundry Toolkit](../03-GettingStarted/07-aitk/README.md#toolkit-vs-toolbox-vs-bridge)
sau citește [prezentarea generală Learn](https://learn.microsoft.com/en-us/azure/foundry/how-to/develop/get-started-projects-visual-studio-code).

## Foundry Toolbox

Un endpoint MCP gestionat într-un proiect Microsoft Foundry. Oferă agenților un singur
endpoint pentru multe instrumente, cum ar fi serverele MCP, OpenAPI, A2A și căutarea web,
și necesită resurse Azure (cu plată). Un instrument marcat `require_approval=always`
nu blochează `tools/call`; codul agentului trebuie să ceară mai întâi aprobarea utilizatorului.
Compatibilitatea cu MCP 2026-07-28 nu a fost testată
([#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334)).
Compară [Foundry Toolkit](#foundry-toolkit) și [bridge MCP](#mcp-bridge), sau
citește [prezentarea generală Toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview).

## Bridge MCP

În acest curs, codul gazdă pune instrumentele unui server MCP la dispoziția unui agent Foundry
sub formă de instrumente funcționale. Gazda verifică o listă de permisiuni, îți cere aprobarea pentru fiecare
apel, îl execută cu un client MCP și returnează rezultatul. Este un model de curs,
nu un produs Microsoft, și diferă de
[Foundry Toolbox](#foundry-toolbox) și de [Foundry Toolkit](#foundry-toolkit).
Consultă [lecția 5.13](../05-AdvancedTopics/mcp-foundry-agent-integration/README.md)
și [apelarea funcțiilor Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/function-calling).

## Continuă să înveți

Revino la [traseul de învățare în cinci etape](../study_guide.md#five-stage-learning-path)
sau [conceptele de bază](../01-CoreConcepts/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->