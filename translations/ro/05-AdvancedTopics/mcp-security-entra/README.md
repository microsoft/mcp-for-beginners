# Autorizarea Microsoft Entra ID și MCP

Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Exercițiile locale Python folosesc Python **3.13.17**, `mcp` **2.3.0**, și
`azure-identity` **1.27.0**. Exemplul protejat
[exemplul Java](../mcp-oauth2-demo/README.md) folosește Java **25.0.5.1+2**,
Spring AI **2.1.0**, și MCP Java SDK **2.2.0**.

**Etapa 3 · Intermediar · Durată estimată: 60–120 de minute**, fără configurare,
descărcări și furnizarea resurselor cloud. Parcurgeți mai întâi [Modulul 02 despre securitate](../../02-Security/README.md),
[autentificarea simplă](../../03-GettingStarted/11-simple-auth/README.md),
și lecția locală despre [OAuth](../mcp-oauth2-demo/README.md).

Microsoft Entra ID este un furnizor de identitate. Emite tokenuri pe care un server MCP configurat separat le poate
valida; simpla înregistrare a unei aplicații nu
protejează un punct final.

Fluxul de mai jos folosește acești termeni:

| Termen | Semnificație |
| --- | --- |
| Emitent | Serverul de autorizare care a emis un token |
| Public-țintă | Resursa căreia îi este destinat tokenul |
| Domeniu de aplicare sau rol | O permisiune solicitată sau acordată pentru o operațiune |
| JWT | Un JSON Web Token care conține revendicări semnate, precum emitentul și publicul-țintă |
| OIDC | OpenID Connect, un strat de identitate construit pe OAuth |
| SSRF | Falsificarea cererilor de pe server, prin care un server este determinat să acceseze o destinație neintenționată |
| PKCE | Proof Key for Code Exchange, care asociază un cod de autorizare cu clientul care l-a solicitat |
| CIMD | Documente de metadate pentru ID-ul clientului, o modalitate de a publica informații de înregistrare a clientului |
| DCR | Înregistrarea dinamică a clienților, un mecanism de înregistrare depreciat în specificația MCP actuală |

## Obiective de învățare

- Faceți distincția între clienții OAuth publici și confidențiali și serverele MCP.
- Planificați înregistrările Entra pentru o resursă MCP la distanță.
- Validați publicul-țintă, emitentul, domeniile de aplicare și rolurile aplicației pentru fiecare operațiune.
- Separați autorizarea MCP de acreditările Foundry folosite în aval.
- Testați limitele autorizării locale înainte de o implementare care depinde de acreditări.

## Roluri și flux

Serverul MCP este o resursă protejată. Clientul MCP obține un token de acces
pentru resursa respectivă. Entra ID este furnizorul extern de identitate și
autorizare; modelul nu este niciuna dintre aceste componente.

O aplicație desktop sau de browser este de obicei un client **public**, indiferent dacă serverul său
MCP este local sau la distanță. Nu poate stoca în siguranță un secret de client.
Un serviciu daemon cu acreditări protejate este un client **confidențial**. Amplasarea serverului
nu determină, de una singură, tipul clientului.

Pentru un client HTTP interactiv:

1. Citiți provocarea 401 a serverului și metadatele resursei protejate RFC 9728.
2. Descoperiți serverul de autorizare selectat prin metadatele OAuth validate/OIDC.
3. Folosiți un client preînregistrat sau CIMD, dacă furnizorul le acceptă.
4. Solicitați codul de autorizare plus PKCE S256, cu protecție state și
   indicatorul RFC 8707 `resource` pentru această resursă MCP.
5. Înainte de a răscumpăra codul, comparați orice emitent prezent în răspunsul de autorizare
   `iss` cu emitentul înregistrat, exact. Dacă metadatele anunță suport pentru emitent, respingeți un
   indicator `iss` lipsă, de asemenea.
6. Includeți același indicator de resursă în solicitarea tokenului.
7. Trimiteți tokenul de acces legat de publicul-țintă cu fiecare solicitare HTTP MCP.

Nu normalizați emitentul dintr-un răspuns de autorizare înainte de comparație.
Păstrați acreditările asociate serverului de autorizare emitent, nu doar
cu numele afișat al serverului. DCR este depreciat; dacă îl mențineți pentru compatibilitate,
folosiți înregistrarea corectă `application_type` și asociată emitentului.

Înregistrările aplicațiilor Entra și parametrii de token acceptați depind de
tenantul și fluxul selectat. Validați integrarea conform îndrumărilor actuale
Entra și MCP; nu pretindeți conformitatea cu protocolul doar pentru că funcționează un token
OAuth bearer generic.

## Configurați cu atenție o resursă la distanță

Înregistrați o aplicație de resurse și expuneți permisiuni delegate restrânse
și/sau roluri de aplicație. Înregistrați separat clientul cu
tipul public/sau confidențial corespunzător și URI-uri de redirecționare exacte. Folosiți un
emitent de încredere specific tenantului, cu excepția cazului în care ați implementat și
testat explicit o politică de încredere pentru mai mulți tenanți.

Serverul de resurse trebuie să valideze semnătura JWT folosind cheile de încredere ale
emitentului, emitentul, publicul-țintă așteptat, revendicările temporale și domeniile de aplicare sau rolurile
necesare pentru fiecare instrument. Acceptarea oricărui token de la un tenant cunoscut este
insuficientă. Memorați cheile în siguranță și acceptați rotația; nu dezactivați validarea semnăturii
sau a duratei de valabilitate dacă preluarea metadatelor eșuează.

Publicați metadate corecte pentru resursa protejată și o provocare utilă prin
aplicația MCP sau gateway-ul dvs. O înregistrare de aplicație Entra, de una singură,
nu publică metadate RFC 9728 pentru punctul final MCP.

## Controale de transport și aplicație

Oferiți puncte finale la distanță prin HTTPS. Pentru HTTP local, asociați `127.0.0.1` la
și validați Host și Origin față de liste explicite de permisiuni, pentru a reduce riscul de
rebinding DNS. Tratați preluarea metadatelor OAuth/CIMD ca pe o limită SSRF, inclusiv verificările de
redirecționare și de rezolvare DNS repetată.

Nu transmiteți un token Foundry sau Graph primit către MCP și nici nu transmiteți
neschimbat un token MCP către o resursă din aval. Obțineți o acreditare separată, autorizată,
pentru resursa din aval. Dacă acționați ca proxy OAuth, impuneți consimțământul utilizatorului pentru fiecare client
înainte de fluxul din amonte; un cookie existent de consimțământ pentru fluxul din amonte nu este suficient.

MCP este fără stare: metadatele clientului nu reprezintă identitatea. Când o aplicație stochează
starea între solicitări, asociați accesul cu apelantul validat și revalidați
autorizarea la fiecare utilizare. Lista de verificare de securitate din Etapa 5 [explorează](../mcp-security/README.md)
mai în detaliu identificatorii și solicitările cu mai multe runde.

## Exersați delimitarea autorizării

Folosiți [exemplul MCP de salut protejat prin OAuth](../mcp-oauth2-demo/README.md) pentru a învăța despre metadate,
tokenuri legate de resursă, aplicarea emitentului și a publicului-țintă/și apeluri moderne către instrumente.
Serverul de autorizare în proces este un simulator local pentru comunicarea între mașini,
**nu Entra ID**, și nu implementează PKCE în browser sau CIMD.

Puntea [Foundry](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py)
folosește `DefaultAzureCredential` pentru conexiunea cloud separată și un
client MCP modern oficial pentru un subprocess local. Testele simulează Foundry
și exercită limitele de aprobare și curățare fără acreditări.

Exercițiul local nu acoperă conectarea live la Entra, consimțământul tenantului,
descoperirea unui server de autorizare extern sau implementarea Azure. Acestea necesită un
tenant și resurse configurate. Finalizați aceste teste înainte de a descrie o
implementare ca fiind securizată de Entra ID.

## Exercițiu

Documentați emitentul intenționat, URI-ul resursei MCP,/publicul-țintă, domeniile delegate de aplicare sau
rolurile aplicației, URI-ul de redirecționare și tipul clientului. Testați emitentul greșit, publicul-țintă greșit, tokenul expirat, domeniul de aplicare lipsă, metadatele modificate și consimțământul refuzat.
Nu lipiți niciodată tokenuri reale în codul sursă, notebookuri, datele de testare sau descrierile problemelor.
Pentru o verificare locală, reveniți la exemplul OAuth și la comanda

sa `mvn clean verify` locală.
Testele sale ar trebui să se încheie cu `BUILD SUCCESS` și să demonstreze autorizarea legată de resursă
fără un tenant Entra. Dacă verificarea locală eșuează, consultați eroarea Maven
și pașii de depanare din lecția OAuth înainte de a continua.

## Verificați-vă înțelegerea

Un token valid din tenantul dvs. autorizează automat fiecare instrument MCP?
Nu. Serverul trebuie să valideze și publicul-țintă intenționat și să verifice domeniile de aplicare
sau rolurile necesare pentru fiecare operațiune. Exercițiul local nu verifică o
implementare Entra activă.

## Referințe

- [Autorizarea MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [Cele mai bune practici de securitate MCP](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices)
- [Platforma de identitate Microsoft](https://learn.microsoft.com/entra/identity-platform/)
- [Autentificarea Entra în Foundry](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/configure-entra-id)

## Ce urmează

**Anterior:** [OAuth](../mcp-oauth2-demo/README.md) ·
**Următorul:** [testarea implementărilor MCP](../../03-GettingStarted/08-testing/README.md),
apoi implementarea.
Revedeți [integrarea agentului Foundry](../mcp-foundry-agent-integration/README.md)
în Etapa 5.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->