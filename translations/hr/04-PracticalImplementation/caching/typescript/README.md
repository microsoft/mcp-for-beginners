# Predmemoriranje kataloga u TypeScriptu

> Ova je lekcija namijenjena specifikaciji [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ova inačica [lekcije o predmemoriranju](../README.md) poslužuje isti katalog pomoću
TypeScript SDK-a. Testovi broje zahtjeve koji stignu do poslužitelja u svakom
scenariju iz
[tablice broja dohvaćanja](../README.md#count-the-requests-that-reach-the-server),
stoga najprije dovršite lekciju za Python.

## Preduvjeti i postavljanje

Koristite Node.js 26.14.0. U ovom direktoriju:

```powershell
npm ci
npm run build
```

Modularni paketi client, server i core fiksirani su na 2.4.0, a Zod na
4.6.7, `@types/node` na 26.0.0, a TypeScript na 6.0.3.

Nadjačavanje `cross-spawn` fiksira uzvodno izdanje 7.1.1,
`f408280b07671b1c24d22c7282259016da80403a`, u skladu s konvencijom repozitorija
za zakrpanu ovisnost za pokretanje procesa u sustavu Windows. npm provjerava
integritet arhive iz lockfilea; zaobilaženje TLS-a nije potrebno.

## Pokrenite

```powershell
npm run client
```

Klijent pokreće poslužitelj preko stdio sučelja i ispisuje što je svako čitanje vratilo.
Kao i u lekciji za Python, ponovljeni broj odgovora znači da je klijent poslužio
to čitanje iz predmemorije:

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

Stvarni je izlaz raspoređen u više uvučenih redaka. Svako čitanje izvješća zahtijeva dva
zahtjeva: jedan `input_required` krug, a zatim ponovni pokušaj koji sadrži odgovor.
Ni jedan nije predmemoriran, pa se brojevi preskaču.

`npm start` poslužuje isti katalog preko stdio sučelja za bilo koji MCP klijent.

## Upoznajte datoteke

| Datoteka | Namjena |
| --- | --- |
| [src/catalog.ts](../../../../../04-PracticalImplementation/caching/typescript/src/catalog.ts) | Poslužitelj kataloga, `RequestLog` za svaki zahtjev koji do njega stigne i krajnja točka Streamable HTTP unutar procesa iza testnih nositeljskih tokena. |
| [src/cache-client.ts](../../../../../04-PracticalImplementation/caching/typescript/src/cache-client.ts) | `cachePartition()` za kontekst autorizacije, `createCatalogClient()`, i `readWithInput()` za MRTR krugove. |
| [src/client.ts](../../../../../04-PracticalImplementation/caching/typescript/src/client.ts) i [src/server.ts](../../../../../04-PracticalImplementation/caching/typescript/src/server.ts) | Gornja demonstracija preko stdio sučelja. |
| [test/cache.test.ts](../../../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) | Jedan test za svaki scenarij broja dohvaćanja. |

Poslužitelj koristi niskorazinski `Server` jer katalog sam upravlja svojim
stranicama. Postavlja napomenu za popis za cijeli poslužitelj pomoću `cacheHints` i vraća
`ttlMs` i `cacheScope` pri svakom čitanju, kao poslužitelj za Python.

`createCatalogClient()` fiksira `2026-07-28`, prosljeđuje `cachePartition` i neobavezni zajednički
predmemoriju `responseCacheStore`, a automatsko ispunjavanje MRTR-a isključuje.
Sljedeći odjeljak objašnjava zašto.

## Kako TypeScript klijent predmemorira

TypeScript klijent prema zadanim postavkama predmemorira podatke, uz privatnu pohranu u memoriji za svakog
klijenta. Razlikuje se od klijenta za Python na načine koje testovi čine vidljivima:

| Ponašanje | Python `mcp` 2.3.0 | TypeScript klijent 2.4.0 |
| --- | --- | --- |
| Popis bez kursora | Predmemorira samo prvu stranicu. | Prolazi kroz sve stranice i predmemorira jedan objedinjeni rezultat pod napomenama prve stranice. Hladni popis ovdje šalje dva zahtjeva. |
| Popis s kursorom, uključujući `""` | Uvijek dolazi do poslužitelja. Pogreška `-32602` izbacuje prvu stranicu iz predmemorije. | Uvijek dolazi do poslužitelja. Pogreška `-32602` ne izbacuje ništa iz predmemorije, pa laboratorijska vježba prolazi `cacheMode: 'refresh'` za ponovni početak. |
| Privatna particija | `CacheConfig(partition=...)` | Opcija `cachePartition` opcija. |
| Sat | `CacheConfig(clock=...)` | `Date.now`, očitava se pri stvaranju klijenta. Testovi simuliraju `Date` prvo. |
| Promjena popisa ili ažuriranje resursa na `subscriptions/listen` toku | SDK automatski izbacuje unos iz predmemorije. | SDK automatski izbacuje unos iz predmemorije. |
| Rezultat dohvaćen putem `input_required`, ili ponovnog pokušaja s unaprijed zadanim odgovorom | Nikad se ne predmemorira. | `readResource()` predmemorira konačni rezultat automatski ispunjene razmjene, indeksiran samo prema URI-ju, i poslužuje taj unos pri kasnijem ponovnom pokušaju s unaprijed zadanim odgovorom. |

Specifikacija navodi da rezultati iz ponovnog pokušaja koji sadrži `inputResponses` ili
`requestState` **NE SMIJU** biti predmemorirani. Također navodi da klijenti **NE SMIJU** poslužiti
predmemorirani odgovor za zahtjev čija se metoda ili parametri razlikuju od
zahtjeva koji ga je proizveo. Posljednji redak krši oba pravila. Test s canaryjem
`canary: SDK 2.4.0 readResource() caches a result reached through
input_required` to dokazuje: unaprijed zadani `json` ponovni pokušaj dobiva predmemorirano `csv` izvješće.

Stoga laboratorijski klijent postavlja `inputRequired: { autoFulfill: false }`. Zatim
`readResource()` odbacuje rezultat `input_required` s
`UNSUPPORTED_RESULT_TYPE`, a `readWithInput()` provodi svaki krug putem
`client.request()`, koji nikad ne čita ni zapisuje predmemoriju odgovora. Ako
canary počne padati nakon nadogradnje SDK-a, provjerite bilješke uz izdanje prije nego što
uklonite ovu zaštitu.

Specifikacija opisuje svaku stranicu kao odgovor koji se može zasebno predmemorirati.
Objedinjeni rezultat odabir je dizajna SDK-a; ovdje ostaje siguran jer
poslužitelj primjenjuje jednu `cacheScope` na svaku stranicu, kako specifikacija
zahtijeva.

## Provjera

```powershell
npm test
```

Očekujte `pass 8` i `fail 0`. Testovi pokreću poslužitelj unutar procesa putem
Streamable HTTP-a s prilagođenim `fetch`, pa ništa ne osluškuje na priključku. Ti
testni tokeni `Bearer local-alice` i `Bearer local-bob` služe kao zamjena za
provjerene vjerodajnice; nisu stvarna autentifikacija.

Za provjeru vježbe postavite da `cachePartition()` vraća konstantnu vrijednost i ponovno pokrenite
testove. Test zamjene pozivatelja pada jer Bobu se poslužuje Alicein
predmemorirani profil:

```text
+ 'Profile for alice (response 1)'
- 'Profile for bob (response 2)'
```

Vratite hash prije nego što nastavite.

## Podrijetlo izvora

- `@modelcontextprotocol/client@2.4.0`: `Client.listResources()`,
  `Client._readResource()`, `Client._onnotification()` i
  `ClientResponseCache` u objavljenom `dist` paketu.
- `@modelcontextprotocol/server@2.4.0`: `Server`, `createMcpHandler()`,
  `inputRequired()`, `inputResponse()` i `acceptedContent()`.
- [Specifikacija predmemoriranja](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
  i [specifikacija paginacije](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/pagination).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->