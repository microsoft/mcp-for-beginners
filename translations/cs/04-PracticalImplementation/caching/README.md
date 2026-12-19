# Ukládání katalogu do mezipaměti bez sdílení dat tenantů

Tato lekce vychází ze specifikace [MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Úroveň:** Pokročilá. **Odhadovaná doba:** 45–60 minut bez času na nastavení
a stahování. Použijte CPython `3.13.17` a oficiální `mcp` SDK `2.3.0`.

Než začnete, projděte si lekci o [stránkování](../pagination/README.md).
Využívá stejný princip katalogu i stejné příkazy.

Naučíte se, jak server sdělí klientům, jak dlouho zůstává výsledek aktuální a kdo ho může
znovu použít. Pak uvidíte, jak klient SDK obslouží opakovaná čtení z mezipaměti. Spustitelný
server [a](../../../../04-PracticalImplementation/caching/server.py) klient [používají oficiální SDK.](../../../../04-PracticalImplementation/caching/client.py) Port
pro TypeScript [provádí stejné scénáře pomocí](typescript/README.md) TypeScript SDK.
Cíle výuky

## Nastavit

- a `ttlMs` pro výsledek nebo je doplnit z nápovědy platné pro celý server. `cacheScope` Předvídat, která volání klienta dorazí na server a která budou obsloužena z mezipaměti,
- a dokázat to počítáním požadavků.
  Vybrat hodnoty
- pro jedno volání: `cache_mode` , nebo `use`, `refresh`Udržet soukromé výsledky v rámci jednoho autorizačního kontextu, i když je úložiště mezipaměti `bypass`.
- sdílené.
  Při příchodu oznámení o změně zneplatnit stále aktuální položku a nikdy neukládat do mezipaměti
- opakovaný požadavek s více cestami
  MRTR (k opakování.) Měřit stabilitu předpony promptu odděleně od míry zásahů do mezipaměti katalogu.
- Proč používat mezipaměť?

## Klient často opakovaně žádá o stejný seznam nebo prostředek: před každým

tahem modelu, po opětovném připojení nebo když uživatel otevře panel. Pokud se odpověď
nezměnila, každý požadavek zbytečně spotřebovává čas a kapacitu serveru. Specifikace
ukládání do mezipaměti
[SEP-2549](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
(umožňuje serveru připojit ke kompletnímu výsledku dvě nápovědy:) Pole

| Význam | Příklad v této lekci | Kolik milisekund může klient považovat výsledek za aktuální. |
| --- | --- | --- |
| `ttlMs` | znamená, že zastará okamžitě. `0` Seznam katalogu: | . Živý stav: `60000`. Položky katalogu: `0`. |
| `cacheScope` | `"public"` pokud výsledek neobsahuje data specifická pro uživatele, `"private"` pokud je obsahuje. | Profil: `public`. Servery `private`. |

musí **zahrnout tyto nápovědy do úplných výsledků z** , všech čtyř metod výpisu a
`server/discover`. Výsledek `resources/read`z
`input_required` výměny s více cestami
[nelze ukládat do mezipaměti.](../../03-GettingStarted/18-multi-round-trip/README.md)
TTL není interval dotazování

### Považujte

za datum minimální trvanlivosti, ne za budík. Klient kontroluje `ttlMs` aktuálnost, když data potřebuje, a znovu je načte pouze tehdy, pokud je kopie zastaralá.
Specifikace uvádí, že klienti
BY NEMĚLI **považovat TTL za interval dotazování** spouštějící automatické opětovné načítání na pozadí. Implementace, které se přesto rozhodnou
dotazovat opakovaně,
MUSÍ **používat náhodné rozestupy a exponenciální prodlevy.** Test se studenou, zahřátou a expirovanou mezipamětí to ověřuje: když položka vyprší,

počet požadavků se nezmění, dokud váš kód položku znovu nepřečte.
Spuštění kompletního příkladu

## V tomto adresáři použijte Python

Klient spustí server jako podproces, několikrát načte některé prostředky `3.13.17`:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r ..\samples\python\requirements-test.txt
python client.py
python -m pytest -q ..\samples\python\tests
```

a vypíše přijaté odpovědi. Každá odpověď serveru obsahuje číslo, které se
zvyšuje při každém čtení doručeném serveru. Opakované číslo znamená, že
klient obsloužil čtení ze své mezipaměti:
Skutečný výstup je rozdělen do více odsazených řádků. Čtěte ho takto:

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

Druhé čtení položky je zásah do mezipaměti, takže opakuje odpověď 1.

- Živý stav má
- , takže obě čtení dorazí na server. `ttlMs: 0`Třetí čtení profilu používá
- . Načte odpověď 5 `cache_mode="refresh"`a uloží ji, takže čtvrté čtení znovu použije odpověď 5.
  Pokud PowerShell blokuje aktivaci, spusťte

místo `.\.venv\Scripts\python.exe` pro každý příkaz.
Porozumění serveru `python` Soubor server.py

## používá nízkoúrovňové SDK

[a nastavuje nápovědy dvěma](../../../../04-PracticalImplementation/caching/server.py) způsoby: `Server` Nápověda pro celý server
vyplní obě pole na každé

- **stránce. Specifikace vyžaduje, aby.** `cache_hints={"resources/list": CacheHint(ttl_ms=60000, scope="public")}`
  každá stránka jednoho seznamu používala stejné `resources/list` , a nápověda pro celý server
  to zajišťuje. `cacheScope`Hodnoty pro jednotlivé výsledky
  Obslužná rutina
- **vrací.** a `resources/read` u každé `ttl_ms` , protože každá URI vyžaduje
  `cache_scope` jiné hodnoty. Pole nastavené obslužnou rutinou má vždy přednost před nápovědou `ReadResourceResult`pro celý server.
  Prostředek
  Důvod

| Pro všechny stejné a mění se jen zřídka. | `ttlMs` | `cacheScope` | Obsah závisí na tom, kdo se ptá. |
| --- | --- | --- | --- |
| `catalog://items/001`–`003` | `300000` | `public` | Mění se při každém čtení. |
| `account://profile` | `30000` | `private` | Nejprve vyžaduje formát prostřednictvím výměny s více cestami. Klient jej nikdy neukládá do mezipaměti, bez ohledu na nápovědy. |
| `status://live` | `0` | `private` | Vrací těchto šest prostředků po třech, takže druhá |
| `report://export` | `30000` | `private` | stránka má kurzor |

`resources/list` . Text profilu a sestavy pojmenovává
volajícího, který `catalog-v1:3`obdrží. Tento argument zastupuje
identitu, kterou určí váš middleware ověřování; ve výchozím nastavení jde o „ `build_server(caller=...)` přihlášeného uživatele“.
Zvolte
pouze tehdy, když výsledek neobsahuje nic specifického pro volajícího.

Sdílená brána nebo proxy může poskytnout veřejný výsledek libovolnému uživateli, i když `public` byl původní požadavek ověřen.
Porozumění klientovi
SDK

## ve výchozím nastavení ukládá do mezipaměti.

používá `Client` soukromé úložiště v paměti pro daného klienta a respektuje nápovědy serveru. Zachovejte `Client(server, mode="2026-07-28")` jeho autorizační kontext po celou dobu životnosti klienta, i když nepoužíváte
sdílené úložiště. Předejte
pro vypnutí ukládání do mezipaměti.
Klient ukládá do mezipaměti pouze: `cache=None` První stránku

seznamu

- , a **. Stránky s pokračováním a kurzorem vždy dorazí na** server. Prázdný řetězec jako kurzor se považuje za kurzor, nikoli za první `tools/list`, `prompts/list`, `resources/list`stránku.
  `resources/templates/list`výsledky, indexované podle URI.
  Volání s předaným
  vždy dorazí na server a pak nahradí položku
- `resources/read` v mezipaměti.

Nikdy neukládejte opakování MRTR do mezipaměti `meta` Výměna
s více cestami

### odpovídá na požadavek pomocí

, poté klient opakuje požadavek [s](../../03-GettingStarted/18-multi-round-trip/README.md)
a `resultType: "input_required"`. Specifikace uvádí, že průběžné
výsledky s `inputResponses` nelze ukládat do mezipaměti a neobsahují žádné `requestState`nápovědy pro ukládání do mezipaměti. Uvádí také, že výsledky vytvořené opakováním
požadavku prostřednictvím mechanismu požadavků s více cestami, tedy požadavků obsahujících `resultType: "input_required"` nebo
SE NESMÍ
ukládat do mezipaměti, protože závisí na
`inputResponses` vstupech, které nejsou součástí klíče mezipaměti. `requestState`—**Ukazuje proč. Jeho konečný výsledek obsahuje** a
, ale text závisí na formátu zvoleném uživatelem.

`report://export` Pokud by jej klient uložil pod samotnou URI, při dalším čtení by znovu použil `ttlMs: 30000` předchozí odpověď, aniž by se znovu dotázal.
`cacheScope: "private"`Klient Python SDK toto pravidlo dodržuje za vás. Nikdy neukládá výsledek
získaný prostřednictvím
, a volání, kterému předáte

nebo
, vždy dorazí na server, aniž by `input_required`četlo z mezipaměti nebo do ní zapisovalo. Každé opakování se počítá jako skutečný požadavek: dvě
`input_responses` čtení `request_state` dorazí na server čtyřikrát.
Výběr režimu mezipaměti
Každé volání, jehož výsledek lze uložit do mezipaměti, přijímá parametr `report://export` Čte z mezipaměti?

### Zapisuje do mezipaměti?

Použijte, když `cache_mode`:

| `cache_mode` | výchozí | Ano | Ano |
| --- | --- | --- | --- |
| `"use"` (Jde o běžné čtení.) | Ne | Ano | Víte, že se data změnila, například po vlastním zápisu. |
| `"refresh"` | Ne | Ne | Potřebujete jednorázovou aktuální odpověď, aniž byste narušili mezipaměť. |
| `"bypass"` | Při vyřazení položek | TTL není jediný způsob, jak položka zastará. Klient také vyřazuje: | První stránku seznamu, když pokračovací kurzor vrátí |

### . Specifikace uvádí, že pokud se kurzor stane

neplatným, klient

- BY MĚL `-32602`
  (`Invalid Params`)zahodit všechny stránky z mezipaměti a načíst je znovu
  od začátku. **Seznam nebo prostředek při přijetí odpovídající události změny v** proudu. Lekce o
  odběrech
- ukazuje samotný proud.
  `subscriptions/listen` Zneplatnění při oznámení změny
  [Specifikace uvádí, že pokud je přijato relevantní oznámení, zatímco je odpověď z mezipaměti](../../03-GettingStarted/19-subscriptions/README.md)
  stále aktuální, oznámení

### zneplatní

odpověď v mezipaměti a měla by být považována za okamžitě zastaralou. V
, oznámení o změnách přicházejí prostřednictvím **proudu, takže je dostáváte pouze** tehdy, když je blok
otevřen. `2026-07-28`V Python SDK je toto zneplatnění
automatické `subscriptions/listen` . Nemusíte psát žádný kód pro
vyřazování. Dokud je proud naslouchání otevřený, klient vyřadí odpovídající `client.listen(...)` položky dříve, než vaše smyčka obdrží událost:

Událost **Položky vyřazované SDK**. Změna seznamu nástrojů
Uložená
první stránka.

| Změna seznamu promptů | Uložená |
| --- | --- |
| první stránka. | Změna seznamu prostředků `tools/list` Uložené |
| první stránky. Změna seznamu nevyřazuje | položky. `prompts/list` Aktualizace prostředku |
| Uložená | položka pouze pro danou URI. `resources/list` Následující čtení po události tedy dorazí na server právě jednou a další `resources/templates/list` čtení už bude opět z mezipaměti. Pokud se o změně dozvíte jiným způsobem, `resources/read` například prostřednictvím webhooku, předejte při dalším čtení sami |
| . | Připojí obslužnou rutinu `resources/read` k |

sběrnici událostí v paměti, takže testy mohou zveřejnit změnu, zatímco je položka
stále aktuální.
Bezpečné sdílení úložiště mezipaměti `cache_mode="refresh"` Brána nebo hostitel pro více uživatelů, který sdílí úložiště, musí oddělit

`build_server(bus=...)` autorizační `subscriptions/listen` kontexty,
nejen uživatele. Tentýž subjekt může mít různé rozsahy oprávnění,
tenanty, přihlašovací údaje nebo efektivní oprávnění. Specifikace uvádí, že soukromé

## mezipaměti

se nesmějí **sdílet napříč autorizačními kontexty, a to ani při použití
různých přístupových tokenů.**, Pomocná funkce
v souboru
client.py **vytváří oddíl** z údajů o vystaviteli, subjektu, tenantovi, cílové skupině, efektivních rozsazích oprávnění, identitě přihlašovacích údajů a revizi autorizačních zásad. Před výpočtem hashe pole seřadí,
takže pořadí rozsahů oprávnění oddíl nemění.

Tento spustitelný příklad konfigurace používá `AuthorizationContext` testovací přípravky, [nikoli skutečné](../../../../04-PracticalImplementation/caching/client.py) ověřování. V aplikaci naplňte každé pole z důvěryhodného middleware
ověřování a autorizace poté, co ověří přihlašovací údaj
a určí efektivní oprávnění:
Je povinné při použití vlastního úložiště. Nikdy nepoužívejte pouze ID

subjektu a nespoléhejte na **, argument nástroje ani neověřené nároky tokenu při jeho výběru.**, Hashování polí neověřuje přihlašovací údaje ani neuděluje oprávnění.
je neprůhledný identifikátor přiřazený důvěryhodným middlewarem k
jednomu ověřenému přihlašovacímu údaji. Změňte jej při obměně tokenu, i když se subjekt
ani rozsahy oprávnění nezměnily. Nedávejte nosné tokeny do klíčů mezipaměti ani do protokolů.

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

- `partition` se změní, když se změní efektivní autorizace, například při odvolání
  oprávnění bez vydání nového tokenu. Tento příklad používá zásady založené na rozsazích oprávnění; zahrňte všechny další role nebo nároky, na kterých vaše zásady závisejí, nebo `clientInfo`opětovné použití mezipaměti zakažte, pokud nedokážete spolehlivě určit ekvivalentní kontexty.
  Vytvořte nový
- `credential_id` s novým oddílem vždy, když
  se změní kterékoli
  z těchto
- `policy_revision` polí kontextu, včetně zúžení rozsahů oprávnění pro tentýž subjekt.
  Po změně autorizace starého klienta znovu nepoužívejte.
  Připojí obslužnou rutinu
  k
- sběrnici událostí v paměti, takže testy mohou zveřejnit změnu, zatímco je položka `Client` stále aktuální. **Tento spustitelný příklad konfigurace používá** testovací přípravky,
  nikoli skutečné
  ověřování.
- `target_id` identifikuje server. U vlastního úložiště je povinné, když
  server není URL, například když jde o podproces stdio.

Před vyhledáním soukromých dat v mezipaměti proveďte ověření a autorizaci. TTL
neprodlužuje platnost přihlašovacích údajů a `cacheScope` nenahrazuje
řízení přístupu pro jednotlivé prostředky. Text profilu a hodnoty kontextu v tomto cvičení jsou
testovací data; cvičení neimplementuje validátor tokenů ani službu oprávnění.

> [!WARNING]
> `share_public=True` zpřístupňuje záznamy, které server označil `"public"` každému
> oddílu, který tuto možnost také povolí. Povolte ji pouze u serverů, kterým důvěřujete, že
> své výsledky správně označují. Chybně označený soukromý výsledek by unikl
> mezi uživateli. Soukromé záznamy se nikdy nesdílejí, bez ohledu na toto nastavení.

## Počítání požadavků, které dorazí na server

Test mezipaměti, který kontroluje pouze stav klienta, může projít, přestože klient stále
volá server nebo zpřístupňuje data jednoho volajícího jinému. Server v tomto cvičení
zaznamenává každý požadavek přijatý obslužnými rutinami jako `(method, cursor or
URI)` dvojice v `Counters.requests`. Port TypeScript uchovává stejný záznam
v `RequestLog`. Každý test ověřuje tento záznam a používá testovací hodiny
místo čekání na vypršení TTL.

| Scénář | Požadavky doručené na server | Test v Pythonu | Test v TypeScriptu |
| --- | --- | --- | --- |
| Načtení bez záznamu v mezipaměti | 1 | `test_cold_warm_and_expired_reads_count_server_requests` | `cold, warm and expired reads count server requests` |
| Opakované načtení v rámci TTL | o 0 více | Stejný test | Stejný test |
| Načtení po vypršení platnosti | Při dalším načtení o 1 více. Samotné vypršení platnosti nic neodesílá. | Stejný test | Stejný test |
| Různé kurzory | 1 pro první stránku a poté 1 pro každé pokračování, a to i při opakovaném kurzoru | `test_each_distinct_cursor_reaches_the_server` | `the first-page walk is cached and each explicit cursor reaches the server` |
| Prázdný kurzor `""` | 1, odeslaný jako kurzor. Nezpřístupní se první stránka z mezipaměti. | Stejný test v Pythonu a [test_pagination.py](../../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) | `an empty cursor reaches the server and a refresh restarts from the first page` |
| Přepnutí volajícího ve sdíleném úložišti | 1 pro každý autorizační kontext soukromého profilu, tedy 2 pro dva volající. Žádný z nich nikdy neuvidí záznam toho druhého. | `test_caller_switch_never_serves_another_contexts_private_entry` | `a caller switch never serves another context's private entry` |
| Seznam prostředků se změní, dokud je seznam čerstvý | O 1 více, jednou. Další načtení pak opět využijí mezipaměť a načtené záznamy v ní zůstanou. | `test_list_changed_invalidates_a_fresh_entry_once` | `a list change invalidates a fresh list entry once` |
| Prostředek byl aktualizován | O 1 více, pouze pro dané URI | `test_resource_updated_invalidates_only_that_uri` | `a resource update invalidates only that URI` |
| Výměna MRTR nebo opakovaný pokus se seedu | Každé kolo, pokaždé: 2 na každé dokončené načtení, 1 na každý opakovaný pokus se seedem | `test_mrtr_results_and_seeded_retries_are_never_cached` | `MRTR rounds and seeded retries are never cached` |

Port [TypeScriptu](typescript/README.md) má několik rozdílů, které můžete
vidět v počtech. Jeho klient při volání bez kurzoru prochází všechny stránky
`listResources()` a ukládá do mezipaměti jejich sloučený seznam, takže první načtení seznamu odešle dva
požadavky. Při `-32602`neodstraňuje stránky z mezipaměti,
proto je toto cvičení obnovuje samo. Také `readResource()` ukládá do mezipaměti výsledek získaný přes
`input_required`a proto cvičení v TypeScriptu provádí kola MRTR mimo mezipaměť.

### Stabilitu prefixu promptu měřte samostatně

Zásah do mezipaměti katalogu ušetří požadavek MCP. Mezipaměť promptu poskytovatele modelu
šetří něco jiného: znovu použije výpočty pouze tehdy, když je začátek promptu
naprosto stejný jako minule, až na úroveň bajtů. Jde o dvě odlišné hodnoty, proto
je měřte samostatně.

[client.py](../../../../04-PracticalImplementation/caching/client.py) vykresluje katalog pro prompt modelu pomocí
`catalog_prompt_prefix()`. Zachovává pořadí serveru a vynechává
vše, co se při každém načtení mění. Během pěti tahů modelu (bez mezipaměti, s mezipamětí, po vypršení platnosti,
po změně seznamu a poté znovu s mezipamětí),
`test_prompt_prefix_stability_is_measured_separately_from_cache_hits`
zaznamenává obě hodnoty:

| Měřená hodnota | Výsledek za pět tahů | Proč |
| --- | --- | --- |
| Míra zásahů do mezipaměti katalogu | 2 z 5 načtení první stránky | Vypršení platnosti i změna seznamu vynutí nové načtení. |
| Stabilní prefix promptu | 1 jedinečný prefix | Obsah katalogu se nezměnil, takže nové vykreslení vytvoří stejné bajty. |
| Prefix s časovým razítkem načtení | 5 jedinečných prefixů | Jediná proměnlivá hodnota znemožní opětovné použití mezipaměti promptu, i při zásahu do mezipaměti. |

Nízká míra zásahů do mezipaměti katalogu nemusí znamenat, že přijdete o možnost opětovného použití mezipaměti promptu, a
vysoká míra zásahů ji nezaručuje. Cvičení: vykreslujte text určený modelu pouze z
obsahu katalogu, ve stabilním pořadí, a časová razítka a ID požadavků ponechte
mimo prefix promptu. Mezipaměť promptu patří poskytovateli modelu,
nikoli MCP, a toto cvičení nevolá model ani neměří mezipaměť poskytovatele.

### Ověřte, že test izolace dokáže selhat

Cvičení: po napsání testu izolace porušte kód, který test chrání, a
ověřte, že test selže z očekávaného důvodu. V souboru
[client.py](../../../../04-PracticalImplementation/caching/client.py)změňte `cache_partition()` tak, aby vracelo stejný řetězec pro
každý kontext, a poté spusťte:

```powershell
python -m pytest -q -p no:cacheprovider `
  ..\samples\python\tests\test_caching.py -k caller_switch
```

Bob nyní dostane profil Alice z mezipaměti a test selže. Výstup
obsahuje:

```text
AssertionError: assert 'Profile for ... (response 1)' == 'Profile for bob (response 2)'
  - Profile for bob (response 2)
  + Profile for alice (response 1)
```

Změnu vraťte zpět a před pokračováním spusťte test znovu. Test, který stále
prochází při konstantním oddílu, nedokazuje, že jsou volající od sebe odděleni.

## Ověření chování

Testy [mezipaměti](../../../../04-PracticalImplementation/samples/python/tests/test_caching.py) spouštějí skutečné klienty SDK
proti tomuto serveru. Místo čekání používají testovací hodiny. Ověřují, že:
platí následující:

- Nápověda seznamu se dodržuje až do okamžiku, kdy uplyne přesně `ttlMs` , a poté se seznam načte znovu.
- Stránky pokračování vždy dorazí na server a zastaralý kurzor odstraní z mezipaměti
  první stránku.
- `ttlMs: 0`, `refresh`a `bypass` fungují podle výše uvedené tabulky.
- Ve sdíleném úložišti druhý principál znovu načte soukromé výsledky. Pokud je
  `share_public` povoleno u obou klientů, veřejné výsledky se znovu použijí, ale
  soukromé nikoli.
- Tentýž subjekt znovu použije soukromý záznam pouze se stejným autorizačním
  kontextem. Omezený rozsah oprávnění, obměněné přihlašovací údaje, změněná revize zásad
  nebo jiný tenant vždy vynutí nové načtení, i když je povoleno `share_public=True`.
- Načtení bez záznamu v mezipaměti, opakované načtení, načtení po vypršení platnosti, různé kurzory, přepnutí volajícího, změna seznamu, aktualizace prostředku a kola MRTR odešlou přesně tolik požadavků, kolik uvádí
  tabulka počtu požadavků
  [tabulka počtu požadavků](#count-the-requests-that-reach-the-server).
- Stabilita prefixu promptu se měří odděleně od míry zásahů do mezipaměti
  katalogu: jeden prefix během pěti tahů, přičemž pouze dva z nich zasáhnou mezipaměť.
- Dokumentovaný klient vytiskne výše uvedený výstup.

Testy [stránkování](../../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) ověřují, že
prázdný kurzor a vynechaný kurzor se zpracovávají odděleně.

Z tohoto adresáře spusťte sadu testů v Pythonu:

```powershell
python -m pytest -q -p no:cacheprovider ..\samples\python\tests
```

Pokud chcete stejné scénáře spustit v TypeScriptu, postupujte podle návodu pro
[port TypeScriptu](typescript/README.md).

## Pokračujte ve studiu

**Kontrola:** Server vrací `ttlMs: 300000` pro dobu `tools/list`. Má váš
klient volat `tools/list` každých pět minut? Ne. TTL říká klientovi, jak dlouho
zůstane jeho kopie aktuální. Až seznam budete příště potřebovat, načtěte ho znovu, pokud je jeho
kopie zastaralá.

Dále se naučte, jak události změn nahrazují dotazování v lekci o
[odběrech](../../03-GettingStarted/19-subscriptions/README.md), nebo se
vraťte k [praktické implementaci](../README.md).

## Původ zdrojů

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/client/caching.py`,
  `src/mcp/client/client.py`a `src/mcp/server/caching.py`.
- `@modelcontextprotocol/client@2.4.0` a `@modelcontextprotocol/server@2.4.0`
  pro [port TypeScriptu](typescript/README.md).
- [Specifikace ukládání do mezipaměti](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
  a [seznam změn z 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
- [Specifikace stránkování](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/pagination).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->