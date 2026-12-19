# Rejesha maudhui ya MCP ya aina nyingi

Somo hili linalenga [vipimo vya MCP vya 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Tumia Python **3.13.17** na `mcp` **2.3.0**, zilizobainishwa katika
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Hatua ya 5 · Mahiri · Makadirio ya dakika 60–120**, bila kujumuisha usanidi, upakuaji,
na usanidi wa huduma za wingu. Kamilisha [Moduli ya 09](../../09-CaseStudy/README.md),
kisha tayarisha [mazingira ya majaribio ya ndani](../README.md#run-and-validate).
Maudhui ya aina nyingi huchanganya fomati kama vile maandishi, picha na sauti.
Aina ya MIME hutambua fomati ya maudhui, kama vile `image/png`.
Ughushi wa ombi la upande wa seva (SSRF) husababisha seva kuleta lengwa lisilokusudiwa la
mtandao.
Urekebishaji wa msimbo wa mapigo (PCM) huwakilisha sauti kama mfululizo wa sampuli za kidijitali.

## Malengo ya kujifunza

- Tofautisha usafirishaji wa picha/na sauti na uchanganuzi au uzalishaji wa modeli.
- Rejesha vizuizi vingi vya maudhui vyenye aina tofauti kutoka kwa zana moja.
- Hifadhi aina za MIME na uthibitishe ukubwa na chanzo cha data inayotumwa.
- Buni mbadala wa maandishi unaofikika kwa matokeo yasiyo ya maandishi.

## Endesha mfano

Kipengee cha `media_preview` zana katika [advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py)
hurejesha matokeo halisi ya `CallToolResult` yenye maandishi, PNG iliyosimbwa kwa base64, na
faili fupi ya PCM WAV. SDK husimba `mimeType` na sehemu inayohitajika ya
`resultType: "complete"` uga.

Midia hii ni ya **kubuniwa**: picha ya pikseli moja na sekunde 0.1 za
ukimya. Haimaanishi kuwa kuna uelewa wa picha, utambuzi wa matamshi au uzalishaji wa moja kwa moja kutoka kwa
mtoa huduma. Maandishi yanayoandamana nayo yanaeleza hasa kilichorejeshwa.

Kutoka `05-AdvancedTopics`, endesha:

```powershell
python -m pytest tests\test_advanced.py -q
```

Mteja rasmi wa SDK huita zana; jaribio hufungua picha na faili ya WAV iliyorejeshwa
na kukagua saini ya PNG, kisha kusoma idadi ya fremu za sauti. Ili kuchunguza
seva kwa njia shirikishi, sanidi seva pangishi yako ya MCP ili izindue
`samples\advanced_server.py` kwa kutumia mazingira yale yale ya Python.
Tarajia muhtasari wa mafanikio/na kushindwa wa pytest; jaribio lililofaulu linathibitisha data za majaribio hizi,
si kwamba modeli inazielewa. Ikiwa `mcp` haiwezi kuingizwa,
amilisha mazingira katika [usanidi wa moduli](../README.md#run-and-validate).

## Mipaka ya uchanganuzi na uzalishaji

Vizuizi vya maudhui vya MCP husafirisha data zenye aina maalum. Mtoa huduma bado lazima afanye uchanganuzi wa picha,
unukuzi au usanisi. Tumia usambazaji uliosanidiwa unaotumia
aina hiyo ya maudhui na API yake iliyoandikwa. Usidhani kuwa modeli yoyote ya gumzo au
Responses inasaidia uzalishaji wa sauti au picha.

Somo la [mtoa huduma wa moja kwa moja](../mcp-sampling/README.md) linaonyesha utengaji wa vitambulisho
na uingizaji wa mtoa huduma kwa kutumia zana ya uzalishaji wa maandishi iliyojaribiwa. Tumia
mipaka hiyo unapoongeza mtoa huduma wa midia: jaribu umbo halisi la ombi,
uwezo wa/modeli/usambazaji, ubadilishaji wa jibu na njia ya kushughulikia hitilafu. Mfano wa ndani
haujaribu uchanganuzi na uzalishaji wa picha au sauti wa moja kwa moja; shughuli hizo
zinahitaji mtoa huduma aliyesanidiwa.

## Usalama na utumiaji

Ruhusu aina za MIME zinazotumika pekee na fungua msimbo wa/data inayotumwa na uithibitishe kabla ya kuichakata.
Weka vikomo vya ukubwa uliosimbwa, vipimo vya picha vilivyofunguliwa, muda wa sauti na gharama za mtoa huduma.
Usipakie njia zisizojulikana au kufuata URL za midia zilizotolewa na modeli bila
idhini na vidhibiti vya SSRF. Changanua kodeki zisizoaminika au zitenganishe inavyohitajika
kwa usambazaji wako.

Chukulia maandishi yaliyopachikwa na matamshi yaliyonakiliwa kuwa ingizo lisiloaminika. Yanaweza kuwa na
maelekezo, lakini maelekezo hayo hayawezi kubatilisha sera ya programu.
Usiweke midia nyeti kwenye kumbukumbu na upate idhini kabla ya kuituma kwa
mtoa huduma wa nje. Toa mbadala wa maandishi wenye maana na hifadhi maelezo ya chanzo
na mihuri ya muda inapofaa.

## Zoezi

Badilisha picha ya kubuniwa na faili ya majaribio ya ndani iliyoidhinishwa. Ongeza kikomo cha ukubwa
na majaribio ya data na aina ya MIME zisizokubalika. Kisha buni zana ya unukuzi
inayotumia mtoa huduma, yenye masharti wazi ya kuhifadhi data na idhini;
usiitaje kuwa imethibitishwa hadi ujaribu API ya moja kwa moja.

## Kagua na ufanye muhtasari

Je, kupokea kizuizi cha maudhui cha PNG kunamaanisha kuwa modeli imeitafsiri picha? Hapana.
MCP husafirisha maudhui yenye aina maalum; modeli au mtoa huduma tofauti hufanya
uchanganuzi. Data ya majaribio ina pikseli moja ya kubuniwa, ukimya na
mbadala wa maandishi unaozieleza.

## Kinachofuata

**Iliyotangulia:** [muunganisho](../mcp-integration/README.md) ·
**Inayofuata:** [muktadha dhahiri](../mcp-root-contexts/README.md).
Ili kujikumbusha kuhusu uidhinishaji, pitia tena somo la [OAuth la Hatua ya 3](../mcp-oauth2-demo/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->