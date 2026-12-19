# Kuchakata data ya wakati halisi kupitia MCP

> Somo hili linalenga [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Mifano inayoweza kuendeshwa hutumia Python **3.13.17** na `mcp` **2.3.0** kutoka
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Hatua ya 5 · Kina · Dakika 60–120 zinazokadiriwa**, bila kujumuisha usanidi, upakuaji,
na usanidi wa huduma za wingu. Kamilisha [Moduli ya 09](../../09-CaseStudy/README.md)
na uandae [mazingira ya majaribio ya ndani](../README.md#run-and-validate).
Broker ni huduma inayopokea na kusambaza matukio kati ya programu.
Usajili wa Pulsar hufafanua jinsi watumiaji wanavyoshiriki na kukiri ujumbe.
Matukio yanayotumwa na seva (SSE) ni njia ya seva kutuma matukio kupitia HTTP.

## Malengo ya kujifunza

- Tofautisha utiririshaji wa data wa broker na utiririshaji wa majibu ya MCP.
- Chakata kundi la matukio lenye kikomo kwa kutumia taarifa ya maendeleo inayohusu ombi pekee.
- Tumia sera za udhibiti wa mtiririko, kughairi, mpangilio, na kucheza tena.
- Chagua kati ya kishikio cha kazi, usajili, na maendeleo ya ombi, kisha
  rejesha hali baada ya kila hitilafu.
- Buni muunganisho wa Kafka/Pulsar nyuma ya sehemu ya mwisho ya MCP inayoweza kushirikiana.

## Endesha mfano

Anza na `stream_observations` ndani ya
[advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py). Huchakata uchunguzi wa majaribio 1–10
huripoti maendeleo baada ya kila uchunguzi, na kurudisha matokeo ya mwisho
yenye muundo. Thamani za majaribio ni vielelezo vilivyobainishwa wazi, si
mbadala wa uzalishaji endapo broker itashindwa.

Kutoka `05-AdvancedTopics`:

```powershell
python samples\advanced_client.py
python -m pytest tests\test_advanced.py -q
```

Jaribio hufanya miito kupitia SDK rasmi, huthibitisha mpangilio wa uchunguzi na
taarifa tatu za maendeleo, na hukagua `resultType: "complete"`.
Kwenye matokeo ya mteja, tafuta jibu lenye uchunguzi tatu na thamani za
mfuatano `0`, `1`, na `2`. Ikiwa uingizaji wa Python hautafaulu, washa
mazingira kutoka [usanidi wa moduli](../README.md#run-and-validate).
Adapta ya [foleni](../../../../05-AdvancedTopics/samples/queue_transport.py) huonyesha foleni zenye kikomo za
ujumbe mmoja na usafishaji wa uhakika wa usafirishaji.

## Mitiririko mitatu tofauti

| Mtiririko | Madhumuni | Muda wa kuishi |
| --- | --- | --- |
| Mada ya broker | Matukio endelevu na vituo vya ukaguzi | Huru dhidi ya MCP |
| Jibu la zana/maendeleo | Ripoti kazi ya operesheni moja | Ombi hilo |
| `subscriptions/listen` | Arifa za mabadiliko zilizowashwa kwa hiari | Mtiririko mmoja wa POST |

Usitume data za kiholela za telemetry kama arifa za mabadiliko ya rasilimali za MCP, wala usiache
ombi la zana likiwa wazi milele kama usajili wa jumla wa broker. Toa
hoja zenye kikomo, picha za hali, au vishikio vya kishale vilivyotolewa na seva, vinavyofaa kwa
programu. Vishikio lazima viishe muda wake, viweze kubatilishwa, na viidhinishwe kila vinapotumiwa.

MCP haina uanzishaji unaohusu muunganisho mzima wala kipindi cha itifaki. Jibu
la mtiririko lililoharibika hupoteza ombi linaloendelea; Streamable HTTP ya sasa haiwezi
kuendelea tena kupitia vitambulisho vya matukio vya SSE au `Last-Event-ID`. Kishale cha programu kinaweza
kuruhusu kucheza tena kwa makusudi, lakini hiyo si uwezo wa usafirishaji kuendelea tena.

## Uliza tena baadaye, niambie ikibadilika, au niambie maendeleo yake

Mteja anaposhindwa kusubiri jibu tu, anauliza mojawapo ya maswali matatu
. MCP 2026-07-28 hujibu kila moja kwa utaratibu tofauti, na kila
utaratibu hushindwa kwa namna tofauti. Chagua kulingana na swali unalouliza, si kwa neno
"utiririshaji":

| Muundo | Utaratibu wa MCP | Mtiririko unaotumika | Nani anayeanzisha | Kinachotokea hitilafu inapotokea | Hatua inayofuata ya mteja | Zoezi |
| --- | --- | --- | --- | --- | --- | --- |
| **Uliza tena baadaye** | Kiendelezi cha Tasks, `io.modelcontextprotocol/tasks`. Ni kiendelezi cha Beta unachochagua kutumia, si sehemu ya itifaki kuu. Simu hurudisha kishikio cha kazi; kisha unatumia `tasks/get`, `tasks/update`, na `tasks/cancel`. | Hakuna mtiririko unaoachwa wazi. Kila ukaguzi ni ombi fupi lenye jibu lake. | Mteja hutangaza kiendelezi. Seva huamua kwa kila ombi ikiwa itarudisha kishikio. | ya mpigaji mwingine `tasks/get` hupokea `-32602`. A `tasks/cancel` hukubaliwa huku kazi ikiwa bado `working`. | Hifadhi kitambulisho cha kazi kwenye hifadhi endelevu, na ukague kwa `pollIntervalMs` mpaka kazi ifikie hali ya mwisho. | [Zoezi la Tasks](../mcp-tasks/README.md#run-the-lab) |
| **Niambie katalogi ikibadilika** | Kiini `subscriptions/listen`, pamoja na vichujio kama `toolsListChanged` au `resourceSubscriptions`, uthibitisho wa kupokea, na arifa zenye lebo ya kitambulisho cha usajili. | Mtiririko wa jibu wa muda mrefu wa ombi la kusikiliza lenyewe. | Mteja, kwa kutaja aina za arifa anazotaka. | Mtiririko huisha bila `subscriptions/listen` matokeo. Mabadiliko yaliyofanyika wakati haukuwepo hayachezwi tena. | Sikiliza tena kwa kutumia kitambulisho kipya cha ombi, subiri uthibitisho mpya, kisha soma upya unachokitegemea. | [Zoezi la usajili](../../03-GettingStarted/19-subscriptions/README.md#handle-every-way-a-stream-ends) |
| **Niambie maendeleo ya ombi hili** | Kiini `notifications/progress`, kinacholingana na `progressToken` ambacho ombi lilituma katika `_meta`. | Mtiririko wa jibu wa ombi hilo moja. | Mteja, kwa kutuma `progressToken`. Seva huamua kama itatoa taarifa. | Jibu hupotea baada ya maendeleo kufikia 2 kati ya 2. Hakuna kinachoendeleza tena mtiririko au kuwasilisha jibu upya. | Soma tena ili kujua matokeo, au tuma ombi jipya lenye kitambulisho kipya cha ombi. Tuma ufunguo wa operesheni pamoja na uandishi. | [Zoezi la usajili, mtiririko wa simu](../../03-GettingStarted/19-subscriptions/README.md#retry-a-lost-write-without-duplicating-it) |

Unaweza kuzitumia pamoja. Zoezi la usajili huacha mtiririko wa kusikiliza wazi
wakati huo huo linapopiga zana inayoripoti maendeleo, na mteja hutofautisha hizo mbili
kwa kutumia `subscriptionId` na `progressToken`.

### Nasa na kagua rekodi za ufuatiliaji

Kila rekodi ya hitilafu hapa chini imetokana na uendeshaji halisi wa msimbo wa seva wa mazoezi yenyewe,
si mfano ulioandikwa kwa mkono. [capture_traces.py](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/capture_traces.py) huendesha
kila hali katika mchakato tofauti wa Python, hurekodi kila ujumbe, na kuingiza
hitilafu moja. Kutoka `05-AdvancedTopics/mcp-realtimestreaming/traces`, endesha:

```powershell
python -m pip install -r requirements.txt
python -W error capture_traces.py --check
python -W error -m unittest -v test_traces
```

`--check` huendesha tena mazoezi yote mawili na kulinganisha rekodi mpya na
faili za marejeo. Huchapisha `Checked 3 fixtures: a fresh capture of each lab matches.`
Endesha hati bila `--check` ili kuandika upya faili za marejeo baada ya zoezi kubadilika.
[test_traces.py](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) husoma faili za marejeo zilizohifadhiwa pekee, kwa hiyo
haihitaji mtandao. Huhitimisha kwa `Ran 19 tests` na `OK`, na kila jaribio lime
pewa jina kulingana na dai linalokagua, kama vile
`test_relisten_uses_a_new_id_and_gets_a_new_acknowledgement`.

Kila dondoo limefupishwa kuwa mstari mmoja kwa kila ujumbe:

- `->` ni kutoka kwa mteja kwenda kwa seva, `<-` ni kutoka kwa seva kwenda kwa mteja, na `XX` ni ujumbe wa seva
  uliotupwa na relay ya jaribio.
- `#` mistari huonyesha kile ambacho programu ya mteja iliona, au hatua iliyochukuliwa na zoezi.
- Dondoo hazijumuishi `jsonrpc`, ya kila ombi `_meta` (toleo la itifaki,
  taarifa ya mteja, na uwezo), vidokezo vya akiba, TTL, mihuri ya muda ya kazi,
  `isError: false`, maudhui `type`, na `uri` yake pamoja na `mimeType` kwenye
  matokeo ya usomaji wa rasilimali. Pia hazijumuishi ubadilishanaji wa `server/discover` na `tools/list`
  . Zinahifadhi `progressToken` na kitambulisho cha usajili. Faili za marejeo
  zina kila ujumbe, na `test_readme_excerpts_come_from_the_fixtures`
  hukagua kila mstari wa dondoo dhidi yake.

### Rekodi ya hitilafu: uliza tena baadaye

Chanzo: [tasks-ask-again-later.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/tasks-ask-again-later.json),
imenaswa kutoka kwa [zoezi la Python Tasks](../mcp-tasks/solution/python/README.md)
kupitia Streamable HTTP ndani ya kumbukumbu. Kila jozi ya `->` na `<-` ni POST moja na jibu lake la
HTTP. Alice na Bob ni wateja tofauti wenye tokeni zao za bearer,
kwa hiyo kila mmoja huanza na kitambulisho cha ombi 1, na `server/discover`. `<taskId>`
hubadilisha kitambulisho cha kazi cha nasibu; faili ya marejeo haihifadhi kamwe `Authorization`
kichwa.

```text
alice -> {"id":2,"method":"tools/call","params":{"name":"generate_report","arguments":{"topic":"quarterly incidents"}}}
alice <- {"id":2,"result":{"resultType":"task","taskId":"<taskId>","status":"working","statusMessage":"Gathering sources.","pollIntervalMs":250}}
bob   -> {"id":2,"method":"tasks/get","params":{"taskId":"<taskId>"}}
bob   <- {"id":2,"error":{"code":-32602,"message":"Failed to retrieve task: Task not found"}}
bob   #  HTTP 400
alice -> {"id":3,"method":"tasks/cancel","params":{"taskId":"<taskId>"}}
alice <- {"id":3,"result":{"resultType":"complete"}}
alice -> {"id":4,"method":"tasks/get","params":{"taskId":"<taskId>"}}
alice <- {"id":4,"result":{"resultType":"complete","taskId":"<taskId>","status":"working","statusMessage":"Gathering sources.","pollIntervalMs":250}}
lab   #  advance the fake clock 1000 ms: the worker reaches its next step and sees the cancel
alice -> {"id":5,"method":"tasks/get","params":{"taskId":"<taskId>"}}
alice <- {"id":5,"result":{"resultType":"complete","taskId":"<taskId>","status":"cancelled","statusMessage":"Cancelled at the client's request."}}
```

**Inachoonyesha:** kishikio cha kazi si kitambulisho cha kuingia, na uthibitisho wa kupokea kughairi
si mwisho wa kazi. Bob anakataliwa, na kazi ya Alice
hubaki katika hali ya `working` mpaka ukaguzi wa baadaye uonyeshe `cancelled`.

Katika jibu la `tasks/get` , `resultType: "complete"` hufafanua jibu lenyewe,
na `status` hufafanua kazi. Kanuni hizi zinatokana na
[vipimo vya Tasks](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md):

- [Kughairi kazi](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-cancellation):
  "Ikifaulu, seva **LAZIMA** ithibitishe ombi kwa jibu tupu la
  . Hali ya kazi inayoonekana "**INAWEZA** kubaki `working` (au kuwa hali nyingine
  isiyo ya mwisho) baada ya uthibitisho". "Kughairi ni
  **ushirikiano**: . Ombi huonyesha nia, na seva huamua iwapo
  na lini italitekeleza."
- [Mazingatio ya usalama](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#security-considerations):
  "Seva **LAZIMA** zifanye ukaguzi wa uthibitishaji na uidhinishaji kwa kila ombi
  linalohusiana na kazi ili kuhakikisha kwamba mteja ana ruhusa ya kufikia
  kazi."
- [Ukaguzi wa kazi](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-polling):
  "Wateja **WANAPASWA** kuhifadhi vitambulisho vya kazi kwenye hifadhi endelevu ili ukaguzi uweze
  kuendelea baada ya kuharibika au kuwashwa upya."

Kwa "Invalid or nonexistent `taskId`",
[makosa ya itifaki](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#protocol-errors)
ya vipimo yanasema "Seva **LAZIMA** zirudishe kosa hili kwa `tasks/get`", yaani `-32602`.
Vipimo havifafanui kosa kwa kazi ya mpigaji mwingine. Kurudisha kosa hilo hilo
`-32602` ni
[utaratibu unaotumiwa na zoezi](../mcp-tasks/README.md#practice-in-this-lab), ili mpigaji asijue kama kazi ya mtu mwingine ipo. Vipimo pia humruhusu mteja kuacha
kukagua mara tu anapoita
. Ikiwa matokeo ni muhimu kwako, endelea `tasks/cancel`kukagua: kazi bado inaweza kukamilika kama
hali ya mwisho `completed`.

### Rekodi ya hitilafu: niambie katalogi ikibadilika

Chanzo:
[subscriptions-catalog-changes.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/subscriptions-catalog-changes.json),
imenaswa kutoka kwa [zoezi la usajili](../../03-GettingStarted/19-subscriptions/README.md)
kupitia mitiririko ya ndani ya kumbukumbu ya SDK rasmi, inayobeba ujumbe uleule kama
stdio. `A`, `writer`, na `B` ni miunganisho mitatu ya wateja kwenye seva moja na
ubao mmoja. Vitambulisho vya ombi ni vya SDK yenyewe, na hakuna kilichofichwa.

```text
A      -> {"id":"listen-1","method":"subscriptions/listen","params":{"notifications":{"resourceSubscriptions":["board://tasks"]}}}
A      <- {"method":"notifications/subscriptions/acknowledged","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-1"},"notifications":{"resourceSubscriptions":["board://tasks"]}}}
A      -> {"id":1,"method":"resources/read","params":{"uri":"board://tasks"}}
A      <- {"id":1,"result":{"contents":[{"text":"{\"revision\": 0, \"tasks\": []}"}],"resultType":"complete"}}
A      #  server-to-client stream closed before any subscriptions/listen result
A      #  app sees SubscriptionLost: subscription 'listen-1' ended without the server's graceful close; re-listen and refetch
writer -> {"id":1,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Missed during disconnect"}}}
writer <- {"id":1,"result":{"content":[{"text":"Added task 1: Missed during disconnect"}],"resultType":"complete"}}
B      -> {"id":"listen-2","method":"subscriptions/listen","params":{"notifications":{"resourceSubscriptions":["board://tasks"]}}}
B      <- {"method":"notifications/subscriptions/acknowledged","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-2"},"notifications":{"resourceSubscriptions":["board://tasks"]}}}
B      -> {"id":1,"method":"resources/read","params":{"uri":"board://tasks"}}
B      <- {"id":1,"result":{"contents":[{"text":"{\"revision\": 1, \"tasks\": [\"Missed during disconnect\"]}"}],"resultType":"complete"}}
B      -> {"id":2,"method":"tools/call","params":{"name":"drain_subscriptions","arguments":{}}}
B      <- {"id":2,"result":{"content":[{"text":"Asked every open subscription stream to close gracefully"}],"resultType":"complete"}}
B      <- {"id":"listen-2","result":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-2"},"resultType":"complete"}}
B      #  app sees no events before the graceful close
```

**Inachoonyesha:** mtiririko mpya wa kusikiliza hupata kitambulisho kipya na
uthibitisho mpya, lakini si mabadiliko ambayo haukuyaona. Mteja hujua kuhusu mabadiliko hayo
`Missed during disconnect` kwa kusoma ubao tena tu; ubao ulikuwa na
toleo la 0 na sasa una toleo la 1.

Kanuni hizi zinatokana na ukurasa wa
[Usajili](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
:

- [Uthibitisho wa kupokea](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#acknowledgment):
  "Seva **LAZIMA** itumie `notifications/subscriptions/acknowledged` kama
  ujumbe wa kwanza wenye kitambulisho cha usajili katika `_meta` chini ya
  `io.modelcontextprotocol/subscriptionId`".
- [Kufungwa kwa utaratibu](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#graceful-closure):
  usafirishaji unaofungwa bila matokeo ya ukamilishaji "huashiria kukatika kwa muunganisho kusikotarajiwa, ambako mteja
  ANAWEZA **kuchukulia kama kichocheo cha** kuunganisha tena." Kwenye stdio, "mteja
  LAZIMA **atume tena** ili `subscriptions/listen` kuanzisha upya usajili wake — seva haihifadhi hali ya usajili
  muunganisho unapounganishwa tena."
  Hakuna chochote kwenye mtiririko mpya kinachowasilisha tena mabadiliko yaliyokosekana, kwa hiyo kusoma tena baada ya

uthibitisho mpya ndiyo njia ya mteja kupata mabadiliko yaliyotokea. Zoezi hujisajili kupokea
masasisho ya rasilimali moja. Vichujio vya
na `toolsListChanged`, `promptsListChanged`, hutumia mtiririko uleule wa kusikiliza, uthibitisho wa kupokea, na
`resourcesListChanged` urejeshaji, lakini rekodi hii haiyajaribu.
Rekodi ya hitilafu: niambie maendeleo ya ombi hili

### Chanzo:

progress-request-status.json [imenaswa kutoka kwa zana za](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/progress-request-status.json),
na `import_tasks` za zoezi la usajili, kupitia `add_task` mitiririko ileile ya ndani ya kumbukumbu. Muunganisho
tayari una mtiririko wa kusikiliza `C` ulio wazi. Relay hutupa majibu mawili:
`listen-1` matokeo baada ya `import_tasks` arifa zote mbili za maendeleo, na jibu kwa
ombi lenye ufunguo. Muda wa kusubiri wa SDK wa `add_task`sekunde moja
kisha huripoti `-32001`.

```text
C -> {"id":1,"method":"tools/call","params":{"name":"import_tasks","arguments":{"titles":["Plan","Build"]},"_meta":{"progressToken":1}}}
C <- {"method":"notifications/progress","params":{"progressToken":1,"progress":1,"total":2,"message":"Imported Plan"}}
C <- {"method":"notifications/progress","params":{"progressToken":1,"progress":2,"total":2,"message":"Imported Build"}}
C <- {"method":"notifications/resources/updated","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-1"},"uri":"board://tasks"}}
C XX {"id":1,"result":{"content":[{"text":"Imported 2 tasks"}],"resultType":"complete"}}
C #  app sees MCPError -32001: Request 'tools/call' timed out
C -> {"method":"notifications/cancelled","params":{"requestId":1,"reason":"timed out after 1s"}}
C -> {"id":2,"method":"resources/read","params":{"uri":"board://tasks"}}
C <- {"id":2,"result":{"contents":[{"text":"{\"revision\": 2, \"tasks\": [\"Plan\", \"Build\"]}"}],"resultType":"complete"}}
C -> {"id":3,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Ship","operation_key":"op-ship-0001"}}}
C <- {"method":"notifications/resources/updated","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-1"},"uri":"board://tasks"}}
C XX {"id":3,"result":{"content":[{"text":"Added task 3: Ship"}],"resultType":"complete"}}
C #  app sees MCPError -32001: Request 'tools/call' timed out
C -> {"method":"notifications/cancelled","params":{"requestId":3,"reason":"timed out after 1s"}}
C -> {"id":4,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Ship","operation_key":"op-ship-0001"}}}
C <- {"id":4,"result":{"content":[{"text":"Already applied: Added task 3: Ship"}],"resultType":"complete"}}
```

**Inachoonyesha:** maendeleo yalifikia 2 kati ya 2, lakini jibu halikufika, kwa hiyo
maendeleo yaliwaambia wateja kwamba kazi ilikuwa ikiendelea, si jinsi ilivyokamilika. Mteja
hujifunza matokeo ya uingizaji kwa kuyasoma, na kujaribu tena uandishi kama ombi jipya
(ID 4, si 3) lenye ufunguo uleule wa operesheni, ambao seva haitumii
mara mbili.

Kanuni hizi zinatokana na spesifikesheni:

- [Rekodi ya mabadiliko, mabadiliko makubwa ya 4](https://modelcontextprotocol.io/specification/2026-07-28/changelog#major-changes):
  “Arifa zinazohusu ombi mahususi kama vile `notifications/progress` na
  `notifications/message` huendelea kutumwa kwenye mtiririko wa majibu wa
  ombi husika, si kwenye `subscriptions/listen` mtiririko”.
- [Rekodi ya mabadiliko, mabadiliko makubwa ya 9](https://modelcontextprotocol.io/specification/2026-07-28/changelog#major-changes):
  “Mtiririko wa majibu uliovunjika hupoteza ombi lililo katika utekelezaji; wateja **LAZIMA**
  waliwasilishe tena kama ombi jipya lenye kitambulisho kipya cha ombi”.
- [Maendeleo](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/progress#implementation-notes):
  “Arifa za maendeleo **LAZIMA** zikome baada ya kukamilika”.
- [Kughairi](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/cancellation#transport-specific-cancellation):
  kwenye stdio, “Mteja **LAZIMA** atume `notifications/cancelled`
  Kwenye Streamable HTTP, “Kufunga mtiririko wa majibu wa
  SSE ndicho kiashiria cha kughairi”.

Katika mitiririko hii ya ndani ya kumbukumbu, kama ilivyo kwa stdio, sasisho la usikilizaji na arifa za maendeleo
hutumia chaneli moja; `subscriptionId` na `progressToken` huziweka tofauti. Kwenye
Streamable HTTP, arifa za maendeleo zingetumwa kwenye mtiririko wa SSE wa `tools/call` POST wenyewe.
Mtiririko wa majibu `-32001` ni msimbo wa muda kuisha wa Python SDK, si hitilafu ya spesifikesheni:
rekodi ya mabadiliko inaacha `-32000` kuwa `-32019` jambo linaloamuliwa na utekelezaji. Hoja ya
`operation_key` ni mbinu ya uhandisi ya maabara, si kipengele cha itifaki;
tazama [vipengele saidizi vya kutegemewa](../../08-BestPractices/reliability-sidecars/README.md).

## Unganisha Kafka au Pulsar nyuma ya zana

Weka seva ya kawaida ya MCP kama kiolesura cha umma na utumie mtumiaji wa ujumbe wa broker ndani. Kwa Kafka, fafanua mada
na/idhini ya partition,
umiliki wa kikundi cha watumiaji, uwasilishaji wa offset, na ushughulikiaji wa nakala rudufu. Kwa Pulsar,
fafanua aina ya usajili, uthibitishaji wa kupokea, uthibitishaji hasi wa kupokea, na
sera ya kutuma tena. Usitumie mada au usajili uliotolewa na modeli ili kukwepa
orodha ya ruhusa.

Weka vikomo kwa foleni za ndani na utumie udhibiti wa mtiririko badala ya kumbukumbu isiyo na kikomo.
Sambaza makataa na kughairi, na ufunge watumiaji wakati wa usafishaji wa mzunguko wa maisha.
Tenganisha uthibitisho wa kupokea ujumbe na uchakataji uliofanikiwa.
Rekodi kituo-salama tu baada ya sharti la msingi la programu yako kutimizwa.
MCP wala broker hazihakikishi zenyewe kwamba athari za upande zitatokea mara moja tu.

Kwa IoT, tumia muda wa tukio na vumilia usomaji unaochelewa. Kwa maamuzi ya kifedha au kiutendaji,
usichukulie ucheleweshaji mdogo kuwa usahihi; fafanua sera za data iliyopitwa na wakati na
matukio yasiyofuatana kwa mpangilio. Kwa uchanganuzi, tenga kazi za kucheza tena/na kujaza data ya awali
kutoka kwa maombi shirikishi na linda viwango vya matumizi vinavyoshirikiwa.

## Pima na thibitisha mipaka

Badilisha kijenzi cha majaribio kinachozalisha uchunguzi kwa broker unayodhibiti, huku ukiweka
kiolesura cha zana chenye vikomo. Jaribu matukio yaliyorudiwa na yasiyofuatana kwa mpangilio, hitilafu ya mtumiaji,
kishale kilichoisha muda wake, kughairi, na foleni ya ndani iliyojaa. Pima
umri wa tukio kutoka mwanzo hadi mwisho pamoja na muda wa ombi.

Mfano wa ndani hujaribu mpaka wa MCP; hauonyeshi muunganisho hai wa
Kafka/au Pulsar, kucheza tena kwa kudumu, uwekaji kwenye wingu, upitishaji wa data, au
jukwaa kamili la uchakataji wa matukio. Jaribu hayo kwa kutumia brokers zilizotayarishwa.

Mifuatano ya hitilafu hutumia usafirishaji wa ndani ya kumbukumbu na saa bandia. Haionyeshi
kukatika halisi kwa mtandao, kuvunjika kwa mtiririko wa majibu wa Streamable HTTP katikati ya
maendeleo, au maabara ya C# Maabara ya Tasks.

## Kagua na ufanye muhtasari

Je, mtiririko wa maendeleo wa mwito mmoja wa zana ni usajili endelevu wa broker?
Hapana. Ni wa ombi hilo; kucheza tena kwa kudumu na vituo-salama ni masuala tofauti ya
programu na broker. Mfano wa ndani huchakata kundi la majaribio lenye kikomo,
si matukio ya moja kwa moja.

Seva imethibitisha kupokea `tasks/cancel`. Je, kazi imesimama? Si
lazima. Kughairi kunategemea ushirikiano, kwa hiyo endelea kuuliza hali ikiwa matokeo
ni muhimu. Na mtiririko wako wa usikilizaji ukikatika, sikiliza tena na usome upya: mtiririko mpya
hautacheza tena ulichokosa.

## Kinachofuata

**Iliyotangulia:** [utafutaji wa wavuti](../web-search-mcp/README.md) ·
**Inayofuata:** [utafutaji wa wavuti wa wakati halisi](../mcp-realtimesearch/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->