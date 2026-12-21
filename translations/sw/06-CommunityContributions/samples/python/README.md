# Mfano wa mchango wa CSV wa ndani

Somo hili linalenga [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Kiwango:** Wastani. **Muda unaokadiriwa:** dakika 45–90, bila kujumuisha usanidi na
upakuaji wa vitegemezi.

Seva hii iliyoundwa kwa mtaala hutumia SDK rasmi ya Python kuonyesha
mchango wenye manufaa bila hifadhidata, modeli, ufunguo wa API, au huduma ya mtandao.
Hutumia `mcp==2.3.0` na CPython `3.13.17`. Toleo la chini la Python linalohitajika na SDK
ni 3.10; mazingira mengine ya utekelezaji hayajathibitishwa kikamilifu kwa mfano huu.

## Utakachofanya

Endesha mteja anayeanzisha seva ya ndani, kugundua zana yake, na kuiomba
ifupishe, ichuje na ibadilishe CSV (thamani zilizotenganishwa kwa koma) maandishi. Kisha badilisha
kichujio cha mteja na utabiri matokeo. Utahitaji ujuzi wa msingi wa Python, JSON,
terminal na MCP tool-call kutoka kwenye
[somo la jamii](../../README.md).

Utahitaji nakala ya ndani ya hazina hii, CPython `3.13.17`, terminal,
na ufikiaji wa mtandao ili kusakinisha vifurushi vilivyofungwa kwa matoleo maalum. Hakuna akaunti wala ufunguo wa API
unaohitajika. Tumia data ya kubuni: usiweke data ya CSV ya kibinafsi au ya siri kwenye
msimbo wa mfano, masuala ya umma, au kumbukumbu.

## Sanidi na uendeshe

Kutoka kwenye mzizi wa hazina, nenda kwenye saraka ya mfano na uunde mazingira ya Python yaliyotengwa.
Usakinishaji wa vifurushi unahitaji ufikiaji wa mtandao; kuendesha
mfano hakuhitaji.

Katika Windows PowerShell, ukiwa na CPython iliyochaguliwa kwenye `PATH`:

```powershell
Set-Location 06-CommunityContributions\samples\python
python --version
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe -m pytest -q
.\.venv\Scripts\python.exe client.py
```

Kwenye macOS au Linux:

```bash
cd 06-CommunityContributions/samples/python
python3.13 --version
python3.13 -m venv .venv
.venv/bin/python -m pip install -r requirements-test.txt
.venv/bin/python -m pytest -q
.venv/bin/python client.py
```

Kagua matokeo ya toleo kabla ya kuendelea. Majaribio na mteja vimeendeshwa kwenye
Linux kwa kutumia CPython `3.13.17`. Hatua kamili za kuunda mazingira mapya ya mtandaoni na
CPython `3.13.17` kwenye macOS na Windows ni **HAZIJATHIBITISHWA** kwa sababu hazijaendeshwa. Kwenye Windows kwa kutumia CPython
, zilitokea hitilafu za mara kwa mara za muda wa kuisha wakati wa ugunduzi na `3.13.14`kuzima
; si lazima zionyeshe kosa la usanidi.
Kwa matumizi ya wakati wa utekelezaji pekee, sakinisha `requirements.txt` badala yake; amri ya majaribio
inahitaji `requirements-test.txt`.

Mteja huzindua `csv_server.py` kwa kutumia mkalimani yuleyule, hutuma
`server/discover`halisi, hukagua na kupokea matokeo yake, huorodhesha zana, na kuita shughuli zote
tatu. Hufunga toleo la kisasa; hairudi kwenye utaratibu
wa zamani wa kuanzisha muunganisho. Hitilafu hupitishwa badala ya kuchapishwa
kama matokeo yaliyofaulu. Seva huandika ujumbe wa itifaki kwenye stdout pekee;
uchunguzi wa SDK huenda stderr.

Matokeo ya JSON yanajumuisha `protocol: "2026-07-28"`, zana inayoitwa
`csv_processor`, muhtasari wenye `rowCount: 2`, kichujio kinachorejesha Grace katika
New York, na rekodi mbili zilizobadilishwa. `supported_versions` ni orodha halisi iliyotangazwa na
seva, si matarajio yaliyowekwa kwa bidii kwamba inaauni toleo moja tu.
toleo moja tu.

## Jaribu kichujio tofauti

1. Fungua `client.py` katika kihariri cha maandishi. Tafuta `filter_value="York"` na ubadilishe
   `York` kuwa `London`. Hifadhi faili.
2. Kutoka kwenye saraka ya mfano, endesha tena mteja kwa kutumia mkalimani yuleyule:
   `.\.venv\Scripts\python.exe client.py` katika PowerShell, au
   `.venv/bin/python client.py` kwenye macOS/Linux.
3. Katika `results.filter`tarajia `filteredRowCount` kuwa `1` na `data` kuwa
   na Ada katika London badala ya Grace katika New York. Muhtasari na
   ubadilishaji bado vitajumuisha rekodi zote mbili.
4. Badilisha `London` urudi kuwa `York` na uhifadhi. Endesha tena mteja na majaribio ili
   kurejesha na kuthibitisha mfano wa awali.

Kwa nini kichujio kililingana na London? Hukagua kama thamani ya kichujio inapatikana
kama mfuatano halisi unaozingatia herufi kubwa na ndogo katika sehemu ya `city` .

## Utatuzi wa matatizo

- **Toleo la Python linatofautiana au amri haipatikani:** sakinisha CPython
  `3.13.17` na uhakikishe mkalimani mwenye toleo maalum yumo kwenye njia ya terminal yako.
  Unda upya mazingira ya Python kwa kutumia mkalimani huyo.
- **Usakinishaji wa kifurushi unashindwa:** kagua ufikiaji wa mtandao na endesha tena amri ya usakinishaji
  kutoka kwenye saraka hii. Mahitaji ya majaribio pia husakinisha SDK.
- **`No module named mcp` au `pytest`:** tumia Python ya mazingira ya mtandaoni
  iliyoonyeshwa hapo juu na usakinishe `requirements-test.txt` kwenye mazingira hayo.
- **`server/discover` inaisha kwa muda:** thibitisha kuwa mazingira ya mtandaoni yanatumia
  toleo la Python na vitegemezi vilivyoandikwa, kisha ujaribu tena. Mteja husubiri
  sekunde kumi kwa jibu; kuanza kwa seva polepole kunaweza kuzidi kikomo hicho.
- **Hitilafu kuhusu vichwa vya CSV au upana wa safu:** toa vichwa vya kipekee visivyo tupu
  na idadi sawa ya sehemu katika kila safu. Tazama vikomo hapa chini.
- **Mteja au majaribio hushindwa baada ya jaribio la kichujio:** rejesha `York` katika
  `client.py`; jaribio la mteja lililoandikwa linatarajia mfano wa awali.

## Mkataba wa zana

Miito yote inahitaji `csv_data` (maandishi ya CSV) na `operation`.

| Operesheni | Hoja za ziada | Matokeo yenye muundo |
| --- | --- | --- |
| `summary` | Hakuna | Safu wima, hesabu, sampuli za safu tano za kwanza |
| `filter` | `filter_column`, `filter_value` | Hesabu na rekodi zinazolingana |
| `convert` | Hakuna | `columns`, `rowCount`, safu zote katika `data` |

Sehemu za muhtasari ni `columns`, `columnCount`, `rowCount`, na `sampleRows`.
Sehemu za kichujio ni `originalRowCount`, `filteredRowCount`, na `data`.

Uchujaji hulinganisha **mfuatano halisi** badala ya usemi wa kawaida
. Thamani tupu ya kichujio inalingana na kila safu. Hoja za kichujio kwenye
operesheni nyingine ni hitilafu. Ubadilishaji huhifadhi thamani kama mifuatano,
ikiwemo vitambulishi kama `"001"`. CSV yenye kichwa pekee ni halali na hurejesha
hakuna safu za data.

Seva hukubali upeo wa juu wa baiti 16,384 za UTF-8, safu 100 za data, na safu wima 32.
Vichwa lazima visiwe tupu na viwe vya kipekee, na kila rekodi lazima ilingane na upana wa kichwa
. Koma na mistari mipya iliyonukuliwa inatumika. Rekodi tupu zisizo na sehemu
hukatalika kwa kutolingana kwa upana. Ingizo zinazokosekana, operesheni zisizotumika,
CSV iliyoharibika, na kuzidi kwa vikomo husababisha matokeo ya hitilafu ya zana yanayoonekana.

Seva haikubali URL, haifungui faili, haitathmini fomula, wala haitambui
aina za data za nambari. Ubadilishaji hurejesha rekodi zinazooana na JSON; hau
hamishii data kwenye lahajedwali. Hivi ni vikomo vya kiwango cha programu, si vikomo vya kiwango cha usafirishaji
wa ujumbe au vya kiwango cha maombi. Mwenyeji bado anapaswa kuweka vikomo kwa ujumbe unaoingia,
concurrency na rasilimali zote za mchakato. Zoezi hili la ndani halionyeshi
utumaji wa HTTP wa mbali, uthibitishaji, uchapishaji kwenye sajili,
au uunganishaji na kiolesura cha mwenyeji.

## Majaribio

`python -m pytest -q` hujaribu SDK rasmi iliyosakinishwa kwa kutumia subprocess halisi
ya stdio, si usafirishaji ulioiga. Hujumuisha ugunduzi, schema ya ingizo iliyozalishwa,
shughuli zote tatu, uchujaji halisi, sehemu zilizonukuliwa, thamani za mifuatano
zilizohifadhiwa, matokeo tupu, ingizo lililoharibika, vikomo kamili na ukiukaji wa vikomo,
na mteja ulioandikwa. Jaribio la raw-wire huthibitisha metadata ya kisasa,
bahasha kamili za matokeo, na kukataliwa kwa toleo lisilotumika
bila kutuma `initialize`.

Hakuna hatua ya kukompile/au kujenga kwa faili hizi za chanzo za Python. Usakinishaji,
uingizaji, majaribio na uendeshaji wa mteja kuanzia mwanzo hadi mwisho ndizo ukaguzi wa utekelezaji unaofaa;
huu si ujenzi wa usambazaji uliopakiwa.

## Marejeleo

Tabia ya CSV ni msimbo wa mtaala, si maktaba ya kawaida iliyojengewa ndani ya MCP.
Ili kuchunguza API za SDK zilizotumika hapa, angalia:

- [`README.md`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/README.md):
  `MCPServer`, `@mcp.tool()`, schema zinazotokana na aina, na jina rasmi la kifurushi.
- [`src/mcp/server/mcpserver/server.py`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/server/mcpserver/server.py):
  usajili wa zana na huduma ya stdio.
- [`src/mcp/server/mcpserver/exceptions.py`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/server/mcpserver/exceptions.py):
  `ToolError` kwa hitilafu za programu zinazoonekana.
- [`src/mcp/client/client.py`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/client/client.py):
  hali ya mteja iliyofungwa kwa toleo maalum na ugunduzi wenye aina/orodha/matokeo ya miito.
- [`src/mcp/client/session.py`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/client/session.py):
  `send_discover` na `adopt`.

Marejeleo ya itifaki:
[Matoleo na uoanifu wa MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning).

## Mambo muhimu ya kukumbuka

Mteja hugundua zana ya ndani na kuiita kwa maandishi ya CSV. Seva
hurejesha matokeo yenye muundo, huhifadhi mifuatano, na hukataa ingizo batili.

## Nini kinafuata

Rudi kwenye [somo la jamii](../../README.md), au endelea hadi
[Masomo kutoka kwa matumizi ya awali](../../../07-LessonsfromEarlyAdoption/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->