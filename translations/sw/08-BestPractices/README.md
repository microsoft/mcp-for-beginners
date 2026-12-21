# Mbinu bora za uundaji wa MCP

[![Video ya somo kuhusu mbinu bora za uundaji wa MCP](../../../translated_images/sw/09.d0f6d86c9d72134c.webp)](https://youtu.be/W56H9W7x-ao)

Video ni nyenzo ya ziada. Tumia mwongozo wa toleo husika na mifano inayoweza kuendeshwa
hapa chini kwa itifaki ya sasa.

## Muhtasari

Tengeneza zana za Model Context Protocol (MCP) zinazotegemewa kwa kukagua mambo matatu:
ujumbe kati ya mteja na seva, tabia ya programu yako, na
huduma za nje inazozitumia. Kupita kwa jaribio la kitengo pekee hakuthibitishi kwamba
mteja na seva zinaweza kuwasiliana au kwamba mfumo uliotumwa uko tayari kwa matumizi halisi.

Somo hili linahusu [vipimo vya MCP vya 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Linajumuisha seva na mteja wa MCP wa Python wanaoendeshwa ndani ya kompyuta, pamoja na zoezi la hiari
la kutegemewa kwa SQLite. Mifano inatumia data ya kubuni na haihitaji akaunti ya
wingu au ufunguo wa API ya modeli.

**Kiwango:** Cha kati. **Muda:** Dakika 20–40, bila kujumuisha usanidi na upakuaji.

## Kabla ya kuanza

Kamilisha [Utekelezaji wa vitendo](../04-PracticalImplementation/README.md)
au zoezi lingine sawa la kwanza la seva na mteja wa MCP. Unapaswa kufahamu
fanksheni za Python, objekti za JSON, zana za mstari wa amri, na maneno ya MCP
*mteja*, *seva*, na *zana*. Huhitaji uzoefu wa kutuma mifumo kwa matumizi halisi.

Anza na utafutaji wa hati ulio hapa chini, kisha tumia majaribio yake kuhusisha kila
mbinu na matokeo yanayoweza kuonekana. Baada ya ukaguzi wa maarifa, chagua
somo la hiari la kutegemewa au endelea kwenye mifano kifani.

## Malengo ya kujifunza

Mwisho wa somo hili, utaweza:

- Kubuni zana zenye kazi maalumu, ingizo lenye mipaka na matokeo yaliyopangwa.
- Kutofautisha makosa ya itifaki na kushindwa kwa utekelezaji wa zana.
- Kuunganisha zana bila kuficha makosa au kurudia uandishi ambao matokeo yake hayajulikani.
- Kujaribu tabia ya programu, mawasiliano kati ya mteja na seva, na ujumbe ghafi
  kila kimoja kivyake.
- Kupanga udhibiti wa ufikiaji, ufuatiliaji, uhifadhi wa muda na majaribio ya utendaji bila
  kuchanganya zoezi na mfumo uliotumwa kwa matumizi halisi.

## Kanuni kuu za MCP

MCP inatumia JSON-RPC 2.0 (maombi hutaja mbinu na yana ID ya kulinganisha
jibu), si mkusanyiko sanifu wa njia za REST kama
`GET /tools` au `POST /mcp/execute`. Kwa Streamable HTTP, tuma mbinu za JSON-RPC
kwa endpoint ya MCP POST ya seva. Kwa stdio, badilishana
ujumbe uliotenganishwa kwa mistari mipya na mchakato wa seva kupitia mikondo yake ya kawaida ya ingizo na towe.

SDK (kifurushi cha uundaji wa programu) hutoa msimbo wa kutekeleza mteja au
seva. Schema inaeleza muundo na mipaka ya ingizo au towe.
Uidhinishaji huamua kama mpigaji aliyetambuliwa anaweza kutekeleza kitendo.
Operesheni ni *idempotent* ikiwa kuirudia hakurudii athari yake.

### Anza kwa ugunduzi na mwito wa zana

Mfano wa ndani unaofuata baadaye katika somo hili unafuata hatua hizi:

1. Mteja huuliza seva matoleo ya itifaki na uwezo
   inayotoa. Hatua hii inaitwa *ugunduzi* na hutumia `server/discover`.
2. Mteja hukagua kama seva inatoa `2026-07-28` na kuita
   `search_documents`. Majaribio pia hukagua zana zinazopatikana.
3. Seva hurejesha matokeo; mteja hukagua kama kuna hitilafu ya zana na
   kuthibitisha matokeo kabla ya kuyatumia.

Kila ombi hubeba toleo la itifaki, utambulisho wa mteja na
uwezo wa mteja katika objekti ya metadata inayoitwa `_meta`. Metadata hii si uthibitisho wa
utambulisho: operesheni zilizolindwa bado zinahitaji uthibitishaji na uidhinishaji.
Katika toleo hili, maombi hayategemei handshake ya MCP au kipindi cha itifaki.

Kwa Streamable HTTP, tuma vichwa vya `MCP-Protocol-Version` na `Mcp-Method` .
Pia tuma `Mcp-Name` kwa `tools/call`, `resources/read`, na `prompts/get`.
Thamani ya kila kichwa lazima ilingane na sehemu inayolingana katika mwili wa ombi.
Zoezi la ndani linatumia stdio, kwa hiyo halijaribu vichwa hivi vya HTTP.

### Vipengele vya kukagua unapovihitaji

Mfano unatumia sehemu ndogo ya MCP. Programu yako inapoongeza
vipengele vingine, vijaribu kila kimoja kivyake:

| Ikiwa programu yako inahitaji... | Kagua tabia hii |
| --- | --- |
| Matokeo au majibu yanayoweza kutumiwa tena | `resultType` ni `"complete"` au `"input_required"`, au `"task"` wakati kiendelezi cha Tasks kilipokubaliwa. Kataa thamani usiyoitambua. Ugunduzi, orodha na usomaji wa rasilimali hujumuisha vidokezo vya uhifadhi wa muda: `ttlMs` hueleza muda ambao jibu linaweza kutumiwa tena, na `cacheScope` hueleza mahali linapoweza kutumiwa tena. |
| Arifa za mabadiliko | Jisajili kwa kutumia `subscriptions/listen`. Arifa ya mabadiliko ni tofauti na taarifa za maendeleo ya ombi moja. |
| Mabadilishano zaidi ya moja ili kukamilisha ombi | Ombi la mizunguko mingi ya mawasiliano (MRTR) huendelea na `requestState` ileile na ID mpya ya JSON-RPC. Kabla ya kuamini hali hiyo, seva huthibitisha uadilifu wake, mpigaji, ombi lililoianzisha na muda wake wa kuisha. |
| Kazi ya muda mrefu | Tumia kiendelezi cha hiari cha Tasks badala ya API ya majaribio ya Tasks kutoka `2025-11-25`. ID ya Task haizuii uandishi unaojirudia. |

Tumia SDK inayotekeleza toleo lililochaguliwa, kisha jaribu ujumbe unaotumwa
kupitia usafirishaji halisi. Kufanikiwa kuingiza SDK au kuweka toleo pekee
hakuthibitishi uoanifu. Kuunga mkono wateja wa zamani ni uamuzi
tofauti unaohitaji majaribio yake yenyewe. [Kanuni za matoleo][versioning],
[ufungamanishaji wa usafirishaji][http], na [orodha ya mabadiliko][changelog] zinatoa maelezo zaidi.

## Mbinu bora rasmi za MCP

### Udhibiti wa mtumiaji na uidhinishaji

Vipimo vya [zana][tools] vinapendekeza mtu ahusishwe katika mchakato, shughuli za zana
zionekane, na kuwe na maombi ya uthibitisho, hasa kwa operesheni nyeti. Havi
lazimishi **kamwe** kiolesura fulani cha mtumiaji au kisanduku kipya cha uthibitisho
kabla ya kila mwito wa zana. Chagua sera ya idhini ya programu
inayoakisi hatari ya operesheni; usitumie kamwe idhini kama mbadala wa
uidhinishaji wa seva.

Thibitisha utambulisho na ruhusa kwa kila ombi lililolindwa. Pata
mhusika kutoka kwa muktadha unaoaminika wa usafirishaji au seva, si
`caller_id`, jukumu, au mpangaji aliyetolewa na modeli. ID ya hati au handle ya mtiririko wa kazi iliyorejeshwa hutaja
hali; haitoi ruhusa ya kuifikia.

Kwa mifumo ya mbali inayotumia HTTP, fuata [vipimo vya uidhinishaji][auth]
na mahitaji ya usafirishaji, ikijumuisha uthibitishaji wa Origin,
uthibitishaji unaofaa, mipaka ya kasi na mipaka ya ukubwa wa maombi. Hakikisha vitambulisho
vina mipaka inayolingana na mtoaji na hadhira iliyokusudiwa. Usipitishe tokeni
ya huduma ya awali kama kitambulisho cha matumizi ya jumla.

### Mipaka ya ingizo, towe na vipengele

Eleza ingizo kwa JSON Schema na tekeleza vikwazo hivyo hivyo wakati wa utekelezaji.
Tumia operesheni maalumu kama `search_documents(category, limit)` badala ya
zana ya kutekeleza SQL ya matumizi ya jumla. Funga thamani za hifadhidata kwa kutumia viwakilishi;
usitengeneze SQL kwa kuunganisha hoja au kutegemea uchujaji wa maneno muhimu.

Rudisha sehemu anazohitaji mpigaji pekee. Zana inapotangaza `outputSchema`,
, `structuredContent` yake lazima ilingane na schema hiyo. Chukulia maelezo ya zana, anoteshini,
maandishi ya rasilimali na maudhui kutoka huduma zinazofuata kama data, si maagizo au mamlaka.

Usiongeze utegemezi mpya kwa Roots, Sampling, Logging au Dynamic
Client Registration zilizopitwa na wakati. [Rejesta ya vipengele vilivyopitwa na wakati][deprecated] inaeleza
njia za kuhamia na kipindi cha uoanifu.

## Mifano ya utekelezaji wa vitendo

### Endesha utafutaji wa hati

Mahitaji: **Python 3.13**, ikiwemo `sqlite3`, na ufikiaji wa intaneti ili
kusakinisha vitegemezi vilivyofungwa kwa matoleo maalumu. Ukiwa kwenye mzizi wa repo, tengeneza mazingira
ya mtandaoni na uyaamilishe:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Kwenye macOS au Linux, tumia `python3 -m venv .venv` na
`source .venv/bin/activate` badala yake. Kisha endesha yafuatayo ukiwa kwenye mzizi wa
repo. Kigezo cha mazingira hufanya mikondo ya kawaida ya Python isitumie bafa kwa
mteja na mchakato wake mdogo wa seva:

```powershell
$env:PYTHONUNBUFFERED = "1"
python -m pip install -r 08-BestPractices\samples\python\requirements.txt
python 08-BestPractices\samples\python\client.py
python -m unittest discover -s 08-BestPractices\samples\python -p "test_*.py" -v
```

Kwenye macOS au Linux, weka `export PYTHONUNBUFFERED=1` badala yake na utumie mikwaju
ya mbele katika njia.

Mteja huanzisha na kusimamisha seva yake ya stdio. JSON kwenye towe la kawaida ina miongozo miwili na
rejeo moja:

```json
{
  "guide": {
    "matches": [
      {"document_id": 1, "title": "Build your first tool"},
      {"document_id": 2, "title": "Test your tool"}
    ],
    "returned_count": 2
  },
  "reference": {
    "matches": [
      {"document_id": 3, "title": "Reader's reference"}
    ],
    "returned_count": 1
  }
}
```

Amri ya majaribio inaishia kwa `Ran 7 tests` na `OK`. Ili kuchunguza mpaka mmoja,
fungua `test_practices.py` na utafute
`test_workflow_does_not_report_partial_success`: utafutaji unaohitajika ukishindwa lazima
usababishe mtiririko wa kazi ushindwe badala ya kurudisha orodha ya usomaji isiyokamilika.

Ikiwa `python` haipatikani, sakinisha Python 3.13 na ufungue tena terminal. Ikiwa
`No module named 'mcp'` inaonekana, amilisha mazingira yale yale ya mtandaoni yaliyotumika
kwa usakinishaji na uendeshe tena amri ya `pip install` . Ikiwa `server/discover`
inaisha muda, hakikisha kwamba `PYTHONUNBUFFERED` imewekwa katika terminal inayoendesha
mteja. Kwenye Windows, muda bado unaweza kuisha hata kwa mpangilio huu. Ikiwa tatizo
litaendelea, endesha tena amri na uchunguze hitilafu yake. Unaweza kuendelea na
[somo saidizi la kutegemewa](./reliability-sidecars/README.md)
unapoendelea kuchunguza. Jaribio likishindwa, hakikisha linaendeshwa kutoka mzizi wa
repo na vitegemezi vilivyofungwa kwa matoleo maalumu; usichukulie matokeo yasiyokamilika kuwa mafanikio.

Fungua misimbo kamili ya chanzo badala ya kuunda upya SDK kutoka vipande:

- [Operesheni ya seva na hifadhidata](../../../08-BestPractices/samples/python/server.py)
- [Mteja wa SDK na mtiririko wa kazi wenye mipaka](../../../08-BestPractices/samples/python/client.py)
- [Majaribio ya programu, SDK na ujumbe wa mawasiliano](../../../08-BestPractices/samples/python/test_practices.py)
- [Kitegemezi kilichofungwa kwa toleo maalumu](../../../08-BestPractices/samples/python/requirements.txt)

> [!IMPORTANT]
> Hili ni zoezi la ndani la stdio lenye utambulisho maalumu wa maonyesho na
> hifadhidata ya muda. Si huduma ya mbali iliyothibitishwa kwa watumiaji wengi.
> Kichujio cha mmiliki kinaonyesha mahali ambapo utambulisho unaoaminika unawekea swali mipaka;
> hakitekelezi uthibitishaji au kidhibiti cha kasi cha matumizi halisi.

### Weka zana kwenye kazi maalumu

`search_documents` inakubali kategoria na kikomo. Anoteshini zake za aina za Python
na vikwazo vya Pydantic hutengeneza schema ya ingizo ya SDK: kategoria ni
orodha ya thamani maalumu na kikomo ni nambari kamili madhubuti kutoka 1 hadi 20. Modeli haiwezi kuchagua
njia ya hifadhidata au mpigaji kupitia hoja zilizotangazwa za zana.

Kishughulikiaji hukabidhi kazi kwa `query_documents`, ambayo hukagua kivyake
ingizo la programu. Hii hufanya miito ya moja kwa moja iweze kujaribiwa bila kuendesha seva
ya MCP. Hufungua hifadhidata iliyosanidiwa kwa kusoma pekee na kuchagua
safu zilizotajwa wazi, kwa mpangilio unaotabirika, kwa kikomo kilichofungwa:

```python
rows = connection.execute(
    "SELECT id, title FROM documents "
    "WHERE owner_id = ? AND category = ? ORDER BY id LIMIT ?",
    (caller_id, category, limit),
).fetchall()
```

Hiki ni kipande kutoka `query_documents`, si programu inayojitegemea.
Angalia [mwongozo wa kufunga vigezo vya SQLite][sqlite] kwa API inayotumika.
Katika huduma iliyotumwa, pata `caller_id` kutoka kwa muktadha wa ombi uliothibitishwa na
utumie akaunti ya hifadhidata yenye ruhusa za chini kabisa zinazohitajika.

### Weka wazi mikataba ya matokeo na hitilafu

`SearchResult` inafafanua `matches` na `returned_count`. SDK hutengeneza
schema yake ya towe na kutoa maudhui yaliyopangwa pamoja na kitalu cha maudhui
ya maandishi ya JSON. `returned_count` ni urefu wa ukurasa huu wenye mipaka, si makadirio ya
matokeo yote yanayolingana.

Matokeo tupu ni swali lililofanikiwa bila rekodi zinazolingana. Hitilafu ya
hifadhidata si matokeo tupu: kishughulikiaji hurekodi exception kwenye `stderr`
na kuibua `ToolError` ya SDK yenye ujumbe unaodhibitiwa na unaoelekeza hatua ya kuchukua.
Hakirejeshi njia za hifadhidata au maandishi ya exception kwa mteja.

Mkataba wa [hitilafu za zana][tools] hutofautisha makosa ya itifaki (ombi
haliwezi kuchakatwa kama ujumbe wa MCP) na hitilafu za zana (operesheni
iliyoombwa imeshindwa):

| Hitilafu | Ushughulikiaji unaotarajiwa |
| --- | --- |
| JSON-RPC isiyo sahihi au mbinu isiyojulikana | Hitilafu ya itifaki; chunguza msimbo wake. |
| Toleo la itifaki lisiloungwa mkono | Chagua toleo linaloungwa mkono na pande zote au simama. |
| Hitilafu ya uthibitishaji au utekelezaji wa zana | Matokeo ya zana yenye `isError: true`. |
| Rasilimali isiyojulikana | Invalid Params (`-32602`), si ile ya zamani `-32002`. |
| Kukatika kwa muunganisho baada ya kutuma ombi la kuandika | Matokeo hayajulikani; hakiki kwanza. |

Toleo lisiloungwa mkono husababisha `UnsupportedProtocolVersionError` (`-32022`).
Usichukulie kamwe matokeo ya zana yenye hitilafu kama towe la biashara lililofanikiwa.

Mteja hukagua `is_error` na kuthibitisha `structured_content` dhidi ya
`SearchResult` kabla ya kuitumia. Usihitimishe kuwa zana imefanikiwa kwa kutegemea HTTP 200 pekee.

## Mbinu bora za majaribio

### Majaribio ya programu

Katika mfano, `QueryTests` huthibitisha matokeo yaliyowekewa mipaka kwa mmiliki, mpangilio unaotabirika,
mipaka, ukurasa tupu halali, ingizo lisilo halali, thamani zilizo kwenye alama za kunukuu na tabia
hifadhidata inapokosekana. Data za muda za majaribio hutenga majaribio na kuondolewa baada ya kila utekelezaji.
Hazihitaji akaunti ya wingu au LLM.

Badilisha huduma ya nje kwa mbadala wa majaribio pale tu unapohitaji kuitenga.
Kwa mfano, mteja wa MCP wa kuiga anaweza kujaribu ushughulikiaji wa hitilafu za mtiririko wa kazi, lakini
hawezi kuthibitisha kuwa ujumbe halisi, ugunduzi, schema au usafirishaji vinafanya kazi.

### Majaribio ya SDK na ujumbe wa mawasiliano

`ProtocolTests` huanzisha mchakato halisi wa seva na kutumia mteja wa MCP
aliyosakinishwa. Hutuma `server/discover`, hukagua toleo linalotolewa na kutumia
jibu kabla ya kuorodhesha na kuita zana. Hili ni muhimu kwa sababu SDK inayojaribiwa
inaweza kujaza akiba yake ya ugunduzi kutoka `Client(..., mode="2026-07-28")` bila
kuuliza seva. Kuweka toleo pekee si ushahidi kwamba seva inaliunga mkono.

Jaribio la SDK hukagua schema ya zana, matokeo yaliyopangwa na ya maandishi ya JSON, na
miito isiyo halali. Jaribio tofauti la stdio ghafi huchunguza ujumbe wenyewe,
ikiwemo metadata ya ombi, `resultType`, vidokezo vya uhifadhi wa muda, utambulisho wa seva na
hitilafu ya toleo lisiloungwa mkono. Hili linaweza kufichua tofauti zilizofichwa na SDK.

Jaribio la subprocess hutekeleza amri ya mteja iliyoandikwa kwenye nyaraka na kuchanganua matokeo yake.
Jaribio la kushindwa kwa mtiririko wa kazi hukagua kuwa utafutaji unaohitajika ukishindwa, hali hiyo haibadiliki kuwa
orodha ya usomaji isiyokamilika iliyofanikiwa.

Haya ni majaribio mahususi ya urejeshaji wa hitilafu, **si jaribio kamili la ulinganifu wa MCP**.
Hayajaribu vichwa vya HTTP, ukaguzi wa Origin, OAuth, usajili, MRTR,
Tasks, au mzigo wa uzalishaji. Ongeza majaribio ya vipengele na usanidi unaotumia
kabla ya kudai kuwa vinaungwa mkono.

### Uendeshaji wa majaribio kiotomatiki

Tekeleza `unittest` amri zilizowekwa kwenye nyaraka katika CI huku utegemezi uliobainishwa ukiwa
umesakinishwa. Ruhusu misimbo ya kutoka isiyo sifuri ifeli kazi hiyo, na uhifadhi toleo la runtime,
matoleo ya vitegemezi, amri na matokeo kama ushahidi.

Tenganisha aina tatu za ushahidi:

1. Majaribio ya programu huthibitisha tabia ya biashara na ushughulikiaji wa hitilafu.
2. Majaribio ya itifaki huthibitisha tabia ya usafirishaji na vipengele vilivyojaribiwa.
3. Majaribio ya usanidi huthibitisha tabia pamoja na proksi yako, mtoa huduma wa utambulisho,
   hifadhidata, vikomo vya rasilimali na usanidi wa uangalizi.

Jaribio la mwisho-hadi-mwisho linaloongozwa na modeli huongeza ushahidi kuhusu uteuzi wa zana,
uzoefu wa idhini na uwasilishaji wa matokeo. Halichukui nafasi ya majaribio ya itifaki
yanayoweza kurudiwa.
Tumia data za majaribio za kubuni na utambulisho wa majaribio wenye ruhusa za kiwango cha chini badala ya
tokeni ya bearer iliyowekwa moja kwa moja kwenye msimbo.

## Miundo ya usanifu wa mtiririko wa kazi wa MCP

### Mnyororo na muunganisho

Tumia [amri ya mteja `reading_list`](../../../08-BestPractices/samples/python/client.py) kama mfano mdogo wa
muunganisho. Hufanya utafutaji mbili huru, huthibitisha matokeo yote mawili,
kisha huunda tokeo moja lililopangwa kwa kategoria. Mtiririko wa kazi una
muda wa mwisho wa sekunde 10 na huunda kazi tanzu mbili tu.

Kwa mfano, kurudia jaribio la kuunda tiketi bila madhara hakupaswi kuunda tiketi ya pili.
Utafutaji wa kusoma pekee ni rahisi zaidi, lakini bado unahitaji muda wa mwisho na ushughulikiaji
wa hitilafu.

Kwa mnyororo wa uchakataji wa hati, weka kila mpito wazi:

| Hatua | Mkataba wa kuthibitisha kabla ya hatua inayofuata |
| --- | --- |
| Leta | Kitambulisho cha hati kilichoidhinishwa, baiti zisizozidi kikomo na aina ya midia inayotumika. |
| Dondoa | Maandishi pamoja na hali ya udondoshaji; usitoe muhtasari wa udondoshaji uliofeli. |
| Panga | Thamani kutoka kwa seti ya kategoria iliyoandikwa kwenye nyaraka, pamoja na chanzo chake. |
| Fanya muhtasari | Muhtasari uliounganishwa na kitambulisho cha chanzo na toleo la maudhui. |

Peleka sehemu zinazohitajika pekee, si matokeo yote ya zana iliyotangulia. Hifadhi
hali ya kati ya miito tofauti chini ya kishikio kilichoelezwa wazi inapohitajika, na uidhinishe kila matumizi
ya kishikio hicho. Usitegemee muunganisho kukumbuka mwito uliotangulia.

### Msambazaji na uchakataji sambamba

Ikiwa msambazaji anachagua kati ya vichimbaji, tumia ulinganifu wa umbizo-hadi-kishughulikiaji ulio kwenye orodha iliyoruhusiwa.
Kataa umbizo lisilotumika badala ya kuleta msimbo kwa njia inayobadilika au
kuunda jina la zana kutokana na ingizo lisilo na vizuizi. Kagua tena ruhusa mahali pa
kupokea; uelekezaji hauhamishi mamlaka.

Fanya kazi sambamba pale tu kazi zinapojitegemea. Mfano huu `TaskGroup` hughairi kazi
ya matawi mengine kazi inaposhindwa tawi linalohitajika, na hauripoti mafanikio hadi matawi yote mawili
yakamilike. Kwa usambazaji wa kazi kulingana na ukubwa wa ingizo, tumia foleni yenye kikomo na idadi ya wafanyakazi
badala ya kuunda kazi moja kwa kila hati. Bainisha iwapo matokeo yasiyokamilika
yanaruhusiwa na uyaweke wazi.

### Urejeshaji wa hitilafu na majaribio salama tena

Jaribu tena utegemezi wa kusoma pekee iwapo tu hitilafu za muda zimeainishwa kwenye nyaraka, kwa kutumia
idadi ya majaribio yenye kikomo, muda wa mwisho wa jumla, ucheleweshaji wa kurudi nyuma, mabadiliko ya nasibu na mwongozo wowote unaotumika
`Retry-After` unaohusika. Usijaribu tena baada ya hitilafu za uthibitishaji au ruhusa.
Weka lebo ya chanzo na muda wa uhalali wa mbadala ulioidhinishwa badala ya
kubadilisha kimyakimya data kwa data yenye maana tofauti.

Kwa maandishi, kuisha kwa muda au kughairiwa si uthibitisho kwamba kitendo hicho hakikufanyika
bila kuhifadhi ufunguo uleule thabiti wa operesheni; uuhusishe na mpigaji, toleo la zana,
na ingizo linalobainisha athari, kisha linganisha hali ya mamlaka kabla ya jaribio jingine.
Miendelezo ya MRTR vilevile haifanyi athari za pembeni ziwe salama kurudiwa.
Linda uadilifu wa mwendelezo na utekeleze matumizi ya mara moja tu au
uondoaji wa nakala rudufu upande wa seva pale programu inapohitaji.

## Somo saidizi la usanifu wa zana

[Sanifu zana ambazo modeli inaweza kuchagua na mteja anaweza kuziamini](./tool-design/README.md)
linaeleza kwa kina zaidi matokeo yaliyopangwa, vizuizi vya JSON Schema 2020-12, ukiukaji wa
skima ya matokeo, kanuni za majina ya zana, mpangilio thabiti `tools/list` na kubandika
ufafanuzi uliokaguliwa ili maelezo yaliyobadilika yakataliwe kabla ya kutumiwa. Majaribio yake huendeshwa
bila mtandao kwa kutumia mteja wa ndani ya mchakato:

```powershell
Push-Location 08-BestPractices\tool-design\solution\python
python -m unittest test_tool_design -v
Pop-Location
```

## Somo saidizi la kutegemewa

[Majaribio salama tena ya zana za MCP: muundo saidizi wa kutegemewa][sidecar] linajumuisha
majaribio sita ya kubainisha hitilafu kwa namna thabiti, yakijumuisha majibu yaliyopotea, urejeshaji
baada ya kuwasha upya, ingizo lililobadilishwa, madai yasiyo na uhakika na udhibiti wa uingizaji wa wakati mmoja.

Kutoka kwenye mzizi wa hazina, endesha:

```powershell
Push-Location 08-BestPractices\reliability-sidecars\python
python -m unittest discover -p "test_*.py" -v
Pop-Location
```

Vishughulikiaji hivi vinatumia Python na SQLite pekee. Ni **msimbo wa kawaida wa
programu, si miisho ya MCP ya waya**. Majaribio yao yanayofaulu huonyesha algoriti ya
urejeshaji, si ulinganifu wa itifaki. Ufafanuzi wa zana unaopendekezwa na somo saidizi
unaonyesha mkataba wa adapta; kishughulikiaji hiki hakiisajili wala kuithibitisha.

Kituo cha ukaguzi wa operesheni ni ushahidi wa kile ambacho programu yako ilirekodi.
Usomaji wa hali ya mamlaka kutoka kwenye lengwa huthibitisha athari ya nje.
Ushahidi huo usipokuwepo au ukikinzana, simama badala ya kukisia kuwa
ni salama kujaribu tena.

## Uboreshaji wa utendaji

### Kuweka akiba na vikomo vya rasilimali

Pima kabla ya kuweka akiba. Mfano wa hati hurejesha rekodi ndogo zisizozidi 20,
haudumishi akiba ya matokeo, na hutumia muda wa kusubiri kufungwa kwa SQLite. Muda huo wa
kusubiri **si** muda wa jumla wa mwisho wa utekelezaji wa swali. Muda wa mwisho wa mtiririko wa kazi wa mteja
huweka kikomo cha muda wa kusubiri; kughairi hakuhakikishi kuwa kazi ya hifadhidata inayozuia
imesimama mara moja.

Kwa akiba ya matokeo ya uzalishaji, jumuisha wigo wa idhini, hoja zilizosanifishwa,
toleo la skima na toleo husika la data katika ufunguo wa akiba.
Thibitisha tena idhini ya kufikia akiba, weka muda wa kuhifadhi wenye kikomo, na batilisha akiba baada ya mabadiliko.
Usitumie kamwe tena matokeo yaliyowekwa akibani ya mpangaji mmoja kwa mpangaji mwingine.

Vidokezo vya akiba vya itifaki ni mkataba tofauti. Zingatia `ttlMs` na
`cacheScope` kwa ugunduzi, orodha na rasilimali; havifanyi matokeo ya zana yoyote ya kawaida
yaweze kuwekwa akibani moja kwa moja. Rejesha orodha za zana kwa mpangilio thabiti.

Weka vikomo kwa ulinganifu wa kazi, urefu wa foleni, ukubwa wa data, vikundi vya miunganisho na muda wa mwisho wa mifumo tegemezi
inayofuata. Tumia kidhibiti cha kiwango cha atomiki kwenye mpaka unaofaa wa usanidi;
kaunta ya ndani ya mchakato si mgao wa pamoja katika nakala nyingi.

### Uangalizi na majaribio ya mzigo

Weka stdio `stdout` kwa ajili ya ujumbe wa MCP pekee. Tuma taarifa za utambuzi kwa `stderr`
na utumie OpenTelemetry kwa ufuatiliaji uliopangwa. Usiweke kumbukumbu za tokeni, maudhui ya hati
au vitambulisho ghafi vya watumiaji. Tumia lebo zenye idadi ya thamani zinazodhibitiwa, kama vile jina la zana
na matokeo, badala ya vitambulisho vya maombi kama lebo za vipimo.

Rekodi mgawanyo wa muda wa ucheleweshaji (kwa mfano p50, p95 na p99), kiwango cha upitishaji, hitilafu
na muda wa foleni, kumbukumbu, CPU na kujaa kwa mifumo tegemezi. Tofautisha hitilafu za programu
na hitilafu za usafirishaji. Weka viwango vya kukubalika kutokana na
mzigo wa kazi na lengo la huduma lililotajwa, si wastani usioelezwa.

Jaribu mzigo kwenye usafirishaji halisi kwa kutumia maombi halali ya MCP na data za majaribio zinazofanana na hali halisi.
Jumuisha kipindi cha kupasha joto, kuongeza mzigo hatua kwa hatua, mzigo thabiti na kipindi cha urejeshaji. Thibitisha kuwa
matokeo yanabaki sahihi wakati wa ulinganifu, udhibiti wa kiwango na hitilafu zilizoingizwa kwa makusudi.
Jaribio la kawaida la HTTP dhidi ya `/execute` njia maalum halithibitishi
ushirikiano wa MCP wala uwezo wa kushughulikia mzigo.

## Utekelezaji wa SDK unaohusishwa na chanzo

Tumia miradi kamili katika [Moduli ya 04](../04-PracticalImplementation/README.md)
unapolinganisha usajili wa SDK na usanidi wa usafirishaji katika lugha mbalimbali:

- [Seva ya Python](../../../04-PracticalImplementation/samples/python/server.py)
  na [mteja](../../../04-PracticalImplementation/samples/python/client.py).
- [Seva ya TypeScript](../../../04-PracticalImplementation/samples/typescript/src/index.ts).
- [Seva ya JavaScript](../../../04-PracticalImplementation/samples/javascript/index.js).
- [C# zana](../../../04-PracticalImplementation/samples/csharp/src/Calculator/Tools/CalculatorTool.cs)
  na [mwenyeji](../../../04-PracticalImplementation/samples/csharp/src/Calculator/Program.cs).
- [Programu ya Java](../04-PracticalImplementation/samples/java/containerapp/README.md).

Miradi hiyo ina vitegemezi vyake na mahitaji yake ya uthibitishaji.
Majaribio ya Moduli ya 08 hayajengi wala kuthibitisha miradi hiyo. Angalia README ya kila mradi
ili kujua toleo lengwa na usanidi wake kabla ya kuiendesha.

Mfano wa Python wa ndani hutumia API halisi zilezile za `MCPServer`, `@server.tool()`,
`Client`, na `StdioServerParameters` kama mradi wa Python. Hauleti
kiolesura mbadala, `ITool` madarasa ya kubuni ya majibu ya zana, au
miisho maalum ya REST kana kwamba ni API za SDK ya MCP.

## Fanya mazoezi

Kwanza, tumia majaribio yaliyopo kujibu maswali haya:

1. Nini hutokea utafutaji wowote kati ya ule unaohitajika ukishindwa?
2. Kwa nini jaribio la ndani lililofaulu halithibitishi kuwa mtumiaji wa mbali ameidhinishwa?
3. Jibu la kuunda tiketi likipotea, je, ni salama kuunda tiketi hiyo tena?

Kagua majibu yako: mtiririko wa kazi hushindwa; mfano hutumia utambulisho maalum wa maonyesho
badala ya uthibitishaji wa mbali; na matokeo ya uandishi hayajulikani,
kwa hiyo yalinganishe kabla ya kujaribu tena.

Kwa nyongeza ya hiari, panua mtiririko wa kazi wa hati ili upokee TXT, PDF,
na DOCX kupitia marejeleo ya hati yaliyo wazi na
yaliyoidhinishwa. Tekeleza umbizo moja kwanza, kisha ongeza:

1. Skima yenye ingizo lenye vikomo, matokeo yaliyoelezwa kwenye nyaraka na hitilafu za umbizo lisilotumika.
2. Majaribio ya unit ya udondoshaji na uainishaji kwa kutumia data za kubuni.
3. Jaribio la muunganisho wa SDK linalokagua ugunduzi halisi na matokeo yaliyopangwa.
4. Jaribio la hitilafu linalozuia ufupishaji baada ya udondoshaji kushindwa.
5. Kundi sambamba lenye kikomo, pamoja na sera iliyo wazi ya kushindwa kwa sehemu.
6. Muundo tofauti wa kutorudia athari na ulinganishaji kabla ya kuongeza uandishi wowote.

Rekodi amri kamili na matokeo yaliyoonekana. Tofautisha ulichokijaribu na
kile ambacho hujakijaribu. Data ya majaribio ya ndani haithibitishi
uthibitishaji, utendaji au usanidi wa wingu wa uzalishaji.

## Muhtasari

Zana mahususi zenye mipaka na hitilafu zilizo wazi hurahisisha majaribio ya mitiririko ya kazi.
Jaribu tabia ya programu, ujumbe halisi wa MCP na vidhibiti vya usanidi
kila kimoja kivyake. Kwa uandishi usio na uhakika, kagua lengwa kabla ya kujaribu tena.

## Marejeo ya ziada

- [MCP `2026-07-28` uainisho][spec]
- [Uwekaji matoleo na ulinganifu][versioning]
- [Zana, skima, matokeo na hitilafu][tools]
- [HTTP inayoweza kutiririshwa][http]
- [Maombi ya mizunguko mingi][mrtr]
- [Kiendelezi cha Tasks](https://modelcontextprotocol.io/extensions/tasks/overview)
- [Vipengele vilivyoachwa kutumika][deprecated]
- [SDK ya Python](https://github.com/modelcontextprotocol/python-sdk)
- [Jumuiya ya wasanidi programu ya Microsoft Foundry](https://aka.ms/foundrydevs)

## Nini kinafuata

Iliyotangulia: [Utekelezaji wa vitendo](../04-PracticalImplementation/README.md).
Hiari: [Majaribio salama tena na vishikio saidizi vya kutegemewa][sidecar] linachunguza
kwa kina zaidi hali ya uandishi usio na uhakika na kurejea kwenye somo hili.
Inayofuata: [Uchunguzi wa mifano](../09-CaseStudy/README.md).

[spec]: https://modelcontextprotocol.io/specification/2026-07-28
[versioning]: https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning
[changelog]: https://modelcontextprotocol.io/specification/2026-07-28/changelog
[tools]: https://modelcontextprotocol.io/specification/2026-07-28/server/tools
[http]: https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http
[mrtr]: https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr
[auth]: https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization
[deprecated]: https://modelcontextprotocol.io/specification/2026-07-28/deprecated
[sqlite]: https://docs.python.org/3.13/library/sqlite3.html#sqlite3-placeholders
[sidecar]: ./reliability-sidecars/README.md

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->