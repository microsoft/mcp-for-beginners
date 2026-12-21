# Ukladanie katalógu do cache v TypeScripte

> Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Tento port [lekcie o ukladaní do cache](../README.md) poskytuje ten istý katalóg pomocou
TypeScript SDK. Jeho testy počítajú požiadavky, ktoré v každom
scenári z
[tabuľky počtu načítaní](../README.md#count-the-requests-that-reach-the-server),
dosiahnu server, takže najprv dokončite lekciu v Pythone.

## Predpoklady a nastavenie

Použite Node.js 26.14.0. V tomto adresári:

```powershell
npm ci
npm run build
```

Modulárne balíky client, server a core sú pripnuté na verziu 2.4.0 a Zod na verziu
4.6.7, `@types/node` 26.0.0 a TypeScript na verziu 6.0.3.

Závislosť `cross-spawn` pripína na upstream commit vydania 7.1.1
`f408280b07671b1c24d22c7282259016da80403a`, podľa konvencie repozitára
pre opravenú závislosť na spúšťanie procesov vo Windows. npm overuje integritu archívu v súbore lockfile; obchádzanie TLS nie je potrebné.
Súbor lockfile; obchádzanie TLS nie je potrebné.

## Spustite

```powershell
npm run client
```

Klient spustí server cez stdio a vypíše, čo vrátilo každé čítanie.
Rovnako ako v lekcii v Pythone, opakované číslo odpovede znamená, že klient obslúžil
dané čítanie zo svojej cache:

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

Skutočný výstup je odsadený na viacerých riadkoch. Každé načítanie reportu vyžaduje dve
kolo a potom opakovanie, ktoré obsahuje odpoveď. `input_required` ani jedno sa neukladá do cache, takže čísla preskakujú.
Ani jedno sa neukladá do cache, takže čísla preskakujú.

`npm start` poskytuje ten istý katalóg cez stdio pre ľubovoľného klienta MCP.

## Oboznámte sa so súbormi

| Súbor | Čo robí |
| --- | --- |
| [src/catalog.ts](../../../../../04-PracticalImplementation/caching/typescript/src/catalog.ts) | Server katalógu, ktorý zaznamenáva `RequestLog` každú požiadavku, ktorá sa k nemu dostane, a koncový bod Streamable HTTP v tom istom procese za testovacími bearer tokenmi. |
| [src/cache-client.ts](../../../../../04-PracticalImplementation/caching/typescript/src/cache-client.ts) | `cachePartition()` pre kontext autorizácie, `createCatalogClient()`a `readWithInput()` pre kolá MRTR. |
| [src/client.ts](../../../../../04-PracticalImplementation/caching/typescript/src/client.ts) a [src/server.ts](../../../../../04-PracticalImplementation/caching/typescript/src/server.ts) | Vyššie uvedená ukážka stdio. |
| [test/cache.test.ts](../../../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) | Jeden test pre každý scenár počtu načítaní. |

Server používa nízkoúrovňové `Server` pretože katalóg riadi svoje vlastné
stránky. Pomocou nastavuje nápovedu pre zoznam na úrovni celého servera `cacheHints` a pri každom čítaní vracia
`ttlMs` a `cacheScope` rovnako ako server v Pythone.

`createCatalogClient()` pripína `2026-07-28`, odovzdáva `cachePartition` a voliteľnú zdieľanú
cache `responseCacheStore`, a vypína automatické dopĺňanie MRTR.
Nasledujúca časť vysvetľuje prečo.

## Ako klient v TypeScripte ukladá do cache

Klient v TypeScripte predvolene používa cache s vlastným úložiskom v pamäti
pre každého klienta. Od klienta v Pythone sa líši spôsobmi, ktoré sú viditeľné v testoch:

| Správanie | Python `mcp` 2.3.0 | Klient TypeScript 2.4.0 |
| --- | --- | --- |
| Zoznam bez kurzora | Ukladá do cache iba prvú stránku. | Prejde všetky stránky a uloží do cache jeden súhrnný výsledok pod nápovedami prvej stránky. Načítanie zoznamu bez zahriatej cache odošle dve požiadavky. |
| Zoznam s kurzorom vrátane `""` | Vždy sa dostane na server. Chyba `-32602` odstráni prvú stránku z cache. | Vždy sa dostane na server. Chyba `-32602` nič z cache neodstráni, takže laboratórna úloha prejde `cacheMode: 'refresh'` a začne znova. |
| Súkromné oddelenie | `CacheConfig(partition=...)` | Možnosť `cachePartition` možnosť. |
| Hodiny | `CacheConfig(clock=...)` | `Date.now`, načítané pri vytváraní klienta. Testy simulujú `Date` ako prvé. |
| Zmena zoznamu alebo aktualizácia zdroja v `subscriptions/listen` prúde | SDK automaticky odstráni položku z cache. | SDK automaticky odstráni položku z cache. |
| Výsledok získaný cez `input_required`, prípadne opakovaný pokus so zadaným semenom | Sa nikdy neukladá do cache. | `readResource()` ukladá do cache konečný výsledok automaticky dokončenej výmeny, pričom kľúčom je iba URI, a túto položku poskytne pri neskoršom opakovanom pokuse so zadaným semenom. |

Špecifikácia uvádza, že výsledky z opakovaného pokusu, ktorý obsahuje `inputResponses` alebo
`requestState` **NESMÚ** ukladať do cache. Uvádza tiež, že klienti **NESMÚ** poskytovať
uloženú odpoveď na požiadavku, ktorej metóda alebo parametre sa líšia od
požiadavky, ktorá ju vytvorila. Posledný riadok porušuje obe pravidlá. Test canary
`canary: SDK 2.4.0 readResource() caches a result reached through
input_required` to dokazuje: opakovaný pokus so zadaným semenom `json` dostane uložený `csv` report.

Preto klient laboratórnej úlohy nastavuje `inputRequired: { autoFulfill: false }`. Potom
`readResource()` odmietne výsledok `input_required` s
`UNSUPPORTED_RESULT_TYPE`a `readWithInput()` vedie každé kolo cez
`client.request()`, ktorý nikdy nečíta ani nezapisuje do cache odpovedí. Ak test canary
začne po aktualizácii SDK zlyhávať, pred odstránením tejto poistky si
pozrite poznámky k vydaniu.

Špecifikácia opisuje každú stránku ako samostatnú odpoveď, ktorú možno uložiť do cache.
Súhrnný výsledok je návrhovou voľbou SDK; tu zostáva bezpečný, pretože
server používa jedno `cacheScope` pre každú stránku, ako to vyžaduje
špecifikácia.

## Overenie

```powershell
npm test
```

Očakávajte `pass 8` a `fail 0`. Testy spúšťajú server v tom istom procese cez
Streamable HTTP s vlastným `fetch`, takže na porte nič nenačúva. Testovacie
tokeny `Bearer local-alice` a `Bearer local-bob` zastupujú
overené prihlasovacie údaje; nejde o skutočné overovanie.

Ako praktické cvičenie nastavte `cachePartition()` na konštantnú hodnotu a znova spustite
testy. Test prepnutia volajúceho zlyhá, pretože Bobovi sa poskytne profil Alice uložený v cache:
testy. Test prepnutia volajúceho zlyhá, pretože Bobovi sa poskytne profil Alice uložený v cache:

```text
+ 'Profile for alice (response 1)'
- 'Profile for bob (response 2)'
```

Pred pokračovaním obnovte hash.

## Pôvod a licencia zdrojov

- `@modelcontextprotocol/client@2.4.0`: `Client.listResources()`,
  `Client._readResource()`, `Client._onnotification()` a
  `ClientResponseCache` v publikovanom `dist` balíku.
- `@modelcontextprotocol/server@2.4.0`: `Server`, `createMcpHandler()`,
  `inputRequired()`, `inputResponse()` a `acceptedContent()`.
- [Špecifikácia ukladania do cache](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
  a [špecifikácia stránkovania](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/pagination).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->