# Implementare practică

[![Construiți, testați și implementați aplicații MCP](../../../translated_images/ro/05.64bea204e25ca891.webp)](https://youtu.be/vCN9-mKBDfQ)

Folosiți sursa cu versiune specificată de mai jos atunci când videoclipul prezintă sintaxa unei versiuni mai vechi a SDK-ului.

Acest capitol transformă conceptele MCP în instrumente, resurse, solicitări și
clienți funcționali. Începeți cu un exemplu local, testați comportamentul protocolului, apoi
luați în considerare controalele suplimentare necesare pentru o implementare la distanță.

Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nivel:** Intermediar. **Durata estimată a exercițiilor practice:** 60–120 de minute,
fără a include configurarea, descărcările și asigurarea resurselor cloud.

## Înainte de a începe

Parcurgeți mai întâi lecțiile despre [testare](../03-GettingStarted/08-testing/README.md) și
[implementare](../03-GettingStarted/09-deployment/README.md) .
Ar trebui să puteți rula un server local, să folosiți un client pentru a apela un instrument și să
explicați de ce accesul la distanță necesită autentificare și autorizare. Alegeți
un limbaj pe care îl puteți citi; nu trebuie să instalați fiecare mediu de execuție.

Un **SDK** (kit de dezvoltare software) este un set de biblioteci pentru construirea de
software. **stdio** (intrare standard/ieșire) permite unui client să schimbe mesaje
cu un proces pe care îl pornește. Un **cache** stochează un rezultat pentru o posibilă reutilizare;
metadatele cache-ului îi indică unui client dacă și pentru cât timp îl poate reutiliza. Un
**gateway** se află între un client și un server și poate verifica sau direcționa solicitările
de rețea.

## Obiective de învățare

La sfârșitul acestei lecții, veți putea să:

- Implementați funcționalități MCP cu un SDK oficial.
- Depanați și testați interacțiuni reale între client și server.
- Construiți instrumente, resurse și solicitări reutilizabile.
- Proiectați un flux de lucru care combină mai multe instrumente.
- Explicați paginarea, tratarea erorilor și limitele implementării la distanță.

## Exercițiu: alegeți un exemplu

1. Selectați un rând și urmați instrucțiunile de configurare și testare. Python este un
   punct de plecare util dacă doriți să vedeți împreună un server și un client.
2. Găsiți un instrument înregistrat și urmăriți-i intrările prin apelul clientului
   și rezultat. Apoi găsiți o resursă sau o solicitare, dacă exemplul respectiv oferă una.
3. Rulați o verificare cu intrări nevalide în testele exemplului. Identificați dacă
   eroarea este de validare, a instrumentului sau de conexiune.
4. Reveniți aici pentru exercițiu și testul de verificare a cunoștințelor de mai jos.

Fișierele README ale exemplelor folosesc comenzi PowerShell; rulați-le din directoarele
indicate. Configurarea și dependențele diferă în funcție de limbaj.

| Exemplu | SDK vizat | Mediu de execuție vizat | Domeniu de interes |
| --- | --- | --- | --- |
| [C#](samples/csharp/README.md) | `ModelContextProtocol` `2.4.1` | SDK .NET `10.0.404` | Server HTTP și orchestrare locală Aspire |
| [Java](samples/java/containerapp/README.md) | SDK Java `2.2.0`, Spring AI `2.1.0` | JDK `25.0.5.1+2`, Maven `3.9.16` | Integrare Spring și limitele furnizorului |
| [JavaScript](samples/javascript/README.md) | Server modular/client `2.4.0` | Node.js `26.14.0` | Instrument de completare, șablon de resursă, evenimente |
| [TypeScript](samples/typescript/README.md) | Server modular/client `2.4.0` | Node.js `26.14.0` | Variantă cu tipizare și teste de protocol comune |
| [Python](samples/python/README.md) | `mcp` `2.3.0` | CPython `3.13.17` | Instrumente, resurse, solicitări, client complet |
| [Paginare](pagination/README.md) | `mcp` `2.3.0` | CPython `3.13.17` | Pagini de catalog cu limite și cursoare validate |
| [Memorare în cache](caching/README.md) | `mcp` `2.3.0` | CPython `3.13.17` | `ttlMs` și `cacheScope` indicii, moduri de cache, stocări partajate |

Acestea sunt criterii de validare, nu o promisiune că fiecare gazdă sau
serviciu extern acceptă această revizie. Versiunile SDK și reviziile protocolului au
numere de versiune diferite. Urmați instrucțiunile de configurare și dovezile din fiecare exemplu.

Instrumentele de completare pentru Node și Python folosesc `demo-model` și răspunsuri simulate.
Acestea nu apelează un furnizor și nu demonstrează calitatea, latența sau consumul real de
tokenuri al unui model. Testele injectează limitele furnizorului acolo unde este cazul; apelurile cloud
live sunt verificări separate.

Referințe oficiale:

- [Prezentare generală a SDK-urilor](https://modelcontextprotocol.io/docs/sdk)
- [C# SDK](https://github.com/modelcontextprotocol/csharp-sdk)
- [SDK Java](https://github.com/modelcontextprotocol/java-sdk)
- [SDK TypeScript](https://github.com/modelcontextprotocol/typescript-sdk)
- [SDK Python](https://github.com/modelcontextprotocol/python-sdk)
- [Specificația curentă](https://modelcontextprotocol.io/specification/2026-07-28/)

## Implementați primitivele serverului

**Resursele** expun context prin URI-uri. Listați resurse sau șabloane de resurse,
apoi citiți un URI specific. Exemplul Python expune `models://` și un
`greeting://{name}` șablon. Accesul la resurse necesită în continuare autorizare atunci când
datele nu sunt publice.

**Solicitările** furnizează mesaje reutilizabile pe care o aplicație le poate prezenta unui
model. Solicitarea Python `review_code` inserează codul furnizat într-o cerere de examinare;
nu execută codul și nici nu efectuează examinarea în sine.

**Instrumentele** expun operații apelabile cu scheme de intrare. Un model poate propune un
apel, dar gazda controlează execuția, aprobarea utilizatorului și accesul. Validați
argumentele, autorizați operația solicitată și returnați o eroare vizibilă în caz de
eșec. Validarea schemei, de una singură, nu autorizează o acțiune.

Citiți sursa asociată, în loc să copiați fragmente mai vechi despre `.tool(...)`, inițializare,
sau apeluri inverse de la server la client. Exemplele Node folosesc înregistrarea modulară a SDK-ului
și punctul de intrare modern `serveStdio` . Clientul Python fixează
revizia și trimite explicit cererea de descoperire, evitând cache-ul sintetic de descoperire
fixată al SDK-ului.

## Testați comportamentul protocolului

Protocolul modern nu folosește `initialize`,
`notifications/initialized`, nici `Mcp-Session-Id`. Fiecare cerere conține
versiunea sa și metadatele clientului. Serverele implementează `server/discover`, returnează
metadatele serverului și resping reviziile neacceptate.

Testele pornesc clienți și servere reale. Unele schimbă mesaje între
procese prin stdio; altele trimit cereri HTTP către o adresă loopback, care
rămâne pe propriul computer. Unele teste examinează și mesajele originale,
inclusiv tipul rezultatului și metadatele cache-ului, nu doar afișarea formatată de Inspector.
formatată de Inspector.

Suita comună Node instalează ambele variante de limbaj, compilează TypeScript
și rulează o singură dată din JavaScript. Suita Python lansează și programele de paginare
și memorare în cache. Pentru comenzile exacte, urmați fișierele README.

Nu trimiteți jurnale la stdout pentru serverele stdio. Diagnosticați o eroare înainte de a reîncerca;
reîncercarea unei operații de scriere fără o cheie de operație la nivel de aplicație și reconciliere poate
repeta efectele secundare. O cheie de operație este un identificator pe care aplicația
îl folosește pentru a recunoaște reîncercările aceleiași operații de scriere; pentru ca protecția să funcționeze, serverul trebuie să o verifice și să o înregistreze.
Reconcilierea înseamnă să verificați dacă operația de scriere a avut deja efect înainte de a decide ce faceți în continuare. Pentru liste mai mari,
urmați exercițiul de
paginare [pentru liste mai mari.](pagination/README.md).

## Configurarea Inspector CLI

Inspector este un instrument opțional pentru trimiterea de cereri către un server MCP; testele
exemplului nu necesită acest instrument. Urmați instrucțiunile de [compilare din sursă](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
pentru a compila Inspector `2.18.0`, apoi setați calea CLI în PowerShell:

```powershell
$env:INSPECTOR_CLI = $inspector
```

Reveniți la directorul exemplului ales și rulați comenzile CLI documentate.
Specificați întotdeauna `--protocol-era modern`: comenzile ad-hoc folosesc implicit
varianta legacy. `--connect-timeout 15000` primește valori în milisecunde. Folosiți o singură opțiune variadică
`--tool-arg` pentru mai multe `key=value` argumente.

Aceasta compilează CLI-ul, nu aplicația web interactivă. Folosiți numai
date de exemplu nesensibile și verificați dependențele înainte de a utiliza date private.

## Securizați o implementare la distanță

Exemplele locale stdio se bazează pe lansarea de procese de încredere. Mutarea unuia în spatele unui
ascultător de rețea nu adaugă automat autentificare sau autorizare.
Pentru Streamable HTTP, fiecare cerere necesită un `Mcp-Method` corespunzător și, acolo unde este
necesar, antete `Mcp-Name` . Un gateway trebuie să păstreze corpul și metadatele
necesare, să valideze sau să redirecționeze provocarea de autentificare corespunzătoare și
să nu reintroducă identificatorul de sesiune eliminat sau fluxul `/sse` legacy.

Azure API Management este un exemplu de gateway. Poate aplica politici și
limita frecvența cererilor, dar serverul trebuie totuși să verifice dacă un token a fost emis
pentru acesta și dacă apelantul poate efectua operația solicitată. Nu transmiteți direct către un serviciu din aval un token
destinat unei alte resurse.
Eliminați acreditările și corpurile sensibile ale cererilor din jurnale.

Parcurgeți acest exercițiu de implementare după ce exemplul local trece testele:

1. Selectați exemplul HTTP și documentați portul, punctul final și mediul de execuție reale.
2. Împachetați sursa curentă, nu un șablon extern legacy presupus
   compatibil cu protocolul. Păstrați secretele în magazinul de secrete al platformei.
3. Configurați HTTPS și autorizarea înainte de a deschide accesul public. Verificați că
   tokenul este destinat acestui server și acordă doar permisiunile de care
   are nevoie apelantul.
4. Configurați gestionarea antetelor/cererilor de către gateway și limitele dimensiunii cererilor,
   duratei de execuție și frecvenței.
5. Cu un client SDK real, verificați descoperirea și o operație permisă prin
   gateway. Verificați și că lipsa tokenurilor, audiențele greșite, permisiunile insuficiente
   și antetele conflictuale pentru numele metodei/provoacă eșecul.
6. Testați curățarea, rotirea acreditărilor și observabilitatea fără a înregistra
   tokenuri sau conținut privat brut.

Exemplele locale nu configurează o implementare la distanță, un furnizor de identitate
sau o politică de gateway. Verificați-le separat înainte de a expune un serviciu.
Asigurarea resurselor poate genera costuri; folosiți un abonament de test și curățați
resursele.

Consultați [specificația de autorizare](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
și [lecțiile despre securitate](../02-Security/README.md) înainte de implementare.

## Exercițiu

Proiectați un flux de lucru pentru o problemă din domeniul dumneavoastră:

1. Identificați trei sau patru operații utile și permisiunile necesare pentru acestea.
2. Desenați interacțiunile dintre gazdă, furnizorul modelului, clientul MCP și server.
3. Implementați o operație folosind modelul SDK real dintr-un exemplu executabil.
4. Adăugați o solicitare care descrie cum să o utilizați fără a acorda autoritate suplimentară.
5. Testați execuția reușită, intrările nevalide, refuzul și o cerere repetată.
6. Decideți pentru ce stare sunt necesare un identificator explicit, o expirare sau o cheie de operație.

## Verificați-vă înțelegerea

1. Care este diferența dintre un instrument, o resursă și o solicitare?
2. De ce validarea schemei, de una singură, nu autorizează apelarea unui instrument?
3. Ce trebuie să facă un client cu un cursor de paginare?

**Verificare:** Un instrument efectuează o operație, o resursă furnizează context, iar o
solicitare furnizează mesaje reutilizabile. Autorizarea stabilește separat dacă
apelantul poate efectua operația. Retrimiteți cursorul nemodificat până când
serverul nu mai returnează un cursor următor.

## Rezumat și pașii următori

Ați urmărit o operație MCP locală și ați analizat ce se schimbă la limita
unei rețele. Continuați cu [paginarea](pagination/README.md) și
[memorarea în cache](caching/README.md) pentru exerciții opționale și specifice, apoi aplicați ceea ce
ați învățat în
[cele mai bune practici](../08-BestPractices/README.md) și
[studiile de caz](../09-CaseStudy/README.md). Pentru o ramificație opțională mai aprofundată, consultați
[subiectele avansate](../05-AdvancedTopics/README.md).

**Lecția anterioară:** [Implementarea serverelor MCP](../03-GettingStarted/09-deployment/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->