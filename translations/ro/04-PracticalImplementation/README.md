# Implementare practică

[![Construiți, testați și implementați aplicații MCP](../../../translated_images/ro/05.64bea204e25ca891.webp)](https://youtu.be/vCN9-mKBDfQ)

Folosiți sursa cu versiune indicată mai jos atunci când videoclipul prezintă o sintaxă mai veche a SDK-ului.

Acest capitol transformă conceptele MCP în instrumente, resurse, prompturi și
clienți funcționali. Începeți cu un exemplu local, testați comportamentul protocolului, apoi
luați în considerare controalele suplimentare necesare pentru o implementare la distanță.

Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nivel:** Intermediar. **Timp estimat de exersare:** 60–120 de minute,
fără a include configurarea, descărcările și furnizarea resurselor cloud.

## Înainte de a începe

Parcurgeți mai întâi lecțiile despre [testare](../03-GettingStarted/08-testing/README.md) și
[implementare](../03-GettingStarted/09-deployment/README.md) .
Ar trebui să puteți rula un server local, să folosiți un client pentru a apela un instrument și să
explicați de ce accesul la distanță necesită autentificare și autorizare. Alegeți
un limbaj pe care îl puteți citi; nu trebuie să instalați fiecare mediu de execuție.

Un **SDK** (kit de dezvoltare software) este un set de biblioteci pentru crearea de
software. **stdio** (intrare standard/ieșire) permite unui client să schimbe mesaje
cu un proces pe care îl pornește. Un **cache** stochează un rezultat pentru o posibilă reutilizare;
metadatele cache-ului îi indică unui client dacă și pentru cât timp îl poate reutiliza. Un
**gateway** se află între un client și un server și poate verifica sau direcționa cereri
de rețea.

## Obiective de învățare

La sfârșitul acestei lecții, veți putea:

- Să implementați funcționalități MCP cu un SDK oficial.
- Să depanați și să testați interacțiuni reale între client și server.
- Să creați instrumente, resurse și prompturi reutilizabile.
- Să proiectați un flux de lucru care combină mai multe instrumente.
- Să explicați paginarea, tratarea erorilor și limitele implementării la distanță.

## Exercițiu: alegeți un exemplu

1. Selectați un rând și urmați instrucțiunile de configurare și testare. Python este un
   punct de pornire util dacă doriți să vedeți împreună un server și un client.
2. Găsiți un instrument înregistrat și urmăriți-i intrările prin apelul clientului
   și rezultat. Apoi găsiți o resursă sau un prompt, dacă exemplul respectiv include unul.
3. Rulați un test cu intrări invalide din testele exemplului. Stabiliți dacă
   eroarea este o eroare de validare, o eroare a instrumentului sau o problemă de conexiune.
4. Reveniți aici pentru exercițiul și verificarea cunoștințelor de mai jos.

Fișierele README ale exemplelor folosesc comenzi PowerShell; rulați-le din directoarele
indicate. Configurarea și dependențele diferă în funcție de limbaj.

| Exemplu | SDK vizat | Mediu de execuție vizat | Punct principal |
| --- | --- | --- | --- |
| [C#](samples/csharp/README.md) | `ModelContextProtocol` `2.4.1` | SDK .NET `10.0.404` | Server HTTP și orchestrare locală cu Aspire |
| [Java](samples/java/containerapp/README.md) | SDK Java `2.2.0`, Spring AI `2.1.0` | JDK `25.0.5.1+2`, Maven `3.9.16` | Integrare Spring și limitele furnizorului |
| [JavaScript](samples/javascript/README.md) | Server modular/client `2.4.0` | Node.js `26.14.0` | Instrument de completare, șablon de resursă, evenimente |
| [TypeScript](samples/typescript/README.md) | Server modular/client `2.4.0` | Node.js `26.14.0` | Echivalent tipizat și teste de protocol partajate |
| [Python](samples/python/README.md) | `mcp` `2.3.0` | CPython `3.13.17` | Instrumente, resurse, prompturi, client complet |
| [Paginare](pagination/README.md) | `mcp` `2.3.0` | CPython `3.13.17` | Pagini de catalog limitate și cursoare validate |
| [Memorare în cache](caching/README.md) | `mcp` `2.3.0` | CPython `3.13.17` | `ttlMs` și `cacheScope` indicii, moduri de cache, depozite partajate |

Acestea sunt criterii de validare, nu o promisiune că fiecare gazdă sau
serviciu extern acceptă această revizie. Versiunile SDK-urilor și reviziile protocolului sunt
numere de versiune diferite. Urmați instrucțiunile proprii de configurare și dovezile fiecărui exemplu.

Instrumentele de completare Node și Python folosesc `demo-model` și răspunsuri simulate.
Nu apelează un furnizor și nu demonstrează calitatea, latența sau consumul real de
tokenuri al unui model. Testele injectează limitele furnizorului, acolo unde este cazul; apelurile cloud
în timp real rămân verificări separate.

Referințe oficiale:

- [Prezentare generală a SDK-urilor](https://modelcontextprotocol.io/docs/sdk)
- [C# SDK](https://github.com/modelcontextprotocol/csharp-sdk)
- [SDK Java](https://github.com/modelcontextprotocol/java-sdk)
- [SDK TypeScript](https://github.com/modelcontextprotocol/typescript-sdk)
- [SDK Python](https://github.com/modelcontextprotocol/python-sdk)
- [Specificația curentă](https://modelcontextprotocol.io/specification/2026-07-28/)

## Implementarea primitivelor serverului

**Resursele** expun context prin URI-uri. Listați resursele sau șabloanele de resurse,
apoi citiți un anumit URI. Exemplul Python expune `models://` și un
`greeting://{name}` șablon. Accesul la resurse necesită în continuare autorizare atunci când
datele nu sunt publice.

**Prompturile** furnizează mesaje reutilizabile pe care o aplicație le poate prezenta unui
model. Promptul Python `review_code` inserează codul furnizat în cererea de examinare;
nu execută codul și nu efectuează examinarea propriu-zisă.

**Instrumentele** expun operațiuni apelabile cu scheme de intrare. Un model poate propune un
apel, dar gazda controlează execuția, aprobarea utilizatorului și accesul. Validați
argumentele, autorizați operațiunea solicitată și returnați o eroare vizibilă în caz de
eșec. Validarea schemei nu autorizează, de una singură, o acțiune.

Citiți sursa accesată prin link în loc să copiați fragmente mai vechi despre `.tool(...)`, inițializare,
sau apeluri inverse de la server la client. Exemplele Node folosesc înregistrarea modulară a SDK-ului
și punctul de intrare modern `serveStdio` . Clientul Python fixează
revizia și trimite explicit cererea de descoperire, evitând cache-ul sintetic de descoperire
cu versiune fixată al SDK-ului.

## Testarea comportamentului protocolului

Protocolul modern nu folosește `initialize`,
`notifications/initialized`, nici `Mcp-Session-Id`. Fiecare cerere include
versiunea și metadatele clientului. Serverele implementează `server/discover`, returnează
metadatele serverului și resping reviziile nesuportate.

Testele pornesc clienți și servere reale. Unele schimbă mesaje între
procese prin stdio; altele trimit cereri HTTP la o adresă de loopback, care
rămâne pe propriul calculator. Unele teste inspectează și mesajele originale,
inclusiv tipul rezultatului și metadatele cache-ului, nu doar afișajul formatat de Inspector.
afișajul formatat de Inspector.

Suita partajată Node instalează ambele variante de limbaj, construiește TypeScript,
și rulează o singură dată din JavaScript. Suita Python lansează și programele de paginare
și de memorare în cache. Urmați instrucțiunile README pentru comenzile exacte.

Păstrați jurnalele în afara stdout pentru serverele stdio. Diagnosticați o eroare înainte de a reîncerca;
reîncercarea unei scrieri fără o cheie de operațiune la nivel de aplicație și reconciliere poate
repeta efectul secundar. O cheie de operațiune este un identificator pe care aplicația
îl folosește pentru a recunoaște reîncercările aceleiași scrieri; serverul trebuie să o verifice și să o înregistreze
pentru ca această protecție să funcționeze. Reconcilierea înseamnă să verificați dacă
scrierea a avut deja efect înainte de a decide ce să faceți în continuare. Pentru liste mai
mari, urmați exercițiul de [paginare](pagination/README.md).

## Configurarea CLI-ului Inspector

Inspector este un instrument opțional pentru trimiterea de cereri către un server MCP;
testele exemplului nu au nevoie de el. Urmați instrucțiunile de [compilare din sursă](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
pentru a compila Inspector `2.18.0`, apoi setați calea CLI în PowerShell:

```powershell
$env:INSPECTOR_CLI = $inspector
```

Reveniți la directorul exemplului ales și rulați comenzile CLI documentate pentru acesta.
Specificați întotdeauna `--protocol-era modern`: în caz contrar, comenzile ad-hoc folosesc implicit
varianta veche. `--connect-timeout 15000` ia milisecunde. Folosiți o singură opțiune variadică
`--tool-arg` pentru mai multe `key=value` argumente.

Aceasta compilează CLI-ul, nu aplicația web interactivă. Folosiți numai
date de exemplu nesensibile și verificați dependențele înainte de a folosi date private.

## Securizarea unei implementări la distanță

Exemplele locale stdio se bazează pe pornirea unor procese de încredere. Mutarea unuia în spatele unui
listener de rețea nu adaugă automat autentificare sau autorizare.
Pentru Streamable HTTP, fiecare cerere are nevoie de un `Mcp-Method` corespunzător și, acolo unde este
necesar, de `Mcp-Name` antete. Un gateway trebuie să păstreze corpul și metadatele
necesare, să valideze sau să transmită provocarea de autentificare corespunzătoare și
să nu reintroducă ID-ul de sesiune eliminat sau fluxul `/sse` vechi.

Azure API Management este un exemplu de gateway. Poate aplica politici și
limita frecvența cererilor, dar serverul trebuie totuși să verifice dacă tokenul a fost emis
pentru el și dacă apelantul poate efectua operațiunea solicitată. Nu transmiteți direct către un serviciu din aval
un token destinat altei resurse.
Eliminați acreditările și corpurile sensibile ale cererilor din jurnale.

Folosiți acest exercițiu de implementare după ce exemplul local trece testele:

1. Selectați exemplul HTTP și documentați portul, punctul final și mediul de execuție reale.
2. Împachetați sursa curentă, nu un șablon extern vechi despre care se presupune că este
   compatibil cu protocolul. Păstrați secretele în depozitul de secrete al platformei.
3. Configurați HTTPS și autorizarea înainte de a deschide accesul public. Verificați dacă
   tokenul este destinat acestui server și acordă numai permisiunile de care
   are nevoie apelantul.
4. Configurați tratarea antetelor/cererilor de gateway și limitele dimensiunii cererilor,
   ale timpului de execuție și ale frecvenței.
5. Verificați descoperirea și o operațiune permisă prin gateway, folosind un client SDK
   real. Verificați și dacă tokenurile lipsă, publicul greșit, permisiunile insuficiente
   și antetele cu nume de metodă/conflictuale provoacă erori.
6. Testați curățarea, rotirea acreditărilor și observabilitatea fără a înregistra
   tokenuri sau conținut privat brut.

Exemplele locale nu configurează o implementare la distanță, un furnizor de identitate
sau o politică de gateway. Verificați-le separat înainte de a expune un serviciu.
Furnizarea resurselor poate genera costuri; folosiți un abonament de test și curățați
resursele.

Consultați [specificația privind autorizarea](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
și [lecțiile despre securitate](../02-Security/README.md) înainte de implementare.

## Exercițiu

Proiectați un flux de lucru pentru o problemă din domeniul dvs.:

1. Identificați trei sau patru operațiuni utile și permisiunile necesare.
2. Desenați interacțiunea dintre gazdă, furnizorul modelului, clientul MCP și server.
3. Implementați o operațiune folosind modelul SDK real dintr-un exemplu executabil.
4. Adăugați un prompt care descrie cum se folosește, fără a acorda autoritate suplimentară.
5. Testați execuția reușită, intrările invalide, refuzul și o cerere repetată.
6. Decideți pentru ce stare este nevoie de un identificator explicit, de o expirare sau de o cheie de operațiune.

## Verificați-vă înțelegerea

1. Care este diferența dintre un instrument, o resursă și un prompt?
2. De ce validarea schemei nu autorizează, de una singură, un apel de instrument?
3. Ce trebuie să facă un client cu un cursor de paginare?

**Verificare:** Un instrument efectuează o operațiune, o resursă furnizează context, iar un
prompt furnizează mesaje reutilizabile. Autorizarea decide separat dacă
apelantul poate efectua operațiunea. Retrimiteți cursorul neschimbat până când
serverul nu mai returnează un cursor următor.

## Rezumat și pașii următori

Ați urmărit o operațiune MCP locală și ați analizat ce se schimbă la o limită
de rețea. Continuați cu exercițiile opționale și concentrate despre [paginare](pagination/README.md) și
[memorare în cache](caching/README.md) apoi aplicați ceea ce
ați învățat în
[cele mai bune practici](../08-BestPractices/README.md) și
[studii de caz](../09-CaseStudy/README.md). Pentru o ramură opțională mai aprofundată, consultați
[subiectele avansate](../05-AdvancedTopics/README.md).

**Lecția anterioară:** [Implementarea serverelor MCP](../03-GettingStarted/09-deployment/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->