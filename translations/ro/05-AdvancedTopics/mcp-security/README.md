# Securizați o aplicație MCP avansată

Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Exemplele Python folosesc **3.13.17** și `mcp` **2.3.0**. Exemplul Java protejat
folosește Java **25.0.5.1+2**, Spring AI **2.1.0**, și MCP Java SDK **2.2.0**.
Consultați [versiunile fixate pentru Python](../../../../05-AdvancedTopics/requirements.txt) și
[exemplul OAuth](../mcp-oauth2-demo/README.md) pentru configurarea completă.

**Etapa 5 · Avansat · Durată estimată: 60–120 de minute**, cu excepția configurării, descărcărilor,
și furnizării resurselor în cloud. Parcurgeți mai întâi [modulul de securitate 02](../../02-Security/README.md),
[autentificarea simplă](../../03-GettingStarted/11-simple-auth/README.md),
și lecțiile despre [OAuth](../mcp-oauth2-demo/README.md) și
[Entra ID](../mcp-security-entra/README.md) din etapa 3.

O decizie de autorizare stabilește dacă un apelant autentificat poate efectua
o operațiune. Consimțământul consemnează permisiunea unei persoane; acesta nu înlocuiește
verificarea autorizării pe partea serverului. Falsificarea cererilor către server (SSRF) are loc
atunci când un atacator determină un server să acceseze o destinație de rețea neintenționată.
Falsificarea cererilor între site-uri (CSRF) păcălește un browser să trimită o cerere nedorită
folosind acreditările existente ale unui utilizator.
O cerere cu mai multe schimburi dus-întors (MRTR) permite unui server să solicite informații înainte ca clientul
să reîncerce operațiunea cu un răspuns.

## Obiective de învățare

- Separați autentificarea, autorizarea, consimțământul și siguranța modelului.
- Aplicați cerințele actuale privind descoperirea OAuth și tokenurile legate de resurse.
- Preveniți comportamentul de tip deputat confuz, transmiterea directă a tokenurilor, SSRF și utilizarea abuzivă a handle-urilor.
- Limitați execuția instrumentelor și tratați instrucțiunile recuperate ca date de neîncredere.
- Planificați monitorizarea operațională și controalele lanțului de aprovizionare fără a exagera acoperirea.

## Identificați limitele de încredere

O gazdă MCP conține componente client care comunică cu serverele. Un model poate
sugera un apel de instrument, însă gazda și serverul rămân responsabile de politici.
Descrierile instrumentelor, prompturile și adnotările rezultatelor nu constituie autorizare.
Autentificați apelantul, verificați permisiunile operațiunii și validați-i
argumentele, obțineți consimțământul necesar și abia apoi executați operațiunea.

Pentru stdio, gazda lansează un proces local și furnizează acreditările prin
mediul său sau mecanismul de gestionare a secretelor. Fluxurile OAuth HTTP nu reprezintă mecanismul de autentificare pentru stdio.
Un proces local are în continuare nevoie de izolarea sistemului de fișiere,
privilegii minime și o configurație de lansare revizuită.

## Listă de verificare pentru autorizarea HTTP

Utilizați specificația normativă
[de autorizare](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
alături de cele mai bune practici de
[securitate](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices).

| Limită | Comportament obligatoriu al implementării |
| --- | --- |
| Descoperirea resurselor | Metadate RFC 9728 și o provocare 401 publică |
| Descoperirea emitentului | Validați RFC 8414/metadatele emitentului OpenID Connect |
| Fluxul în browser | PKCE S256, state și URI-uri de redirecționare înregistrate exact |
| Direcționarea tokenului | RFC 8707 `resource` pentru resursa MCP canonică |
| Răspunsul de autorizare | Asociați emitentul așteptat; validați dacă este prezent `iss` |
| Anunțat `iss` suport | Respingeți dacă lipsește `iss` când suportul este anunțat |
| Validarea tokenului | Semnătură, emitent, audiență, expirare, domenii de acces sau roluri |
| Stocarea acreditărilor | Izolați acreditările în funcție de emitentul serverului de autorizare |
| Înregistrarea clientului | CIMD sau preînregistrare; DCR este învechit |

Utilizați fluxul codului de autorizare cu PKCE S256 pentru clienții interactivi. Trimiteți
RFC 8707 `resource` în ambele solicitări de autorizare și de token. Înregistrați
emitentul așteptat împreună cu tranzacția PKCE și comparați orice răspuns prezent
`iss` prin compararea exactă a șirurilor înainte de a răscumpăra codul. Dacă metadatele stabilesc
`authorization_response_iss_parameter_supported: true`, respingeți un
`iss` lipsă, de asemenea. Validați tokenul și permisiunile specifice operațiunii pentru fiecare
solicitare de resursă, nu doar în timpul descoperirii.

Preferați documentele de metadate pentru ID-ul clientului (CIMD) acolo unde sunt acceptate, sau
preînregistrarea. Nu reutilizați acreditările clientului după schimbarea emitentului.

CIMD nu face ca metadatele HTTPS arbitrare să fie sigure. Limitați dimensiunea și durata preluării,
validați redirecționările, rezolvați și revalidați adresele destinației și blocați
ținte private, de loopback, link-local și de metadate cloud, cu excepția cazului în care sunt în mod explicit
autorizate printr-o politică separată pentru dezvoltarea locală. Aplicați aceleași controale SSRF
pentru metadatele resurselor, metadatele emitentului și preluările de URL declanșate de instrumente.

Clienții publici nu pot păstra un secret de client. Clienții confidențiali trebuie să-și protejeze
acreditările, de preferință prin identitate gestionată sau un depozit securizat de acreditări.
Nu folosiți capacitatea unui model de a reproduce un secret drept metodă de autentificare.

## Fără transmiterea directă a tokenului

Serverul MCP trebuie să respingă tokenurile care nu au fost emise pentru audiența propriei resurse.
Nu acceptați un token destinat Microsoft Graph sau Foundry și nu îl transmiteți
neschimbat. Obțineți o acreditare separată pentru serviciul din aval printr-un schimb autorizat explicit,
un flux delegat sau o identitate a sarcinii de lucru. Impuneți atât autorizarea operațiunii
MCP, cât și autorizarea API-ului din aval.

Când acționați ca proxy OAuth, obțineți **consimțământul pentru fiecare client înainte de** a iniția
fluxul în amonte. Asociați consimțământul cu utilizatorul, ID-ul clientului, scopurile și URI-ul exact de
redirecționare. Cookie-ul de consimțământ existent al unui furnizor din amonte nu autorizează
un client MCP înregistrat recent. Folosiți protecție CSRF, o stare cu utilizare unică și cookie-uri securizate
și controale anti-încadrare pentru consimțământul în browser.

## Fără stare nu înseamnă fără permisiuni

În nucleul actual nu există nicio sesiune de protocol sau negociere de inițializare.
Fiecare solicitare include versiunea și capabilitățile în `_meta`; rutarea HTTP folosește
`Mcp-Method` și `Mcp-Name` acolo unde este necesar. Aceste câmpuri sunt metadate nefiabile,
nu identitate. Nu autorizați niciodată pe baza numelui clientului, a unui ID de conexiune sau a unei memorate
sesiuni.

Acest [exemplu de context](../../../../05-AdvancedTopics/samples/advanced_server.py) demonstrează explicit
identificatori generați de server, cu expirare, revocare și verificări ale proprietarului. Legarea sa de utilizatorul sistemului de operare
este doar pentru stdio local. Un server la distanță trebuie să lege identificatorii de
principalul validat și să reautorizeze fiecare utilizare în raport cu un depozit partajat. Rezistența la ghicire
singură nu constituie autorizare.

MRTR `requestState` este controlat de atacator atunci când este returnat de client.
Protejați starea care afectează logica de afaceri prin asocierea cu integritatea, principalul și operația,
parametrul și expirarea. Adăugați aplicarea pe partea serverului a utilizării unice pentru
acțiunile de unică folosință. Nu interpretați solicitarea de informații prin formular ca substitut pentru
autentificarea sau aprobarea unui efect secundar.

## Comenzi de transport local

Serverul [HTTP de test](../../../../05-AdvancedTopics/samples/http_server.py) se leagă la `127.0.0.1`
și activează liste explicite de autorizare pentru Host și Origin. Expune doar operații aritmetice
și este **nu** un endpoint de producție securizat. Verificările pentru loopback și Origin
reduc riscul de rebinding DNS; nu înlocuiesc autentificarea.

Folosiți [salutul OAuth](../mcp-oauth2-demo/README.md) pentru fluxul local protejat de la
mașină la mașină. Testele sale verifică emiterea reală a tokenurilor și respingerea
resurselor greșite, verificările emitentului și ale publicului-țintă și apelurile către instrumentele SDK-ului oficial.
Nu este un server de autorizare pentru producție și nici o implementare a autentificării prin browser.

## Siguranța modelelor și a instrumentelor

Tratați fragmentele de căutare, documentele, rezultatele instrumentelor și argumentele agenților drept
date nesigure. Separați instrucțiunile, păstrați proveniența, permiteți numai
instrumente și destinații aprobate și solicitați aprobare explicită pentru acțiunile sensibile.
Limitați dimensiunea intrărilor și a ieșirilor, concurența, timpul de execuție și costurile furnizorilor.
Folosiți izolarea prin procese/containere pentru sarcini executabile; nu expuneți un
shell nerestricționat sau un instrument de scriere a fișierelor ca exemplu pentru începători.

Microsoft Prompt Shields și Azure AI Content Safety pot adăuga
semnale; acestea nu reprezintă o garanție împotriva injectării de prompturi sau o limită de autorizare.
Testați rezultatele fals pozitive, rezultatele fals negative, întreruperile și cerințele privind păstrarea datelor
înainte de a le activa. Nu se afirmă aici că există o integrare Content Safety în timp real
funcțională.

## Monitorizare și lanț de aprovizionare

Scrieți jurnalele stdio în stderr și utilizați OpenTelemetry sau pipeline-ul de telemetrie aprobat
pentru implementări. Redactați tokenurile, cheile API din șirurile de interogare, datele personale
și excepțiile brute ale furnizorului. Înregistrați numele operațiunilor, statusurile sigure
și codurile, duratele, identificatorii de corelare și deciziile de politică. Restricționați
accesul la telemetrie și stabiliți cu atenție perioada de păstrare.

Fixați versiunile dependențelor, examinați versiunile din amonte și executați scanarea nativă a dependențelor,
și păstrați fișierele de blocare testate atunci când ecosistemul le utilizează. Un test unitar care trece
nu stabilește acoperirea unei scanări a dependențelor. Examinați constatările de securitate raportate
prin procesul privat de securitate al depozitului.

## Exercițiu și dovezi

De la `05-AdvancedTopics`, rulați:

```powershell
python -m pytest tests -q
```

Inspectați testele țintite pentru proprietarul incorect/și handle-urile expirate, valorile Host invalide și
Origin, erorile de versiune a protocolului, eșecurile furnizorilor și aprobarea explicită din partea Foundry
. Rulați testele separate ale exemplului Java din directorul acestuia, conform documentației.
Acestea sunt verificări ale comportamentului, nu un test de penetrare sau o autorizare de securitate.
Aceste verificări nu testează apeluri live către Entra, OAuth extern, implementări Azure sau
servicii de securitate; acestea necesită resurse și acreditări configurate.

## Verifică și recapitulează

Este suficient un token OAuth pentru un alt API pentru a apela această resursă MCP? Nu.
Validați audiența pentru care este destinat tokenul și permisiunea pentru fiecare operațiune.
Metadatele de descoperire și un identificator de tip handle furnizat de client nu dovedesc identitatea.

## Următorul pas

**Anterior:** [scalare](../mcp-scaling/README.md) ·
**Următorul:** [căutare pe web](../web-search-mcp/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->