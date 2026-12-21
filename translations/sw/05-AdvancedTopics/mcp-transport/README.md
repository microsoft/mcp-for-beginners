# Badilisha usafirishaji bila kubadilisha MCP

Somo hili linalenga [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Tumia Python **3.13.17** na rasmi `mcp` SDK **2.3.0**, iliyobandikwa katika
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Hatua ya 5 · Juu · Muda unaokadiriwa dakika 60–120**, bila kujumuisha usanidi, upakuaji,
na utoaji wa rasilimali za wingu. Kamilisha [Moduli ya 09](../../09-CaseStudy/README.md)
na uandae [mazingira ya majaribio ya ndani](../README.md#run-and-validate).
Usafirishaji hubeba ujumbe wa MCP kati ya mteja na seva.
Ujumbe sumu hushindwa kuchakatwa mara kwa mara na huhitaji sera ya ushughulikiaji iliyokusudiwa badala ya mzunguko usioisha wa kujaribu tena.
Operesheni ya aina ya idempotent inaweza kurudiwa bila kusababisha athari ya ziada.
Matukio yanayotumwa na seva
SSE (ni njia ya seva kutuma matukio kupitia HTTP.) JSON-RPC ni umbizo la ujumbe linalotumiwa kwa maombi na majibu.
Ombi lenye safari nyingi za kwenda na kurudi
MRTR (huiwezesha seva kuomba ingizo kabla mteja) hajaribu tena operesheni kwa kutumia jibu.
Malengo ya kujifunza

## Tenganisha

- semantiki za MCP/na utaratibu wa uwasilishaji wa transport.
- Tekeleza foleni zenye mipaka, uhusishaji wa majibu, na usafishaji wa kughairi.
- Hifadhi metadata ya kila ombi na tabia ya sasa ya ugunduzi.
- Tathmini miundo ya Event Grid/na Event Hubs bila kubuni violesura vya SDK.
- Pendelea transport za kawaida wakati mteja anayeweza kuingiliana anahitaji kuunganishwa.

## Endesha mfano

ya [transport ya foleni](../../../../05-AdvancedTopics/samples/queue_transport.py) inaonyesha
mpaka wa adapta. Inatumia miito ya kurudi ya kiwango cha chini iliyo ya umma, `Server` miito ya kurudi,
mitiririko ya kumbukumbu ya SDK rasmi, na `ClientSession`.

Kutoka `05-AdvancedTopics`:

```powershell
python samples\queue_transport.py
python -m pytest tests\test_advanced.py -q
```

Mfano wa foleni unaorodhesha `echo` zana na kuchapisha `Bounded queue transport`.
Majaribio yanaonyesha muhtasari wa ufaulu//kushindwa. Ikiwa `mcp` haiwezi kuingizwa, washa mazingira
kutoka kwenye usanidi wa [moduli](../README.md#run-and-validate).

Foleni mbili zenye kikomo za ujumbe mmoja hubeba `SessionMessage` vitu kati ya
mteja na seva. SDK hushughulikia vitambulisho vya maombi, ugunduzi, metadata ya toleo,
michoro, na bahasha za majibu. Adapta huanzisha seva katika kikundi cha
kazi na kuighairi na/kuiunganisha muunganisho unapofungwa. Uthibitishaji wa payload
huwekea ingizo la mwangwi kikomo cha vibambo 1,000.

Hii ni **transport ya kufundishia ndani ya mchakato**, si umbizo la waya la broker,
foleni endelevu, au utaratibu wa uidhinishaji uliosambazwa. Haimaanishi kuwa ina
muunganisho wa Event Grid, Event Hubs, Kafka, au Pulsar. Adapta halisi ya mtandao
lazima iserialize na kuthibitisha fremu na kuthibitisha utambulisho wa rika zake kwa kujitegemea.

## Hifadhi mkataba wa sasa

Kila ombi linajitosheleza; ugunduzi hauundi kipindi.
Tumia `server/discover`, toleo la kila ombi na uwezo wa mteja, na
`resultType` kwenye matokeo. Orodha thabiti hujumuisha vidokezo vya sasa vya akiba. Weka
utambulisho wa ujumbe wa transport tofauti na kitambulisho cha ombi la JSON-RPC.

Peleka arifa za maendeleo na uchunguzi zinazohusu ombi pamoja na
operesheni iliyoanzisha. Rudisha matokeo ya MRTR `input_required` na uchakate jaribio jipya la
mteja badala ya kufanya miito ya nyuma ya RPC isiyoombwa. Thibitisha hali yoyote ya
kuendelea na usihitimishe uidhinishaji kutokana na kizigeu cha foleni.

Uwasilishaji wa angalau mara moja wa broker endelevu haufanyi zana yenye athari za upande kuwa
ya mara moja tu. Bainisha idempotency ya programu, ukandamizaji wa nakala rudufu, muda wa
kuhifadhi wenye mipaka, makataa, kughairi, na ushughulikiaji wa ujumbe sumu. Uwasilishaji upya
baada ya matokeo yasiyo na uhakika haupaswi kutekeleza kimyakimya operesheni ya kulipia mara mbili.

## Mbadala wa kawaida wa HTTP

Sampuli ya [HTTP](../../../../05-AdvancedTopics/samples/http_server.py) hutumia transport rasmi ya Streamable HTTP
na ukaguzi wa Host ya loopback/wa Origin. Iendeshe kutoka kwenye saraka ya moduli:

```powershell
python samples\http_server.py
```

Maombi ya POST ya sasa hubeba `Mcp-Method` na `Mcp-Name` inapohitajika.
`MCP-Protocol-Version` na metadata ya mwili lazima vilingane. Mitiririko ya GET, vitambulisho vya matukio ya SSE,
vitambulisho, `Last-Event-ID` uwasilishaji upya, na vichwa vya kipindi cha itifaki si sehemu ya
transport ya sasa. Arifa za mabadiliko za muda mrefu hutumia mtiririko wa POST
`subscriptions/listen` uliochaguliwa.

Seva ya hesabu za ndani haijawekewa uthibitishaji kimakusudi na haina data yoyote
iliyolindwa. Tumia mfano wa [OAuth](../mcp-oauth2-demo/README.md) kabla ya
kubuni uwekaji wa mbali uliolindwa.

## Zoezi la usanifu wa Event Grid na Event Hubs

Weka mwisho wa MCP wa kawaida kwenye ukingo na utumie broker nyuma ya zana
isipokuwa mteja na seva wote watekeleze kimakusudi transport maalum ileile.
Hii huhifadhi uwezo wa wateja kuingiliana na kutenganisha semantiki za uwasilishaji wa broker
na tabia ya itifaki.

Kwa Event Grid, amua jinsi webhook inavyothibitisha kupokea kando na
kukamilika kwa zana, jinsi matukio rudufu yanavyotambuliwa, na mahali ambapo jibu linaweza
kupatikana. Kwa Event Hubs, fafanua funguo za partition, checkpoint za watumiaji,
mpangilio, na muda wa kuhifadhi. Katika miundo yote miwili, tumia vitambulisho vinavyosimamiwa, ruhusa za kiwango cha chini,
usimbaji fiche, telemetry salama, na uidhinishaji kwa kila operesheni.

Jaribu uwasilishaji usiofuata mpangilio, uwasilishaji rudufu, ujumbe wenye ukubwa kupita kiasi,
kughairi, maombi yaliyoisha muda wake, na majibu yaliyopotea. Pima muda wa kusubiri na kina cha foleni
chini ya mzigo wa kazi wenye mipaka. Majaribio ya sampuli ya foleni hayathibitishi uwasilishaji wa broker hai wa Azure,
uwekaji, au utendaji; hayo yanahitaji rasilimali zilizotolewa na
majaribio tofauti.

## Kagua na fanya muhtasari

Je, mfano wa foleni ndani ya mchakato hutoa uwasilishaji endelevu? Hapana. Foleni zake zenye mipaka
zinaonyesha ubadilishanaji wa ujumbe na usafishaji ndani ya mchakato mmoja. Adapta iliyosambazwa
inahitaji tabia ya uthibitishaji, uwasilishaji na uchezaji upya iliyothibitishwa kwa kujitegemea,
huku ikihifadhi mkataba wa ombi na jibu wa MCP.

## Marejeleo

- [Mahitaji ya transport](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports)
- [Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [Python SDK v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)

## Nini kinafuata

**Iliyotangulia:** [uhandisi wa muktadha](../mcp-contextengineering/README.md) ·
**Inayofuata:** [vipengele vya itifaki](../mcp-protocol-features/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->