# Securitate și multi-tenancy

Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Folosiți CPython **3.13.17**, **mcp 2.3.0**, și Inspector opțional **2.18.0**.
Citiți versiunea actuală a [cerințelor de autorizare](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
și a [bunelor practici de securitate](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices)
împreună cu [aplicația executabilă](../solution/README.md).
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

Aplicația furnizată este **doar pentru stdio**. Operatorul local de încredere furnizează
`DATABASE_URL` și `ALLOWED_STORES`. Argumentele instrumentelor, răspunsurile la solicitările de informații suplimentare,
metadatele clientului și textul produsului recuperat nu sunt de încredere. Niciunul dintre acestea nu poate adăuga un magazin
la lista de permisiuni a principalului. Folosiți un proces separat și acreditări restricționate pentru baza de date
pentru fiecare limită locală de securitate.

`Principal.authorize` rulează pentru fiecare operațiune a instrumentului, înainte de accesul la baza de date/furnizorului
. MRTR obține doar o alegere de magazin care lipsește; nu acordă niciodată acces.
Apelantul poate trimite un răspuns arbitrar la solicitarea de informații suplimentare, așa că autorizarea rulează
din nou după selecție. Niciun apel anterior de instrument, răspuns de descoperire, conexiune
sau stare de continuare opacă nu constituie o dovadă de identitate.

## Stratificați controalele bazei de date

Examinați [schema.sql](../../../../11-MCPServerHandsOnLabs/solution/schema.sql) și
[`PostgresRepository`](../../../../11-MCPServerHandsOnLabs/solution/retail.py).

1. Folosiți o autentificare de execuție care nu este proprietar și nici superutilizator și care moștenește `mcp_reader`,
   nu are `BYPASSRLS`, și nu are privilegii de scriere sau de creare a schemei.
1. Activați și impuneți RLS pentru fiecare tabel deținut de un tenant, inclusiv pentru încorporări
   și elemente de linie. Cheile externe compuse includ cheia tenantului.
1. Folosiți politici SELECT cu o configurație implicită de magazin/goală, care refuză accesul în caz de eroare.
1. Deschideți o tranzacție doar pentru citire înainte de a configura contextul folosind
   `set_config('app.store_id', $1, true)`.
1. Asociați fiecare valoare a interogării. Expuneți operațiuni denumite, nu SQL furnizat de apelant sau identificatori arbitrar aleși pentru
   tabele/și coloane.
1. Limitați intervalul de date, numărul de rezultate, dimensiunea pool-ului și timpul de execuție.

O setare PostgreSQL personalizată **nu este un mecanism de autentificare**. Orice deținător
al autentificării bazei de date ar putea să o poată configura. Aplicația trebuie să păstreze confidențiale acreditările
bazei de date, să respingă magazinele neautorizate și să nu expună nicio rută SQL arbitrară. Pentru
o protecție mai puternică împotriva compromiterii aplicației, folosiți
acreditări separate pentru tenant/baze de date sau o asociere de identitate impusă de baza de date.

`FORCE ROW LEVEL SECURITY` nu limitează superutilizatorii sau `BYPASSRLS` rolurile.
Aprovizionarea și ingestia folosesc autoritatea unui operator separat. Nu introduceți niciodată aceste
acreditări în configurația gazdei MCP. Exemplul citește doar nume sintetice de clienți; adăugarea de date cu caracter personal necesită o analiză a clasificării și retenției datelor.
Aprovizionarea și ingestia folosesc autoritatea unui operator separat. Nu introduceți niciodată aceste acreditări în configurația gazdei MCP. Exemplul citește doar nume sintetice de clienți; adăugarea de date cu caracter personal necesită o analiză a clasificării și retenției datelor.

## Proiectați o limită de autorizare HTTP la distanță

Principalul local nu este suficient pentru Azure Container Apps sau un server HTTP partajat
. OAuth deleagă accesul folosind tokenuri; un **emitent** creează un token, iar
audiența **acestuia** identifică destinatarul vizat. Proof Key for Code
Exchange ((PKCE)) asociază un cod de autorizare cu clientul care l-a solicitat.
Falsificarea cererilor între site-uri ((CSRF)) păcălește un browser să trimită o cerere nedorită;
falsificarea cererilor pe server ((SSRF)) păcălește un server să acceseze o destinație nedorită. Rebinding-ul DNS schimbă rezultatele rezolvării numelor pentru a redirecționa o
cerere către o adresă neintenționată. Transport Layer Security
(TLS) (protejează) traficul de rețea. Implementați aceste controale înainte de a expune un endpoint:
traficul de rețea. Implementați aceste controale înainte de a expune un endpoint:

| Domeniu | Proiectare necesară |
| --- | --- |
| Descoperirea resurselor protejate | Publicați metadatele RFC 9728 și o `WWW-Authenticate` provocare utilă; clienții descoperă metadatele serverului de autorizare de încredere prin RFC 8414 sau prin descoperirea OpenID Connect. |
| Fluxul codului de autorizare | Folosiți OAuth 2.1, PKCE cu S256, potrivirea exactă a URI-ului de redirecționare, protecție CSRF și o stare cu durată scurtă de utilizare unică. |
| Indicatori de resurse | Includeți RFC 8707 `resource` atât în cererile de autorizare, cât și în cele de token, identificând URI-ul canonic al serverului MCP. |
| Verificarea tokenurilor | La fiecare cerere, validați semnătura,/algoritmul, emitentul de încredere, audiența serverului MCP, expirarea,/data de început a valabilității și domeniile de aplicare specifice operațiunii; asociați identitatea verificată cu magazinele pe partea de server. |
| Validarea răspunsului emitentului | Înregistrați emitentul așteptat și validat împreună cu cererea PKCE. Comparați orice valoare prezentă `iss` exact, inclusiv în răspunsurile de eroare, înainte de a trimite codul către un endpoint de token. Respingeți o valoare lipsă `iss` dacă metadatele o anunță `authorization_response_iss_parameter_supported=true`; dacă nu este anunțată și lipsește, specificația permite continuarea. Nu normalizați șirul emitentului. |
| Înregistrarea clientului | Preferați Client ID Metadata Documents ((CIMD)) sau înregistrarea prealabilă, dacă sunt acceptate. Înregistrarea dinamică a clientului este depreciată, nu este opțiunea implicită a noului exemplu. Tratați metadatele preluate ca fiind de neîncredere și protejați-vă împotriva SSRF și a rebinding-ului DNS. |
| Acreditări pentru servicii din aval | Nu transmiteți niciodată tokenul de acces MCP al clientului către PostgreSQL sau Foundry. Obțineți separat un token pentru serviciul din aval, cu domenii de aplicare adecvate, folosind o/acreditare separată. |
| Limita de rețea | Folosiți TLS, validați Host și Origin în raport cu liste de permisiuni explicite, respingeți origin-urile nevalide, protejați rezolvarea DNS și păstrați ascultătoarele locale pe loopback. Absența Origin nu reprezintă autentificare. |
| Consimțământ și domeniu de aplicare | Solicitați cele mai restrânse privilegii și ridicați nivelul doar pentru operațiunea curentă. Un proxy necesită consimțământul utilizatorului, pentru fiecare client, înainte de autorizarea terților. |

Folosiți suportul actual, fără stare, pentru Streamable HTTP din SDK și clienți care folosesc protocolul actual.
Cererile HTTP brute necesită antete de rutare care se potrivesc (`Mcp-Method`,
și `Mcp-Name` pentru operațiunile denumite), metadate de versiune și Authorization la
fiecare cerere. Nu reintroduceți o fază de handshake, un ID de sesiune, un endpoint SSE vechi
sau o setare `logging/setLevel` persistentă.

Această lecție descrie limita de autorizare la distanță; aplicația nu include un verificator de tokenuri
sau un endpoint cloud. Testați interoperabilitatea serverului de autorizare, a gateway-ului și a Entra
într-o implementare reală, inclusiv prin teste negative.

## Auditați și validați

Păstrați evenimentele de audit ale operatorului pentru refuzurile de autorizare, rezultatul instrumentului, durata
și un identificator de corelare care nu conține informații sensibile. Limitați accesul și perioada de păstrare.
Nu înregistrați tokenuri bearer, șiruri de conexiune, argumente complete, încorporări ale produselor
sau date ale clienților. Un mesaj din jurnal este o dovadă pentru investigare,
nu dovada că accesul a fost refuzat de PostgreSQL.

Rulați [testele offline](../solution/README.md#run-without-external-services)
pentru magazinele refuzate și anularea MRTR. Rulați
[testul bazei de date live](../solution/README.md#verify-real-postgresql-isolation)
pentru RLS real, reutilizarea pool-ului, rollback și privilegii doar pentru citire. Simulările testează doar contractul aplicației; testele de analiză SQL verifică doar sintaxa.
Simulările testează doar contractul aplicației; testele de analiză SQL verifică doar sintaxa.

## Exersați

Creați un tabel al amenințărilor care să includă un apelant neautorizat al instrumentului, o gazdă compromisă, o descriere rău intenționată
a produsului, acreditări ale bazei de date divulgate și un rol de operator atribuit greșit.
Pentru fiecare, identificați prevenirea, detectarea, riscul rezidual și un responsabil.

Pentru autorizarea la distanță, adăugați planuri de teste negative pentru o audiență greșită, un token expirat,
un emitent greșit, o valoare `iss`prezentă, dar nepotrivită, un `iss`,
Origin de neîncredere, acces revocat la magazin și reutilizarea unui identificator între tenanți. Înregistrați
eroarea de protocol HTTP/așteptată și confirmați că nu a avut loc niciun apel în aval.

Verificați tabelul amenințărilor: divulgarea unei acreditări a bazei de date de execuție este un risc rezidual,
deoarece o setare a bazei de date nu autentifică singură un magazin. Un apel
de instrument refuzat nu ar trebui să ajungă la depozit sau la furnizor.

În cazul unui incident, restricționați accesul, păstrați dovezi igienizate, revocați acreditările și
identificatorii/prin procesul aprobat, verificați limitele dintre tenanți
și urmați [politica de securitate](../../SECURITY.md)a depozitului. Nu publicați
în mod public detalii despre vulnerabilități nedezvăluite.

## Ce ați învățat

Autentificarea stabilește cine apelează; autorizarea limitează operațiunile;
RLS oferă un control suplimentar la nivelul bazei de date.
[Anterior: arhitectură](../01-Architecture/README.md) |
[Următorul: configurarea mediului](../03-Setup/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->