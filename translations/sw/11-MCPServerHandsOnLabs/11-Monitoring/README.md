# Ufuatiliaji na uangalizi

Somo hili linalenga [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Tumia CPython **3.13.17**, **mcp 2.3.0**, na Inspector ya hiari **2.18.0**.
Anza na telemetry ambayo tayari inatolewa na
[server.py](../../../../11-MCPServerHandsOnLabs/solution/server.py) na [retail.py](../../../../11-MCPServerHandsOnLabs/solution/retail.py).
Tenga dakika 45–90, bila kujumuisha usanidi na utoaji wa rasilimali. Kamilisha
[majaribio](../08-Testing/README.md); zoezi la hiari la wingu pia linahitaji
rasilimali ya Azure Monitor iliyoidhinishwa na exporter iliyosanidiwa kando.

## Malengo ya kujifunza

- Panga ujumuishaji wa Application Insights.
- Buni kumbukumbu zenye muundo zinazozingatia faragha.
- Kusanya vipimo vya utendaji vyenye maana.
- Sanidi arifa zinazoweza kuchukuliwa hatua.
- Jenga dashibodi za uendeshaji.
- Weka taratibu za utatuzi wa matukio.

## Chunguza njia ya ndani iliyotekelezwa

Kifungashio cha uendeshaji wa zana hupima muda uliopita kwa kutumia saa ya monotonic na
huandika jina thabiti la zana pamoja na muda kwenye stderr. Hitilafu zinazotarajiwa huandika aina ya
hitilafu; adapta za/watoa huduma wa hifadhidata huficha maelezo ya faragha ya jibu kutoka kwenye
hitilafu inayoonyeshwa kwa zana. Mchakato hauchapishi kamwe taarifa za uchunguzi kwenye chaneli ya MCP stdout
.

`tool_finished` humaanisha kuwa uendeshaji umekamilika, **si** kwamba umefaulu. Husianisha
na `tool_failed` na matokeo ya zana; usitumie idadi ya matukio yaliyokamilika
kama kipimo cha mafanikio. Exporter ya uzalishaji inapaswa kurekodi lebo ya matokeo iliyo wazi na yenye mipaka pamoja na uhusishaji wa ombi katika tukio moja la
matokeo na ombi/.

Zana ya ripoti pia huandika idadi ya safu mlalo iliyosafishwa (`sales_summary row_count=N`)
kwenye stderr kupitia kumbukumbu hiyo hiyo ya waendeshaji. Haitumi arifa za kumbukumbu za itifaki,
kwa sababu uwezo wa kumbukumbu wa MCP umepitwa na wakati katika 2026-07-28.
Ombi linalotoa `io.modelcontextprotocol/logLevel` ufunguo wa metadata
bado halipokei chochote, na hakuna kinachobadilisha kumbukumbu za waendeshaji au kuweka hali ya kudumu ya kumbukumbu.
ya kumbukumbu.

Endesha jaribio la wire ili kuona tabia hiyo. Linanasa stderr ya seva
na kukagua kuwa stdout ina JSON-RPC pekee:

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_stdio.py
```

Hizi ni ishara za uendeshaji, si hifadhi ya matukio ya kudumu yenye ubora wa ukaguzi au
uthibitisho huru wa uidhinishaji. Usiwahi kujumuisha thamani za SQL, vidokezo ghafi,
vekta, tokeni, DSN, data za wateja au matokeo nyeti ya zana katika telemetry.

## Ongeza Application Insights kama zoezi mahususi

An **exporter** hutuma telemetry kutoka kwenye programu hadi kwenye huduma ya uangalizi.
Application Insights ni huduma ya Azure inayotumika kwa zoezi hili la hiari.
A **histogramu** huweka vipimo katika safu za thamani, na kusaidia kuonyesha usambazaji wake.

Kwa mazingira ya Azure yaliyoidhinishwa, fuata mwongozo wa sasa wa
[Azure Monitor OpenTelemetry Python](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python).
Chagua na uweke toleo mahususi la usambazaji unaooana wa Azure Monitor katika mabadiliko tofauti ya utegemezi yaliyokaguliwa,
kisha uisanidi mara moja wakati wa kuanzisha mchakato. Programu hii ya ndani
haisakinishi exporter ya wingu wala kujifanya kuwa imetuma telemetry.

1. Tambua rasilimali ya Application Insights iliyoidhinishwa na sera ya/ufikiaji
   . Toa usanidi wa exporter kupitia mipangilio ya mchakato iliyolindwa.
1. Weka vipimo kwenye mwanzo wa zana/mwisho, upatikanaji wa pool, utekelezaji wa SQL na
   miito kwa kutumia span za/mzazi na mtoto. Usirekodi kauli za hifadhidata au miili ya maombi
   yenye thamani nyeti.
1. Panga matukio ya ndani ya matokeo na/muda kuwa vihesabu na histogramu zenye lebo zenye mipaka za
   zana/na hali. Weka/vitambulisho vya/wateja na bidhaa nje ya lebo za vipimo.
1. Thibitisha uenezaji wa muktadha kwenye maombi yanayofanyika kwa wakati mmoja na kughairiwa; hakuna muktadha wa mtumiaji
   au mpangaji unaopaswa kubaki umeambatishwa kwenye muunganisho uliotumiwa tena/wa kazi.
1. Tengeneza mafanikio ya majaribio, duka lililokataliwa, muda kuisha na hitilafu ya mtoa huduma.
   Thibitisha upokeaji, ufichaji wa taarifa, sampuli na tabia ya/kuflush wakati wa kuzima.

Zoezi hili linahitaji usakinishe na usanidi exporter na uthibitishe
kuwa Application Insights inapokea matukio. Fuata API za sasa za
SDK/ya exporter iliyosakinishwa badala ya kunakili usanidi wa majaribio usiothibitishwa.

## Chagua vipimo vinavyojibu maswali ya uendeshaji

| Swali | Ishara | Kagua kabla ya kuweka arifa |
| --- | --- | --- |
| Je, watumiaji wanapata ripoti? | Miito kwa kila zana/matokeo na uwiano wa hitilafu | Idadi ya chini ya maombi na telemetry inayokosekana |
| Je, hifadhidata imelemewa? | Muda wa kusubiri pool na muda wa amri | Idadi ya nakala, kiwango cha juu cha pool na kikomo cha miunganisho ya DB |
| Je, utafutaji unapungua kasi? | Muda wa kusubiri wa mtoa huduma/429 na muda wa utafutaji | Kiasi cha matumizi kilichowekwa, ukubwa wa korpasi ya vekta na mpango wa faharasa |
| Je, mpaka unachunguzwa? | Duka lililokataliwa/tokeni/matukio ya asili | Uhusishaji na chanya za uongo bila kufichua siri |
| Je, toleo jipya limesababisha kurudi nyuma? | Muda wa kusubiri/ulinganisho wa hitilafu kwa marekebisho | Mchanganyiko sawa wa maombi, kipindi na ukubwa wa sampuli |

Dashibodi inapaswa kuonyesha kiasi cha maombi, hitilafu, percentiles za muda wa kusubiri,
muda wa kusubiri wa hifadhidata, ukandamizaji wa maombi ya mtoa huduma na marekebisho ya toleo lililosambazwa. Tofautisha kutokuwepo kwa shughuli
na kutokuwepo kwa telemetry. Tumia viwango vya msingi vilivyopimwa na malengo ya kiwango cha huduma,
si vizingiti vya asilimia vya muda wa kusubiri/vilivyobuniwa na kunakiliwa kutoka kwenye mfano.

## Unda mwongozo wa hatua unaoweza kutekelezwa

Kwa kila arifa, rekodi huduma iliyoathiriwa, ukali, mmiliki, hoja ya uchunguzi,
hatua salama ya kupunguza athari, njia ya kupandisha suala na uthibitishaji wa urejeshaji.

Kwa hitilafu nyingi za zana, linganisha matokeo ya zana na hitilafu za/pool na mtoa huduma.
Kwa majibu ya polepole, tenga muda wa kupata pool, muda wa hifadhidata, muda wa uundaji wa vekta,
na muda wa/gateway ya seva pangishi. Kwa suala la utengaji, zuia ufikiaji kupitia mchakato
ulioidhinishwa na hifadhi ushahidi uliosafishwa; usizime kamwe RLS ili kurejesha
upatikanaji.

Hitilafu ya exporter haipaswi kuonekana kimyakimya kana kwamba hakuna shughuli yenye afya. Fuatilia
uhamishaji/wa kushindwa kuflush kivyake na fafanua sera yenye mipaka ya kuacha/data zilizo kwenye bafa.
Vitambulisho vya ukaguzi na ufuatiliaji lazima viwe na ruhusa za kiwango cha chini na muda mfupi wa kuhifadhi.

## Zoezi

Nasa ripoti iliyofaulu ndani ya mfumo, duka lililokataliwa na hitilafu ya utegemezi
bila kurekodi hoja za faragha. Andaa rasimu ya dashibodi na kanuni ya arifa kwa kutumia
sehemu hizo za matukio. Kwa zoezi la wingu, chunguza hali hizo hizo za majaribio
kwenye rasilimali iliyokusudiwa.

Jipime: `tool_finished` hujumuisha uendeshaji uliofaulu na uliofeli
. Haiwezi peke yake kutumika kama kihesabu cha mafanikio.

## Ulichojifunza

Telemetry huwa na manufaa inapohifadhi mipaka ya maombi, faragha na maana ya
matokeo. [Iliyotangulia: usambazaji](../10-Deployment/README.md) |
[Inayofuata: mbinu bora](../12-Best-Practices/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->