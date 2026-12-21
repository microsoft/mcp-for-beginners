# Dhana kuu za usanifu

Somo hili linalenga [vipimo vya MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Tumia CPython **3.13.17**, **mcp 2.3.0**, na Inspector ya hiari **2.18.0**.
Hili ni somo la usanifu kwa [programu ya pamoja](../solution/README.md),
si seva nyingine inayojitegemea.
Tenga dakika 45–90, bila kujumuisha usanidi na upakuaji. Soma
[utangulizi](../00-Introduction/README.md) kwanza; zoezi la nje ya mtandao
pia linahitaji [usanidi wa suluhisho](../solution/README.md#run-without-external-services).

## Malengo ya kujifunza

- Changanua tabaka za itifaki, biashara, data na miundombinu.
- Eleza jukumu la kila kipengele.
- Buni skima ya uhusiano ya wapangaji wengi.
- Tekeleza udhibiti wa muunganisho na usimamizi wa muda wa maisha ya rasilimali.
- Tumia mifumo ya kushughulikia hitilafu na kuweka kumbukumbu.
- Tathmini maafikiano ya usanifu.

## Fuata grafu ya utegemezi

| Faili | Jukumu | Isome kwa ajili ya |
| --- | --- | --- |
| [server.py](../../../../11-MCPServerHandsOnLabs/solution/server.py) | `MCPServer`, zana, ukaguzi wa principal, MRTR | Mipaka ya maombi |
| [retail.py](../../../../11-MCPServerHandsOnLabs/solution/retail.py) | Mipangilio, itifaki za hazina na embedder, adapta halisi | Muda wa maisha wa rasilimali na SQL |
| [schema.sql](../../../../11-MCPServerHandsOnLabs/solution/schema.sql) | Majedwali ya Retail, funguo, RLS na faharasa | Uadilifu wa data |
| [client.py](../../../../11-MCPServerHandsOnLabs/solution/client.py) | Mteja rasmi, ugunduzi na miito iliyo wazi | Mtiririko wa itifaki wa upande wa mwenyeji |
| [ingest.py](../../../../11-MCPServerHandsOnLabs/solution/ingest.py) | Uingizaji wa embedding unaofanywa na waendeshaji pekee | Kutenganisha mamlaka ya kusoma na kuandika |

`create_server(repository, embedder, principal)` huunganisha SDK rasmi na
vitegemezi vya nje vilivyodungwa. Mfumo wa uzalishaji huunda adapta halisi katika
`dependencies`; majaribio huunda feki katika kifurushi cha majaribio. Hakuna kigezo cha mazingira cha uzalishaji kinachozima usalama au kubadilisha hifadhidata kwa data ghushi.
kinachozima usalama au kubadilisha hifadhidata kwa data ghushi.

Muda wa maisha wa mfumo wa uzalishaji hufungua pool na mteja wa HTTP mara moja na kuvifunga wakati wa
kuzima. Kila operesheni ya hifadhidata hupata muunganisho na muamala wake.
Usihifadhi muunganisho uliokopwa, uteuzi wa duka, au tokeni ya bearer kwenye
kitu cha kimataifa cha mchakato cha "mtumiaji wa sasa".

## Tenganisha muda wa maisha wa usafirishaji na mamlaka

Maombi ya MCP 2026-07-28 yanajitegemea. Kutumia tena muunganisho wa HTTP au bomba la stdio
hakuthibitishi uhalali wa operesheni mpya. Principal ya mchakato wa ndani
huwekwa na mwendeshaji wake anayeaminika, huku kila mwito wa zana ukitoa duka lake na
vigezo vya swali.

Kwa matumizi ya mbali ya watumiaji wengi, pata principal kutoka kwenye tokeni inayothibitishwa kwenye
**kila ombi la HTTP**, kisha tumia principal hiyo inayohusu ombi pekee katika mpaka huo huo wa huduma
wa huduma. Usifanye `ALLOWED_STORES` kidhibitiwe na mteja au kutumia kichwa kilichowasilishwa
kama utambulisho bila mkataba wa lango lililolindwa na kuthibitishwa.

Hakuna kishikio cha programu kinachohitajika kati ya miito kwa maswali haya yenye mipaka. Ukiongeza
uwekaji kurasa au kazi ya ripoti, kifanye kishikio hicho kiwe wazi, kisichoeleweka kwa urahisi, cha muda mfupi,
kinachoweza kubatilishwa na kinachohusishwa na mpigaji aliyethibitishwa, mpangaji, operesheni na
hoja zilizosanifishwa. Thibitisha tena idhini kwa kila utafutaji. Kishikio si kitambulisho cha bearer
wala ruhusa ya kubadilisha duka.

## Buni safu ya hifadhidata

Kila jedwali linalomilikiwa na mpangaji linajumuisha `store_id`. Funguo za kigeni ambatani huzuia
kipengee cha mstari katika duka moja kuelekeza kwenye bidhaa au mauzo ya duka jingine.
Maswali yanajumuisha kigezo wazi cha duka **na** hutumia RLS kama ulinzi wa ziada.

`PostgresRepository.connection` hufungua `transaction(readonly=True)` na kupiga miito
`set_config('app.store_id', $1, true)`. Ya mwisho `true` hufanya muktadha kuwa
wa ndani ya muamala. Kukabidhi, kurejesha nyuma na kughairi lazima vyote vitoe
muunganisho bila kuacha duka la mpigaji anayefuata likiambatishwa.

Jukumu la wakati wa utekelezaji si mmiliki wa jedwali, msimamizi mkuu, wala `BYPASSRLS` jukumu. Lina ruhusa za
SELECT pekee. Pool huweka kikomo cha miunganisho inayotumika kwa wakati mmoja kuwa mitano na
huweka muda wa amri wa sekunde kumi kama muda wa/tamko. Hivi ni vikomo vya mfano,
si ushauri wa jumla wa ukubwa wa mfumo.

## Chagua hitilafu na telemetry zinazofaa

Hitilafu zinazotarajiwa za ingizo, uidhinishaji na utegemezi huwa hitilafu za zana,
si ripoti zilizofanikiwa lakini tupu. Maelezo ya/mtoa huduma wa hifadhidata yabaki katika
uchunguzi wa waendeshaji pekee kama aina za hitilafu zilizosafishwa. Majina ya zana na muda uliotumika ni
lebo salama za kiutendaji; vidokezo ghafi, thamani za SQL, tokeni na rekodi za wateja
si salama.

Zana ya ripoti huandika idadi ya safu iliyosafishwa kwenye stderr kupitia
`logging` moduli ya Python. Haitumi arifa za kumbukumbu za MCP: uwekaji kumbukumbu wa itifaki
(`logging/setLevel`, `notifications/message`) umepitwa na wakati katika 2026-07-28, kwa hiyo
sampuli haitegemei kiratibu kumbukumbu cha SDK kilichopitwa na wakati. Ombi ambalo
linatoa ufunguo wa `io.modelcontextprotocol/logLevel` metadata bado halipokei arifa ya kumbukumbu ya
itifaki. Kumbukumbu za waendeshaji hubaki kwenye stderr ili stdout iendelee kuwa
JSON-RPC ya MCP.

## Zoezi

Endesha [seti ya majaribio ya nje ya mtandao](../solution/README.md#run-without-external-services).
Fuatilia ripoti moja iliyofanikiwa na hitilafu moja ya hifadhidata kupitia msimbo chanzo na
majaribio. Kisha chora mpaka wako wa tabaka kwa principal ya mbali iliyothibitishwa kwa tokeni
bila kubadilisha kiolesura cha hazina.

Linganisha usanifu wa RLS wa skima inayoshirikiwa na hifadhidata tofauti kwa kila mpangaji. Jadili
idadi ya miunganisho, uhamishaji wa skima, urejeshaji wa nakala rudufu, makosa ya waendeshaji na
upeo wa athari. Eleza kwa nini kulazimisha uchanganuzi wa faharasa au kupanua pool bila vipimo
kunaweza kuzorotesha utendaji.

Kagua jibu lako: mipangilio ya duka ya ndani ya muamala huisha na muamala,
ilhali pool inaweza kutumia tena muunganisho. Hifadhidata tofauti kwa kila mpangaji hutoa
mpaka tofauti wa utenganishaji lakini huongeza kazi ya utoaji na uhamishaji wa skima.

## Ulichojifunza

Shiriki miundombinu, si mamlaka ya mtumiaji isiyoelezwa wazi.
[Iliyotangulia: utangulizi](../00-Introduction/README.md) |
[Inayofuata: usalama na wapangaji wengi](../02-Security/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->