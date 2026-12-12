# Autentificare locală cu token bearer

Această lecție vizează [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Rulează un server local protejat de o credențială bearer.

## Ce vei învăța

Trimite un token de instruire împreună cu o solicitare și observă respingerea unui token nevalid.

## Cerințe preliminare

Folosește Node.js 26.14.0 LTS. Aceasta este o credențială locală de instruire, nu un server de autorizare OAuth
sau un design de autentificare pentru producție. Implementările la distanță
necesită HTTPS și fluxul de autorizare specificației.
Consultă [lecția despre autentificare](../../../README.md) mai întâi.

## Configurare și rulare

Din acest director, instalează dependențele și construiește exemplul:

```sh
npm ci
npm run build
```

În PowerShell, generează un token de instruire aleatoriu și pornește serverul:

```powershell
$env:MCP_TOKEN = [Convert]::ToHexString([System.Security.Cryptography.RandomNumberGenerator]::GetBytes(32))
$env:MCP_TOKEN
npm start
```

Copiază tokenul afișat într-un loc privat; nu îl include în commit-uri și nu partaja rezultatul din terminal.
Într-un al doilea terminal PowerShell din acest director, setează
`$env:MCP_TOKEN = "<the-token-from-the-first-terminal>"` și rulează
`npm run client`.
Clientul cu versiunea fixată descoperă serverul și apelează `get-current-time`.
Rezultatul enumeră acel instrument și include ora UTC curentă; ora variază.
Serverul ascultă doar pe `127.0.0.1:8000`, verifică Host și Origin și validează
credențiala bearer la fiecare solicitare. Nu creează o sesiune MCP.

Modifică valoarea variabilei de mediu a clientului pentru a verifica `401 Unauthorized`. Lipsa
credențialelor și credențialele fără prefixul `Bearer` sunt respinse și ele.

## Concepte

O credențială bearer oferă acces oricui o prezintă. Păstreaz-o privată.
Acest exemplu compară un token local; nu emite și nu validează tokenuri OAuth.

## Depanare

Dacă clientul nu se poate conecta, verifică dacă serverul încă rulează și dacă ambele
terminale folosesc același token și dacă portul 8000 nu este ocupat de alt proces.

## Verifică-ți cunoștințele

Tokenul de instruire este o implementare OAuth pentru producție? Nu. Acest exemplu
folosește o credențială bearer locală și nu implementează un server de autorizare.

## Rezumat

Clientul trimite un token local de instruire împreună cu fiecare solicitare către server.

## Ce urmează

Continuă cu [soluția de autentificare](../../../solution/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->