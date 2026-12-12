# Politica gateway-ului în TypeScript

> Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Această adaptare a [fixture-ului Python](../python/README.md) folosește SDK-ul modular
TypeScript SDK 2.4.0 (`@modelcontextprotocol/client` și
`@modelcontextprotocol/server`). Include doar teste, fără un script demonstrativ
Citiți mai întâi [prezentarea lecției](../../README.md) .

## Cerințe preliminare și configurare

Folosiți Node.js 26.14.0. În acest director:

```powershell
npm ci
```

`npm ci` instalează versiunile exacte din `package-lock.json`. Pachetele SDK
sunt fixate la versiunea 2.4.0. Laboratorul folosește și `jose` pentru a semna și verifica tokenurile de laborator
și `zod` pentru schemele de intrare ale instrumentelor.

## Verificare

```powershell
npm test
npm run build
```

Așteptați-vă la 27 de teste reușite: rezumatul afișează `tests 27`, `pass 27`, iar
`fail 0`. `npm run build`
verifică sursele și testele în mod strict și scrie `dist/`.

Testele nu necesită conexiune la internet. Doar gateway-ul ascultă pe un port de loopback, ales de
sistemul de operare. Gateway-ul apelează serverul MCP și stub-ul furnizorului
în același proces, așadar acest port nu are un server sau un listener al furnizorului separat.

| Grup de teste | Criteriu |
| --- | --- |
| „antetele de rutare trebuie să corespundă corpului” | `Mcp-Method`, `Mcp-Name`, iar versiunea protocolului să corespundă corpului; `tools/list` fără `Mcp-Name` trece. |
| „Mcp-Param-Region reflectă argumentul region adnotat” | Clientul SDK reflectă `Region`; adnotările nevalide și neconcordanțele dintre antet și/corp sunt respinse. |
| „autorizarea provine din token, niciodată din antete” | Eșecurile de emitent, audiență și expirare (401) sunt distincte de eșecurile de domeniu de autorizare (403); identitatea provine doar din token. |
| „autorizare suplimentară” | Provocare, consimțământ, reuniunea domeniilor de autorizare, o reîncercare, refuz, reîncercări limitate și RFC 9207 `iss`. |
| „contextul de trasare W3C traversează saltul MCP” | Același ID de trasare, ID-uri de segment noi, păstrate `tracestate`, iar datele sensibile din baggage sunt eliminate. |
| „un răspuns pierdut este reîncercat fără un al doilea efect secundar” | Un ID de solicitare nou, cu aceeași cheie de operație, efectuează o singură rezervare. |

Lecția [Verificați comportamentul](../../README.md#verify-the-behavior) asociază
fiecare nume de test cu criteriul său.

## Fișiere

| Fișier | Conținut |
| --- | --- |
| `src/gateway.ts` | Gateway-ul de politici, `startStack()`, și defectul de răspuns pierdut. |
| `src/mcpParams.ts` | `x-mcp-header` scanarea, `Mcp-Param-*` codificarea și validarea antetului/și a corpului. |
| `src/server.ts` | `McpServer` cu `get_forecast` și `book_slot`, cel idempotent `BookingStore`, și `ProviderStub`. |
| `src/client.ts` | `HostClient`: reflectarea antetelor, autorizarea suplimentară limitată, contextul de trasare și reîncercările sigure. |
| `src/tokens.ts` | Emitentul de laborator: tokenuri HS256, ierarhia domeniilor de autorizare, consimțământ și schimb de coduri cu `iss`. |
| `src/tracing.ts` | W3C `traceparent` analizarea, filtrarea baggage și un jurnal de segmente în memorie. |
| `test/gateway.test.ts` | 27 `node:test` testele rulează prin `tsx`. |

## Diferențe față de fixture-ul Python

- TypeScript SDK 2.4.0 înregistrează un avertisment pentru o `x-mcp-header`
  adnotare nevalidă și totuși înregistrează instrumentul. Python generează `InvalidSignature`.
  Prin urmare, `src/mcpParams.ts` scanează singur adnotările, iar gateway-ul folosește această
  scanare.
- SDK-ul păstrează intern verificările antetelor de rutare, așadar `src/gateway.ts` verifică
  `Mcp-Method`, `Mcp-Name`și versiunea protocolului în sine.
- Doar testele Python acoperă verificarea `resources/read` URI, `Origin`
  și respingerea cererilor GET, precum și demonstrația rezervării duble cu o cheie nouă. Gateway-ul
  TypeScript respinge și `Origin` antetele și cererile non-POST, dar
  niciun test TypeScript nu verifică aceste căi.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->