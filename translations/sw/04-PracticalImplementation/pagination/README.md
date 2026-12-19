# Uwekaji wa kurasa na seti kubwa za matokeo

Somo hili linalenga [Vipimo vya MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Kiwango:** Wastani. **Muda unaokadiriwa:** dakika 45–90, bila kujumuisha usanidi
na upakuaji. Tumia CPython `3.13.17` na `mcp` SDK `2.3.0`.

Kabla ya kuanza, kamilisha [utekelezaji wa vitendo](../README.md) au uwe
na uzoefu wa kuendesha mteja wa Python na seva kwa kutumia ingizo sanifu/matokeo sanifu
(`stdio`). Kishale ni alamisho linalotolewa na seva kwa ukurasa unaofuata;
kishale kisichoeleweka ni kile ambacho mteja hukichukulia kama thamani isiyotafsiriwa.

Jifunze kurejesha kurasa zenye ukomo, kupitisha kishale kisichoeleweka, kudumisha mpangilio thabiti,
na kukataa vishale batili. Inayoweza kuendeshwa
[seva](../../../../04-PracticalImplementation/pagination/server.py) na [mteja](../../../../04-PracticalImplementation/pagination/client.py) hutumia SDK rasmi.

## Kwa nini kutumia uwekaji wa kurasa?

Kurejesha hifadhidata au saraka nzima kunaweza kujaza kumbukumbu, kuchelewesha jibu
la kwanza lenye manufaa, na kuzidi kikomo cha muktadha au maombi ya mteja. Pata na
chakata ukurasa wenye ukomo kwa wakati mmoja.

MCP hutumia uwekaji wa kurasa kwa kutumia vishale kwenye `tools/list`, `resources/list`,
`prompts/list`, na `resources/templates/list`. Ukurasa huwa na vipengee na,
ikiwa kuna ukurasa mwingine, `nextCursor`. Mteja hutuma thamani hiyo hiyo kama
`cursor` katika ombi linalofuata. Kishale kisichokuwepo au kilicho null `nextCursor` hukomesha uchakataji wa kurasa.

```mermaid
sequenceDiagram
    participant Client
    participant Server
    Client->>Server: resources/list, no cursor
    Server-->>Client: Items 001-004, nextCursor
    Client->>Server: resources/list, cursor from previous page
    Server-->>Client: Items 005-008, nextCursor
    Client->>Server: resources/list, cursor from previous page
    Server-->>Client: Items 009-012, no nextCursor
```

## Endesha mfano kamili

Kutoka kwenye saraka hii, tumia Python `3.13.17`:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r ..\samples\python\requirements-test.txt
python client.py
python -m pytest -q ..\samples\python\tests
```

Mteja huanzisha mchakato wake mdogo na kuchapisha majina yote kumi na mawili ya vipengee katika JSON.
Seti ya majaribio hushughulikia katalogi hii, kifaa cha majaribio cha kishale tupu, maabara ya akiba
na sampuli ya vitendo ya Python.
Tafuta `"items": ["Item 001", ... "Item 012"]` na
`"supported_versions"` vilivyo na `2026-07-28`. JSON halisi huchapishwa kwenye
mstari mmoja. Ili kusitisha mapema, bonyeza Ctrl+C.

Ikiwa PowerShell itazuia uanzishaji, tumia mkalimani moja kwa moja badala yake:
`.\.venv\Scripts\python.exe -m pip install -r ..\samples\python\requirements-test.txt`,
kisha `.\.venv\Scripts\python.exe client.py` na
`.\.venv\Scripts\python.exe -m pytest -q ..\samples\python\tests` baada ya
usakinishaji. Ikiwa uingizaji utashindwa, hakikisha amri ya usakinishaji ilifaulu
katika mazingira yanayotumika.

**Utatuzi wa matatizo kwenye Windows:** Ugunduzi unaweza kuisha kwa muda hata kwa kutumia
`PYTHONUNBUFFERED=1`. Ikiwa mteja au majaribio yataisha muda yakisubiri
`server/discover`, angalia matoleo yako ya Python na `mcp` , rekodi hitilafu,
na usidhani kuwa katalogi ilichakatwa yote.

Katalogi hii ni ya umma, haiwezi kubadilishwa, na imekusudiwa kuwa ndogo: rasilimali kumi na mbili
zinazotolewa katika kurasa za vipengee vinne. Haionyeshi utendaji wa hifadhidata au
udhibiti wa ruhusa. Miisho yote miwili ni michakato ya ndani ya stdio, si huduma za mbali.

## Elewa utekelezaji

### Vitendaji vya kurudisha majibu kwenye seva

[server.py](../../../../04-PracticalImplementation/pagination/server.py) hutumia `on_list_resources` callback
ya SDK ya kiwango cha chini kwa sababu inahitaji kudhibiti uwekaji wa kurasa moja kwa moja. Callback ni chaguo za kukokotoa ambazo
SDK huita ombi linapowasili. Callback hii hupokea vigezo vya uwekaji wa kurasa
na kurejesha `ListResourcesResult`. SDK huongeza maelezo ya seva na vidokezo vya akiba: private humaanisha kuwa jibu halikusudiwi kwa akiba ya pamoja,
na muda wa sifuri humaanisha kuwa halipaswi kutumiwa tena kama jibu jipya.
na muda wa sifuri humaanisha kuwa halipaswi kutumiwa tena kama jibu jipya.

Seva hutambua alamisho zile tu halisi inazoweza kutoa kwa toleo la
katalogi `v1`. Haibadili kamwe ingizo holela kuwa nafasi ya orodha isiyokaguliwa.
Kishale tupu, kisicho sahihi, kilicho nje ya masafa, au kilichopitwa na wakati hurejesha `-32602`
(`Invalid Params`), badala ya kuanza upya kimyakimya kutoka ukurasa wa kwanza. Seva hii
haitoi kamwe `""`, kwa hiyo hapa kishale tupu ni kile ambacho haikukitoa
. Seva nyingine inaweza kutoa `""` kama kishale halisi; tazama
[Tofautisha kishale tupu na kisichotolewa](#tell-an-empty-cursor-from-an-omitted-one).
`resources/read` hupata URI zilizopo tu katika katalogi hiyo hiyo; kisichojulikana
kipengee pia hurejesha `-32602`.

Mfuatano unaowakilisha alamisho hizi si API ya mteja. Wateja
hawapaswi kuuchanganua, kuuongeza, au kutengeneza alamisho zao wenyewe.

### Ufuatiliaji wa mteja

[client.py](../../../../04-PracticalImplementation/pagination/client.py) huchagua itifaki ya sasa na kutuma
`server/discover` ili kuuliza seva inachounga mkono. SDK pia huwa na matokeo ya ugunduzi yaliyojazwa mapema tokea
toleo linapochaguliwa. Matokeo hayo ya ndani pekee hayathibitishi kuwa seva ilipokea ombi, kwa hiyo mteja hukagua na
kutumia jibu halisi.
na kutumia jibu halisi.

Kisha ufuatiliaji hufanya yafuatayo:

1. Huomba ukurasa wa kwanza bila kishale.
2. Huchakata vipengee vilivyorejeshwa na kusoma rasilimali zake.
3. Hupitisha `next_cursor` bila kubadilisha.
4. Husimama tu wakati hakuna kishale kinachofuata. Ukaguzi ni `cursor is None`, kwa hiyo
   kishale cha mfuatano tupu huendeleza ufuatiliaji.
5. Hukataa kishale kinachojirudia badala ya kuzunguka bila kikomo.

Kisaidizi cha `iter_pages(client)` katika [client.py](../../../../04-PracticalImplementation/pagination/client.py) hutekeleza hatua ya 1,
3, 4 na 5 na kutoa ukurasa mmoja kwa wakati mmoja.

Onyesho hili dogo hukusanya majina ya vipengee kumi na viwili ili matokeo yasomeke kwa urahisi.
Kwa seti kubwa za data, chakata au toa kila ukurasa ndani ya kitanzi badala ya
kuhifadhi vipengee vyote. Pia weka vikomo vya jumla ya kurasa, muda uliopita, na usomaji wa rasilimali za chini
kulingana na bajeti ya programu yako.

## Tofautisha kishale tupu na kisichotolewa

Ombi lisilo na `cursor` huomba ukurasa wa kwanza. Ombi lenye
`cursor: ""` huomba ukurasa wowote ambao seva iliutaja kwa kutumia mfuatano tupu.
Haya ni maombi tofauti, kwa hiyo yashughulikie kwa njia tofauti.

Vipimo vya [uwekaji wa kurasa](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/pagination)
vinasema:

- Wateja **LAZIMA** wachukulie vishale kama tokeni zisizoeleweka.
- Mfuatano tupu ni kishale halali, kwa hiyo **HAWAPASWI** kuuchukulia kama
  mwisho wa matokeo.
- Wateja **WANAPASWA** kuchukulia kishale kisichokuwepo `nextCursor` kuwa mwisho wa matokeo.
- Vishale batili **VINAPASWA** kusababisha hitilafu yenye msimbo `-32602`.
- Wateja **HAWAPASWI** kudhani kuwa ukubwa wa ukurasa ni thabiti.

Vipimo vya [akiba](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
vinaongeza kuwa seva **LAZIMA** itumie `cacheScope` ileile kwa kurasa zote za majibu
za ombi fulani la orodha.

Mazoezi: katika Python, linganisha kishale na `None`. `if not cursor` na
`if cursor:` vyote viwili huchukulia `""` kuwa “hakuna kurasa zaidi”, kwa hiyo ufuatiliaji hukoma mapema
na kuacha kimyakimya sehemu iliyobaki ya orodha. Katika TypeScript, linganisha na
`undefined` badala ya kujaribu thamani kuwa kweli au si kweli.

Majaribio ya [uwekaji wa kurasa](../../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) hutumia seva ya majaribio ndogo ambayo
ya kwanza ni `nextCursor` yake `""`. Hukagua kila hali
kando:

| Jaribio | Ombi | Kile kinachothibitishwa |
| --- | --- | --- |
| `test_omitted_cursor_requests_the_first_page` | Hakuna kishale | Seva hurejesha ukurasa wa kwanza, na `nextCursor` yake ni `""`, jambo linalomaanisha kuwa matokeo zaidi yanafuata. |
| `test_empty_cursor_requests_the_page_it_names` | `cursor: ""` | Seva hurejesha ukurasa wa pili, si wa kwanza. |
| `test_traversal_continues_past_an_empty_cursor` | `iter_pages` | Ufuatiliaji hautumi kishale, kisha `""`, kisha `page-3`, hurejesha vipengee vyote vitano, na kila ukurasa huwa na `ttlMs` ileile na `cacheScope`. |
| `test_empty_cursor_is_never_served_the_cached_first_page` | Ukurasa wa kwanza uliohifadhiwa kwenye akiba, kisha `cursor: ""` | Mteja wa SDK aliweka kwenye akiba ukurasa usio na kishale pekee. Ombi la `""` bado lilifika kwenye seva. |

Ili kujikagua majaribio, badilisha `if cursor is None` katika `iter_pages` kuwa
`if not cursor` na uyaendeshe. Jaribio la ufuatiliaji hufeli kwa sababu ukurasa wa kwanza pekee
ndio unaopatikana. Rejesha mabadiliko baadaye.

## Chagua mkakati wa kishale

| Data | Mbinu inayofaa | Kikomo muhimu |
| --- | --- | --- |
| Katalogi isiyobadilika | Alamisho sahihi zenye matoleo | Kataa matoleo yaliyopitwa na wakati |
| Jedwali linalobadilika | Ufunguo thabiti pamoja na kigezo cha kuvunja sare | Fafanua tabia ya uwekaji/na ufutaji |
| Ripoti ya picha ya hali, iliyowekwa katika wakati mmoja | Kitambulisho cha picha ya hali na ufunguo wa mwisho | Muda wa mwisho wa picha za hali zilizohifadhiwa |
| Hoji ya faragha | Hali iliyolindwa na kuhusishwa na mpigaji | Thibitisha ruhusa upya kwenye kila ukurasa |

Safu zinapokuwa na thamani sawa ya kupanga, kigezo cha kuvunja sare ni thamani ya kipekee ya ziada,
kama vile kitambulisho cha kipengee, kinachozipa mpangilio thabiti.

Kutokuwa wazi hakumaanishi kuwa imesimbwa kwa njia fiche au haiwezi kukisiwa. Kishale si uthibitishaji
wala ruhusa ya kusoma kipengee. Base64 huwakilisha data kama maandishi na ni rahisi
kuichambua; si usimbaji fiche. Base64 pekee haitoi uadilifu wala
usiri. Kwa data nyeti, husisha hali yoyote ya kishale na mpigaji aliyethibitishwa,
hoji, mpangilio wa kupanga, toleo la seti ya data na muda wa mwisho. Kataa hali iliyobadilishwa au
iliyopitwa na wakati, na epuka kuweka siri kwenye vishale.

Kwa hifadhidata, tumia upangaji, uchujaji na vikomo vya kurasa kwenye chanzo cha data.
Kupakia kila safu kisha kuichagua sehemu hakutatui shinikizo la kumbukumbu.
Usidhani kuwa mpangilio wa kurudia vipengee kwenye saraka utabaki thabiti kati ya maombi ya kurasa.

## Thibitisha tabia

Majaribio ya [itifaki](../../../../04-PracticalImplementation/samples/python/tests/test_protocol.py) hutumia wateja halisi wa SDK
na michakato midogo. Huthibitisha yafuatayo:

- Kurasa zote tatu zina ukomo, ziko katika mpangilio, zimekamilika na hazina vipengee vinavyojirudia.
- Ukurasa wa mwisho hauna kishale cha kuendelea.
- Ombi linalorudiwa la ukurasa wa kwanza hutoa matokeo yanayofanana.
- Vishale batili na vilivyopitwa na wakati husababisha hitilafu badala ya kurejesha ukurasa unaoonekana kufaulu.
- Rasilimali zilizoorodheshwa zinaweza kusomwa; rasilimali zisizojulikana husababisha hitilafu.
- Aina za sasa za majibu na sehemu za akiba zipo.

Majaribio ya [uwekaji wa kurasa](../../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) hukagua
vishale visivyotolewa na vile vya mfuatano tupu kando, kama ilivyoelezwa katika
[Tofautisha kishale tupu na kisichotolewa](#tell-an-empty-cursor-from-an-omitted-one).
Kutoka kwenye saraka hii, endesha faili zote mbili:

```powershell
python -m pytest -q -p no:cacheprovider `
  ..\samples\python\tests\test_protocol.py ..\samples\python\tests\test_pagination.py
```

Ukiwa na usanidi wa [Inspector CLI](../README.md#inspector-cli-setup), endesha:

```powershell
node $env:INSPECTOR_CLI python server.py `
  --method resources/list --protocol-era modern --connect-timeout 15000
node $env:INSPECTOR_CLI python server.py `
  --method resources/read --uri catalog://items/012 --protocol-era modern
```

Amri ya kuorodhesha ya Inspector inaweza kufuata vishale kiotomatiki na kuonyesha vipengee vyote
kumi na viwili. Tumia majaribio ya SDK kukagua kurasa mahususi zenye vipengee vinne.

## Endelea kujifunza

**Jiulize:** Kwa nini mteja lazima apitishe `nextCursor` bila kuibadilisha? Seva
ndiyo inayojua maana ya alamisho; kulitengeneza au kulibadilisha kunaweza kuchagua
ukurasa usio sahihi au kusababisha hitilafu ya kishale batili.

Umefuatilia kurasa tatu zenye ukomo na kujifunza kuwa kishale si
ruhusa ya uthibitishaji. Rudi kwenye [utekelezaji wa vitendo](../README.md), au
endelea kwenye [mbinu bora](../../08-BestPractices/README.md) na
[masomo ya kifani](../../09-CaseStudy/README.md). Kwa muktadha zaidi kuhusu usimamizi,
tazama somo la hiari la [uhandisi wa muktadha](../../05-AdvancedTopics/mcp-contextengineering/README.md) .

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->