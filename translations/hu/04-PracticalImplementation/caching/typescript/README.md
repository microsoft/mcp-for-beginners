# Katalógus gyorsítótárazása TypeScriptben

> Ez a lecke a [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

A [gyorsítótárazási lecke](../README.md) ezen változata ugyanazt a katalógust szolgálja ki a
TypeScript SDK-val. A tesztek megszámolják az egyes forgatókönyvekben a szerverhez eljutó kéréseket a
forgatókönyvekben, a
[kérésdarabszám-táblázat](../README.md#count-the-requests-that-reach-the-server),
ezért előbb végezd el a Python-leckét.

## Előfeltételek és beállítás

Használj Node.js 26.14.0-t. Ebben a könyvtárban:

```powershell
npm ci
npm run build
```

A moduláris kliens-, szerver- és core-csomagok verziója 2.4.0-ra van rögzítve, a Zodé pedig
4.6.7, `@types/node` 26.0.0-ra, a TypeScripté pedig 6.0.3-ra.

Az `cross-spawn` override az upstream 7.1.1-es kiadási commitjára rögzíti a verziót
`f408280b07671b1c24d22c7282259016da80403a`, a tároló konvencióját követve
a javított Windows-folyamatindítási függőséghez. Az npm ellenőrzi az archívum integritását a lockfile alapján; nincs szükség TLS-megkerülésre.
a lockfile archívumának integritását; nincs szükség TLS-megkerülésre.

## Futtasd a

```powershell
npm run client
```

A kliens stdio-n keresztül indítja el a szervert, és kiírja, hogy az egyes olvasások mit adtak vissza.
A Python-leckéhez hasonlóan, ha egy válasz sorszáma ismétlődik, akkor a kliens a
gyorsítótárából szolgálta ki az olvasást:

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

A tényleges kimenet több sorba van behúzva. Minden jelentésolvasás két
kérést igényel: egy `input_required` kört, majd egy, a választ tartalmazó újrapróbálkozást.
Egyik sincs gyorsítótárazva, ezért ugranak a sorszámok.

`npm start` ugyanazt a katalógust szolgálja ki stdio-n keresztül bármely MCP-kliens számára.

## A fájlok áttekintése

| Fájl | Mire való |
| --- | --- |
| [src/catalog.ts](../../../../../04-PracticalImplementation/caching/typescript/src/catalog.ts) | A katalógusszerver, egy `RequestLog` napló minden, hozzá eljutó kérésről, valamint egy folyamaton belüli Streamable HTTP-végpont fixture bearer tokenek mögött. |
| [src/cache-client.ts](../../../../../04-PracticalImplementation/caching/typescript/src/cache-client.ts) | `cachePartition()` egy engedélyezési kontextushoz, `createCatalogClient()`, valamint `readWithInput()` az MRTR-körökhöz. |
| [src/client.ts](../../../../../04-PracticalImplementation/caching/typescript/src/client.ts) és [src/server.ts](../../../../../04-PracticalImplementation/caching/typescript/src/server.ts) | A fenti stdio-bemutató. |
| [test/cache.test.ts](../../../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) | Egy teszt minden lekérési darabszámra vonatkozó forgatókönyvhöz. |

A szerver az alacsony szintű `Server` megoldást használja, mert a katalógus maga kezeli az
oldalakat. A listázási tippet szerver szinten állítja be a `cacheHints` segítségével, és minden olvasáskor visszaadja a
`ttlMs` és a `cacheScope` értéket, akárcsak a Python-szerver.

`createCatalogClient()` rögzíti a `2026-07-28`értékét, átad egy `cachePartition` értéket, valamint egy
opcionális megosztott `responseCacheStore`értéket, és kikapcsolja az MRTR automatikus teljesítését.
A következő szakasz elmagyarázza, miért.

## A TypeScript-kliens gyorsítótárazása

A TypeScript-kliens alapértelmezés szerint gyorsítótáraz, minden
klienshez külön, privát memóriabeli tárolóval. A Python-klienshez képest vannak eltérései, amelyeket a tesztek is láthatóvá tesznek:

| Viselkedés | Python `mcp` 2.3.0 | TypeScript-kliens 2.4.0 |
| --- | --- | --- |
| Kurzor nélküli lista | Csak az első oldalt gyorsítótárazza. | Végigjárja az összes oldalt, és az első oldal tippjei alapján egyetlen összesített értéket gyorsítótáraz. Itt a gyorsítótár hideg állapotából indított listázás két kérést küld. |
| Kurzorral rendelkező lista, beleértve a `""` | Mindig eléri a szervert. Egy `-32602` hiba érvényteleníti a gyorsítótárazott első oldalt. | Mindig eléri a szervert. Egy `-32602` hiba nem érvénytelenít semmit, ezért a labor úgy van beállítva, hogy `cacheMode: 'refresh'` elölről induljon. |
| Privát partició | `CacheConfig(partition=...)` | A `cachePartition` beállítás. |
| Óra | `CacheConfig(clock=...)` | `Date.now`, a kliens létrehozásakor olvassa be. A tesztek a `Date` értékét először szimulálják. |
| Lista módosítása vagy erőforrás-frissítés egy `subscriptions/listen` folyamon | Az SDK automatikusan érvényteleníti a bejegyzést. | Az SDK automatikusan érvényteleníti a bejegyzést. |
| A következőn keresztül elért eredmény `input_required`, vagy egy előre feltöltött újrapróbálkozás | Soha nincs gyorsítótárazva. | `readResource()` gyorsítótárazza az automatikusan teljesített váltás végső eredményét, kizárólag az URI alapján, és ezt a bejegyzést szolgálja ki egy későbbi, előre feltöltött újrapróbálkozáskor. |

A specifikáció szerint az olyan újrapróbálkozás eredménye, amely választ tartalmaz `inputResponses` vagy
`requestState` **NEM SZABAD** gyorsítótárazni. Azt is kimondja, hogy a klienseknek **NEM SZABAD** kiszolgálniuk
gyorsítótárazott választ olyan kérésre, amelynek metódusa vagy paraméterei eltérnek attól a
kéréstől, amely az eredményt létrehozta. Az utolsó sor mindkét szabályt megszegi. A canary teszt
`canary: SDK 2.4.0 readResource() caches a result reached through
input_required` bizonyítja ezt: az előre feltöltött `json` újrapróbálkozás a gyorsítótárazott `csv` jelentést kapja.

Ezért a labor kliensében a `inputRequired: { autoFulfill: false }`beállítása történik. Ezután a
`readResource()` elutasítja a `input_required` eredményt, ha az tartalmazza a
`UNSUPPORTED_RESULT_TYPE`értéket, és `readWithInput()` minden kört a
`client.request()`segítségével hajt végre, amely soha nem olvassa és nem írja a válaszgyorsítótárat. Ha egy SDK-frissítés után a
canary teszt hibázni kezd, nézd meg a kiadási megjegyzéseket, mielőtt
eltávolítod ezt a védelmet.

A specifikáció az egyes oldalakat önállóan gyorsítótárazható válaszként írja le.
Az összesített válasz az SDK tervezési döntése; itt azért marad biztonságos, mert a
szerver ugyanazt a `cacheScope` beállítást alkalmazza minden oldalra, ahogy azt a specifikáció
előírja.

## Ellenőrzés

```powershell
npm test
```

Azt várd, hogy `pass 8` és `fail 0`. A tesztek folyamaton belül,
Streamable HTTP-n keresztül, egyéni `fetch`beállítással futtatják a szervert, így semmi sem figyel egy porton. A
teszt tokenek `Bearer local-alice` és a `Bearer local-bob` érvényesített hitelesítő adatokat helyettesítik; nem valódi hitelesítési adatok.
érvényesített hitelesítő adatok; ezek nem valódi hitelesítési adatok.

Gyakorlásként állítsd be, hogy a `cachePartition()` mindig ugyanazt adja vissza, majd futtasd újra a
teszteket. A hívóváltási teszt elbukik, mert Bob Alice gyorsítótárazott profilját kapja meg:
gyorsítótárazott profilját kapja meg:

```text
+ 'Profile for alice (response 1)'
- 'Profile for bob (response 2)'
```

Állítsd vissza a hash-t, mielőtt folytatod.

## Forrás eredete

- `@modelcontextprotocol/client@2.4.0`: `Client.listResources()`,
  `Client._readResource()`, `Client._onnotification()` és a
  `ClientResponseCache` a közzétett `dist` csomagban.
- `@modelcontextprotocol/server@2.4.0`: `Server`, `createMcpHandler()`,
  `inputRequired()`, `inputResponse()` és a `acceptedContent()`.
- [Gyorsítótárazási specifikáció](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
  és a [lapozási specifikáció](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/pagination).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->