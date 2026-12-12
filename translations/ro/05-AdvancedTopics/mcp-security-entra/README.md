# Autorizarea Microsoft Entra ID și MCP

Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Exercițiile Python locale folosesc Python **3.13.17**, `mcp` **2.3.0**, și
`azure-identity` **1.27.0**. Exemplul protejat
[Java](../mcp-oauth2-demo/README.md) folosește Java **25.0.5.1+2**,
Spring AI **2.1.0**, și MCP Java SDK **2.2.0**.

**Etapa 3 · Intermediar · Durată estimată: 60–120 de minute**, fără a include configurarea,
descărcările și furnizarea resurselor cloud. Parcurgeți mai întâi [securitatea din Modulul 02,](../../02-Security/README.md),
[autentificarea simplă](../../03-GettingStarted/11-simple-auth/README.md),
și [lecția locală despre OAuth](../mcp-oauth2-demo/README.md).

Microsoft Entra ID este un furnizor de identitate. Emite tokenuri pe care un server MCP
configurat separat le poate valida; simpla înregistrare a unei aplicații nu
protejează un endpoint.

Fluxul de mai jos folosește acești termeni:

| Termen | Semnificație |
| --- | --- |
| Emitent | Serverul de autorizare care a emis un token |
| Audiență | Resursa pentru care este destinat tokenul |
| Domeniu de aplicare sau rol | O permisiune solicitată sau acordată pentru o operațiune |
| JWT | Un JSON Web Token care conține revendicări semnate, precum emitentul și audiența |
| OIDC | OpenID Connect, un strat de identitate construit pe OAuth |
| SSRF | Falsificarea cererilor de pe server, prin care un server este determinat să acceseze o destinație nedorită |
| PKCE | Proof Key for Code Exchange, care asociază un cod de autorizare cu clientul care l-a solicitat |
| CIMD | Client ID Metadata Documents, o modalitate de a publica informații despre înregistrarea clientului |
| DCR | Dynamic Client Registration, un mecanism de înregistrare depreciat în specificația MCP actuală |

## Obiective de învățare

- Deosebiți clienții OAuth publici și confidențiali de serverele MCP.
- Planificați înregistrările Entra pentru o resursă MCP la distanță.
- Validați audiența, emitentul, domeniile de aplicare și rolurile aplicației pentru fiecare operațiune.
- Separați autorizarea MCP de acreditările Foundry utilizate în aval.
- Testați limitele autorizării locale înainte de o implementare care depinde de acreditări.

## Roluri și flux

Serverul MCP este o resursă protejată. Clientul MCP obține un token de acces
pentru acea resursă. Entra ID este furnizorul extern de identitate și
autorizare; modelul nu este niciuna dintre aceste componente.

O aplicație desktop sau de browser este de obicei un client **public**, indiferent dacă serverul său
MCP este local sau la distanță. Nu poate stoca în siguranță un secret de client.
Un daemon cu acreditări protejate este un client **confidențial**. Doar locația serverului
nu determină tipul clientului.

Pentru un client HTTP interactiv:

1. Citiți provocarea 401 a serverului și metadatele Protected Resource din RFC 9728.
2. Descoperiți serverul de autorizare selectat prin metadatele OAuth/OIDC validate.
3. Folosiți un client preînregistrat sau CIMD, dacă furnizorul acceptă această opțiune.
4. Solicitați authorization code plus PKCE S256, cu protecție pentru state și indicatorul
   RFC 8707 `resource` pentru această resursă MCP.
5. Înainte de a valorifica codul, comparați orice valoare prezentă din răspunsul de autorizare
   `iss` exact cu emitentul înregistrat. Dacă metadatele anunță suport pentru emitent,
   respingeți lipsa `iss` acestuia.
6. Includeți același indicator de resursă în solicitarea tokenului.
7. Trimiteți tokenul de acces asociat audienței la fiecare solicitare HTTP MCP.

Nu normalizați emitentul unui răspuns de autorizare înainte de comparație.
Stocați acreditările asociate serverului de autorizare emitent, nu doar cu numele
afișat al serverului. DCR este depreciat; dacă îl mențineți pentru compatibilitate, folosiți metoda corectă
și `application_type` de înregistrare asociată emitentului.

Înregistrările aplicațiilor Entra și parametrii de token acceptați depind de
locatarul și fluxul selectat. Validați integrarea în raport cu îndrumările actuale pentru
Entra și MCP; nu pretindeți conformitatea cu protocolul doar pentru că funcționează un
token bearer OAuth generic.

## Configurați în mod deliberat o resursă la distanță

Înregistrați o aplicație de resursă și expuneți permisiuni delegate cu domenii de aplicare restrânse
și/sau roluri de aplicație. Înregistrați clientul separat, cu tipul
public sau/confidențial corespunzător și URI-uri exacte de redirecționare. Folosiți un
emitent de încredere specific locatarului, cu excepția cazului în care ați implementat și
testat explicit o politică de încredere pentru mai mulți locatari.

Serverul de resurse trebuie să valideze semnătura JWT folosind cheile de încredere ale emitentului,
emitentul, audiența așteptată, revendicările temporale și domeniile de aplicare sau rolurile
necesare pentru fiecare instrument. Nu este suficient să acceptați orice token dintr-un locatar cunoscut.
Memorați cheile în cache în siguranță și permiteți rotația; nu dezactivați validarea semnăturii
sau a duratei de valabilitate dacă preluarea metadatelor eșuează.

Publicați metadate corecte despre resursa protejată și o provocare utilă prin
aplicația sau gateway-ul MCP. O înregistrare de aplicație Entra, de una singură,
nu publică metadate RFC 9728 pentru endpointul MCP.

## Controale de transport și aplicație

Furnizați endpointurile la distanță prin HTTPS. Pentru HTTP local, legați-vă la `127.0.0.1` și validați Host și Origin în raport cu liste explicite de permisiuni, pentru a atenua
relegarea DNS. Tratați preluarea metadatelor OAuth
și/CIMD ca pe o limită SSRF, inclusiv verificările
redirecționărilor și ale rezolvării DNS repetate.

Nu transmiteți către MCP un token Foundry sau Graph primit, nici
nu transmiteți neschimbat către o resursă din aval un token MCP. Obțineți separat
acreditări autorizate pentru resursa din aval. Dacă acționați ca proxy OAuth, solicitați consimțământul utilizatorului pentru fiecare client
înaintea fluxului upstream; un cookie de consimțământ upstream existent nu este suficient.

MCP este fără stare: metadatele clientului nu reprezintă identitatea. Când o aplicație stochează
stare între solicitări, asociați accesul cu apelantul validat și verificați din nou
autorizarea la fiecare utilizare. Lista de verificare de securitate din Etapa 5 [pentru securitate](../mcp-security/README.md)
analizează mai detaliat handle-urile și solicitările cu mai multe schimburi.

## Exersați limitele autorizării

Folosiți [exemplul de salut MCP protejat prin OAuth](../mcp-oauth2-demo/README.md) pentru a învăța despre metadate,
tokenuri asociate resursei, aplicarea regulilor pentru emitent și/audiență și apeluri moderne de instrumente.
Serverul de autorizare din proces este un dispozitiv local de testare pentru comunicarea între mașini,
**nu Entra ID**, și nu implementează PKCE pentru browser sau CIMD.

Puntea [Foundry](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py)
folosește `DefaultAzureCredential` pentru conexiunea cloud separată și un
client MCP modern oficial pentru un proces secundar local. Testele sale simulează Foundry
și verifică limitele de aprobare și curățare fără acreditări.

Exercițiul local nu acoperă autentificarea Entra în direct, consimțământul locatarului, descoperirea externă
a serverului de autorizare sau implementarea în Azure. Acestea necesită un locatar și resurse
configurate. Finalizați aceste teste înainte de a descrie o
implementare ca fiind securizată prin Entra ID.

## Exercițiu

Documentați emitentul vizat, URI-ul resursei MCP și/audiența, domeniile de aplicare delegate sau
rolurile aplicației, URI-ul de redirecționare și tipul clientului. Testați emitentul incorect, audiența incorectă, tokenul expirat, domeniul de aplicare lipsă, metadatele modificate și consimțământul refuzat.
Nu lipiți niciodată tokenuri reale în codul sursă, notebookuri, dispozitive de testare sau textul problemelor raportate.
Pentru o verificare locală, reveniți la comanda

din exemplul OAuth, `mvn clean verify` comandă.
Testele sale ar trebui să se încheie cu `BUILD SUCCESS` și să demonstreze autorizarea
asociată resursei, fără un locatar Entra. Dacă verificarea locală eșuează, folosiți eroarea Maven
și pașii de depanare din lecția OAuth înainte de a continua.

## Verificați-vă înțelegerea

Autorizează automat orice instrument MCP un token valid din locatarul dvs.?
Nu. Serverul trebuie să valideze și audiența vizată, apoi să verifice domeniile de aplicare
sau rolurile necesare pentru fiecare operațiune. Exercițiul local nu verifică o
implementare Entra în direct.

## Referințe

- [Autorizarea MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [Cele mai bune practici de securitate MCP](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices)
- [Platforma Microsoft Identity](https://learn.microsoft.com/entra/identity-platform/)
- [Autentificarea Entra în Foundry](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/configure-entra-id)

## Ce urmează

**Anterior:** [OAuth](../mcp-oauth2-demo/README.md) ·
**Următor:** [testarea implementărilor MCP](../../03-GettingStarted/08-testing/README.md),
apoi implementarea.
Revedeți [integrarea agenților Foundry](../mcp-foundry-agent-integration/README.md)
din Etapa 5.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->