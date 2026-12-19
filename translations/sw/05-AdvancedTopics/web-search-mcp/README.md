# Tengeneza seva ya utafutaji wa wavuti ya MCP

Somo hili linalenga [vipimo vya MCP vya 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Tumia Python **3.13.17** na `mcp` **2.3.0**. Tafuta `httpx`, `pydantic`,
na `python-dotenv` matoleo katika [mahitaji yaliyobainishwa](../../../../05-AdvancedTopics/requirements.txt).

**Hatua ya 5 · Juu · Muda unaokadiriwa: dakika 60–120**, bila kujumuisha usanidi, upakuaji,
na utoaji wa rasilimali za wingu. Kamilisha [Moduli 09](../../09-CaseStudy/README.md).
Zoezi la moja kwa moja pia linahitaji akaunti na ufunguo wa SerpAPI; tumia majaribio
ya kuigwa hapa chini ikiwa huna.
Aina ya MIME hutambua umbizo la maudhui wakati zana ya baadaye itakapopakua ukurasa.

## Malengo ya kujifunza

- Unganisha API ya nje bila kuonyesha kitambulisho chake kwa modeli.
- Toa zana za wavuti, habari, bidhaa na ushahidi wa majibu.
- Rejesha matokeo yaliyopangwa yenye URL za vyanzo na mihuri ya muda inayopatikana.
- Onyesha hitilafu za mtoa huduma kama hitilafu za zana, ikijumuisha vikomo vya kasi.
- Endesha wateja rasmi wa SDK kwa majaribio ya kiotomatiki na ya mwingiliano.

## Muundo wa mfumo

Mteja [huwasha](../../../../05-AdvancedTopics/web-search-mcp/client.py) seva [kupitia stdio.](../../../../05-AdvancedTopics/web-search-mcp/server.py) hutumia ugunduzi wa kisasa na metadata ya kila ombi, si mazungumzo ya kuanzisha muunganisho.
`Client(..., mode="2026-07-28")` ina
muunganisho wa HTTP wa pamoja na husoma data ya SerpAPI kutoka kwenye ncha moja isiyobadilika ya HTTPS. `SearchProvider` Zana
Ingizo

| Ushahidi | , hiari | Matokeo ya kawaida |
| --- | --- | --- |
| `general_search` | `query`, hiari `num_results` | Habari na tarehe |
| `news_search` | `query`, hiari `num_results` | Bei na ukadiriaji |
| `product_search` | `query`Ushahidi wa jibu au dondoo za kawaida `num_results` | Zana hukubali herufi zisizozidi 500 za hoja ya utafutaji na matokeo 1–10. Hoja tupu au yenye nafasi tupu pekee |
| `qna` | `question` | hukatazwa. Utafutaji uliofaulu bila matokeo ni tofauti na hitilafu ya mtoa huduma. |

Matokeo si uthibitisho: hakiki madai kutoka vyanzo vingine na hifadhi marejeleo unapoyapitisha
kwenye modeli.
Usanidi na uendeshaji
Kutoka

## , tengeneza mazingira pepe na usakinishe vitegemezi:

Pata ufunguo wa SerpAPI kutoka kwenye akaunti yako. Tengeneza faili lisilofuatiliwa `05-AdvancedTopics`lenye ingizo hili, ukibadilisha

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
$env:PYTHONUNBUFFERED = "1"
python -m pip install -r requirements.txt
```

kishikilia nafasi kwa ufunguo wako:
`05-AdvancedTopics/web-search-mcp/.env` Seva hupakia faili hili inapowashwa. Usiliweke kwenye hifadhi ya msimbo, usiweke ufunguo
kwenye daftari, wala kuupitisha kama hoja ya zana. Maombi ya moja kwa moja yanaweza kutumia sehemu ya mgao wako wa

```text
SERPAPI_KEY=YOUR_SERPAPI_KEY
```

mtoa huduma au kusababisha gharama.
Mteja huanzisha mchakato mdogo wake; usianzishe seva nyingine kwenye terminal tofauti.
Ili kusanidi seva pangishi nyingine ya MCP, tumia kitekelezi cha Python cha mazingira yako na

```powershell
python web-search-mcp\client.py
python web-search-mcp\client.py --interactive
```

njia kamili ya
kama amri ya stdio. Kukosekana kwa kitambulisho
husababisha uanzishaji kushindwa waziwazi. Seva haihitaji ufunguo ili tu kuleta `server.py` kiwanda chake kwa ajili ya majaribio.
Mteja wa kiotomatiki huchapisha itifaki iliyochaguliwa, majina ya zana, na
matokeo yaliyopangwa kwa kila utafutaji. Katika hali ya mwingiliano, weka jina la zana iliyoorodheshwa

kisha hoja ya utafutaji; wasilisha jina tupu la zana ili kutoka. Ikiwa uanzishaji unaripoti
ufunguo haupo, weka
kwenye faili lisilofuatiliwa
kabla ya kuzindua mteja; `SERPAPI_KEY` mteja wa sasa haupitishi kigezo hicho kutoka kwenye terminal.
`05-AdvancedTopics/web-search-mcp/.env` Matokeo ya mtoa huduma hutofautiana, na hitilafu ya mtoa huduma huripotiwa badala ya
kubadilishwa na matokeo ya mfano.
Vipengele vya sasa vya itifaki
Mbali na zana nne, seva huchapisha

## rasilimali

na `search://readme` kidokezo. SDK hutoa taratibu za uthibitishaji,
, na vidokezo vya akiba. URI za rasilimali hueleza maudhui; hazitoi ruhusa ya kuyafikia. `research_plan` Majibu ya orodha ya ugunduzi `resultType`hubaki thabiti kwa mchakato fulani.
Seva haitumii Roots, Sampling, au Logging zilizopitwa na wakati. Kumbukumbu za kawaida za
Python hupelekwa stderr, na kuacha stdout kwa fremu za MCP. Haitumi/wala kuanzisha kipindi cha MCP.

Ushughulikiaji wa hitilafu na usalama
Muda wa kuisha wa mtoa huduma, hitilafu za HTTP, JSON isiyo sahihi, na hitilafu za kiwango cha mtoa huduma
`logging/setLevel` husababisha

## . Mteja hukagua

na kutoka bila mafanikio ikiwa kuna hitilafu ya
zana badala ya kuchapisha hitilafu kana kwamba ni jibu lililofaulu. Jibu la 429 `ToolError`huonekana; mfano huu haijaribu tena maombi ya kulipia kimakusudi. `is_error` Ongeza ucheleweshaji wa kurudia ulio na kikomo na unaozingatia mtoa huduma tu baada ya kuamua jinsi mgao na
utekelezaji salama wa ombi lilelile utakavyotumika.
SerpAPI huhitaji ufunguo kwenye mfuatano wa hoja ya ombi linalotumwa nje. Kwa hiyo programu
hairekodi kamwe URL nzima, hitilafu ghafi ya HTTP, wala kiini cha hitilafu ya mtoa huduma.
Sanidi kumbukumbu za ufikiaji wa miundombinu zitumie kanuni hiyo hiyo ya kuficha taarifa. Ni

taarifa salama tu za hali zinazomfikia mpigaji.
Dondoo, vichwa na URL zilizorejeshwa ni data zisizoaminika. Usifuate
maelekezo yaliyopachikwa, kupakua URL kiholela, wala kutekeleza maandishi kutoka kwenye matokeo ya utafutaji.
Linda zana yoyote ya baadaye ya kupakua maudhui dhidi ya uelekezaji upya, anwani za faragha,

ncha za metadata na ubadilishaji wa DNS.
Fanya majaribio bila SerpAPI
Majaribio hutumia SDK rasmi dhidi ya seva halisi na usafirishaji wa HTTP wa mtoa huduma ulioigwa.
Hujaribu zana zote nne, rasilimali, kidokezo, uthibitishaji, hitilafu za mtoa huduma na ufichaji wa taarifa. Hakuna

## mbadala wa kuiga kwa mazingira ya uzalishaji. Majaribio ya kuigwa hayaijaribu miito ya moja kwa moja ya SerpAPI, ambayo

```powershell
python -m pip install -r requirements-test.txt
python -m pytest tests\test_search.py -q
```

huhitaji vitambulisho.
Fanya mazoezi
Ongeza kichujio cha uhalisi wa taarifa kinachotumika na mtoa huduma wako na ujaribu vigezo vinavyotumwa
kwa usafirishaji wa majaribio. Linganisha vyanzo viwili, hifadhi URL na tarehe zake, na ueleze tofauti kati ya muda wa utafutaji na muda wa kuchapishwa.
Usikisie uhalisi wa taarifa kutokana na nafasi ya matokeo.

## Kagua na ufupishe

Je, nafasi ya matokeo ya utafutaji inathibitisha kuwa taarifa yake ni ya sasa? Hapana.
Kagua chanzo na tarehe ya kuchapishwa kila kimoja kivyake. Weka ufunguo wa mtoa huduma
nje ya hoja za zana, na chukulia dondoo zilizorejeshwa kuwa data zisizoaminika.
Nini kinachofuata

## Iliyotangulia

usalama
Inayofuata
utiririshaji wa wakati halisi

## Mteja

**huwasha:** [seva](../mcp-security/README.md) ·
**kupitia stdio.:** [.](../mcp-realtimestreaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->