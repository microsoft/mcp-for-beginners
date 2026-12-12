# Laborator de autentificare enterprise: soluție TypeScript

> Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Această adaptare rulează contractul de bază al laboratorului în același proces, cu aceiași emitenți locali,
audiențe și ID-uri de client ca în [soluția Python](../python/README.md). Nu
necesită SDK-ul MCP, deoarece acoperă emiterea și verificarea tokenurilor, nu un transport
MCP. Fiecare rulare generează cheile de semnare, așa că depozitul nu conține
chei.

## Cerințe preliminare

- Node.js 26.14.0
- Fără resurse cloud, conturi sau acces la rețea

## Rulare

Din acest dosar, rulați:

```powershell
npm ci
npm run build
npm test
```

Așteptați-vă la `tests 13`, `pass 13`, și `fail 0`. Pentru a afișa rezumatul fiecărui scenariu, fără tokenuri, rulați
Pentru a afișa rezumatul fără tokenuri, rulați `npm start`.

## Ce demonstrează testele

Fiecare test se încheie cu un audit, în `src/audit.ts`, care verifică fiecare token
emis sau acceptat și eșuează dacă vreun flux extinde accesul. Un flux care trebuie să
se oprească nu returnează niciun token și niciun rezultat al instrumentului.

| Criteriu | Test |
| --- | --- |
| Trei audiențe distincte în schimbul ID-JAG, iar serverul MCP respinge un ID-JAG | `EMA ID-JAG exchange has three distinct audiences and the MCP server rejects the ID-JAG` |
| Un token cu acreditările clientului nu are un subiect de utilizator și nu poate apela un instrument delegat unui utilizator | `a client credentials token carries no user subject and can't call a user-delegated tool` |
| Un token cu audiență greșită este respins, în timp ce un token de control cu audiența corectă este acceptat | `rejects a token for another resource, and a correctly signed token with the wrong aud` |
| Revenire la delegarea către utilizator când EMA nu este anunțată | `falls back to standard user delegation when the AS doesn't advertise EMA` |
| Eșec curat când EMA este obligatorie sau când nu există o soluție de rezervă | `fails cleanly, with no IdP or token request, when EMA is required or there's no fallback` |
| O nepotrivire RFC 9207 `iss` oprește clientul înainte de orice solicitare de token | `rejects an iss mismatch before any token request`, `compares iss as an exact string and allows no iss only when the AS doesn't advertise it` |
| Un token de reîmprospătare refuzat duce la o nouă autorizare cu aceleași domenii de acces | `handles a declined refresh token by re-authorizing with the same scopes` |
| Nicio `offline_access` solicitare când AS-ul nu o enumeră | `doesn't ask for offline_access when the AS doesn't list it` |
| O reîmprospătare nu adaugă niciodată domenii de acces | `never lets a refresh add scopes` |
| URL-uri de metadate cu cale, în ordinea SEP-2351 | `builds pathful metadata URLs in SEP-2351 order and tries them in that order` |
| Acreditările sunt asociate emitentului | `keys credentials by issuer, so tenant 1 credentials never reach tenant 2` |
| Delegarea către utilizator cu PKCE, `resource`, și autentificare suplimentară | `user delegation steps up to notes:write and acts for Alice` |

Dacă eliminați `iss` comparația din `checkAuthorizationResponse` din
`src/client.ts`, cele două teste RFC 9207 eșuează.

## Ce nu reproduce această adaptare

Laboratorul Python acoperă și următoarele, pe care această adaptare nu le include:

- Furnizorii de autentificare ai SDK-ului MCP Python în raport cu datele de test
- Înregistrarea CIMD și DCR după mutarea serverului, precum și DCR `application_type`
- Tabelele cu încălcările revendicărilor ID-JAG și politica de grupuri IdP
- Un test care trimite antete `Mcp-Method` nepotrivite cu `Mcp-Name` sau
  antete. Serverul de resurse le verifică, dar niciun test din această adaptare nu trimite valori nepotrivite.
- Verificările de consecvență ale transcrierii și ale README-ului

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->