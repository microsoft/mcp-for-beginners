# Memorarea în cache a unui catalog în TypeScript

> Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Această versiune a [lecției despre memorarea în cache](../README.md) oferă același catalog folosind
SDK-ul TypeScript. Testele numără solicitările care ajung la server în fiecare
scenariu din
[tabelul cu numărul de solicitări](../README.md#count-the-requests-that-reach-the-server),
așadar, parcurge mai întâi lecția Python.

## Cerințe preliminare și configurare

Folosește Node.js 26.14.0. În acest director:

```powershell
npm ci
npm run build
```

Pachetele modulare pentru client, server și componentele de bază sunt fixate la 2.4.0, iar Zod la
4.6.7, `@types/node` la 26.0.0 și TypeScript la 6.0.3.

Suprascrierea `cross-spawn` fixează versiunea la commitul de lansare 7.1.1 din upstream
`f408280b07671b1c24d22c7282259016da80403a`, conform convenției depozitului
pentru dependența modificată care lansează procese în Windows. npm verifică
integritatea arhivei din lockfile; nu este nevoie să dezactivezi verificarea TLS.

## Rulează

```powershell
npm run client
```

Clientul pornește serverul prin stdio și afișează ce a returnat fiecare citire.
La fel ca în lecția Python, repetarea unui număr de răspuns înseamnă că clientul a furnizat citirea respectivă
din memoria cache:

```json
{
  "protocol_version": "2026-07-28",
  "catalog": { "ttl_ms": 60000, "cache_scope": "public", "resources": 6 },
  "item_reads": ["Item 001 (response 1)", "Item 001 (response 1)"],
  "live_reads": ["Live status (response 2)", "Live status (response 3)"],
  "profile_reads": [
    "Profile for the signed-in user (response 4)",
    "Profile for the signed-in user (response 4)",
    "Profile for the signed-in user (response 5)",
    "Profile for the signed-in user (response 5)"
  ],
  "report_reads": [
    "Report for the signed-in user as csv (response 7)",
    "Report for the signed-in user as json (response 9)"
  ]
}
```

Ieșirea reală este afișată pe mai multe rânduri indentate. Fiecare citire a raportului necesită două
solicitări: o `input_required` rundă, apoi o reîncercare care conține răspunsul.
Niciuna nu este memorată în cache, așa că numerele sar peste valori.

`npm start` oferă același catalog prin stdio pentru orice client MCP.

## Înțelegerea fișierelor

| Fișier | Rol |
| --- | --- |
| [src/catalog.ts](../../../../../04-PracticalImplementation/caching/typescript/src/catalog.ts) | Serverul catalogului, un `RequestLog` al fiecărei solicitări care ajunge la el și un endpoint Streamable HTTP în proces, în spatele unor tokenuri bearer pentru fixture-uri. |
| [src/cache-client.ts](../../../../../04-PracticalImplementation/caching/typescript/src/cache-client.ts) | `cachePartition()` pentru un context de autorizare, `createCatalogClient()`, și `readWithInput()` pentru rundele MRTR. |
| [src/client.ts](../../../../../04-PracticalImplementation/caching/typescript/src/client.ts) și [src/server.ts](../../../../../04-PracticalImplementation/caching/typescript/src/server.ts) | Demonstrația stdio de mai sus. |
| [test/cache.test.ts](../../../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) | Câte un test pentru fiecare scenariu privind numărul de solicitări. |

Serverul folosește API-ul de nivel inferior `Server` deoarece catalogul își controlează singur
paginile. Setează indiciul pentru listare la nivelul întregului server cu `cacheHints` și returnează
`ttlMs` și `cacheScope` la fiecare citire, ca serverul Python.

`createCatalogClient()` fixează `2026-07-28`, transmite `cachePartition` și un
opțional partajat `responseCacheStore`, și dezactivează onorarea automată MRTR.
Secțiunea următoare explică de ce.

## Cum memorează în cache clientul TypeScript

Clientul TypeScript memorează în cache în mod implicit, folosind un depozit privat în memorie pentru fiecare
client. Diferă de clientul Python în moduri pe care testele le fac vizibile:

| Comportament | Python `mcp` 2.3.0 | Client TypeScript 2.4.0 |
| --- | --- | --- |
| Listare fără cursor | Memorează în cache doar prima pagină. | Parcurge toate paginile și memorează în cache un singur agregat, asociat indiciilor primei pagini. O listare fără date în cache trimite aici două solicitări. |
| Listare cu cursor, inclusiv `""` | Ajunge întotdeauna la server. O eroare de `-32602` elimină din cache prima pagină memorată. | Ajunge întotdeauna la server. O eroare de `-32602` nu elimină nimic din cache, așa că laboratorul trece `cacheMode: 'refresh'` pentru a o lua de la capăt. |
| Partiție privată | `CacheConfig(partition=...)` | Opțiunea `cachePartition` . |
| Ceas | `CacheConfig(clock=...)` | `Date.now`, citit la crearea clientului. Testele simulează `Date` mai întâi. |
| Modificarea listei sau actualizarea unei resurse printr-un `subscriptions/listen` flux | SDK-ul elimină automat intrarea din cache. | SDK-ul elimină automat intrarea din cache. |
| Un rezultat obținut prin `input_required`, sau printr-o reîncercare inițializată | Nu este niciodată memorat în cache. | `readResource()` memorează în cache rezultatul final al unui schimb onorat automat, folosind doar URI-ul drept cheie, și furnizează acea intrare unei reîncercări inițializate ulterioare. |

Specificația spune că rezultatele unei reîncercări care conține `inputResponses` sau
`requestState` **NU TREBUIE SĂ** fie memorate în cache. Mai spune că clienții **NU TREBUIE SĂ** furnizeze
un răspuns din cache pentru o solicitare a cărei metodă sau ai cărei parametri diferă de cei ai
solicitării care l-a produs. Ultimul rând încalcă ambele reguli. Testul canar
`canary: SDK 2.4.0 readResource() caches a result reached through
input_required` demonstrează acest lucru: o reîncercare inițializată `json` primește din cache raportul `csv` .

Prin urmare, clientul laboratorului setează `inputRequired: { autoFulfill: false }`. Apoi
`readResource()` respinge un rezultat `input_required` cu
`UNSUPPORTED_RESULT_TYPE`, iar `readWithInput()` gestionează fiecare rundă prin
`client.request()`, care nu citește și nu scrie niciodată în memoria cache a răspunsurilor. Dacă
testul canar începe să eșueze după o actualizare a SDK-ului, consultă notele de lansare înainte să
elimini această protecție.

Specificația descrie fiecare pagină ca pe un răspuns care poate fi memorat independent în cache.
Agregatul este o alegere de proiectare a SDK-ului; aici rămâne sigur deoarece
serverul aplică un singur `cacheScope` tuturor paginilor, așa cum cere
specificația.

## Verificare

```powershell
npm test
```

Așteaptă-te la `pass 8` și la `fail 0`. Testele rulează serverul în proces, prin
Streamable HTTP, cu un `fetch`, astfel că nimic nu ascultă pe un port. Tokenurile
pentru fixture-uri `Bearer local-alice` și `Bearer local-bob` înlocuiesc
acreditările validate; nu sunt autentificări reale.

Ca exercițiu de verificare, fă ca `cachePartition()` să returneze o valoare constantă și rulează din nou
testele. Testul de comutare a apelantului eșuează deoarece lui Bob i se furnizează profilul lui Alice din cache:
Restaurează hash-ul înainte de a continua.

```text
+ 'Profile for alice (response 1)'
- 'Profile for bob (response 2)'
```

Restaurează hash-ul înainte de a continua.

## Proveniența sursei

- `@modelcontextprotocol/client@2.4.0`: `Client.listResources()`,
  `Client._readResource()`, `Client._onnotification()` și
  `ClientResponseCache` în pachetul publicat `dist` .
- `@modelcontextprotocol/server@2.4.0`: `Server`, `createMcpHandler()`,
  `inputRequired()`, `inputResponse()` și `acceptedContent()`.
- [Specificația privind memorarea în cache](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
  și [specificația privind paginarea](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/pagination).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->