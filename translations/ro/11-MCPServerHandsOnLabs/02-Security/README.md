# Securitate și multi-tenancy

Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Folosiți CPython **3.13.17**, **mcp 2.3.0**, și Inspector, opțional **2.18.0**.
Citiți cerințele actuale privind [autorizarea](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
și [cele mai bune practici de securitate](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices)
împreună cu [aplicația funcțională](../solution/README.md).
Rezervați 45–90 de minute, fără a include configurarea și descărcările. Citiți mai întâi
[laboratorul de arhitectură](../01-Architecture/README.md) ; verificarea izolării în timp real
necesită și baza de date dedicată din [laboratorul 04](../04-Database/README.md).

## Obiective de învățare

- Implementați și verificați RLS pentru izolarea datelor multi-tenant.
- Proiectați autentificarea și autorizarea cu Microsoft Entra ID.
- Configurați jurnalizarea auditului cu protecția adecvată a datelor.
- Aplicați apărarea în profunzime la nivelul aplicației și al bazei de date.
- Validați controalele prin teste sistematice.
- Monitorizați evenimentele de securitate și definiți o procedură de răspuns.

## Stabiliți limita de încredere

Aplicația furnizată este **doar stdio**. Operatorul local de încredere furnizează
`DATABASE_URL` și `ALLOWED_STORES`. Argumentele instrumentelor, răspunsurile de elicitare,
metadatele clientului și textul produsului preluat nu sunt de încredere. Niciunul dintre acestea nu poate adăuga un magazin
la lista permisă a principalului. Folosiți un proces separat și acreditări restricționate pentru baza de date
pentru fiecare limită locală de securitate.

`Principal.authorize` se execută pentru fiecare operațiune a instrumentului înainte de accesul la baza de date prin/furnizorul
. MRTR obține doar o opțiune de magazin lipsă; nu acordă niciodată acces.
Apelantul poate trimite un răspuns de elicitare arbitrar, așadar autorizarea se execută
din nou după selecție. Niciun apel anterior de instrument, răspuns de descoperire, conexiune
sau stare de continuare opacă nu constituie o dovadă de identitate.

## Aplicați controale la nivelul bazei de date

Examinați [schema.sql](../../../../11-MCPServerHandsOnLabs/solution/schema.sql) și
[`PostgresRepository`](../../../../11-MCPServerHandsOnLabs/solution/retail.py).

1. Folosiți o autentificare de execuție care nu este proprietar și nici superutilizator și care moștenește `mcp_reader`,
   nu are `BYPASSRLS`și nu are privilegii de scriere sau de creare a schemei.
1. Activați și impuneți RLS pentru fiecare tabel deținut de un tenant, inclusiv pentru încorporări
   și elementele de linie. Cheile externe compuse includ cheia tenantului.
1. Folosiți politici SELECT cu o valoare implicită de refuz în cazul lipsei setării/magazinului.
1. Deschideți o tranzacție cu acces doar pentru citire înainte de a seta contextul folosind
   `set_config('app.store_id', $1, true)`.
1. Legați fiecare valoare de interogare. Expuneți operațiuni cu nume, nu SQL furnizat de apelant sau identificatori arbitrari de
   tabel/sau coloană.
1. Limitați intervalul de date, numărul de rezultate, dimensiunea pool-ului și timpul de execuție.

O setare PostgreSQL personalizată **nu este un mecanism de autentificare**. Orice deținător
al autentificării la baza de date poate fi capabil să o seteze. Aplicația trebuie să păstreze confidențiale acreditările
bazei de date, să respingă magazinele neautorizate și să nu expună nicio rută SQL arbitrară. Pentru o protecție mai puternică împotriva unei aplicații compromise, folosiți
acreditări separate pentru tenant,
baze de date separate sau o mapare a identității impusă de baza de date./nu impune constrângeri superutilizatorilor sau

`FORCE ROW LEVEL SECURITY` rolurilor. `BYPASSRLS` Furnizarea și ingestia folosesc o autoritate separată pentru operator. Nu includeți niciodată aceste acreditări în configurația gazdei MCP. Exemplul citește doar
nume de clienți sintetice; adăugarea de PII necesită o revizuire a clasificării și a perioadei de păstrare a datelor.
Proiectați o limită de autorizare HTTP la distanță
Principalul local nu este suficient pentru Azure Container Apps sau un server HTTP partajat

## Serverul local nu este suficient pentru Azure Container Apps sau un server HTTP partajat

OAuth deleagă accesul folosind tokenuri; un
emitent **creează un token, iar** publicul
acestuia **identifică destinatarul vizat. Proof Key for Code** Exchange
PKCE (leagă un cod de autorizare de clientul care l-a solicitat.) Falsificarea cererilor inter-site
CSRF (păcălește un browser să trimită o cerere nedorită;) falsificarea cererilor de pe server
SSRF (păcălește un server să acceseze o destinație) nedorită. Rebinding-ul DNS schimbă rezultatele rezolvării numelor pentru a redirecționa o
cerere către o adresă nedorită. Securitatea la nivelul transportului
TLS (protejează) traficul de rețea. Implementați aceste controale înainte de a expune un endpoint:
Traficul de rețea. Implementați aceste controale înainte de a expune un endpoint:

| Domeniu | Proiectare necesară |
| --- | --- |
| Descoperirea resursei protejate | Publicați metadatele RFC 9728 și o `WWW-Authenticate` provocare utilă; clienții descoperă metadatele serverului de autorizare de încredere prin RFC 8414 sau prin descoperirea OpenID Connect. |
| Fluxul cu cod de autorizare | Folosiți OAuth 2.1, PKCE cu S256, potrivirea exactă a URI-ului de redirecționare, protecție CSRF și o stare cu durată scurtă, utilizabilă o singură dată. |
| Indicatori de resurse | Includeți RFC 8707 `resource` atât în cererile de autorizare, cât și în cele de token, identificând URI-ul canonic al serverului MCP. |
| Verificarea tokenurilor | La fiecare cerere, validați semnătura,/algoritmul, emitentul de încredere, publicul serverului MCP, expirarea,/data de început a valabilității și domeniile de aplicare specifice operațiunii; mapați identitatea verificată la magazine pe partea de server. |
| Validarea răspunsului emitentului | Înregistrați emitentul așteptat validat împreună cu cererea PKCE. Comparați orice `iss` prezent cu exactitate, inclusiv în răspunsurile de eroare, înainte de a trimite codul către un endpoint de token. Respingeți un `iss` dacă metadatele anunță `authorization_response_iss_parameter_supported=true`; dacă nu este anunțat și lipsește, specificația permite continuarea. Nu normalizați șirul emitentului. |
| Înregistrarea clientului | Preferați Client ID Metadata Documents (CIMD) sau înregistrarea prealabilă, dacă sunt acceptate. Dynamic Client Registration este depreciată și nu este opțiunea implicită pentru noul exemplu. Tratați metadatele preluate ca fiind de neîncredere și protejați-vă împotriva SSRF și a rebinding-ului DNS. |
| Acreditări pentru servicii din aval | Nu transmiteți niciodată tokenul de acces MCP al clientului către PostgreSQL sau Foundry. Obțineți un token separat, cu domenii de aplicare adecvate, pentru serviciul din aval/sau acreditări. |
| Limita de rețea | Folosiți TLS, validați Host și Origin în raport cu liste explicite de valori permise, respingeți originile nevalide, protejați rezoluția DNS și mențineți listener-ele locale pe loopback. Lipsa Origin nu constituie autentificare. |
| Consimțământ și domeniu de aplicare | Solicitați privilegiul minim și ridicați nivelul doar pentru operațiunea curentă. Un proxy necesită consimțământul utilizatorului pentru fiecare client înainte de autorizarea prin terți. |

Folosiți suportul actual al SDK-ului pentru Streamable HTTP fără stare și clienți compatibili cu protocolul actual
. Cererile HTTP brute necesită antete de rutare corespunzătoare (`Mcp-Method`,
și `Mcp-Name` pentru operațiunile cu nume), metadate de versiune și Authorization la
fiecare cerere. Nu reintroduceți o strângere de mână, un ID de sesiune, un endpoint SSE vechi
sau o setare `logging/setLevel` persistentă.

Această lecție descrie limita la distanță; aplicația nu include un verificator de tokenuri
sau un endpoint cloud. Testați interoperabilitatea serverului de autorizare, a gateway-ului și a Entra
într-o implementare reală, inclusiv prin teste negative.

## Auditați și validați

Păstrați evenimentele de audit ale operatorului pentru refuzurile de autorizare, rezultatul instrumentului, durata
și un identificator de corelare care nu conține informații sensibile. Restricționați accesul și perioada de păstrare.
Nu înregistrați tokenuri bearer, șiruri de conexiune, argumente complete, încorporări de produse
sau date despre clienți. Un mesaj din jurnal constituie o dovadă pentru investigație,
nu o dovadă că accesul a fost refuzat de PostgreSQL.

Rulați [testele offline](../solution/README.md#run-without-external-services)
pentru magazinele refuzate și anularea MRTR. Rulați
[testul cu baza de date reală](../solution/README.md#verify-real-postgresql-isolation)
pentru RLS real, reutilizarea pool-ului, rollback și privilegii doar pentru citire. Simulările testează doar contractul
aplicației; testele de analiză SQL verifică doar sintaxa.

## Exersați

Creați un tabel de amenințări care să includă un apelant de instrumente neîncrezător, o gazdă compromisă, o descriere de produs rău intenționată, o
acreditare de bază de date divulgată și un rol de operator atribuit din greșeală.
Pentru fiecare, identificați prevenirea, detectarea, riscul rezidual și un responsabil.

Pentru autorizarea la distanță, adăugați planuri de teste negative pentru un public incorect, un
token expirat, un emitent incorect, o valoare prezentă, dar nepotrivită pentru `iss`, lipsa unui `iss`,
Origin neîncrezător, acces revocat la magazin și reutilizarea handle-urilor între tenanturi. Înregistrați
eroarea de protocol HTTP/așteptată și confirmați că nu a avut loc niciun apel către serviciile din aval.

Verificați tabelul de amenințări: divulgarea unei acreditări a bazei de date de execuție este un risc rezidual,
deoarece o setare a bazei de date nu autentifică un magazin. Un apel de instrument refuzat
nu ar trebui să ajungă la depozit sau la furnizor.

În cazul unui incident, restricționați accesul, păstrați dovezi anonimizate, revocați acreditările afectate
și/handle-urile prin procesul aprobat, verificați limitele tenanturilor
și urmați [politica de securitate](../../SECURITY.md)a depozitului. Nu publicați
detalii despre vulnerabilități nedezvăluite.

## Ce ați învățat

Autentificarea stabilește cine efectuează apelul; autorizarea limitează operațiunile;
RLS oferă un control suplimentar la nivelul bazei de date.
[Anterior: arhitectură](../01-Architecture/README.md) |
[Următorul: configurarea mediului](../03-Setup/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->