# Securizați o aplicație MCP avansată

Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Exemplele Python folosesc **3.13.17** și `mcp` **2.3.0**. Exemplul Java protejat
folosește Java **25.0.5.1+2**, Spring AI **2.1.0**, și MCP Java SDK **2.2.0**.
Consultați [versiunile fixate pentru Python](../../../../05-AdvancedTopics/requirements.txt) și
[exemplul OAuth](../mcp-oauth2-demo/README.md) pentru configurarea completă.

**Etapa 5 · Avansat · Durată estimată: 60–120 de minute**, fără a include configurarea, descărcările,
și furnizarea resurselor în cloud. Parcurgeți mai întâi [securitatea Modulului 02](../../02-Security/README.md),
[autentificarea simplă](../../03-GettingStarted/11-simple-auth/README.md),
și lecțiile despre [OAuth](../mcp-oauth2-demo/README.md) și
[Entra ID](../mcp-security-entra/README.md) din Etapa 3.

O decizie de autorizare stabilește dacă un apelant autentificat poate efectua
o operațiune. Consimțământul înregistrează permisiunea unei persoane; nu înlocuiește
verificarea autorizării pe partea serverului. Falsificarea cererilor pe partea serverului (SSRF) are loc
atunci când un atacator determină un server să acceseze o destinație de rețea neintenționată.
Falsificarea cererilor între site-uri (CSRF) păcălește un browser să trimită o
solicitare nedorită folosind acreditările existente ale unui utilizator.
O solicitare cu mai multe schimburi (MRTR) permite unui server să solicite date înainte ca clientul
să reîncerce operațiunea cu un răspuns.

## Obiective de învățare

- Separați autentificarea, autorizarea, consimțământul și siguranța modelului.
- Aplicați cerințele actuale privind descoperirea OAuth și tokenurile legate de resurse.
- Preveniți comportamentul de tip „confused deputy”, transmiterea tokenurilor mai departe, SSRF și utilizarea abuzivă a handle-urilor.
- Limitați execuția instrumentelor și tratați instrucțiunile recuperate ca date de neîncredere.
- Planificați monitorizarea operațională și controalele lanțului de aprovizionare fără a exagera gradul de acoperire.

## Identificați limitele de încredere

O gazdă MCP conține componente client care comunică cu serverele. Un model poate
sugera apelarea unui instrument, dar gazda și serverul rămân responsabile de politică.
Descrierile instrumentelor, prompturile și adnotările ieșirii nu reprezintă autorizare.
Autentificați apelantul, verificați permisiunile pentru operațiune, validați-i
argumentele, obțineți consimțământul necesar și abia apoi executați operațiunea.

Pentru stdio, gazda lansează un proces local și furnizează acreditările prin
mediul acestuia sau prin mecanismul de gestionare a secretelor. Fluxurile OAuth prin HTTP nu reprezintă mecanismul de autentificare stdio.
Un proces local are în continuare nevoie de izolare la nivelul sistemului de fișiere,
de privilegii minime și de o configurație de lansare verificată.

## Listă de verificare pentru autorizarea HTTP

Utilizați specificația normativă de
[autorizare](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
împreună cu cele
[mai bune practici de securitate](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices).

| Domeniu | Comportament obligatoriu al implementării |
| --- | --- |
| Descoperirea resurselor | Metadate RFC 9728 și o provocare 401 publică |
| Descoperirea emitentului | Validați RFC 8414/metadatele emitentului OpenID Connect |
| Fluxul browserului | PKCE S256, state și URI-uri de redirecționare înregistrate exacte |
| Direcționarea tokenului | RFC 8707 `resource` pentru resursa MCP canonică |
| Răspunsul de autorizare | Asociați emitentul așteptat; validați-l dacă este prezent `iss` |
| Anunțat `iss` suport | Respingeți lipsa `iss` atunci când suportul este anunțat |
| Validarea tokenului | Semnătură, emitent, public, expirare, domenii de acces sau roluri |
| Stocarea acreditărilor | Izolați acreditările în funcție de emitentul serverului de autorizare |
| Înregistrarea clientului | CIMD sau preînregistrare; DCR este depreciat |

Utilizați fluxul codului de autorizare cu PKCE S256 pentru clienții interactivi. Trimiteți
RFC 8707 `resource` atât în solicitările de autorizare, cât și în cele de token. Înregistrați
emitentul așteptat împreună cu tranzacția PKCE și comparați orice valoare prezentă în răspuns
`iss` prin comparare exactă a șirurilor înainte de a răscumpăra codul. Dacă metadatele indică
`authorization_response_iss_parameter_supported: true`, respingeți și un răspuns fără
`iss` de asemenea. Validați tokenul și permisiunile specifice operației pentru fiecare
solicitare de resursă, nu doar în timpul descoperirii.

Preferați documentele de metadate ale ID-ului clientului (CIMD) acolo unde sunt acceptate, sau
înregistrarea prealabilă. Nu reutilizați acreditările clientului după o schimbare a emitentului.

CIMD nu face ca metadatele HTTPS arbitrare să fie sigure. Limitați dimensiunea și durata preluării,
validați redirecționările, rezolvați și revalidați adresele destinației și blocați
ținte private, loopback, link-local și de metadate cloud, cu excepția cazului în care sunt autorizate explicit
de o politică separată pentru dezvoltarea locală. Aplicați aceleași controale SSRF
pentru metadatele resurselor, metadatele emitentului și preluările de URL-uri inițiate de instrumente.

Clienții publici nu pot păstra un secret de client. Clienții confidențiali trebuie să își protejeze
acreditările, de preferință printr-o identitate gestionată sau un depozit securizat de
acreditări. Nu folosi capacitatea unui model de a repeta un secret drept metodă de autentificare.

## Fără transmiterea tokenurilor mai departe

Serverul MCP trebuie să respingă tokenurile care nu au fost emise pentru propria sa audiență de resursă.
Nu acceptați un token destinat Microsoft Graph sau Foundry și nu îl redirecționați
nemodificat. Obțineți o acreditare separată pentru sistemul din aval printr-un schimb autorizat explicit,
un flux delegat sau o identitate de sarcină de lucru. Aplicați atât autorizarea operațiunii
MCP, cât și autorizarea API-ului din aval.

Când funcționați ca proxy OAuth, obțineți **consimțământul separat pentru fiecare client înainte de** inițierea
fluxului din amonte. Asociați consimțământul cu utilizatorul, ID-ul clientului, scopurile și URI-ul exact de
redirecționare. Cookie-ul existent de consimțământ al unui furnizor din amonte nu autorizează
un client MCP nou înregistrat. Folosiți protecție CSRF, stare de unică folosință, cookie-uri securizate
și controale anti-încadrare pentru consimțământul în browser.

## Fără stare nu înseamnă fără permisiune

În nucleul actual nu există o sesiune de protocol sau o negociere de inițializare.
Fiecare solicitare include versiunea și capabilitățile în `_meta`; rutarea HTTP folosește
`Mcp-Method` și `Mcp-Name` acolo unde este necesar. Aceste câmpuri sunt metadate de neîncredere,
nu identitate. Nu autorizați niciodată pe baza numelui clientului, a unui ID de conexiune sau a unei memorate
sesiuni.

Exemplul [de context](../../../../05-AdvancedTopics/samples/advanced_server.py) demonstrează explicit
handle-uri emise de server, cu expirare, revocare și verificări ale proprietarului. Legarea la utilizatorul sistemului de operare
este valabilă numai pentru stdio local. Un server la distanță trebuie să lege handle-urile de principalul
validat și să reautorizeze fiecare utilizare pe baza unei stocări partajate. Rezistența la ghicire
singură nu constituie autorizare.

MRTR `requestState` este controlat de atacator atunci când este returnat de client.
Protejați starea care afectează logica de business prin legarea integrității, a principalului, a operației,
a parametrilor și a expirării. Impuneți pe server utilizarea o singură dată pentru
acțiunile unice. Nu interpretați solicitarea de completare a formularului ca substitut pentru
autentificare sau aprobarea unui efect secundar.

## Controale de transport local

Acest [server HTTP pentru date de test](../../../../05-AdvancedTopics/samples/http_server.py) se leagă de `127.0.0.1`
și permite liste explicite de permisiuni pentru Host și Origin. Expune doar operații aritmetice
și este **nu** un endpoint de producție securizat. Verificările pentru loopback și Origin
reduc riscul de rebinding DNS; nu înlocuiesc autentificarea.

Folosește [salutul OAuth](../mcp-oauth2-demo/README.md) pentru fluxul local protejat de la
mașină la mașină. Testele acestuia verifică emiterea reală a tokenurilor, respingerea resurselor incorecte, verificările emitentului și ale publicului țintă și apelurile de instrumente prin SDK-ul oficial.
respingerea resurselor incorecte, verificările emitentului și ale publicului țintă și apelurile de instrumente prin SDK-ul oficial.
Nu este un server de autorizare pentru producție și nici o implementare de autentificare în browser.

## Siguranța modelelor și a instrumentelor

Tratați fragmentele din rezultatele căutării, documentele, rezultatele instrumentelor și argumentele agenților drept
date care nu sunt de încredere. Păstrați instrucțiunile separate, mențineți proveniența și permiteți numai
instrumentele și destinațiile aprobate; solicitați aprobarea explicită pentru acțiunile sensibile.
Limitați dimensiunea intrărilor și a rezultatelor, concurența, timpul de execuție și costul furnizorului.
Folosiți izolarea prin procese/containere pentru sarcinile executabile; nu expuneți un
shell fără restricții sau un instrument de scriere a fișierelor ca exemplu pentru începători.

Microsoft Prompt Shields și Azure AI Content Safety pot adăuga semnale de detectare
; acestea nu constituie o dovadă împotriva injectării de prompturi sau a unei
granițe de autorizare. Testați rezultatele fals pozitive, rezultatele fals negative, întreruperile și cerințele privind păstrarea datelor
înainte de a le activa. Nu se pretinde că există o integrare live cu Content Safety
aici.

## Monitorizare și lanț de aprovizionare

Scrieți jurnalele stdio în stderr și utilizați OpenTelemetry sau fluxul de telemetrie aprobat
pentru implementări. Redactați tokenurile, cheile API din șirurile de interogare, conținutul personal
și excepțiile brute ale furnizorilor. Înregistrați numele operațiunilor, codurile de stare
sigure, duratele, identificatorii de corelare și deciziile de politică. Restricționați
accesul la telemetrie și stabiliți cu atenție perioada de păstrare.

Fixați versiunile dependențelor, revizuiți lansările proiectelor din amonte, rulați scanarea nativă a dependențelor,
și păstrați fișierele lock testate atunci când ecosistemul le utilizează. Un test unitar care trece
nu demonstrează gradul de acoperire al unei scanări de dependențe. Examinați constatările raportate
privind securitatea prin procesul privat de securitate al depozitului.

## Exercițiu și dovezi

Din `05-AdvancedTopics`, rulați:

```powershell
python -m pytest tests -q
```

Inspectați testele specifice pentru proprietar greșit/handle-uri expirate, Host invalid și
Origin, erori de versiune a protocolului, eșecuri ale furnizorului și aprobarea explicită din partea Foundry.
Rulați testele separate ale exemplelor Java din directorul acestuia, conform documentației.
Acestea sunt verificări ale comportamentului, nu un test de penetrare sau o autorizare de securitate.
Aceste verificări nu testează Entra în timp real, OAuth extern, implementarea în Azure sau
apelurile către serviciile de securitate; acestea necesită resurse configurate și acreditări.

## Verificare și recapitulare

Este suficient un token OAuth pentru un alt API ca să apelezi această resursă MCP? Nu.
Validați audiența vizată a tokenului și permisiunea pentru fiecare operațiune.
Metadatele de descoperire și un identificator furnizat de client nu constituie dovada identității.

## Următorul pas

**Anterior:** [scalare](../mcp-scaling/README.md) ·
**Următorul:** [căutare pe web](../web-search-mcp/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->