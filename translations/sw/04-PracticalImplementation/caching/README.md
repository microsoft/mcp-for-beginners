# Hifadhi katalogi kwenye kashe bila kushiriki data ya mpangaji

Somo hili linalenga [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Kiwango:** Cha kati. **Muda unaokadiriwa:** Dakika 45–60, bila kujumuisha usanidi
na vipakuliwa. Tumia CPython `3.13.17` na SDK rasmi ya `mcp` SDK `2.3.0`.

Kabla ya kuanza, kamilisha somo la [kurasa zinazofuata](../pagination/README.md).
Linatumia wazo lilelile la katalogi na amri zilezile.

Jifunze jinsi seva inavyowaambia wateja kwa muda gani matokeo yatabaki mapya na ni nani anayeweza
kuyatumia tena. Kisha tazama mteja wa SDK akitoa majibu ya usomaji unaojirudia kutoka kwenye kashe yake. Seva inayoweza
kuendeshwa [ya](../../../../04-PracticalImplementation/caching/server.py) na [mteja](../../../../04-PracticalImplementation/caching/client.py) zinatumia SDK rasmi.
Toleo la [TypeScript](typescript/README.md) linaendesha matukio yaleyale kwa kutumia
SDK ya TypeScript.

## Malengo ya kujifunza

- Weka `ttlMs` na `cacheScope` kwenye matokeo, au zijaze kutokana na kidokezo cha jumla cha seva.
- Tabiri ni miito ipi ya mteja inayofika kwenye seva na ipi inayojibiwa kutoka kwenye kashe,
  na uthibitishe hilo kwa kuhesabu maombi.
- Chagua thamani za `cache_mode` kwa mwito mmoja: `use`, `refresh`, au `bypass`.
- Weka matokeo ya faragha ndani ya muktadha mmoja wa uidhinishaji wakati hifadhi ya kashe
  inashirikiwa.
- Batili ingizo jipya kwenye kashe arifa ya mabadiliko inapowasili, na usiwahi kuweka kwenye kashe
  jaribio la (MRTR) lenye safari nyingi za kwenda na kurudi.
- Pima uthabiti wa kiambishi awali cha kidokezo kando na kiwango cha matokeo yaliyopatikana kwenye kashe ya katalogi.

## Kwa nini utumie kashe?

Mteja mara nyingi huomba orodha au rasilimali ileile mara nyingi: kabla ya kila
zamu ya modeli, baada ya kuunganisha tena, au mtumiaji anapofungua paneli. Ikiwa jibu
halijabadilika, kila ombi hupoteza muda na uwezo wa seva. Maelezo ya
[uwekaji akiba](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
(SEP-2549) huruhusu seva kuambatanisha vidokezo viwili kwenye matokeo kamili:

| Sehemu | Maana | Mfano katika somo hili |
| --- | --- | --- |
| `ttlMs` | Idadi ya milisekunde ambazo mteja anaweza kuchukulia matokeo kuwa bado ni mapya. `0` humaanisha kuwa yamepitwa na wakati mara moja. | Orodha ya katalogi: `60000`. Hali ya moja kwa moja: `0`. |
| `cacheScope` | `"public"` ikiwa matokeo hayana data maalum ya mtumiaji, `"private"` ikiwa yanayo. | Vipengee vya katalogi: `public`. Wasifu: `private`. |

Seva **lazima** zijumuishe vidokezo hivi kwenye matokeo kamili kutoka kwa
`server/discover`, mbinu nne za orodha, na `resources/read`. Matokeo ya
`input_required` kutoka kwa
[mabadilishano yenye safari nyingi za kwenda na kurudi](../../03-GettingStarted/18-multi-round-trip/README.md)
hayahifadhiwi kwenye kashe.

### TTL si muda wa kupiga kura mara kwa mara

Chukulia `ttlMs` kuwa tarehe ya mwisho wa ubora, si saa ya kengele. Mteja hukagua
ubichi inapohitaji data na kuipata tena tu ikiwa nakala imepitwa na wakati.
Vipimo vinasema kuwa wateja **HAWAPASWI** kuchukulia TTL kama muda wa kupiga kura mara kwa mara
unaosababisha upataji upya wa kiotomatiki chinichini. Utekelezaji unaochagua
kupiga kura mara kwa mara **LAZIMA** utumie ucheleweshaji nasibu na ongezeko la muda wa kusubiri.

Jaribio la hali ya baridi, ya joto na iliyoisha muda wake hukagua hili: ingizo linapoisha muda wake,
idadi ya maombi haibadiliki hadi msimbo wako usome ingizo hilo tena.

## Endesha mfano kamili

Kutoka kwenye saraka hii, tumia Python `3.13.17`:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r ..\samples\python\requirements-test.txt
python client.py
python -m pytest -q ..\samples\python\tests
```

Mteja huanzisha seva kama mchakato mdogo, husoma baadhi ya rasilimali zaidi ya
mara moja, na kuchapisha kilichorejeshwa. Kila jibu la seva hubeba nambari inayoongezeka
kwa kila usomaji unaofika kwenye seva. Nambari inayojirudia humaanisha kuwa
mteja alitoa usomaji huo kutoka kwenye kashe yake:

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

Matokeo halisi yamepangwa kwa nafasi za ndani kwenye mistari zaidi. Yasome hivi:

- Usomaji wa pili wa kipengee umepatikana kwenye kashe, kwa hiyo unarudia jibu la 1.
- Hali ya moja kwa moja ina `ttlMs: 0`, kwa hiyo usomaji wote wawili hufika kwenye seva.
- Usomaji wa tatu wa wasifu hutumia `cache_mode="refresh"`. Hupata jibu la 5
  na kulihifadhi, kwa hiyo usomaji wa nne hutumia tena jibu la 5.

Ikiwa PowerShell itazuia uanzishaji, endesha `.\.venv\Scripts\python.exe` badala ya
kwa kila amri. `python` kwa kila amri.

## Elewa seva

[server.py](../../../../04-PracticalImplementation/caching/server.py) hutumia SDK ya kiwango cha chini `Server` na kuweka vidokezo kwa
njia mbili:

- **Kidokezo cha jumla cha seva.** `cache_hints={"resources/list": CacheHint(ttl_ms=60000, scope="public")}`
  hujaza sehemu zote mbili kwenye kila `resources/list` ukurasa. Vipimo vinahitaji
  kila ukurasa wa orodha moja utumie `cacheScope`ileile, na kidokezo cha jumla cha seva
  huhakikisha hilo.
- **Thamani za kila matokeo.** Kidhibiti `resources/read` hurejesha `ttl_ms` na
  `cache_scope` kwa kila `ReadResourceResult`, kwa sababu kila URI inahitaji
  thamani tofauti. Sehemu iliyowekwa na kidhibiti hushinda kila mara kidokezo cha jumla cha
  seva.

| Rasilimali | `ttlMs` | `cacheScope` | Sababu |
| --- | --- | --- | --- |
| `catalog://items/001`–`003` | `300000` | `public` | Ni sawa kwa kila mtu na hubadilika mara chache. |
| `account://profile` | `30000` | `private` | Maudhui hutegemea anayeuliza. |
| `status://live` | `0` | `private` | Hubadilika kwa kila usomaji. |
| `report://export` | `30000` | `private` | Huomba umbizo kupitia mabadilishano yenye safari nyingi za kwenda na kurudi kwanza. Mteja hauhifadhi kwenye kashe, bila kujali vidokezo vinasema nini. |

`resources/list` hurejesha rasilimali hizi sita tatu kwa wakati, kwa hiyo ya pili
ukurasa una kishale `catalog-v1:3`. Maandishi ya wasifu na ripoti hutaja
mpigaji simu anayepokea `build_server(caller=...)` . Hoja hiyo inawakilisha
utambulisho unaotatuliwa na programu yako ya kati ya uthibitishaji; chaguomsingi lake ni "mtumiaji
aliyeingia".

Chagua `public` tu wakati matokeo hayana chochote maalum kwa mpigaji simu.
Lango au seva mbadala inayoshirikiwa inaweza kutoa matokeo ya umma kwa mtumiaji yeyote, hata kama
ombi la awali lilithibitishwa.

## Elewa mteja

SDK `Client` hutumia kashe kwa chaguomsingi. `Client(server, mode="2026-07-28")` hutumia hifadhi ya faragha iliyo kwenye kumbukumbu kwa mteja huyo na hufuata vidokezo vya seva. Dumisha
muktadha wake wa uidhinishaji bila kubadilika kwa muda wote wa maisha ya mteja, hata bila
hifadhi inayoshirikiwa. Pitisha
ili kuzima uwekaji akiba. `cache=None` ili kuzima uwekaji akiba.

Mteja huweka kwenye kashe tu:

- ukurasa wa **kwanza** wa `tools/list`, `prompts/list`, `resources/list`, na
  `resources/templates/list`. Kurasa za mwendelezo zenye kishale hufika
  kwenye seva kila mara. Kishale cha mfuatano tupu huhesabika kama kishale, si kama
  ukurasa wa kwanza.
- `resources/read` matokeo, yakipangwa kwa URI.

Mwito unaopitisha `meta` hufika kwenye seva kila mara, kisha hubadilisha ingizo lililo
kwenye kashe.

### Usihifadhi jaribio la MRTR kwenye kashe

Mabadilishano ya [safari nyingi za kwenda na kurudi](../../03-GettingStarted/18-multi-round-trip/README.md)
hujibu ombi kwa `resultType: "input_required"`, kisha mteja hujaribu tena
kwa `inputResponses` na `requestState`. Vipimo vinasema kuwa matokeo ya muda
yenye `resultType: "input_required"` hayawezi kuhifadhiwa kwenye kashe na hayana vidokezo vya
uwekaji akiba. Pia vinasema matokeo yanayotokana na kujaribu tena ombi kupitia
utaratibu wa maombi ya safari nyingi za kwenda na kurudi—yaani, maombi yenye
`inputResponses` au `requestState`—**LAZIMA YASIWE** kwenye kashe, kwa kuwa hutegemea
ingizo ambazo si sehemu ya ufunguo wa kashe.

`report://export` huonyesha sababu. Matokeo yake ya mwisho yana `ttlMs: 30000` na
`cacheScope: "private"`, lakini maandishi hutegemea umbizo lililochaguliwa na mtumiaji.
Ikiwa mteja angeyahifadhi kwenye kashe kwa kutegemea URI pekee, usomaji unaofuata ungetumia tena
jibu la awali bila kuuliza tena.

Mteja wa Python SDK hufuata kanuni hiyo kwa niaba yako. Hauhifadhi kamwe kwenye kashe matokeo
yaliyopatikana kupitia `input_required`, na mwito unaoanzisha kwa
`input_responses` au `request_state` hufika kwenye seva kila mara bila
kusoma wala kuandika kwenye kashe. Kila mzunguko huhesabika kama ombi halisi: usomaji mbili wa
hufika kwenye seva mara nne. `report://export` hufika kwenye seva mara nne.

### Chagua hali ya kashe

Kila mwito unaoweza kuhifadhiwa kwenye kashe hukubali `cache_mode`:

| `cache_mode` | Husoma kutoka kwenye kashe? | Huandika kwenye kashe? | Itumie wakati |
| --- | --- | --- | --- |
| `"use"` (chaguomsingi) | Ndiyo | Ndiyo | Usomaji wa kawaida. |
| `"refresh"` | Hapana | Ndiyo | Unajua kuwa data imebadilika, kwa mfano baada ya kuandika wewe mwenyewe. |
| `"bypass"` | Hapana | Hapana | Unahitaji jibu jipya la mara moja bila kuathiri kashe. |

### Ingizo linapoondolewa

TTL si njia pekee ya kufanya ingizo lipitwe na wakati. Mteja pia huondoa:

- Ukurasa wa kwanza wa orodha wakati kishale cha mwendelezo kinaporejesha `-32602`
  (`Invalid Params`). Vipimo vinasema kuwa kishale kikikosa
  kuwa halali, mteja **ANAPASWA** kutupa kurasa zote zilizohifadhiwa kwenye kashe na kuzichukua tena
  kuanzia mwanzo.
- Orodha au rasilimali wakati tukio linalolingana la mabadiliko linapowasili kwenye
  `subscriptions/listen` mtiririko. Somo la
  [usajili](../../03-GettingStarted/19-subscriptions/README.md)
  linaeleza mtiririko wenyewe.

### Batili ingizo kwenye arifa ya mabadiliko

Vipimo vinasema kuwa arifa husika inapopokelewa wakati jibu lililohifadhiwa kwenye kashe
bado ni jipya, arifa hiyo **hubatilisha** jibu lililohifadhiwa kwenye kashe
na linapaswa kuchukuliwa kuwa limepitwa na wakati mara moja. Katika `2026-07-28`, arifa za mabadiliko
huwasili kwenye `subscriptions/listen` mtiririko, kwa hiyo huzipokea tu
wakati `client.listen(...)` kizuizi kiko wazi.

Katika Python SDK, ubatilishaji huu ni **wa kiotomatiki**. Huhitaji kuandika msimbo wowote wa
kuondoa ingizo. Wakati mtiririko wa usikilizaji uko wazi, mteja huondoa maingizo yanayolingana
kabla kitanzi chako hakijapokea tukio:

| Tukio | Maingizo yanayoondolewa na SDK |
| --- | --- |
| Orodha ya zana imebadilika | Ukurasa wa kwanza uliohifadhiwa kwenye kashe. `tools/list` Ukurasa wa kwanza uliohifadhiwa kwenye kashe. |
| Orodha ya vidokezo imebadilika | Ukurasa wa kwanza uliohifadhiwa kwenye kashe. `prompts/list` Ukurasa wa kwanza uliohifadhiwa kwenye kashe. |
| Orodha ya rasilimali imebadilika | Kurasa za kwanza zilizohifadhiwa kwenye kashe za `resources/list` na `resources/templates/list` . Mabadiliko ya orodha hayaondoi maingizo ya `resources/read` rasilimali. |
| Rasilimali imesasishwa | Ingizo lililohifadhiwa kwenye kashe la `resources/read` URI hiyo pekee. |

Kwa hiyo usomaji unaofuata baada ya tukio hufika kwenye seva mara moja tu, na
usomaji unaofuata huwa wa kashe tena. Ukijua kuhusu mabadiliko kwa njia nyingine,
kama vile ndoano ya wavuti, pitisha `cache_mode="refresh"` kwenye usomaji unaofuata wewe mwenyewe.

`build_server(bus=...)` huunganisha kidhibiti cha `subscriptions/listen` kwenye basi la matukio lililo kwenye kumbukumbu, ili majaribio yaweze kuchapisha mabadiliko wakati ingizo
bado ni jipya.
bado ni jipya.

## Shiriki hifadhi ya kashe kwa usalama

Lango au seva pangishi ya watumiaji wengi inayoshiriki hifadhi lazima itenganishe **miktadha ya
uidhinishaji**, si watumiaji tu. Mada ileile inaweza kuwa na wigo tofauti,
wapangaji, vitambulisho au ruhusa zinazotumika. Vipimo vinasema kuwa kashe za faragha
za faragha **hazipaswi** kushirikiwa katika miktadha tofauti ya uidhinishaji, ikijumuisha
tokeni tofauti za ufikiaji.

Msaidizi wa `AuthorizationContext` katika [client.py](../../../../04-PracticalImplementation/caching/client.py) huunda sehemu
kutokana na mtoaji, mada, mpangaji, hadhira, wigo unaotumika, utambulisho wa
kitambulisho na toleo la sera ya uidhinishaji. Hupanga wigo kabla ya kuhesabu heshi ya
sehemu, kwa hiyo mpangilio wa wigo haubadilishi sehemu hiyo.

Mfano huu wa usanidi unaoweza kuendeshwa hutumia **data za majaribio**, si
uthibitishaji halisi. Katika programu, jaza kila sehemu kutoka kwa programu ya kati ya
uthibitishaji na uidhinishaji inayoaminika baada ya kuthibitisha kitambulisho
na kutatua ruhusa zinazotumika:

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

- `partition` inahitajika unapotumia hifadhi maalum. Usitumie kamwe kitambulisho cha
  mtumiaji mkuu pekee, wala kuamini `clientInfo`, hoja ya zana au madai ya tokeni ambayo hayajathibitishwa ili
  kuichagua. Kuhesabu heshi ya sehemu hakuthibitishi vitambulisho wala kutoa ruhusa.
- `credential_id` ni kitambulisho kisicho na maana maalum kinachotolewa na programu ya kati inayoaminika kwa
  kitambulisho kimoja kilichothibitishwa. Kibadilishe tokeni inapozungushwa, hata kama mada
  na wigo havijabadilika. Usiweke tokeni za bearer kwenye funguo za kashe au kumbukumbu.
- `policy_revision` hubadilika idhini inayotumika inapobadilika, kama vile
  kubatilishwa kwa ruhusa bila tokeni mpya. Mfano huu hutumia sera inayotegemea wigo;
  jumuisha majukumu au madai mengine yoyote ambayo sera yako inategemea, au
  zima utumiaji tena wa kashe ikiwa huwezi kutambua kwa uhakika miktadha inayolingana.
- Unda `Client` mpya yenye sehemu mpya kila wakati **sehemu yoyote** kati ya hizi
  za muktadha zinapobadilika, ikijumuisha kupunguzwa kwa wigo kwa mada ileile.
  Usitumie tena mteja wa zamani baada ya mabadiliko ya uidhinishaji.
- `target_id` hutambulisha seva. Inahitajika pamoja na hifadhi maalum wakati
  seva si URL, kwa mfano mchakato mdogo wa stdio.

Thibitisha utambulisho na uidhinishe kabla ya kutafuta data binafsi iliyo kwenye akiba. TTL
haiongezi muda wa uhalali wa kitambulisho, na `cacheScope` haichukui nafasi ya
vidhibiti vya ufikiaji kwa kila rasilimali. Maandishi ya wasifu na thamani za muktadha za maabara hii ni
data za majaribio; maabara hii haitekelezi kithibitishaji cha tokeni au huduma ya ruhusa.

> [!WARNING]
> `share_public=True` huhudumia maingizo ambayo seva imeweka alama kuwa `"public"` kwa kila
> sehemu ambayo pia imeiwezesha. Iwashe tu kwa seva unazoziamini
> ziweka alama kwa usahihi kwenye matokeo yao. Matokeo binafsi yaliyopewa lebo isiyo sahihi yanaweza kuvuja
> kati ya watumiaji. Maingizo binafsi hayashirikishwi kamwe, bila kujali mpangilio huu.

## Hesabu maombi yanayofika kwenye seva

Jaribio la akiba linalokagua hali ya mteja pekee linaweza kufaulu huku mteja akiendelea
kupiga simu kwa seva, au huku likihudumia data ya mpigaji mmoja kwa mwingine. Seva ya maabara hii
hurekodi kila ombi linalopokelewa na vidhibiti vyake, kama `(method, cursor or
URI)` jozi katika `Counters.requests`. Toleo la TypeScript huhifadhi rekodi hiyo hiyo
katika `RequestLog`. Kila jaribio hukagua rekodi hiyo na hutumia saa ya majaribio
badala ya kusubiri TTL iishe.

| Hali | Maombi yanayofika kwenye seva | Jaribio la Python | Jaribio la TypeScript |
| --- | --- | --- | --- |
| Usomaji wa kwanza | 1 | `test_cold_warm_and_expired_reads_count_server_requests` | `cold, warm and expired reads count server requests` |
| Usomaji wa akiba ndani ya TTL | 0 zaidi | Jaribio lilelile | Jaribio lilelile |
| Usomaji baada ya kuisha kwa muda | 1 zaidi kwenye usomaji unaofuata. Kuisha kwa muda pekee hakutumi chochote. | Jaribio lilelile | Jaribio lilelile |
| Viashiria vya ukurasa tofauti | 1 kwa ukurasa wa kwanza, kisha 1 kwa kila mwito wa kuendelea, hata kwa kiashiria kilichorudiwa | `test_each_distinct_cursor_reaches_the_server` | `the first-page walk is cached and each explicit cursor reaches the server` |
| Kiashiria tupu `""` | 1, hutumwa kama kiashiria. Hakihudumiwi kutoka kwenye ukurasa wa kwanza uliohifadhiwa kwenye akiba. | Jaribio lilelile la Python, na [test_pagination.py](../../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) | `an empty cursor reaches the server and a refresh restarts from the first page` |
| Kubadilisha mpigaji kwenye hifadhi inayoshirikiwa | 1 kwa kila muktadha wa uidhinishaji kwa wasifu binafsi, yaani 2 kwa wapigaji wawili. Hakuna mpigaji anayeona kamwe ingizo la mwingine. | `test_caller_switch_never_serves_another_contexts_private_entry` | `a caller switch never serves another context's private entry` |
| Orodha ya rasilimali imebadilika wakati orodha bado ni mpya | 1 zaidi, mara moja tu. Usomaji unaofuata unatumia akiba tena, na maingizo yaliyosomwa hubaki kwenye akiba. | `test_list_changed_invalidates_a_fresh_entry_once` | `a list change invalidates a fresh list entry once` |
| Rasilimali imesasishwa | 1 zaidi kwa URI hiyo pekee | `test_resource_updated_invalidates_only_that_uri` | `a resource update invalidates only that URI` |
| Mabadilishano ya MRTR au jaribio jipya lililoanzishwa | Kila raundi, kila mara: 2 kwa kila usomaji uliokamilika, 1 kwa kila jaribio jipya lililoanzishwa | `test_mrtr_results_and_seeded_retries_are_never_cached` | `MRTR rounds and seeded retries are never cached` |

Toleo la [TypeScript](typescript/README.md) lina tofauti chache unazoweza
kuona kwenye hesabu. Mteja wake hupitia kila ukurasa kwenye
`listResources()` mwito usio na kiashiria na huhifadhi orodha iliyounganishwa kwenye akiba, kwa hiyo usomaji wa orodha mara ya kwanza hutuma maombi mawili
hapa. Haiondoi kurasa zilizohifadhiwa kwenye akiba wakati wa `-32602`, kwa hiyo maabara huonyesha upya
kurasa hizo yenyewe. Pia `readResource()` huhifadhi kwenye akiba matokeo yaliyopatikana kupitia
`input_required`, kwa hiyo maabara ya TypeScript huendesha raundi za MRTR nje ya akiba.

### Pima uthabiti wa kiambishi awali cha kidokezo kivyake

Kupata akiba ya katalogi huokoa ombi la MCP. Akiba ya kidokezo ya mtoa huduma wa modeli
huokoa kitu kingine: hutumia tena kazi tu wakati mwanzo wa kidokezo unafanana
kabisa, baiti kwa baiti, na mara ya mwisho. Hizi ni nambari mbili tofauti, kwa hiyo
zipime kivyake.

[client.py](../../../../04-PracticalImplementation/caching/client.py) huonyesha katalogi kwa ajili ya kidokezo cha modeli kwa kutumia
`catalog_prompt_prefix()`. Huhifadhi mpangilio wa seva na huacha nje
chochote kinachobadilika kwa kila uletaji. Katika zamu tano za modeli (baridi, ya joto, iliyoisha muda,
baada ya mabadiliko ya orodha, kisha ya joto tena),
`test_prompt_prefix_stability_is_measured_separately_from_cache_hits`
hurekodi nambari zote mbili:

| Kipimo | Matokeo katika zamu tano | Sababu |
| --- | --- | --- |
| Kiwango cha upatikanaji wa akiba ya katalogi | 2 kati ya usomaji 5 wa ukurasa wa kwanza | Kuisha kwa muda na mabadiliko ya orodha vyote hulazimisha uletaji upya. |
| Kiambishi awali thabiti cha kidokezo | Kiambishi awali 1 tofauti | Maudhui ya katalogi hayakubadilika, kwa hiyo uletaji upya hutoa baiti zilezile. |
| Kiambishi awali chenye muhuri wa muda wa uletaji | Viambishi awali 5 tofauti | Thamani moja inayobadilika huvunja utumiaji tena wa akiba ya kidokezo, hata akiba inapopatikana. |

Kiwango cha chini cha upatikanaji wa akiba ya katalogi si lazima kipoteze utumiaji tena wa akiba ya kidokezo, na
kiwango cha juu hakihakikishi hilo. Zoezi: tengeneza maandishi yanayoonyeshwa kwa modeli kutokana na
maudhui ya katalogi pekee, kwa mpangilio thabiti, na usiweke mihuri ya muda na vitambulisho vya maombi
kwenye kiambishi awali cha kidokezo. Akiba ya vidokezo ni ya mtoa huduma wa modeli,
si ya MCP, na maabara hii haiiti modeli wala kupima akiba ya mtoa huduma.

### Thibitisha kuwa jaribio la utenganishaji linaweza kushindwa

Zoezi: baada ya kuandika jaribio la utenganishaji, vunja msimbo unaolinda na
hakikisha jaribio linashindwa kwa sababu unayotarajia. Katika
[client.py](../../../../04-PracticalImplementation/caching/client.py), fanya `cache_partition()` irudishe mfuatano uleule kwa
kila muktadha, kisha endesha:

```powershell
python -m pytest -q -p no:cacheprovider `
  ..\samples\python\tests\test_caching.py -k caller_switch
```

Sasa Bob anapokea wasifu wa Alice uliohifadhiwa kwenye akiba, na jaribio linashindwa. Matokeo
yanajumuisha:

```text
AssertionError: assert 'Profile for ... (response 1)' == 'Profile for bob (response 2)'
  - Profile for bob (response 2)
  + Profile for alice (response 1)
```

Rejesha mabadiliko hayo na endesha jaribio tena kabla ya kuendelea. Jaribio ambalo bado
linapita kwa sehemu isiyobadilika halithibitishi kuwa wapigaji wametenganishwa.

## Thibitisha tabia

Majaribio ya [akiba](../../../../04-PracticalImplementation/samples/python/tests/test_caching.py) huendesha wateja halisi wa SDK
dhidi ya seva hii. Hutumia saa ya majaribio badala ya kusubiri. Huthibitisha kuwa:
Viashiria vya orodha vinazingatiwa hadi

- muda wa `ttlMs` upite kabisa, kisha orodha inaletwa upya.
- Kurasa za mwendelezo hufika kwenye seva kila mara, na kiashiria kilichopitwa na wakati huondoa ukurasa wa kwanza uliohifadhiwa kwenye akiba.
  kurasa za akiba.
- `ttlMs: 0`, `refresh`na `bypass` hufanya kazi kama ilivyoelezwa kwenye jedwali hapo juu.
- Katika hifadhi inayoshirikiwa, mhusika wa pili huchukua tena matokeo binafsi. Ikiwa
  `share_public` imewezeshwa kwa wateja wote wawili, matokeo ya umma hutumika tena lakini
  matokeo binafsi hayatumiki tena.
- Mada hiyo hiyo hutumia tena ingizo binafsi tu ikiwa muktadha wa uidhinishaji ni uleule.
  Wigo uliopunguzwa, kitambulisho kilichozungushwa, toleo la sera lililobadilika
  au mpangaji tofauti kila kimoja hulazimisha usomaji mpya, hata ikiwa `share_public=True`.
- Usomaji wa kwanza, wa joto na ulioisha muda, viashiria tofauti, kubadilisha mpigaji, mabadiliko ya orodha, sasisho la rasilimali na raundi za MRTR hutuma idadi kamili ya maombi iliyo kwenye
  jedwali la idadi ya maombi
  [Utulivu wa kiambishi awali cha kidokezo hupimwa kando na kiwango cha upatikanaji wa akiba ya katalogi:](#count-the-requests-that-reach-the-server).
- kiambishi awali kimoja katika zamu tano, ilhali ni zamu mbili tu zilizopata akiba.
  Mteja aliyeandikwa kwenye nyaraka huchapisha matokeo yaliyoonyeshwa awali.
- Majaribio ya

kurasa [hukagua kuwa](../../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) kiashiria tupu na kiashiria kilichoachwa havichanganywi.
Kutoka kwenye saraka hii, endesha mkusanyiko wa majaribio wa Python:

Ili kuendesha hali zilezile katika TypeScript, fuata

```powershell
python -m pytest -q -p no:cacheprovider ..\samples\python\tests
```

toleo la TypeScript
[Endelea kujifunza](typescript/README.md).

## Kagua

**Seva hurejesha:** kwa muda wa `ttlMs: 300000` . Je, mteja wako anapaswa kuita `tools/list`kila baada ya dakika tano? Hapana. TTL humwambia mteja muda ambao
nakala yake hubaki mpya. Lilete tena utakapohitaji orodha wakati mwingine ikiwa `tools/list` nakala imepitwa na wakati.
Kisha, jifunze jinsi matukio ya mabadiliko yanavyochukua nafasi ya upigaji kura katika somo la
usajili

, au
[rudi kwenye](../../03-GettingStarted/19-subscriptions/README.md)utekelezaji wa vitendo
Asili ya vyanzo [, na](../README.md).

## na

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/client/caching.py`,
  `src/mcp/client/client.py`kwa `src/mcp/server/caching.py`.
- `@modelcontextprotocol/client@2.4.0` toleo la TypeScript `@modelcontextprotocol/server@2.4.0`
  Uainisho wa akiba [na](typescript/README.md).
- [rekodi ya mabadiliko ya 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
  Uainisho wa upangaji kurasa [Maelekezo ya vyanzo](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
- [Uainisho wa upangaji kurasa](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/pagination).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->