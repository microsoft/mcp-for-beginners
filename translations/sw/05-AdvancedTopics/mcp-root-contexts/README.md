# Muktadha wa wazi na vishikio vinavyotolewa na seva

Somo hili linalenga [vipimo vya MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Mfano unatumia Python **3.13.17** na rasmi `mcp` SDK **2.3.0**.

**Hatua ya 5 · Ya juu · Inakadiriwa dakika 60–120**, bila kujumuisha usanidi, upakuaji,
na utoaji wa huduma za wingu. Kamilisha [Moduli ya 09](../../09-CaseStudy/README.md)
na uandae [mazingira ya majaribio ya ndani](../README.md#run-and-validate).
Handle ni kitambulishi kisicho wazi kinachotumiwa kurejelea hali iliyohifadhiwa kwenye seva. OS humaanisha
mfumo wa uendeshaji.

## Malengo ya kujifunza

- Pitisha muktadha kwa uwazi kupitia hoja za zana na URI za rasilimali.
- Tenganisha uteuzi wa muktadha na ruhusa ya kufikia data.
- Unda, tumia, acha muda wa kishikio fiche cha muktadha uishe, na ukibatilisha.
- Buni hali inayodumu kati ya miito bila vipindi vya itifaki.

## Kwa nini hii inachukua nafasi ya Roots

Programu mara nyingi huhitaji maombi kadhaa kurejelea hati hiyo hiyo. Hilo
halihitaji mteja kutangaza mizizi ya mfumo wa faili au seva kukumbuka
muunganisho ulioanzishwa. Chagua mojawapo ya mifumo mitatu ya sasa:

| Sharti | Muundo |
| --- | --- |
| Muktadha mdogo | Pitisha jina la hati lililo kwenye orodha iliyoruhusiwa kama hoja |
| Maudhui yanayoweza kufikiwa | Soma `lesson://documents/weather` |
| Hali inayodumu kati ya miito | Pitisha kipini kisicho wazi kilichoundwa na seva kama hoja |

Wala URI wala handle si uamuzi wa idhini. Njia ya mfumo wa faili iliyotolewa
haitoi ruhusa ya kusoma njia hiyo.

## Endesha mfano

Kutoka `05-AdvancedTopics`, sakinisha [mahitaji yaliyoainishwa](../../../../05-AdvancedTopics/requirements.txt)
katika mazingira pepe, kisha endesha:

```powershell
python samples\advanced_client.py
```

Hiyo [seva](../../../../05-AdvancedTopics/samples/advanced_server.py) hutumia orodha ndogo ya nyaraka za umma
zinazoruhusiwa badala ya kukubali njia holela za mfumo wa faili. Huyo
[mteja](../../../../05-AdvancedTopics/samples/advanced_client.py) hufungua `weather`, kisha hupitisha kilichorejeshwa
kishikio kwa `read_context`, na kukifunga ndani ya `finally` kizuizi. Hutumia
`Client(..., mode="2026-07-28")`; hakuna mabadilishano ya ishara ya uanzishaji.

Hii `ContextStore` huunganisha kila kishikio na utambulisho wa OS wa ndani, hukifanya kiishe muda wake
baada ya sekunde 60, na hukagua tena orodha ya ruhusa ya hati katika kila usomaji. Kufutwa kwa ruhusa
huondoa kishikio. Vishikio visivyojulikana, vilivyoisha muda wake, vilivyo vya mmiliki asiye sahihi, na vilivyofutwa hutoa
hitilafu ileile ili wanaoita wasiweze kutofautisha kishikio cha mtumiaji mwingine.

Huu ni **mfano wa muktadha wa stdio pekee**. Uhusishaji wake na mtumiaji wa OS unafaa
kwa mchakato mdogo ulioanzishwa ndani ya mashine hiyo, si seva ya HTTP ya mbali inayoshirikiwa. Toleo lililosambazwa
lazima lipate utambulisho wa mtumiaji kutoka kwa programu ya kati ya uthibitishaji iliyothibitishwa,
si kutoka kwa hoja ya zana, metadata ya mteja, au kichwa cha ombi kisichoaminika.
Hifadhi vidhibiti katika hifadhi ya pamoja iliyoidhinishwa ikiwa nakala nyingi zinavihitaji.
Dumisha muda wa kuisha na ukaguzi wa idhini kwa kila operesheni hata kama kidhibiti
hakiwezekani kukisia kutokana na kriptografia.

## Thibitisha kuwa kidhibiti cha mpigaji A kimekataliwa kwa mpigaji B

`test_caller_a_handle_is_denied_to_caller_b_over_mcp` katika
[`tests/test_advanced.py`](../../../../05-AdvancedTopics/tests/test_advanced.py) huendesha wateja wawili ndani ya mchakato
wateja dhidi ya moja inayoshirikiwa `ContextStore`, pamoja na vitambulisho `alice` na `bob`,
na kujadiliana `2026-07-28`. Alice hufungua muktadha na kupata kitambulisho. Bob
hutumia tena kitambulisho hicho hicho na hupokea `Context unavailable` hitilafu ileile kama
kitambulisho bandia, kwa hiyo hitilafu haifichui kwamba kitambulisho hicho kipo. Ombi la Bob
`close_context` pia hushindwa, na Alice bado anaweza kusoma baadaye. Ondoa
`entry.principal != principal` ukaguzi katika `ContextStore.read` na jaribio hili
litashindwa. Kitambulisho hutaja hali; hakimpi mpigaji mamlaka kamwe.

## MRTR si kikao

Wakati zana inahitaji maelezo zaidi yasiyo nyeti, rudisha `InputRequiredResult`
na umruhusu mteja kujaribu tena operesheni ya awali kwa kutumia `inputResponses`.
Somo la [itifaki](../mcp-protocol-features/README.md) hufanyia mazoezi mtiririko huo.
Ukitumia `requestState`, husisha hali iliyolindwa kwa uadilifu na mhusika mkuu,
operesheni, vigezo na muda mfupi wa kuisha; tekeleza matumizi ya mara moja pekee upande wa seva wakati
operesheni inapohitaji. Mfano huu hauhitaji `requestState` kwa sababu uchaguzi wake wa
hadhira huathiri tu muhtasari wa kusoma pekee.

## Zoezi

Endesha majaribio ya muktadha, kisha ongeza hati ya tatu kwenye orodha ya hati zinazoruhusiwa kwenye seva.
Thibitisha kuwa jina lisilojulikana, mfuatano wa traversal, mmiliki asiye sahihi, kishikio kilichoisha muda,
na kishikio kilichofungwa hushindwa. Eleza mahali ambapo uthibitishaji ungetoa utambulisho katika
utumiaji wa mfumo wa mbali.

```powershell
python -m pytest tests\test_advanced.py -q
```

## Historia: jinsi Roots zilivyokuwa zikifanya kazi

> [!NOTE]
> Hapo awali `2026-07-28`, seva ingeweza kutuma bila kuombwa `roots/list` ombi
> ili kujua ni saraka zipi mteja alikuwa amefichua. Roots imeondolewa kwenye matumizi katika
> `2026-07-28` na inaweza kustahiki kuondolewa kuanzia au baada ya 2027-07-28; tarehe hiyo
> si ahadi ya kuondolewa. Seva ambayo bado inahitaji roots kwa
> utangamano huziomba ndani ya matokeo ya MRTR `input_required` matokeo, badala ya kama
> ombi lililoanzishwa na seva. Roots hazikuwa kamwe mpaka wa udhibiti wa ufikiaji: mteja
> hazitekelezi, kwa hivyo seva bado huidhinisha kila njia.
> Fundisha matumizi ya hoja zilizo wazi, URI za rasilimali, na vishikizo vilivyoundwa na seva badala yake,
> kama somo hili linavyofanya.

## Angalia na ukumbuke

Je, kumiliki handle kunathibitisha kwamba mwombaji anaweza kusoma hati? Hapana.
Seva lazima imkague mwombaji na muda wa kuisha kwa kila usomaji. Mfano huu wa ndani hufungamanisha
handle na mtumiaji wa mfumo wa uendeshaji; huduma inayotumiwa kwa pamoja inahitaji mhusika aliye
idhinishwa na hifadhi inayofaa ya pamoja.

## Marejeo

- [Vipengele vilivyopitwa na wakati na mbadala zake](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
- [Mzunguko wa maisha usio na hali](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle)
- [Maombi yenye mizunguko mingi ya kwenda na kurudi](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr)

## Kinachofuata

**Iliyotangulia:** [maudhui ya aina nyingi](../mcp-multi-modality/README.md) ·
**Inayofuata:** [uelekezaji](../mcp-routing/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->