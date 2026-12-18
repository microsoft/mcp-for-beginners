# Extension na Tasks: magbalik ng task, hindi promise

Tinutukoy ng araling ito ang [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

May ilang tawag sa tool na mas matagal kaysa sa dapat hintayin ng client. Gamit ang extension na Tasks, maaaring sumagot ang server ng
tawag `tools/call` task handle sa halip na
resulta. Itinatabi ng client ang handle na iyon, dinidiskonekta, at nagtatanong muli sa ibang pagkakataon.
Maaari pa rin itong magtanong kahit nag-restart na ito.

Isipin ang task na parang tiket sa baggage counter. Ibinibigay mo ang bag mo at tumatanggap ka ng
tiket sa halip na maghintay sa counter. Maaari kang umalis, bumalik na tiket lang ang dala, at itanong kung handa na ang bag mo.
Gayunman, hindi pinatutunayan ng tiket na sa iyo ang bag, kaya tinitingnan pa rin ng attendant kung sino ka.
Hindi rin pinatutunayan ng tiket na sa iyo ang bag, kaya tinitingnan pa rin ng attendant kung sino ka.

> [!IMPORTANT]
> Opisyal na MCP **extension**, ang Tasks, at hindi ito bahagi ng core protocol. Inililista ito ng
> [pangkalahatang-ideya ng mga extension](https://modelcontextprotocol.io/extensions/overview)
> bilang **Beta**, na papunta sa Core (sinuri noong 2026-12-04; hindi sinasabi sa pahina
> kung kailan ito lilipat sa susunod na yugto). Ginagamit lang ito ng mga client at server kapag napagkasunduan nila ito.
> Walang built-in na implementasyon ng Tasks ang Python SDK 2.3.0.
> Ang tanging mga uri ng task nito ay ang mas lumang mga eksperimental na mula 2025-11-25. Sa lab na ito,
> kami mismo ang nag-iimplement ng wire contract ng extension, gamit ang mga extension hook ng SDK:
> mga `Extension` at `MethodBinding` sa server, at `ClientExtension`
> mga `ResultClaim` sa client.

## Mga layunin sa pagkatuto

- Mag-opt in sa `io.modelcontextprotocol/tasks` bawat request, at ipakitang hindi kailanman gumagamit ng Tasks ang
  server para sa client na hindi nag-opt in.
- Pangasiwaan ang parehong anyo ng resulta mula sa iisang tool: isang agarang `CallToolResult` resulta
  at isang `CreateTaskResult` na may `resultType: "task"`.
- Mag-save ng task handle, mag-restart ng client at server, at i-poll ang parehong
  handle hanggang makumpleto gamit ang `tasks/get`.
- Sundin ang iminungkahing `pollIntervalMs`ng server, at gumamit ng backoff
  na may jitter kapag walang iminumungkahi ang server.
- Sagutin ang kahilingan ng task para sa input habang tumatakbo ito gamit ang `tasks/update`.
- Basahin ang mga terminal na resulta at error, at ituring ang `tasks/cancel` bilang kahilingan
  sa halip na garantiya.
- Tanggihan ang task handle para sa ibang tumatawag.
- Ilapat ang pangkalahatang tuntunin sa pakikipagkasundo sa mga extension mula sa SEP-2133 sa anumang
  extension, hindi lang sa Tasks.

## Mga kailangan muna

Kumpletuhin ang [mga stateless request](../../03-GettingStarted/17-stateless-core/README.md),
[mga request na may maraming round-trip](../../03-GettingStarted/18-multi-round-trip/README.md),
at [mga advanced na feature ng protocol](../mcp-protocol-features/README.md). Ipinapaliwanag ng
aralin tungkol sa maraming round-trip `inputRequests` ang `inputResponses`at
, na muling ginagamit ng Tasks.

| Wika | Runtime | Naka-pin na SDK | Mga tagubilin |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Solusyon sa Python](solution/python/README.md) |

Hindi kailangan ng mga cloud resource o kredensyal ng modelo. Ginagamit ng demo ang
stdio transport. Pinapatakbo rin ng mga test ang server sa Streamable HTTP, sa memorya, kasama ang dalawang demo caller. Maglaan ng mga 60 hanggang 75 minuto.
Maglaan ng mga 60 hanggang 75 minuto.

## Alamin kung kailan gagamit ng task

May ilang feature ng MCP na tumatalakay sa tanong na “matatagalan ito.” Iba-iba ang
tanong na sinasagot ng mga ito.

| Mekanismo | Tanong na sinasagot nito | Gaano ito katagal |
| --- | --- | --- |
| Mga notification ng progreso | “Kumusta na ang takbo ng request na ito?” | Habang bukas lang ang response stream ng request. Tingnan ang [mga advanced na feature ng protocol](../mcp-protocol-features/README.md#progress-and-cancellation). |
| Mga subscription | “Sabihan mo ako kapag nagbago ang catalog.” | Habang bukas lang ang `subscriptions/listen` stream. Tingnan ang [mga subscription](../../03-GettingStarted/19-subscriptions/README.md). |
| Mga task | “Magtatanong ulit ako sa ibang pagkakataon.” | Pinananatili ng server ang estado ng task, kaya nagpapatuloy ito kahit madiskonekta, hanggang matapos ang TTL nito. |
| Idempotency key o operation key | “Nagawa mo na ba ito?” | Hangga't iniimbak ito ng application mo. Desisyon ito sa disenyo ng application, hindi feature ng MCP. |

Pinipigilan ng idempotency key na maulit ang side effect kapag inulit ang isang tawag. Ang job
ID na ibinabalik ng tool bilang text ay content lang sa isang ordinaryong resulta. Sa parehong
kaso, hindi makakapag-poll ng kinalabasan ang generic na MCP client, at hindi kailanman
nagbabalik ng `resultType: "task"`. Sa Tasks, itinatakda mismo ng protocol ang
handle, paraan ng pag-poll, palitan ng input, at mga terminal state, kaya
masusubaybayan ng anumang client na sumusuporta sa extension ang task.

## Makipagkasundo sa isang extension

Pare-pareho ang mga tuntunin ng mga extension, anuman ang gamitin mo. Sinasabi ng
[pahina tungkol sa versioning](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#extension-negotiation)
:

- Dapat **MUST** sumunod ang mga identifier ng extension sa mga tuntunin sa pagpapangalan ng `_meta` key, na may
  kinakailangang prefix. Hindi wasto ang identifier na gaya ng `tasks` kung nag-iisa ito.
- Kung sinusuportahan ng isang panig ang extension pero hindi ng kabila, dapat
  ang panig na sumusuporta rito ay **MUST** bumalik sa gawi ng core protocol o tanggihan ang
  request gamit ang naaangkop na error.
- Dapat **SHOULD** idokumento ng mga extension ang inaasahang gawi bilang fallback.

[SEP-2133](https://modelcontextprotocol.io/seps/2133-extensions) ay nagdaragdag ng tuntuning
ang vendor prefix **SHOULD** ay dapat baligtad na domain name, gaya ng
`io.modelcontextprotocol` o `com.example`. Ginagamit ng mga opisyal na extension ang
`io.modelcontextprotocol` prefix.

Sa 2026-07-28, walang handshake, kaya nagaganap ang pakikipagkasundo sa bawat request.
Idinedeklara ng client ang extension sa `_meta`:

```json
"_meta": {
  "io.modelcontextprotocol/protocolVersion": "2026-07-28",
  "io.modelcontextprotocol/clientCapabilities": {
    "extensions": { "io.modelcontextprotocol/tasks": {} }
  }
}
```

Ina-advertise ng server ang parehong identifier sa ilalim ng `capabilities.extensions` sa
resulta `server/discover` nito. Ang halagang `{}` ay nangangahulugang “sinusuportahan, walang setting.”

Ganito inilalarawan ng lab na ito ang fallback:

| Hindi idinedeklara ng client ang Tasks at tumatawag ito sa... | Ang server... | Bakit |
| --- | --- | --- |
| `generate_report` | Pinapatakbo ang ulat nang sabay-sabay at nagbabalik ng ordinaryo at kumpletong resulta. | Gumagana ang pagbabalik sa core behavior, kaya maayos na nakakabawi ang server. |
| `generate_report` kasama ang `require_approval: true` | Nagbabalik ng error `-32021` kasama ang `data.requiredCapabilities.extensions`. | nangangailangan ng task ang pag-apruba habang tumatakbo, kaya dapat tanggihan ng server ang request. |
| `tasks/get`, `tasks/update`, o `tasks/cancel` | Nagbabalik ng error `-32021`. | Inaatas ito ng espesipikasyon ng Tasks para sa mga client na hindi nagdeklara ng extension. |

Ipinapatupad din ng SDK ang tuntunin tungkol sa prefix. Ang pagtukoy sa isang `Extension` subclass na
may identifier na walang prefix ay magdudulot ng `TypeError` sa sandaling basahin ng Python ang
class.

## Paano gumagana ang task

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

Palaging nasa isa sa limang estado ang isang task.

| Status | Terminal | Ano ang `tasks/get` kasama |
| --- | --- | --- |
| `working` | Hindi | `pollIntervalMs` kapag nagmungkahi nito ang server |
| `input_required` | Hindi | `inputRequests`, na naglalaman ng lahat ng natitirang request |
| `completed` | Oo | `result`, ang resulta ng orihinal na request, kahit mayroon itong `isError: true` |
| `failed` | Oo | `error`, ang JSON-RPC error na nagtapos sa task |
| `cancelled` | Oo | Walang karagdagang laman |

## Patakbuhin ang lab

I-set up ang [solusyon sa Python](solution/python/README.md), pagkatapos ay patakbuhin ito mula sa
`solution/python`:

```powershell
python -W error client.py
```

Nagsisimula ang client ng tatlong magkakahiwalay na proseso ng server sa pamamagitan ng stdio. Iisang SQLite file ang ginagamit ng tatlo.
Makakakita ka ng output na gaya nito:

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

| Output | Ipinapakita nito |
| --- | --- |
| `protocolVersion` | Gumamit ang client at server ng 2026-07-28. |
| `withoutExtension` | Nang hindi nag-opt in, nagbalik ng ordinaryong resulta ang parehong tool. Walang ginawang task. |
| `approvalWithoutExtension` | Tinanggihan ang tawag na hindi matatapos nang walang task gamit ang `-32021`. |
| `handle` | Pagkatapos mag-opt in, nagbalik ang server ng task handle. Inimbak ito ng client at diniskonekta. |
| `input requested` | Nag-poll sa naka-save na handle ang bagong client na kumokonekta sa bagong proseso ng server, at nalaman nitong kailangan ng task ng pag-apruba. |
| `resumed` | Matapos ang pag-apruba, natapos ang task at nagbalik ng parehong teksto ng ulat. |

### Basahin ang wire trace

Naka-save sa ang isang run sa Streamable HTTP
[`fixtures/wire-trace-2026-07-28.json`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/fixtures/wire-trace-2026-07-28.json).
Nagpapakita ito ng walong palitan: `server/discover`, ang `tools/call` na nagbabalik ng
task, apat na `tasks/get` poll, isang `tasks/update`, at ang panghuling `tasks/get`.
Taglay ng bawat request ang `io.modelcontextprotocol/protocolVersion: 2026-07-28`
sa `_meta`. Pinapalitan ang mga Task ID ng `<taskId>`. Narito ang poll na nakatuklas na
naghihintay ng input ang task:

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

Hindi kasama sa siping ito ang ilang field, gaya ng `createdAt`, `ttlMs`, ang
elicitation `requestedSchema`nito, at ang server `_meta`nito. Pansinin na ang
`tasks/get` resulta ay gumagamit ng `resultType: "complete"`. Ang `CreateTaskResult`
mula sa `tools/call` ay gumagamit ng `"task"`.

Para tingnan ang naka-commit na trace, patakbuhin ang `python -W error wire_trace.py --check`
mula sa `solution/python`.

## Alamin ang mga tuntunin

Nagmula ang mga tuntuning ito sa
[espesipikasyon ng Tasks](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md)
maliban kung iba ang sinasabi sa talahanayan. Eksaktong katulad ng sa espesipikasyon ang mga keyword.

| Tuntunin | Keyword | Kung saan ito makikita sa lab | Pinagmulan |
| --- | --- | --- | --- |
| Nagbabalik ang server ng `CreateTaskResult` sa client na hindi nagsama ng extension sa request na iyon | **MUST NOT** | `intercept_tool_call` sinusuri muna ang mga idineklarang extension sa request. | [Pakikipagkasundo sa capability][spec-negotiation] |
| Nagbabalik ang server ng `CreateTaskResult` ayon sa sariling pagpapasya nito, sa bawat request | **MAY** | `word_count` palaging sumasagot agad. `generate_report` nagbabalik ng task. | [Pakikipagkasundo sa capability][spec-negotiation] |
| Handa ang client na nagdeklara ng extension na pangasiwaan ang alinman sa `CallToolResult` o `CreateTaskResult` | **MUST** | `TasksClientExtension` nag-aangking `resultType: "task"`. | [Pakikipagkasundo sa capability][spec-negotiation] |
| Nagbabalik ng `-32021` at tinutukoy ang extension ang server na hindi makapaglilingkod sa client na hindi nagdeklara nito nang walang task | **MUST** | `require_approval` nang walang opt-in | [Pakikipagkasundo sa capability][spec-negotiation] |
| `resultType` ay `"task"` nasa `CreateTaskResult` at hindi kailanman sa ibang resulta | **MUST**, **MUST NOT** | Gumagamit ang mga handle ng `"task"`. `tasks/*` gumagamit ang mga resulta ng `"complete"`. | [Mga polymorphic na resulta][spec-polymorphic] |
| Nagbabalik ang server ng `CreateTaskResult` pagkatapos lang malikha nang matibay ang task | **MUST NOT** | Nagko-commit ang SQLite insert bago ibalik ang handle. | [Paglikha ng task][spec-creation] |
| Iginagalang ng mga client ang `pollIntervalMs`, na maaaring magbago habang tumatakbo ang task | **SHOULD**, **MAY** | `TaskClient.wait` ginagamit ang pinakabagong agwat: 250 ms habang gumagana, 1000 ms habang naghihintay ng input. | [Pag-poll sa task][spec-polling] |
| Iniimbak ng mga client ang mga task ID para makapagpatuloy ang pag-poll pagkatapos mag-restart | **SHOULD** | `save_handle` at `load_handle` | [Pag-poll sa task][spec-polling] |
| Para sa `input_required`, `inputRequests` nilalaman nito ang lahat ng natitirang request | **MUST** | `tasks/get` nagbabalik ng `approval-1` hanggang masagot ito. | [Pag-poll sa task][spec-polling] |
| Itinuturing ng mga client ang bawat `inputRequests` entry na kapareho ng katumbas na standalone request | **MUST** | Ang default na patakaran sa pagsagot na `decline_all`ay tumatanggi sa anumang hindi nasuri ng isang tao. | [Mga request sa pag-update ng task][spec-update] |
| Bawat `inputRequests` key ay natatangi sa buong buhay ng task | **MUST** | `approval-1` ay inilalabas nang isang beses. Isang beses sinasagot ng client ang bawat key. | [Mga request sa pag-update ng task][spec-update] |
| Kinikilala ng server `tasks/update` sa pamamagitan ng walang lamang resulta, at hindi pinapansin ang mga key na hindi nakabinbin | **MUST**, **SHOULD** | Kinikilala ang mga hindi kilala at paulit-ulit na key, ngunit wala itong epekto. | [Mga kahilingan sa pag-update ng task][spec-update] |
| Gumagamit ang pagkansela ng `tasks/cancel`, hindi kailanman ng `notifications/cancelled` | **MUST NOT** | `TaskClient.cancel` | [Pagkansela ng task][spec-cancel] |
| Pagkatapos ng pagkilala sa pagkansela, maaaring manatili ang status sa `working` at maaaring magtapos sa estadong iba sa `cancelled` | **MAY** | Humihinto ang tumatakbong task sa susunod nitong hakbang. Nananatili ang nakumpletong task sa `completed`. | [Pagkansela ng task][spec-cancel] |
| `failed` ay hindi kailanman ginagamit para sa resulta ng tool na may `isError: true`. Kasama sa nabigong task ang `error`, at dapat kasama ang `statusMessage` | **MUST NOT**, **MUST**, **SHOULD** | Ang pagtanggi sa pag-apruba ay `completed` na may `isError`. Ang pagkabigo ng renderer ay `failed` na may `-32603`. | [Mga error sa pagpapatupad ng task][spec-exec-errors] |
| Sa Streamable HTTP, itinatakda ng kliyente ang `Mcp-Name` sa `params.taskId` para sa `tasks/get`, `tasks/update`, at `tasks/cancel` | **MUST** | Itinatakda ng mga modelo ng kahilingan ang `name_param = "taskId"`, kaya pinupunan ng SDK ang header. | [Mga header ng pagruruta][spec-routing] |
| Ang di-wasto o hindi kilalang `taskId` ay nagbabalik ng `-32602` | **MUST** para sa `tasks/get`, **SHOULD** para sa pag-update at pagkansela | Ibinabalik ng tatlong pamamaraang ito ang `-32602` "Failed to retrieve task: Task not found". | [Mga error sa protocol][spec-protocol-errors] |
| Ang kliyenteng hindi nagdedeklara at nagpapadala ng `tasks/get`, `tasks/update`, o `tasks/cancel` ay nakatatanggap ng `-32021` | **MUST** | `_load` tinatawag ang `require_client_extension`. | [Mga error sa protocol][spec-protocol-errors] |
| May sapat na entropy ang mga task ID kaya hindi mahuhulaan ng ikatlong partido ang mga ito | **MUST** | `secrets.token_urlsafe(32)` | [Mga pagsasaalang-alang sa seguridad][spec-security] |
| Nagpapatotoo at nagpapahintulot ang server sa bawat kahilingan sa task | **MUST** | Iniimbak ang bawat task kasama ng may-ari nito at nilo-load lamang para sa may-ari na iyon. | [Mga pagsasaalang-alang sa seguridad][spec-security] |
| Pagkatapos ng TTL, maaaring markahan ng server ang isang task bilang `failed` at burahin ito | **MAY** | Binubura ng lab ang nag-expire na task at ibinabalik ang `-32602` "Task has expired". | [Pag-poll sa task][spec-polling] |
| Sa HTTP, tinatanggihan ng server ang isang `Mcp-Name` header na hindi tugma sa body, gamit ang HTTP 400 at `-32020` | **MUST** (core) | `check_routing_header` | [Pagpapatunay ng Streamable HTTP server](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) |

### Pagsasagawa sa lab na ito

Hindi kinakailangan ng espesipikasyon ang mga pagpiling ito. Mga kasanayan ito sa pag-iinhinyero na
nagpapaligtas sa lab o nagpapadaling sundan dito.

- **Parehong error para sa task ng ibang tumatawag.** Iniaatas ng espesipikasyon ang isang
  pagsusuri ng pahintulot sa bawat kahilingan sa task, ngunit hindi nito tinutukoy ang error para sa
  maling tumatawag. Ibinabalik ng lab ang kaparehong `-32602` error na "Task not found" gaya ng
  para sa nawawalang task, kaya hindi malalaman ng tumatawag kung umiiral
  ang task ng ibang tao.
- **Pag-backoff na may jitter.** Kapag nagmumungkahi ang server ng pagitan, ang kliyente ay
  naghihintay nang ganoon katagal, kasama ang hanggang 10% na random na jitter, na nagpapalaganap sa mga kahilingan ng maraming
  kliyente. Kung walang mungkahi, nagba-backoff ito mula 1 segundo hanggang 30
  segundo.
- **`Mcp-Name` pagpapatunay para sa `tasks/*`.** Inililista ng talahanayan ng core header ang
  `Mcp-Name` lamang para sa `tools/call`, `resources/read`, at `prompts/get`, at
  ang mga paraang iyon lamang ang sinusuri ng SDK. Dahil inaatasan ng espesipikasyon ng Tasks ang mga kliyente na
  magpadala ng `Mcp-Name` para sa pagruruta, inilalapat ng lab ang tuntunin ng Server Validation ng core
  sa `tasks/*` rin, upang hindi magkasalungat ang router at server tungkol sa
  kung aling task ang tinutukoy ng isang kahilingan.
- **Isang tamad na worker.** Umuusad ng isang hakbang ang ginayang ulat tuwing nilo-load ang
  task, batay sa orasan. Dahil dito, nagiging tiyak ang mga resulta ng mga pagsubok.
  Sa totoong server, tumatakbo ang gawain sa background o sa isang queue.
- **Imbakan ng SQLite.** Sapat na ang SQLite para patunayang nananatili ang task kahit matapos ang
  pag-restart. Kailangan ng deployment na may maraming server instance ng pinagsasaluhang imbakan,
  o pagruruta batay sa `Mcp-Name` patungo sa instance na may hawak ng task.
- **Isang lokal na principal sa stdio.** Walang pagpapatotoo ang Stdio, kaya pag-aari ng lokal na user ang bawat
  stdio task. Sa HTTP, pag-aari ng napatotohanang tumatawag ang mga task.
  Mga nakapirming demo token
- **Tinatanggap ng mga HTTP test ang.** at `alice-token` . Pinapatunayan ng totoong server ang mga token na
  `bob-token`ibinibigay ng authorization server.
  Hindi patunay ang isang task ID na pinahihintulutang makita ng tumatawag ang task. Pinahihintulutan ng espesipikasyon

> [!WARNING]
> ang server na ituring ang mga task ID bilang bearer token para sa sarili nitong nakaimbak na state, ngunit
> hinihingi pa rin nito ang pagsusuri ng pagpapatotoo at pahintulot sa bawat kahilingan sa task.
> Itali ang bawat task sa tumawag na lumikha nito.
> Unawain ang server

## nagtatakda ng isang klase ng extension.

[`server.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/server.py) tumatakbo bago ang karaniwang paghawak ng SDK sa tool, kaya maaari nitong
`intercept_tool_call` piliin ang anyo ng resulta:
nagrerehistro ng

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

`methods()` , at `tasks/get`, `tasks/update`bilang `tasks/cancel` mga object na inihahatid ng SDK para lamang sa bersiyon ng protocol na
`MethodBinding` 2026-07-28. Nilo-load ng bawat pamamaraan ng task ang task sa ganitong pagkakasunod-sunod:
Tiyaking ang

1. ay tumutugma sa `Mcp-Name` sa HTTP. `params.taskId` Tiyaking idineklara ng kahilingang ito ang extension.
2. I-load lamang ang task para sa tumatawag na may-ari nito.
3. Burahin ang task at magbalik ng error kung lumampas na ito sa TTL.
4. Isulong ang ginayang gawain batay sa kasalukuyang oras.
5. itinatala lamang ang layunin. Humihinto ang tumatakbong task sa susunod nitong

`tasks/cancel` hangganan ng hakbang. Walang isinasagawang gawain ang task na naghihintay ng input, kaya agad itong
kinakansela. Nananatili sa terminal state nito ang task na natapos na.
Hindi ipinapatupad ng lab ang

o `tasks/result` . Bahagi ang mga ito ng `tasks/list`mas lumang eksperimental na Tasks API at wala sa extension.
Unawain ang kliyente

## nagbibigay sa iyo ng dalawang paraan para gumamit ng task.

[`client.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/client.py) Transparent

- **idine-deklara ang extension at hinihiling ang.** `TasksClientExtension` mga resulta gamit ang
  pagkatapos ay nagpo-poll para sa iyo ng task `resultType: "task"`. `Client.call_tool` at ibinabalik ang panghuling
  , kaya magkapareho ang hitsura ng code mo `CallToolResult`sa tawag na hindi gumamit ng task.
  Tahasang
- **ibinabalik ang hilaw na.** `session.call_tool(..., allow_claimed=True)` handle. I-save ito, at ipasa ito sa ibang pagkakataon sa
  , na nagpo-poll, sumasagot sa `TaskClient.wait`bawat kahilingan ng input nang isang beses, at nagbabalik ng terminal state.
  ginagawang katumbas ng terminal task ang ibabalik ng

```python
handle = await first.session.call_tool("generate_report", arguments, allow_claimed=True)
save_handle(handle_file, handle)
# ...later, in a new process...
saved = load_handle(handle_file)
state = await TaskClient(second.session, answer=approve_and_show).wait(saved)
```

`final_result` . Magtataas ito ng `tools/call` para sa
at `MCPError` para sa `failed` Awtomatikong inaaprubahan ng demo ang kahilingan ng input upang tumakbo ito nang wala `TaskCancelledError` ka. Sa totoong host, ipakita ang elicitation sa isang tao, gaya ng gagawin mo sa
`cancelled`.

> [!NOTE]
> tuwirang
> kahilingan. Hindi mas pinagkakatiwalaang channel ang isang task.
> Tiyakin ang gawi `elicitation/create` Mula sa

## , patakbuhin ang 21 test sa

Sinusuri rin ng karamihan sa mga test ang negatibong kaso, kaya mabibigo ang mga ito sa tamang dahilan kapag [`solution/python`](solution/python/README.md)nagkaproblema ang gawi.
`test_tasks.py`:

```powershell
python -W error -m unittest -v test_tasks
```

Test
Ang pinatutunayan nito

| Kung walang opt-in, kumpleto ang resultang ibinabalik ng tawag at nananatiling walang laman ang task store. Lumilikha ng isang task ang kaparehong tawag kapag may opt-in. | , at |
| --- | --- |
| `test_without_opt_in_same_call_returns_complete_result_and_creates_no_task` | mula sa kliyenteng hindi nagdeklara ay nagbabalik ng |
| `test_tasks_methods_without_negotiation_are_rejected_with_32021` | `tasks/get`, `tasks/update`at binabanggit ang extension. Walang epekto ang tinanggihang pagkansela. `tasks/cancel` Tinatanggihan ang tawag na hindi maaaring tumakbo nang walang task, at walang nalilikhang task. `-32021` inaanunsyo ang extension sa 2026-07-28. Tinatanggihan ang identifier na walang prefix. |
| `test_call_that_needs_a_task_is_rejected_with_32021_without_opt_in` | Nakakakuha ng agarang resulta ang kliyenteng nag-opt in mula sa |
| `test_server_advertises_tasks_and_identifiers_need_a_vendor_prefix` | `server/discover` at ng task mula sa |
| `test_opted_in_client_gets_immediate_result_for_fast_tool_and_task_for_long_tool` | . Nagbabalik ng error sa tool ang mga di-wastong argumento, hindi ng task. `word_count` ibinabalik ang panghuling resulta ng isang task. `generate_report`Ipinagpapatuloy ng bagong server at bagong kliyente sa iisang SQLite file ang naka-save na handle hanggang makumpleto. Walang may-ari ang naka-save na handle. Ibinabalik ng walang lamang store ang "Task not found". |
| `test_call_tool_resolves_a_task_transparently` | `Client.call_tool` Kapag naka-off ang jitter at gumagamit ng pekeng orasan, eksaktong hinihintay ng kliyente ang mga iminungkahing pagitan |
| `test_task_survives_client_and_server_restart` | 250 ms, pagkatapos ay 1000 ms habang naghihintay ng input |
| `test_poll_loop_honours_suggested_interval_and_sends_task_id_in_mcp_name` | . Bawat (kahilingan ay naglalaman ng task ID nito sa)Gawi: oras lamang ang idinadagdag ng jitter at hindi ito lalampas sa 10%. Kung walang mungkahi, dumodoble ang pagkaantala hanggang 30 segundo. `tasks/*` Ang mali o nawawalang `Mcp-Name`. |
| `test_poll_delay_adds_bounded_jitter_and_backs_off_without_a_suggestion` | ay nagbabalik ng HTTP 400 at |
| `test_tasks_request_with_wrong_mcp_name_is_rejected_with_32020` | . Ipadala ang mga modelo ng kahilingan sa task mula sa `Mcp-Name` , na siyang nagtatakda ng header para sa iyo. `-32020`sumasagot sa |
| `test_tasks_update_supplies_requested_input_and_task_resumes` | `tasks/update` , at nagpapatuloy at nagtatapos ang task. Hindi pinapansin ang mga hindi kilala at paulit-ulit na key. `approval-1`Nagtatapos ang tinanggihang pag-apruba bilang |
| `test_declined_input_completes_with_tool_error_not_failed` | na may `completed` , hindi bilang `isError: true`Naglalaman ng resulta ng tool ang nakumpletong task. Wala pang resulta ang tumatakbong task. `failed`. |
| `test_completed_task_carries_the_tool_result` | Naglalaman ang nabigong task ng |
| `test_failed_task_carries_the_json_rpc_error` | at mensahe ng status. `-32603` nagtataas nito. `final_result` Pagkatapos ng pagkilala sa pagkansela, nasa |
| `test_cancel_is_intent_and_task_stops_at_next_step` | pa rin ang task. Nagiging `working`lamang ito pagkatapos ng susunod nitong hakbang. `cancelled` Kapag kinansela ang natapos nang task, nananatili itong |
| `test_cancel_after_completion_keeps_completed_and_waiting_task_cancels_at_once` | . Agad na kinakansela ang task na naghihintay ng input. `completed`Nakakakuha ang ibang tumatawag na may tamang task ID ng "Task not found" mula sa lahat ng tatlong pamamaraan ng task. Matagumpay pa ring nakukumpleto ang task ng may-ari. |
| `test_different_principal_is_denied_the_handle` | Ibinabalik ng mga hindi kilala at nag-expire na task ID ang |
| `test_unknown_and_expired_task_ids_are_invalid_params` | , at binubura ang nag-expire na task. `-32602`Ipinadala ng nakatalang trace ang 2026-07-28 sa bawat kahilingan. Natutukoy ang mas lumang bersiyon o nawawalang |
| `test_committed_trace_proves_a_2026_07_28_tasks_run` | . `Mcp-Name` Tumutugma ang bagong kuha sa nakatalang trace. |
| `test_fresh_capture_matches_the_committed_trace` | tumatakbo sa mga totoong subprocess, ipinapakita ang ulat na ipinakita kanina, at inaalis ang direktoryo ng state nito. |
| `test_documented_client_resumes_in_new_processes` | `client.py` Pag-troubleshoot |

## Sintomas

| Sanhi at solusyon | "Client did not declare required extension" |
| --- | --- |
| `-32021` Hindi idineklara ng kahilingan ang | . Ipasa ang `io.modelcontextprotocol/tasks`sa `extensions=[TasksClientExtension()]` . Bawat kahilingan ay hiwalay na kailangang magdeklara, kaya dapat itong isama sa bawat kahilingan sa task. `Client`"Failed to retrieve task: Task not found" |
| `-32602` Mali ang ID, pag-aari ng ibang tumatawag ang task, o ibang | file ang ginamit sa pagsisimula ng server. `--db` "Failed to retrieve task: Task has expired" |
| `-32602` Lumipas na ang 15 minutong TTL ng task. Magsimula ng bagong task. | HTTP 400 dahil ang |
| ay hindi tugma sa `-32020` | `Mcp-Name` . Ipadala ang mga modelo ng kahilingan sa task mula sa `params.taskId`, na awtomatikong nagtatakda ng header para sa iyo. `client.py`Tinawag mo ang |
| `UnexpectedClaimedResult` | sa resulta ng task nang walang `session.call_tool` . Gamitin ang `allow_claimed=True`, o ipasa ang `Client.call_tool`at ikaw mismo ang humawak sa handle. `allow_claimed=True` at ikaw mismo ang humawak sa handle. |
| `test_fresh_capture_matches_the_committed_trace` nabibigo pagkatapos mag-upgrade ng SDK | Itinatala ng trace ang pangalan at bersyon ng client ng SDK. Buuin itong muli gamit ang `python -W error wire_trace.py` at suriin ang diff. |

## Ano ang pinapalitan nito

Ang espesipikasyon noong 2025-11-25 ay may eksperimental na
[utility na tasks](https://modelcontextprotocol.io/specification/2025-11-25/basic/utilities/tasks)
sa core protocol. Gumamit ito ng `task` parameter sa request, isang blocking
`tasks/result` method, at `tasks/list`.
[SEP-2663](https://modelcontextprotocol.io/seps/2663-tasks-extension) inilipat ang
tasks papunta sa extension na ito at binago ang disenyo:

- Ang server ang nagpapasya, sa bawat request, kung magbabalik ng task. Ipinapahayag lamang ng client
  na kaya nitong humawak ng isa.
- `tasks/get` ibinabalik ang pinal na resulta nang inline, kaya walang `tasks/result`.
- Walang `tasks/list`, kaya hindi matutuklasan ng isang caller ang
  tasks ng iba.
- Gumagamit ang input habang tumatakbo ng `inputRequests` at `tasks/update`, na kapareho ng mga hugis
  para sa mga multi-round-trip request.

Hindi wire-compatible ang extension sa eksperimental na bersyon. Huwag
kopyahin ang mas lumang `tasks/result` o `tasks/list` mga halimbawa papunta sa kasalukuyang
implementasyon. Sumasagot ang server ng lab na ito sa parehong method gamit ang `-32601` Method
not found.

Ang lab na ito ang praktikal na kasunod ng talata tungkol sa Tasks sa
[mga advanced na feature ng protocol](../mcp-protocol-features/README.md#logging-and-extensions),
na sadyang hindi nag-aanunsyo ng Tasks. Para sa iba pang Beta extension, tingnan ang
[Mga Beta extension](../mcp-beta-extensions/README.md).

## Mga Limitasyon

Hindi nasubukan ang mga bahaging ito. Ituring ang mga ito bilang **HINDI NAPATUNAYAN**.

- Iba pang mga wika. Ang solusyon sa Python lamang ang nakadokumento rito.
- Tunay na OAuth, TLS, at mga network listener. Gumagamit ang mga HTTP test ng in-memory na
  ASGI transport at mga nakapirming demo token.
- `notifications/tasks` sa `subscriptions/listen`. Ang isang server **MAY** magpadala ng
  status ng task sa ganitong paraan, pero nagpa-poll lamang ang lab na ito.
- Paglilimita sa rate sa panig ng server para sa mga client na mas mabilis mag-poll kaysa sa
  `pollIntervalMs`.
- Pag-route batay sa `Mcp-Name` sa ilang instance ng server.
- Ang mga `-32601` tugon para sa `tasks/result` at `tasks/list` ay sinuri
  gamit ang manu-manong request, hindi sa pamamagitan ng test.

## Pinagmulan ng mga source

- [Pangkalahatang-ideya ng Tasks extension](https://modelcontextprotocol.io/extensions/tasks/overview)
  at [pangkalahatang-ideya ng mga extension](https://modelcontextprotocol.io/extensions/overview),
  na nagtatakda ng yugtong Beta. Tinutukoy ang mga yugto sa
  [SEP-3392](https://modelcontextprotocol.io/seps/3392-extension-lifecycle).
- espesipikasyon at schema ng Tasks, na naka-pin sa `modelcontextprotocol/ext-tasks`
  commit `cc9aaac1047a9440b07486e38f37060bbebeef4c`:
  [`specification/2026-07-28/tasks.md`](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md)
  at
  [`schema/2026-07-28/schema.ts`](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/schema/2026-07-28/schema.ts).
- [SEP-2663: Tasks extension](https://modelcontextprotocol.io/seps/2663-tasks-extension)
  at [SEP-2133: Extensions](https://modelcontextprotocol.io/seps/2133-extensions).
- Mga pahina ng Core noong 2026-07-28:
  [pakikipag-ayos ng extension](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#extension-negotiation),
  [mga error code](https://modelcontextprotocol.io/specification/2026-07-28/basic/index),
  at [pagpapatunay sa Streamable HTTP server](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation).
- `mcp==2.3.0` (naka-install na wheel): `mcp/server/extension.py` (`MethodBinding`,
  `Extension`, `intercept_tool_call`), `mcp/client/extension.py`
  (`ResultClaim`, `ClientExtension`), `mcp/server/mcpserver/server.py`
  (`require_client_extension`), `mcp/shared/inbound.py` (`Mcp-Name` pangangasiwa),
  `mcp/server/request_state.py` (`authenticated_principal`)at
  `mcp_types/_types.py` (mga uri ng task na para lamang sa 2025-11-25).

Bumalik sa [landas ng pagkatuto sa module](../README.md#lessons-and-sample-projects).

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
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->