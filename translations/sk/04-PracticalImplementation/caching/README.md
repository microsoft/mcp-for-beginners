# Uložte katalóg do vyrovnávacej pamäte bez zdieľania údajov nájomníka

Táto lekcia sa zameriava na [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Úroveň:** Stredne pokročilá. **Odhadovaný čas:** 45–60 minút bez času na nastavenie
a sťahovania. Použite CPython `3.13.17` a oficiálny `mcp` SDK `2.3.0`.

Pred začatím dokončite [lekciu o stránkovaní](../pagination/README.md).
Používa rovnakú myšlienku katalógu a rovnaké príkazy.

Zistite, ako server oznamuje klientom, ako dlho zostáva výsledok aktuálny a kto ho môže
opätovne použiť. Potom sledujte, ako klient SDK poskytuje opakované čítania zo svojej vyrovnávacej pamäte. Spustiteľný
server [server](../../../../04-PracticalImplementation/caching/server.py) a [klient](../../../../04-PracticalImplementation/caching/client.py) používajú oficiálny SDK.
Port [pre TypeScript](typescript/README.md) spúšťa rovnaké scenáre s
TypeScript SDK.

## Ciele vzdelávania

- Nastavte `ttlMs` a `cacheScope` pre výsledok alebo ich vyplňte pomocou predvolených hodnôt pre celý server.
- Predpovedzte, ktoré volania klienta sa dostanú na server a ktoré sa vybavia z vyrovnávacej pamäte,
  a dokážte to spočítaním požiadaviek.
- Vyberte `cache_mode` hodnoty pre jedno volanie: `use`, `refresh`, alebo `bypass`.
- Ak je úložisko zdieľané, ponechajte súkromné výsledky v rámci jedného kontextu
  autorizácie.
- Pri prijatí oznámenia o zmene zneplatnite aktuálnu položku a nikdy neukladajte do vyrovnávacej pamäte
  viackolový (MRTR) opakovaný pokus.
- Stabilitu predpony výzvy merajte oddelene od miery zásahov vyrovnávacej pamäte katalógu.

## Prečo používať vyrovnávaciu pamäť?

Klient často opakovane požaduje rovnaký zoznam alebo zdroj: pred každým
ťahom modelu, po opätovnom pripojení alebo pri otvorení panela používateľom. Ak sa odpoveď
nezmenila, každá požiadavka zbytočne spotrebúva čas a kapacitu servera. Špecifikácia
[o ukladaní do vyrovnávacej pamäte](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
(SEP-2549) umožňuje serveru pripojiť ku kompletnému výsledku dve indície:

| Pole | Význam | Príklad v tejto lekcii |
| --- | --- | --- |
| `ttlMs` | Počet milisekúnd, počas ktorých môže klient považovať výsledok za aktuálny. `0` znamená, že je zastaraný okamžite. | Zoznam katalógu: `60000`. Aktuálny stav: `0`. |
| `cacheScope` | `"public"` ak výsledok neobsahuje údaje špecifické pre používateľa, `"private"` ak obsahuje. | Položky katalógu: `public`. Profil: `private`. |

Servery **musia** uvádzať tieto indície pri kompletných výsledkoch z
`server/discover`, štyroch metód výpisu a `resources/read`. Výsledok
`input_required` z
[viackolovej výmeny](../../03-GettingStarted/18-multi-round-trip/README.md)
nie je možné uložiť do vyrovnávacej pamäte.

### TTL nie je interval zisťovania

Považujte `ttlMs` za dátum minimálnej trvanlivosti, nie za budík. Klient kontroluje
aktuálnosť vtedy, keď potrebuje údaje, a načíta ich znova, iba ak je kópia zastaraná.
Špecifikácia hovorí, že klienti **NEMALI BY** považovať TTL za interval zisťovania
ktorý spúšťa automatické opätovné načítanie na pozadí. Implementácie, ktoré sa rozhodnú
zisťovať údaje pravidelne, **MUSIA** používať jitter a exponenciálne oneskorenie.

Test studenej, zahriatej a expirovanej vyrovnávacej pamäte to overuje: keď platnosť položky vyprší,
počet požiadaviek sa nezmení, kým váš kód položku znova neprečíta.

## Spustenie kompletného príkladu

V tomto adresári použite Python `3.13.17`:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r ..\samples\python\requirements-test.txt
python client.py
python -m pytest -q ..\samples\python\tests
```

Klient spustí server ako podproces, niektoré zdroje prečíta viackrát
a vypíše prijaté údaje. Každá odpoveď servera obsahuje číslo, ktoré sa
zvyšuje pri každom čítaní spracovanom serverom. Opakované číslo znamená, že klient
poskytol čítanie zo svojej vyrovnávacej pamäte:

```json
{
  "supported_versions": ["2026-07-28"],
  "catalog": {"ttl_ms": 60000, "cache_scope": "public"},
  "item_reads": ["Item 001 (response 1)", "Item 001 (response 1)"],
  "live_reads": ["Live status (response 2)", "Live status (response 3)"],
  "profile_reads": [
    "Profile for the signed-in user (response 4)",
    "Profile for the signed-in user (response 4)",
    "Profile for the signed-in user (response 5)",
    "Profile for the signed-in user (response 5)"
  ]
}
```

Skutočný výstup je odsadený na viacerých riadkoch. Čítajte ho takto:

- Druhé čítanie položky je zásah do vyrovnávacej pamäte, preto sa opakuje odpoveď 1.
- Aktuálny stav má `ttlMs: 0`, takže sa obe čítania dostanú na server.
- Tretie čítanie profilu používa `cache_mode="refresh"`. Načíta odpoveď 5
  a uloží ju, takže štvrté čítanie znova použije odpoveď 5.

Ak PowerShell blokuje aktiváciu, spustite `.\.venv\Scripts\python.exe` namiesto
pri každom príkaze. `python` pri každom príkaze.

## Porozumenie serveru

[server.py](../../../../04-PracticalImplementation/caching/server.py) používa nízkoúrovňový SDK `Server` a nastavuje indície dvoma
spôsobmi:

- **Indícia pre celý server.** `cache_hints={"resources/list": CacheHint(ttl_ms=60000, scope="public")}`
  dopĺňa obe polia na každej `resources/list` stránke. Špecifikácia vyžaduje, aby
  každá stránka jedného zoznamu používala rovnakú hodnotu `cacheScope`, a predvolená hodnota pre celý server
  to zaručuje.
- **Hodnoty pre jednotlivé výsledky.** Obslužná rutina `resources/read` vracia `ttl_ms` a
  `cache_scope` pri každom `ReadResourceResult`, pretože každá URI potrebuje
  iné hodnoty. Pole nastavené obslužnou rutinou má vždy prednosť pred predvolenou hodnotou
  pre celý server.

| Zdroj | `ttlMs` | `cacheScope` | Dôvod |
| --- | --- | --- | --- |
| `catalog://items/001`–`003` | `300000` | `public` | Pre všetkých rovnaký a mení sa zriedka. |
| `account://profile` | `30000` | `private` | Obsah závisí od toho, kto sa pýta. |
| `status://live` | `0` | `private` | Mení sa pri každom čítaní. |
| `report://export` | `30000` | `private` | Najprv si prostredníctvom viackolovej výmeny vyžiada formát. Klient ho nikdy neukladá do vyrovnávacej pamäte bez ohľadu na indície. |

`resources/list` vracia týchto šesť zdrojov po troch, takže druhá
stránka má kurzor `catalog-v1:3`. Text profilu a zostavy uvádza
volajúceho, ktorý `build_server(caller=...)` dostane výsledok. Tento argument zastupuje
identitu, ktorú vyrieši váš autentifikačný middleware; predvolená hodnota je „prihlásený
používateľ“.

Vyberajte `public` iba vtedy, keď výsledok neobsahuje nič špecifické pre volajúceho.
Zdieľaná brána alebo proxy server môže poskytnúť verejný výsledok ktorémukoľvek používateľovi, aj keď bola
pôvodná požiadavka autentifikovaná.

## Porozumenie klientovi

SDK `Client` ukladá údaje do vyrovnávacej pamäte predvolene. `Client(server, mode="2026-07-28")` používa
súkromné úložisko v pamäti pre daného klienta a rešpektuje indície servera. Počas
celej životnosti klienta zachovajte jeho kontext autorizácie, aj keď nepoužívate
zdieľané úložisko. Ak chcete vypnúť ukladanie do vyrovnávacej pamäte, zadajte `cache=None` .

Klient ukladá do vyrovnávacej pamäte iba:

- prvú stránku **zo zoznamov** a `tools/list`, `prompts/list`, `resources/list`a tiež
  `resources/templates/list`. Stránky pokračovania s kurzorom sa vždy dostanú
  na server. Prázdny reťazec kurzora sa považuje za kurzor, nie za prvú
  stránku.
- `resources/read` výsledky, indexované podľa URI.

Volanie, v ktorom sa zadá `meta` sa vždy dostane na server a potom nahradí
položku vo vyrovnávacej pamäti.

### Nikdy neukladajte opakovaný pokus MRTR

Výmena [s viacerými kolami](../../03-GettingStarted/18-multi-round-trip/README.md)
odpovie na požiadavku pomocou `resultType: "input_required"`, potom klient zopakuje požiadavku
s `inputResponses` a `requestState`. Špecifikácia hovorí, že priebežné
výsledky s `resultType: "input_required"` nemožno ukladať do vyrovnávacej pamäte a neobsahujú žiadne indície
pre ukladanie do vyrovnávacej pamäte. Uvádza tiež, že výsledky vytvorené opakovaním požiadavky prostredníctvom
mechanizmu viackolových požiadaviek, teda požiadaviek obsahujúcich
`inputResponses` alebo `requestState`—**SA NESMÚ** ukladať do vyrovnávacej pamäte, pretože závisia od
vstupov, ktoré nie sú súčasťou kľúča vyrovnávacej pamäte.

`report://export` ukazuje prečo. Jeho konečný výsledok obsahuje `ttlMs: 30000` a
`cacheScope: "private"`, ale text závisí od formátu, ktorý si zvolil používateľ.
Ak by ho klient uložil iba pod URI, pri ďalšom čítaní by použil
predchádzajúcu odpoveď bez opätovného dopytovania.

Klient Python SDK toto pravidlo dodržiava za vás. Nikdy neukladá do vyrovnávacej pamäte výsledok
získaný prostredníctvom `input_required`a volanie, ktoré vopred vybavíte pomocou
`input_responses` alebo `request_state` sa vždy dostane na server bez
čítania ani zápisu do vyrovnávacej pamäte. Každé kolo sa počíta ako skutočná požiadavka: dve
čítania `report://export` sa dostanú na server štyrikrát.

### Výber režimu vyrovnávacej pamäte

Každé volanie, ktoré možno uložiť do vyrovnávacej pamäte, prijíma hodnotu `cache_mode`:

| `cache_mode` | Číta z vyrovnávacej pamäte? | Zapisuje do vyrovnávacej pamäte? | Kedy ho použiť |
| --- | --- | --- | --- |
| `"use"` (predvolený režim) | Áno | Áno | Bežné čítania. |
| `"refresh"` | Nie | Áno | Viete, že sa údaje zmenili, napríklad po vlastnom zápise. |
| `"bypass"` | Nie | Nie | Potrebujete jednorazovo čerstvú odpoveď bez zmeny obsahu vyrovnávacej pamäte. |

### Pri vyraďovaní položiek

TTL nie je jediným dôvodom, prečo položka zastará. Klient položky vyraďuje aj v týchto prípadoch:

- Prvá stránka zoznamu, keď kurzor pokračovania vráti `-32602`
  (`Invalid Params`). Špecifikácia hovorí, že ak sa kurzor stane
  neplatným, klient **BY MAL** zahodiť všetky stránky uložené vo vyrovnávacej pamäti a načítať ich znova
  od začiatku.
- Zoznam alebo zdroj pri prijatí zodpovedajúcej udalosti o zmene v
  `subscriptions/listen` prúde. Lekcia o
  [odberoch](../../03-GettingStarted/19-subscriptions/README.md)
  vysvetľuje samotný prúd.

### Zneplatnenie po oznámení o zmene

Špecifikácia hovorí, že keď sa prijme relevantné oznámenie, zatiaľ čo je odpoveď
uložená vo vyrovnávacej pamäti stále aktuálna, oznámenie **zneplatní** uloženú
odpoveď, ktorá sa má považovať za okamžite zastaranú. V `2026-07-28`, oznámenia o zmenách prichádzajú cez
prúd, takže ich dostávate iba `subscriptions/listen` vtedy, keď je otvorený blok
prúdu. `client.listen(...)` bloku je otvorený.

V Python SDK je toto zneplatnenie **automatické**. Nemusíte písať žiadny kód na
vyraďovanie položiek. Keď je prúd počúvania otvorený, klient vyradí zodpovedajúce
položky ešte predtým, ako vaša slučka prijme udalosť:

| Udalosť | Položky vyradené SDK |
| --- | --- |
| Zmena zoznamu nástrojov | Uložená `tools/list` prvá stránka. |
| Zmena zoznamu výziev | Uložená `prompts/list` prvá stránka. |
| Zmena zoznamu zdrojov | Uložené `resources/list` prvé stránky `resources/templates/list` a. Zmena zoznamu nevyraďuje `resources/read` položky. |
| Aktualizácia zdroja | Uložená `resources/read` položka iba pre danú URI. |

Po udalosti sa teda ďalšie čítanie dostane na server presne raz a
nasledujúce čítanie už opäť využije aktuálnu položku. Ak sa o zmene dozviete iným spôsobom,
napríklad prostredníctvom webhooku, pri ďalšom čítaní zadajte `cache_mode="refresh"` .

`build_server(bus=...)` pripojí obslužnú rutinu `subscriptions/listen` k
zbernici udalostí v pamäti, aby testy mohli zverejniť zmenu, kým je položka
stále aktuálna.

## Bezpečné zdieľanie úložiska vyrovnávacej pamäte

Brána alebo hostiteľ pre viacerých používateľov, ktorý zdieľa úložisko, musí oddeliť **kontexty
autorizácie**, a nielen používateľov. Ten istý subjekt môže mať rôzne rozsahy,
nájomníkov, poverenia alebo efektívne oprávnenia. Špecifikácia hovorí, že súkromné
vyrovnávacie pamäte **sa nesmú** zdieľať naprieč kontextmi autorizácie vrátane
rôznych prístupových tokenov.

Pomocná funkcia `AuthorizationContext` v [client.py](../../../../04-PracticalImplementation/caching/client.py) vytvorí oddiel
z údajov o vydavateľovi, subjekte, nájomníkovi, publiku, efektívnych rozsahoch, identite poverenia
a revízii politiky autorizácie. Pred vytvorením odtlačku polia zoradí,
takže poradie rozsahov oddiel nezmení.

Tento spustiteľný príklad konfigurácie používa **testovacie údaje**, a nie skutočnú
autentifikáciu. V aplikácii naplňte každé pole z dôveryhodného middleware na
autentifikáciu a autorizáciu po overení poverenia
a určení efektívnych oprávnení:

```python
from mcp.client.caching import CacheConfig, InMemoryResponseCacheStore
from client import AuthorizationContext

context = AuthorizationContext(
    issuer="https://issuer.example",
    subject="alice",
    tenant="team-a",
    audience="https://contoso.example/mcp",
    scopes=frozenset({"profile:read"}),
    credential_id="fixture-credential-1",
    policy_revision="fixture-policy-1",
)
store = InMemoryResponseCacheStore()
cache = CacheConfig(
    store=store,
    partition=context.cache_partition(),
    target_id="https://contoso.example/mcp",
)
```

- `partition` je povinné pri vlastnom úložisku. Nikdy nepoužívajte iba ID
  subjektu ani nedôverujte hodnote `clientInfo`, argumentu nástroja alebo neovereným nárokom tokenu pri
  výbere oddielu. Vytvorenie odtlačku polí neoveruje poverenia ani neudeľuje oprávnenia.
- `credential_id` je nepriehľadný identifikátor, ktorý dôveryhodný middleware priradí
  jednému overenému povereniu. Zmeňte ho pri obnovení tokenu, aj keď subjekt
  a rozsahy zostanú nezmenené. Do kľúčov vyrovnávacej pamäte ani do protokolov nevkladajte tokeny nositeľa.
- `policy_revision` sa mení pri zmene efektívnej autorizácie, napríklad pri
  odvolaní oprávnenia bez vydania nového tokenu. Tento príklad používa politiku
  založenú na rozsahoch; zahrňte aj ďalšie roly alebo nároky, od ktorých závisí vaša politika, alebo
  vypnite opätovné použitie vyrovnávacej pamäte, ak nedokážete spoľahlivo identifikovať rovnocenné kontexty.
- Vytvorte nového `Client` s novým oddielom vždy, keď sa zmení **ktorékoľvek** z týchto
  polí kontextu vrátane zmenšenia rozsahov pre ten istý subjekt.
  Po zmene autorizácie už starého klienta nepoužívajte.
- `target_id` identifikuje server. Pri vlastnom úložisku je povinný, keď
  server nie je URL, napríklad podproces stdio.

Pred vyhľadaním súkromných údajov v cache sa autentifikujte a autorizujte. TTL
nepredlžuje platnosť poverenia a `cacheScope` nenahrádza
riadenie prístupu pre jednotlivé zdroje. Text profilu a hodnoty kontextu v tomto laboratórnom cvičení sú
testovacie údaje; laboratórne cvičenie neimplementuje validátor tokenov ani službu oprávnení.

> [!WARNING]
> `share_public=True` poskytuje záznamy, ktoré server označil ako `"public"` každej
> oblasti, v ktorej je táto možnosť tiež povolená. Zapnite ju iba pre servery, ktorým dôverujete, že
> správne označujú svoje výsledky. Nesprávne označený súkromný výsledok by unikol
> medzi používateľov. Súkromné záznamy sa nikdy nezdieľajú bez ohľadu na toto nastavenie.

## Počítajte požiadavky, ktoré dorazia na server

Test cache, ktorý kontroluje iba stav klienta, môže prejsť, hoci klient stále
volá server alebo poskytuje údaje jedného volajúceho inému. Server v tomto laboratórnom cvičení
zaznamenáva každú požiadavku, ktorú prijmú jeho obslužné rutiny, ako `(method, cursor or
URI)` dvojice v `Counters.requests`. Port v TypeScripte uchováva rovnaký záznam
v `RequestLog`. Každý test kontroluje tento záznam a namiesto čakania na vypršanie TTL používa
testovacie hodiny.

| Scenár | Požiadavky doručené na server | Test v Pythone | Test v TypeScripte |
| --- | --- | --- | --- |
| Studené čítanie | 1 | `test_cold_warm_and_expired_reads_count_server_requests` | `cold, warm and expired reads count server requests` |
| Opakované čítanie v rámci TTL | o 0 viac | Rovnaký test | Rovnaký test |
| Čítanie po uplynutí platnosti | Pri nasledujúcom čítaní o 1 viac. Samotné uplynutie platnosti nič neodosiela. | Rovnaký test | Rovnaký test |
| Odlišné kurzory | 1 pre prvú stranu a potom 1 pri každom volaní pokračovania, aj pri opakovanom kurzore | `test_each_distinct_cursor_reaches_the_server` | `the first-page walk is cached and each explicit cursor reaches the server` |
| Prázdny kurzor `""` | 1, odoslaná ako kurzor. Neposkytne sa z nej prvá strana z cache. | Rovnaký test v Pythone a [test_pagination.py](../../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) | `an empty cursor reaches the server and a refresh restarts from the first page` |
| Zmena volajúceho v zdieľanom úložisku | 1 pre každý kontext autorizácie súkromného profilu, teda 2 pre dvoch volajúcich. Ani jeden volajúci nikdy neuvidí záznam toho druhého. | `test_caller_switch_never_serves_another_contexts_private_entry` | `a caller switch never serves another context's private entry` |
| Zoznam zdrojov sa zmenil, kým bol zoznam stále aktuálny | O 1 viac, iba raz. Ďalšie čítania sú opäť z cache a prečítané záznamy zostávajú uložené v cache. | `test_list_changed_invalidates_a_fresh_entry_once` | `a list change invalidates a fresh list entry once` |
| Zdroj bol aktualizovaný | O 1 viac, iba pre dané URI | `test_resource_updated_invalidates_only_that_uri` | `a resource update invalidates only that URI` |
| Výmena MRTR alebo opakovanie so seedovanými údajmi | Každé kolo, vždy: 2 na dokončené čítanie, 1 na každé opakovanie so seedovanými údajmi | `test_mrtr_results_and_seeded_retries_are_never_cached` | `MRTR rounds and seeded retries are never cached` |

Port v [TypeScripte](typescript/README.md) má niekoľko rozdielov, ktoré môžete
vidieť v počtoch. Jeho klient pri volaní bez kurzora prejde všetky strany
`listResources()` a uloží ich spojený zoznam do cache, takže studený zoznam odošle dve
požiadavky. Pri `-32602`nevymaže stránky z cache, preto ich laboratórne cvičenie obnovuje
samo. Jeho `readResource()` tiež ukladá do cache výsledok získaný cez
`input_required`, takže laboratórne cvičenie v TypeScripte vykonáva kolá MRTR mimo cache.

### Stabilitu prefixu promptu merajte samostatne

Zásah do cache katalógu ušetrí požiadavku MCP. Cache promptu poskytovateľa modelu
ušetrí niečo iné: opätovne použije prácu iba vtedy, keď je začiatok promptu
bit po bite rovnaký ako naposledy. Ide o dve rôzne čísla, preto ich
merajte samostatne.

[client.py](../../../../04-PracticalImplementation/caching/client.py) vykresľuje katalóg pre prompt modelu pomocou
`catalog_prompt_prefix()`. Zachováva poradie servera a vynecháva
všetko, čo sa mení pri každom načítaní. Počas piatich kôl modelu (studené, teplé, po uplynutí platnosti,
po zmene zoznamu a potom opäť teplé),
`test_prompt_prefix_stability_is_measured_separately_from_cache_hits`
zaznamenáva obe čísla:

| Meranie | Výsledok za päť kôl | Dôvod |
| --- | --- | --- |
| Miera zásahov do cache katalógu | 2 z 5 čítaní prvej strany | Obnovenie vynúti uplynutie platnosti aj zmena zoznamu. |
| Stabilný prefix promptu | 1 jedinečný prefix | Obsah katalógu sa nezmenil, takže obnovenie vykreslí rovnaké bajty. |
| Prefix s časovou pečiatkou načítania | 5 jedinečných prefixov | Jedna premenlivá hodnota znemožní opätovné použitie cache promptu, aj pri zásahu do cache. |

Nízka miera zásahov do cache katalógu nemusí znamenať stratu možnosti opätovného použitia cache promptu a
vysoká miera ju nezaručuje. Postup: vykresľujte text určený modelu iba z
obsahu katalógu v stabilnom poradí a z prefixu promptu vynechajte časové pečiatky a ID
požiadaviek. Ukladanie promptov do cache zabezpečuje poskytovateľ modelu,
nie MCP, a toto laboratórne cvičenie nevolá model ani nemeria cache poskytovateľa.

### Overte, že test izolácie dokáže zlyhať

Postup: po napísaní testu izolácie rozbite kód, ktorý test chráni, a
skontrolujte, či test zlyhá z očakávaného dôvodu. V súbore
[client.py](../../../../04-PracticalImplementation/caching/client.py)nastavte, aby `cache_partition()` vracalo rovnaký reťazec pre
každý kontext, a potom spustite:

```powershell
python -m pytest -q -p no:cacheprovider `
  ..\samples\python\tests\test_caching.py -k caller_switch
```

Bob teraz dostáva Alicin profil z cache a test zlyhá. Výstup
obsahuje:

```text
AssertionError: assert 'Profile for ... (response 1)' == 'Profile for bob (response 2)'
  - Profile for bob (response 2)
  + Profile for alice (response 1)
```

Vráťte zmenu späť a pred pokračovaním znova spustite test. Test, ktorý stále
prechádza s konštantnou oblasťou, nedokazuje, že sú volajúci od seba oddelení.

## Overenie správania

Testy [ukladania do cache](../../../../04-PracticalImplementation/samples/python/tests/test_caching.py) používajú skutočných klientov SDK
voči tomuto serveru. Namiesto čakania používajú testovacie hodiny. Overujú, že:
platí toto:

- Nápoveda zoznamu sa dodržiava až do presného uplynutia `ttlMs` , potom sa zoznam načíta znova.
- Strany pokračovania vždy dorazia na server a zastaraný kurzor vyradí prvú stranu z
  cache.
- `ttlMs: 0`, `refresh`, a `bypass` fungujú podľa opisu v tabuľke vyššie.
- V zdieľanom úložisku si druhý hlavný používateľ znova načíta súkromné výsledky. Keď je
  `share_public` povolené u oboch klientov, verejné výsledky sa opätovne použijú, ale
  súkromné nie.
- Rovnaký subjekt opätovne použije súkromný záznam iba pri rovnakom kontexte
  autorizácie. Zúženie rozsahu oprávnení, výmena poverenia, zmena revízie politiky
  alebo iný tenant vždy vynútia nové načítanie, aj keď je `share_public=True`.
- Studené, teplé a expirované čítania, odlišné kurzory, zmena volajúceho, zmena zoznamu,
  aktualizácia zdroja a kolá MRTR odosielajú presne taký počet požiadaviek, aký uvádza
  [tabuľka počtu požiadaviek](#count-the-requests-that-reach-the-server).
- Stabilita prefixu promptu sa meria oddelene od miery zásahov do cache katalógu:
  jeden prefix počas piatich kôl, hoci zásah do cache nastal iba v dvoch.
- Zdokumentovaný klient vypíše vyššie uvedený výstup.

Testy [stránkovania](../../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) overujú, že
prázdny kurzor a vynechaný kurzor sa spracúvajú odlišne.

V tomto adresári spustite sadu testov v Pythone:

```powershell
python -m pytest -q -p no:cacheprovider ..\samples\python\tests
```

Ak chcete spustiť rovnaké scenáre v TypeScripte, postupujte podľa
[portu v TypeScripte](typescript/README.md).

## Pokračujte v učení

**Otázka:** Server vráti hodnotu `ttlMs: 300000` na dobu `tools/list`. Má váš
klient volať server `tools/list` každých päť minút? Nie. TTL hovorí klientovi, ako
dlho zostáva jeho kópia aktuálna. Keď budete zoznam najbližšie potrebovať a kópia
už bude zastaraná, načítajte ho znova.

Ďalej sa v lekcii o
[odberoch](../../03-GettingStarted/19-subscriptions/README.md)dozviete, ako udalosti zmien nahrádzajú opakované dotazovanie, alebo sa
vráťte k [praktickej implementácii](../README.md).

## Pôvod zdrojov

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/client/caching.py`,
  `src/mcp/client/client.py`a `src/mcp/server/caching.py`.
- `@modelcontextprotocol/client@2.4.0` a `@modelcontextprotocol/server@2.4.0`
  pre [port v TypeScripte](typescript/README.md).
- [Špecifikácia ukladania do cache](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
  a [záznam zmien z 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
- [Špecifikácia stránkovania](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/pagination).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->