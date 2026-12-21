# Memorați un catalog fără a partaja datele unui locatar

Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nivel:** Intermediar. **Durată estimată:** 45–60 de minute, fără timpul de configurare
și descărcări. Folosiți CPython `3.13.17` și oficialul `mcp` SDK `2.3.0`.

Înainte de a începe, parcurgeți lecția despre [paginare](../pagination/README.md).
Aceasta folosește aceeași idee de catalog și aceleași comenzi.

Aflați cum îi comunică un server clienților cât timp rămâne actual un rezultat și cine îl poate
reutiliza. Apoi vedeți clientul SDK furnizând citiri repetate din memoria cache. Codul
executabil pentru [server](../../../../04-PracticalImplementation/caching/server.py) și [client](../../../../04-PracticalImplementation/caching/client.py) folosește SDK-ul oficial.
O versiune [în TypeScript](typescript/README.md) rulează aceleași scenarii cu
SDK-ul TypeScript.

## Obiective de învățare

- Setați `ttlMs` și `cacheScope` pentru un rezultat sau completați-le dintr-un indiciu la nivel de server.
- Anticipați ce apeluri ale clientului ajung la server și care sunt servite din cache,
  apoi demonstrați acest lucru numărând cererile.
- Alegeți valori pentru `cache_mode` pentru un singur apel: `use`, `refresh`, sau `bypass`.
- Păstrați rezultatele private în cadrul unui singur context de autorizare atunci când un depozit de cache este
  partajat.
- Invalidați o intrare încă actuală când sosește o notificare de modificare și nu memorați niciodată în cache
  o reîncercare cu (mai multe călătorii dus-întors (MRTR)) .
- Măsurați separat stabilitatea prefixului promptului și rata de accesări reușite în cache-ul catalogului.

## De ce să folosiți cache-ul?

Un client solicită adesea aceeași listă sau resursă de multe ori: înainte de fiecare
tură a modelului, după reconectare sau când un utilizator deschide un panou. Dacă răspunsul
nu s-a schimbat, fiecare cerere irosește timp și capacitatea serverului. Specificația
[pentru memorarea în cache](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
(SEP-2549) permite serverului să atașeze două indicii unui rezultat complet:

| Câmp | Semnificație | Exemplu din această lecție |
| --- | --- | --- |
| `ttlMs` | Numărul de milisecunde în care clientul poate considera rezultatul actual. `0` înseamnă că devine imediat perimat. | Listă de catalog: `60000`. Stare live: `0`. |
| `cacheScope` | `"public"` dacă rezultatul nu conține date specifice utilizatorului, `"private"` dacă le conține. | Elemente de catalog: `public`. Profil: `private`. |

Serverele **TREBUIE** să includă aceste indicii în rezultatele complete provenite de la
`server/discover`, cele patru metode de listare și `resources/read`. Un rezultat de tip
`input_required` provenit dintr-un schimb cu
[mai multe călătorii dus-întors](../../03-GettingStarted/18-multi-round-trip/README.md)
nu poate fi memorat în cache.

### Un TTL nu este un interval de interogare

Gândiți-vă la `ttlMs` ca la o dată de expirare, nu ca la o alarmă. Clientul verifică
dacă datele sunt actuale când are nevoie de ele și le preia din nou doar dacă copia este perimată.
Specificația spune că clienții **NU AR TREBUI** să trateze TTL-ul ca pe un interval de interogare
care declanșează reîmprospătări automate în fundal. Implementările care aleg totuși
să interogheze periodic **TREBUIE** să aplice variații aleatorii și o retragere exponențială.

Testul cu cache rece, cald și expirat verifică acest lucru: când expiră o intrare, numărul de
cereri nu se schimbă până când codul dumneavoastră nu citește din nou intrarea.

## Rulați exemplul complet

Din acest director, folosiți Python `3.13.17`:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r ..\samples\python\requirements-test.txt
python client.py
python -m pytest -q ..\samples\python\tests
```

Clientul pornește serverul ca subproces, citește unele resurse de mai multe
ori și afișează rezultatele. Fiecare răspuns al serverului conține un număr care
crește la fiecare citire ce ajunge la server. Un număr repetat înseamnă că
clientul a servit citirea din cache:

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

Rezultatul real este indentat pe mai multe linii. Interpretați-l astfel:

- A doua citire a elementului este o accesare din cache, deci repetă răspunsul 1.
- Starea live are `ttlMs: 0`, așadar ambele citiri ajung la server.
- A treia citire a profilului folosește `cache_mode="refresh"`. Preia răspunsul 5
  și îl stochează, astfel încât a patra citire reutilizează răspunsul 5.

Dacă PowerShell blochează activarea, rulați `.\.venv\Scripts\python.exe` în locul
pentru fiecare comandă. `python` pentru fiecare comandă.

## Înțelegerea serverului

[server.py](../../../../04-PracticalImplementation/caching/server.py) folosește SDK-ul de nivel inferior `Server` și setează indicii în două
moduri:

- **Indiciu la nivel de server.** `cache_hints={"resources/list": CacheHint(ttl_ms=60000, scope="public")}`
  completează ambele câmpuri pentru fiecare `resources/list` pagină. Specificația impune ca
  fiecare pagină a unei liste să folosească aceeași `cacheScope`, iar un indiciu la nivel de server
  asigură acest lucru.
- **Valori pentru fiecare rezultat.** Handlerul `resources/read` returnează `ttl_ms` și
  `cache_scope` pentru fiecare `ReadResourceResult`, deoarece fiecare URI necesită
  valori diferite. Un câmp setat de handler are întotdeauna prioritate față de un
  indiciu la nivel de server.

| Resursă | `ttlMs` | `cacheScope` | Motiv |
| --- | --- | --- | --- |
| `catalog://items/001`–`003` | `300000` | `public` | Aceeași pentru toată lumea și se modifică rar. |
| `account://profile` | `30000` | `private` | Conținutul depinde de cine solicită. |
| `status://live` | `0` | `private` | Se modifică la fiecare citire. |
| `report://export` | `30000` | `private` | Solicită un format printr-un schimb cu mai multe călătorii dus-întors. Clientul nu îl memorează niciodată în cache, indiferent ce indică valorile. |

`resources/list` returnează aceste șase resurse câte trei, așadar a doua
pagină are cursorul `catalog-v1:3`. Profilul și textul raportului indică
apelantul care `build_server(caller=...)` primește rezultatul. Argumentul reprezintă
identitatea pe care o stabilește middleware-ul de autentificare; valoarea implicită este „utilizatorul
autentificat”.

Alegeți `public` doar atunci când rezultatul nu conține nimic specific apelantului.
Un gateway sau un proxy partajat poate furniza unui utilizator un rezultat public, chiar dacă
cererea inițială a fost autentificată.

## Înțelegerea clientului

SDK-ul `Client` folosește cache-ul în mod implicit. `Client(server, mode="2026-07-28")` utilizează un
depozit privat, în memorie, pentru acel client și respectă indicii serverului. Păstrați
contextul său de autorizare fix pe toată durata de viață a clientului, chiar și fără un
depozit partajat. Transmiteți `cache=None` pentru a dezactiva memorarea în cache.

Clientul memorează în cache doar:

- Prima **pagină** a `tools/list`, `prompts/list`, `resources/list`, și
  `resources/templates/list`. Paginile următoare cu cursor ajung întotdeauna
  la server. Un cursor șir gol este considerat cursor, nu prima
  pagină.
- `resources/read` rezultate, indexate după URI.

Un apel care transmite `meta` ajunge întotdeauna la server, apoi înlocuiește intrarea
din cache.

### Nu memorați niciodată în cache o reîncercare MRTR

Un schimb cu [mai multe călătorii dus-întors](../../03-GettingStarted/18-multi-round-trip/README.md)
răspunde unei cereri cu `resultType: "input_required"`, apoi clientul reîncearcă
cu `inputResponses` și `requestState`. Specificația spune că rezultatele intermediare
cu `resultType: "input_required"` nu pot fi memorate în cache și nu conțin indicii de
memorare în cache. Mai spune că rezultatele produse prin reîncercarea unei cereri prin
mecanismul de cereri cu mai multe călătorii dus-întors — adică cereri care conțin
`inputResponses` sau `requestState`—**NU TREBUIE** memorate în cache, deoarece depind de
intrări care nu fac parte din cheia cache-ului.

`report://export` arată de ce. Rezultatul final conține `ttlMs: 30000` și
`cacheScope: "private"`, dar textul depinde de formatul ales de utilizator.
Dacă clientul l-ar memora în cache doar după URI, următoarea citire ar reutiliza
răspunsul anterior fără să solicite din nou.

Clientul SDK Python respectă regula în locul dumneavoastră. Nu memorează niciodată în cache un rezultat
obținut prin `input_required`, iar un apel inițializat cu
`input_responses` sau `request_state` ajunge întotdeauna la server fără să
citească din cache sau să scrie în acesta. Fiecare rundă contează ca o cerere reală: două
citiri ale `report://export` ajung la server de patru ori.

### Alegeți un mod de cache

Fiecare apel care poate fi memorat în cache acceptă un `cache_mode`:

| `cache_mode` | Citește din cache? | Scrie în cache? | Folosiți-l când |
| --- | --- | --- | --- |
| `"use"` (implicit) | Da | Da | Pentru citiri obișnuite. |
| `"refresh"` | Nu | Da | Știți că datele s-au modificat, de exemplu după propria scriere. |
| `"bypass"` | Nu | Nu | Aveți nevoie de un răspuns proaspăt, o singură dată, fără a afecta cache-ul. |

### Când sunt eliminate intrări

TTL-ul nu este singurul motiv pentru care o intrare devine perimată. Clientul elimină și:

- Prima pagină a unei liste când un cursor de continuare returnează `-32602`
  (`Invalid Params`). Specificația spune că, dacă un cursor devine
  nevalid, clientul **AR TREBUI** să elimine toate paginile memorate în cache și să le preia din nou
  de la început.
- O listă sau o resursă când sosește un eveniment de modificare corespunzător pe un
  `subscriptions/listen` flux. Lecția despre
  [abonamente](../../03-GettingStarted/19-subscriptions/README.md)
  prezintă fluxul în sine.

### Invalidați la primirea unei notificări de modificare

Specificația spune că, atunci când se primește o notificare relevantă cât timp un
răspuns din cache este încă actual, notificarea **invalidează** răspunsul din cache, iar acesta trebuie considerat imediat perimat. În
, notificările de modificare `2026-07-28`sosesc pe un
flux, așadar le primiți doar `subscriptions/listen` cât timp este deschis un bloc
. `client.listen(...)` În SDK-ul Python, această invalidare este

automată **.**. Nu scrieți cod pentru
eliminarea intrărilor. Cât timp este deschis un flux de ascultare, clientul elimină intrările corespunzătoare
înainte ca bucla dumneavoastră să primească evenimentul:

| Eveniment | Intrări eliminate de SDK |
| --- | --- |
| Lista de instrumente s-a modificat | Prima `tools/list` pagină din cache. |
| Lista de prompturi s-a modificat | Prima `prompts/list` pagină din cache. |
| Lista de resurse s-a modificat | Paginile din cache `resources/list` și `resources/templates/list` . O modificare a listei nu elimină `resources/read` intrările. |
| Resursa a fost actualizată | Intrarea din cache `resources/read` doar pentru acel URI. |

Așadar, următoarea citire după eveniment ajunge la server exact o dată, iar
citirea de după aceasta este din nou una din cache. Dacă aflați despre o modificare prin altă metodă,
cum ar fi un webhook, transmiteți `cache_mode="refresh"` la următoarea citire.

`build_server(bus=...)` conectează un `subscriptions/listen` handler la o
magistrală de evenimente în memorie, astfel încât testele să poată publica o modificare cât timp o intrare
este încă actuală.

## Partajați în siguranță un depozit de cache

Un gateway sau o gazdă multiutilizator care partajează un depozit trebuie să separe **contextele
de autorizare**, și nu doar utilizatorii. Același subiect poate avea domenii de aplicare,
locatari, acreditări sau permisiuni efective diferite. Specificația spune că memoriile cache private
nu **trebuie** partajate între contexte de autorizare, inclusiv între
jetoane de acces diferite.

Funcția auxiliară `AuthorizationContext` din [client.py](../../../../04-PracticalImplementation/caching/client.py) creează o partiție
din emitent, subiect, locatar, audiență, domeniile de aplicare efective, identitatea acreditării
și revizia politicii de autorizare. Sortează domeniile înainte de a calcula hash-ul
câmpurilor, astfel încât ordinea domeniilor să nu schimbe partiția.

Acest exemplu de configurare executabil folosește **date de test**, și nu
autentificare reală. Într-o aplicație, completați fiecare câmp din middleware-ul de autentificare
și autorizare de încredere, după ce acesta validează acreditarea
și stabilește permisiunile efective:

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

- `partition` este obligatoriu cu un depozit personalizat. Nu folosiți niciodată doar
  ID-ul principalului și nu vă bazați pe `clientInfo`, pe un argument al unui instrument sau pe revendicări neverificate ale unui token pentru a
  alege valoarea. Calcularea hash-ului câmpurilor nu validează acreditările și nu acordă permisiuni.
- `credential_id` este un identificator opac atribuit de middleware-ul de încredere
  unei singure acreditări validate. Schimbați-l la rotirea tokenului, chiar dacă subiectul
  și domeniile de aplicare nu s-au schimbat. Nu includeți tokenuri bearer în cheile cache-ului sau în jurnale.
- `policy_revision` se modifică atunci când se schimbă autorizarea efectivă, de exemplu prin
  revocarea unei permisiuni fără un token nou. Acest exemplu folosește o politică bazată pe domenii de aplicare; includeți orice alte roluri sau revendicări de care depinde
  politica dumneavoastră sau
  dezactivați reutilizarea cache-ului dacă nu puteți identifica în mod fiabil contexte echivalente.
- Creați o nouă instanță `Client` cu noua partiție ori de câte ori se modifică **oricare** dintre aceste
  câmpuri de context, inclusiv reducerea domeniilor de aplicare pentru același subiect.
  Nu reutilizați clientul vechi după o modificare a autorizării.
- `target_id` identifică serverul. Este necesar cu un magazin personalizat atunci când
  serverul nu este un URL, de exemplu un subproces stdio.

Autentificați și autorizați înainte de a căuta date private în cache. Un TTL
nu prelungește valabilitatea unei acreditări și `cacheScope` nu înlocuiește
controalele de acces per resursă. Textul profilului și valorile de context din acest laborator sunt
date de test; laboratorul nu implementează un validator de tokenuri sau un serviciu de permisiuni.

> [!WARNING]
> `share_public=True` oferă intrările pe care serverul le-a marcat `"public"` fiecărei
> partiții care activează și această opțiune. Activați-o numai pentru serverele în care aveți încredere că
> își etichetează corect rezultatele. Un rezultat privat etichetat greșit s-ar scurge
> între utilizatori. Intrările private nu sunt niciodată partajate, indiferent de această setare.

## Numărați solicitările care ajung la server

Un test al cache-ului care inspectează doar starea clientului poate trece chiar dacă clientul continuă să
apeleze serverul sau dacă oferă unui apelant datele altuia. Serverul laboratorului
înregistrează fiecare solicitare primită de handler-ele sale, ca `(method, cursor or
URI)` perechi în `Counters.requests`. Portarea TypeScript păstrează aceeași înregistrare
în `RequestLog`. Fiecare test verifică această înregistrare și folosește un ceas de test
în loc să aștepte expirarea unui TTL.

| Scenariu | Solicitări care ajung la server | Test Python | Test TypeScript |
| --- | --- | --- | --- |
| Citire la rece | 1 | `test_cold_warm_and_expired_reads_count_server_requests` | `cold, warm and expired reads count server requests` |
| Citire din cache în intervalul TTL-ului | încă 0 | Același test | Același test |
| Citire după expirare | Încă 1 la următoarea citire. Expirarea, de una singură, nu trimite nimic. | Același test | Același test |
| Cursoare distincte | 1 pentru prima pagină, apoi 1 pentru fiecare apel de continuare, chiar și pentru un cursor repetat | `test_each_distinct_cursor_reaches_the_server` | `the first-page walk is cached and each explicit cursor reaches the server` |
| Cursor gol `""` | 1, trimisă ca cursor. Nu este oferită prima pagină din cache. | Același test Python și [test_pagination.py](../../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) | `an empty cursor reaches the server and a refresh restarts from the first page` |
| Schimbarea apelantului pe un magazin partajat | 1 per context de autorizare pentru profilul privat, deci 2 pentru doi apelanți. Niciunul dintre apelanți nu vede vreodată intrarea celuilalt. | `test_caller_switch_never_serves_another_contexts_private_entry` | `a caller switch never serves another context's private entry` |
| Lista de resurse s-a modificat cât timp lista era încă proaspătă | Încă 1, o singură dată. Citirile ulterioare sunt din nou din cache, iar intrările citite rămân în cache. | `test_list_changed_invalidates_a_fresh_entry_once` | `a list change invalidates a fresh list entry once` |
| Resursă actualizată | Încă 1, numai pentru acel URI | `test_resource_updated_invalidates_only_that_uri` | `a resource update invalidates only that URI` |
| Schimb MRTR sau reîncercare cu stare inițială | La fiecare rundă, de fiecare dată: 2 pentru fiecare citire încheiată, 1 pentru fiecare reîncercare cu stare inițială | `test_mrtr_results_and_seeded_retries_are_never_cached` | `MRTR rounds and seeded retries are never cached` |

Portarea [TypeScript](typescript/README.md) are câteva diferențe vizibile
în numărători. Clientul parcurge fiecare pagină la un apel fără cursor și memorează în cache lista combinată, așa că o listă citită la rece trimite două
`listResources()` solicitări aici. Nu evacuează paginile din cache la
așa că laboratorul le reîmprospătează `-32602`el însuși. De asemenea,
memorează în cache și un rezultat obținut prin `readResource()` așa că laboratorul TypeScript execută rundele MRTR în afara cache-ului.
`input_required`Măsurați separat stabilitatea prefixului promptului

### O accesare a catalogului din cache economisește o solicitare MCP. Cache-ul de prompt al unui furnizor de modele

economisește altceva: reutilizează lucrul numai când începutul promptului este
identic octet cu octet cu cel de data trecută. Acestea sunt două valori diferite, așa că
măsurați-le separat.
client.py

[redă catalogul pentru promptul unui model cu](../../../../04-PracticalImplementation/caching/client.py) . Păstrează ordinea serverului și omite
`catalog_prompt_prefix()`tot ce se modifică la fiecare preluare. Pe parcursul a cinci runde cu modelul
la rece, din cache, după expirare, (după modificarea listei, apoi din nou din cache
înregistrează ambele valori:),
`test_prompt_prefix_stability_is_measured_separately_from_cache_hits`
Măsurătoare

| Rezultat în cinci runde | Motiv | Rata accesărilor catalogului din cache |
| --- | --- | --- |
| 2 din 5 citiri ale primei pagini | Atât expirarea, cât și modificarea listei impun o nouă preluare. | Prefix de prompt stabil |
| 1 prefix distinct | Conținutul catalogului nu s-a modificat, așa că o nouă preluare redă aceiași octeți. | Prefix cu marcaj temporal al preluării |
| 5 prefixe distincte | O singură valoare volatilă împiedică reutilizarea cache-ului de prompt, chiar și când accesarea este din cache. | O rată scăzută a accesărilor catalogului din cache nu trebuie neapărat să vă împiedice să reutilizați cache-ul de prompt, iar o |

rată ridicată nu garantează acest lucru. Exercițiu: redați textul destinat modelului numai din
conținutul catalogului, într-o ordine stabilă, și excludeți marcajele temporale și ID-urile solicitărilor
din prefixul promptului. Memorarea în cache a prompturilor ține de furnizorul modelului,
nu de MCP, iar acest laborator nu apelează un model și nu măsoară cache-ul unui furnizor.
Dovediți că testul de izolare poate eșua

### Exercițiu: după ce scrieți un test de izolare, modificați codul pe care îl protejează și

verificați dacă testul eșuează din motivul așteptat. În
client.py
[, faceți ca](../../../../04-PracticalImplementation/caching/client.py)să returneze același șir pentru `cache_partition()` fiecare context, apoi rulați:
Bob primește acum profilul din cache al lui Alice, iar testul eșuează. Rezultatul

```powershell
python -m pytest -q -p no:cacheprovider `
  ..\samples\python\tests\test_caching.py -k caller_switch
```

include:
Anulați modificarea și rulați din nou testul înainte de a continua. Un test care încă

```text
AssertionError: assert 'Profile for ... (response 1)' == 'Profile for bob (response 2)'
  - Profile for bob (response 2)
  + Profile for alice (response 1)
```

trece cu o partiție constantă nu dovedește că apelanții sunt ținuți separat.
Validați comportamentul

## Testele de

memorare în cache [rulează clienți SDK reali](../../../../04-PracticalImplementation/samples/python/tests/test_caching.py) împotriva acestui server. Folosesc un ceas de test în loc să aștepte. Ele
verifică dacă:
Indiciul listei este respectat până când trece exact

- , apoi lista este preluată din nou. `ttlMs` Paginile de continuare ajung întotdeauna la server, iar un cursor învechit evacuează prima pagină din cache.
- și
  se comportă conform descrierii din tabelul de mai sus.
- `ttlMs: 0`, `refresh`Într-un magazin partajat, un al doilea principal preia din nou rezultatele private. Cu `bypass` activată pe ambii clienți, rezultatele publice sunt reutilizate, dar
- cele private nu.
  `share_public` Același subiect reutilizează o intrare privată numai cu același context de
  autorizare. Scopuri restrânse, o acreditare rotită, o revizie de politică modificată
- sau un alt locatar impun fiecare o citire nouă, chiar și cu
  Citirile la rece, din cache și după expirare, cursoarele distincte, schimbarea apelantului, modificarea
  listei, actualizarea unei resurse și rundele MRTR trimit exact numărul de solicitări din `share_public=True`.
- tabelul numărului de solicitări
  Stabilitatea prefixului promptului este măsurată separat de rata accesărilor catalogului din cache:
  [un singur prefix în cinci runde, în timp ce numai două dintre ele au accesat cache-ul.](#count-the-requests-that-reach-the-server).
- Clientul documentat afișează rezultatul prezentat mai sus.
  Testele de
- paginare

verifică dacă [un cursor gol și un cursor omis sunt tratate separat.](../../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) Din acest director, rulați suita Python:
Pentru a rula aceleași scenarii în TypeScript, urmați

portarea TypeScript

```powershell
python -m pytest -q -p no:cacheprovider ..\samples\python\tests
```

Continuați să învățați
[Verificați](typescript/README.md).

## Un server returnează

**pentru:** . Ar trebui ca `ttlMs: 300000` clientul `tools/list`să apeleze serverul
la fiecare cinci minute? Nu. TTL-ul îi spune clientului cât timp `tools/list` rămâne proaspătă copia sa. Preluați din nou lista când aveți nevoie de ea, iar copia este
învechită.
În continuare, aflați cum înlocuiesc evenimentele de modificare interogarea periodică în lecția despre

abonamente
[, sau](../../03-GettingStarted/19-subscriptions/README.md)reveniți la
implementarea practică [Proveniența surselor](../README.md).

## , și

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/client/caching.py`,
  `src/mcp/client/client.py`și `src/mcp/server/caching.py`.
- `@modelcontextprotocol/client@2.4.0` pentru `@modelcontextprotocol/server@2.4.0`
  portarea TypeScript [Specificația memorării în cache](typescript/README.md).
- [și](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
  jurnalul de modificări din 2026-07-28 [Specificația paginării](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
- [Specificația paginării](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/pagination).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->