# Autentificare locală cu token bearer

Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Porniți un server local protejat cu un token bearer.

## Ce veți învăța

Trimiteți un token demonstrativ într-o solicitare și observați respingerea unui token nevalid.

## Cerințe preliminare

Folosiți Node.js 26.14.0 LTS. Acesta este un token demonstrativ local, nu un server de autorizare
OAuth sau un sistem de autentificare pentru producție. Implementările la distanță
necesită HTTPS și fluxul de autorizare din specificație.
Consultați mai întâi [lecția despre autentificare](../../../README.md) .

## Configurare și pornire

Din acest director, instalați dependențele și compilați exemplul:

```sh
npm ci
npm run build
```

În PowerShell, generați un token demonstrativ aleatoriu și porniți serverul:

```powershell
$env:MCP_TOKEN = [Convert]::ToHexString([System.Security.Cryptography.RandomNumberGenerator]::GetBytes(32))
$env:MCP_TOKEN
npm start
```

Copiați tokenul afișat într-un loc privat; nu îl includeți într-un commit și nu partajați rezultatul din terminal.
Într-un al doilea terminal PowerShell din acest director, setați
`$env:MCP_TOKEN = "<the-token-from-the-first-terminal>"` și rulați
`npm run client`.
Clientul fixat descoperă serverul și apelează `get-current-time`.
Rezultatul afișează instrumentul respectiv și include ora UTC curentă; ora variază.
Serverul se leagă doar de `127.0.0.1:8000`, verifică Host și Origin și validează
tokenul bearer la fiecare solicitare. Nu creează o sesiune MCP.

Schimbați valoarea variabilei de mediu a clientului pentru a verifica `401 Unauthorized`. Valorile lipsă
și valorile fără prefixul `Bearer` sunt, de asemenea, respinse.

## Concepte

Un token bearer oferă acces oricui îl prezintă. Păstrați-l privat.
Acest exemplu compară un token local; nu emite și nu validează tokenuri OAuth.

## Depanare

Dacă clientul nu se poate conecta, verificați dacă serverul încă rulează, dacă ambele
terminale folosesc același token și dacă portul 8000 nu este ocupat de alt proces.

## Verificați-vă înțelegerea

Este tokenul demonstrativ o implementare OAuth pentru producție? Nu. Acest exemplu
folosește un token bearer local și nu implementează un server de autorizare.

## Rezumat

Clientul trimite un token demonstrativ local împreună cu fiecare solicitare către server.

## Ce urmează

Continuați cu [soluția de autentificare](../../../solution/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->