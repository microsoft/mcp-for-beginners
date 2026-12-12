# Ukladajte katalóg do vyrovnávacej pamäte v TypeScripte

> Táto lekcia je zameraná na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Tento port [lekcie o ukladaní do vyrovnávacej pamäte](../README.md) sprístupňuje rovnaký katalóg pomocou
TypeScript SDK. Jeho testy počítajú požiadavky, ktoré v jednotlivých scenároch dorazia na server
scenári z
[tabuľky počtu načítaní](../README.md#count-the-requests-that-reach-the-server),
preto najprv dokončite lekciu Pythonu.

## Predpoklady a nastavenie

Použite Node.js 26.14.0. V tomto adresári:

```powershell
npm ci
npm run build
```

Modulárne balíky client, server a core sú pripnuté na verziu 2.4.0, Zod na
4.6.7, `@types/node` verziu 26.0.0 a TypeScript na verziu 6.0.3.

Závislosť `cross-spawn` override pripína commit vydania upstreamu 7.1.1
`f408280b07671b1c24d22c7282259016da80403a`, podľa konvencie repozitára
pre opravenú závislosť na spúšťanie procesov v systéme Windows. npm overuje integritu archívu v
súbore zámku; obchádzanie TLS nie je potrebné.

## Spustite

```powershell
npm run client
```

Klient spustí server cez stdio a vypíše, čo vrátilo každé čítanie.
Rovnako ako v lekcii Pythonu, opakované číslo odpovede znamená, že klient obslúžil
dané čítanie z vyrovnávacej pamäte:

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

Skutočný výstup je rozložený na viac riadkov. Každé čítanie reportu vyžaduje dve
požiadavky: jedno `input_required` kolo a potom opakovanie, ktoré nesie odpoveď.
Ani jedno sa neukladá do vyrovnávacej pamäte, preto čísla preskakujú.

`npm start` sprístupňuje rovnaký katalóg cez stdio každému klientovi MCP.

## Prehľad súborov

| Súbor | Čo robí |
| --- | --- |
| [src/catalog.ts](../../../../../04-PracticalImplementation/caching/typescript/src/catalog.ts) | Katalógový server, počítadlo `RequestLog` každej požiadavky, ktorá k nemu dorazí, a endpoint Streamable HTTP bežiaci v tom istom procese, chránený testovacími bearer tokenmi. |
| [src/cache-client.ts](../../../../../04-PracticalImplementation/caching/typescript/src/cache-client.ts) | `cachePartition()` pre autorizačný kontext, `createCatalogClient()`, a `readWithInput()` pre kolá MRTR. |
| [src/client.ts](../../../../../04-PracticalImplementation/caching/typescript/src/client.ts) a [src/server.ts](../../../../../04-PracticalImplementation/caching/typescript/src/server.ts) | Vyššie uvedená ukážka stdio. |
| [test/cache.test.ts](../../../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) | Jeden test pre každý scenár počtu načítaní. |

Server používa nízkoúrovňové `Server` pretože katalóg sám riadi svoje
stránky. Nápovedu zoznamu nastavuje pre celý server pomocou `cacheHints` a vracia
`ttlMs` a `cacheScope` pri každom čítaní, rovnako ako server v Pythone.

`createCatalogClient()` pripína `2026-07-28`, odovzdáva `cachePartition` a
voliteľný zdieľaný `responseCacheStore`, a vypína automatické vybavovanie MRTR.
Nasledujúca časť vysvetľuje prečo.

## Ako klient TypeScript ukladá do vyrovnávacej pamäte

Klient TypeScript ukladá do vyrovnávacej pamäte predvolene a pre každého
klienta používa vlastné úložisko v pamäti. Od klienta Pythonu sa líši spôsobmi, ktoré testy odhaľujú:

| Správanie | Python `mcp` 2.3.0 | Klient TypeScript 2.4.0 |
| --- | --- | --- |
| Zoznam bez kurzora | Ukladá do vyrovnávacej pamäte iba prvú stranu. | Prejde všetky strany a uloží ich súhrn pod nápovedami prvej strany. Prvé načítanie zoznamu tu odošle dve požiadavky. |
| Zoznam s kurzorom vrátane `""` | Vždy sa dostane na server. Chyba `-32602` odstráni prvú stranu uloženú vo vyrovnávacej pamäti. | Vždy sa dostane na server. Chyba `-32602` nič neodstráni, takže laboratórne cvičenie prejde `cacheMode: 'refresh'` a môže sa začať znova. |
| Súkromná oblasť | `CacheConfig(partition=...)` | Možnosť `cachePartition` . |
| Hodiny | `CacheConfig(clock=...)` | `Date.now`, načítané pri vytváraní klienta. Testy najprv simulujú `Date` hodiny. |
| Zmena zoznamu alebo aktualizácia zdroja v `subscriptions/listen` prúde | SDK automaticky odstráni záznam. | SDK automaticky odstráni záznam. |
| Výsledok získaný cez `input_required`, alebo opakovanie so zadanou hodnotou | Nikdy sa neukladá do vyrovnávacej pamäte. | `readResource()` ukladá do vyrovnávacej pamäte konečný výsledok automaticky vybavenej výmeny, kľúčovaný iba podľa URI, a tento záznam poskytne pri neskoršom opakovaní so zadanou hodnotou. |

Špecifikácia stanovuje, že výsledky opakovania, ktoré obsahuje `inputResponses` alebo
`requestState` **NESMÚ** ukladať do vyrovnávacej pamäte. Stanovuje tiež, že klienti **NESMÚ** poskytovať
odpoveď uloženú vo vyrovnávacej pamäti pre požiadavku, ktorej metóda alebo parametre sa líšia od
požiadavky, ktorá ju vytvorila. Posledný riadok porušuje obe pravidlá. Test canary
`canary: SDK 2.4.0 readResource() caches a result reached through
input_required` to dokazuje: pri opakovaní so zadanou hodnotou `json` sa získa z vyrovnávacej pamäte `csv` report.

Preto klient laboratória nastavuje `inputRequired: { autoFulfill: false }`. Potom
`readResource()` odmieta výsledok typu `input_required` s
`UNSUPPORTED_RESULT_TYPE`a `readWithInput()` každé kolo vedie cez
`client.request()`, ktorá nikdy nečíta ani nezapisuje do vyrovnávacej pamäte odpovedí. Ak
test canary začne po aktualizácii SDK zlyhávať, pred odstránením tejto ochrany si pozrite poznámky k vydaniu.
tejto ochrany.

Špecifikácia opisuje každú stranu ako samostatnú odpoveď, ktorú možno uložiť do vyrovnávacej pamäte.
Súhrn je návrhovou voľbou SDK; v tomto prípade je bezpečný, pretože
server použije jednu `cacheScope` pre každú stranu, ako to
vyžaduje špecifikácia.

## Overenie

```powershell
npm test
```

Očakávajte `pass 8` a `fail 0`. Testy spúšťajú server v tom istom procese cez
Streamable HTTP s vlastným `fetch`, takže na porte nič nepočúva.
Testovacie tokeny `Bearer local-alice` a `Bearer local-bob` slúžia namiesto
overených prihlasovacích údajov; nejde o skutočné overovanie.

Na precvičenie nastavte `cachePartition()` aby vracalo konštantu a znova spustite
testy. Test prepínania volajúceho zlyhá, pretože Bobovi sa vráti Alicin
profil uložený vo vyrovnávacej pamäti:

```text
+ 'Profile for alice (response 1)'
- 'Profile for bob (response 2)'
```

Pred pokračovaním obnovte hash.

## Pôvod zdrojov

- `@modelcontextprotocol/client@2.4.0`: `Client.listResources()`,
  `Client._readResource()`, `Client._onnotification()` a
  `ClientResponseCache` vo vydanom `dist` balíku.
- `@modelcontextprotocol/server@2.4.0`: `Server`, `createMcpHandler()`,
  `inputRequired()`, `inputResponse()` a `acceptedContent()`.
- [Špecifikácia ukladania do vyrovnávacej pamäte](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
  a [špecifikácia stránkovania](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/pagination).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->