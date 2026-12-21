# Katalogo kaupimas talpykloje nesidalijant nuomininkų duomenimis

Ši pamoka skirta [MCP specifikacijai 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Sudėtingumas:** Vidutinis. **Numatoma trukmė:** 45–60 minučių, neįskaitant paruošimo
ir atsisiuntimų. Naudokite CPython `3.13.17` ir oficialų `mcp` SDK `2.3.0`.

Prieš pradėdami užbaikite [puslapiavimo pamoką](../pagination/README.md).
Joje naudojama ta pati katalogo idėja ir tos pačios komandos.

Sužinokite, kaip serveris nurodo klientams, kiek laiko rezultatas išlieka aktualus ir kas gali
juo dalytis. Tada stebėkite, kaip SDK klientas pateikia pakartotines užklausas iš talpyklos. Paleidžiamas
serveris [serveris](../../../../04-PracticalImplementation/caching/server.py) ir [klientas](../../../../04-PracticalImplementation/caching/client.py) naudoja oficialų SDK.
„ [TypeScript“ versija](typescript/README.md) vykdo tuos pačius scenarijus naudodama
TypeScript SDK.

## Mokymosi tikslai

- Nustatyti `ttlMs` ir `cacheScope` rezultatui arba užpildyti juos serverio masto numanomomis reikšmėmis.
- Numatyti, kurie kliento iškvietimai pasieks serverį, o kurie bus aptarnauti iš talpyklos,
  ir tai įrodyti suskaičiuojant užklausas.
- Pasirinkti `cache_mode` reikšmes vienam iškvietimui: `use`, `refresh`, arba `bypass`.
- Užtikrinti, kad privatūs rezultatai liktų viename autorizavimo kontekste, kai naudojama
  bendra talpykla.
- Panaikinti aktualų įrašą gavus pakeitimo pranešimą ir niekada nekaupti talpykloje
  kelių apsikeitimų (MRTR) pakartotinės užklausos.
- Atskirai matuoti raginimo prefikso stabilumą ir katalogo talpyklos pataikymų dažnį.

## Kam reikalinga talpykla?

Klientas dažnai daug kartų prašo to paties sąrašo ar ištekliaus: prieš kiekvieną
modelio žingsnį, po pakartotinio prisijungimo arba kai naudotojas atidaro skydelį. Jei atsakymas
nepasikeitė, kiekviena užklausa eikvoja laiką ir serverio išteklius. Specifikacija
[apie talpyklą](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
(SEP-2549) leidžia serveriui prie viso rezultato pridėti dvi užuominas:

| Laukas | Reikšmė | Pavyzdys šioje pamokoje |
| --- | --- | --- |
| `ttlMs` | Kiek milisekundžių klientas gali laikyti rezultatą aktualiu. `0` reiškia, kad jis iškart laikomas pasenusiu. | Katalogo sąrašas: `60000`. Tiesioginė būsena: `0`. |
| `cacheScope` | `"public"` jei rezultate nėra konkretaus naudotojo duomenų, `"private"` jei yra. | Katalogo elementai: `public`. Profilis: `private`. |

Serveriai **privalo** įtraukti šias užuominas į visus rezultatus, pateikiamus iš
`server/discover`, keturių sąrašo metodų ir `resources/read`.
`input_required` rezultatas, gautas per
[kelių apsikeitimų mainus](../../03-GettingStarted/18-multi-round-trip/README.md)
negali būti talpinamas.

### TTL nėra apklausos intervalas

Laikykite `ttlMs` geriausio suvartojimo data, o ne žadintuvu. Klientas tikrina
aktualumą tada, kai jam reikia duomenų, ir iš naujo juos gauna tik tada, kai kopija pasenusi.
Specifikacijoje nurodoma, kad klientai **NETURĖTŲ** laikyti TTL apklausos intervalu
kuris sukelia automatinį pakartotinį gavimą fone. Įgyvendinimai, kurie vis dėlto pasirenka
vykdyti apklausą, **PRIVALO** taikyti atsitiktinį nuokrypį ir eksponentinį laukimo laiką.

Šaltos, šiltos ir pasenusios talpyklos bandymas tai patikrina: pasibaigus įrašo galiojimo laikui,
užklausų skaičius nepasikeičia, kol jūsų kodas vėl nenuskaito įrašo.

## Paleiskite visą pavyzdį

Šiame kataloge naudokite Python `3.13.17`:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r ..\samples\python\requirements-test.txt
python client.py
python -m pytest -q ..\samples\python\tests
```

Klientas paleidžia serverį kaip antrinį procesą, daugiau nei
kartą nuskaito kai kuriuos išteklius ir išveda gautus duomenis. Kiekviename serverio atsakyme yra skaičius, kuris
didėja kaskart, kai skaitymo užklausa pasiekia serverį. Pasikartojantis skaičius reiškia, kad
klientas pateikė skaitymo užklausą iš talpyklos:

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

Tikroji išvestis pateikiama daugiau įtrauktų eilučių. Skaitykite ją taip:

- Antrasis elemento nuskaitymas yra talpyklos pataikymas, todėl jame pakartojamas atsakymas 1.
- Tiesioginės būsenos TTL yra `ttlMs: 0`, todėl abu nuskaitymai pasiekia serverį.
- Trečiasis profilio nuskaitymas naudoja `cache_mode="refresh"`. Jis gauna atsakymą 5
  ir jį išsaugo, todėl ketvirtajam nuskaitymui pateikiamas atsakymas 5.

Jei „PowerShell“ blokuoja aktyvinimą, vykdykite `.\.venv\Scripts\python.exe` vietoj
kiekvienoje komandoje. `python` kiekvienai komandai.

## Supraskite serverio veikimą

[server.py](../../../../04-PracticalImplementation/caching/server.py) naudoja žemo lygio SDK `Server` ir nustato užuominas dviem
būdais:

- **Serverio masto užuomina.** `cache_hints={"resources/list": CacheHint(ttl_ms=60000, scope="public")}`
  užpildo abu laukus kiekviename `resources/list` puslapyje. Specifikacijoje reikalaujama, kad
  visi vieno sąrašo puslapiai naudotų tą patį `cacheScope`, o serverio masto užuomina
  užtikrina, kad taip ir būtų.
- **Konkrečiam rezultatui nustatytos reikšmės.** Apdorojimo `resources/read` funkcija grąžina `ttl_ms` ir
  `cache_scope` kiekviename `ReadResourceResult`, nes kiekvienam URI reikia
  skirtingų reikšmių. Apdorojimo funkcijos nustatytas laukas visada turi pirmenybę prieš serverio masto
  užuominą.

| Išteklius | `ttlMs` | `cacheScope` | Priežastis |
| --- | --- | --- | --- |
| `catalog://items/001`–`003` | `300000` | `public` | Visiems vienodas ir retai keičiasi. |
| `account://profile` | `30000` | `private` | Turinys priklauso nuo to, kas pateikia užklausą. |
| `status://live` | `0` | `private` | Keičiasi per kiekvieną nuskaitymą. |
| `report://export` | `30000` | `private` | Pirmiausia kelių apsikeitimų užklausa pateikia formato užklausą. Klientas jos niekada nelaiko talpykloje, kad ir ką sakytų užuominos. |

`resources/list` pateikia šiuos šešis išteklius po tris, todėl antrajame
puslapyje yra žymeklis `catalog-v1:3`. Profilio ir ataskaitos tekste nurodytas
skambinantysis, kuris `build_server(caller=...)` gauna rezultatą. Šis argumentas atstoja
tapatybę, kurią nustato jūsų autentifikavimo tarpinė programinė įranga; numatytoji reikšmė yra „
prisijungęs naudotojas“.

Pasirinkite `public` tik tada, jei rezultate nėra nieko, kas būtų konkrečiai susiję su skambinančiuoju.
Bendrinamas šliuzas arba tarpinis serveris gali pateikti viešą rezultatą bet kuriam naudotojui, net jei
pradinė užklausa buvo autentifikuota.

## Supraskite kliento veikimą

SDK `Client` talpina duomenis pagal numatytuosius nustatymus. `Client(server, mode="2026-07-28")` naudoja
privačią atminties talpyklą šiam klientui ir laikosi serverio užuominų. Užtikrinkite, kad
kliento veikimo metu jo autorizavimo kontekstas nesikeistų, net jei nenaudojama bendra talpykla. Perduokite
norėdami išjungti talpyklą. `cache=None` Norėdami išjungti talpyklą, perduokite

Klientas talpykloje laiko tik:

- Pirmąjį **puslapį** iš `tools/list`, `prompts/list`, `resources/list`ir
  `resources/templates/list`. Tęsinio puslapiai su žymekliu visada pasiekia
  serverį. Tuščia eilutė kaip žymeklis vis tiek laikoma žymekliu, o ne pirmuoju
  puslapiu.
- `resources/read` rezultatus, indeksuojamus pagal URI.

Iškvietimas, kuriam perduodamas `meta` visada pasiekia serverį ir tada pakeičia
talpyklos įrašą.

### Niekada netalpinkite MRTR pakartotinės užklausos

Kelių apsikeitimų [mainai](../../03-GettingStarted/18-multi-round-trip/README.md)
atsako į užklausą pateikdami `resultType: "input_required"`, tada klientas bando dar kartą
su `inputResponses` ir `requestState`. Specifikacijoje nurodoma, kad tarpiniai
rezultatai su `resultType: "input_required"` negali būti talpinami ir neturi talpyklos
užuominų. Taip pat nurodoma, kad rezultatai, gauti pakartojant užklausą naudojant
kelių apsikeitimų užklausų mechanizmą, t. y. užklausas, kuriose yra
`inputResponses` arba `requestState`—**NEGALI BŪTI** talpinami, nes jie priklauso nuo
įvesties duomenų, kurie nėra talpyklos rakto dalis.

`report://export` parodo kodėl. Galutiniame rezultate yra `ttlMs: 30000` ir
`cacheScope: "private"`, bet tekstas priklauso nuo naudotojo pasirinkto formato.
Jei klientas jį išsaugotų talpykloje vien pagal URI, kitas nuskaitymas vėl pateiktų
ankstesnį atsakymą nepateikdamas naujos užklausos.

Python SDK klientas šios taisyklės laikosi už jus. Jis niekada netalpina rezultato,
gauto naudojant `input_required`, o iškvietimas, kuriam pateikiate pradinę reikšmę
`input_responses` arba `request_state` , visada pasiekia serverį ir neskaito
talpyklos bei į ją nerašo. Kiekvienas apsikeitimas laikomas tikra užklausa: du
nuskaitymai iš `report://export` serverį pasiekia keturis kartus.

### Pasirinkite talpyklos režimą

Kiekvienam įrašui į talpyklą tinkamam iškvietimui galima nustatyti `cache_mode`:

| `cache_mode` | Ar nuskaito iš talpyklos? | Ar įrašo į talpyklą? | Kada naudoti |
| --- | --- | --- | --- |
| `"use"` (numatytasis) | Taip | Taip | Įprastiems nuskaitymams. |
| `"refresh"` | Ne | Taip | Žinote, kad duomenys pasikeitė, pavyzdžiui, po savo atlikto įrašo. |
| `"bypass"` | Ne | Ne | Reikia vienkartinio naujo atsakymo nekeičiant talpyklos. |

### Kai įrašai pašalinami

TTL nėra vienintelis būdas, kuriuo įrašas pasensta. Klientas taip pat pašalina:

- pirmąjį sąrašo puslapį, kai tęsinio žymeklis grąžina `-32602`
  (`Invalid Params`). Specifikacijoje nurodoma, kad jei žymeklis tampa
  negaliojantis, klientas **TURĖTŲ** pašalinti visus talpykloje esančius puslapius ir iš naujo gauti duomenis nuo
  pradžios.
- sąrašą arba išteklių, kai gaunamas atitinkamas pakeitimo įvykis iš
  `subscriptions/listen` srauto. Pamokoje apie
  [prenumeratas](../../03-GettingStarted/19-subscriptions/README.md)
  parodytas pats srautas.

### Panaikinkite įrašą gavę pakeitimo pranešimą

Specifikacijoje nurodoma, kad gavus aktualų pranešimą, kol talpykloje esantis atsakymas dar
aktualus, pranešimas **panaikina** talpykloje esantį
atsakymą ir jį reikia laikyti iškart pasenusiu. Naudojant `2026-07-28`, pakeitimo
pranešimai gaunami iš `subscriptions/listen` srauto, todėl juos gaunate tik
kol atidarytas `client.listen(...)` blokas.

Python SDK šis įrašo panaikinimas yra **automatinis**. Jums nereikia rašyti jokio
pašalinimo kodo. Kol atidarytas klausymosi srautas, klientas pašalina atitinkamus
įrašus dar prieš įvykiui pasiekiant jūsų ciklą:

| Įvykis | SDK pašalinami įrašai |
| --- | --- |
| Pasikeitė įrankių sąrašas | Talpykloje esantis `tools/list` pirmasis puslapis. |
| Pasikeitė raginimų sąrašas | Talpykloje esantis `prompts/list` pirmasis puslapis. |
| Pasikeitė išteklių sąrašas | Talpykloje esantys `resources/list` ir `resources/templates/list` pirmieji puslapiai. Sąrašo pakeitimas nepašalina `resources/read` įrašų. |
| Atnaujintas išteklius | Talpykloje esantis `resources/read` tik to URI įrašas. |

Taigi kitas nuskaitymas po įvykio serverį pasiekia tiksliai vieną kartą, o
dar kitas nuskaitymas vėl pateikiamas iš talpyklos. Jei apie pakeitimą sužinote kitu būdu,
pavyzdžiui, per žiniatinklio kablį, kitam nuskaitymui patys perduokite `cache_mode="refresh"` .

`build_server(bus=...)` sukuria `subscriptions/listen` apdorojimo funkciją, prijungtą prie
atmintyje veikiančios įvykių magistralės, kad bandymai galėtų paskelbti pakeitimą, kol įrašas
vis dar aktualus.

## Saugiai bendrinkite talpyklos saugyklą

Šliuzas arba keliems naudotojams skirtas serveris, kuriame bendrinama saugykla, privalo atskirti **autorizavimo
kontekstus,**, o ne vien naudotojus. Tas pats subjektas gali turėti skirtingas apimtis,
nuomininkus, kredencialus ar faktines teises. Specifikacijoje nurodoma, kad privačiomis
talpyklomis **negalima** dalytis skirtinguose autorizavimo kontekstuose, įskaitant
skirtingus prieigos žetonus.

Funkcija `AuthorizationContext` iš [client.py](../../../../04-PracticalImplementation/caching/client.py) sukuria skaidinį
pagal išdavėją, subjektą, nuomininką, auditoriją, faktines apimtis, kredencialo
tapatybę ir autorizavimo politikos versiją. Prieš maišydama laukus ji surūšiuoja
apimtis, todėl jų tvarka skaidinio nekeičia.

Šiame paleidžiamame konfigūracijos pavyzdyje naudojami **bandomieji duomenys,**, o ne tikras
autentifikavimas. Programoje kiekvieną lauką užpildykite iš patikimos autentifikavimo
ir autorizavimo tarpinės programinės įrangos, kai ji patvirtina kredencialą
ir nustato faktines teises:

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

- `partition` būtinas naudojant tinkintą saugyklą. Niekada nenaudokite vien subjekto
  ID ir nepasitikėkite `clientInfo`, įrankio argumentu ar nepatvirtintomis žetono deklaracijomis, kad
  pasirinktumėte skaidinį. Laukų maišymas nepatvirtina kredencialų ir nesuteikia leidimų.
- `credential_id` yra nepermatomas identifikatorius, kurį patikima tarpinė programinė įranga priskiria
  vienam patvirtintam kredencialui. Pakeiskite jį pasikeitus žetonui, net jei subjektas
  ir apimtys nepasikeitė. Nedėkite nešėjo žetonų į talpyklos raktus ar žurnalus.
- `policy_revision` pasikeičia, kai keičiasi faktinis autorizavimas, pavyzdžiui, atšaukus
  leidimą ir neišdavus naujo žetono. Šiame pavyzdyje naudojama apimtimis pagrįsta
  politika; įtraukite ir kitus vaidmenis ar deklaracijas, nuo kurių priklauso jūsų politika, arba
  išjunkite pakartotinį naudojimą iš talpyklos, jei negalite patikimai nustatyti lygiaverčių kontekstų.
- Sukurkite naują `Client` su nauju skaidiniu, kai pasikeičia **bet kuris** iš šių
  konteksto laukų, įskaitant tam pačiam subjektui sumažintas apimtis.
  Pasikeitus autorizavimui, nenaudokite seno kliento.
- `target_id` identifikuoja serverį. Jis būtinas naudojant pasirinktinę saugyklą, kai
  serveris nėra URL, pavyzdžiui, stdio posistemis.

Prieš ieškodami talpykloje saugomų privačių duomenų, atlikite autentifikavimą ir autorizavimą. TTL
nepratęsia kredencialo galiojimo, o `cacheScope` nepakeičia
kiekvieno ištekliaus prieigos valdiklių. Šios laboratorinės užduoties profilio tekstas ir konteksto reikšmės yra
bandomieji duomenys; laboratorinė užduotis neįgyvendina prieigos rakto tikrintuvo ar leidimų tarnybos.

> [!WARNING]
> `share_public=True` pateikia įrašus, kuriuos serveris pažymėjo `"public"` kiekvienam
> skaidiniui, kuriame ši funkcija taip pat įjungta. Įjunkite ją tik tiems serveriams, kuriais pasitikite, kad jie
> teisingai pažymės savo rezultatus. Neteisingai pažymėtas privatus rezultatas nutekėtų
> tarp naudotojų. Privatūs įrašai niekada nebendrinami, kad ir kokia būtų šio nustatymo reikšmė.

## Suskaičiuokite serverį pasiekiančias užklausas

Talpyklos testas, tikrinantis tik kliento būseną, gali būti sėkmingas, nors klientas vis tiek
kreipiasi į serverį arba pateikia vieno skambintojo duomenis kitam. Laboratorinės užduoties
serveryje registruojama kiekviena jo apdorojimo funkcijas pasiekianti užklausa kaip `(method, cursor or
URI)` poros faile `Counters.requests`. TypeScript porte saugomas tas pats įrašas
faile `RequestLog`. Kiekvienas testas tikrina šį įrašą ir naudoja bandomąjį laikrodį
užuot laukęs, kol baigsis TTL.

| Scenarijus | Serverį pasiekiančios užklausos | Python testas | TypeScript testas |
| --- | --- | --- | --- |
| Pirmasis skaitymas | 1 | `test_cold_warm_and_expired_reads_count_server_requests` | `cold, warm and expired reads count server requests` |
| Pakartotinis skaitymas galiojant TTL | dar 0 | Tas pats testas | Tas pats testas |
| Skaitymas pasibaigus galiojimui | Per kitą skaitymą – dar 1. Vien pasibaigus galiojimui užklausa nesiunčiama. | Tas pats testas | Tas pats testas |
| Skirtingi žymekliai | 1 pirmajam puslapiui, tada po 1 kiekvienam tęstiniam iškvietimui, net jei žymeklis kartojamas | `test_each_distinct_cursor_reaches_the_server` | `the first-page walk is cached and each explicit cursor reaches the server` |
| Tuščias žymeklis `""` | 1, siunčiama kaip žymeklis. Pirmasis puslapis iš talpyklos nepateikiamas. | Tas pats Python testas ir [test_pagination.py](../../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) | `an empty cursor reaches the server and a refresh restarts from the first page` |
| Skambintojo pakeitimas naudojant bendrą saugyklą | Po 1 kiekvienam privataus profilio autorizavimo kontekstui, taigi dviem skambintojams – 2. Nė vienas skambintojas niekada nemato kito įrašo. | `test_caller_switch_never_serves_another_contexts_private_entry` | `a caller switch never serves another context's private entry` |
| Išteklių sąrašas pakeistas, kol sąrašas dar galioja | Dar 1, vieną kartą. Vėlesni skaitymai vėl aptarnaujami iš talpyklos, o perskaityti įrašai lieka joje. | `test_list_changed_invalidates_a_fresh_entry_once` | `a list change invalidates a fresh list entry once` |
| Išteklius atnaujintas | Dar 1, tik tam URI | `test_resource_updated_invalidates_only_that_uri` | `a resource update invalidates only that URI` |
| MRTR apsikeitimas arba pakartotinis bandymas su pradine būsena | Kiekviename etape ir kiekvieną kartą: 2 kiekvienam užbaigtam skaitymui, 1 kiekvienam pakartotiniam bandymui su pradine būsena | `test_mrtr_results_and_seeded_retries_are_never_cached` | `MRTR rounds and seeded retries are never cached` |

„ [TypeScript portas](typescript/README.md) turi kelis skirtumus, kuriuos galima
matyti skaičiuose. Jo klientas, kai žymeklio nėra, pereina per visus puslapius
`listResources()` ir talpykloje išsaugo bendrą sąrašą, todėl šaltas sąrašo nuskaitymas siunčia dvi
užklausas. Jis neišvalo talpykloje esančių puslapių, kai įvyksta `-32602`, todėl laboratorinė užduotis juos atnaujina
pati. Jis taip pat `readResource()` talpykloje išsaugo ir per
`input_required`pasiektą rezultatą, todėl TypeScript laboratorinė užduotis vykdo MRTR etapus už talpyklos ribų.

### Atskirai įvertinkite užklausos priešdėlio stabilumą

Talpyklos katalogo pataikymas sutaupo MCP užklausą. Modelio teikėjo užklausų talpykla
sutaupo ką kita: ji pakartotinai naudoja darbą tik tada, kai užklausos pradžia
yra visiškai tokia pati kaip praėjusį kartą. Tai du skirtingi rodikliai, todėl
matuokite juos atskirai.

[client.py](../../../../04-PracticalImplementation/caching/client.py) modelio užklausai pateikiamą katalogą atvaizduoja naudodamas
`catalog_prompt_prefix()`. Jis išlaiko serverio tvarką ir neįtraukia
visko, kas keičiasi kiekvieno gavimo metu. Per penkis modelio ėjimus (šaltą, šiltą, pasibaigusio galiojimo,
po sąrašo pakeitimo, tada vėl šiltą),
`test_prompt_prefix_stability_is_measured_separately_from_cache_hits`
fiksuoja abu rodiklius:

| Rodiklis | Rezultatas per penkis ėjimus | Priežastis |
| --- | --- | --- |
| Pataikymų į katalogo talpyklą dažnis | 2 iš 5 pirmojo puslapio skaitymų | Dėl galiojimo pabaigos ir sąrašo pakeitimo duomenys gaunami iš naujo. |
| Stabilus užklausos priešdėlis | 1 unikalus priešdėlis | Katalogo turinys nepasikeitė, todėl pakartotinai gautas katalogas atvaizduojamas tais pačiais baitais. |
| Priešdėlis su gavimo laiko žyma | 5 unikalūs priešdėliai | Viena kintanti reikšmė neleidžia pakartotinai naudoti užklausų talpyklos net ir tada, kai pataikoma į talpyklą. |

Mažas pataikymų į katalogo talpyklą dažnis nebūtinai reiškia, kad nepavyks pakartotinai naudoti užklausų talpyklos, o
didelis dažnis to negarantuoja. Praktika: modelio tekstą pateikite remdamiesi tik katalogo turiniu,
stabilia tvarka, o laiko žymas ir užklausų ID palikite už užklausos
priešdėlio ribų. Užklausų talpykla priklauso modelio teikėjui,
o ne MCP; ši laboratorinė užduotis nekviečia modelio ir nematuoja teikėjo talpyklos.

### Įrodykite, kad izoliavimo testas gali nepavykti

Praktika: parašę izoliavimo testą, sugadinkite jo tikrinamą kodą ir
patikrinkite, ar testas nepavyksta dėl numatytos priežasties. Faile
[client.py](../../../../04-PracticalImplementation/caching/client.py)pakeiskite `cache_partition()` taip, kad
visiems kontekstams būtų grąžinama ta pati eilutė, tada paleiskite:

```powershell
python -m pytest -q -p no:cacheprovider `
  ..\samples\python\tests\test_caching.py -k caller_switch
```

Dabar Bobas gauna talpykloje saugomą Alisos profilį, todėl testas nepavyksta. Išvestyje
pateikiama:

```text
AssertionError: assert 'Profile for ... (response 1)' == 'Profile for bob (response 2)'
  - Profile for bob (response 2)
  + Profile for alice (response 1)
```

Atšaukite pakeitimą ir prieš tęsdami dar kartą paleiskite testą. Jei testas
vis tiek sėkmingas naudojant pastovų skaidinį, jis neįrodo, kad skambintojai atskirti.

## Patikrinkite veikimą

„ [talpyklos testai](../../../../04-PracticalImplementation/samples/python/tests/test_caching.py) naudoja tikrus SDK
klientus, kurie veikia su šiuo serveriu. Užuot laukę, jie naudoja bandomąjį laikrodį. Testai
patikrina, kad:

- Sąrašo užuomina paisoma, kol tiksliai `ttlMs` praeina nurodytas laikas, tada sąrašas gaunamas iš naujo.
- Tęstiniai puslapiai visada pasiekia serverį, o pasenęs žymeklis pašalina iš talpyklos
  pirmąjį puslapį.
- `ttlMs: 0`, `refresh`ir `bypass` veikia taip, kaip aprašyta pirmiau pateiktoje lentelėje.
- Naudojant bendrą saugyklą, antrasis subjektas privačius rezultatus gauna iš naujo. Kai abiejuose klientuose įjungta
  `share_public` funkcija, viešieji rezultatai naudojami pakartotinai, o
  privatūs – ne.
- Tas pats subjektas pakartotinai naudoja privatų įrašą tik tada, kai autorizavimo
  kontekstas sutampa. Sumažintos aprėptys, pasukti kredencialai, pakeista politikos versija
  arba kitas nuomininkas visada priverčia duomenis skaityti iš naujo, net jei įjungta `share_public=True`.
- Šaltas, šiltas ir pasibaigusio galiojimo skaitymas, skirtingi žymekliai, skambintojo pakeitimas, sąrašo
  pakeitimas, ištekliaus atnaujinimas ir MRTR etapai siunčia tiksliai tiek užklausų, kiek nurodyta
  [užklausų skaičiaus lentelėje](#count-the-requests-that-reach-the-server).
- Užklausos priešdėlio stabilumas matuojamas atskirai nuo pataikymų į katalogo talpyklą
  dažnio: per penkis ėjimus naudojamas vienas priešdėlis, nors talpyklos pataikymų buvo tik du.
- Dokumentuotas klientas išveda anksčiau parodytą rezultatą.

„ [puslapių ėjimo testai](../../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) patikrina, kad
tuščias žymeklis ir praleistas žymeklis tvarkomi atskirai.

Iš šio katalogo paleiskite Python testų rinkinį:

```powershell
python -m pytest -q -p no:cacheprovider ..\samples\python\tests
```

Jei norite tuos pačius scenarijus paleisti TypeScript, vadovaukitės
[TypeScript portu](typescript/README.md).

## Tęskite mokymąsi

**Patikrinkite:** Serveris grąžina `ttlMs: 300000` skirtą `tools/list`reikšmę. Ar jūsų
klientas turėtų iškviesti `tools/list` kas penkias minutes? Ne. TTL nurodo, kiek laiko
jo kopija išlieka aktuali. Kai sąrašo prireikia kitą kartą ir kopija jau pasenusi, gaukite jį iš naujo.
Pasenusią kopiją gaukite iš naujo.

Toliau sužinokite, kaip pakeitimų įvykiai leidžia atsisakyti apklausų, ir peržiūrėkite
[prenumeratų pamoką](../../03-GettingStarted/19-subscriptions/README.md)arba
grįžkite prie [praktinio įgyvendinimo](../README.md).

## Šaltinių kilmė

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/client/caching.py`,
  `src/mcp/client/client.py`ir `src/mcp/server/caching.py`.
- `@modelcontextprotocol/client@2.4.0` ir `@modelcontextprotocol/server@2.4.0`
  skirtą [TypeScript portą](typescript/README.md).
- [Talpyklos specifikacija](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
  ir [2026-07-28 pakeitimų žurnalas](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
- [Puslapių ėjimo specifikacija](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/pagination).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->