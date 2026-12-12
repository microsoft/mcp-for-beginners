# Cvičenie so starším peerom v TypeScripte

> Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Toto je TypeScriptová verzia cvičenia so starším peerom z lekcie/s moderným peerom.
Oficiálneho klienta TypeScript pripojíte k tým istým zmrazeným peerom, ktoré
[používa riešenie v Pythone](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python) a potom podľa komunikácie preukážete, ktorá revízia protokolu
sa použila. Testy ukazujú, kedy SDK 2.4.0 prejde späť na 2025-11-25, kedy
spojenie odmietne a ako zabezpečiť, aby tiché zníženie verzie zlyhalo.

Najprv si prečítajte [lekciu](../../README.md) a
[migračnú kartu pre TypeScript](../../cards/typescript.md) . Vysvetľujú
pravidlá, ktoré táto testovacia sada overuje.

## Čo potrebujete

- Node.js 26.14.0.
- Python 3.10 alebo novší vo vašom `PATH` ako `python`. Peery používajú iba
  štandardnú knižnicu jazyka Python, takže pre ne nemusíte nič inštalovať. Ak sa váš
  interpret volá `python3`, nastavte `PYTHON=python3` pred spustením
  testov.

Klient je `@modelcontextprotocol/client` pripnutý na verziu 2.4.0. TypeScript je
pripnutý na verziu 6.0.3 a `@types/node` na verziu 26.0.0. Prepis `cross-spawn` pripína
verziu upstream 7.1.1 na konkrétny commit `f408280b07671b1c24d22c7282259016da80403a`,
podľa rovnakej konvencie repozitára, akú používa [bezstavové základné riešenie](../../../17-stateless-core/solution/typescript/README.md)
. npm kontroluje integritu archívu v súbore lock.

## Spustenie testov

V tomto priečinku:

```powershell
npm ci
npm run build
npm test
```

Očakávajte `tests 30`, `pass 30` a `fail 0` za menej ako 15 sekúnd. Každý test
spustí vlastný proces peera a po skončení testu ho zastaví.

## Ako sada testov funguje

Testy neobsahujú server MCP. Spúšťajú peery v Pythone z
`../python` pomocou `python <peer>.py`:

| Peer | Čo to je |
| --- | --- |
| `auth_error_peer.py` | Prísny server stdio pre verziu 2026-07-28. `get_forecast` vyžaduje `WEATHER_TOKEN=let-me-in`alebo vráti `-32010`. Odpovedá `initialize` pomocou `-32022`. |
| `legacy_peer.py` | Zmrazený server stdio pre verziu 2025-11-25. `--discover-error` zvolí spôsob odpovede `server/discover`. |
| `broken_peer.py` | Mŕtvy peer, ktorý mlčí alebo zapisuje nezmysly. |
| `http_peer.py` | Zmrazený server Streamable HTTP pre verziu 2025-11-25, ktorý odpovedá `server/discover` stavovým kódom 400, 401 alebo 403. |

Pomocné funkcie v `src` vykonávajú prácu v laboratóriu:

- `trace.ts` zaznamenáva každú správu JSON-RPC cez stdio (`recordTransport`) alebo
  HTTP (`recordingFetch`). `proveRevision()` určuje iba na základe záznamu
  ktorá revízia sa použila. `requireModern()` vyhodí výnimku `SilentDowngradeError` ak
  záznam nepreukazuje úspešné `server/discover` a každá neskoršia požiadavka
  neobsahuje `2026-07-28` v `_meta`. Použite ju ako kontrolu CI.
- `peers.ts` spúšťa peery. `InPlaceStdioClientTransport` je prázdna
  podtrieda triedy `StdioClientTransport`. SDK 2.4.0 spúšťa sondu stdio v samostatnom krátkodobom procese iba pre základnú triedu, takže podtrieda ponechá
  sondu v procese relácie, kde ju záznam dokáže zachytiť.
  hlási
- `outcomes.ts` keď peer neoznamuje `unsupported` schopnosť alebo neuvádza nástroj, pričom požiadavku neodosiela. Hlási
  keď sa požiadavka odoslala a zlyhala.
  `failed` obsahuje pravidlo oprávnení laboratória, opísané v časti
- `policy.ts` Pozorované správanie SDK
  [Čo dokazuje každý test](#observed-sdk-behavior).

## Názvy testov sú uvedené ako

Test `suite > test`.

| Čo dokazuje | Pravidlo | peer 2026-07-28 v automatickom režime |
| --- | --- | --- |
| zistí verziu 2026-07-28, nikdy neodošle initialize a získa obsah so štruktúrou platnou podľa schémy > poskytuje | `mode: 'auto'` a `getProtocolEra() === 'modern'` . Záznam je `2026-07-28`, každá požiadavka obsahuje `server/discover`, `tools/list`, `tools/call`v `2026-07-28` a `_meta`je úspešný. `requireModern()` stdio: klient podporujúci obe éry | MAL BY "**vykonať sondu pomocou** pred odoslaním akejkoľvek inej požiadavky" `server/discover` stdio ([peer 2026-07-28 v automatickom režime](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)) |
| vykoná sondu v samostatnom procese pomocou základnej triedy StdioClientTransport, takže záznam relácie nedokáže preukázať éru > Pri použití základnej triedy | sa záznam relácie začína od `StdioClientTransport`, takže `tools/list`uvádza `proveRevision()` a `unproven` vyhodí výnimku, hoci `requireModern()` uvádza `getProtocolEra()` Cvičenie: preukážte éru pomocou zaznamenanej komunikácie `modern`. | peer 2025-11-25 v automatickom režime |
| prejde na initialize, keď server > pri zisťovaní dostane method-not-found, invalid-params, chybu definovanú implementáciou alebo prázdny výsledok/4 testy (a prázdny výsledok vedú k prechodu na) | `-32601`, `-32602`, `-32000` pri `initialize` . Volanie stále funguje a `2025-11-25`vyhodí výnimku. `requireModern()` stdio: „Návrat | NESMIE **byť naviazaný na jeden konkrétny kód chyby“** peer 2025-11-25 v automatickom režime |
| zobrazuje initialize, ale nie sondu, keď základná trieda StdioClientTransport vykoná sondu v samostatnom procese > Pri sonde v samostatnom procese záznam relácie zobrazuje | a `initialize` a neobsahuje `notifications/initialized` Cvičenie, ako vyššie `server/discover`. | tiché zníženie verzie zlyhá |
| režim pripnutej verzie odmietne peer 2025-11-25 ešte pred initialize > odmietne s kódom | `{ pin: '2026-07-28' }` chyby `SdkError` . Odišlo iba `EraNegotiationFailed`Verziovanie `server/discover` , moderný klient voči staršiemu serveru: „Pri použití stdio by klienti | [MALI](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#compatibility-matrix)najprv odoslať **na deterministické zlyhanie“** tiché zníženie verzie zlyhá `server/discover` režim pripnutej verzie so sondou v samostatnom procese vôbec nespustí vlastný proces relácie |
| Pri sonde v samostatnom procese režim pripnutej verzie zlyhá skôr, než proces relácie čokoľvek odošle. > Verziovanie, ako vyššie | tiché zníženie verzie zlyhá | predvolený režim komunikuje vo verzii 2025-11-25 bez sondy a kontrola záznamu to zachytí |
| Predvolený režim > odošle | ako prvé, pripojí sa vo verzii (`'legacy'`) a volanie funguje. Všimne si to iba `initialize` Cvičenie: kontrola záznamu v laboratóriu `2025-11-25`tiché zníženie verzie zlyhá `requireModern()` predvolený režim hlasno zlyhá voči peeru, ktorý podporuje iba verziu 2026-07-28 | Prísny peer odmietne |
| pomocou > a | preto `initialize` odmietne. `UnsupportedProtocolVersionError` (`-32022`) Verziovanie `supported: ['2026-07-28']`: starší klient voči modernému serveru zlyhá a kód chyby závisí od implementácie. Server podporujúci iba modernú verziu `connect()` BY MAL | [uviesť podporované verzie protokolu v každej chybe, ktorú vráti ako odpoveď na požiadavku](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#compatibility-matrix)peer, ktorý na sondu nikdy neodpovie "**sa pri použití stdio po uplynutí 500 ms časového limitu sondy v automatickom režime považuje za starší** Ak nepríde odpoveď do `initialize` prejde na |
| stdio: „neodpovedá v primeranom časovom limite: server je starší“ > peer, ktorý na sondu nikdy neodpovie | v režime pripnutej verzie zlyhá namiesto toho, aby prešiel späť `probe.timeoutMs` Rovnaké mlčanie vedie v režime pripnutej verzie k odmietnutiu s `initialize`. | Verziovanie, ako vyššie: deterministické zlyhanie |
| peer, ktorý na sondu nikdy neodpovie > zlyhá v rámci časového limitu, ak je peer nefunkčný | tichý alebo posiela nezmysly `EraNegotiationFailed` Nefunkčný peer je odmietnutý s kódom | chyby |
| v rámci časových limitov sondy a požiadavky. Záznam zostáva > Cvičenie: stanovte časový limit pre každé čakanie (overovanie sa nikdy nevykonáva cez Streamable HTTP na určenie éry) | odpoveď 401 na sondu odmietne pripojenie `SdkError` a nikdy neodošle initialize `RequestTimeout` Odpoveď 401 vedie k odmietnutiu s kódom `unproven`. | chyby |
| , stav 401. Jedinou výmenou cez HTTP je sonda. > Cvičenie: odpovede 401 a 403 pochádzajú z() autorizácie | , nie z verziovania `SdkHttpError` overovanie sa nikdy nevykonáva cez Streamable HTTP na určenie éry `ClientHttpAuthentication`odpoveď 403 s hlavičkou | sa prejaví ako InsufficientScopeError a nikdy neodošle initialize [Odpoveď 403 s hlavičkou](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)vedie k odmietnutiu s |
| , čo nie je > . Žiadna insufficient_scope Rovnako ako vyššie | overovanie sa nikdy nevykonáva cez Streamable HTTP na určenie éry `WWW-Authenticate: Bearer error="insufficient_scope"` holá odpoveď 403 na sondu vedie k odmietnutiu s ClientHttpForbidden `InsufficientScopeError`Odpoveď 403 bez tejto hlavičky vedie k odmietnutiu s kódom `SdkError`chyby `initialize`. | . Test odpovedá na sondu pomocou lokálneho |
| zástupného servera. > Rovnako ako vyššie | výpadok nie je dôkazom éry pri použití Streamable HTTP `SdkHttpError` odpoveď 500 na sondu vedie k odmietnutiu s EraNegotiationFailed `ClientHttpForbidden`Odpoveď 500 vedie k odmietnutiu s kódom `fetch` chyby | , stav 500. Používa zástupný server. |
| Cvičenie: výpadok nie je dôkazom éry > výpadok nie je dôkazom éry pri použití Streamable HTTP | ak v rámci časového limitu sondy nepríde odpoveď, požiadavka sa odmietne s RequestTimeout `SdkHttpError` Zavesená sonda vedie k odmietnutiu s kódom `EraNegotiationFailed`chyby | cez HTTP. Nedôjde k prechodu na staršiu verziu. Používa zástupný server. |
| Rovnako ako vyššie > prázdna odpoveď 400 na sondu | v automatickom režime prejde späť na 2025-11-25 `SdkError` Prázdna odpoveď 400 vedie k prechodu späť na `RequestTimeout` , potom | a |
| fungujú. > Streamable HTTP: pri odpovedi 400 by klient | MAL `initialize`skontrolovať telo odpovede“; prázdne telo znamená „prejsť späť na `tools/list` Streamable HTTP `tools/call` prázdna odpoveď 400 na sondu | v režime pripnutej verzie zlyhá namiesto toho, aby prešla späť "**Rovnaká odpoveď 400 vedie v režime pripnutej verzie k odmietnutiu s** Cvičenie, ako vyššie `initialize`" ([nepodporované neznamená zlyhané](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)) |
| hlási chýbajúcu schopnosť a chýbajúci nástroj ako nepodporované bez ich odoslania > a | sú `EraNegotiationFailed` . Neodošle sa ani | ani |
| Cvičenie: nepodporované a zlyhané vyžadujú odlišné riešenia > chyba oprávnenia znamená zlyhanie, nikdy nie prechod na staršiu verziu | `resources` zamietnuté volanie tools `get_alerts` zlyhá a relácia zostane vo verzii 2026-07-28 `unsupported`pri `resources/list` je `tools/call` , éra zostáva | a neodošle sa žiadne |
| . S tokenom je volanie > Cvičenie: opravte prihlasovacie údaje, nikdy neprechádzajte na staršiu verziu/chyba oprávnenia znamená zlyhanie, nikdy nie prechod na staršiu verziu | `-32010` Automatický režim SDK 2.4.0 považuje zamietnutú sondu stdio za starší server a odošle initialize `tools/call` Pri `failed`sonda dostane `modern`a `initialize` aj tak odošle `ok`. | . Zaznamenáva správanie SDK. |
| stdio, doslovne: „akákoľvek iná chyba ... server je starší“ > chyba oprávnenia znamená zlyhanie, nikdy nie prechod na staršiu verziu | ochranná kontrola laboratória zastaví zamietnutú sondu stdio pred initialize `--guard-discover`odmietne `-32010`s kódom `'auto'` skôr, než sa odošle `initialize` . | Cvičenie: zámerné odchýlenie laboratória od doslovného znenia |
| chyba oprávnenia znamená zlyhanie, nikdy nie prechod na staršiu verziu > režim pripnutej verzie tiež zastaví zamietnutú sondu stdio pred initialize | `refusePermissionFallback()` Režim pripnutej verzie odmietne s kódom `connect()` chyby `PermissionDeniedError` a odišlo iba `initialize` . | Verziovanie, ako vyššie: deterministické zlyhanie |
| chyba oprávnenia znamená zlyhanie, nikdy nie prechod na staršiu verziu > režim pripnutej verzie tiež zastaví zamietnutú sondu stdio pred initialize | Režim pripnutej verzie odmietne s kódom `EraNegotiationFailed`chyby `server/discover` a odišlo iba | Verziovanie, ako vyššie: deterministické zlyhanie |
| štruktúrovaný obsah, ktorý porušuje výstupnú schému > klient odmietne a označí za neúspešný (moderná, staršia) | Pri `--bad-output`, `callTool()` vyvolá `ProtocolError` `-32602` „Structured content does not match the tool's output schema“ v oboch obdobiach. Nesprávny obsah sa preniesol, takže nástroj sa spustil. | [Nástroje](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#output-schema): „Servery **MUSIA** poskytovať štruktúrované výsledky, ktoré zodpovedajú tejto schéme“ a „klienti **BY MALI** overovať štruktúrované výsledky podľa tejto schémy“ |
| štruktúrovaný obsah, ktorý porušuje výstupnú schému > SDK 2.4.0 nekontroluje, keď sa spustí callTool() pred listTools() | Bez predchádzajúceho `listTools()`, `callTool()` vráti nesprávny obsah bez chyby. Zaznamenáva správanie SDK. | Rovnako ako vyššie |

## Pozorované správanie SDK

Tieto výsledky pochádzajú z testov spustených 2026-12-05 s SDK 2.4.0, Node.js 26.14.0
a Python 3.13.14 vo Windows.

- **Sonda stdio sa spúšťa v samostatnom procese.** Základná
  `StdioClientTransport` sonduje v krátkodobom druhom procese, takže sa v trasovaní vašej
  relácie nikdy nezobrazí `server/discover`. Použite podtriedu, napríklad
  `InPlaceStdioClientTransport`, ak potrebujete sondu v rámci rovnakého trasovania.
- **Autentifikácia cez HTTP nikdy nevyberá obdobie.** Chyba 401 vedie k
  `SdkHttpError(ClientHttpAuthentication)` a samotná chyba 403 vedie k
  `SdkHttpError(ClientHttpForbidden)`. Chyba 403 s
  `error="insufficient_scope"` vedie k `InsufficientScopeError` namiesto toho:
  cesta transportu na zvýšenie rozsahu oprávnení vyvolá túto chybu, ak ste nenakonfigurovali poskytovateľa
  OAuth a chyba sa dostane do `connect()` bez zmeny. Zachyťte obe, ak
  obsluhujete chybu 403. Python SDK 2.3.0 pri samotnej chybe 401 použije záložný postup; TypeScript SDK
  2.4.0 to nerobí.
- **Chyba oprávnení pri sonde stdio vyberá obdobie.** `'auto'`
  považuje `-32010` za akúkoľvek inú nerozpoznanú chybu a odošle `initialize`.
  To zodpovedá doslovnému zneniu pravidla pre stdio, ale zakrýva skutočný problém.
  Použite režim pripnutia alebo ochrannú podmienku, napríklad `refusePermissionFallback()`.
- **Overovanie výstupu vyžaduje zahriatu vyrovnávaciu pamäť.** `callTool()` overuje
  `structuredContent` voči `outputSchema` uloženému do vyrovnávacej pamäte pri predchádzajúcom
  `listTools()`, v oboch obdobiach. Bez tohto volania overovanie nevykoná. Preto
  sa `tryTool()` najprv vypíšu nástroje.
- **Nedostupný partner stdio vedie k `initialize`.** Mlčanie pri sonde stdio
  znamená starší režim, takže `'auto'` odošle `initialize` a potom vyprší časový limit s chybou
  `RequestTimeout`Odovzdajte `{ timeout }` do `connect()` aby ste obmedzili toto čakanie.

## Nepokryté

**NEOVERENÉ:**

- **Linux a macOS.** Sada testov sa spustila iba vo Windows. Ukážkový CI ju spúšťa v systéme
  Linux a zatiaľ ju nespustilo žiadne spustenie CI.
- **Nápravný `-32022` opakovaný pokus.** kontroluje, či klient
  po `-32022`. Tento port to nerobí, pretože
  by to vyžadovalo klienta, ktorý najprv ponúkne neznámu verziu. Možnosť
  `supportedProtocolVersions` SDK by to možno umožňovala, ale nebolo to overené.
- **`-32020` a `-32021` pri sonde.** Žiadny zmrazený partner ich neposiela, takže
  správanie SDK pri nich sa netestovalo.
- **Verejné `npm ci`.** Súbor lockfile zaznamenáva interný proxy server npm, ktorý
  používajú ostatné odovzdané súbory lockfile. `npm ci` z verejného registra sa nespustilo
  .

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->