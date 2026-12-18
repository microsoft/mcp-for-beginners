# Mag-cache ng katalogo nang hindi ibinabahagi ang data ng tenant

Tinutukan ng araling ito ang [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Antas:** Panggitna. **Tinatayang oras:** 45–60 minuto, hindi kasama ang pagse-set up
at pag-download. Gamitin ang CPython `3.13.17` at ang opisyal na `mcp` SDK `2.3.0`.

Bago magsimula, kumpletuhin ang [aralin tungkol sa pagination](../pagination/README.md).
Iisa ang konsepto ng katalogo at mga command na ginagamit dito.

Alamin kung paano ipinapaalam ng server sa mga client kung gaano katagal mananatiling bago ang resulta at kung sino ang maaaring
gumamit nito muli. Pagkatapos, tingnan kung paano naghahatid ang SDK client ng mga paulit-ulit na pagbasa mula sa cache. Ang
maipapatakbong [server](../../../../04-PracticalImplementation/caching/server.py) at [client](../../../../04-PracticalImplementation/caching/client.py) ay gumagamit ng opisyal na SDK.
Ang [TypeScript port](typescript/README.md) ay nagpapatakbo ng parehong mga sitwasyon gamit ang
TypeScript SDK.

## Mga layunin sa pagkatuto

- Itakda ang `ttlMs` at `cacheScope` sa isang resulta, o kunin ang mga ito mula sa pahiwatig na para sa buong server.
- Hulaan kung aling mga tawag ng client ang makararating sa server at alin ang ihahatid mula sa cache,
  at patunayan ito sa pamamagitan ng pagbibilang ng mga request.
- Pumili ng mga `cache_mode` value para sa isang tawag: `use`, `refresh`, o `bypass`.
- Panatilihin ang mga pribadong resulta sa iisang konteksto ng awtorisasyon kapag
  pinagsasaluhan ang cache store.
- Balewalain ang entry na bago pa sana kapag may dumating na abiso ng pagbabago, at huwag kailanman i-cache ang
  maraming round-trip na (MRTR) retry.
- Sukatin nang magkahiwalay ang pagiging pare-pareho ng prompt prefix at ang hit rate ng catalog cache.

## Bakit mag-cache?

Madalas humihingi ang client ng parehong listahan o resource: bago ang bawat
pagliko ng model, pagkatapos muling kumonekta, o kapag nagbukas ang user ng panel. Kung hindi nagbago ang sagot,
sayang ang oras at kapasidad ng server sa bawat request. Pinahihintulutan ng
[espesipikasyon sa pag-cache](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
(SEP-2549) ang server na magdagdag ng dalawang pahiwatig sa isang kumpletong resulta:

| Field | Kahulugan | Halimbawa sa araling ito |
| --- | --- | --- |
| `ttlMs` | Ilang millisecond maaaring ituring ng client na bago pa ang resulta. `0` ay nangangahulugang luma na agad. | Listahan ng katalogo: `60000`. Live na status: `0`. |
| `cacheScope` | `"public"` kung walang data na partikular sa user ang resulta, `"private"` kung mayroon. | Mga item sa katalogo: `public`. Profile: `private`. |

Dapat **isama** ng mga server ang mga pahiwatig na ito sa kumpletong resulta mula sa
`server/discover`, sa apat na method ng listahan, at `resources/read`. Ang
`input_required` resulta mula sa palitan na may
[maraming round-trip](../../03-GettingStarted/18-multi-round-trip/README.md)
ay hindi maaaring i-cache.

### Hindi agwat ng polling ang TTL

Isipin ang `ttlMs` bilang petsang pinakahuling dapat gamitin, hindi bilang alarm clock. Sinusuri ng client ang
pagkabago kapag kailangan nito ang data at kumukuha lamang ulit nito kung luma na ang kopya.
Sinasabi ng espesipikasyon na **HINDI DAPAT** ituring ng mga client ang TTL bilang agwat ng polling
na nagpapasimula ng awtomatikong pagkuha ulit sa background. Kung pipiliing mag-poll ang mga
implementasyon **DAPAT** gamitin ng mga ito ang jitter at backoff.

Sinusuri ng cold, warm at expired na pagsubok ang asal na ito: kapag nag-expire ang isang entry,
hindi nagbabago ang bilang ng request hangga't hindi binabasa muli ng code mo ang entry.

## Patakbuhin ang kumpletong halimbawa

Mula sa direktoryong ito, gamitin ang Python `3.13.17`:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r ..\samples\python\requirements-test.txt
python client.py
python -m pytest -q ..\samples\python\tests
```

Sinasimulan ng client ang server bilang subprocess, binabasa nang higit sa
isang beses ang ilang resource, at ipinapakita ang mga ibinalik. May numerong dala ang bawat tugon ng server na
tumataas sa bawat pagbasa na umaabot sa server. Kapag magkapareho ang numero, ibig sabihin ay
inihatid ng client ang pagbasa mula sa cache:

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

Naka-indent sa mas maraming linya ang aktuwal na output. Ganito ito basahin:

- Cache hit ang ikalawang pagbasa sa item, kaya inuulit nito ang tugon 1.
- Ang live na status ay may `ttlMs: 0`, kaya umaabot sa server ang parehong pagbasa.
- Gumagamit ang ikatlong pagbasa sa profile ng `cache_mode="refresh"`. Kinukuha nito ang tugon 5
  at iniimbak ito, kaya ginagamit muli ng ikaapat na pagbasa ang tugon 5.

Kung hinaharang ng PowerShell ang pag-activate, patakbuhin ang `.\.venv\Scripts\python.exe` sa halip
ng `python` para sa bawat command.

## Unawain ang server

[server.py](../../../../04-PracticalImplementation/caching/server.py) ay gumagamit ng low-level SDK `Server` at nagtatakda ng mga pahiwatig sa dalawang
paraan:

- **Pahiwatig para sa buong server.** `cache_hints={"resources/list": CacheHint(ttl_ms=60000, scope="public")}`
  ang nagtatakda ng dalawang field sa bawat `resources/list` page. Inaatas ng espesipikasyon na gumamit ang
  bawat page ng iisang listahan ng parehong `cacheScope`, at pinananatili itong pare-pareho ng pahiwatig para sa buong server.
  kaya nananatili itong ganoon.
- **Mga value para sa bawat resulta.** Ibinabalik ng `resources/read` handler ang `ttl_ms` at
  `cache_scope` sa bawat `ReadResourceResult`, dahil magkakaiba ang kailangang value ng bawat URI. Laging nangingibabaw ang field na itinakda ng handler kaysa sa pahiwatig para sa buong server.
  May magkakaibang value ang bawat URI. Laging mananaig ang field na itinakda ng handler kaysa sa pahiwatig para sa buong server.
  pahiwatig.

| Resource | `ttlMs` | `cacheScope` | Dahilan |
| --- | --- | --- | --- |
| `catalog://items/001`–`003` | `300000` | `public` | Pareho ito para sa lahat at bihirang magbago. |
| `account://profile` | `30000` | `private` | Nakadepende ang nilalaman sa kung sino ang nagtatanong. |
| `status://live` | `0` | `private` | Nagbabago sa bawat pagbasa. |
| `report://export` | `30000` | `private` | Humihingi muna ng format sa pamamagitan ng palitang may maraming round-trip. Hindi ito kailanman ini-cache ng client, anuman ang sabihin ng mga pahiwatig. |

`resources/list` ibinabalik ang anim na resource na ito nang tig-tatlo, kaya ang ikalawang
page ay may cursor na `catalog-v1:3`. Binabanggit sa profile at ulat ang
tumatawag na `build_server(caller=...)` tumatanggap. Kumakatawan ang argumentong iyon sa
pagkakakilanlang nireresolba ng authentication middleware mo; nakatakda ito bilang "ang
naka-sign in na user".

Piliin ang `public` lamang kapag walang nilalamang partikular sa tumatawag ang resulta.
Maaaring maghatid ang isang shared gateway o proxy ng pampublikong resulta sa sinumang user, kahit na
naka-authenticate ang orihinal na request.

## Unawain ang client

Nagka-cache ang SDK `Client` bilang default. `Client(server, mode="2026-07-28")` Gumagamit ito ng
pribadong in-memory store para sa client na iyon at sinusunod ang mga pahiwatig ng server. Panatilihing pare-pareho ang konteksto ng awtorisasyon sa buong buhay ng client, kahit walang
shared store. Ipasa ang
upang i-off ang pag-cache. `cache=None` upang i-off ang pag-cache.

Ang mga sumusunod lang ang ini-cache ng client:

- Ang **unang page** ng `tools/list`, `prompts/list`, `resources/list`, at
  `resources/templates/list`. Laging umaabot sa server ang mga continuation page na may cursor. Binibilang na cursor ang cursor na walang laman na string, hindi ito ang unang
  page.
  page.
- `resources/read` mga resulta, na nakatala ayon sa URI.

Ang tawag na nagpapasa ng `meta` ay laging umaabot sa server at pagkatapos ay pinapalitan ang
naka-cache na entry.

### Huwag kailanman i-cache ang MRTR retry

Sinasagot ng [palitan na may maraming round-trip](../../03-GettingStarted/18-multi-round-trip/README.md)
ang isang request gamit ang `resultType: "input_required"`, pagkatapos ay nagre-retry ang client
gamit ang `inputResponses` at `requestState`. Sinasabi ng espesipikasyon na ang mga pansamantalang
resultang may `resultType: "input_required"` ay hindi maaaring i-cache at walang dalang
mga pahiwatig sa pag-cache. Sinasabi rin nito na hindi
dapat i-cache ang mga resultang nalilikha sa pag-retry ng request sa pamamagitan ng mekanismo ng mga request na may maraming round-trip—ibig sabihin, mga request na may dalang
`inputResponses` o `requestState`—**HINDI DAPAT** i-cache ang mga ito dahil nakadepende ang mga ito sa
mga input na wala sa cache key.

`report://export` ipinapakita kung bakit. May dala ang huling resulta na `ttlMs: 30000` at
`cacheScope: "private"`, pero nakadepende ang teksto sa format na pinili ng user.
Kung ini-cache ito ng client batay lang sa URI, gagamitin muli sa susunod na pagbasa ang
naunang sagot nang hindi muling nagtatanong.

Sinusunod na ng Python SDK client ang tuntuning ito. Hindi nito kailanman ini-cache ang resultang
nakuha sa pamamagitan ng `input_required`, at laging umaabot sa server ang tawag na sinimulan mo gamit ang
`input_responses` o `request_state` nang hindi binabasa o sinusulatan ang cache.
Bawat round ay binibilang na totoong request: apat na beses na umaabot sa server ang dalawang
pagbasa sa `report://export` .

### Pumili ng mode ng cache

Tumatanggap ang bawat tawag na maaaring i-cache ng isang `cache_mode`:

| `cache_mode` | Binabasa ba ang cache? | Isinusulat ba ang cache? | Gamitin kapag |
| --- | --- | --- | --- |
| `"use"` (default) | Oo | Oo | Mga karaniwang pagbasa. |
| `"refresh"` | Hindi | Oo | Alam mong nagbago ang data, halimbawa pagkatapos ng sarili mong pagsulat. |
| `"bypass"` | Hindi | Hindi | Kailangan mo ng minsanang bagong sagot nang hindi ginagalaw ang cache. |

### Kapag inaalis ang mga entry

Hindi lang TTL ang dahilan kung bakit nagiging luma ang isang entry. Inaalis din ng client ang:

- Unang page ng listahan kapag nagbalik ang continuation cursor ng `-32602`
  (`Invalid Params`). Sinasabi ng espesipikasyon na kung maging
  invalid ang cursor, **DAPAT** itapon ng client ang lahat ng naka-cache na page at kunin muli ang mga ito mula
  sa simula.
- Listahan o resource kapag dumating sa isang
  `subscriptions/listen` stream ang katugmang event ng pagbabago. Ipinapakita ng aralin tungkol sa
  [mga subscription](../../03-GettingStarted/19-subscriptions/README.md)
  ang mismong stream.

### Alisin sa cache kapag may abiso ng pagbabago

Sinasabi ng espesipikasyon na kapag natanggap ang nauugnay na abiso habang bago pa ang naka-cache na tugon,
pinawawalang-bisa ng abiso ang **naka-cache na** tugon
at dapat itong ituring na luma na agad. Sa `2026-07-28`, dumarating ang mga abiso ng pagbabago sa isang
stream, kaya matatanggap mo lang ang mga ito `subscriptions/listen` habang bukas ang isang
block. `client.listen(...)` block.

Awtomatiko ang **pagpapawalang-bisa**. sa Python SDK. Hindi ka sumusulat ng anumang
code para mag-alis ng entry. Habang bukas ang listen stream, inaalis ng client ang mga katugmang entry bago matanggap ng loop mo ang event:
bago matanggap ng loop mo ang event:

| Event | Mga entry na inaalis ng SDK |
| --- | --- |
| Nagbago ang listahan ng mga tool | Ang naka-cache na `tools/list` unang page. |
| Nagbago ang listahan ng mga prompt | Ang naka-cache na `prompts/list` unang page. |
| Nagbago ang listahan ng mga resource | Ang naka-cache na `resources/list` at `resources/templates/list` unang page. Hindi inaalis ng pagbabago sa listahan ang mga `resources/read` entry. |
| Na-update ang resource | Ang naka-cache na `resources/read` entry para lang sa URI na iyon. |

Kaya eksaktong isang beses na umaabot sa server ang susunod na pagbasa pagkaraan ng event, at
nagiging warm muli ang kasunod na pagbasa. Kung sa ibang paraan mo malaman ang tungkol sa pagbabago,
gaya ng webhook, ipasa ang `cache_mode="refresh"` sa susunod na pagbasa.

`build_server(bus=...)` Nag-uugnay ang `subscriptions/listen` ng handler sa isang
in-memory event bus, para makapaglabas ng pagbabago ang mga pagsubok habang bago pa ang isang entry.
bago pa ang isang entry.

## Ligtas na magbahagi ng cache store

Dapat paghiwalayin ng gateway o host na maraming user at nagbabahagi ng store ang mga **konteksto ng
awtorisasyon**, hindi lang ang mga user. Maaaring magkaiba ang mga saklaw, tenant,
kredensyal o epektibong pahintulot ng iisang subject. Sinasabi ng espesipikasyon na ang mga pribadong
cache **ay hindi dapat** ibahagi sa magkakaibang konteksto ng awtorisasyon, kabilang ang
magkakaibang access token.

Ginagawa ng `AuthorizationContext` helper sa [client.py](../../../../04-PracticalImplementation/caching/client.py) ang isang partition
mula sa issuer, subject, tenant, audience, epektibong mga scope, pagkakakilanlan ng kredensyal
at rebisyon ng patakaran sa awtorisasyon. Inaayos nito ang pagkakasunod-sunod ng mga scope bago i-hash
ang mga field, kaya hindi binabago ng pagkakasunod-sunod ng scope ang partition.

Gumagamit ang maipapatakbong halimbawang ito ng configuration ng **mga test fixture**, hindi ng totoong
authentication. Sa isang application, kunin ang bawat field mula sa pinagkakatiwalaang
authentication at authorization middleware pagkatapos nitong beripikahin ang kredensyal
at resolbahin ang mga epektibong pahintulot:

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

- `partition` ay kailangan kapag gumagamit ng custom store. Huwag kailanman gamitin lang ang
  ID ng principal, o magtiwala sa `clientInfo`, argumento ng tool o hindi napatunayang mga claim ng token para
  piliin ito. Hindi bineberipika ng pagha-hash ng mga field ang mga kredensyal o nagbibigay ng pahintulot.
- `credential_id` ay isang di-publikong identifier na itinatalaga ng pinagkakatiwalaang middleware sa
  isang napatunayang kredensyal. Palitan ito kapag iniikot ang token, kahit hindi nagbabago ang subject
  at mga scope. Huwag maglagay ng bearer token sa mga cache key o log.
- `policy_revision` nagbabago kapag nagbago ang epektibong awtorisasyon, gaya ng
  pagbawi ng pahintulot nang walang bagong token. Gumagamit ang halimbawang ito ng patakarang batay sa scope; isama ang iba pang role o claim na pinagdedependehan ng
  patakaran mo, o
  i-off ang muling paggamit ng cache kung hindi mo maaasahang matutukoy ang magkakatumbas na konteksto.
- Bumuo ng bagong `Client` gamit ang bagong partition tuwing magbabago ang **alinman** sa mga
  field ng konteksto, kabilang ang pagbawas ng mga scope para sa parehong subject.
  Huwag gamitin muli ang lumang client pagkatapos ng pagbabago sa awtorisasyon.
- `target_id` tumutukoy sa server. Kailangan ito kapag gumagamit ng custom na store kung
  hindi URL ang server, halimbawa ay isang stdio subprocess.

Mag-authenticate at mag-authorize bago maghanap ng naka-cache na pribadong data. Ang TTL
ay hindi nagpapahaba sa bisa ng credential, at `cacheScope` hindi pinapalitan ng
mga kontrol sa access sa bawat resource. Mga fixture ang profile text at mga value ng context sa lab na ito;
hindi nagpapatupad ang lab ng token validator o permission service.

> [!WARNING]
> `share_public=True` naghahatid ng mga entry na minarkahan ng server bilang `"public"` sa bawat
> partition na nag-e-enable rin nito. I-enable lang ito para sa mga server na pinagkakatiwalaan mong
> lagyan ng tamang label ang mga resulta. Malalantad sa ibang user ang pribadong resultang maling nalagyan ng label
> sa pagitan ng mga user. Hindi kailanman pinagsasaluhan ang mga pribadong entry, anuman ang setting na ito.

## Bilangin ang mga kahilingang nakararating sa server

Maaaring pumasa ang isang cache test na sumusuri lang sa estado ng client kahit tumatawag pa rin ang client
sa server, o naghahatid ng data ng isang tumatawag sa iba. Itinatala ng server ng lab na ito
ang bawat kahilingang natatanggap ng mga handler nito, bilang `(method, cursor or
URI)` mga pares sa `Counters.requests`. Pinananatili ng TypeScript port ang parehong tala
sa `RequestLog`. Sinusuri ng bawat test ang talaang iyon at gumagamit ng test clock
sa halip na maghintay na mag-expire ang TTL.

| Sitwasyon | Mga kahilingang nakararating sa server | Python test | TypeScript test |
| --- | --- | --- | --- |
| Unang pagbasa | 1 | `test_cold_warm_and_expired_reads_count_server_requests` | `cold, warm and expired reads count server requests` |
| Muling pagbasa habang pasok pa sa TTL | 0 dagdag | Parehong test | Parehong test |
| Pagbasa matapos mag-expire | 1 dagdag sa susunod na pagbasa. Walang ipinadadala ang pag-expire lang. | Parehong test | Parehong test |
| Magkakaibang cursor | 1 para sa unang pahina, at pagkatapos ay 1 sa bawat tawag para sa pagpapatuloy, kahit ulitin ang cursor | `test_each_distinct_cursor_reaches_the_server` | `the first-page walk is cached and each explicit cursor reaches the server` |
| Walang laman na cursor `""` | 1, ipinadala bilang cursor. Hindi inihahatid ang naka-cache na unang pahina. | Parehong Python test, at [test_pagination.py](../../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) | `an empty cursor reaches the server and a refresh restarts from the first page` |
| Pagpalit ng tumatawag sa isang shared na store | 1 sa bawat konteksto ng awtorisasyon para sa pribadong profile, kaya 2 para sa dalawang tumatawag. Hindi kailanman nakikita ng sinuman sa kanila ang entry ng isa pa. | `test_caller_switch_never_serves_another_contexts_private_entry` | `a caller switch never serves another context's private entry` |
| Nagbago ang listahan ng mga resource habang sariwa pa ang listahan | 1 dagdag, isang beses lang. Mainit na muli ang mga susunod na pagbasa, at nananatiling naka-cache ang mga nabasang entry. | `test_list_changed_invalidates_a_fresh_entry_once` | `a list change invalidates a fresh list entry once` |
| Na-update ang resource | 1 dagdag para lang sa URI na iyon | `test_resource_updated_invalidates_only_that_uri` | `a resource update invalidates only that URI` |
| MRTR exchange o muling pagsubok na may seed | Sa bawat round, sa bawat pagkakataon: 2 sa bawat nakumpletong pagbasa, 1 sa bawat muling pagsubok na may seed | `test_mrtr_results_and_seeded_retries_are_never_cached` | `MRTR rounds and seeded retries are never cached` |

Ang [TypeScript port](typescript/README.md) ay may ilang pagkakaiba na makikita mo
sa mga bilang. Binabasa ng client nito ang bawat pahina sa isang tawag na walang cursor at nagka-cache ng pinagsamang listahan, kaya nagpapadala ng dalawang
`listResources()` kahilingan ang unang pagbasa sa listahan. Hindi nito inaalis sa cache ang mga naka-cache na pahina kapag may
kaya mano-manong nire-refresh ng lab ang `-32602`mga ito. Nagka-cache rin ang
nito ng resultang nakuha sa pamamagitan ng `readResource()` kaya isinasagawa ng TypeScript lab ang mga MRTR round sa labas ng cache.
`input_required`Sukatin nang magkahiwalay ang katatagan ng prefix ng prompt

### Makakatipid ng MCP request ang cache hit sa catalog. Iba naman ang natitipid ng prompt cache ng model provider: nagagamit nitong muli ang gawain kapag eksaktong pareho sa byte ang simula ng prompt sa nauna. Magkaibang bilang ang mga ito, kaya

sukatin ang mga ito nang magkahiwalay.
Ine-render ng
client.py
ang catalog para sa prompt ng isang model gamit ang

[. Pinananatili nito ang pagkakasunod-sunod ng server at inaalis ang](../../../../04-PracticalImplementation/caching/client.py) anumang nagbabago sa bawat pagkuha. Sa limang turn ng model
`catalog_prompt_prefix()`una, mainit, nag-expire,
pagkatapos ng pagbabago sa listahan, saka mainit muli (itinatala nito ang dalawang bilang:
Sukat),
`test_prompt_prefix_stability_is_measured_separately_from_cache_hits`
Resulta sa limang turn

| Dahilan | Rate ng cache hit sa catalog | 2 sa 5 pagbasa sa unang pahina |
| --- | --- | --- |
| Pinipilit ng pag-expire at pagbabago sa listahan na kunin itong muli. | Matatag na prefix ng prompt | 1 natatanging prefix |
| Hindi nagbago ang nilalaman ng catalog, kaya pareho pa rin ang mga byte na ini-render kapag kinuhang muli. | Prefix na may timestamp ng pagkuha | 5 natatanging prefix |
| Sinisira ng isang pabagu-bagong value ang muling paggamit ng prompt cache, kahit may cache hit. | Hindi kailangang makaapekto sa muling paggamit ng prompt cache ang mababang rate ng cache hit sa catalog, at | hindi rin ito ginagarantiyahan ng mataas na rate. Pagsasanay: mag-render ng text na nakikita ng model mula lang sa nilalaman ng catalog, sa matatag na pagkakasunod-sunod, at huwag isama sa prefix ng prompt ang mga timestamp at request ID. Sa model provider nakasalalay ang prompt caching, |

hindi sa MCP, at walang tinatawagan na model o sinusukat na cache ng provider ang lab na ito.
Patunayang puwedeng pumalya ang isolation test
Pagsasanay: pagkatapos magsulat ng isolation test, sirain ang code na pinoprotektahan nito at
tingnan kung pumapalya ang test sa inaasahan mong dahilan. Sa
client.py

### , gawin itong

magbalik ng parehong string para sa
bawat konteksto, saka patakbuhin ang:
[Makakatanggap na ngayon si Bob ng naka-cache na profile ni Alice, at pumapalya ang test. Kasama sa output ang:](../../../../04-PracticalImplementation/caching/client.py)Ibalik ang pagbabago at patakbuhin muli ang test bago magpatuloy. Hindi nagpapatunay na naihihiwalay ang mga tumatawag ang test na pumapasa pa rin kapag pare-pareho ang partition. `cache_partition()` I-validate ang gawi
Pinapatakbo ng

```powershell
python -m pytest -q -p no:cacheprovider `
  ..\samples\python\tests\test_caching.py -k caller_switch
```

mga caching test
ang mga totoong SDK

```text
AssertionError: assert 'Profile for ... (response 1)' == 'Profile for bob (response 2)'
  - Profile for bob (response 2)
  + Profile for alice (response 1)
```

client laban sa server na ito. Gumagamit ang mga ito ng test clock sa halip na maghintay. Tinitiyak ng mga ito na:
Iginagalang ang pahiwatig ng listahan hanggang eksaktong

## lumipas, saka ito kinukuha muli.

Palaging nakararating sa server ang mga continuation page, at inaalis sa cache ng lumang cursor ang unang pahina. [, at](../../../../04-PracticalImplementation/samples/python/tests/test_caching.py) gumagana ayon sa paglalarawan sa talahanayan sa itaas.
Sa isang shared na store, kinukuha muli ng ikalawang principal ang mga pribadong resulta. Kapag naka-enable ang
sa parehong client, nagagamit muli ang mga pampublikong resulta pero

- hindi ang mga pribado. `ttlMs` Muling ginagamit ng parehong subject ang pribadong entry kung pareho ang konteksto ng awtorisasyon. Pinipilit ng mas limitadong saklaw, napalitang credential, nagbagong rebisyon ng patakaran o ibang tenant ang sariwang pagbasa, kahit may
- Ang una, mainit at nag-expire na pagbasa, magkakaibang cursor, pagpalit ng tumatawag, pagbabago sa listahan, pag-update ng resource at MRTR round ay nagpapadala ng eksaktong bilang ng mga kahilingang nasa
  talahanayan ng bilang ng kahilingan
- `ttlMs: 0`, `refresh`Hiwalay na sinusukat ang katatagan ng prefix ng prompt at ang rate ng cache hit sa catalog: iisang prefix sa limang turn, samantalang dalawa lang sa mga ito ang may cache hit. `bypass` Ini-print ng nakadokumentong client ang output na ipinakita kanina.
- Tinitiyak ng
  `share_public` mga pagination test
  na
- magkahiwalay ang paghawak sa cursor na walang laman at sa hindi ibinigay na cursor.
  Mula sa direktoryong ito, patakbuhin ang Python suite:
  Para patakbuhin ang parehong mga sitwasyon sa TypeScript, sundin ang `share_public=True`.
- TypeScript port
  Magpatuloy sa pag-aaral
  [Suriin](#count-the-requests-that-reach-the-server).
- Nagbabalik ang isang server ng
  para sa
- . Dapat bang tawagan ng iyong

client ang server [tuwing limang minuto? Hindi. Sinasabi ng TTL kung gaano](../../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) katagal na mananatiling sariwa ang kopya ng client. Kunin itong muli kapag kailangan mo ulit ang listahan at lipas na ang
kopya.

Susunod, alamin kung paano pinapalitan ng mga event ng pagbabago ang polling sa aralin tungkol sa

```powershell
python -m pytest -q -p no:cacheprovider ..\samples\python\tests
```

mga subscription
[, o](typescript/README.md).

## bumalik sa

**praktikal na implementasyon:** Pinagmulan ng code `ttlMs: 300000` , at `tools/list`at
para sa `tools/list` TypeScript port
Espesipikasyon ng caching
at ang

changelog noong 2026-07-28
[Espesipikasyon ng pagination](../../03-GettingStarted/19-subscriptions/README.md)ay nagbibigay ng resulta
ibinabalik [ay nagbibigay ng pahiwatig](../README.md).

## at nagpapatupad

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/client/caching.py`,
  `src/mcp/client/client.py`kapwa `src/mcp/server/caching.py`.
- `@modelcontextprotocol/client@2.4.0` para `@modelcontextprotocol/server@2.4.0`
  at/o [at/o](typescript/README.md).
- [sa](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
  para [kasama ang](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
- [sa](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/pagination).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->