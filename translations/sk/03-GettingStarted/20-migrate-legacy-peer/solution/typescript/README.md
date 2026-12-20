# Cvičenie so starým peerom v TypeScripte

> Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Toto je TypeScriptová verzia cvičenia so starým peerom z lekcie pre/moderného peera.
Oficiálneho klienta TypeScript pripojíte k tým istým zmrazeným peerom, ktoré
[riešenie v Pythone](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python) používa, a potom z komunikácie dokážete, ktorá revízia protokolu
sa použila. Testy ukazujú, kedy SDK 2.4.0 prejde späť na 2025-11-25, kedy
odmietne pokračovať a ako zabezpečiť, aby tiché zníženie verzie zlyhalo.

Najprv si prečítajte [lekciu](../../README.md) a
[migračnú kartu TypeScriptu](../../cards/typescript.md) . Vysvetľujú
pravidlá, ktoré táto testovacia sada kontroluje.

## Čo potrebujete

- Node.js 26.14.0.
- Python 3.10 alebo novší vo vašej `PATH` s názvom `python`. Peery používajú iba
  štandardnú knižnicu Pythonu, takže pre ne nemusíte nič inštalovať. Ak sa váš
  interpret nazýva `python3`, nastavte `PYTHON=python3` pred spustením
  testov.

Klient je `@modelcontextprotocol/client` uzamknutý na verzii 2.4.0. TypeScript je
uzamknutý na verzii 6.0.3 a `@types/node` na verzii 26.0.0. Prepis `cross-spawn` uzamyká
záväzok k upstreamovému vydaniu 7.1.1 podľa `f408280b07671b1c24d22c7282259016da80403a`,
rovnakej konvencie repozitára ako [bezstavové základné riešenie](../../../17-stateless-core/solution/typescript/README.md)
. npm kontroluje integritu archívu v súbore lock.

## Spustenie testov

V tomto priečinku:

```powershell
npm ci
npm run build
npm test
```

Očakávajte `tests 30`, `pass 30` a `fail 0` za menej než 15 sekúnd. Každý test
spustí vlastný proces peera a po skončení testu ho ukončí.

## Ako testovacia sada funguje

Testy neobsahujú server MCP. Spúšťajú peery v Pythone z
`../python` pomocou `python <peer>.py`:

| Peer | Čo to je |
| --- | --- |
| `auth_error_peer.py` | Prísny server stdio pre verziu 2026-07-28. `get_forecast` vyžaduje `WEATHER_TOKEN=let-me-in`, inak vráti `-32010`. Odpovedá `initialize` pomocou `-32022`. |
| `legacy_peer.py` | Zmrazený server stdio pre verziu 2025-11-25. `--discover-error` vyberá spôsob odpovede `server/discover`. |
| `broken_peer.py` | Mŕtvy peer, ktorý mlčí alebo zapisuje nezmysly. |
| `http_peer.py` | Zmrazený server Streamable HTTP pre verziu 2025-11-25, ktorý odpovedá `server/discover` stavovým kódom 400, 401 alebo 403. |

Pomocné funkcie v `src` zabezpečujú prácu laboratória:

- `trace.ts` zaznamenáva každú správu JSON-RPC cez stdio (`recordTransport`) alebo
  HTTP (`recordingFetch`). `proveRevision()` určuje len na základe záznamu
  ktorá revízia sa použila. `requireModern()` vyhadzuje výnimku `SilentDowngradeError` pokiaľ
  záznam neukazuje úspešné `server/discover` a každá nasledujúca požiadavka
  neobsahovala `2026-07-28` v `_meta`. Použite ho ako kontrolu v CI.
- `peers.ts` spúšťa peery. `InPlaceStdioClientTransport` je prázdna
  podtrieda triedy `StdioClientTransport`. SDK 2.4.0 spúšťa sondu stdio v krátkodobom sesterskom procese iba pre základnú triedu, takže podtrieda ponechá
  sondu v procese relácie, kde ju záznam dokáže zachytiť.
  sondu v procese relácie, kde ju záznam dokáže zachytiť.
- `outcomes.ts` hlási `unsupported` keď peer neinzeruje
  schopnosť ani neuvádza nástroj, bez odoslania požiadavky. Hlási
  `failed` keď sa požiadavka odoslala a zlyhala.
- `policy.ts` obsahuje pravidlo oprávnení laboratória, opísané v časti
  [Pozorované správanie SDK](#observed-sdk-behavior).

## Čo dokazuje každý test

Názvy testov sú uvedené ako `suite > test`.

| Test | Čo dokazuje | Pravidlo |
| --- | --- | --- |
| peer 2026-07-28 v automatickom režime > zistí verziu 2026-07-28, nikdy neodošle initialize a získa štruktúrovaný obsah vyhovujúci schéme | `mode: 'auto'` poskytuje `getProtocolEra() === 'modern'` a `2026-07-28`. Záznam je `server/discover`, `tools/list`, `tools/call`, každá požiadavka obsahuje `2026-07-28` v `_meta`a `requireModern()` prejde. | stdio: klient podporujúci obe generácie "**MAL BY** sondovať pomocou `server/discover` pred odoslaním akejkoľvek inej požiadavky" ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)) |
| peer 2026-07-28 v automatickom režime > sonduje v sesterskom procese pomocou základnej triedy StdioClientTransport, takže záznam relácie nedokáže potvrdiť generáciu | Pri použití základnej triedy `StdioClientTransport`sa záznam relácie začína na `tools/list`, takže `proveRevision()` hovorí `unproven` a `requireModern()` vyhadzuje výnimku, hoci `getProtocolEra()` hovorí `modern`. | Postup: potvrďte generáciu zo zaznamenanej komunikácie |
| peer 2025-11-25 v automatickom režime > prejde na initialize, keď metóda servera/discover vráti method-not-found, invalid-params, implementáciou definovanú chybu alebo prázdny výsledok (4 testy) | `-32601`, `-32602`, `-32000` aj prázdny výsledok vedú k návratu na `initialize` pri `2025-11-25`. Volanie stále funguje a `requireModern()` vyhadzuje výnimku. | stdio: „Návrat na staršiu verziu **NESMIE** závisieť od jedného konkrétneho kódu chyby“ |
| peer 2025-11-25 v automatickom režime > pri sonde základnej triedy StdioClientTransport v sesterskom procese sa v zázname zobrazí initialize, ale nie sonda | Pri sonde v sesterskom procese záznam relácie ukazuje `initialize` a `notifications/initialized` a žiadne `server/discover`. | Postup, ako vyššie |
| tiché zníženie verzie zlyhá > režim pin odmietne peer 2025-11-25 ešte pred initialize | `{ pin: '2026-07-28' }` odmietne s kódom `SdkError` kódu `EraNegotiationFailed`. Odoslala sa iba `server/discover` požiadavka. | [Verziovanie](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#compatibility-matrix): moderný klient voči starému serveru: „Klienti cez stdio **BY MALI** najprv odoslať `server/discover` na deterministické zlyhanie“ |
| tiché zníženie verzie zlyhá > v režime pin sa pri sonde v sesterskom procese nikdy nespustí vlastný proces relácie | Pri sonde v sesterskom procese režim pin zlyhá skôr, než proces relácie čokoľvek odošle. | Verziovanie, ako vyššie |
| tiché zníženie verzie zlyhá > predvolený režim komunikuje s verziou 2025-11-25 bez sondy a kontrola záznamu to zachytí | Predvolený režim (`'legacy'`) najprv odošle `initialize` a pripojí sa k verzii `2025-11-25`, pričom volanie funguje. Všimne si to iba `requireModern()` . | Postup: kontrola záznamu laboratória |
| tiché zníženie verzie zlyhá > predvolený režim hlasno zlyhá voči peeru podporujúcemu iba verziu 2026-07-28 | Prísny peer odmietne `initialize` s kódom `UnsupportedProtocolVersionError` (`-32022`) a `supported: ['2026-07-28']`, takže `connect()` odmietne pokračovať. | [Verziovanie](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#compatibility-matrix): starý klient voči modernému serveru zlyhá a kód chyby závisí od implementácie. Server podporujúci iba modernú verziu "**BY MAL** uviesť verzie protokolu, ktoré podporuje, v každej chybe, ktorú vráti na požiadavku `initialize` “ |
| peer, ktorý nikdy neodpovie na sondu > sa po uplynutí 500 ms časového limitu sondy v automatickom režime považuje za starý peer cez stdio | Ak do `probe.timeoutMs` nepríde odpoveď, prejde späť na `initialize`. | stdio: „Neodpovedá v primeranom čase: server je starý“ |
| peer, ktorý nikdy neodpovie na sondu > v režime pin zlyhá namiesto návratu na staršiu verziu | Rovnaké mlčanie sa v režime pin odmietne s kódom `EraNegotiationFailed` . | Verziovanie, ako vyššie: deterministické zlyhanie |
| peer, ktorý nikdy neodpovie na sondu > zlyhá v stanovenom limite, keď je peer mŕtvy (a mlčí alebo posiela nezmysly) | Mŕtvy peer sa odmietne s kódom `SdkError` kódu `RequestTimeout` v rámci časových limitov sondy a požiadavky. Záznam zostane `unproven`. | Postup: stanovte časový limit pre každé čakanie |
| overenie nikdy neurčí generáciu cez Streamable HTTP > odpoveď 401 na sondu odmietne pripojenie() a nikdy neodošle initialize | Odpoveď 401 sa odmietne s kódom `SdkHttpError` kódu `ClientHttpAuthentication`, stav 401. Jedinou výmenou HTTP je sonda. | Postup: odpovede 401 a 403 sú výsledkom [autorizácie](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization), nie verziovania |
| overenie nikdy neurčí generáciu cez Streamable HTTP > odpoveď 403 s hlavičkou insufficient_scope sa propaguje ako InsufficientScopeError a nikdy neodošle initialize | Odpoveď 403 s hlavičkou `WWW-Authenticate: Bearer error="insufficient_scope"` sa odmietne s kódom `InsufficientScopeError`, čo nie je `SdkError`. `initialize`. | Rovnako ako vyššie |
| overenie nikdy neurčí generáciu cez Streamable HTTP > samostatná odpoveď 403 na sondu sa odmietne ako ClientHttpForbidden | Odpoveď 403 bez tejto hlavičky sa odmietne s kódom `SdkHttpError` kódu `ClientHttpForbidden`. Test odpovedá na sondu pomocou lokálneho `fetch` zástupného servera. | Rovnako ako vyššie |
| výpadok nie je dôkazom generácie cez Streamable HTTP > odpoveď 500 na sondu sa odmietne ako EraNegotiationFailed | Odpoveď 500 sa odmietne s kódom `SdkHttpError` kódu `EraNegotiationFailed`, stav 500. Používa zástupný server. | Postup: výpadok nie je dôkazom generácie |
| výpadok nie je dôkazom generácie cez Streamable HTTP > neprijatie odpovede do uplynutia časového limitu sondy vedie k odmietnutiu ako RequestTimeout | Zavesená sonda sa odmietne s kódom `SdkError` kódu `RequestTimeout` cez HTTP. Nedôjde k návratu na staršiu verziu. Používa zástupný server. | Rovnako ako vyššie |
| prázdna odpoveď 400 na sondu > v automatickom režime prejde späť na verziu 2025-11-25 | Prázdna odpoveď 400 vedie k návratu na `initialize`, potom `tools/list` a `tools/call` fungujú. | Streamable HTTP: pri odpovedi 400 klient "**BY MAL** skontrolovať telo odpovede“; prázdne telo znamená „prejsť späť na `initialize`" ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)) |
| prázdna odpoveď 400 na sondu > v režime pin zlyhá namiesto návratu na staršiu verziu | Rovnaká odpoveď 400 sa v režime pin odmietne s kódom `EraNegotiationFailed` . | Rovnako ako vyššie |
| nepodporované neznamená zlyhanie > nahlási chýbajúcu schopnosť a chýbajúci nástroj ako nepodporované bez ich odoslania | `resources` a `get_alerts` sú `unsupported`. Ani `resources/list` ani `tools/call` sa neodošle. | Postup: nepodporované a zlyhané prípady vyžadujú odlišné opravy |
| chyba oprávnení je zlyhanie, nikdy dôvod na návrat na staršiu verziu > zamietnuté volanie tools/je zlyhaním a relácia zostáva na verzii 2026-07-28 | `-32010` pri `tools/call` sa `failed`generácia nemení `modern`a neodošle sa žiadna požiadavka `initialize` . S tokenom je volanie `ok`. | Postup: opravte prihlasovacie údaje, nikdy neprechádzajte na staršiu verziu |
| chyba oprávnení je zlyhanie, nikdy dôvod na návrat na staršiu verziu > automatický režim SDK 2.4.0 považuje zamietnutú sondu stdio za starý peer a odošle initialize | Pri použití `--guard-discover`sonda dostane odpoveď `-32010`a `'auto'` aj tak odošle `initialize` . Zaznamenáva správanie SDK. | stdio, doslovne: „akákoľvek iná chyba ... server je starý“ |
| chyba oprávnení je zlyhanie, nikdy dôvod na návrat na staršiu verziu > ochranná kontrola laboratória zastaví zamietnutú sondu stdio pred odoslaním initialize | `refusePermissionFallback()` odmietne `connect()` s kódom `PermissionDeniedError` skôr, než sa odošle `initialize` . | Postup: zámerné odchýlenie laboratória od doslovného znenia |
| chyba oprávnení je zlyhanie, nikdy dôvod na návrat na staršiu verziu > aj režim pin zastaví zamietnutú sondu stdio pred odoslaním initialize | Režim pin odmietne s kódom `EraNegotiationFailed`, a odoslala sa iba `server/discover` požiadavka. | Verziovanie, ako vyššie: deterministické zlyhanie |
| štruktúrovaný obsah, ktorý porušuje výstupnú schému > klient odmietne a označí ako zlyhanie (moderná, zastaraná) | S `--bad-output`, `callTool()` vyvolá chybu `ProtocolError` `-32602` „Štruktúrovaný obsah nezodpovedá výstupnej schéme“ v oboch obdobiach. Nesprávny obsah je na prenosovej vrstve, takže nástroj sa skutočne spustil. | [Nástroje](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#output-schema): „Servery **MUSIA** poskytovať štruktúrované výsledky, ktoré zodpovedajú tejto schéme“ a „klienti **BY MALI** overovať štruktúrované výsledky podľa tejto schémy“ |
| štruktúrovaný obsah, ktorý porušuje výstupnú schému > SDK 2.4.0 nekontroluje, keď sa spustí callTool() pred listTools() | Bez predchádzajúceho `listTools()`, `callTool()` vráti nesprávny obsah bez chyby. Zaznamenáva správanie SDK. | Rovnako ako vyššie |

## Pozorované správanie SDK

Tieto údaje pochádzajú z testov vykonaných 2026-12-05 s SDK 2.4.0, Node.js 26.14.0
a Python 3.13.14 v systéme Windows.

- **Sonda stdio sa spúšťa v súrodeneckom procese.** Základná implementácia
  `StdioClientTransport` vykonáva sondy v krátkodobom druhom procese, takže váš
  tras protokolu relácie nikdy neobsahuje `server/discover`. Ak potrebujete sondu v tom istom trasovaní, použite podtriedu, napríklad
  `InPlaceStdioClientTransport`.
- **Autentifikácia cez HTTP nikdy nevyberá režim.** Odpoveď 401 vyvolá
  `SdkHttpError(ClientHttpAuthentication)` a samotná odpoveď 403 vyvolá
  `SdkHttpError(ClientHttpForbidden)`. Odpoveď 403 s
  `error="insufficient_scope"` vyvolá `InsufficientScopeError` namiesto toho: mechanizmus
  transportnej vrstvy na zvýšenie rozsahu oprávnení ju vyvolá, ak nemáte nakonfigurovaného
  poskytovateľa OAuth a chyba sa dostane `connect()` bez zmeny. Zachyťte obe, ak
  spracúvate 403. Python SDK 2.3.0 pri samotnej odpovedi 401 použije záložný režim; TypeScript SDK
  2.4.0 nie.
- **Chyba oprávnení pri sonde stdio vyberá režim.** `'auto'`
  považuje `-32010` za každú inú nerozpoznanú chybu a odošle `initialize`.
  To zodpovedá doslovnému zneniu pravidla pre stdio, ale zakrýva to skutočný problém.
  Použite režim pripnutia alebo ochrannú podmienku, napríklad `refusePermissionFallback()`.
- **Overovanie výstupu vyžaduje naplnenú vyrovnávaciu pamäť.** `callTool()` kontroluje
  `structuredContent` voči `outputSchema` uloženému do vyrovnávacej pamäte pri predchádzajúcom
  `listTools()`, v oboch obdobiach. Bez tohto volania obsah neoveruje. Preto
  najprv `tryTool()` vypíše nástroje.
- **Nedostupný partner stdio vedie k `initialize`.** Ticho pri sonde stdio
  znamená zastaraný režim, takže `'auto'` odošle `initialize` a potom vyprší časový limit s chybou
  `RequestTimeout`. Odovzdajte `{ timeout }` a `connect()` na obmedzenie čakania.

## Nepokryté

**NEOVERENÉ:**

- **Linux a macOS.** Súprava testov sa spustila iba v systéme Windows. Ukážkový CI ju spúšťa v systéme
  Linux, ale zatiaľ ju nespustil žiadny beh CI.
- **Opakovaný pokus `-32022` na opravu.** Súprava testov Pythonu overuje, že klient
  po `-32022`zopakuje požiadavku raz s verziou podporovanou oboma stranami. Tento port to nerobí, pretože
  vyžadovalo by to klienta, ktorý najprv ponúkne neznámu verziu. Možnosť SDK
  `supportedProtocolVersions` by to možno umožňovala, ale neskúšalo sa to.
- **`-32020` a `-32021` pri sonde.** Žiadny zafixovaný partner ich neposiela, takže
  spracovanie týchto hodnôt v SDK sa netestovalo.
- **Verejný `npm ci`.** Súbor lock zaznamenáva interný proxy server npm, ktorý
  používajú aj ostatné odovzdané súbory lock. `npm ci` z verejného registra sa
  nespustilo.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->