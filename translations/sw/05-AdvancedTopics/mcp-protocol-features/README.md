# Vipengele vya itifaki katika programu ya MCP isiyo na hali

Somo hili linalenga [Vipimo vya MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Mifano yote ya Python inayoweza kutekelezwa hutumia **3.13.17** na rasmi `mcp` SDK
**2.3.0**. Sakinisha [requirements-test.txt](../../../../05-AdvancedTopics/requirements-test.txt) kwa
`pytest` **9.2.0** na seti ya vitegemezi iliyofungwa.

**Hatua ya 5 · Kina · Dakika 60–120 zinazokadiriwa**, bila kujumuisha usanidi, upakuaji,
na utoaji wa huduma za wingu. Kamilisha [Moduli ya 09](../../09-CaseStudy/README.md),
kisha andaa [mazingira ya majaribio ya ndani](../README.md#run-and-validate).
Muda wa kuishi (TTL) huonyesha muda ambao matokeo yaliyohifadhiwa kwenye akiba yanaweza kutumiwa tena.
JSON-RPC ndiyo umbizo la ujumbe linalotumiwa kwa maombi, majibu na hitilafu.
Matukio yanayotumwa na seva (SSE) husafirisha matukio ya seva kupitia HTTP.

## Malengo ya kujifunza

- Gundua uwezo wa seva bila kufanya mazungumzo ya kuanzisha muunganisho.
- Jaribu zana, rasilimali, violezo vya rasilimali na vidokezo.
- Ripoti maendeleo yanayohusu ombi husika na usafishe kazi zilizoghairiwa.
- Kamilisha ombi lenye mizunguko mingi ya kwenda na kurudi (MRTR).
- Tofautisha hitilafu za itifaki na kushindwa kwa utekelezaji wa zana.
- Tumia vidokezo vya sasa vya akiba, kanuni za uwekaji kumbukumbu na mipaka ya viendelezi.

## Endesha mifano halisi

Kutoka kwa `05-AdvancedTopics`:

```powershell
python samples\advanced_client.py
python -m pytest tests\test_advanced.py -q
```

Seva [seva](../../../../05-AdvancedTopics/samples/advanced_server.py) na
[mteja](../../../../05-AdvancedTopics/samples/advanced_client.py) ndizo chanzo kinachoweza kutekelezwa cha somo hili
somo hili. Mteja huwasha mchakato mdogo halisi wa stdio kwa kutumia `sys.executable`,
hutumia `Client(..., mode="2026-07-28")`, na huita ugunduzi, uorodheshaji wa zana,
usomaji wa rasilimali, upatikanaji wa vidokezo na zana inayoomba taarifa. Haitumii
`initialize()` wala kutangaza Roots, Sampling au Logging.

Mteja huchapisha `Protocol: 2026-07-28 complete`, orodha ya zana, rasilimali,
na matokeo kutoka kwa zana za muhtasari na uchunguzi. Amri ya majaribio huripoti muhtasari wa
mafanikio/na kushindwa. Ikiwa uingizaji `mcp` utashindwa, washa mazingira kutoka
kwenye [usanidi wa moduli](../README.md#run-and-validate) na uendeshe amri tena.

## Ugunduzi na metadata ya ombi

`server/discover` hutangaza matoleo yanayotumika, uwezo na utambulisho wa seva
utambulisho wa seva. Kila ombi hubeba kivyake toleo lake na uwezo wa mteja
katika `_meta`; kutambua mteja kunapendekezwa. SDK huweka
uga huu kiotomatiki. Ugunduzi si kipindi kilichothibitishwa wala ruhusa
inayotolewa. Usiamini metadata ya utambulisho wa mteja kama uthibitisho wa mpigaji simu.

Mteja huita waziwazi `client.session.send_discover("2026-07-28")`,
huthibitisha kilichorejeshwa `DiscoverResult`, na kukikubali. Katika SDK 2.3.0, kulazimisha hali ya
kisasa kunaweza kujaza mapema ugunduzi wa kubuni; kuiita tu
`session.discover()` baadaye hakuthibitishi kuwa uchunguzi wa waya ulifanyika.
Kukubali matokeo halisi husasisha metadata ya ndani bila kuunda kipindi cha
itifaki.

Matokeo ya kawaida yaliyofaulu huwa na `resultType: "complete"`Ugunduzi,
orodha, usomaji wa rasilimali na orodha za violezo vya rasilimali pia huwa na `ttlMs`
na `cacheScope`. TTL ya sifuri humaanisha kutotumia tena data kama bado ni mpya. Data ya faragha iliyohifadhiwa kwenye akiba
lazima ibaki imefungamanishwa na mpigaji simu aliyeidhinishwa, hata kama URI ya rasilimali inalingana.
Rejesha mpangilio thabiti wa zana; si lazima uwe wa kialfabeti.

## MRTR

Zana ya `prepare_brief` zana inahitaji chaguo la hadhira lisilo nyeti:

1. Mteja huita zana kwa mada.
2. Seva hukagua uwezo wa mteja wa kupokea ombi la taarifa na kurejesha
   `InputRequiredResult` pamoja na ombi la `elicitation/create` na skima ya kitu.
3. Mteja hukusanya hadhira na kujaribu tena zana ileile kwa kutumia
   `inputResponses`, huku ikitumia kitambulisho kipya cha ombi la JSON-RPC.
4. Seva husoma `ctx.input_responses`, huthibitisha jibu na kurejesha
   muhtasari uliokamilika.

Njia ya kiwango cha juu ya `Client` hushughulikia majaribio tena kupitia callback yake. Jaribio pia
hutumia `client.session.call_tool(..., allow_input_required=True)` kukagua matokeo ya
muda na kutoa jibu waziwazi. Kisaidizi cha zamani cha SDK 2.3.0 cha
`ctx.elicit()` kimekusudiwa **kutotumiwa** na seva ya kisasa. Hakuna kazi yenye athari inayofanyika kabla jibu halijathibitishwa.
Hali isiyo wazi

Ikiwa ipo, lazima irejeshwe bila mabadiliko. Linda `requestState`hali ya seva inayoathiri ufikiaji au mantiki ya biashara kwa kuifungamanisha na uadilifu, mhusika,
vigezo vya ombi na muda wa kuisha. Vitendo vya matumizi ya mara moja pia vinahitaji
ulinzi wa upande wa seva dhidi ya kurudiwa kwa ombi. Mfano huu wa hadhira wa kusoma tu hauhitaji
hali ya kuendeleza ombi, na hauchukulii uombaji taarifa kama uthibitishaji au idhini ya kitendo.
Maendeleo na kughairi

## huchakata kundi bandia lenye kikomo. Kila

`stream_observations` rekodi iliyokamilika huzalisha
; matokeo hurejeshwa tu wakati `ctx.report_progress(...)`kundi limekamilika. Mteja hutoa callback ya maendeleo ili kupokea arifa hizi
zinazohusu ombi husika.
Tumia await zinazoweza kughairiwa, makundi yenye vikomo, muda wa mwisho na

usafishaji. Usinaswe na `finally`
wala kukandamiza kughairiwa. Kughairi `BaseException` ombi la MCP hakurejeshi nyuma uandishi wa mfumo wa chini. Kabla ya kujaribu tena
ombi lililovunjika, amua kama programu inahitaji ufunguo wa kutofanya kitendo kilekile mara mbili.
Arifa za mabadiliko za muda mrefu ni za

, mtiririko wa majibu wa POST uliochaguliwa kwa hiari, si GET ya pekee wala chaneli ya SSE ya kipindi kizima. `subscriptions/listen`Maendeleo ya operesheni moja hubaki kwenye mtiririko wa majibu wa operesheni hiyo.
Rasilimali, vidokezo na hitilafu
Seva hutoa

## , kiolezo cha

, na `lesson://catalog`. Kigezo cha hati
`lesson://documents/{document}`huruhusiwa tu kutoka kwenye orodha iliyoruhusiwa badala ya kutafsiriwa kama njia ya mfumo wa faili. Kidokezo `review_evidence`huunda ingizo linalopendekezwa kwa modeli; si sera ya idhini inayoweza kutekelezwa.
Hitilafu
Ushughulikiaji wa sasa

| Toleo lisilotumika | JSON-RPC |
| --- | --- |
| , pamoja na matoleo yanayotumika | Kutolingana kwa kichwa cha uelekezaji wa HTTP `-32022`JSON-RPC |
| Uwezo unaohitajika haupo/JSON-RPC | Rasilimali haipo au vigezo si sahihi `-32020` |
| JSON-RPC | Mbinu haijulikani `-32021` |
| JSON-RPC | Hitilafu ya uthibitishaji wa zana `-32602` |
| hitilafu ya mtoa huduma | Matokeo ya zana yenye `-32601` |
| Kupitia Streamable HTTP, msimbo wa hali hubeba sehemu ya jibu:/Mbinu isiyotumika, kama | iliyoondolewa, hurejesha HTTP `isError: true` |

pamoja na

- . Hii ni tofauti na jibu tupu la `ping`kutoka kwa kituo kisichotumia `404` MCP kabisa.
  `-32601`POST ya arifa iliyokubaliwa hurejesha `404` bila mwili. Kiini cha Julai
  hakifafanui arifa yoyote ya mteja ambayo mteja wa HTTP anahitaji kutuma; ili kughairi
- ombi la HTTP, funga jibu lake. `202 Accepted` Wakati simu inatoa maendeleo kabla haijakamilika, seva huanzisha
  jibu. Seva ZINAPASWA kutuma
  ili
- proksi zisihifadhi data kwenye bafa, na maoni ya SSE ya vipindi huifanya iendelee kuwa hai. Simu ambayo
  `text/event-stream` haitoi chochote hurejesha JSON ya kawaida. `X-Accel-Buffering: no` na
  katika
  majaribio

`test_http_request_contract_and_boundary` .py
`test_progress_commits_an_unbuffered_sse_response_and_plain_results_stay_json`
hukagua kila kisa. [Inua/test_advancedya SDK kwa hitilafu za zana zinazotarajiwa; usirejeshe mfuatano unaoonekana kuwa wa mafanikio unaoanza kwa “Error”. Usifichue URL za mtoa huduma](../../../../05-AdvancedTopics/tests/test_advanced.py) zenye funguo, tokeni au data ghafi za hitilafu.

Uwekaji kumbukumbu na viendelezi `ToolError` Andika kumbukumbu za uendeshaji kwenye stderr kwa stdio, kamwe stdout. Pendelea
OpenTelemetry kwa telemetry ya mifumo iliyosambazwa. Logging ya itifaki imeacha kutumika; ikiwa
unaitunza, weka

## kwenye

kila
simu inayoomba
na usitoe ujumbe wa itifaki kwa simu zisizoiomba. `io.modelcontextprotocol/logLevel` na **zimeondolewa.** Tasks za muda mrefu zilihamishwa kutoka kwenye kiini hadi kwenye
kiendelezi cha Tasks `logging/setLevel`
Kubali usaidizi wa viendelezi kwa uwazi. Usinakili mifano ya zamani ya majaribio ya `ping` au

kwenye utekelezaji wa sasa. Sampuli hii ya kiini yenye mipaka haitangazi Tasks.
[Fanyia majaribio](https://modelcontextprotocol.io/extensions/tasks).
Kagua matokeo ghafi ya MRTR kwenye jaribio. Kataa ombi la taarifa na uthibitishe
`tasks/result` kuwa hakuna muhtasari unaorejeshwa. Ongeza jaribio la kughairi linalohusu operesheni ya mtoa huduma `tasks/list` unayoidhibiti, ikijumuisha usafishaji wa rasilimali zake, badala ya kudhani kuwa kughairi
kunarejesha nyuma kitendo cha nje.

## Kagua na fanya muhtasari

Je, matokeo ya
yanaidhinisha athari ya upande? Hapana. Huomba
maelezo ya ziada; idhini na kibali chochote kinachohitajika hubaki tofauti.
Ugunduzi hueleza uwezo, na kila ombi la sasa hubeba metadata yake

## badala ya kutegemea kipindi cha itifaki.

Marejeleo `input_required` Rekodi ya mabadiliko ya toleo
MRTR
Msimbo wa chanzo wa Python SDK katika v2.3.0
Kinachofuata

## Iliyotangulia

- [usafirishaji maalum](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
- [Inayofuata](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr)
- [hoja za wapangaji wengi zinazokinzana kiadui.](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)

## Protocol features katika programu ya MCP isiyo na hali

**MCP specification 2026-07-28:** [Mifano ya Python inayoweza kutekelezwa hutumia](../mcp-transport/README.md) ·
**muda uliokadiriwa wa dakika 60–120:** [hoja za wapangaji wengi zinazokinzana kiadui.](../mcp-adversarial-agents/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->