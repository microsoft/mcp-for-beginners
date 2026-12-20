# Exemplu: Host de bază

Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

O gazdă locală de referință care se conectează la serverele MCP actuale și redă
interfețele instrumentelor într-un sandbox iframe cu origine separată. Nu constituie o limită de securitate pentru producție
pentru aplicații arbitrare care nu sunt de încredere.

Acest host de bază poate fi folosit și pentru a testa aplicațiile MCP în timpul dezvoltării locale.

## Ce vei învăța

Conectați gazda la un server local al aplicației și examinați modul în care acesta redă o interfață pentru instrumente.

## Cerințe preliminare

Folosiți Node.js 26.14.0 LTS și un browser. Începeți de la o clonă completă a depozitului și
parcurgeți [lecția MCP Apps](../../../README.md).

## Fișiere cheie

- [`index.html`](../../../../../../../03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host/index.html) / [`src/index.tsx`](../../../../../../../03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host/src/index.tsx) - Gazdă React
  pentru selectarea instrumentelor, parametri și gestionarea iframe-urilor.
- [`sandbox.html`](../../../../../../../03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host/sandbox.html) / [`src/sandbox.ts`](../../../../../../../03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host/src/sandbox.ts) - Extern
  proxy pentru iframe, cu validare și transmitere bidirecțională a mesajelor.
- [`src/implementation.ts`](../../../../../../../03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host/src/implementation.ts) - Conexiune la server,
  apelarea instrumentelor și configurarea AppBridge.

## Începerea

Rulați `npm test` pentru verificarea regresiei temei cu Vitest 4 și
`npm run build` pentru a verifica tipurile și a crea pachetul pentru ambele pagini gazdă.
Mai întâi compilați și porniți [serverul aplicației](../../../code/typescript/README.md).
Apoi, din acest director, porniți aplicația gazdă:

```bash
npm ci
npm run start
# Open http://127.0.0.1:8080
```

În mod implicit, gazda se conectează la `http://127.0.0.1:3001/mcp` folosind fixarea
`2026-07-28` descoperirii, fără SSE sau fallback la versiunile anterioare. Ambele porturi ale gazdei
8080 și 8081 trebuie să fie libere. Serverele ascultă numai pe `127.0.0.1` și resping
gazdele și originile neincluse în listă. Configurați endpointuri MCP diferite cu un tablou JSON
în `SERVERS`:

```bash
SERVERS='["http://127.0.0.1:1234/mcp"]' npm run start
```

În browser, selectați serverul și `get-time` instrumentul, apoi selectați **Apelare
instrument**. Inspectați marcajul temporal returnat și interfața redată; marcajul temporal
variază.

## Arhitectură

Acest exemplu folosește un model de sandbox cu două iframe-uri pentru a izola interfața:

```text
Host (port 8080)
  └── Outer iframe (port 8081) - sandbox proxy
        └── Inner iframe (srcdoc) - untrusted tool UI
```

**De ce două iframe-uri?**

- Iframe-ul exterior rulează pe o origine separată (port 8081), împiedicând accesul direct
  la gazdă.
- Iframe-ul interior primește HTML prin `srcdoc` iar sandbox-ul îl restricționează prin
  atribute.
- Mesajele circulă prin iframe-ul exterior, care le validează și le retransmite.

Separarea originilor și restricțiile sandbox reduc accesul la DOM-ul gazdei.
Revizuiți validarea mesajelor, CSP, domeniile de resurse permise, autorizarea,
și configurația de implementare înainte de a avea încredere în conținutul aplicației externe.

## Depanare

Dacă gazda nu se poate conecta, verificați dacă serverul aplicației rulează la
`http://127.0.0.1:3001/mcp` și dacă porturile 8080 și 8081 sunt libere.
Dacă interfața nu apare, inspectați rezultatul instrumentului și reconstruiți interfața de utilizator a
serverului aplicației.

## Verifică-ți înțelegerea

Restricțiile pentru iframe înlocuiesc analiza controalelor de securitate ale unei aplicații? Nu.
Analizați și validarea mesajelor, permisiunile și setările de implementare.

## Rezumat

Gazda se conectează la un server MCP și redă resursa aplicației asociate acestuia.

## Ce urmează

Reveniți la [lecția MCP Apps](../../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->