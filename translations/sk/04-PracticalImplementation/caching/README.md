# Uložte katalóg do vyrovnávacej pamäte bez zdieľania údajov nájomcu

Táto lekcia sa vzťahuje na [špecifikáciu MCP z 28. 7. 2026](https://modelcontextprotocol.io/specification/2026-07-28).

**Úroveň:** Stredne pokročilá. **Odhadovaný čas:** 45 – 60 minút bez času na prípravu
a sťahovanie. Použite CPython `3.13.17` a oficiálny `mcp` SDK `2.3.0`.

Skôr než začnete, absolvujte [lekciu o stránkovaní](../pagination/README.md).
Používa rovnaký koncept katalógu a rovnaké príkazy.

Naučte sa, ako server informuje klientov o tom, ako dlho zostáva výsledok aktuálny a kto ho môže
opätovne použiť. Potom sledujte, ako klient SDK obsluhuje opakované čítania z vyrovnávacej pamäte. Spustiteľné
server [a](../../../../04-PracticalImplementation/caching/server.py) klient [používajú oficiálne SDK.](../../../../04-PracticalImplementation/caching/client.py) port
v TypeScripte [spúšťa rovnaké scenáre pomocou](typescript/README.md) SDK pre TypeScript.
Ciele vzdelávania

## Ciele vzdelávania

- Nastavte `ttlMs` a `cacheScope` pre výsledok alebo ich doplňte z predvolených hodnôt servera.
- Predvídajte, ktoré volania klienta sa dostanú na server a ktoré obslúži vyrovnávacia pamäť,
  a dokážte to počítaním požiadaviek.
- Vyberajte `cache_mode` hodnoty pre jedno volanie: `use`, `refresh`alebo `bypass`.
- Pri zdieľanom úložisku vyrovnávacej pamäte uchovávajte súkromné výsledky v rámci jedného kontextu autorizácie.
  zdieľané.
- Po prijatí oznámenia o zmene zneplatnite stále aktuálnu položku a nikdy neukladajte do vyrovnávacej pamäte
  opakovanie s viacerými spiatočnými cestami (MRTR) požiadavky.
- Stabilitu prefixu výzvy merajte oddelene od miery zásahov do vyrovnávacej pamäte katalógu.

## Prečo používať vyrovnávaciu pamäť?

Klient často žiada ten istý zoznam alebo zdroj opakovane: pred každým
ťahom modelu, po opätovnom pripojení alebo keď používateľ otvorí panel. Ak sa odpoveď
nezmenila, každá požiadavka plytvá časom aj kapacitou servera. Špecifikácia
[ukladania do vyrovnávacej pamäte](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
(SEP-2549) umožňuje serveru pripojiť ku kompletnému výsledku dve upozornenia:

| Pole | Význam | Príklad v tejto lekcii |
| --- | --- | --- |
| `ttlMs` | Počet milisekúnd, počas ktorých môže klient považovať výsledok za aktuálny. `0` znamená, že je okamžite neaktuálny. | Zoznam katalógu: `60000`. Aktuálny stav: `0`. |
| `cacheScope` | `"public"` ak výsledok neobsahuje údaje špecifické pre používateľa, `"private"` ak ich obsahuje. | Položky katalógu: `public`. Profil: `private`. |

Servery **MUSIA** uvádzať tieto upozornenia pri kompletných výsledkoch z
`server/discover`, štyroch metód zoznamu a `resources/read`. Výsledok
`input_required` z
[výmeny s viacerými spiatočnými cestami](../../03-GettingStarted/18-multi-round-trip/README.md)
nemožno uložiť do vyrovnávacej pamäte.

### TTL nie je interval zisťovania zmien

Považujte `ttlMs` za dátum spotreby, nie za budík. Klient kontroluje
aktuálnosť, keď potrebuje údaje, a načíta ich znova len vtedy, ak je kópia neaktuálna.
Špecifikácia uvádza, že klienti **BY NEMALI** považovať TTL za interval zisťovania zmien
spúšťajúci automatické opätovné načítanie na pozadí. Implementácie, ktoré sa predsa len rozhodnú
pravidelne načítavať **MUSIA** použiť náhodný rozptyl a exponenciálne oneskorenie.

Test stavu pred načítaním, po načítaní a po vypršaní overuje toto správanie: keď platnosť položky vyprší,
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

Klient spustí server ako podproces, viac než raz načíta niektoré zdroje
a vypíše získané údaje. Každá odpoveď servera obsahuje číslo, ktoré sa
zvyšuje pri každom čítaní, ktoré sa dostane na server. Opakované číslo znamená, že
klient obslúžil čítanie z vyrovnávacej pamäte:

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

- Druhé načítanie položky je zásah do vyrovnávacej pamäte, takže opakuje odpoveď 1.
- Aktuálny stav má `ttlMs: 0`, takže obe čítania sa dostanú na server.
- Tretie načítanie profilu používa `cache_mode="refresh"`. Načíta odpoveď 5
  a uloží ju, takže štvrté čítanie znova použije odpoveď 5.

Ak PowerShell blokuje aktiváciu, spustite `.\.venv\Scripts\python.exe` namiesto
pre každý príkaz. `python` na každom príkaze.

## Porozumenie serveru

[server.py](../../../../04-PracticalImplementation/caching/server.py) používa nízkoúrovňové SDK `Server` a nastavuje upozornenia dvoma
spôsobmi:

- **Predvolené upozornenia servera.** `cache_hints={"resources/list": CacheHint(ttl_ms=60000, scope="public")}`
  doplnia obe polia na každej `resources/list` stránke. Špecifikácia vyžaduje, aby
  každá stránka jedného zoznamu používala rovnakú hodnotu `cacheScope`, a predvolené upozornenie servera
  to zabezpečuje.
- **Hodnoty pre jednotlivé výsledky.** Obslužná rutina `resources/read` vracia `ttl_ms` a
  `cache_scope` pri každom `ReadResourceResult`, pretože každé URI potrebuje
  iné hodnoty. Pole, ktoré nastaví obslužná rutina, má vždy prednosť pred predvoleným
  upozornením servera.

| Zdroj | `ttlMs` | `cacheScope` | Prečo |
| --- | --- | --- | --- |
| `catalog://items/001`–`003` | `300000` | `public` | Rovnaký pre všetkých a mení sa len zriedka. |
| `account://profile` | `30000` | `private` | Obsah závisí od toho, kto oň žiada. |
| `status://live` | `0` | `private` | Mení sa pri každom načítaní. |
| `report://export` | `30000` | `private` | Najprv vyžiada formát prostredníctvom výmeny s viacerými spiatočnými cestami. Klient ho nikdy neukladá do vyrovnávacej pamäte bez ohľadu na nastavené upozornenia. |

`resources/list` vracia týchto šesť zdrojov po troch, takže druhá
stránka má kurzor `catalog-v1:3`. Text profilu a správy uvádza
volajúceho, ktorý `build_server(caller=...)` dostáva výsledok. Tento argument zastupuje
identitu určenú vaším autentifikačným sprostredkovateľským softvérom; predvolená hodnota je „
prihlásený používateľ“.

Vyberte `public` iba vtedy, keď výsledok neobsahuje nič špecifické pre volajúceho.
Zdieľaná brána alebo proxy môže poskytnúť verejný výsledok ktorémukoľvek používateľovi, aj keď
bola pôvodná požiadavka autentifikovaná.

## Porozumenie klientovi

SDK `Client` ukladá údaje do vyrovnávacej pamäte predvolene. `Client(server, mode="2026-07-28")` Používa
súkromné úložisko v pamäti pre daného klienta a rešpektuje upozornenia servera. Udržujte
kontext autorizácie nemenný počas celej životnosti klienta, aj keď nepoužívate
zdieľané úložisko. Ak chcete vypnúť ukladanie do vyrovnávacej pamäte, zadajte `cache=None` .

Klient ukladá do vyrovnávacej pamäte iba:

- Prvú **stránku** zo zoznamu `tools/list`, `prompts/list`, `resources/list`a
  `resources/templates/list`. Stránky pokračovania s kurzorom sa vždy načítajú zo
  servera. Prázdny reťazec ako kurzor sa považuje za kurzor, nie za prvú
  stránku.
- `resources/read` výsledky, indexované podľa URI.

Volanie, ktoré odovzdá `meta` , sa vždy dostane na server a potom nahradí
položku vo vyrovnávacej pamäti.

### Nikdy neukladajte do vyrovnávacej pamäte opakovanie MRTR

Výmena [s viacerými spiatočnými cestami](../../03-GettingStarted/18-multi-round-trip/README.md)
odpovedá na požiadavku pomocou `resultType: "input_required"`, potom klient zopakuje požiadavku
s `inputResponses` a `requestState`. Špecifikácia uvádza, že priebežné
výsledky s `resultType: "input_required"` nemožno ukladať do vyrovnávacej pamäte a neobsahujú upozornenia na ukladanie.
Uvádza tiež, že výsledky vytvorené opakovaním požiadavky prostredníctvom
mechanizmu požiadaviek s viacerými spiatočnými cestami, teda požiadaviek obsahujúcich
`inputResponses` alebo `requestState`—**SA NESMÚ** ukladať do vyrovnávacej pamäte, pretože závisia od
vstupov, ktoré nie sú súčasťou kľúča vyrovnávacej pamäte.

`report://export` ukazuje prečo. Jeho konečný výsledok obsahuje `ttlMs: 30000` a
`cacheScope: "private"`, no text závisí od formátu, ktorý si používateľ vybral.
Ak by ho klient uložil iba pod URI, pri ďalšom čítaní by znova použil
predchádzajúcu odpoveď bez opätovného dotazu.

Klient Python SDK toto pravidlo dodržiava za vás. Nikdy neukladá do vyrovnávacej pamäte výsledok
získaný prostredníctvom `input_required`, a volanie, ktorému zadáte
`input_responses` alebo `request_state` , vždy sa dostane na server bez
čítania ani zápisu do vyrovnávacej pamäte. Každé kolo sa počíta ako skutočná požiadavka: dve
čítania `report://export` sa dostanú na server štyrikrát.

### Výber režimu vyrovnávacej pamäte

Každé volanie, ktoré možno uložiť do vyrovnávacej pamäte, prijíma `cache_mode`:

| `cache_mode` | Číta z vyrovnávacej pamäte? | Zapisuje do vyrovnávacej pamäte? | Kedy použiť |
| --- | --- | --- | --- |
| `"use"` (predvolené) | Áno | Áno | Bežné čítania. |
| `"refresh"` | Nie | Áno | Viete, že sa údaje zmenili, napríklad po vlastnom zápise. |
| `"bypass"` | Nie | Nie | Potrebujete jednorazovú aktuálnu odpoveď bez zmeny vyrovnávacej pamäte. |

### Pri vyraďovaní položiek

TTL nie je jediný dôvod, prečo položka prestane byť aktuálna. Klient vyraďuje aj:

- Prvú stránku zoznamu, keď kurzor pokračovania vráti `-32602`
  (`Invalid Params`). Špecifikácia uvádza, že ak sa kurzor stane
  neplatným, klient **BY MAL** zahodiť všetky stránky uložené vo vyrovnávacej pamäti a načítať ich znova
  od začiatku.
- Zoznam alebo zdroj, keď na
  `subscriptions/listen` prúde príde zodpovedajúca udalosť zmeny. Lekcia o
  [odoberaní zmien](../../03-GettingStarted/19-subscriptions/README.md)
  vysvetľuje samotný prúd.

### Zneplatnenie pri oznámení o zmene

Špecifikácia uvádza, že keď sa prijme relevantné oznámenie a uložená odpoveď
je stále aktuálna, oznámenie **zneplatní** uloženú
odpoveď, ktorá sa má považovať za okamžite neaktuálnu. V `2026-07-28`, oznámenia o zmene
prichádzajú cez `subscriptions/listen` prúd, takže ich dostávate len
vtedy, keď je otvorený blok `client.listen(...)` .

V Python SDK je toto zneplatnenie **automatické**. Nemusíte písať žiadny kód na
vyraďovanie položiek. Kým je otvorený prúd na počúvanie, klient vyraďuje zodpovedajúce
položky ešte predtým, než vaša slučka prijme udalosť:

| Udalosť | Položky vyradené SDK |
| --- | --- |
| Zoznam nástrojov sa zmenil | Uložená `tools/list` prvá stránka. |
| Zoznam výziev sa zmenil | Uložená `prompts/list` prvá stránka. |
| Zoznam zdrojov sa zmenil | Uložené `resources/list` prvé stránky `resources/templates/list` a. Zmena zoznamu nevyraďuje položky `resources/read` . |
| Zdroj sa aktualizoval | Uložená `resources/read` položka iba pre dané URI. |

Nasledujúce čítanie po udalosti sa teda dostane na server presne raz a
čítanie po ňom opäť použije aktuálnu položku. Ak sa o zmene dozviete iným spôsobom,
napríklad prostredníctvom webhooku, pri ďalšom čítaní zadajte `cache_mode="refresh"` sami.

`build_server(bus=...)` pripojí obslužnú `subscriptions/listen` rutinu k zbernici udalostí
v pamäti, aby testy mohli zverejniť zmenu, kým je položka stále aktuálna.
v pamäti.

## Bezpečné zdieľanie úložiska vyrovnávacej pamäte

Brána alebo hostiteľ s viacerými používateľmi, ktorý zdieľa úložisko, musí oddeliť **kontexty
autorizácie,**, nielen používateľov. Rovnaký subjekt môže mať rôzne rozsahy oprávnení,
nájomcov, poverenia alebo efektívne oprávnenia. Špecifikácia uvádza, že súkromné
vyrovnávacie pamäte **sa nesmú** zdieľať medzi kontextmi autorizácie vrátane
rôznych prístupových tokenov.

Pomocná funkcia `AuthorizationContext` v [client.py](../../../../04-PracticalImplementation/caching/client.py) vytvára oddiel
z vydavateľa, subjektu, nájomcu, publika, efektívnych rozsahov oprávnení, identity
poverenia a revízie politiky autorizácie. Pred hašovaním
polí zoradí rozsahy oprávnení, takže ich poradie nemení oddiel.

Tento spustiteľný príklad konfigurácie používa **testovacie údaje,**, nie skutočné
autentifikačné údaje. V aplikácii vyplňte všetky polia na základe dôveryhodného
autentifikačného a autorizačného sprostredkovateľského softvéru po overení poverenia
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
  hlavnej identity ani nedôverujte hodnote `clientInfo`, argumentu nástroja ani neovereným tvrdeniam tokenu pri
  jej výbere. Hašovanie polí neoveruje poverenia ani neudeľuje oprávnenia.
- `credential_id` je nepriehľadný identifikátor, ktorý dôveryhodný sprostredkovateľský softvér priradí
  jednému overenému povereniu. Zmeňte ho pri obnovení tokenu, aj keď subjekt
  a rozsahy oprávnení zostali nezmenené. Nevkladajte nosné tokeny do kľúčov vyrovnávacej pamäte ani do protokolov.
- `policy_revision` sa mení pri zmene efektívnej autorizácie, napríklad pri
  odvolaní oprávnenia bez vydania nového tokenu. Tento príklad používa politiku
  založenú na rozsahoch oprávnení; zahrňte aj ďalšie roly alebo tvrdenia, od ktorých
  závisí vaša politika, alebo vypnite opätovné použitie z vyrovnávacej pamäte, ak nedokážete spoľahlivo určiť zhodné kontexty.
- Vytvorte nového `Client` s novým oddielom vždy, keď sa zmení **ktorékoľvek** z týchto
  polí kontextu vrátane zníženia rozsahov oprávnení pre rovnaký subjekt.
  Po zmene autorizácie už starého klienta nepoužívajte znova.
- `target_id` identifikuje server. Je povinný pri vlastnom úložisku, keď
  server nie je URL adresa, napríklad pri podprocese stdio.

Pred vyhľadaním súkromných údajov vo vyrovnávacej pamäti vykonajte autentifikáciu a autorizáciu. TTL
nepredlžuje platnosť poverenia a `cacheScope` nenahrádza
riadenie prístupu ku každej zdrojovej položke. Text profilu a kontextové hodnoty v tomto laboratórnom cvičení sú
testovacie údaje; cvičenie neimplementuje validátor tokenov ani službu oprávnení.

> [!WARNING]
> `share_public=True` poskytuje položky, ktoré server označil ako `"public"` každému
> oddielu, v ktorom je táto možnosť tiež povolená. Povoľte ju iba pre servery, ktorým dôverujete, že
> správne označujú svoje výsledky. Nesprávne označený súkromný výsledok by unikol
> medzi používateľov. Súkromné položky sa nikdy nezdieľajú bez ohľadu na toto nastavenie.

## Počítajte požiadavky, ktoré dorazia na server

Test vyrovnávacej pamäte, ktorý kontroluje iba stav klienta, môže prejsť, hoci klient stále
volá server alebo poskytuje údaje jedného volajúceho inému. Server v tomto cvičení
zaznamenáva každú požiadavku prijatú obslužnými funkciami ako `(method, cursor or
URI)` dvojice v `Counters.requests`. Port TypeScript uchováva rovnaký záznam
v `RequestLog`. Každý test overuje tento záznam a používa testovacie hodiny
namiesto čakania na uplynutie TTL.

| Scenár | Požiadavky, ktoré dorazia na server | Test v Pythone | Test v TypeScripte |
| --- | --- | --- | --- |
| Načítanie bez záznamu vo vyrovnávacej pamäti | 1 | `test_cold_warm_and_expired_reads_count_server_requests` | `cold, warm and expired reads count server requests` |
| Opätovné načítanie v rámci TTL | o 0 viac | Rovnaký test | Rovnaký test |
| Načítanie po uplynutí platnosti | o 1 viac pri ďalšom načítaní. Samotné uplynutie platnosti nič neodosiela. | Rovnaký test | Rovnaký test |
| Rôzne kurzory | 1 pre prvú stránku a potom 1 pre každé pokračovanie, aj pri opakovanom kurzore | `test_each_distinct_cursor_reaches_the_server` | `the first-page walk is cached and each explicit cursor reaches the server` |
| Prázdny kurzor `""` | 1, odoslaná ako kurzor. Namiesto toho sa neposkytne prvá stránka z vyrovnávacej pamäte. | Rovnaký test v Pythone, aj [test_pagination.py](../../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) | `an empty cursor reaches the server and a refresh restarts from the first page` |
| Prepnutie volajúceho v zdieľanom úložisku | 1 pre každý kontext autorizácie súkromného profilu, teda 2 pre dvoch volajúcich. Ani jeden volajúci nikdy neuvidí položku toho druhého. | `test_caller_switch_never_serves_another_contexts_private_entry` | `a caller switch never serves another context's private entry` |
| Zoznam zdrojov sa zmenil, kým bol zoznam ešte aktuálny | o 1 viac, iba raz. Neskoršie načítania opäť pochádzajú z vyrovnávacej pamäte a načítané položky v nej zostávajú. | `test_list_changed_invalidates_a_fresh_entry_once` | `a list change invalidates a fresh list entry once` |
| Zdroj aktualizovaný | o 1 viac, iba pre daný URI | `test_resource_updated_invalidates_only_that_uri` | `a resource update invalidates only that URI` |
| Výmena MRTR alebo opakovaný pokus so začiatočnými údajmi | Každé kolo, zakaždým: 2 na dokončené načítanie, 1 na každý opakovaný pokus so začiatočnými údajmi | `test_mrtr_results_and_seeded_retries_are_never_cached` | `MRTR rounds and seeded retries are never cached` |

Port [TypeScript](typescript/README.md) má niekoľko rozdielov, ktoré si môžete
všimnúť v počtoch. Jeho klient pri volaní bez kurzora prejde všetky stránky
`listResources()` a uloží spojený zoznam do vyrovnávacej pamäte, takže načítanie zoznamu za studena odošle dve
požiadavky. Neodstraňuje stránky z vyrovnávacej pamäte pri `-32602`, takže ich cvičenie obnovuje
samo. Jeho `readResource()` tiež ukladá do vyrovnávacej pamäte výsledok získaný cez
`input_required`, takže cvičenie v TypeScripte spúšťa kolá MRTR mimo vyrovnávacej pamäte.

### Stabilitu prefixu promptu merajte samostatne

Zásah do vyrovnávacej pamäte katalógu ušetrí požiadavku MCP. Vyrovnávacia pamäť promptov poskytovateľa modelu
šetrí niečo iné: opakovane využije spracovanie iba vtedy, keď začiatok promptu je
úplne rovnaký bajt po bajte ako naposledy. Ide o dve rôzne čísla, preto
ich merajte samostatne.

[client.py](../../../../04-PracticalImplementation/caching/client.py) vykresľuje katalóg pre prompt modelu pomocou
`catalog_prompt_prefix()`. Zachováva poradie servera a vynecháva
všetko, čo sa mení pri každom načítaní. Počas piatich ťahov modelu (za studena, teplý, po uplynutí platnosti,
po zmene zoznamu a potom opäť teplý),
`test_prompt_prefix_stability_is_measured_separately_from_cache_hits`
zaznamenáva obe čísla:

| Meranie | Výsledok za päť ťahov | Prečo |
| --- | --- | --- |
| Miera zásahov do vyrovnávacej pamäte katalógu | 2 z 5 načítaní prvej stránky | Uplynutie platnosti aj zmena zoznamu si vynútia nové načítanie. |
| Stabilný prefix promptu | 1 jedinečný prefix | Obsah katalógu sa nezmenil, takže nové vykreslenie vytvorí rovnaké bajty. |
| Prefix s časovou značkou načítania | 5 jedinečných prefixov | Jediná premenlivá hodnota naruší opätovné použitie vyrovnávacej pamäte promptov, aj pri zásahu do vyrovnávacej pamäte. |

Nízka miera zásahov do vyrovnávacej pamäte katalógu nemusí znamenať stratu možnosti opätovne použiť vyrovnávaciu pamäť promptov a
vysoká miera zásahov to nezaručuje. Postup: vykresľujte text určený modelu iba z
obsahu katalógu v stabilnom poradí a z prefixu promptu vynechajte časové značky a ID
požiadaviek. Ukladanie promptov do vyrovnávacej pamäte zabezpečuje poskytovateľ modelu,
nie MCP, a toto cvičenie nevolá model ani nemeria vyrovnávaciu pamäť poskytovateľa.

### Overte, že test izolácie dokáže zlyhať

Postup: po napísaní testu izolácie narušte kód, ktorý test chráni, a
overte, či test zlyhá z očakávaného dôvodu. V súbore
[client.py](../../../../04-PracticalImplementation/caching/client.py), nastavte, aby `cache_partition()` vracal rovnaký reťazec pre
každý kontext, a potom spustite:

```powershell
python -m pytest -q -p no:cacheprovider `
  ..\samples\python\tests\test_caching.py -k caller_switch
```

Bob teraz dostane Alicin profil z vyrovnávacej pamäte a test zlyhá. Výstup
obsahuje:

```text
AssertionError: assert 'Profile for ... (response 1)' == 'Profile for bob (response 2)'
  - Profile for bob (response 2)
  + Profile for alice (response 1)
```

Vráťte zmenu späť a pred pokračovaním znova spustite test. Test, ktorý stále
prechádza pri konštantnom oddiele, nedokazuje, že volajúci sú od seba oddelení.

## Overenie správania

Testy [ukladania do vyrovnávacej pamäte](../../../../04-PracticalImplementation/samples/python/tests/test_caching.py) spúšťajú skutočných klientov SDK
proti tomuto serveru. Namiesto čakania používajú testovacie hodiny. Overujú, že:
platí, že:

- Nápoveda zoznamu sa rešpektuje až do uplynutia presného času `ttlMs` , potom sa zoznam načíta znova.
- Stránky pokračovania vždy dorazia na server a zastaraný kurzor spôsobí odstránenie prvej stránky z
  vyrovnávacej pamäte.
- `ttlMs: 0`, `refresh`, a `bypass` sa správajú podľa opisu v tabuľke vyššie.
- V zdieľanom úložisku druhý subjekt znova načíta súkromné výsledky. Keď je
  `share_public` povolené u oboch klientov, verejné výsledky sa opätovne použijú, ale
  súkromné nie.
- Ten istý subjekt opätovne použije súkromnú položku iba s rovnakým kontextom
  autorizácie. Zúženie rozsahu oprávnení, výmena poverenia, zmena revízie politiky
  alebo iný tenant vždy vynútia nové načítanie, aj keď je povolené `share_public=True`.
- Načítania za studena, teplé načítania aj načítania po uplynutí platnosti, rôzne kurzory, prepnutie volajúceho, zmena zoznamu, aktualizácia zdroja a kolá MRTR odosielajú presne tie požiadavky, ktoré uvádza
  tabuľka počtu požiadaviek
  [tabuľka počtu požiadaviek](#count-the-requests-that-reach-the-server).
- Stabilita prefixu promptu sa meria oddelene od miery zásahov do vyrovnávacej pamäte katalógu:
  jeden prefix počas piatich ťahov, pričom iba dva z nich zasiahnu vyrovnávaciu pamäť.
- Zdokumentovaný klient vypíše výstup uvedený vyššie.

Testy [stránkovania](../../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) overujú, že
prázdny kurzor a vynechaný kurzor sa spracúvajú odlišne.

Z tohto adresára spustite testovaciu sadu v Pythone:

```powershell
python -m pytest -q -p no:cacheprovider ..\samples\python\tests
```

Ak chcete spustiť rovnaké scenáre v TypeScripte, postupujte podľa pokynov pre
[port TypeScript](typescript/README.md).

## Pokračujte v učení

**Otázka:** Server vráti `ttlMs: 300000` na `tools/list`. Mal by váš
klient volať server `tools/list` každých päť minút? Nie. TTL určuje, ako
dlho zostane jeho kópia aktuálna. Zoznam načítajte znova, keď ho budete nabudúce potrebovať a
kópia už bude zastaraná.

Ďalej sa naučte, ako udalosti zmien nahrádzajú opakované dotazovanie v lekcii o
[predplatných](../../03-GettingStarted/19-subscriptions/README.md), alebo
sa [vráťte k praktickej implementácii](../README.md).

## Pôvod zdrojov

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/client/caching.py`,
  `src/mcp/client/client.py`, a `src/mcp/server/caching.py`.
- `@modelcontextprotocol/client@2.4.0` a `@modelcontextprotocol/server@2.4.0`
  pre [port TypeScript](typescript/README.md).
- [Špecifikácia ukladania do vyrovnávacej pamäte](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
  a [zoznam zmien z 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
- [Špecifikácia stránkovania](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/pagination).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->