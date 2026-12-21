# Usajili na matukio ya mabadiliko

Somo hili linalenga [vipimo vya MCP vya 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Jifunze kupata taarifa kuhusu mabadiliko badala ya kuyakagua mara kwa mara. Mteja hufungua
`subscriptions/listen` mtiririko, hueleza mabadiliko anayojali, na hupakua upya
data tu seva inaporipoti mabadiliko. Pia utajifunza cha kufanya mtiririko
unapoisha, kwa sababu matukio unayokosa hayachezwi tena.

Fikiria usajili kama arifa ya uwasilishaji. Haukagui mlangoni kwako
mara kwa mara. Unasubiri ujumbe, kisha unaenda kuchukua kifurushi. Ikiwa
simu yako ilikuwa imezimwa, unaangalia mlangoni mara moja ikiwasha tena.

## Malengo ya kujifunza

- Fungua `subscriptions/listen` mtiririko wenye kichujio cha arifa.
- Kagua kichujio kilichothibitishwa na kitambulisho cha usajili.
- Pakua upya rasilimali tukio `ResourceUpdated` linapowasili, na uelewe kwa nini
  SDK huondoa nakala iliyohifadhiwa kwanza.
- Tofautisha kufungwa kwa kawaida na mtiririko uliokatika.
- Sikiliza tena na upakue upya baada ya mtiririko wowote kuisha.
- Tofautisha mtiririko wa usikilizaji na simu tofauti inayoripoti maendeleo,
  kwa kutumia rekodi ya mawasiliano iliyorekodiwa.
- Jaribu tena uandishi ambao jibu lake limepotea bila kuutekeleza mara mbili, kwa kutumia
  ufunguo wa operesheni wa kiwango cha programu.

## Masharti ya awali

Kamilisha [somo la mteja](../02-client/README.md) na
[maombi yasiyo na hali](../17-stateless-core/README.md).
[maabara ya uhifadhi akiba](../../04-PracticalImplementation/caching/README.md) inaeleza
`ttlMs` na `cache_mode`, vinavyotumiwa katika somo hili.

| Lugha | Mazingira ya utekelezaji | SDK iliyowekwa toleo maalum | Maelekezo |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Suluhisho la Python](solution/python/README.md) |

Hakuna rasilimali za wingu au kitambulisho cha modeli kinachohitajika. Maabara hutumia usafirishaji wa stdio pekee. Matoleo ya TypeScript na C
hapa hayajatekelezwa; kutokuwepo kwake# si ushahidi wa kizuizi cha SDK.
jinsi usajili unavyofanya kazi

## Jinsi usajili unavyofanya kazi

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

Mteja huchagua matukio anayotaka kwa kutumia sehemu hizi za kichujio. Zote ni
za hiari; ukiacha sehemu yoyote, hutapokea tukio hilo.

| Sehemu ya kichujio | Tukio analopokea mteja |
| --- | --- |
| `toolsListChanged` | `notifications/tools/list_changed` |
| `promptsListChanged` | `notifications/prompts/list_changed` |
| `resourcesListChanged` | `notifications/resources/list_changed` |
| `resourceSubscriptions` | `notifications/resources/updated` kwa URI zilizoorodheshwa |

Vipimo vya [usajili](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
vinaweka sheria hizi:

- Seva **lazima isitume** aina ya arifa ambayo mteja hakuiomba.
- Seva **lazima** itume `notifications/subscriptions/acknowledged` kwanza.
  Kichujio chake ni sehemu ndogo ambayo seva imekubali kuheshimu. Mteja **anapaswa**
  kukilinganisha na kile alichoomba.
- Kila ujumbe kwenye mtiririko huwa na
  `io.modelcontextprotocol/subscriptionId` ndani ya `_meta`. Thamani yake ni kitambulisho cha JSON-RPC cha
  ombi. Kwenye stdio, wateja `subscriptions/listen` lazima
  **wakitumie kulinganisha arifa na usajili wake.** Mteja
- anaweza **kuwa na usajili kadhaa kwa wakati mmoja.** Seva inayositisha usajili yenyewe
- inapaswa **kujibu ombi la awali kwa** matokeo. Huo ndio
  `subscriptions/listen` ufungaji wa kawaida. `complete` Kwenye stdio, baada ya kuunganisha tena, mteja
  lazima
- atume **tena. Seva haihifadhi hali ya usajili.** Endesha maabara
  `subscriptions/listen` Fuata README ya suluhisho la Python.

## Maabara inahitaji

Fuata [README ya suluhisho la Python](solution/python/README.md). Mteja
huanzisha seva kama mchakato mdogo, kisha:

1. Husoma ubao ulio tupu.
2. Husikiliza masasisho ya `board://tasks`.
3. Huongeza kazi, husubiri tukio, kisha husoma ubao tena.
4. Hupiga simu kwa `import_tasks` kwa kutumia kipengele cha kuripoti maendeleo huku mtiririko wa usikilizaji ukiwa
   wazi. Maendeleo huwasili pamoja na simu; tukio moja la mabadiliko huwasili kwenye
   mtiririko wa usikilizaji.
5. Hupiga simu kwa `drain_subscriptions`, ambayo husababisha seva kufunga kwa kawaida kila
   mtiririko ulio wazi, kama inavyoweza kufanya wakati wa usambazaji.
6. Huongeza kazi nyingine wakati hakuna anayesikiliza.
7. Husikiliza tena, kisha husoma ubao mara mbili: mara moja kutoka kwenye akiba yake na mara moja
   kwa kutumia `cache_mode="refresh"`.

Matokeo yanayotarajiwa, yakiwa yamepunguzwa nafasi. Thamani ya ubao ya `revision` ni idadi ya kazi zake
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

| Matokeo | Kinachoonyeshwa |
| --- | --- |
| `honored` | Seva imekubali kichujio kizima. Kilinganishe na ombi lako. |
| `board_after_event` | Thamani ya ubao ya `ttlMs` ni sekunde 60, lakini usomaji ulirudisha data mpya. SDK iliondoa ubao uliokuwa kwenye akiba kabla haijakukabidhi tukio. |
| `import_progress` | `[done, total]` jozi kutoka kwa `notifications/progress`. Zinahusiana na `import_tasks` simu, si usajili. |
| `import_event` | Kundi lilizalisha tukio moja la mabadiliko kwenye mtiririko wa usikilizaji. |
| `first_stream_end` | Mzunguko uliisha bila hitilafu, kwa hiyo seva ilifunga mtiririko kimakusudi. |
| `cached_board_revision` | Kazi ya nne iliongezwa wakati hakuna aliyekuwa anasikiliza. Hakuna tukio lililowasili, kwa hiyo akiba bado ina toleo la 3. |
| `refetched_board` | Kupakua upya baada ya kuanza kusikiliza tena kunarejesha mabadiliko uliyokosa. |

## Tofautisha mtiririko wa usikilizaji na mtiririko wa simu

Usajili na simu inayoripoti maendeleo ni maombi tofauti, na kila moja
ina ujumbe wake. Usizichanganye:

| Unataka kujua | Uliza kwa | Ujumbe huwa na |
| --- | --- | --- |
| “Niambie ubao unapobadilika” | `subscriptions/listen` | `_meta["io.modelcontextprotocol/subscriptionId"]`, sawa na kitambulisho cha ombi la usikilizaji |
| “Niambie ombi hili linaendeleaje” | Ombi lolote lenye `_meta.progressToken` | `params.progressToken`, sawa na tokeni iliyotumwa na ombi hilo |

Rekodi trafiki halisi ili uione. `--record` huendesha seva nyuma ya
[`wire_recorder.py`](../../../../03-GettingStarted/19-subscriptions/solution/python/wire_recorder.py), proksi ya stdio ambayo
huandika kitu kimoja cha JSON kwa kila ujumbe:

```powershell
python -W error client.py --record trace.jsonl
python -W error wire_recorder.py --check trace.jsonl
```

Dondoo hili kutoka kwenye uendeshaji uliorekodiwa linaonyesha mitiririko hiyo miwili ikichanganyika kwenye muunganisho mmoja wa
stdio, ikiwa imefupishwa hadi mstari mmoja kwa kila ujumbe:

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

Kikagua hushindwa ikiwa kwenye rekodi ombi lolote isipokuwa `server/discover` halina
toleo la itifaki `2026-07-28`, ikiwa uthibitisho hauna kitambulisho cha usajili, ikiwa
sasisho halihusishwi na ombi la usikilizaji, ikiwa simu ya kuripoti maendeleo
inatumia tena kitambulisho cha usikilizaji, ikiwa maendeleo yana kitambulisho cha usajili, au ikiwa
simu hairudishi matokeo kamwe. Mstari wa mwisho wa rekodi kamili mara nyingi huwa hitilafu
ya ombi lililo wazi la `listen-2` , kwa sababu `-32000 Connection closed`mteja alifunga
muunganisho bila kwanza kusitisha usikilizaji huo.

Kinasa hufanya kazi kwa lugha yoyote. Kiweke mbele ya amri ya seva ambayo
mteja wako huzindua:

```powershell
python wire_recorder.py --out trace.jsonl -- <your server command>
```

## Jaribu tena uandishi uliopotea bila kuurudia

Usafirishaji wa tarehe 2026-07-28 hauendelezi tena jibu lililopotea. Jibu lisipowasili, mteja anaweza kutuma ombi tena tu, na jaribio la kurudia ni
ombi **jipya lenye kitambulisho kipya cha JSON-RPC
Itifaki haiwezi kumwambia mteja ikiwa**. jaribio la kwanza lilitekelezwa tayari. Kwa usomaji hilo halina madhara. Kwa uandishi linaweza
kutekeleza mabadiliko mara mbili.
hukubali

`add_task` ya hiari yenye urefu wa herufi 8 hadi 128. Mteja `operation_key` huunda ufunguo mmoja kwa kila mabadiliko analokusudia kufanya na hutuma ufunguo huo huo kwa
kila jaribio la kurudia mabadiliko hayo. Seva huhifadhi matokeo ya kila ufunguo. Kurudia
hurejesha
na hakuandiki wala `Already applied: <original message>` kuchapisha tena.
Majaribio huiga jibu lililopotea: relay ya kurekodi hutupa jibu la kwanza,

kwa hiyo mteja huisha muda baada ya sekunde moja na
`add_task` , kisha SDK hutuma
`MCPError(-32001, "Request 'tools/call' timed out")`. Uandishi tayari ulifanyika. Kisha mteja hujaribu tena:
`notifications/cancelled`Jaribio tena

| Ubao baadaye | Masasisho kwenye waya | Jibu la jaribio tena | Kwa kutumia |
| --- | --- | --- | --- |
| Bila ufunguo `operation_key` | `["Ship"]` | 1 | `Already applied: Added task 1: Ship` |
| SDK ya Python huunganisha matukio yanayofanana ambayo bado hujayasoma, kwa hiyo | `["Ship", "Ship"]` | 2 | `Added task 2: Ship` |

> [!NOTE]
> mtiririko wa usikilizaji ulitoa tukio moja katika
> majaribio **yote mawili, ingawa seva ilituma mawili** bila ufunguo. Chukulia tukio kama kidokezo cha kupakua upya, si kama kumbukumbu ya mabadiliko.
> Hesabu mabadiliko kutoka kwenye data au trafiki ya waya, kamwe si kutoka kwenye matukio yaliyotolewa.
> Haya ni mazoea ya uhandisi, si sheria za itifaki:

Jaribu tena baada ya muda kuisha na miunganisho kukatika kwa kutumia ufunguo uleule. Usijaribu tena kimyakimya hitilafu za uthibitishaji au idhini. Matokeo ya zana yenye

- yanamaanisha simu ilitekelezwa; usiijaribu tena bila kufikiri.
  Kughairi ni ombi, si hakikisho. Seva inaweza kumaliza uandishi
  `isError: true` kabla haijaliona
- Ubao huu una mtumiaji mmoja, kwa hiyo funguo zake zinatumika kwa ubao mzima. Huduma halisi huweka upeo wa funguo kwa mpigaji simu na zana, huzimaliza muda wake baada ya kipindi cha kuhifadhi, na
  huhifadhi kila ufunguo katika muamala uleule na uandishi. `notifications/cancelled`.
- Shughulikia kila namna ya mtiririko kuisha
  Matukio hayachezwi tena, kwa hiyo kila mwisho husababisha urejeshaji uleule: sikiliza
  tena, kisha pakua upya kila kitu unachotegemea, ukipita nakala iliyo kwenye akiba. Tofauti

## ni jinsi tu unavyotambua kuwa mtiririko umeisha.

Jinsi unavyoisha
SDK ya Python hufanya nini
Unachofanya

| Kufungwa kwa kawaida: seva hutuma | matokeo | Mzunguko |
| --- | --- | --- |
| huisha kawaida `complete` Sikiliza tena ukiwa tayari, kisha pakua upya | Mtiririko uliokatika: muunganisho hushindwa bila matokeo `async for` Mzunguko hutupa | hitilafu |
| Unganisha tena ikihitajika, sikiliza tena, kisha pakua upya | Msimbo wako huondoka kwenye `SubscriptionLost` | sehemu |
| SDK hughairi `async with` ombi | Hakuna, isipokuwa ikiwa bado unahitaji matukio `subscriptions/listen` Zaidi ya matukio 1,024 ambayo hayajasomwa | SDK humaliza mtiririko kama uliopotea na hutupa |
| Soma matukio mara moja; sikiliza tena na upakue upya | Usipige simu mara kwa mara kwa `SubscriptionLost` | kwenye mteja aliyekatika. Jaribio la |

muunganisho uliokatika `listen()` huonyesha
[mfuatano wa urejeshaji:](../../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) Angalia
wakati matokeo ya usafirishaji wa seva yanapofungwa bila

1. matokeo ya mwisho. `SubscriptionLost` Ondoka kwenye miktadha ya usajili na mteja wa awali ili kazi zake zisafishwe.
   Fungua `subscriptions/listen` usafirishaji na mteja mpya
2. Akiba ya majibu inayoshirikiwa bado inaweza kuwa na ubao unaoonekana mpya lakini umepitwa na wakati; kuunganisha tena hakuufanyi uwe wa sasa.
3. Tuma **tena na uangalie uthibitisho na kichujio kipya.**. Soma ubao kwa kutumia
   ili kusawazisha mabadiliko yaliyokosekana.
4. Shughulikia matukio yatakayofuata kama kawaida. SDK huondoa ingizo linalolingana kabla ya `subscriptions/listen` kukukabidhi kila tukio, kwa hiyo usomaji huo hauhitaji
5. Jaribio huweka ubao kwenye kumbukumbu huku likibadilisha muunganisho. Hufunga usafirishaji wa mtiririko wa kumbukumbu wa SDK ili kuzalisha EOF, badala ya kuingiza `cache_mode="refresh"` au kuita zana ya kufunga kwa utaratibu kwenye mtiririko wa kwanza.
6. Kisha hufanya mabadiliko ukiwa umetenganishwa, huthibitisha kuwa hakuna tukio lililokosekana linalochezwa tena, na hupokea sasisho jipya baada ya urejeshaji. Hili ni jaribio linaloweza kurudiwa la kupotea kwa usafirishaji, si jaribio la hitilafu ya TCP au kuwasha upya mchakato mdogo.
   Mzunguko wa urejeshaji wa uzalishaji unapaswa kuripoti kukatika, kutumia muda wa kusubiri unaoongezeka kwa mipaka pamoja na mabadiliko ya nasibu, na kuheshimu kughairi. Usijaribu tena kimyakimya hitilafu za uthibitishaji au idhini. Thibitisha upya muktadha wa idhini kabla ya kutumia tena `refresh`.

akiba inayoshirikiwa;
mgawanyo wa akiba
`SubscriptionLost` bado unatumika baada ya kuunganisha tena.
Pakua upya
baada ya mtiririko mpya kuthibitishwa, si kabla. Mabadiliko yaliyofanywa
kati ya kupakua upya kwako na uthibitisho yangekosekana vinginevyo.

Fahamu seva
hutumia
ya kiwango cha chini ili iweze
kuhifadhi rejeleo la kidhibiti chake cha usikilizaji: [hubeba matukio ndani ya mchakato mmoja.](../../04-PracticalImplementation/caching/README.md#share-a-cache-store-safely)
huchapisha

> [!TIP]
> juu yake baada ya kubadilisha *ubao.* hutoa huduma kwa
> . Hutuma

## uthibitisho, huchuja matukio kwa kila mtiririko, na kuweka kitambulisho cha usajili kwenye kila fremu.

[`server.py`](../../../../03-GettingStarted/19-subscriptions/solution/python/server.py) huita mbinu yake ya `Server` , ambayo
huanza kufunga kila mtiririko kwa utaratibu na haisubiri ikamilike.

- `InMemorySubscriptionBus` Hatua hii `add_task`
  hutuma matukio `ResourceUpdated(uri="board://tasks")` kwenye
  inaendesha
- `ListenHandler(bus)` huduma ya `subscriptions/listen`.
  hutuma uthibitisho
  na kuchuja matukio `drain_subscriptions` huendesha `close()` mbinu
  .
- Matokeo ya ubao yana `ttlMs: 60000`. Matukio ya masasisho yanayowasilishwa huondoa
  nakala ya mteja kabla ya muda wake kuisha, lakini matukio yaliyokosekana hayawezi kufanya hivyo. Onyesha upya baada ya kusikiliza tena.

`MCPServer` hukuwekea basi na kishughulikiaji. Chapisha kutoka kwenye zana ukitumia
`await ctx.notify_resource_updated(uri)` au
`await ctx.notify_tools_changed()`. Pitisha `subscriptions=False` ili kuzima
`subscriptions/listen` .

Ubao na basi viko kwenye kumbukumbu: kuwasha upya mchakato mdogo wa mfano hufuta
kazi zake. Tumia hifadhi endelevu ya programu ikiwa unahitaji kurejesha hali baada ya
kuwasha upya seva; kuunganisha tena pekee hakufanyi data idumu.

Basi lililo kwenye kumbukumbu hufikia tu wateja waliounganishwa kwenye mchakato uleule. Ikiwa
unaendesha nakala kadhaa nyuma ya kisawazisha mzigo, pitisha `MCPServer` au
`ListenHandler` a `SubscriptionBus` inayotumia huduma ya uchapishaji-usajili iliyoshirikiwa
ili kila nakala ipokee kila tukio.

## Thibitisha tabia

Kutoka [`solution/python`](solution/python/README.md), endesha majaribio 14 katika
`test_subscriptions.py`. Yanatumia wateja halisi wa SDK na kuthibitisha kuwa:

- Uthibitisho una kitambulisho cha usajili na kichujio kilichoombwa.
- Tukio la usasishaji huondoa ubao uliohifadhiwa kwenye akiba, kwa hiyo usomaji unaofuata hufikia seva.
- Bila usajili, ubao uliohifadhiwa kwenye akiba hubaki wa zamani hadi muda wake wa TTL uishe
  au uonyeshe upya.
- Tukio hufikia mitiririko tu ambayo vichujio vyake vinalilingana.
- Kufunga kwa utaratibu hukatisha kitanzi bila hitilafu; kusikiliza tena kwa mara ya pili hupata
  kitambulisho kipya, na kuleta data upya hurudisha mabadiliko yaliyokosekana.
- Mwisho wa mtiririko wa usafirishaji husababisha `SubscriptionLost`. Mteja na usafirishaji mpya
  husikiliza tena kwa kitambulisho kipya, huonyesha upya ubao ambao bado uko kwenye akiba, haupokei tena matukio yaliyokosekana
  na hupokea masasisho yanayofuata kama kawaida.
- Maendeleo kutoka `import_tasks` hubeba tokeni ya maendeleo ya mwito na haina
  kitambulisho cha usajili, huku tukio lake la mabadiliko likifika kwenye mtiririko wa kusikiliza.
- Jaribio jingine baada ya jibu kupotea hutumia kitambulisho kipya cha JSON-RPC. Ikiwa kuna ufunguo wa operesheni,
  ubao huwa na kazi moja na mawasiliano ya mtandao hubeba sasisho moja. Bila ufunguo,
  ubao huwa na kazi mbili na mawasiliano ya mtandao hubeba masasisho mawili.
- Kikagua ufuatiliaji hukataa sasisho lisilohusishwa, maendeleo yanayobeba kitambulisho cha
  usajili, na ombi linalotangaza `2025-11-25`.
- `add_task` hukataa kichwa kisicho na maandishi na ufunguo wa operesheni wenye urefu wa chini ya
  herufi nane; `import_tasks` hukataa kundi tupu.
- Mteja aliyeandikwa kwenye nyaraka huchapisha matokeo yaliyoonyeshwa awali, na ufuatiliaji wake wa
  stdio uliorekodiwa hupita ukaguzi.

## Kinachobadilishwa na hili

`subscriptions/listen` hubadilisha `resources/subscribe`,
`resources/unsubscribe`, pamoja na mtiririko wa matukio wa HTTP GET wa kujitegemea. Kwenye HTTP,
kila ombi la kusikiliza hupata mtiririko wake wa majibu, na mteja hufuta ombi kwa
kuufunga. Kwenye muunganisho uliokubaliana kuhusu toleo la awali la itifaki,
SDK ya Python husababisha `ListenNotSupportedError` na kukuelekeza kwenye API ya zamani. Tazama
`subscribe_resource()` API. Tazama
[rekodi ya mabadiliko ya 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
na [mabadiliko ya tarehe 2026-07-28](../../01-CoreConcepts/mcp-2026-07-28.md).

## Asili ya chanzo

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/server/subscriptions.py`,
  `src/mcp/client/subscriptions.py`, `src/mcp/client/client.py`, na
  `src/mcp/server/mcpserver/context.py`.
- Kifaa cha majaribio cha kupotea kwa usafirishaji kinatumia
  `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/shared/memory.py`.
- [Vipimo vya Usajili](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions).

Rudi kwenye [njia ya kujifunza ya moduli](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->