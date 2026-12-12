# Planificați o implementare MCP protejată prin OAuth cu Azure

Această lecție vizează [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Azure Container Apps găzduiește containerul; Azure API Management (APIM) este
gateway-ul din fața endpointului său MCP.

**Etapa 5 · Avansat · Durată estimată: 60–120 de minute**, fără a include configurarea, descărcările,
și aprovizionarea în cloud. Mai întâi parcurgeți [modulul 02 de securitate](../../02-Security/README.md),
lecția [locală despre OAuth](README.md), și [modulul 09](../../09-CaseStudy/README.md).
APIM este un gateway care poate autentifica și direcționa solicitările înainte ca acestea să ajungă la
backendul dvs.; nu înlocuiește verificările de autorizare ale backendului.
Partajarea resurselor între origini (CORS) controlează originile din browser care pot citi
răspunsurile; nu este un substitut pentru autorizare.
OpenID Connect (OIDC) este un nivel de identitate construit pe OAuth.

> [!IMPORTANT]
> Această anexă este o listă de verificare pentru proiectarea implementării, nu o rețetă testată pentru Azure
> de implementare. Demo-ul local nemodificat nu este
> pregătit pentru traficul de intrare public. Nicio aplicație Container App, politică APIM, identitate externă
> sau acreditări cloud nu au fost testate în testele locale.

## Ce vei învăța

- Identificați resursa MCP publică și emitentul serverului de autorizare.
- Descrieți verificările necesare la gateway și în backend.
- Planificați testele de acceptanță înainte de a declara o implementare pregătită pentru producție.

## Versiuni țintă și sursa testată

| Componentă | Țintă |
|---|---|
| Specificația MCP | 2026-07-28 |
| Java LTS | Temurin 25.0.5.1+2 |
| Maven | 3.9.16 |
| Spring Boot | Consultați [pom.xml](../../../../05-AdvancedTopics/mcp-oauth2-demo/pom.xml) |
| Spring AI | 2.1.0 |
| SDK-ul Java MCP | 2.2.0 |
| MCP Inspector | 2.18.0 |
| Node.js pentru Inspector | 26.14.0 |

Începeți cu [configurarea locală și instrucțiunile pentru Inspector](README.md). Implementarea propriu-zisă
servește drept referință, nu drept al doilea exemplu de configurare:

- [Application.java](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/main/java/com/example/mcp/Application.java) înregistrează
  instrumentul de salut și listele de permisiuni pentru antetul Host de loopback/listele de permisiuni pentru Origin.
- [SecurityConfiguration.java](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/main/java/com/example/mcp/SecurityConfiguration.java)
  separă filtrele serverului de autorizare de cele ale serverului de resurse, publică
  metadatele resursei protejate și validează emitentul, audiența resursei și domeniul de aplicare.
- [application.properties](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/main/resources/application.properties) definește
  emitentul local, resursa și portul.
- [OAuthMcpProtocolTest.java](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/test/java/com/example/mcp/OAuthMcpProtocolTest.java)
  testează emiterea locală a tokenurilor, metadatele, apelurile MCP autentificate și
  cazurile de respingere la nivelul transportului.
- [SecurityConfigurationTest.java](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/test/java/com/example/mcp/SecurityConfigurationTest.java)
  verifică configurația clientului și respinge emitenții și audiențele JWT incorecte.

Testele respective nu demonstrează că un gateway păstrează același comportament.
Acest exercițiu nu oferă o politică APIM gata de implementare.

## Alegeți resursa publică și emitentul

Câmpul **emitent** identifică serverul de autorizare care semnează tokenurile.
Câmpul **audiență a resursei** identifică API-ul la care poate avea acces un token. Un ID de client
identifică aplicația care face apelul; nu este audiența resursei MCP.

De exemplu, următoarele sunt substituenți de proiectare, nu endpointuri implementate:

| Setare | Exemplu | Acord necesar |
|---|---|---|
| Resursă MCP publică | `https://mcp.example.com/mcp` | Clientului `resource` parametru, audiența JWT, verificarea audienței APIM și verificarea audienței backend |
| Emitentul serverului de autorizare | `https://login.example.com/tenant` | Metadatele furnizorului, emitentul JWT, încrederea APIM și încrederea backendului |
| Permisiune necesară | `mcp.access` | Permisiunile tokenului și regulile de autorizare pentru gateway/regulile de autorizare pentru backend |
| Metadatele resursei protejate | Un URL HTTPS public anunțat de provocarea MCP | Metadatele `resource` este resursa MCP publică; `authorization_servers` numește emitentul de încredere |

Folosiți URI-ul public al resursei MCP ca audiență chiar și atunci când APIM ajunge la un
nume de gazdă diferit al backendului privat. Păstrați aceste valori consecvente, în loc să
slăbiți validarea pentru a accepta un ID de client sau tokenul unui API fără legătură.

Exemplul folosește un flux local de acreditări client, un registru de clienți în memorie
și chei de semnare generate la pornire. Modificarea `DEMO_OAUTH_ISSUER` sau
`DEMO_OAUTH_RESOURCE` modifică adresele demonstrative; nu integrează un furnizor extern de
identitate, nu persistă cheile și nu configurează încrederea pentru producție.

Pentru mediul de producție, implementați și validați o integrare dedicată cu serverul de autorizare
cu rotație persistentă a cheilor și gestionarea acreditărilor înainte de
implementare. Clienții interactivi necesită fluxul codului de autorizare OAuth 2.1 cu
PKCE, validarea emitentului răspunsului de autorizare și cerințele actuale de înregistrare a clienților,
preferând CIMD în locul DCR, care este învechit. Demonstrația locală de la mașină la mașină
nu implementează aceste fluxuri interactive. Urmați
[cerințele actuale de autorizare MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization).

## Pregătiți limita aplicației Container App

Utilizați o aplicație containerizată autonomă pentru acest server Java personalizat. Găzduirea unui container
nu adaugă și nu actualizează automat autorizarea MCP.

1. Construiți și verificați proiectul local folosind [README](README.md), apoi
   compilați [Dockerfile](../../../../05-AdvancedTopics/mcp-oauth2-demo/Dockerfile) într-un mediu cu Docker. Executarea containerului
   nu este acoperită de testele Maven locale.
2. Planificați un port țintă de intrare de **8081**, care să corespundă acestui exemplu. Valoarea implicită
   `SERVER_ADDRESS=127.0.0.1` nu este accesibilă prin redirecționarea porturilor containerului.
   Legarea în interiorul containerului la `SERVER_ADDRESS=0.0.0.0` este necesară pentru
   traficul de intrare, dar nu face aplicația pregătită pentru utilizare publică.
3. Păstrați validatorul de anteturi SDK. Înlocuiți listele sale de permisiuni limitate la mediul local cu
   valori explicite și verificate pentru/Host-ul gateway-ului backend și valori Origin aprobate pentru browser
   pentru topologia aleasă. Nu eliminați validarea și nu folosiți caractere joker nerestricționate
   pentru a face rutarea să funcționeze. Aveți încredere în antetele redirecționate numai de la
   gateway-ul pe care îl controlați.
4. Preferați un backend privat accesibil prin APIM sau restricționați traficul de intrare către backend la
   rețeaua gateway-ului vizat. Nu faceți Container App accesibilă public
   doar pentru a simplifica configurarea gateway-ului.
5. Impuneți HTTPS la limita publică și validați certificatele TLS ale backend-ului.
   Stocați acreditările în secrete gestionate sau în Key Vault, nu în straturile imaginii,
   comenzi sau fișiere sursă.
6. Rezolvați persistența cheilor și integrarea furnizorului înainte de a adăuga replici.
   Cheile de semnare per proces din demonstrația neschimbată nu reprezintă un serviciu de identitate partajat
   și se schimbă la repornire.

Pentru opțiunile acceptate de găzduire și ingress, consultați
[MCP pe Container Apps](https://learn.microsoft.com/azure/container-apps/mcp-overview)
și [Ingress pentru Container Apps](https://learn.microsoft.com/azure/container-apps/ingress-overview).

## Configurați limita APIM

Folosește APIM pentru a proteja și a direcționa endpointul HTTP MCP existent. Nu presupune
că activarea unei funcționalități MCP gestionate actualizează protocolul backendului.

**Validați la ambele limite.** Configurați o politică adecvată de validare a tokenului
pentru a verifica semnătura de încredere, emitentul, expirarea și audiența MCP publică
și permisiunea necesară înainte de a direcționa solicitările către instrumente. Potriviți formatul revendicării folosit efectiv de furnizor
pentru domeniul de aplicare sau permisiunea aplicației. Mențineți activată validarea JWT și
validarea permisiunilor în backend chiar și atunci când APIM validează aceeași solicitare.

APIM `validate-jwt` are o politică ce poate utiliza metadatele de descoperire OpenID Connect ale unui furnizor
document pentru a localiza cheile de semnare. Folosiți metadatele acceptate de furnizorul real
și configurația de rotație a cheilor. Această demonstrație nu activează descoperirea OIDC:
nu presupuneți că `/.well-known/openid-configuration` există și nu confundați
descoperirea serverului de autorizare cu metadatele MCP ale resursei protejate.

**Păstrați accesibilă descoperirea.** Direcționați metadatele resurselor protejate fără
a necesita tokenul de acces pe care clienții încearcă să îl obțină. Păstrați provocarea 401
`WWW-Authenticate` provocarea și `resource_metadata` URL-ul asociat. Provocarea
și metadatele trebuie să conțină URL-uri HTTPS publice accesibile, nu adrese de loopback sau
adrese private ale containerelor. Dacă APIM respinge o solicitare înainte să ajungă
la backend, propriul răspuns 401 al APIM trebuie să includă provocarea corespunzătoare pentru metadate.
Mențineți descoperirea serverului de autorizare și endpointurile pentru token în afara rutei instrumentului MCP
care impune tokenul de acces; endpointul pentru token necesită în continuare autentificarea clientului
furnizorului.

Demonstrația locală combinată își generează provocarea de metadate pe baza emitentului său local
deoarece ambele roluri au aceeași origine. Separarea serverului de autorizare
de resursa MCP necesită adaptarea acelei logici și testarea ei prin
gateway; simpla modificare a proprietăților adreselor nu este suficientă.

**Păstrați protocolul.** Transmiteți POST `/mcp`, corpul JSON inclusiv
pentru fiecare cerere `_meta`, `MCP-Protocol-Version`, `Mcp-Method`, `Mcp-Name`, și
antetele necesare de negociere a conținutului. Păstrați erorile JSON-RPC și răspunsurile transmise în flux
POST, fără a le înlocui cu HTML-ul paginii de autentificare, fără a stoca progresul în buffer până la
finalizare sau a impune un timeout nepotrivit. Nu adăugați un handshake la pornire,
un antet de sesiune sau un transport GET reluabil. Nu stocați în cache comun rezultatele autentificate ale
MCP între apelanți.

**Nu transmiteți mai departe tokenuri fără legătură.** Același token bearer legat de resursa MCP
poate trece prin APIM către propriul backend MCP, unde este validat din nou.
Aceasta este redirecționarea prin gateway pentru o singură resursă logică, nu permisiunea de a accepta
un token emis pentru alt API sau de a-l retransmite către un serviciu din aval. Obțineți
acreditări autorizate separat și direcționate corect pentru apelurile către serviciile din aval.
Nu dezactivați niciodată validarea backendului și nu înlocuiți verificările audienței pentru ca un token să fie
acceptat.

Consultați [securizarea accesului MCP în APIM](https://learn.microsoft.com/azure/api-management/secure-mcp-servers)
și [referința politicii validate-jwt](https://learn.microsoft.com/azure/api-management/validate-jwt-policy).

## Listă de verificare pentru acceptarea implementării

Rulați aceste verificări asupra gateway-ului public și consemnați comenzile efective
și rezultatele înainte de a descrie implementarea ca funcțională:

- Un token lipsă returnează 401 cu metadate accesibile pentru resursa protejată
  ca provocare; metadatele identifică resursa publică și emitentul de încredere.
- Emitentul, audiența, permisiunile incorecte, tokenurile expirate și semnăturile nevalide
  sunt respinse atât de APIM, cât și de backend. Nicio rută alternativă nu ocolește verificările.
- Un client autorizat care folosește protocolul curent descoperă serverul, listează și apelează
  `hello`și primește salutul așteptat prin APIM.
- Răspunsurile brute păstrează `resultType`; versiunile nesuportate sunt respinse;
  Origin/protecțiile Host și comportamentul care permite doar POST rămân eficiente.
- Streamingul, atunci când este folosit, păstrează progresul și finalizarea. Memorarea în cache a gateway-ului,
  CORS, politicile de erori și timeouturile nu modifică contractul MCP.
- Repornirea, rotația cheii de semnare și testele replicilor păstrează comportamentul de autorizare prevăzut
  fără a expune tokenuri în jurnale.

Rezultatele Java și Inspector obținute local se aplică numai eșantionului local; acestea nu
stabilesc comportamentul implementării Azure. Verificați resursele Azure, rutarea, politicile,
încrederea în furnizor și costurile implementării în funcție de propria implementare configurată.

## Verificare și pasul următor

Dacă un gateway validează un token, backendul poate omite propriile verificări privind audiența și
permisiunile? Nu. Aplicați și verificați autorizarea la ambele limite.
Această anexă este un exercițiu de proiectare, nu o rețetă de implementare. Reveniți la
[indexul subiectelor avansate](../README.md) pentru a alege un alt subiect din etapa 5.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->