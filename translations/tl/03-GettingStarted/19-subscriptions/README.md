# Mga subscription at event ng pagbabago

Nakatuon ang araling ito sa [espesipikasyon ng MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Matutong makatanggap ng abiso tungkol sa mga pagbabago sa halip na paulit-ulit na mag-poll. Nagbubukas ang isang client ng
`subscriptions/listen` stream, nagsasaad kung aling mga pagbabago ang mahalaga rito, at muling kinukuha ang
data kapag nag-ulat lang ng pagbabago ang server. Matututuhan mo rin kung ano ang gagawin kapag natapos ang
stream, dahil hindi na muling ipinapadala ang mga event na hindi mo natanggap.

Isipin ang subscription bilang abiso ng paghahatid. Hindi mo palaging tinitingnan
ang pintuan. Hinihintay mo ang mensahe, saka mo kukunin ang parsela. Kung nakapatay ang
telepono mo, isang beses mong titingnan ang pintuan pagkabukas nito.

## Mga layunin sa pagkatuto

- Magbukas ng `subscriptions/listen` stream na may filter ng notification.
- Suriin ang kinilalang filter at ang subscription ID.
- Kunin muli ang isang resource kapag may dumating na `ResourceUpdated` event, at unawain kung bakit
  inaalis muna ng SDK ang naka-cache na kopya.
- Kilalanin ang maayos na pagsasara at ang naputol na stream.
- Makinig muli at kunin ulit ang data pagkatapos ng anumang pagtatapos ng stream.
- Ihiwalay ang listen stream sa hiwalay na tawag na nag-uulat ng progreso,
  gamit ang naitalang wire trace.
- Ulitin ang write na nawalan ng tugon nang hindi ito inilalapat nang dalawang beses, gamit ang
  operation key sa antas ng application.

## Mga kinakailangan

Kumpletuhin ang [aralin tungkol sa client](../02-client/README.md) at
[mga stateless na request](../17-stateless-core/README.md). Ipinapaliwanag ng
[lab tungkol sa caching](../../04-PracticalImplementation/caching/README.md) ang
`ttlMs` at `cache_mode`, na ginagamit sa araling ito.

| Wika | Runtime | Naka-pin na SDK | Mga tagubilin |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Solusyon sa Python](solution/python/README.md) |

Hindi kailangan ng mga cloud resource o kredensyal ng modelo. stdio
transport lamang ang ginagamit ng lab. Hindi ipinatutupad dito ang mga bersyon ng TypeScript at C; ang# kawalan ng mga ito ay hindi patunay na may limitasyon ang SDK.
kawalan ng mga ito ay hindi patunay na may limitasyon ang SDK.

## Paano gumagana ang subscription

```mermaid
sequenceDiagram
    participant C as Client
    participant S as Server
    C->>S: subscriptions/listen (id: listen-1, resourceSubscriptions: [board://tasks])
    S-->>C: notifications/subscriptions/acknowledged (subscriptionId: listen-1)
    C->>S: tools/call add_task
    S-->>C: notifications/resources/updated (subscriptionId: listen-1)
    S-->>C: tools/call result
    C->>S: resources/read board://tasks
    S-->>C: fresh board
    Note over S: Server shuts down or drains
    S-->>C: subscriptions/listen result (resultType: complete)
```

Pinipili ng client ang mga event na gusto nito gamit ang mga field na ito ng filter. Opsyonal ang lahat; kapag hindi isinama ang isa, hindi mo matatanggap ang event na iyon.
Opsyonal ang lahat; kapag hindi isinama ang isa, hindi mo matatanggap ang event na iyon.

| Field ng filter | Event na natatanggap ng client |
| --- | --- |
| `toolsListChanged` | `notifications/tools/list_changed` |
| `promptsListChanged` | `notifications/prompts/list_changed` |
| `resourcesListChanged` | `notifications/resources/list_changed` |
| `resourceSubscriptions` | `notifications/resources/updated` para sa mga nakalistang URI |

Itinatakda ng [espesipikasyon ng subscriptions](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
ang mga tuntuning ito:

- Hindi dapat **dapat** magpadala ang server ng uri ng notification na hindi hiniling ng client.
- Dapat **dapat** ipadala muna ng server ang `notifications/subscriptions/acknowledged` subscription ID.
  Ito ang bahaging subset ng filter na sinang-ayunan ng server na sundin. Dapat itong **dapat**
  ihambing ng client sa hiniling nito.
- Taglay ng bawat mensahe sa stream ang
  `io.modelcontextprotocol/subscriptionId` sa `_meta`. Ang value nito ay ang
  JSON-RPC ID ng `subscriptions/listen` request. Sa stdio, dapat itong
  **dapat** gamitin ng mga client upang itugma ang mga notification sa subscription ng mga ito.
- Maaaring **maaari** magkaroon ang isang client ng ilang subscription nang sabay-sabay.
- Dapat **dapat** sumagot ang server na kusang nagtatapos ng subscription sa orihinal na
  `subscriptions/listen` request gamit ang isang `complete` result. Maayos itong
  pagsasara.
- Pagkatapos muling kumonekta sa stdio, dapat **dapat** magpadala muli ang client ng
  `subscriptions/listen` request. Walang pinananatiling estado ng subscription ang server.

## Patakbuhin ang lab

Sundin ang [README ng solusyon sa Python](solution/python/README.md). Sinisimulan ng client
ang server bilang subprocess, pagkatapos ay:

1. Basahin ang walang-lamang board.
2. Makinig sa mga update sa `board://tasks`.
3. Magdagdag ng task, hintayin ang event, at basahin muli ang board.
4. Tumawag sa `import_tasks` gamit ang callback ng progreso habang nananatiling
   bukas ang listen stream. Dumarating ang progreso kasama ng tawag; isang event ng pagbabago naman ang dumarating sa
   listen stream.
5. Tumawag sa `drain_subscriptions`, na dahilan upang maayos na isara ng server ang bawat
   bukas na stream, gaya ng maaaring mangyari habang nagde-deploy.
6. Magdagdag ng isa pang task habang walang nakikinig.
7. Makinig muli, saka basahin ang board nang dalawang beses: minsan mula sa cache at minsan
   gamit ang `cache_mode="refresh"`.

Inaasahang output, pinaikli ang whitespace. Ang `revision` ng board ay ang bilang ng mga task nito
:

```json
{
  "initial_board": {"revision": 0, "tasks": []},
  "first_listen": {
    "subscription_id": "listen-1",
    "honored": {"resourceSubscriptions": ["board://tasks"]}
  },
  "event": {"type": "ResourceUpdated", "uri": "board://tasks"},
  "board_after_event": {"revision": 1, "tasks": ["Draft the lesson"]},
  "import_progress": [[1.0, 2.0], [2.0, 2.0]],
  "import_event": {"type": "ResourceUpdated", "uri": "board://tasks"},
  "board_after_import": 3,
  "events_after_close": [],
  "first_stream_end": "graceful",
  "second_listen": {"subscription_id": "listen-2"},
  "cached_board_revision": 3,
  "refetched_board": {
    "revision": 4,
    "tasks": ["Draft the lesson", "Edit", "Publish", "Review the lesson"]
  }
}
```

| Output | Ipinapakita nito |
| --- | --- |
| `honored` | Sinang-ayunan ng server ang buong filter. Ihambing ito sa kahilingan mo. |
| `board_after_event` | Ang `ttlMs` ng board ay 60 segundo, pero sariwang data ang ibinalik ng read. Inalis ng SDK ang naka-cache na board bago nito ibinigay sa iyo ang event. |
| `import_progress` | `[done, total]` mga pares mula sa `notifications/progress`. Para ang mga ito sa `import_tasks` tawag, hindi sa subscription. |
| `import_event` | Naglabas ang batch ng isang event ng pagbabago sa listen stream. |
| `first_stream_end` | Natapos ang loop nang walang error, kaya sinadya ng server na isara ang stream. |
| `cached_board_revision` | Idinagdag ang ikaapat na task habang walang nakikinig. Walang dumating na event, kaya revision 3 pa rin ang nasa cache. |
| `refetched_board` | Kapag kinuha muli ang data pagkatapos mong muling makinig, makukuha ang pagbabagong hindi mo natanggap. |

## Ihiwalay ang listen stream sa call stream

Magkahiwalay na request ang subscription at ang tawag na nag-uulat ng progreso, at bawat isa
ay may sarili nitong mga mensahe. Huwag silang pagkamalan:

| Gusto mong malaman | Humiling gamit ang | Taglay ng mga mensahe ang |
| --- | --- | --- |
| “Sabihan ako kapag nagbago ang board” | `subscriptions/listen` | `_meta["io.modelcontextprotocol/subscriptionId"]`, kapareho ng ID ng listen request |
| “Sabihan ako kung kumusta ang pag-usad ng request na ito” | Anumang request na may `_meta.progressToken` | `params.progressToken`, kapareho ng token na ipinadala ng request na iyon |

Itala ang aktuwal na traffic para makita ito. `--record` pinapatakbo ang server sa likod ng
[`wire_recorder.py`](../../../../03-GettingStarted/19-subscriptions/solution/python/wire_recorder.py), isang stdio proxy na
nagsusulat ng isang JSON object sa bawat mensahe:

```powershell
python -W error client.py --record trace.jsonl
python -W error wire_recorder.py --check trace.jsonl
```

Ipinapakita ng siping ito mula sa naitalang pagtakbo ang dalawang stream na salit-salitang dumarating sa iisang
koneksyon ng stdio, pinaikli sa isang linya bawat mensahe:

```text
client  id=listen-1  subscriptions/listen                      resourceSubscriptions=[board://tasks]
server               notifications/subscriptions/acknowledged  subscriptionId=listen-1
client  id=3         tools/call add_task
server               notifications/resources/updated           subscriptionId=listen-1
server  id=3         result
client  id=6         tools/call import_tasks                   progressToken=6
server               notifications/progress (1 of 2)           progressToken=6
server               notifications/progress (2 of 2)           progressToken=6
server               notifications/resources/updated           subscriptionId=listen-1
server  id=6         result
```

Nabibigo ang checker sa trace kung ang request maliban sa `server/discover` ay walang
bersyon ng protocol `2026-07-28`, kung walang subscription ID ang pagkilala, kung
hindi iniugnay ang isang update sa listen request, kung muling ginamit ng tawag na nag-uulat ng progreso ang listen ID, kung may subscription ID ang progreso, o kung hindi nagbabalik ng resulta ang tawag. Madalas na error
para sa bukas na
request ang huling linya ng buong trace
request `listen-2` : `-32000 Connection closed`isinara ng client ang
koneksyon nang hindi muna tinatapos ang pakikinig na iyon.

Gumagana ang recorder sa anumang wika. Ilagay ito sa unahan ng command ng server
na pinapatakbo ng client mo:

```powershell
python wire_recorder.py --out trace.jsonl -- <your server command>
```

## Ulitin ang nawalang write nang hindi nagdodoble

Hindi ipinagpapatuloy ng mga transport noong 2026-07-28 ang nawawalang tugon. Kapag hindi dumating ang tugon, ang magagawa lang ng client ay ipadala muli ang request, at ang muling pagsubok ay isang
bago **request na may bagong JSON-RPC ID
Hindi matutukoy ng protocol kung**. naisagawa na ang unang pagtatangka. Hindi ito problema para sa read. Pero para sa write, maaari nitong
ilapat nang dalawang beses ang pagbabago.
ilapat nang dalawang beses ang pagbabago.

`add_task` tumatanggap ng opsyonal na `operation_key` na may 8 hanggang 128 character. Gumagawa ang
client ng isang key para sa bawat pagbabagong balak nitong gawin at ipinapadala ang parehong key sa
bawat muling pagsubok sa pagbabagong iyon. Itinatala ng server ang resulta para sa bawat key. Ang
pag-uulit ay nagbabalik ng `Already applied: <original message>` at hindi muling nagsusulat o
naglalathala.

Ginagaya ng mga test ang nawawalang tugon: itinatapon ng recording relay ang unang
`add_task` response, kaya nagti-time out ang client pagkalipas ng isang segundo na may
`MCPError(-32001, "Request 'tools/call' timed out")`, at ipinapadala ng SDK ang
`notifications/cancelled`. Naisagawa na ang write. Pagkatapos ay inuulit ng client ang request:

| Muling pagsubok | Kalagayan ng board pagkatapos | Mga update sa wire | Tugon sa muling pagsubok |
| --- | --- | --- | --- |
| May `operation_key` | `["Ship"]` | 1 | `Already applied: Added task 1: Ship` |
| Walang key | `["Ship", "Ship"]` | 2 | `Added task 2: Ship` |

> [!NOTE]
> Pinagsasama ng Python SDK ang magkakaparehong event na hindi mo pa nababasa, kaya
> isang event lang ang inilabas ng listen stream sa **parehong** pagtakbo, kahit dalawang event ang ipinadala ng server
> nang walang key. Ituring ang event bilang hudyat para kuning muli ang data, hindi bilang talaan ng mga pagbabago.
> Bilangin ang mga pagbabago mula sa data o sa wire, hindi mula sa mga inilabas na event.

Mga kasanayan ito sa engineering, hindi mga tuntunin ng protocol:

- Ulitin ang mga timeout at naputol na koneksyon gamit ang parehong key. Huwag tahimik na
  ulitin ang mga pagkabigo sa pagpapatotoo o awtorisasyon. Nangangahulugan ang resulta ng tool na may
  `isError: true` nangyari ang tawag; huwag itong ulitin nang walang pagsusuri.
- Ang pagkansela ay isang kahilingan, hindi garantiya. Maaaring matapos ng server ang write
  bago nito makita ang `notifications/cancelled`.
- Iisa lang ang user ng board na ito, kaya para sa buong board ang mga key nito. Nililimitahan ng isang tunay na serbisyo ang saklaw ng mga key sa tumatawag at tool, pinawawalang-bisa ang mga ito pagkalipas ng panahong itinakda para sa pagpapanatili, at
  iniimbak ang bawat key sa parehong transaction ng write.
  iniimbak ang bawat key sa parehong transaction ng write.

## Harapin ang bawat paraan ng pagtatapos ng stream

Hindi kailanman muling ipinapadala ang mga event, kaya iisa ang pagbawi sa anumang uri ng pagtatapos: makinig
muli, saka kuning muli ang anumang data na kailangan mo, nang hindi ginagamit ang naka-cache na kopya. Ang
nagkakaiba lamang sa paraan ng pagkakaalam mong natapos ang stream.

| Paraan ng pagtatapos | Ginagawa ng Python SDK | Gagawin mo |
| --- | --- | --- |
| Maayos na pagsasara: nagpapadala ang server ng `complete` result | Normal na `async for` nagtatapos ang loop | Makinig muli kapag handa ka na, saka kuning muli ang data |
| Naputol na stream: nabigo ang koneksyon nang walang resulta | Naglalabas ng error ang loop `SubscriptionLost` | Muling kumonekta kung kailangan, makinig muli, saka kuning muli ang data |
| Umalis ang code mo sa `async with` block | Kinakansela ng SDK ang `subscriptions/listen` request | Wala, maliban kung kailangan mo pa rin ng mga event |
| Mahigit 1,024 na event ang hindi pa nababasa | Tinatapos ng SDK ang stream bilang nawala at naglalabas ng `SubscriptionLost` | Basahin kaagad ang mga event; makinig muli at kuning muli ang data |

Huwag paulit-ulit na tawagin ang `listen()` sa nadiskonektang client. Ipinakikita ng
[test ng naputol na koneksyon](../../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) ang
pagkakasunod-sunod ng pagbawi:

1. Obserbahan ang `SubscriptionLost` pagsasara ng output ng transport ng server nang walang
   panghuling `subscriptions/listen` result.
2. Umalis sa mga lumang konteksto ng subscription at client upang malinis ang mga task ng mga ito.
3. Magbukas ng **bagong transport at client**. Maaari pa ring maglaman ang isang pinagsasaluhang response cache ng
   board na mukhang sariwa pero luma na; hindi ito nagiging napapanahon dahil lang muling kumonekta.
4. Ipadala muli ang `subscriptions/listen` at suriin ang bagong pagkilala at filter.
5. Basahin ang board gamit ang `cache_mode="refresh"` upang itugma ang mga pagbabagong hindi mo natanggap.
6. Harapin nang normal ang mga susunod na event. Inaalis ng SDK ang katugmang entry bago
   ibigay sa iyo ang bawat event, kaya hindi kailangan ng mga read na iyon ang `refresh`.

Pinananatili ng test ang board sa memorya habang pinapalitan ang koneksyon. Isinasara nito
ang transport ng SDK na memory-stream upang makagawa ng EOF, sa halip na mag-inject ng
`SubscriptionLost` o tumawag sa tool ng maayos na pag-drain sa unang stream.
Pagkatapos, gumagawa ito ng pagbabago habang hindi nakakonekta, pinatutunayang hindi muling ipinapadala ang mga hindi natanggap na event, at tumatanggap ng bagong update pagkatapos ng pagbawi. Isa itong deterministikong
test ng pagkawala ng transport, hindi test ng pagkabigo ng TCP o pag-restart ng subprocess.
test ng pagkawala ng transport, hindi test ng pagkabigo ng TCP o pag-restart ng subprocess.

Dapat iulat ng loop ng pagbawi sa production ang pagkakadiskonekta, maglapat ng limitadong
backoff na may jitter, at sumunod sa pagkansela. Huwag tahimik na ulitin ang mga pagkabigo sa pagpapatotoo
o awtorisasyon. Muling patunayan ang konteksto ng awtorisasyon bago muling gamitin ang
pinagsasaluhang cache; [paghahati ng cache](../../04-PracticalImplementation/caching/README.md#share-a-cache-store-safely)
ay kailangan pa rin pagkatapos muling kumonekta.

> [!TIP]
> Kunin muli ang data *pagkatapos* makilala ang bagong stream, hindi bago iyon. Kung hindi, maaaring hindi mo mapansin ang pagbabagong ginawa
> sa pagitan ng muling pagkuha ng data at ng pagkilala.

## Unawain ang server

[`server.py`](../../../../03-GettingStarted/19-subscriptions/solution/python/server.py) gumagamit ng mababang antas na `Server` upang
makapagpanatili ito ng sanggunian sa handler ng pakikinig nito:

- `InMemorySubscriptionBus` naghahatid ng mga event sa loob ng iisang proseso. `add_task`
  naglalathala ng `ResourceUpdated(uri="board://tasks")` rito pagkatapos baguhin ang
  board.
- `ListenHandler(bus)` naghahatid ng `subscriptions/listen`. Nagpapadala ito ng
  pagkilala, nagsasala ng mga event sa bawat stream, at nagtatakda ng tag sa bawat frame gamit ang
  subscription ID. `drain_subscriptions` tinatawag ang `close()` method nito, na
  nagsisimula ng maayos na pagsasara ng bawat stream at hindi naghihintay na matapos ang mga ito.
- Ang resulta ng board ay may `ttlMs: 60000`. Inaalis ng mga naihatid na update event ang
  kopya ng client bago mag-expire, pero hindi ito nagagawa ng mga napalampas na event. Mag-refresh pagkatapos muling makinig.

`MCPServer` gumagawa ng bus at handler para sa iyo. Mag-publish mula sa isang tool gamit ang
`await ctx.notify_resource_updated(uri)` o
`await ctx.notify_tools_changed()`. Ipasa ang `subscriptions=False` para
`subscriptions/listen` i-off.

Nasa memorya ang board at bus: kapag ni-restart ang subprocess ng halimbawa, mawawala ang mga
task nito. Gumamit ng persistent na storage ng application kung kailangan mong mabawi ang estado pagkatapos ng
pag-restart ng server; hindi nagiging persistent ang data dahil lang sa muling pagkonekta.

Umaabot lang ang isang bus na nasa memorya sa mga client na nakakonekta sa parehong proseso. Kung
magpapatakbo ka ng ilang replica sa likod ng load balancer, ipasa ang `MCPServer` o
`ListenHandler` isang `SubscriptionBus` na sinusuportahan ng isang pinagsasaluhang publish-subscribe
service para matanggap ng bawat replica ang bawat event.

## Tiyakin ang gawi

Mula sa [`solution/python`](solution/python/README.md), patakbuhin ang 14 na test sa
`test_subscriptions.py`. Gumagamit ang mga ito ng mga totoong SDK client at tinitiyak na:

- May subscription ID ang acknowledgment at taglay nito ang hiniling na filter.
- Inaalis ng update event sa cache ang board, kaya sa susunod na pagbasa ay kinukuha ang datos mula sa server.
- Kung walang subscription, mananatiling luma ang board sa cache hanggang mag-expire ang TTL nito
  o mag-refresh ka.
- Sa mga stream lang na tumutugma ang filter nito nakararating ang event.
- Tinatapos ng maayos na pagsasara ang loop nang walang error; nakakakuha ng bagong
  ID ang ikalawang pakikinig, at ibinabalik ng muling pagkuha ang napalampas na pagbabago.
- Nagbubunga ng `SubscriptionLost`ang EOF ng transportasyon. Muling
  nakikinig ang bagong client at transportasyon gamit ang bagong ID, nire-refresh ang board na nasa cache pa rin, walang natatanggap na replay
  ng mga napalampas na event, at normal na natatanggap ang mga susunod na update.
- Ang progreso mula sa `import_tasks` ay nagdadala ng progress token ng tawag at walang
  subscription ID, habang dumarating ang event ng pagbabago sa listen stream.
- Gumagamit ng bagong JSON-RPC ID ang muling pagsubok matapos mawala ang tugon. Kapag may operation key,
  iisa ang task sa board at iisang update ang ipinapadala sa wire. Kung walang key,
  dalawa ang task sa board at dalawang update ang ipinapadala sa wire.
- Tinatanggihan ng trace checker ang update na walang kaugnayan, ang progress na may dalang
  subscription ID, at ang request na nagdedeklara ng `2025-11-25`.
- `add_task` tinatanggihan ang blangkong pamagat at operation key na wala pang walong
  character; `import_tasks` tinatanggihan ang walang lamang batch.
- Ipinapakita ng dokumentadong client ang output na ipinakita kanina, at pumapasa sa checker ang naitalang
  stdio trace nito.

## Mga pinapalitan nito

`subscriptions/listen` ang pumapalit sa `resources/subscribe`,
`resources/unsubscribe`, at sa standalone na HTTP GET event stream. Sa HTTP,
may sarili nitong response stream ang bawat listen request, at kinakansela ito ng client sa pamamagitan ng
pagsasara rito. Sa koneksiyong nakipagnegosasyon gamit ang mas naunang bersiyon ng protocol,
nagbubunga ang Python SDK ng `ListenNotSupportedError` at itinuturo ka nito sa mas lumang
`subscribe_resource()` API. Tingnan ang
[changelog ng 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
at [mga pagbabagong ginawa noong 2026-07-28](../../01-CoreConcepts/mcp-2026-07-28.md).

## Pinagmulan ng source

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/server/subscriptions.py`,
  `src/mcp/client/subscriptions.py`, `src/mcp/client/client.py`, at
  `src/mcp/server/mcpserver/context.py`.
- Gumagamit ang fixture para sa pagkawala ng transportasyon ng
  `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/shared/memory.py`.
- [espesipikasyon ng Subscriptions](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions).

Bumalik sa [landas ng pagkatuto ng module](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->