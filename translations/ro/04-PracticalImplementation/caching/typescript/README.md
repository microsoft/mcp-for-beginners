# Stocați în cache un catalog în TypeScript

> Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Această versiune a [lecției despre stocarea în cache](../README.md) servește același catalog cu
SDK-ul TypeScript. Testele sale numără solicitările care ajung la server în fiecare
scenariu din
[tabelul numărului de solicitări](../README.md#count-the-requests-that-reach-the-server),
așadar parcurgeți mai întâi lecția Python.

## Cerințe preliminare și configurare

Folosiți Node.js 26.14.0. În acest director:

```powershell
npm ci
npm run build
```

Pachetele modulare client, server și core sunt fixate la versiunea 2.4.0, iar Zod la
4.6.7, `@types/node` 26.0.0 și TypeScript la 6.0.3.

Suprascrierea `cross-spawn` fixează commitul versiunii 7.1.1 din amonte
`f408280b07671b1c24d22c7282259016da80403a`, urmând convenția depozitului
pentru dependența de pornire a proceselor Windows corectată. npm verifică integritatea arhivei din fișierul lock; nu este necesară ocolirea TLS.
Nu este necesară ocolirea TLS.

## Rulați

```powershell
npm run client
```

Clientul pornește serverul prin stdio și afișează ce a returnat fiecare citire.
Ca în lecția Python, un număr de răspuns repetat înseamnă că clientul a servit
acea citire din cache:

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

Ieșirea reală este împărțită pe mai multe rânduri indentate. Fiecare citire a raportului necesită două
solicitări: o `input_required` rundă, apoi o reîncercare care poartă răspunsul.
Niciuna nu este stocată în cache, așa că numerele sar.

`npm start` servește același catalog prin stdio pentru orice client MCP.

## Înțelegerea fișierelor

| Fișier | Ce face |
| --- | --- |
| [src/catalog.ts](../../../../../04-PracticalImplementation/caching/typescript/src/catalog.ts) | Serverul catalogului, un `RequestLog` pentru fiecare solicitare care ajunge la acesta și un punct final Streamable HTTP în același proces, protejat cu tokenuri bearer de test. |
| [src/cache-client.ts](../../../../../04-PracticalImplementation/caching/typescript/src/cache-client.ts) | `cachePartition()` pentru un context de autorizare, `createCatalogClient()`și `readWithInput()` pentru rundele MRTR. |
| [src/client.ts](../../../../../04-PracticalImplementation/caching/typescript/src/client.ts) și [src/server.ts](../../../../../04-PracticalImplementation/caching/typescript/src/server.ts) | Demonstrația stdio de mai sus. |
| [test/cache.test.ts](../../../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) | Un test pentru fiecare scenariu din tabelul numărului de solicitări. |

Serverul folosește API-ul de nivel inferior `Server` deoarece catalogul își controlează propriile
pagini. Setează sugestia de listare la nivelul întregului server folosind `cacheHints` și returnează
`ttlMs` și `cacheScope` la fiecare citire, ca serverul Python.

`createCatalogClient()` fixează `2026-07-28`, transmite `cachePartition` și un
opțional partajat `responseCacheStore`, și dezactivează completarea automată MRTR.
Următoarea secțiune explică de ce.

## Cum face cache clientul TypeScript

Clientul TypeScript folosește cache-ul în mod implicit, cu un spațiu de stocare privat în memorie pentru fiecare
client. Diferă de clientul Python în moduri pe care testele le scot la iveală:

| Comportament | Python `mcp` 2.3.0 | Client TypeScript 2.4.0 |
| --- | --- | --- |
| Listare fără cursor | Stochează în cache doar prima pagină. | Parcurge toate paginile și stochează în cache un agregat sub sugestiile primei pagini. O listare fără cache trimite aici două solicitări. |
| Listare cu cursor, inclusiv `""` | Ajunge întotdeauna la server. O eroare de `-32602` elimină din cache prima pagină stocată. | Ajunge întotdeauna la server. O eroare de `-32602` nu elimină nimic din cache, așa că laboratorul transmite `cacheMode: 'refresh'` pentru a o lua de la capăt. |
| Partiție privată | `CacheConfig(partition=...)` | Opțiunea `cachePartition` . |
| Ceas | `CacheConfig(clock=...)` | `Date.now`, citit la crearea clientului. Testele simulează `Date` mai întâi. |
| Modificarea listei sau actualizarea unei resurse pe un `subscriptions/listen` flux | SDK-ul elimină automat intrarea din cache. | SDK-ul elimină automat intrarea din cache. |
| Un rezultat obținut prin `input_required`, sau o reîncercare cu seed | Nu este stocat niciodată în cache. | `readResource()` stochează în cache rezultatul final al unui schimb completat automat, indexat doar după URI, și îl servește la o reîncercare ulterioară cu seed. |

Specificația spune că rezultatele unei reîncercări care poartă `inputResponses` sau
`requestState` **NU TREBUIE SĂ** fie stocate în cache. De asemenea, specificația spune că clienții **NU TREBUIE SĂ** servească
un răspuns din cache pentru o solicitare a cărei metodă sau ai cărei parametri diferă de cei ai
solicitării care l-a produs. Ultimul rând încalcă ambele reguli. Testul canar
`canary: SDK 2.4.0 readResource() caches a result reached through
input_required` dovedește acest lucru: o `json` reîncercare primește din cache `csv` raportul.

Așadar, clientul laboratorului setează `inputRequired: { autoFulfill: false }`. Apoi
`readResource()` respinge un `input_required` rezultat cu
`UNSUPPORTED_RESULT_TYPE`, și `readWithInput()` direcționează fiecare rundă prin
`client.request()`, care nu citește și nu scrie niciodată în cache-ul de răspunsuri. Dacă
testul canar începe să eșueze după o actualizare a SDK-ului, consultați notele versiunii înainte de
a elimina această protecție.

Specificația descrie fiecare pagină ca pe un răspuns care poate fi stocat independent în cache.
Agregatul este o alegere de proiectare a SDK-ului; aici rămâne sigur deoarece
serverul aplică un singur `cacheScope` tuturor paginilor, așa cum cere
specificația.

## Verificare

```powershell
npm test
```

Așteptați-vă la `pass 8` și `fail 0`. Testele rulează serverul în același proces prin
Streamable HTTP cu un `fetch`personalizat, astfel încât nimic nu ascultă pe un port. Cele
tokenuri de test `Bearer local-alice` și `Bearer local-bob` țin locul unor
acreditări validate; nu reprezintă autentificare reală.

Ca exercițiu de verificare, faceți ca `cachePartition()` să returneze o constantă și rulați din nou
testele. Testul de schimbare a apelantului eșuează deoarece Bob primește profilul din cache al lui Alice:
profilul din cache:

```text
+ 'Profile for alice (response 1)'
- 'Profile for bob (response 2)'
```

Restabiliți hash-ul înainte de a continua.

## Proveniența sursei

- `@modelcontextprotocol/client@2.4.0`: `Client.listResources()`,
  `Client._readResource()`, `Client._onnotification()` și
  `ClientResponseCache` din pachetul publicat `dist` .
- `@modelcontextprotocol/server@2.4.0`: `Server`, `createMcpHandler()`,
  `inputRequired()`, `inputResponse()` și `acceptedContent()`.
- [Specificația privind stocarea în cache](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
  și [specificația privind paginarea](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/pagination).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->