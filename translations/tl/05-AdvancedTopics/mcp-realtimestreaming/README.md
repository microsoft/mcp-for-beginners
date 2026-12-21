# Magproseso ng real-time na data sa pamamagitan ng MCP

> Tinutukoy ng araling ito ang [espesipikasyon ng MCP na 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Gumagamit ng Python ang mga halimbawang maaaring patakbuhin **3.13.17** at `mcp` **2.3.0** mula sa
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Yugto 5 · Advanced · Tinatayang 60–120 minuto**, hindi kasama ang pagse-set up, pag-download,
at paglalaan ng mga cloud resource. Kumpletuhin ang [Module 09](../../09-CaseStudy/README.md)
at ihanda ang [lokal na kapaligiran sa pagsubok](../README.md#run-and-validate).
Ang broker ay isang serbisyong tumatanggap at namamahagi ng mga event sa pagitan ng mga application.
Tinutukoy ng subscription sa Pulsar kung paano nagbabahagi at kumikilala ng mga mensahe ang mga consumer.
Ang mga event na ipinapadala ng server (SSE) ay paraan upang magpadala ang server ng mga event sa pamamagitan ng HTTP.

## Mga layunin sa pagkatuto

- Ihiwalay ang streaming ng data ng broker sa streaming ng tugon ng MCP.
- Magproseso ng limitadong batch ng mga event na may progress na nakatali sa kahilingan.
- Ilapat ang mga patakaran sa backpressure, pagkansela, pagkakasunod-sunod, at replay.
- Pumili sa pagitan ng task handle, subscription, at progress ng kahilingan, at
  makabawi mula sa pagkabigo ng bawat isa.
- Magdisenyo ng integrasyon ng Kafka/Pulsar sa likod ng interoperable na endpoint ng MCP.

## Patakbuhin ang halimbawa

Magsimula sa `stream_observations` sa
[advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py). Pinoproseso nito ang 1–10
synthetic na obserbasyon, nag-uulat ng progress pagkatapos ng bawat isa, at nagbabalik ng panghuling
nakaayos na resulta. Mga tahasang fixture ang mga synthetic na value, hindi
fallback para sa produksyon kapag pumalya ang broker.

Mula sa `05-AdvancedTopics`:

```powershell
python samples\advanced_client.py
python -m pytest tests\test_advanced.py -q
```

Tumatawag ang pagsubok sa pamamagitan ng opisyal na SDK, bineberipika ang pagkakasunod-sunod ng mga obserbasyon at ang
tatlong update ng progress, at sinusuri ang panghuling `resultType: "complete"`.
Sa output ng client, hanapin ang resultang may tatlong obserbasyon na may mga
halaga ng sequence `0`, `1`, at `2`. Kung pumalya ang pag-import ng Python, i-activate ang
kapaligiran mula sa [pagse-set up ng module](../README.md#run-and-validate).
Ipinakikita ng [adapter ng pila](../../../../05-AdvancedTopics/samples/queue_transport.py) ang mga limitadong
pila na may tig-isang mensahe at deterministikong paglilinis ng transport.

## Tatlong magkaibang stream

| Stream | Layunin | Tagal ng buhay |
| --- | --- | --- |
| Paksa ng broker | Mga persistent na event at checkpoint | Walang kaugnayan sa MCP |
| Tugon ng tool/progress | Iulat ang gawaing para sa isang operasyon | Ang kahilingang iyon |
| `subscriptions/listen` | Mga notification ng pagbabago na pinili ng kliyente | Isang POST stream |

Huwag magpadala ng arbitraryong telemetry bilang mga notification ng pagbabago sa resource ng MCP o panatilihing
bukas magpakailanman ang kahilingan sa tool bilang pangkalahatang subscription sa broker. Maglantad ng mga limitadong
query, snapshot, o cursor handle na ginawa ng server at angkop sa
application. Dapat mag-expire ang mga handle, maaari itong bawiin, at dapat pahintulutan ang bawat paggamit.

Walang initialization na saklaw ang buong koneksyon o protocol session ang MCP. Kapag nasira ang
stream ng tugon, mawawala ang kasalukuyang kahilingan; hindi ito ipinagpapatuloy ng kasalukuyang Streamable HTTP sa pamamagitan ng mga SSE event ID o
. `Last-Event-ID`Maaaring
suportahan ng cursor ng application ang sinadyang replay, ngunit hindi ito pagpapatuloy ng transport.

## Magtanong muli mamaya, ipaalam sa akin kapag nagbago ito, o sabihin kung kumusta na ito

Kapag hindi basta makapaghintay ng tugon ang kliyente, nagtatanong ito ng isa sa tatlong
bagay. Sinasagot ng MCP 2026-07-28 ang bawat isa gamit ang magkakaibang mekanismo, at magkakaiba rin ang
paraan ng pagkabigo ng mga ito. Pumili batay sa tanong na itinatanong mo, hindi batay sa salitang
“streaming”:

| Pattern | Mekanismo ng MCP | Stream na ginagamit | Sino ang nagsisimula nito | Ano ang nangyayari kapag pumalya | Ano ang susunod na ginagawa ng kliyente | Lab |
| --- | --- | --- | --- | --- | --- | --- |
| **Magtanong muli mamaya** | Ang extension na Tasks, `io.modelcontextprotocol/tasks`. Isa itong Beta extension na kailangan mong piliing gamitin, hindi bahagi ng pangunahing protocol. Nagbabalik ng task handle ang isang tawag; pagkatapos, ginagamit mo ang `tasks/get`, `tasks/update`, at `tasks/cancel`. | Walang pinananatiling bukas. Maiikling kahilingan ang bawat poll, na may sarili nitong tugon. | Idinedeklara ng kliyente ang extension. Nagpapasya ang server, para sa bawat kahilingan, kung magbabalik ito ng handle. | Ang `tasks/get` ng ibang tumatawag ay nakakakuha ng `-32602`. Kinikilala ang isang `tasks/cancel` habang tumatakbo pa ang task `working`. | Itago ang task ID sa persistent na imbakan, at mag-poll sa `pollIntervalMs` hanggang umabot sa panghuling status ang task. | [Lab para sa Tasks](../mcp-tasks/README.md#run-the-lab) |
| **Ipaalam sa akin kapag nagbago ang katalogo** | Pangunahing protocol `subscriptions/listen`, na may mga filter gaya ng `toolsListChanged` o `resourceSubscriptions`, isang pagkilala, at mga notification na nilagyan ng subscription ID. | Ang pangmatagalang stream ng tugon ng mismong kahilingan para makinig. | Ang kliyente, sa pagtukoy sa mga uri ng notification na gusto nito. | Nagtatapos ang stream nang walang `subscriptions/listen` resulta. Hindi mare-replay ang pagbabagong naganap habang nakababa ito. | Makinig muli gamit ang bagong request ID, hintayin ang bagong pagkilala, at pagkatapos ay basahin muli ang kailangan mo. | [Lab para sa Subscriptions](../../03-GettingStarted/19-subscriptions/README.md#handle-every-way-a-stream-ends) |
| **Sabihin kung kumusta na ang kahilingang ito** | Pangunahing protocol `notifications/progress`, na itinutugma sa `progressToken` na ipinadala ng kahilingan sa `_meta`. | Ang stream ng tugon ng iisang kahilingang iyon. | Ang kliyente, sa pagpapadala ng `progressToken`. Nagpapasya ang server kung mag-uulat ito. | Nawala ang tugon matapos umabot ang progress sa 2 sa 2. Walang nagpapatuloy sa stream o muling naghahatid ng tugon. | Basahin muli upang malaman ang kinalabasan, o magpadala ng bagong kahilingan na may bagong request ID. Magpadala ng operation key kapag nagsusulat. | [Lab para sa Subscriptions, stream ng tawag](../../03-GettingStarted/19-subscriptions/README.md#retry-a-lost-write-without-duplicating-it) |

Maaari mong gamitin ang mga ito nang magkasama. Pinananatiling bukas ng lab para sa subscriptions ang isang stream ng pakikinig
habang tumatawag ito ng tool na nag-uulat ng progress, at pinag-iiba ng kliyente ang dalawa
sa pamamagitan ng `subscriptionId` at `progressToken`.

### Kunin at suriin ang mga trace

Nagmula sa aktuwal na pagpapatakbo ng sarili mismong server code ng mga lab ang bawat trace ng pagkabigo sa ibaba,
hindi ito halimbawang isinulat lang. [capture_traces.py](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/capture_traces.py) pinapatakbo ang
bawat sitwasyon sa magkakahiwalay na proseso ng Python, itinatala ang bawat mensahe, at nag-iinikta
ng isang pagkabigo. Mula sa `05-AdvancedTopics/mcp-realtimestreaming/traces`, patakbuhin:

```powershell
python -m pip install -r requirements.txt
python -W error capture_traces.py --check
python -W error -m unittest -v test_traces
```

`--check` muling pinapatakbo ang dalawang lab at inihahambing ang bagong kuha sa naka-save na
mga fixture. Nagpi-print ito ng `Checked 3 fixtures: a fresh capture of each lab matches.`
Patakbuhin ang script nang walang `--check` upang muling isulat ang mga fixture pagkatapos magbago ang isang lab.
[test_traces.py](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) nagbabasa lamang ng mga naka-save na fixture, kaya
hindi nito kailangan ng network. Nagtatapos ito sa `Ran 19 tests` at `OK`, at pinangalanan ang bawat pagsubok
ayon sa pahayag na sinusuri nito, gaya ng
`test_relisten_uses_a_new_id_and_gets_a_new_acknowledgement`.

Pinaikli ang bawat sipi upang maging isang linya bawat mensahe:

- `->` ang client-to-server, `<-` ang server-to-client, at `XX` ang server
  na mensaheng ibinagsak ng test relay.
- `#` Ipinakikita ng mga linya ang nakita ng app ng kliyente, o hakbang na isinagawa ng lab.
- Hindi isinama sa mga sipi ang `jsonrpc`, ang protocol version na para sa bawat kahilingan, `_meta` (impormasyon ng kliyente, at mga capability
  ng kliyente), mga pahiwatig ng cache, TTL, timestamp ng task,
  `isError: false`, nilalaman `type`, at `uri` ng isang resource `mimeType` sa
  mga resulta ng pagbasa. Hindi rin isinama ang mga palitan ng `server/discover` at `tools/list`
  . Nananatili rito ang `progressToken` at ang subscription ID. Taglay ng mga fixture
  ang bawat mensahe, at `test_readme_excerpts_come_from_the_fixtures`
  sinusuri ang bawat linya ng sipi laban sa mga ito.

### Trace ng pagkabigo: magtanong muli mamaya

Pinagmulan: [tasks-ask-again-later.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/tasks-ask-again-later.json),
kinuha mula sa [Python Tasks lab](../mcp-tasks/solution/python/README.md)
sa pamamagitan ng Streamable HTTP na nasa memorya. Ang bawat `->` at `<-` pares ay isang POST at ang
tugon nitong HTTP. Magkahiwalay na kliyente sina Alice at Bob, na may sarili nilang bearer
token, kaya nagsisimula ang bawat isa sa request ID 1, at `server/discover`. `<taskId>`
pinapalitan nito ang random na task ID; hindi itinatala ng fixture ang `Authorization`
header.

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

**Ang ipinakikita nito:** hindi kredensyal ang task handle, at hindi nangangahulugang tapos na ang gawain ang pagkilala sa pagkansela. Tinanggihan si Bob, at nanatiling
ang task ni Alice
hanggang sa ipinakita ng susunod na poll ang `working` status `cancelled`.

Sa isang tugon na `tasks/get` , `resultType: "complete"` ang naglalarawan sa mismong tugon,
at `status` ang naglalarawan sa task. Nagmumula ang mga tuntuning ito sa
[espesipikasyon ng Tasks](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md):

- [Pagkansela ng task](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-cancellation):
  “Kapag matagumpay, **DAPAT** kilalanin ng server ang kahilingan sa pamamagitan ng walang-lamang
  resulta.” Ang naoobserbahang status ng task "**AY MAAARING** manatiling `working` (o maging ibang
  status na hindi pangwakas) pagkatapos ng pagkilala.” “Kooperatibo ang pagkansela
  **”**: Ipinahihiwatig ng kahilingan ang layunin, at nagpapasya ang server kung
  kailan ito tutuparin at kung tutuparin nga ito.”
- [Mga pagsasaalang-alang sa seguridad](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#security-considerations):
  “ **DAPAT** magsagawa ang mga server ng pagpapatotoo at pagsusuri ng pahintulot sa bawat
  kahilingang may kaugnayan sa task upang matiyak na may pahintulot ang kliyente na i-access ang isang
  task.”
- [Pag-poll sa task](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-polling):
  “ **DAPAT** magpatuloy ang mga kliyente sa pag-iimbak ng mga task ID sa persistent na imbakan upang makapagpatuloy ang pag-poll
  pagkatapos ng pag-crash o pag-restart.”

Para sa “Hindi wasto o wala ang `taskId`”, sinasabi ng
[mga error sa protocol](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#protocol-errors)
ng espesipikasyon na “ **DAPAT** ibalik ng mga server ang error na ito para sa `tasks/get`”, ibig sabihin ay `-32602`. Hindi tumutukoy ang
espesipikasyon ng error para sa task ng ibang tumatawag. Ang pagbabalik ng gayon ding
`-32602` ay kasanayan ng
[lab](../mcp-tasks/README.md#practice-in-this-lab), kaya hindi
malalaman ng tumatawag kung umiiral ang task ng iba. Pinahihintulutan din ng espesipikasyon ang kliyente na huminto sa
pag-poll kapag tinawag na nito ang `tasks/cancel`. Kung mahalaga sa iyo ang kinalabasan, ipagpatuloy ang
pag-poll: maaari pa ring matapos ang gawain bilang `completed`.

### Trace ng pagkabigo: ipaalam sa akin kapag nagbago ang katalogo

Pinagmulan:
[subscriptions-catalog-changes.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/subscriptions-catalog-changes.json),
kinuha mula sa [lab para sa subscriptions](../../03-GettingStarted/19-subscriptions/README.md)
sa pamamagitan ng mga stream na nasa memorya ng opisyal na SDK, na nagdadala ng kaparehong mga mensahe gaya ng
stdio. `A`, `writer`, at `B` ay tatlong koneksyon ng kliyente sa iisang server at
iisang board. Mga sariling request ID ng SDK ang mga ito, at walang itinago.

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

**Ang ipinakikita nito:** nakakakuha ng bagong ID at bagong pagkilala ang bagong listen stream, pero hindi nito nakukuha ang pagbabagong hindi nito nasaksihan. Natututuhan lamang ng kliyente ang tungkol sa
sa pamamagitan ng muling pagbasa sa board, na nagbago mula
`Missed during disconnect` rebisyon 0 tungo sa rebisyon 1.
Ang mga tuntuning ito ay nasa pahina ng

Subscriptions
[:](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
Pagkilala

- [“](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#acknowledgment):
  DAPAT **magpadala ang server ng** bilang `notifications/subscriptions/acknowledged` unang mensaheng may subscription ID sa
  sa ilalim ng `_meta` Maayos na pagsasara
  `io.modelcontextprotocol/subscriptionId`".
- [Ang transport na nagsasara nang walang resultang nagsasaad ng pagkumpleto ay “nangangahulugan ng](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#graceful-closure):
  di-inaasahang pagkakadiskonekta, na MAAARING
  ituring ng kliyente **bilang hudyat upang** muling kumonekta.” Sa stdio, “
  DAPAT **ipadala muli ng kliyente ang** upang `subscriptions/listen` muling maitatag ang mga subscription nito — walang pinananatiling estado ng subscription ang server
  sa pagitan ng mga muling pagkonekta.”
  Walang muling naghahatid ng napalampas na pagbabago sa bagong stream, kaya nakakahabol ang kliyente sa pamamagitan ng muling pagbasa pagkatapos ng bagong

pagkilala. Nagsu-subscribe ang lab sa mga update ng isang resource. Ang
at
mga filter ay gumagamit ng kaparehong listen stream, pagkilala, at `toolsListChanged`, `promptsListChanged`pagbawi, ngunit hindi sinusubok ng trace na ito ang mga iyon.
`resourcesListChanged` Trace ng pagkabigo: sabihin kung kumusta na ang kahilingang ito
Pinagmulan:

### progress-request-status.json

kinuha mula sa [lab para sa subscriptions](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/progress-request-status.json),
at sa mga tool nito sa pamamagitan ng `import_tasks` parehong mga stream na nasa memorya. May `add_task` na koneksyon
nang bukas na ang listen stream `C` . Ibinagsak ng relay ang dalawang tugon: ang
`listen-1` resulta pagkatapos ng `import_tasks` dalawang notification ng progress, at ang tugon sa isang may-key na
. Ang `add_task`na isang segundong timeout ng SDK ay nag-ulat ng
Ang ipinakikita nito `-32001`.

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

**umabot sa 2 sa 2 ang progress, ngunit hindi dumating ang tugon, kaya:** hindi dumating ang tugon
ipinaalam sa kliyente ng pag-usad na may ginagawa, hindi kung paano ito natapos. Natututuhan ng kliyente ang
kinalabasan ng pag-import sa pamamagitan ng pagbabasa, at inuulit ang pagsulat bilang bagong kahilingan
(ID 4, hindi 3) gamit ang parehong operation key, na hindi muling inilalapat ng server
nang dalawang beses.

Nagmula ang mga tuntuning ito sa espesipikasyon:

- [Changelog, malaking pagbabago 4](https://modelcontextprotocol.io/specification/2026-07-28/changelog#major-changes):
  "Ang mga notification na saklaw ng kahilingan, gaya ng `notifications/progress` at
  `notifications/message` ay patuloy na ipinapadala sa response stream ng
  kahilingang kinabibilangan ng mga ito, hindi sa `subscriptions/listen` stream".
- [Changelog, malaking pagbabago 9](https://modelcontextprotocol.io/specification/2026-07-28/changelog#major-changes):
  "Kapag naputol ang response stream, nawawala ang kasalukuyang kahilingan; dapat itong **DAPAT**
  ipadala muli ng mga kliyente bilang bagong kahilingan na may bagong request ID".
- [Pag-usad](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/progress#implementation-notes):
  "Dapat **DAPAT** huminto ang mga notification ng pag-usad pagkatapos makumpleto".
- [Pagkansela](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/cancellation#transport-specific-cancellation):
  sa stdio, "Dapat **DAPAT** magpadala ang kliyente ng `notifications/cancelled`
  notification na tumutukoy sa request ID." Sa Streamable HTTP, "Ang pagsasara sa
  SSE response stream ang hudyat ng pagkansela."

Sa mga stream na nasa memorya, gaya rin sa stdio, iisang channel ang ginagamit ng update sa pakikinig at ng mga notification ng pag-usad;
magkabahagi ang mga ito ng iisang channel; `subscriptionId` at `progressToken` panatilihing magkahiwalay ang mga ito. Sa
Streamable HTTP, dadaan ang pag-usad sa `tools/call` sariling SSE stream ng POST
response stream. `-32001` ang timeout code ng Python SDK, hindi error sa espesipikasyon:
hindi tinutukoy ng changelog ang `-32000` sa `-32019` nakadepende sa implementasyon. Ang
`operation_key` argumento ay kasanayan sa inhinyeriya ng lab, hindi tampok ng protocol
; tingnan ang [mga reliability sidecar](../../08-BestPractices/reliability-sidecars/README.md).

## Ikonekta ang Kafka o Pulsar sa likod ng isang tool

Panatilihin ang karaniwang MCP server bilang pampublikong interface at gumamit ng broker
consumer sa loob. Para sa Kafka, tukuyin ang pahintulot sa paksa/at partition,
pagmamay-ari ng consumer group, pag-commit ng offset, at pangangasiwa sa mga duplicate. Para sa Pulsar,
tukuyin ang uri ng subscription, mga pagkilala, mga negatibong pagkilala, at
patakaran sa muling paghahatid. Huwag gumamit ng paksang o subscription na ibinigay ng modelo upang makaiwas
sa allowlist.

Lagyan ng hangganan ang mga panloob na queue at gumamit ng backpressure sa halip na walang-hanggang memorya.
Ipasa ang mga deadline at pagkansela, at isara ang mga consumer sa paglilinis
ng lifecycle. Ihiwalay ang pagkilala sa pagtanggap sa matagumpay na pagproseso.
Magtala lamang ng ligtas na checkpoint kapag natugunan na ang invariant ng iyong application.
Hindi awtomatikong ginagarantiyahan ng MCP o ng broker ang eksaktong-isang-beses na epekto.

Para sa IoT, gamitin ang oras ng kaganapan at tanggapin ang mga nahuling pagbasa. Para sa mga pasyang pinansyal o pang-operasyon,
huwag ipagpalagay na katumbas ng kawastuhan ang mababang latency; magtakda ng mga patakaran para sa lumang datos at
hindi pagkakasunod-sunod. Para sa analytics, ihiwalay ang replay/at mga workload ng backfill
mula sa mga interactive na kahilingan, at protektahan ang mga pinagsasaluhang quota.

## Pagsubok at mga limitasyon ng ebidensya

Palitan ng broker na kontrolado mo ang sintetikong producer ng obserbasyon, habang pinananatili
ang interface ng tool na may hangganan. Subukan ang mga duplicate at hindi magkakasunod na kaganapan, pagkabigo ng consumer,
nag-expire na cursor, pagkansela, at punong panloob na queue. Sukatin
ang edad ng kaganapan mula dulo hanggang dulo pati na rin ang latency ng kahilingan.

Sinusubukan ng lokal na halimbawa ang hangganan ng MCP; hindi nito pinatutunayan ang aktuwal na
Kafka/o konektibidad sa Pulsar, matibay na replay, deployment sa cloud, throughput, o isang
kumpletong platform sa pagproseso ng kaganapan. Subukan ang mga iyon gamit ang mga broker na naihanda.

Gumagamit ang mga bakas ng pagkabigo ng mga transportasyong nasa memorya at pekeng orasan. Hindi ipinapakita ng mga ito ang
aktuwal na pagkawala ng network, pagkaputol sa kalagitnaan ng progress ng isang Streamable HTTP response stream,
o ang C# Tasks lab.

## Suriin at balikan

Matibay bang broker subscription ang progress stream mula sa isang tawag sa tool?
Hindi. Nakalaan ito sa kahilingang iyon; ang matibay na replay at mga checkpoint ay magkahiwalay na
usapin ng application at broker. Pinoproseso ng lokal na halimbawa ang isang may hangganang
sintetikong batch, hindi mga live na kaganapan.

Kinilala ng server ang pagtanggap sa iyong `tasks/cancel`. Huminto na ba ang gawain? Hindi
naman. Kooperatibo ang pagkansela, kaya patuloy na mag-poll kung mahalaga ang kinalabasan. At kung maputol ang iyong listen stream, makinig muli at basahin muli: hindi ibabalik ng bagong
stream ang mga hindi mo nakuha.
stream ang mga hindi mo nakuha.

## Ano ang susunod

**Nakaraan:** [paghahanap sa web](../web-search-mcp/README.md) ·
**Susunod:** [paghahanap sa web nang real time](../mcp-realtimesearch/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->