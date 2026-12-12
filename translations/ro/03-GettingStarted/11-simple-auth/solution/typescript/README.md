# Autorizare JWT locală

Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Rulează un server local care verifică un token de instruire semnat și domeniul său de aplicare.

## Ce vei învăța

Generează un token, apelează un instrument protejat și explorează un domeniu de aplicare respins.

## Cerințe preliminare

Folosește Node.js 26.14.0 LTS. Acest exercițiu local HS256 te învață validarea tokenurilor și
verificarea domeniilor de aplicare, nu OAuth pentru producție. Nu-l expune public și nu reutiliza tokenurile sale
de instruire.
Consultă mai întâi [lecția despre autentificare](../../README.md) .

## Configurare și rulare

Din acest director, instalează dependențele și construiește proiectul:

```sh
npm ci
npm run build
```

Generează un secret de semnare în PowerShell, apoi un token cu durată scurtă:

```powershell
$env:JWT_SECRET = [Convert]::ToHexString([System.Security.Cryptography.RandomNumberGenerator]::GetBytes(32))
npm run generate
npm start
```

Generatorul stochează tokenul în fișierul ignorat `.env.token` fără să-l
afișeze sau să modifice `.env`. Generarea unui alt token înlocuiește `.env.token`.
Nu partaja tokenul și nu include fișierul în commit. Restricționează accesul la fișier folosind
permisiunile sistemului tău de operare. Tokenul expiră după o oră.
Pe sistemele POSIX, generatorul setează permisiuni doar pentru proprietar înainte de scriere,
inclusiv atunci când înlocuiește un fișier existent. Pe Windows, configurează ACL-ul fișierului
tu; biții de mod POSIX nu oferă protecție prin ACL pe Windows.
Într-un al doilea terminal din acest director, rulează `npm run client`. Clientul citește
acest token și fixează `2026-07-28`;
serverul verifică HS256, expirarea, emitentul, publicul, utilizatorul și `User.Read` domeniul de aplicare
la fiecare solicitare. Setează același `JWT_SECRET` domeniu de aplicare

Serverul ascultă pe `127.0.0.1:8000/mcp`și respinge antetele Host și/Origin care nu sunt de încredere,
și nu menține transporturi de sesiune. `process-files` primește
explicit lista de fișiere, în loc să persiste starea ascunsă per sesiune. Clientul
raportează `Files processed: 3`: exemplul numără numele furnizate; nu
citește fișierele respective. În `src/server.ts`, schimbă domeniul de aplicare obligatoriu din `User.Read`
în `User.Write`, reconstruiește și repornește pentru a observa un `403`. Restabilește domeniul de aplicare
inițial și reconstruiește proiectul când ai terminat.

## Concepte

Un token web JSON (JWT) conține revendicări precum emitentul și publicul său.
HS256 semnează tokenul folosind un secret comun; un domeniu de aplicare identifică o permisiune.
Acest exercițiu local nu este un server de autorizare OAuth.

## Depanare

Dacă clientul sau scriptul de verificare a tokenului raportează `Run npm run generate first`,
rulează `npm run generate` din acest director pentru a crea `.env.token`, apoi încearcă din nou.

Dacă clientul primește `401`, generează un token nou folosind același `JWT_SECRET`
folosit de serverul în execuție. Verifică dacă serverul rulează în cazul în care conexiunea
este refuzată.

## Rulează testele de regresie

Rulează `npm test` din acest director pentru testele de generare a tokenurilor și de
regresie a fișierelor de token. Suita comună de validare JavaScript rulează și aceste teste.
Testul permisiunilor POSIX este omis pe Windows și nu validează ACL-urile Windows.

## Verifică-ți înțelegerea

Este suficientă doar o semnătură validă pentru a acorda acces? Nu. Acest server verifică și
revendicările tokenului și domeniul de aplicare obligatoriu.

## Rezumat

Serverul verifică semnătura tokenului, revendicările și domeniul de aplicare obligatoriu.

## Ce urmează

Continuă cu [OAuth](../../../../05-AdvancedTopics/mcp-oauth2-demo/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->