# Ukládání katalogu do mezipaměti v TypeScriptu

> Tato lekce cílí na [specifikaci MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Tento převod [lekce o ukládání do mezipaměti](../README.md) zpřístupňuje stejný katalog pomocí
SDK pro TypeScript. Jeho testy počítají požadavky, které dorazí na server v každém
scénáři z
[tabulky počtu požadavků na načtení](../README.md#count-the-requests-that-reach-the-server),
proto nejprve dokončete lekci pro Python.

## Předpoklady a nastavení

Použijte Node.js 26.14.0. V tomto adresáři:

```powershell
npm ci
npm run build
```

Modulární balíčky client, server a core jsou připnuté na verzi 2.4.0, Zod na verzi
4.6.7, `@types/node` 26.0.0 a TypeScript na verzi 6.0.3.

Přepsání `cross-spawn` připíná commit vydání upstreamu 7.1.1
`f408280b07671b1c24d22c7282259016da80403a`, v souladu s konvencí repozitáře
pro upravenou závislost spouštění procesů ve Windows. npm ověřuje integritu archivu v souboru
lockfile; obcházení TLS není potřeba.

## Spusťte

```powershell
npm run client
```

Klient spustí server přes stdio a vypíše, co vrátilo každé čtení.
Stejně jako v lekci pro Python znamená opakované číslo odpovědi, že klient obsloužil
čtení z mezipaměti:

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

Skutečný výstup je rozdělen do více odsazených řádků. Každé čtení reportu vyžaduje dva
požadavky: jedno `input_required` kolo a pak opakovaný pokus s přiloženou odpovědí.
Ani jeden se neukládá do mezipaměti, takže čísla přeskakují.

`npm start` zpřístupňuje stejný katalog přes stdio libovolnému klientovi MCP.

## Seznamte se se soubory

| Soubor | Co dělá |
| --- | --- |
| [src/catalog.ts](../../../../../04-PracticalImplementation/caching/typescript/src/catalog.ts) | Server katalogu, který zaznamenává `RequestLog` každý požadavek, který k němu dorazí, a koncový bod Streamable HTTP v rámci procesu chráněný testovacími bearer tokeny. |
| [src/cache-client.ts](../../../../../04-PracticalImplementation/caching/typescript/src/cache-client.ts) | `cachePartition()` pro kontext autorizace, `createCatalogClient()`, a `readWithInput()` pro kola MRTR. |
| [src/client.ts](../../../../../04-PracticalImplementation/caching/typescript/src/client.ts) a [src/server.ts](../../../../../04-PracticalImplementation/caching/typescript/src/server.ts) | Výše uvedená ukázka se stdio. |
| [test/cache.test.ts](../../../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) | Jeden test pro každý scénář počtu požadavků na načtení. |

Server používá nízkoúrovňové rozhraní `Server` protože katalog spravuje vlastní
stránky. Nápovědu pro seznam nastavuje pro celý server pomocí `cacheHints` a při každém čtení vrací
`ttlMs` a `cacheScope` jako server v Pythonu.

`createCatalogClient()` připíná verzi `2026-07-28`, předává `cachePartition` a volitelný
sdílený `responseCacheStore`, a vypíná automatické plnění MRTR.
V následující části je vysvětleno proč.

## Jak klient TypeScript ukládá data do mezipaměti

Klient TypeScript standardně ukládá data do mezipaměti a pro každého
klienta používá vlastní úložiště v paměti. Od klienta Pythonu se liší způsoby, které jsou patrné v testech:

| Chování | Python `mcp` 2.3.0 | Klient TypeScript 2.4.0 |
| --- | --- | --- |
| Výpis seznamu bez kurzoru | Ukládá do mezipaměti pouze první stránku. | Projde všechny stránky a uloží jejich souhrn pod nápovědu první stránky. První výpis seznamu odešle dva požadavky. |
| Výpis seznamu s kurzorem, včetně `""` | Vždy se dostane na server. Chyba `-32602` způsobí vyřazení první stránky z mezipaměti. | Vždy se dostane na server. Chyba `-32602` nic nevyřadí, takže laboratoř projde `cacheMode: 'refresh'` a začne znovu. |
| Soukromá partition | `CacheConfig(partition=...)` | Možnost `cachePartition` . |
| Hodiny | `CacheConfig(clock=...)` | `Date.now`, načtené při vytvoření klienta. Testy napodobují `Date` jako první. |
| Změna seznamu nebo aktualizace prostředku v `subscriptions/listen` proudu | SDK položku automaticky vyřadí z mezipaměti. | SDK položku automaticky vyřadí z mezipaměti. |
| Výsledek získaný prostřednictvím `input_required`nebo opakovaný pokus s předvyplněným výsledkem | se nikdy neukládá do mezipaměti. | `readResource()` ukládá konečný výsledek automaticky dokončené výměny do mezipaměti pouze pod identifikátorem URI a tuto položku vrátí při pozdějším opakovaném pokusu s předvyplněným výsledkem. |

Specifikace říká, že výsledky z opakovaného pokusu, který obsahuje `inputResponses` nebo
`requestState` **NESMĚJÍ** být uloženy do mezipaměti. Také uvádí, že klienti **NESMĚJÍ** poskytovat
odpověď z mezipaměti na požadavek, jehož metoda nebo parametry se liší od
požadavku, který ji vytvořil. Poslední řádek porušuje obě pravidla. Test canary
`canary: SDK 2.4.0 readResource() caches a result reached through
input_required` to dokazuje: předvyplněný `json` opakovaný pokus získá uložený `csv` report.

Klient laboratoře proto nastavuje `inputRequired: { autoFulfill: false }`. Poté
`readResource()` odmítá výsledek `input_required` s
`UNSUPPORTED_RESULT_TYPE`a `readWithInput()` provádí každé kolo přes
`client.request()`, které nikdy nečte ani nezapisuje do mezipaměti odpovědí. Pokud test
canary začne po aktualizaci SDK selhávat, než tuto ochranu odstraníte, zkontrolujte poznámky k vydání.
Tuto ochranu odstraňte až po kontrole poznámek k vydání.

Specifikace popisuje každou stránku jako odpověď, kterou lze ukládat do mezipaměti nezávisle.
Souhrn je návrhovou volbou SDK; zde zůstává bezpečný, protože
server na každou stránku použije jednu `cacheScope` podle požadavků
specifikace.

## Ověření

```powershell
npm test
```

Očekávejte `pass 8` a `fail 0`. Testy spouštějí server v procesu přes
Streamable HTTP s vlastním `fetch`, takže nic nenaslouchá na portu. Testovací
tokeny `Bearer local-alice` a `Bearer local-bob` slouží místo
ověřených přihlašovacích údajů; nejde o skutečné ověřování.

Pro kontrolu si nastavte, aby `cachePartition()` vracelo konstantní hodnotu, a znovu spusťte
testy. Test přepnutí volajícího selže, protože Bob dostane profil Alice z její
mezipaměti:

```text
+ 'Profile for alice (response 1)'
- 'Profile for bob (response 2)'
```

Než budete pokračovat, obnovte hash.

## Původ zdrojů

- `@modelcontextprotocol/client@2.4.0`: `Client.listResources()`,
  `Client._readResource()`, `Client._onnotification()` a
  `ClientResponseCache` v publikovaném `dist` balíčku.
- `@modelcontextprotocol/server@2.4.0`: `Server`, `createMcpHandler()`,
  `inputRequired()`, `inputResponse()` a `acceptedContent()`.
- [Specifikace ukládání do mezipaměti](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
  a [specifikace stránkování](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/pagination).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->