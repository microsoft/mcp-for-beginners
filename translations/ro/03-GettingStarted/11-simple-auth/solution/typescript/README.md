# Autorizare JWT locală

Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Rulați un server local care verifică un token de instruire semnat și domeniul său de autorizare.

## Ce veți învăța

Generați un token, apelați un instrument protejat și explorați un domeniu de autorizare respins.

## Cerințe preliminare

Folosiți Node.js 26.14.0 LTS. Acest exercițiu local HS256 vă învață validarea tokenurilor și
verificarea domeniilor de autorizare, nu OAuth pentru producție. Nu îl expuneți public și nu reutilizați
tokenurile de instruire.
Parcurgeți mai întâi [lecția despre autentificare](../../README.md) .

## Configurare și rulare

Din acest director, instalați dependențele și compilați:

```sh
npm ci
npm run build
```

Generați un secret de semnare în PowerShell, apoi un token cu durată scurtă:

```powershell
$env:JWT_SECRET = [Convert]::ToHexString([System.Security.Cryptography.RandomNumberGenerator]::GetBytes(32))
npm run generate
npm start
```

Generatorul stochează tokenul în fișierul `.env.token` ignorat, fără
să îl afișeze sau să modifice `.env`. Generarea unui alt token înlocuiește `.env.token`.
Nu partajați tokenul și nu adăugați fișierul în sistemul de control al versiunilor. Restricționați accesul la fișier folosind
permisiunile sistemului dvs. de operare. Tokenul expiră după o oră.
Pe sistemele POSIX, generatorul setează permisiuni doar pentru proprietar înainte de a scrie,
inclusiv atunci când înlocuiește un fișier existent. Pe Windows, configurați singuri ACL-ul fișierului;
biții de mod POSIX nu asigură protecția ACL pe Windows.
Într-un al doilea terminal din acest director, rulați `npm run client`. Clientul citește
acest token și fixează `2026-07-28`;
serverul verifică HS256, expirarea, emitentul, publicul, utilizatorul și `User.Read` domeniul de autorizare
la fiecare solicitare. Setați aceeași valoare pentru `JWT_SECRET` la repornirea serverului.

Serverul ascultă pe `127.0.0.1:8000/mcp`, respinge valorile neautorizate din antetele Host/Origin,
și nu menține transporturi de sesiune. `process-files` primește lista de fișiere
în mod explicit, în loc să persisteze o stare ascunsă per sesiune. Clientul
raportează `Files processed: 3`: exemplul numără numele furnizate; nu
citește acele fișiere. În `src/server.ts`, modificați domeniul de autorizare necesar din `User.Read`
în `User.Write`, recompilați și reporniți pentru a observa un `403`. Restabiliți domeniul de autorizare inițial
și recompilați când ați terminat.

## Concepte

Un JSON Web Token (JWT) conține declarații precum emitentul și publicul său.
HS256 semnează tokenul folosind un secret partajat; un domeniu de autorizare identifică o permisiune.
Acest exercițiu local nu este un server de autorizare OAuth.

## Depanare

Dacă clientul sau scriptul de verificare a tokenului raportează `Run npm run generate first`,
rulați `npm run generate` din acest director pentru a crea `.env.token`, apoi încercați din nou.

Dacă clientul primește `401`, generați un token nou folosind același `JWT_SECRET`
folosit de serverul care rulează. Dacă conexiunea
este refuzată, verificați dacă serverul rulează.

## Rulați testele de regresie

Rulați `npm test` din acest director pentru testele de regresie privind generarea tokenurilor și fișierele cu tokenuri.
Suita comună de validare JavaScript rulează și aceste teste.
Testul permisiunilor POSIX este omis pe Windows și nu validează ACL-urile Windows.

## Verificați-vă înțelegerea

Este suficientă o semnătură validă pentru a acorda acces? Nu. Acest server verifică și
declarațiile tokenului și domeniul de autorizare necesar.

## Rezumat

Serverul verifică semnătura tokenului, declarațiile și domeniul de autorizare necesar.

## Ce urmează

Continuați cu [OAuth](../../../../05-AdvancedTopics/mcp-oauth2-demo/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->