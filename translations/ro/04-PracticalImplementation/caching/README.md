# Memorați un catalog fără a partaja datele unui locatar

Această lecție vizează [Specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nivel:** Intermediar. **Durată estimată:** 45–60 de minute, fără configurare
și descărcări. Folosiți CPython `3.13.17` și SDK-ul oficial `mcp` SDK-ul `2.3.0`.

Înainte de a începe, parcurgeți [lecția despre paginare](../pagination/README.md).
Aceasta folosește aceeași idee de catalog și aceleași comenzi.

Aflați cum indică un server cât timp rămâne proaspăt un rezultat și cine îl poate
refolosi. Apoi urmăriți clientul SDK servind citiri repetate din cache. Serverul
executabil [și clientul](../../../../04-PracticalImplementation/caching/server.py) și [clientul](../../../../04-PracticalImplementation/caching/client.py) folosesc SDK-ul oficial.
Un [port TypeScript](typescript/README.md) rulează aceleași scenarii cu
SDK-ul TypeScript.

## Obiective de învățare

- Setați `ttlMs` și `cacheScope` pentru un rezultat sau completați-le cu un indiciu global al serverului.
- Anticipați care apeluri ale clientului ajung la server și care sunt servite din cache,
  apoi demonstrați acest lucru numărând cererile.
- Alegeți valori pentru `cache_mode` pentru un singur apel: `use`, `refresh`, sau `bypass`.
- Păstrați rezultatele private în cadrul aceluiași context de autorizare atunci când un depozit de cache este
  partajat.
- Invalidați o intrare încă proaspătă la primirea unei notificări de modificare și nu memorați niciodată în cache
  o reîncercare cu mai multe (tururi) .
- Măsurați separat stabilitatea prefixului promptului și rata de accesare a cache-ului catalogului.

## De ce să folosim cache-ul?

Un client solicită adesea aceeași listă sau resursă de multe ori: înainte de fiecare
rundă a modelului, după reconectare sau când utilizatorul deschide un panou. Dacă răspunsul
nu s-a schimbat, fiecare cerere irosește timp și capacitatea serverului. Specificația de
[memorare în cache](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
(SEP-2549) permite serverului să atașeze două indicii la un rezultat complet:

| Câmp | Semnificație | Exemplu din această lecție |
| --- | --- | --- |
| `ttlMs` | Câte milisecunde poate considera clientul că rezultatul este proaspăt. `0` înseamnă că devine imediat învechit. | Lista catalogului: `60000`. Starea live: `0`. |
| `cacheScope` | `"public"` dacă rezultatul nu conține date specifice utilizatorului, `"private"` dacă da. | Elementele catalogului: `public`. Profil: `private`. |

Serverele **trebuie** să includă aceste indicii în rezultatele complete de la
`server/discover`, cele patru metode de listare și `resources/read`. Un rezultat
`input_required` dintr-un schimb cu
[mai multe tururi](../../03-GettingStarted/18-multi-round-trip/README.md)
nu poate fi memorat în cache.

### TTL-ul nu este un interval de interogare

Gândiți-vă la `ttlMs` ca la o dată-limită de consum, nu la o alarmă. Clientul verifică
prospețimea când are nevoie de date și le preia din nou doar dacă copia este învechită.
Specificația spune că clienții **NU AR TREBUI** să trateze TTL-ul ca pe un interval de interogare
care declanșează preluări automate în fundal. Implementările care aleg totuși
să interogheze periodic **TREBUIE** să aplice variație aleatorie și temporizare exponențială.

Testul pentru stările rece, cald și expirat verifică acest lucru: când o intrare expiră,
numărul cererilor nu se schimbă până când codul citește din nou intrarea.

## Rulați exemplul complet

Din acest director, folosiți Python `3.13.17`:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r ..\samples\python\requirements-test.txt
python client.py
python -m pytest -q ..\samples\python\tests
```

Clientul pornește serverul ca proces secundar, citește unele resurse de mai multe
ori și afișează ce a primit. Fiecare răspuns al serverului conține un număr care
crește la fiecare citire care ajunge la server. Un număr repetat înseamnă că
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

Rezultatul real este indentat pe mai multe rânduri. Interpretați-l astfel:

- A doua citire a elementului este o accesare din cache, deci repetă răspunsul 1.
- Starea live are `ttlMs: 0`, așa că ambele citiri ajung la server.
- A treia citire a profilului folosește `cache_mode="refresh"`. Preia răspunsul 5
  și îl stochează, astfel încât a patra citire reutilizează răspunsul 5.

Dacă PowerShell blochează activarea, rulați `.\.venv\Scripts\python.exe` în loc de
pentru fiecare comandă. `python` pentru fiecare comandă.

## Înțelegeți serverul

[server.py](../../../../04-PracticalImplementation/caching/server.py) folosește SDK-ul de nivel inferior `Server` și setează indiciile în două
moduri:

- **Indiciu global al serverului.** `cache_hints={"resources/list": CacheHint(ttl_ms=60000, scope="public")}`
  completează ambele câmpuri pentru fiecare `resources/list` pagină. Specificația impune ca
  fiecare pagină a unei liste să folosească aceeași valoare `cacheScope`, iar un indiciu global al serverului
  asigură acest lucru.
- **Valori per rezultat.** Handlerul `resources/read` returnează `ttl_ms` și
  `cache_scope` pentru fiecare `ReadResourceResult`, deoarece fiecare URI are nevoie de valori
  diferite. Un câmp setat de handler are întotdeauna prioritate față de un
  indiciu global.

| Resursă | `ttlMs` | `cacheScope` | Motiv |
| --- | --- | --- | --- |
| `catalog://items/001`–`003` | `300000` | `public` | Este aceeași pentru toată lumea și se schimbă rar. |
| `account://profile` | `30000` | `private` | Conținutul depinde de cine solicită. |
| `status://live` | `0` | `private` | Se schimbă la fiecare citire. |
| `report://export` | `30000` | `private` | Solicită un format printr-un schimb cu mai multe tururi. Clientul nu îl memorează niciodată în cache, indiferent de indicii. |

`resources/list` returnează aceste șase resurse câte trei, astfel încât a doua
pagină are cursorul `catalog-v1:3`. Profilul și textul raportului indică
apelantul care `build_server(caller=...)` îl primește. Acest argument ține locul
identității pe care o determină middleware-ul de autentificare; valoarea implicită este „utilizatorul
autentificat”.

Alegeți `public` numai când rezultatul nu conține nimic specific apelantului.
Un gateway sau un proxy partajat poate servi un rezultat public oricărui utilizator, chiar dacă
cererea inițială a fost autentificată.

## Înțelegeți clientul

SDK-ul `Client` memorează în cache în mod implicit. `Client(server, mode="2026-07-28")` folosește un
depozit privat în memorie pentru acel client și respectă indiciile serverului. Păstrați
contextul de autorizare neschimbat pe toată durata de viață a clientului, chiar și fără un
depozit partajat. Transmiteți `cache=None` pentru a dezactiva memorarea în cache.

Clientul memorează în cache numai:

- Prima **pagină** din `tools/list`, `prompts/list`, `resources/list`, și
  `resources/templates/list`. Paginile următoare cu cursor ajung întotdeauna la
  server. Un cursor șir gol este considerat cursor, nu prima
  pagină.
- `resources/read` rezultate, indexate după URI.

Un apel care transmite `meta` ajunge întotdeauna la server, apoi înlocuiește intrarea
memorată în cache.

### Nu memorați în cache o reîncercare MRTR

Un [schimb cu mai multe tururi](../../03-GettingStarted/18-multi-round-trip/README.md)
răspunde unei cereri cu `resultType: "input_required"`, apoi clientul reîncearcă
cu `inputResponses` și `requestState`. Specificația spune că rezultatele
intermediare cu `resultType: "input_required"` nu pot fi memorate în cache și nu conțin indicii de
memorare în cache. De asemenea, spune că rezultatele produse prin reîncercarea unei cereri folosind
mecanismul de solicitări cu mai multe tururi — adică cereri care conțin
`inputResponses` sau `requestState`—**NU TREBUIE** memorate în cache, deoarece depind de
intrări care nu fac parte din cheia cache-ului.

`report://export` arată de ce. Rezultatul final conține `ttlMs: 30000` și
`cacheScope: "private"`, dar textul depinde de formatul ales de utilizator.
Dacă clientul l-ar memora în cache doar după URI, la următoarea citire ar reutiliza
răspunsul anterior fără să solicite din nou.

Clientul SDK Python respectă regula în locul dvs. Nu memorează niciodată în cache un rezultat
obținut prin `input_required`, iar un apel inițializat cu
`input_responses` sau `request_state` ajunge întotdeauna la server fără să
citească din cache sau să scrie în acesta. Fiecare tur contează drept cerere reală: două
citiri ale `report://export` ajung la server de patru ori.

### Alegeți un mod de memorare în cache

Fiecare apel care poate fi memorat în cache acceptă un `cache_mode`:

| `cache_mode` | Citește din cache? | Scrie în cache? | Folosiți-l când |
| --- | --- | --- | --- |
| `"use"` (implicit) | Da | Da | Citiri obișnuite. |
| `"refresh"` | Nu | Da | Știți că datele s-au schimbat, de exemplu după propria scriere. |
| `"bypass"` | Nu | Nu | Aveți nevoie de un răspuns proaspăt, o singură dată, fără a perturba cache-ul. |

### Când intrările sunt eliminate

TTL-ul nu este singurul mod în care o intrare devine învechită. Clientul elimină și:

- Prima pagină a unei liste când un cursor de continuare returnează `-32602`
  (`Invalid Params`). Specificația spune că, dacă un cursor devine
  nevalid, clientul **AR TREBUI** să elimine toate paginile memorate în cache și să le preia din nou
  de la început.
- O listă sau o resursă când sosește un eveniment de modificare corespunzător pe un
  `subscriptions/listen` flux. Lecția despre
  [abonamente](../../03-GettingStarted/19-subscriptions/README.md)
  prezintă fluxul propriu-zis.

### Invalidați la primirea unei notificări de modificare

Specificația spune că, atunci când se primește o notificare relevantă cât timp un răspuns
memorat în cache este încă proaspăt, notificarea **invalidează** răspunsul memorat în cache
și acesta trebuie considerat imediat învechit. În `2026-07-28`, notificările de modificare
ajung pe un `subscriptions/listen` flux, așa că le primiți doar
cât timp este deschis un bloc `client.listen(...)` .

În SDK-ul Python, această invalidare este **automată**. Nu scrieți niciun cod de
eliminare. Cât timp este deschis un flux de ascultare, clientul elimină intrările corespunzătoare
înainte ca bucla dvs. să primească evenimentul:

| Eveniment | Intrări eliminate de SDK |
| --- | --- |
| Lista de instrumente s-a modificat | Prima pagină `tools/list` memorată în cache. |
| Lista de prompturi s-a modificat | Prima pagină `prompts/list` memorată în cache. |
| Lista de resurse s-a modificat | Primele pagini `resources/list` memorate în cache `resources/templates/list` . O modificare a listei nu elimină `resources/read` intrările. |
| Resursa a fost actualizată | Intrarea `resources/read` memorată în cache numai pentru acel URI. |

Astfel, următoarea citire după eveniment ajunge la server exact o dată, iar
citirea de după aceea este din nou una caldă. Dacă aflați despre o modificare prin altă metodă,
cum ar fi un webhook, transmiteți `cache_mode="refresh"` la următoarea citire.

`build_server(bus=...)` leagă un handler `subscriptions/listen` la o magistrală de evenimente
în memorie, astfel încât testele să poată publica o modificare cât timp o intrare
este încă proaspătă.

## Partajați un depozit de cache în siguranță

Un gateway sau o gazdă cu mai mulți utilizatori care partajează un depozit trebuie să separe **contextele
de autorizare**, nu doar utilizatorii. Același subiect poate avea domenii de acces,
locatari, acreditări sau permisiuni efective diferite. Specificația spune că memoriile cache
private **nu trebuie** partajate între contexte de autorizare, inclusiv între
tokenuri de acces diferite.

Funcția helper `AuthorizationContext` din [client.py](../../../../04-PracticalImplementation/caching/client.py) creează o partiție
din emitent, subiect, locatar, audiență, domeniile de acces efective, identitatea acreditării
și revizia politicii de autorizare. Sortează domeniile de acces înainte de a calcula hash-ul
câmpurilor, astfel încât ordinea domeniilor să nu modifice partiția.

Acest exemplu de configurare executabil folosește **date de test**, nu date reale de
autentificare. Într-o aplicație, completați fiecare câmp din middleware-ul de autentificare
și autorizare de încredere, după ce acesta validează acreditarea
și determină permisiunile efective:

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

- `partition` este obligatoriu cu un depozit personalizat. Nu folosiți niciodată doar ID-ul
  principalului și nu vă bazați pe `clientInfo`, pe un argument al instrumentului sau pe revendicări neverificate ale tokenului pentru a
  alege valoarea. Calcularea hash-ului câmpurilor nu validează acreditările și nu acordă permisiuni.
- `credential_id` este un identificator opac atribuit de middleware-ul de încredere
  unei acreditări validate. Schimbați-l la rotirea tokenului, chiar dacă subiectul
  și domeniile de acces rămân neschimbate. Nu includeți tokenuri bearer în cheile cache-ului sau în jurnale.
- `policy_revision` se schimbă când se modifică autorizarea efectivă, de exemplu la revocarea unei
  permisiuni fără emiterea unui token nou. Acest exemplu folosește o politică bazată pe domenii de acces;
  includeți orice roluri sau revendicări suplimentare de care depinde politica dvs. sau
  dezactivați reutilizarea cache-ului dacă nu puteți identifica în mod fiabil contexte echivalente.
- Creați un nou `Client` cu noua partiție ori de câte ori se modifică **oricare** dintre aceste
  câmpuri ale contextului, inclusiv reducerea domeniilor de acces pentru același subiect.
  Nu reutilizați clientul vechi după o modificare de autorizare.
- `target_id` identifică serverul. Este necesar cu un magazin personalizat atunci când
  serverul nu este un URL, de exemplu un subproces stdio.

Autentifică și autorizează înainte de a căuta date private memorate în cache. Un TTL
nu prelungește valabilitatea unei acreditări și `cacheScope` nu înlocuiește
controalele de acces per resursă. Textul profilului și valorile contextului din acest laborator sunt
date de test; laboratorul nu implementează un validator de tokenuri sau un serviciu de permisiuni.

> [!WARNING]
> `share_public=True` servește intrările pe care serverul le-a marcat `"public"` tuturor
> partițiilor care activează și ele această opțiune. Activeaz-o numai pentru serverele în care ai încredere că
> își etichetează corect rezultatele. Un rezultat privat etichetat greșit ar divulga date
> între utilizatori. Intrările private nu sunt niciodată partajate, indiferent de valoarea acestei setări.

## Numără cererile care ajung la server

Un test al cache-ului care inspectează doar starea clientului poate trece, deși clientul tot
apelează serverul sau îi furnizează unui apelant datele altuia. Serverul din laborator
înregistrează fiecare cerere primită de gestionarele sale, sub formă de `(method, cursor or
URI)` perechi în `Counters.requests`. Portarea TypeScript păstrează aceeași înregistrare
în `RequestLog`. Fiecare test verifică această înregistrare și folosește un ceas de test
în loc să aștepte expirarea TTL-ului.

| Scenariu | Cereri care ajung la server | Test Python | Test TypeScript |
| --- | --- | --- | --- |
| Citire la rece | 1 | `test_cold_warm_and_expired_reads_count_server_requests` | `cold, warm and expired reads count server requests` |
| Citire repetată în intervalul TTL-ului | încă 0 | Același test | Același test |
| Citire după expirare | încă 1 la următoarea citire. Expirarea, de una singură, nu trimite nimic. | Același test | Același test |
| Cursori diferiți | 1 pentru prima pagină, apoi 1 pentru fiecare apel de continuare, chiar și pentru un cursor repetat | `test_each_distinct_cursor_reaches_the_server` | `the first-page walk is cached and each explicit cursor reaches the server` |
| Cursor gol `""` | 1, trimis ca un cursor. Nu este servită prima pagină din cache. | Același test Python și [test_pagination.py](../../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) | `an empty cursor reaches the server and a refresh restarts from the first page` |
| Schimbarea apelantului într-un magazin partajat | 1 pentru fiecare context de autorizare al profilului privat, deci 2 pentru doi apelanți. Niciun apelant nu vede vreodată intrarea celuilalt. | `test_caller_switch_never_serves_another_contexts_private_entry` | `a caller switch never serves another context's private entry` |
| Lista de resurse se modifică în timp ce este încă proaspătă | încă 1, o singură dată. Citirile ulterioare sunt din nou din cache, iar intrările citite rămân memorate în cache. | `test_list_changed_invalidates_a_fresh_entry_once` | `a list change invalidates a fresh list entry once` |
| Resursă actualizată | încă 1, doar pentru acel URI | `test_resource_updated_invalidates_only_that_uri` | `a resource update invalidates only that URI` |
| Schimb MRTR sau reîncercare inițializată | De fiecare dată, la fiecare rundă: 2 pentru fiecare citire finalizată, 1 pentru fiecare reîncercare inițializată | `test_mrtr_results_and_seeded_retries_are_never_cached` | `MRTR rounds and seeded retries are never cached` |

Portarea [TypeScript](typescript/README.md) are câteva diferențe vizibile
în numărători. Clientul său parcurge fiecare pagină la un apel fără cursor și memorează în cache lista combinată, astfel că o listă citită la rece trimite două
`listResources()` cereri în acest caz. Nu evacuează paginile memorate în cache la
, așa că laboratorul le reîmprospătează `-32602`el însuși. De asemenea,
al său `readResource()` memorează în cache și un rezultat obținut prin
`input_required`, așa că laboratorul TypeScript execută rundele MRTR în afara cache-ului.

### Măsoară separat stabilitatea prefixului promptului

Un cache hit al catalogului economisește o cerere MCP. Cache-ul de prompt al unui furnizor de modele
economisește altceva: reutilizează munca numai când începutul promptului este
identic octet cu octet cu cel anterior. Acestea sunt două valori diferite, așa că
măsoară-le separat.

[client.py](../../../../04-PracticalImplementation/caching/client.py) redă catalogul pentru un prompt destinat modelului folosind
`catalog_prompt_prefix()`. Păstrează ordinea serverului și omite
orice element care se schimbă la fiecare preluare. Pe parcursul a cinci ture ale modelului (citire la rece, citire repetată, expirare,
după o modificare a listei, apoi din nou citire repetată),
`test_prompt_prefix_stability_is_measured_separately_from_cache_hits`
înregistrează ambele valori:

| Măsurătoare | Rezultat în cinci ture | Motiv |
| --- | --- | --- |
| Rata de cache hit a catalogului | 2 din 5 citiri ale primei pagini | Atât expirarea, cât și modificarea listei impun o nouă preluare. |
| Prefix stabil al promptului | 1 prefix distinct | Conținutul catalogului nu s-a schimbat, așa că o nouă redare produce aceiași octeți. |
| Prefix cu marcaj temporal al preluării | 5 prefixe distincte | O singură valoare volatilă împiedică reutilizarea cache-ului de prompt, chiar și la un cache hit. |

O rată scăzută de cache hit a catalogului nu trebuie neapărat să te coste reutilizarea cache-ului de prompt, iar o
rată ridicată nu o garantează. Exercițiu: redă textul destinat modelului numai din
conținutul catalogului, într-o ordine stabilă, și exclude marcajele temporale și ID-urile cererilor
din prefixul promptului. Cache-ul promptului ține de furnizorul modelului,
nu de MCP, iar acest laborator nu apelează un model și nu măsoară cache-ul unui furnizor.

### Demonstrează că testul de izolare poate eșua

Exercițiu: după ce scrii un test de izolare, strică codul pe care îl protejează și
verifică dacă testul eșuează din motivul așteptat. În
[client.py](../../../../04-PracticalImplementation/caching/client.py), fă ca `cache_partition()` să returneze același șir pentru
fiecare context, apoi execută:

```powershell
python -m pytest -q -p no:cacheprovider `
  ..\samples\python\tests\test_caching.py -k caller_switch
```

Bob primește acum profilul memorat în cache al lui Alice, iar testul eșuează. Rezultatul
include:

```text
AssertionError: assert 'Profile for ... (response 1)' == 'Profile for bob (response 2)'
  - Profile for bob (response 2)
  + Profile for alice (response 1)
```

Anulează modificarea și execută din nou testul înainte de a continua. Un test care tot
trece cu o partiție constantă nu demonstrează că apelanții sunt ținuți separați.

## Validează comportamentul

Testele de [memorare în cache](../../../../04-PracticalImplementation/samples/python/tests/test_caching.py) folosesc clienți SDK reali
care se conectează la acest server. Folosesc un ceas de test în loc să aștepte. Ele
verifică următoarele:

- Indiciul pentru listă este respectat până când trece exact `ttlMs` , apoi lista este preluată din nou.
- Paginile de continuare ajung întotdeauna la server, iar un cursor învechit evacuează prima pagină
  din cache.
- `ttlMs: 0`, `refresh`, iar `bypass` se comportă conform descrierii din tabelul de mai sus.
- Într-un magazin partajat, un al doilea utilizator reia preluarea rezultatelor private. Cu
  `share_public` activată pe ambii clienți, rezultatele publice sunt reutilizate, dar
  cele private nu.
- Același subiect reutilizează o intrare privată numai cu același context de
  autorizare. Scopurile restrânse, o acreditare rotită, o revizie a politicii modificată
  sau un alt locatar impun fiecare o citire nouă, chiar și cu `share_public=True`.
- Citirile la rece, repetate și după expirare, cursorii diferiți, schimbarea apelantului, modificarea listei, actualizarea unei resurse și rundele MRTR trimit exact numărul de cereri din
  tabelul numărului de cereri
  [Stabilitatea prefixului promptului este măsurată separat de rata de cache hit a](#count-the-requests-that-reach-the-server).
- catalogului: un singur prefix în cinci ture, deși doar două dintre ele au fost cache hit.
  Clientul documentat afișează rezultatul prezentat mai sus.
- Testele

de paginare [verifică dacă](../../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) un cursor gol și un cursor omis sunt tratate separat.
Din acest director, execută suita Python:

Pentru a executa aceleași scenarii în TypeScript, urmează

```powershell
python -m pytest -q -p no:cacheprovider ..\samples\python\tests
```

portarea TypeScript
[Continuă să înveți](typescript/README.md).

## Verifică

**Un server returnează:** pentru `ttlMs: 300000` . Ar trebui ca `tools/list`clientul tău să apeleze
la fiecare cinci minute? Nu. TTL-ul îi spune clientului cât timp `tools/list` rămâne proaspătă copia sa. Preia din nou lista când ai nevoie de ea, dacă
copia nu mai este proaspătă.
Apoi, află cum înlocuiesc evenimentele de modificare interogarea periodică în lecția despre

abonamente
[, sau](../../03-GettingStarted/19-subscriptions/README.md)revino la
implementarea practică [Proveniența surselor](../README.md).

## , și

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/client/caching.py`,
  `src/mcp/client/client.py`și `src/mcp/server/caching.py`.
- `@modelcontextprotocol/client@2.4.0` pentru `@modelcontextprotocol/server@2.4.0`
  portarea TypeScript [Specificația de memorare în cache](typescript/README.md).
- [și](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
  jurnalul modificărilor din 2026-07-28 [Specificația de paginare](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
- [Specificația de paginare](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/pagination).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->