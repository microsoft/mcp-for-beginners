# Planificați o implementare MCP protejată prin OAuth cu Azure

Această lecție vizează [Specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Azure Container Apps găzduiește containerul; Azure API Management (APIM) este
gateway-ul din fața endpointului său MCP.

**Etapa 5 · Avansat · Durată estimată: 60–120 de minute**, cu excepția configurării și a descărcărilor,
și a provisionării în cloud. Parcurgeți mai întâi [modulul 02 despre securitate](../../02-Security/README.md),
lecția de [OAuth locală](README.md)și [modulul 09](../../09-CaseStudy/README.md).
APIM este un gateway care poate autentifica și direcționa cererile înainte ca acestea să ajungă la
backendul dvs.; nu înlocuiește verificările de autorizare ale backendului.
Partajarea resurselor între origini (CORS) controlează ce origini de browser pot citi
răspunsurile; nu înlocuiește autorizarea.
OpenID Connect (OIDC) este un strat de identitate construit pe OAuth.

> [!IMPORTANT]
> Această anexă este o listă de verificare pentru proiectarea implementării, nu o rețetă Azure testată pentru
> implementare. Demonstrația locală nemodificată nu este
> pregătită pentru acces public. Nu au fost testate aplicații Container App, politici APIM sau furnizori de identitate externă
> ori acreditări cloud în cadrul testelor locale.

## Ce vei învăța

- Identifică resursa MCP publică și emitentul serverului de autorizare.
- Descrie verificările necesare la nivelul gateway-ului și al backendului.
- Planifică testele de acceptanță înainte de a considera o implementare pregătită pentru producție.

## Versiuni țintă și sursă testată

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

Începeți cu [configurarea locală și instrucțiunile pentru Inspector](README.md). Propriu-zisa
implementare, nu un al doilea exemplu de configurare, este referința:

- [Application.java](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/main/java/com/example/mcp/Application.java) înregistrează
  instrumentul de salut și listele de permisiuni pentru Host/Origin de loopback.
- [SecurityConfiguration.java](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/main/java/com/example/mcp/SecurityConfiguration.java)
  separă filtrele serverului de autorizare și ale serverului de resurse, publică
  metadatele resursei protejate și validează emitentul, publicul resursei și domeniul de aplicare.
- [application.properties](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/main/resources/application.properties) definește
  emitentul local, resursa și portul.
- [OAuthMcpProtocolTest.java](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/test/java/com/example/mcp/OAuthMcpProtocolTest.java)
  testează emiterea locală de tokenuri, metadatele, apelurile MCP autentificate și
  cazurile de respingere a transportului.
- [SecurityConfigurationTest.java](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/test/java/com/example/mcp/SecurityConfigurationTest.java)
  verifică configurarea clientului și respinge emitenții și publicurile JWT incorecte.

Testele acelea nu demonstrează că un gateway păstrează același comportament.
Acest exercițiu nu oferă o politică APIM care să poată fi implementată.

## Alegeți resursa publică și emitentul

Acest **emitent** identifică serverul de autorizare care semnează tokenurile.
Această **audiență a resursei** identifică API-ul la care un token poate avea acces. Un ID de client
identifică aplicația apelantă; nu este audiența resursei MCP.

De exemplu, următoarele sunt substituenți de proiectare, nu endpointuri implementate:

| Setare | Exemplu | Concordanță necesară |
|---|---|---|
| Resursă MCP publică | `https://mcp.example.com/mcp` | Clientului `resource` parametru, audiența JWT, verificarea audienței APIM și verificarea audienței backendului |
| Emitentul serverului de autorizare | `https://login.example.com/tenant` | Metadatele furnizorului, emitentul JWT, relația de încredere APIM și relația de încredere cu backendul |
| Permisiune necesară | `mcp.access` | Permisiunile tokenului și ambele gateway-uri/reguli de autorizare pentru backend |
| Metadatele resursei protejate | Un URL HTTPS public anunțat de provocarea MCP | În metadate, `resource` este resursa MCP publică; `authorization_servers` indică emitentul de încredere |

Folosiți URI-ul resursei MCP publice drept audiență, chiar și atunci când APIM ajunge la un
nume de gazdă privat diferit al backendului. Păstrați aceste valori consecvente, în loc să
slăbiți validarea pentru a accepta un ID de client sau tokenul unui API fără legătură.

Exemplul folosește un flux local de acreditări ale clientului, un registru de clienți în memorie
și chei de semnare generate la pornire. Modificarea `DEMO_OAUTH_ISSUER` sau
`DEMO_OAUTH_RESOURCE` modifică adresele demo; acesta nu se integrează cu un furnizor extern de
identitate, nu persistă cheile și nu configurează setările de încredere pentru producție.

Pentru mediul de producție, implementați și validați o integrare dedicată cu un server de autorizare
cu rotație persistentă a cheilor și gestionarea acreditărilor înainte de
Clienții interactivi necesită fluxul cu cod de autorizare OAuth 2.1 și
PKCE, validarea emitentului răspunsului de autorizare și cerințele actuale privind înregistrarea clientului,
preferând CIMD în locul DCR depreciat. Demonstrația locală mașină-la-mașină
nu implementează aceste fluxuri interactive. Urmați cerințele
[actuale de autorizare MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization).

## Pregătiți delimitarea aplicației Container

Folosiți o aplicație containerizată de sine stătătoare pentru acest server Java personalizat. Găzduirea unui container
nu adaugă și nu actualizează automat autorizarea MCP.

1. Construiți și verificați proiectul local folosind [README](README.md), apoi
   construiți [Dockerfile](../../../../05-AdvancedTopics/mcp-oauth2-demo/Dockerfile) într-un mediu cu Docker. Executarea containerului
   nu este acoperită de testele Maven locale.
2. Planificați un port țintă de intrare de **8081**, corespunzător acestui exemplu. Valoarea implicită
   `SERVER_ADDRESS=127.0.0.1` nu este accesibilă prin redirecționarea porturilor containerului.
   Asocierea în interiorul containerului cu `SERVER_ADDRESS=0.0.0.0` este necesară pentru traficul de intrare,
   dar nu face aplicația pregătită pentru utilizare publică.
3. Păstrați validatorul antetului SDK. Înlocuiți listele sale de permisiuni limitate la mediul local cu
   valori Host explicite și verificate pentru gateway-ul backend și/valori Origins aprobate pentru browser
   pentru topologia aleasă. Nu eliminați validarea și nu folosiți metacaractere
   nelimitate pentru a face rutarea să funcționeze. Aveți încredere în antetele redirecționate doar de la
   gateway-ul pe care îl controlați.
4. Preferați un backend privat accesibil prin APIM sau restricționați traficul de intrare către backend la
   rețeaua gateway-ului vizat. Nu faceți Container App accesibil public
   doar pentru a simplifica configurarea gateway-ului.
5. Impuneți HTTPS la limita publică și validați certificatele TLS ale backendului.
   Stocați acreditările în secrete gestionate sau în Key Vault, nu în straturile imaginii,
   comenzi sau fișiere sursă.
6. Stabiliți persistența cheilor și integrarea furnizorului înainte de a adăuga replici.
   Cheile de semnare per proces din demonstrația nemodificată nu reprezintă un serviciu de identitate partajat
   și se schimbă la repornirea acestuia.

Pentru opțiunile acceptate de găzduire și ingress, consultați
[MCP în Container Apps](https://learn.microsoft.com/azure/container-apps/mcp-overview)
și [ingress-ul Container Apps](https://learn.microsoft.com/azure/container-apps/ingress-overview).

## Configurați perimetrul APIM

Folosiți APIM pentru a proteja și a direcționa endpointul HTTP MCP existent. Nu presupuneți
că activarea unei funcționalități MCP gestionate actualizează protocolul backendului.

**Validați la ambele limite.** Configurați o politică adecvată de validare a tokenului
pentru a verifica semnătura de încredere, emitentul, expirarea și publicul MCP
și permisiunea necesară înainte de rutarea solicitărilor către instrumente. Potriviți formatul
real al revendicării scope sau al permisiunii aplicației furnizorului. Mențineți validarea JWT-ului backendului și a
permisiunilor activată chiar și atunci când APIM validează aceeași solicitare.

al APIM-ului `validate-jwt` politica poate utiliza descoperirea OpenID Connect a unui furnizor
documentul pentru a localiza cheile de semnare. Folosiți metadatele acceptate de furnizorul respectiv
și configurația de rotație a cheilor. Această demonstrație nu activează descoperirea OIDC:
nu presupuneți `/.well-known/openid-configuration` că există și nu confundați
descoperirea serverului de autorizare cu metadatele resursei protejate MCP.

**Mențineți accesibilă descoperirea.** Expuneți metadatele resursei protejate fără
a solicita tokenul de acces pe care clienții încearcă să-l obțină. Păstrați răspunsul 401, inclusiv
`WWW-Authenticate` provocarea și `resource_metadata` URL-ul. Provocarea
și metadatele trebuie să conțină URL-uri HTTPS publice accesibile, nu adrese loopback sau
adrese private ale containerelor. Dacă APIM respinge o solicitare înainte ca aceasta să ajungă
la backend, răspunsul 401 emis de APIM trebuie să furnizeze provocarea corespunzătoare pentru metadate.
Păstrați descoperirea serverului de autorizare și endpointurile pentru token în afara
cerinței privind tokenul de acces a rutei instrumentului MCP; endpointul pentru token necesită în continuare
autentificarea clientului de către furnizor.

Demo-ul local combinat își construiește provocarea de metadate pe baza emitentului său local
deoarece ambele roluri au aceeași origine. Separarea serverului de autorizare
de resursa MCP necesită adaptarea acestei logici și testarea ei prin
gateway; simpla modificare a proprietăților adreselor nu este suficientă.

**Păstrați protocolul.** Redirecționați POST `/mcp`, corpul JSON inclusiv
pentru fiecare solicitare `_meta`, `MCP-Protocol-Version`, `Mcp-Method`, `Mcp-Name`, precum și
antetele necesare pentru negocierea conținutului. Păstrați erorile JSON-RPC și transmiterea în flux a răspunsurilor
POST fără a le înlocui cu HTML de autentificare, fără a stoca progresul în tampon până la
finalizare sau a impune un timeout nepotrivit. Nu adăugați o negociere inițială la pornire,
un antet de sesiune sau un transport GET reluabil. Nu stocați în cache comun
rezultatele MCP autentificate între apelanți.

**Nu transmiteți mai departe tokenuri fără legătură.** Același token de tip bearer asociat resursei MCP
poate traversa APIM către propriul backend MCP, unde este validat din nou.
Aceasta este redirecționarea prin gateway pentru o singură resursă logică, nu permisiunea de a accepta
un token emis pentru un alt API sau de a-l transmite unui serviciu din aval. Obțineți
acreditări autorizate separat și direcționate corect pentru apelurile către serviciile din aval.
Nu dezactivați niciodată validarea backendului și nu înlocuiți verificările audienței pentru ca un token să fie
acceptat.

Consultați [securizarea accesului MCP în APIM](https://learn.microsoft.com/azure/api-management/secure-mcp-servers)
și [referința politicii validate-jwt](https://learn.microsoft.com/azure/api-management/validate-jwt-policy).

## Listă de verificare pentru acceptarea implementării

Rulați aceste verificări pe gateway-ul public și consemnați comenzile efective
și rezultatele înainte de a descrie implementarea drept funcțională:

- Un token lipsă returnează 401 cu metadatele accesibile ale resursei protejate, sub forma unei
  provocări; metadatele identifică resursa publică și emitentul de încredere.
- Emitentul sau audiența greșite, permisiunile incorecte, tokenurile expirate și semnăturile invalide
  sunt respinse atât de APIM, cât și de backend. Nicio rută alternativă nu ocolește verificările.
- Un client autorizat care folosește protocolul actual descoperă serverul, enumeră și apelează
  `hello`, și primește salutul așteptat prin APIM.
- Răspunsurile brute păstrează `resultType`; versiunile nesuportate sunt respinse;
  Protecțiile pentru Origin/Host și comportamentul care permite doar POST rămân eficiente.
- Streamingul, acolo unde este folosit, păstrează progresul și finalizarea. Memorarea în cache la nivelul gateway-ului,
  CORS, politicile de tratare a erorilor și expirările nu modifică contractul MCP.
- Repornirea, rotația cheilor de semnare și testele replicilor păstrează comportamentul de autorizare
  dorit, fără a expune tokenurile în jurnale.

Rezultatele Java și Inspector obținute local se aplică doar eșantionului local; acestea nu
stabilesc comportamentul implementării Azure. Verificați resursele Azure, rutarea, politicile,
încrederea în furnizor și costurile de implementare pentru propria implementare configurată.

## Verificare și pasul următor

Dacă un gateway validează un token, poate backendul să omită propriile verificări ale audienței și
permisiunilor? Nu. Aplicați și verificați autorizarea la ambele limite.
Această anexă este un exercițiu de proiectare, nu o rețetă de implementare. Reveniți la
[indexul subiectelor avansate](../README.md) pentru a alege un alt subiect din Etapa 5.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->