# Kiendelezi cha Tasks: rudisha task, si promise

Somo hili linahusu [specification ya MCP ya 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Baadhi ya miito ya zana huchukua muda mrefu kuliko mteja anavyopaswa kusubiri. Kwa kutumia kiendelezi cha Tasks,
seva inaweza kujibu kwa `tools/call` kishikio cha task badala ya
matokeo. Mteja huhifadhi kishikio hicho, hukata muunganisho, kisha huuliza tena baadaye.
Bado anaweza kuuliza hata baada ya kuwasha upya.

Fikiria task kama tiketi ya kuhifadhi koti. Unakabidhi koti lako na kupewa
tiketi badala ya kusubiri kwenye kaunta. Unaweza kuondoka, kurudi ukiwa na
tiketi tu, na kuuliza kama koti lako liko tayari. Hata hivyo, tiketi haithibitishi kwamba
koti ni lako, kwa hiyo mhudumu bado hukagua utambulisho wako.

> [!IMPORTANT]
> Tasks ni **kiendelezi rasmi cha MCP,**, si sehemu ya itifaki ya msingi. Muhtasari wa
> [viendelezi](https://modelcontextprotocol.io/extensions/overview)
> unakiorodhesha kama **Beta**, kinachoelekea kuwa sehemu ya Core (ilivyokaguliwa 2026-12-04; ukurasa
> hautoi tarehe ya kufikia hatua hiyo). Wateja na seva hukitumia tu baada ya
> kukubaliana kukitumia. Python SDK 2.3.0 haina utekelezaji wa Tasks uliojengewa ndani.
> Aina zake pekee za task ni zile za zamani za majaribio za 2025-11-25. Maabara hii
> inatekeleza yenyewe mkataba wa mawasiliano wa kiendelezi hiki, kwa kutumia
> hooks za viendelezi za SDK: `Extension` na `MethodBinding` upande wa seva, na `ClientExtension`
> na `ResultClaim` upande wa mteja.

## Malengo ya kujifunza

- Jisajili kutumia `io.modelcontextprotocol/tasks` kwa kila ombi, na uonyeshe kwamba
  seva haitumii Tasks kamwe kwa mteja ambaye hajajisajili kuitumia.
- Shughulikia maumbo yote mawili ya matokeo kutoka kwa zana moja: `CallToolResult` matokeo ya papo hapo
  na `CreateTaskResult` matokeo yenye `resultType: "task"`.
- Hifadhi kishikio cha task, anzisha upya mteja na seva, kisha upige kura kwa kutumia kishikio kilekile hadi task ikamilike kwa
  hadi ikamilike kwa `tasks/get`.
- Heshimu muda wa kusubiri unaopendekezwa na seva `pollIntervalMs`, na tumia muda wa kusubiri unaoongezeka kwa hatua
  pamoja na jitter ikiwa seva haipendekezi muda wowote.
- Jibu ombi la ingizo la task lililotumwa ikiwa bado inaendelea kwa kutumia `tasks/update`.
- Soma matokeo na hitilafu za mwisho, na uchukulie `tasks/cancel` kama ombi
  badala ya hakikisho.
- Kataa kishikio cha task kwa mpigaji tofauti.
- Tumia sheria za jumla za majadiliano ya viendelezi kutoka SEP-2133 kwa kila
  kiendelezi, si Tasks pekee.

## Mahitaji ya awali

Kamilisha [maombi yasiyohifadhi hali](../../03-GettingStarted/17-stateless-core/README.md),
[maombi ya mizunguko mingi](../../03-GettingStarted/18-multi-round-trip/README.md),
na [vipengele vya itifaki vya kina](../mcp-protocol-features/README.md). Somo la
maombi ya mizunguko mingi linaeleza `inputRequests` na `inputResponses`, ambavyo
Tasks hutumia tena.

| Lugha | Mazingira ya uendeshaji | SDK iliyofungwa kwa toleo maalum | Maelekezo |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Suluhisho la Python](solution/python/README.md) |

Hakuna rasilimali za wingu au vitambulisho vya modeli vinavyohitajika. Onyesho hutumia
usafirishaji wa stdio. Majaribio pia huendesha seva kupitia Streamable HTTP, ndani ya
kumbukumbu, pamoja na wapigaji wawili wa maonyesho. Tenga takriban dakika 60 hadi 75.

## Jua wakati wa kutumia task

Vipengele kadhaa vya MCP hushughulikia suala la "hili linachukua muda." Vinajibu
maswali tofauti.

| Mbinu | Swali linalojibiwa | Hudumu kwa muda gani |
| --- | --- | --- |
| Arifa za maendeleo | "Ombi hili linaendeleaje?" | Ni wakati tu mtiririko wa jibu la ombi uko wazi. Tazama [vipengele vya itifaki vya kina](../mcp-protocol-features/README.md#progress-and-cancellation). |
| Usajili | "Nijulishe katalogi inapobadilika." | Ni wakati tu `subscriptions/listen` mtiririko uko wazi. Tazama [usajili](../../03-GettingStarted/19-subscriptions/README.md). |
| Tasks | "Nitauliza tena baadaye." | Seva huhifadhi hali ya task, kwa hiyo hudumu baada ya kukatika kwa muunganisho hadi muda wake wa TTL uishe. |
| Ufunguo wa idempotency au ufunguo wa operesheni | "Je, tayari ulifanya hili?" | Kwa muda wote ambao programu yako imeuhifadhi. Hili ni chaguo la usanifu wa programu, si kipengele cha MCP. |

Ufunguo wa idempotency huzuia mwito unaojaribiwa tena kurudia athari ya upande. Kitambulisho cha
kazi ambacho zana hurejesha kama maandishi ni maudhui tu katika matokeo ya kawaida. Katika hali zote mbili,
mteja wa jumla wa MCP hawezi kupiga kura ili kupata matokeo, na seva hairudishi kamwe
kishikio `resultType: "task"`. Kwa Tasks, itifaki yenyewe hufafanua
kishikio, mbinu ya kupiga kura, ubadilishanaji wa ingizo na hali za mwisho, kwa hiyo
mteja yeyote anayeunga mkono kiendelezi hiki anaweza kufuatilia task.

## Jadiliana kuhusu kiendelezi

Viendelezi hufuata sheria zilezile bila kujali unatumia kipi. Ukurasa wa
[udhibiti wa matoleo](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#extension-negotiation)
unasema:

- Vitambulishi vya viendelezi **LAZIMA** vifuate `_meta` sheria za majina ya funguo, vikiwa na
  kiambishi awali cha lazima. Kitambulishi kama `tasks` bila kiambishi awali peke yake si halali.
- Ikiwa upande mmoja unaunga mkono kiendelezi na mwingine hauungi mkono, upande
  unaounga mkono **LAZIMA** urejee kwenye tabia ya itifaki ya msingi au ukatae
  ombi hilo kwa hitilafu inayofaa.
- Viendelezi **VINAPASWA** kuandika tabia ya kurejea inayotarajiwa.

[SEP-2133](https://modelcontextprotocol.io/seps/2133-extensions) inaongeza kwamba
kiambishi awali cha muuzaji **KINAPASWA** kuwa jina la kikoa lililogeuzwa, kama vile
`io.modelcontextprotocol` au `com.example`. Viendelezi rasmi hutumia kiambishi awali cha
`io.modelcontextprotocol` .

Katika 2026-07-28 hakuna makubaliano ya awali, kwa hiyo majadiliano hufanyika kwa kila ombi.
Mteja hutangaza kiendelezi kwenye `_meta`:

```json
"_meta": {
  "io.modelcontextprotocol/protocolVersion": "2026-07-28",
  "io.modelcontextprotocol/clientCapabilities": {
    "extensions": { "io.modelcontextprotocol/tasks": {} }
  }
}
```

Seva hutangaza kitambulishi hicho hicho chini ya `capabilities.extensions` kwenye
matokeo `server/discover` yake. Thamani `{}` inamaanisha "inaungwa mkono, hakuna mipangilio."

Maabara hii inaandika tabia yake ya kurejea kama ifuatavyo:

| Mteja hatangazi Tasks na kuita... | Seva... | Sababu |
| --- | --- | --- |
| `generate_report` | Huendesha ripoti sawasawa na kurudisha matokeo ya kawaida yaliyokamilika. | Kurejea kwenye tabia ya itifaki ya msingi kunafanya kazi, kwa hiyo seva hushughulikia hali ya upunguzaji wa uwezo vizuri. |
| `generate_report` pamoja na `require_approval: true` | Hurejesha hitilafu `-32021` pamoja na `data.requiredCapabilities.extensions`. | Idhini wakati task inaendelea inahitaji task, kwa hiyo seva lazima ikatae ombi hilo. |
| `tasks/get`, `tasks/update`, au `tasks/cancel` | Hurejesha hitilafu `-32021`. | Vipimo vya Tasks vinahitaji hili kwa wateja ambao hawakutangaza kiendelezi. |

SDK pia hutekeleza sheria ya kiambishi awali. Kufafanua `Extension` darasa dogo la
kitambulishi kisicho na kiambishi awali husababisha `TypeError` mara tu Python inaposoma
darasa hilo.

## Jinsi task inavyofanya kazi

```mermaid
sequenceDiagram
    autonumber
    participant C1 as Client, first run
    participant S as Server
    participant DB as SQLite task store
    participant C2 as Client, after restart

    C1->>S: tools/call generate_report, _meta declares io.modelcontextprotocol/tasks
    S->>DB: Insert the task and its owner, then commit
    S-->>C1: resultType task, taskId, status working, pollIntervalMs 250
    C1->>C1: Save handle.json and exit
    C2->>S: tasks/get with taskId, Mcp-Name header set to taskId
    S->>DB: Load the task for this caller only
    S-->>C2: status input_required, inputRequests approval-1
    C2->>S: tasks/update with inputResponses approval-1
    S-->>C2: Empty acknowledgment
    C2->>S: tasks/get with taskId
    S-->>C2: status completed, result holds the CallToolResult
```

Task huwa katika mojawapo ya hali tano kila wakati.

| Hali | Ya mwisho | Inajumuisha `tasks/get` nini |
| --- | --- | --- |
| `working` | Hapana | `pollIntervalMs` wakati seva inapopendekeza muda |
| `input_required` | Hapana | `inputRequests`, huku ikihifadhi kila ombi ambalo bado halijashughulikiwa |
| `completed` | Ndiyo | `result`, matokeo ya ombi la awali, hata ikiwa lina `isError: true` |
| `failed` | Ndiyo | `error`, hitilafu ya JSON-RPC iliyomaliza task |
| `cancelled` | Ndiyo | Hakuna kitu cha ziada |

## Endesha maabara

Sanidi [suluhisho la Python](solution/python/README.md), kisha endesha hili kutoka
`solution/python`:

```powershell
python -W error client.py
```

Mteja huanzisha michakato mitatu tofauti ya seva kupitia stdio. Yote mitatu hutumia
faili ileile ya SQLite. Utaona matokeo kama haya:

```text
1. Call without opting in to Tasks
2. Call with Tasks, save the handle, and disconnect
3. New client and new server process resume from the saved handle
  input requested (approval-1): Publish the report on 'quarterly incidents'? -> approve
{
  "protocolVersion": "2026-07-28",
  "withoutExtension": {
    "resultType": "complete",
    "text": "Report on quarterly incidents: 3 findings, 0 blockers."
  },
  "approvalWithoutExtension": {
    "code": -32021,
    "message": "Client did not declare required extension 'io.modelcontextprotocol/tasks'"
  },
  "handle": {
    "resultType": "task",
    "status": "working"
  },
  "resumed": {
    "status": "completed",
    "text": "Report on quarterly incidents: 3 findings, 0 blockers."
  }
}
```

| Matokeo | Yanachoonyesha |
| --- | --- |
| `protocolVersion` | Mteja na seva zilitumia 2026-07-28. |
| `withoutExtension` | Bila kujisajili kutumia kiendelezi, zana ileile ilirudisha matokeo ya kawaida. Hakuna task iliyoundwa. |
| `approvalWithoutExtension` | Mwito ambao haungeweza kukamilika bila task ulikataliwa kwa `-32021`. |
| `handle` | Baada ya kujisajili kutumia kiendelezi, seva ilirudisha kishikio cha task. Mteja alikihifadhi na kukata muunganisho. |
| `input requested` | Mteja mpya, akiwasiliana na mchakato mpya wa seva, alipiga kura kwa kishikio kilichohifadhiwa na kugundua kwamba task ilihitaji idhini. |
| `resumed` | Baada ya idhini, task ilikamilika ikiwa na maandishi yale yale ya ripoti. |

### Soma mfuatano wa mawasiliano

Uendeshaji kupitia Streamable HTTP umehifadhiwa katika
[`fixtures/wire-trace-2026-07-28.json`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/fixtures/wire-trace-2026-07-28.json).
Unaonyesha mawasiliano manane: `server/discover`, `tools/call` inayorejesha
task, kura nne, `tasks/get` na `tasks/update`, na `tasks/get`.
Kila ombi hubeba `io.modelcontextprotocol/protocolVersion: 2026-07-28`
ndani ya `_meta`. Vitambulisho vya task hubadilishwa na `<taskId>`. Huu hapa ni upigaji kura unaogundua
task ikisubiri ingizo:

```json
{
  "request": {
    "headers": {
      "mcp-protocol-version": "2026-07-28",
      "mcp-method": "tasks/get",
      "mcp-name": "<taskId>"
    },
    "body": {
      "jsonrpc": "2.0",
      "id": 6,
      "method": "tasks/get",
      "params": {
        "taskId": "<taskId>",
        "_meta": {
          "io.modelcontextprotocol/protocolVersion": "2026-07-28",
          "io.modelcontextprotocol/clientInfo": { "name": "mcp", "version": "0.1.0" },
          "io.modelcontextprotocol/clientCapabilities": {
            "extensions": { "io.modelcontextprotocol/tasks": {} }
          }
        }
      }
    }
  },
  "response": {
    "status": 200,
    "body": {
      "jsonrpc": "2.0",
      "id": 6,
      "result": {
        "resultType": "complete",
        "taskId": "<taskId>",
        "status": "input_required",
        "statusMessage": "Waiting for approval to publish.",
        "pollIntervalMs": 1000,
        "inputRequests": {
          "approval-1": {
            "method": "elicitation/create",
            "params": { "mode": "form", "message": "Publish the report on 'quarterly incidents'?" }
          }
        }
      }
    }
  }
}
```

Dondoo hili halijumuishi baadhi ya sehemu, kama vile `createdAt`, `ttlMs`,
ya ombi la elicitation, `requestedSchema`na `_meta`ya seva. Kumbuka kwamba
`tasks/get` matokeo hutumia `resultType: "complete"`. Ni `CreateTaskResult`
kutoka `tools/call` peke yake hutumia `"task"`.

Ili kukagua mfuatano uliowekwa kwenye hifadhi, endesha `python -W error wire_trace.py --check`
kutoka `solution/python`.

## Jua sheria

Sheria hizi zinatokana na
[vipimo vya Tasks](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md)
isipokuwa jedwali linasema vinginevyo. Maneno muhimu yanafanana kabisa na yale ya vipimo.

| Sheria | Neno kuu | Mahali linapoonekana kwenye maabara | Chanzo |
| --- | --- | --- | --- |
| Seva hurudisha `CreateTaskResult` kwa mteja ambaye hakujumuisha kiendelezi hicho kwenye ombi hilo | **LAZIMA ISIFANYE** | `intercept_tool_call` hukagua kwanza viendelezi vilivyotangazwa kwenye ombi. | [Majadiliano ya uwezo][spec-negotiation] |
| Seva hurudisha `CreateTaskResult` kwa hiari yake, kwa kila ombi | **INAWEZA** | `word_count` hujibu kila wakati mara moja. `generate_report` hurejesha task. | [Majadiliano ya uwezo][spec-negotiation] |
| Mteja anayetangaza kiendelezi huwa tayari kushughulikia `CallToolResult` au `CreateTaskResult` | **LAZIMA** | `TasksClientExtension` hudai `resultType: "task"`. | [Majadiliano ya uwezo][spec-negotiation] |
| Seva ambayo haiwezi kuhudumia mteja ambaye hajatangaza kiendelezi bila task hurudisha `-32021` na kutaja kiendelezi | **LAZIMA** | `require_approval` bila kujisajili | [Majadiliano ya uwezo][spec-negotiation] |
| `resultType` huwa `"task"` kwenye `CreateTaskResult` na kamwe si kwenye matokeo mengine yoyote | **LAZIMA**, **LAZIMA ISIFANYE** | Vishikio hutumia `"task"`. `tasks/*` matokeo hutumia `"complete"`. | [Matokeo ya aina nyingi][spec-polymorphic] |
| Seva hurudisha `CreateTaskResult` tu baada ya task kuundwa na kuhifadhiwa kwa kudumu | **LAZIMA ISIFANYE** | Uingizaji wa SQLite hukamilika kabla kishikio hakijarejeshwa. | [Uundaji wa task][spec-creation] |
| Wateja huheshimu `pollIntervalMs`, ambayo inaweza kubadilika task inapoendelea | **INAPASWA**, **INAWEZA** | `TaskClient.wait` hutumia muda wa hivi karibuni zaidi: 250 ms wakati wa kufanya kazi, 1000 ms wakati wa kusubiri ingizo. | [Upigaji kura wa task][spec-polling] |
| Wateja huhifadhi vitambulisho vya task ili upigaji kura uendelee baada ya kuwasha upya | **INAPASWA** | `save_handle` na `load_handle` | [Upigaji kura wa task][spec-polling] |
| Kwa `input_required`, `inputRequests` ina kila ombi ambalo bado halijashughulikiwa | **LAZIMA** | `tasks/get` hurejesha `approval-1` hadi lijibiwe. | [Upigaji kura wa task][spec-polling] |
| Wateja huchukulia kila ingizo la `inputRequests` kama ombi huru linalolingana | **LAZIMA** | Sera chaguomsingi ya kujibu, `decline_all`, hukataa chochote ambacho mtu hajakikagua. | [Maombi ya kusasisha task][spec-update] |
| Kila `inputRequests` ufunguo ni wa kipekee katika muda wote wa task | **LAZIMA** | `approval-1` hutolewa mara moja. Mteja hujibu kila ufunguo mara moja. | [Maombi ya kusasisha task][spec-update] |
| Seva inakubali `tasks/update` kwa matokeo tupu, na hupuuza funguo ambazo hazisubiriwi | **LAZIMA**, **INAPASWA** | Funguo zisizojulikana na zilizorudiwa zinakubaliwa lakini hazina athari. | [Maombi ya kusasisha kazi][spec-update] |
| Kughairi hutumia `tasks/cancel`, kamwe `notifications/cancelled` | **HAIPASWI** | `TaskClient.cancel` | [Kughairi kazi][spec-cancel] |
| Baada ya uthibitisho wa kughairi, hali inaweza kubaki `working` na inaweza kuishia katika hali nyingine isipokuwa `cancelled` | **INAWEZA** | Kazi inayoendelea husimama katika hatua yake inayofuata. Kazi iliyokamilika hubaki `completed`. | [Kughairi kazi][spec-cancel] |
| `failed` haitumiki kamwe kwa matokeo ya zana yenye `isError: true`. Kazi iliyoshindwa inajumuisha `error`, na inapaswa kujumuisha `statusMessage` | **HAIPASWI**, **LAZIMA**, **INAPASWA** | Idhini iliyokataliwa ni `completed` yenye `isError`. Hitilafu ya renderer ni `failed` yenye `-32603`. | [Hitilafu za utekelezaji wa kazi][spec-exec-errors] |
| Kwenye Streamable HTTP, mteja huweka `Mcp-Name` kuwa `params.taskId` kwa `tasks/get`, `tasks/update`, na `tasks/cancel` | **LAZIMA** | Miundo ya ombi huweka `name_param = "taskId"`, kwa hivyo SDK hujaza kichwa. | [Vichwa vya uelekezaji][spec-routing] |
| isiyo halali au isiyojulikana `taskId` hurejesha `-32602` | **LAZIMA** kwa `tasks/get`, **INAPASWA** kwa usasishaji na kughairi | Njia zote tatu hurejesha `-32602` "Failed to retrieve task: Task not found". | [Hitilafu za itifaki][spec-protocol-errors] |
| Mteja ambaye hajatangaza na kutuma `tasks/get`, `tasks/update`, au `tasks/cancel` hupata `-32021` | **LAZIMA** | `_load` huita `require_client_extension`. | [Hitilafu za itifaki][spec-protocol-errors] |
| Vitambulisho vya kazi vina entropy ya kutosha hivi kwamba mtu mwingine hawezi kuvikisia | **LAZIMA** | `secrets.token_urlsafe(32)` | [Mazingatio ya usalama][spec-security] |
| Seva huthibitisha utambulisho na ruhusa kwa kila ombi la kazi | **LAZIMA** | Kila kazi huhifadhiwa pamoja na mmiliki wake na hupakiwa kwa mmiliki huyo pekee. | [Mazingatio ya usalama][spec-security] |
| Baada ya TTL, seva inaweza kuweka kazi kuwa `failed` na kuifuta | **INAWEZA** | Maabara hufuta kazi iliyoisha muda wake na hurejesha `-32602` "Task has expired". | [Upigaji kura wa hali ya kazi][spec-polling] |
| Kwenye HTTP, seva hukataa kichwa cha `Mcp-Name` kisicholingana na mwili kwa HTTP 400 na `-32020` | **LAZIMA** (core) | `check_routing_header` | [uthibitishaji wa seva ya Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) |

### Mazoezi katika maabara hii

Chaguo hizi si mahitaji ya vipimo. Ni mbinu za uhandisi zinazofanya
maabara iwe salama zaidi au rahisi kufuata.

- **Hitilafu ileile kwa kazi ya mpigaji mwingine.** Vipimo vinahitaji ukaguzi wa
  idhini kwa kila ombi la kazi lakini havibainishi hitilafu ya
  mpigaji asiye sahihi. Maabara hurejesha hitilafu ileile ya `-32602` "Task not found" kama
  ya kazi isiyopatikana, ili mpigaji asiweze kubaini iwapo kazi ya mtu mwingine
  ipo.
- **Kuchelewesha kwa muda unaobadilika nasibu.** Seva inapopendekeza muda wa kusubiri, mteja
  husubiri muda huo pamoja na muda wa nasibu wa hadi 10%, jambo linalotawanya
  wingi wa wateja. Bila pendekezo, muda wa kusubiri huongezeka kutoka sekunde 1 hadi zisizozidi sekunde 30
  .
- **`Mcp-Name` uthibitishaji wa `tasks/*`.** Jedwali la vichwa vya core linaorodhesha
  `Mcp-Name` kwa `tools/call`, `resources/read`, na `prompts/get`, na
  SDK hukagua njia hizo pekee. Kwa kuwa vipimo vya Tasks vinahitaji wateja
  watume `Mcp-Name` kwa ajili ya uelekezaji, maabara hutumia kanuni ya Uthibitishaji wa Seva ya core
  kwa `tasks/*` pia, ili kipanga njia na seva zisitoe majibu yanayokinzana kuhusu
  ombi linahusu kazi gani.
- **Mfanyakazi mvivu.** Ripoti iliyoigwa huendelea hatua moja kila mara
  kazi inapopakiwa, kulingana na saa. Hii huzifanya majaribio yawe na matokeo yanayoweza kurudiwa.
  Seva halisi huendesha kazi chinichini au kwenye foleni.
- **Hifadhi ya SQLite.** SQLite inatosha kuthibitisha kuwa kazi huendelea kuwepo baada ya
  kuanzisha upya. Usambazaji wenye matukio mengi ya seva unahitaji hifadhi ya pamoja,
  au uelekezaji kwa kutumia `Mcp-Name` kwenda kwenye tukio lenye kazi hiyo.
- **Mkuu wa eneo kwenye stdio.** Stdio haina uthibitishaji, kwa hivyo kila
  kazi ya stdio ni ya mtumiaji wa eneo husika. Kwenye HTTP, kazi ni za mpigaji
  aliyethibitishwa.
- **Tokeni za onyesho zisizobadilika.** Majaribio ya HTTP hukubali `alice-token` na
  `bob-token`. Seva halisi huthibitisha tokeni zinazotolewa na seva ya idhini
  .

> [!WARNING]
> Kitambulisho cha kazi si uthibitisho kwamba mpigaji ana ruhusa ya kuona kazi hiyo. Vipimo
> vinaruhusu seva kuchukulia vitambulisho vya kazi kama tokeni za bearer kwa hali yake iliyohifadhiwa, lakini
> bado vinahitaji ukaguzi wa uthibitishaji na idhini kwa kila ombi la kazi
> . Husisha kila kazi na mpigaji aliyeiunda.

## Elewa seva

[`server.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/server.py) hufafanua aina moja ya kiendelezi.
`intercept_tool_call` huendeshwa kabla ya ushughulikiaji wa kawaida wa zana wa SDK, kwa hivyo inaweza
kuchagua umbo la matokeo:

```python
if not client_declared_tasks(ctx):
    if arguments.require_approval:
        # Mid-flight approval needs a task, so reject with -32021.
        require_client_extension(ctx, TASKS_EXTENSION)
    # Graceful degradation: run synchronously and return a core result.
    return await call_next(ctx)
record = self._create(principal_of(ctx), arguments)
return {"resultType": "task", **self._task_view(record)}
```

`methods()` husajili `tasks/get`, `tasks/update`, na `tasks/cancel` kama
`MethodBinding` vitu ambavyo SDK huhudumia kwenye toleo la itifaki
2026-07-28 pekee. Kila njia ya kazi hupakia kazi kwa utaratibu uleule:

1. Hakikisha kuwa `Mcp-Name` inalingana na `params.taskId` kwenye HTTP.
2. Hakikisha kuwa ombi hili limetangaza kiendelezi.
3. Pakia kazi kwa ajili ya mpigaji anayeimiliki pekee.
4. Futa kazi na urudishe hitilafu ikiwa TTL yake imepita.
5. Endeleza kazi iliyoigwa hadi wakati wa sasa.

`tasks/cancel` hurekodi tu nia. Kazi inayoendelea husimama kwenye mpaka wa hatua yake inayofuata.
Kazi inayosubiri ingizo haina kazi inayoendelea, kwa hivyo hughairiwa
mara moja. Kazi ambayo tayari imeisha hubaki katika hali yake ya mwisho.

Maabara haitekelezi `tasks/result` au `tasks/list`. Ni za
API ya zamani ya majaribio ya tasks na hazipo kwenye kiendelezi hiki.

## Elewa mteja

[`client.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/client.py) hukupa njia mbili za kutumia kazi.

- **Ya uwazi.** `TasksClientExtension` hutangaza kiendelezi na kudai
  matokeo kwa kutumia `resultType: "task"`. `Client.call_tool` kisha hupiga kura ya hali ya kazi
  kwa niaba yako na kurejesha `CallToolResult`ya mwisho, kwa hivyo msimbo wako huonekana vilevile
  kama simu ambayo haikutumia kazi.
- **Ya wazi.** `session.call_tool(..., allow_claimed=True)` hurejesha
  kishikio ghafi. Kihifadhi, kisha ukipitishie baadaye `TaskClient.wait`, ambayo hupiga kura ya hali, hujibu
  kila ombi la ingizo mara moja, na kurejesha hali ya mwisho.

```python
handle = await first.session.call_tool("generate_report", arguments, allow_claimed=True)
save_handle(handle_file, handle)
# ...later, in a new process...
saved = load_handle(handle_file)
state = await TaskClient(second.session, answer=approve_and_show).wait(saved)
```

`final_result` hubadilisha kazi ya mwisho kuwa kile ambacho `tools/call` kingekuwa
kimerudisha. Hutoa `MCPError` kwa `failed` na `TaskCancelledError` kwa
`cancelled`.

> [!NOTE]
> Onyesho huidhinisha ombi la ingizo kiotomatiki ili liweze kuendeshwa bila
> wewe. Katika mfumo halisi, mwonyeshe mtu ombi la elicitation, kama ungefanya kwa
> ombi la `elicitation/create` moja kwa moja. Kazi si njia yenye uaminifu wa juu zaidi.

## Thibitisha tabia

Kutoka [`solution/python`](solution/python/README.md), endesha majaribio 21 katika
`test_tasks.py`:

```powershell
python -W error -m unittest -v test_tasks
```

Majaribio mengi pia hukagua hali hasi, kwa hivyo hushindwa kwa sababu sahihi ikiwa
tabia itaharibika.

| Jaribio | Kinachothibitishwa |
| --- | --- |
| `test_without_opt_in_same_call_returns_complete_result_and_creates_no_task` | Bila kujijumuisha, simu hurejesha matokeo kamili na hifadhi ya kazi hubaki tupu. Simu ileile ikijumuishwa huunda kazi moja. |
| `test_tasks_methods_without_negotiation_are_rejected_with_32021` | `tasks/get`, `tasks/update`, na `tasks/cancel` kutoka kwa mteja ambaye hajatangaza hurejesha `-32021` na kutaja kiendelezi. Kughairi kulikokataliwa hakuna athari. |
| `test_call_that_needs_a_task_is_rejected_with_32021_without_opt_in` | Simu ambayo haiwezi kutekelezwa bila kazi hukataliwa, na hakuna kazi inayoundwa. |
| `test_server_advertises_tasks_and_identifiers_need_a_vendor_prefix` | `server/discover` hutangaza kiendelezi katika 2026-07-28. Kitambulishi kisicho na kiambishi awali hukataliwa. |
| `test_opted_in_client_gets_immediate_result_for_fast_tool_and_task_for_long_tool` | Mteja aliyejijumuisha hupata matokeo ya papo hapo kutoka kwa `word_count` na kazi kutoka kwa `generate_report`. Hoja zisizo halali hurejesha hitilafu ya zana, si kazi. |
| `test_call_tool_resolves_a_task_transparently` | `Client.call_tool` hurejesha matokeo ya mwisho ya kazi. |
| `test_task_survives_client_and_server_restart` | Seva mpya na mteja mpya kwenye faili ileile ya SQLite huendeleza kishikio kilichohifadhiwa hadi kukamilika. Kishikio kilichohifadhiwa hakina mmiliki. Hifadhi tupu hurejesha "Task not found". |
| `test_poll_loop_honours_suggested_interval_and_sends_task_id_in_mcp_name` | Jitter ikiwa imezimwa na saa bandia, mteja husubiri vipindi vilivyopendekezwa hasa (ms 250, kisha ms 1000 inapokuwa inasubiri ingizo). Kila `tasks/*` ombi hubeba kitambulisho chake cha kazi katika `Mcp-Name`. |
| `test_poll_delay_adds_bounded_jitter_and_backs_off_without_a_suggestion` | Mazoezi: jitter huongeza muda pekee na hubaki chini ya 10%. Bila pendekezo, muda wa kusubiri huongezeka maradufu hadi sekunde 30. |
| `test_tasks_request_with_wrong_mcp_name_is_rejected_with_32020` | isiyo sahihi au inayokosekana `Mcp-Name` hurejesha HTTP 400 na `-32020`. Sahihi hurejesha kazi. |
| `test_tasks_update_supplies_requested_input_and_task_resumes` | `tasks/update` hujibu `approval-1`, na kazi huendelea tena na kukamilika. Funguo zisizojulikana na zilizorudiwa hupuuzwa. |
| `test_declined_input_completes_with_tool_error_not_failed` | Idhini iliyokataliwa huishia kama `completed` pamoja na `isError: true`, si `failed`. |
| `test_completed_task_carries_the_tool_result` | Kazi iliyokamilika hubeba matokeo ya zana. Kazi inayoendelea bado haina matokeo. |
| `test_failed_task_carries_the_json_rpc_error` | Kazi iliyoshindwa hubeba `-32603` na ujumbe wa hali. `final_result` huitoa. |
| `test_cancel_is_intent_and_task_stops_at_next_step` | Baada ya uthibitisho wa kughairi, kazi bado `working`ni. Hufanyika `cancelled` baada tu ya hatua yake inayofuata. |
| `test_cancel_after_completion_keeps_completed_and_waiting_task_cancels_at_once` | Kughairi kazi iliyokamilika huiacha `completed`. Kazi inayosubiri ingizo hughairiwa mara moja. |
| `test_different_principal_is_denied_the_handle` | Mpigaji mwingine mwenye kitambulisho sahihi cha kazi hupata "Task not found" kutoka kwa njia zote tatu za kazi. Kazi ya mmiliki bado hukamilika. |
| `test_unknown_and_expired_task_ids_are_invalid_params` | Vitambulisho vya kazi visivyojulikana au vilivyoisha muda wake hurejesha `-32602`, na kazi iliyoisha muda wake hufutwa. |
| `test_committed_trace_proves_a_2026_07_28_tasks_run` | Mfuatano wa mawasiliano uliothibitishwa ulituma 2026-07-28 kwenye kila ombi. Toleo lililopunguzwa au `Mcp-Name` isiyokuwepo hutambuliwa. |
| `test_fresh_capture_matches_the_committed_trace` | Nasa mpya inalingana na mfuatano wa mawasiliano uliothibitishwa. |
| `test_documented_client_resumes_in_new_processes` | `client.py` huendeshwa katika michakato midogo halisi, huchapisha ripoti iliyoonyeshwa awali, na huondoa saraka yake ya hali. |

## Utatuzi wa matatizo

| Dalili | Sababu na suluhisho |
| --- | --- |
| `-32021` "Client did not declare required extension" | Ombi halikutangaza `io.modelcontextprotocol/tasks`. Pitisha `extensions=[TasksClientExtension()]` kwa `Client`. Tamko ni la kila ombi, kwa hivyo kila ombi la kazi lazima lijumuishe. |
| `-32602` "Failed to retrieve task: Task not found" | Kitambulisho si sahihi, kazi ni ya mpigaji mwingine, au seva ilianzishwa kwa `--db` faili tofauti. |
| `-32602` "Failed to retrieve task: Task has expired" | TTL ya dakika 15 ya kazi imepita. Anzisha kazi mpya. |
| HTTP 400 yenye `-32020` | `Mcp-Name` hailingani na `params.taskId`. Tuma miundo ya maombi ya kazi kutoka `client.py`, ambayo huweka kichwa kwa niaba yako. |
| `UnexpectedClaimedResult` | Umeita `session.call_tool` kwenye matokeo ya kazi bila `allow_claimed=True`. Tumia `Client.call_tool`, au pitisha `allow_claimed=True` na ushughulikie kishikio mwenyewe. |
| `test_fresh_capture_matches_the_committed_trace` hushindwa baada ya kusasisha SDK | Ufuatiliaji huhifadhi jina na toleo la mteja wa SDK. Uuzalishe upya kwa kutumia `python -W error wire_trace.py` na ukague tofauti. |

## Kile kinachobadilishwa na hili

Vipimo vya 2025-11-25 vilikuwa na
[zana ya kazi](https://modelcontextprotocol.io/specification/2025-11-25/basic/utilities/tasks)
ya majaribio katika itifaki kuu. Ilitumia `task` kigezo kwenye ombi,
`tasks/result` mbinu ya kuzuia, na `tasks/list`.
[SEP-2663](https://modelcontextprotocol.io/seps/2663-tasks-extension) ilihamisha
kazi hadi kwenye kiendelezi hiki na kubadilisha muundo:

- Seva huamua, kwa kila ombi, ikiwa itarejesha kazi. Mteja hutangaza tu
  kwamba anaweza kushughulikia moja.
- `tasks/get` hurejesha matokeo ya mwisho moja kwa moja, kwa hiyo hakuna `tasks/result`.
- Hakuna `tasks/list`, kwa hiyo mpigaji mmoja hawezi kugundua kazi za mpigaji mwingine
  za kazi.
- Ingizo linalotolewa wakati kazi inaendelea hutumia `inputRequests` na `tasks/update`, maumbo yale yale
  kama maombi ya safari nyingi za kwenda na kurudi.

Kiendelezi hiki hakioani kwenye waya na toleo la majaribio. Usinakili
za zamani za `tasks/result` au `tasks/list` mifano kwenye utekelezaji wa sasa. Seva ya maabara hii hujibu mbinu zote mbili kwa
Utekelezaji huu wa maabara hauoani kwenye waya na toleo la majaribio. Usinakili mifano ya zamani ya `-32601` Haipatikani
.

Maabara hii ni mwendelezo wa vitendo wa aya ya Kazi katika
[vipengele vya itifaki vya kina](../mcp-protocol-features/README.md#logging-and-extensions),
ambayo haijatangazi kwa makusudi uwezo wa Kazi. Kuhusu viendelezi vingine vya Beta, angalia
[Viendelezi vya Beta](../mcp-beta-extensions/README.md).

## Vikwazo

Sehemu hizi hazikujaribiwa. Zichukulie kuwa **HAIJATHIBITISHWA**.

- Lugha nyingine. Suluhisho la Python pekee ndilo limeelezewa hapa.
- OAuth, TLS na wasikilizaji halisi wa mtandao. Majaribio ya HTTP hutumia
  usafirishaji wa ASGI wa ndani ya kumbukumbu na tokeni za onyesho zisizobadilika.
- `notifications/tasks` kupitia `subscriptions/listen`. Seva **MAY** kutuma
  hali ya kazi kwa njia hii, lakini maabara hii hutumia upigaji kura pekee.
- Uwekaji kikomo wa kasi upande wa seva kwa wateja wanaopiga kura mara nyingi zaidi ya
  `pollIntervalMs`.
- Uelekezaji kwa kutumia `Mcp-Name` kwenye seva nyingi.
- Majibu `-32601` kwa `tasks/result` na `tasks/list` yalikaguliwa
  kwa ombi la mkono, si kwa jaribio.

## Asili ya vyanzo

- [Muhtasari wa kiendelezi cha Kazi](https://modelcontextprotocol.io/extensions/tasks/overview)
  na [muhtasari wa viendelezi](https://modelcontextprotocol.io/extensions/overview),
  unaobainisha hatua ya Beta. Hatua zimefafanuliwa na
  [SEP-3392](https://modelcontextprotocol.io/seps/3392-extension-lifecycle).
- Vipimo na schema ya Kazi, vilivyowekwa kwenye `modelcontextprotocol/ext-tasks`
  commit `cc9aaac1047a9440b07486e38f37060bbebeef4c`:
  [`specification/2026-07-28/tasks.md`](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md)
  na
  [`schema/2026-07-28/schema.ts`](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/schema/2026-07-28/schema.ts).
- [SEP-2663: Kiendelezi cha Kazi](https://modelcontextprotocol.io/seps/2663-tasks-extension)
  na [SEP-2133: Viendelezi](https://modelcontextprotocol.io/seps/2133-extensions).
- Kurasa za Core za 2026-07-28:
  [majadiliano ya makubaliano ya kiendelezi](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#extension-negotiation),
  [misimbo ya hitilafu](https://modelcontextprotocol.io/specification/2026-07-28/basic/index),
  na [uthibitishaji wa seva ya Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation).
- `mcp==2.3.0` (wheel iliyosakinishwa): `mcp/server/extension.py` (`MethodBinding`,
  `Extension`, `intercept_tool_call`), `mcp/client/extension.py`
  (`ResultClaim`, `ClientExtension`), `mcp/server/mcpserver/server.py`
  (`require_client_extension`), `mcp/shared/inbound.py` (`Mcp-Name` ushughulikiaji),
  `mcp/server/request_state.py` (`authenticated_principal`)na
  `mcp_types/_types.py` (aina za kazi zinazopatikana katika toleo la 2025-11-25 pekee).

Rudi kwenye [mkondo wa kujifunza wa moduli](../README.md#lessons-and-sample-projects).

[spec-negotiation]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#capability-negotiation
[spec-polymorphic]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#polymorphic-results
[spec-creation]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-creation
[spec-polling]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-polling
[spec-update]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-update-requests
[spec-cancel]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-cancellation
[spec-exec-errors]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-execution-errors
[spec-routing]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#streamable-http-routing-headers
[spec-protocol-errors]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#protocol-errors
[spec-security]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#security-considerations

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->