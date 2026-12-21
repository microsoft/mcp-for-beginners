# Mga ligtas na muling pagsubok para sa mga MCP tool: Isang pattern ng reliability sidecar

Hindi nangangahulugang wala ang aksyon dahil walang natanggap na tugon. Maaaring gumawa ng ticket ang isang support-ticket tool
na gumawa ng ticket `T-0001` at pagkatapos ay mawalan ng koneksyon bago makita ng kliyente
ang resulta. Kung basta na lang susubok muli ang kliyente, maaari itong gumawa ng `T-0002`.

Ipinapakita ng araling ito kung paano tukuyin ang hindi tiyak na kinalabasang iyon, panatilihin ang iisang matatag na
pagkakakilanlan para sa nilalayong aksyon, at tingnan ang sistema ng ticket bago muling
sumubok. Gumagana nang lokal ang kalakip na pagsasanay sa Python gamit ang karaniwang library
at SQLite.

> Para sa araling ito ang [detalye ng MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Antas:** Katamtaman. **Oras:** 60–120 minuto, hindi kasama ang paghahanda at mga download.
Sinusundan ng opsyonal na sangay na ito ang [mga pinakamahusay na kasanayan sa pag-develop ng MCP](../README.md);
kumpletuhin muna ang paghahanap sa dokumento. Dapat ay komportable ka sa pagbabasa ng Python,
pagpapatakbo ng mga command, at pagkilala sa mga MCP tool at JSON object. Hindi kailangan ng cloud account
o API key ng modelo.

## Mga layunin sa pagkatuto

Pagkatapos ng araling ito, magagawa mong:

- Ipaliwanag kung bakit hindi pinatutunayan ng nawalang tugon na nabigo ang isang write.
- Ihiwalay ang operation key sa request, task, o ticket ID.
- Gamitin ang mga ibinigay na test para ihambing ang basta na lang muling pagsubok sa pagsubok na may mga pananggalang.
- Magpasya kung kailan dapat itugma ang resulta at kung kailan dapat huminto sa halip na muling sumubok.
- Ihiwalay ang pagbawi sa protocol para sa mga task, subscription, at pag-usad mula sa
  sarili mong pagbawi sa sidecar.

## Bakit nangangahulugan ang timeout na “hindi alam ang kinalabasan”

Ipagpalagay na tinawag ng kliyente ang `create_support_ticket` gamit ang operation key na
`op-login-ticket-0001`. Ang operation key ay isang matatag na identifier para sa iisang
nilalayong aksyon, na muling ginagamit kung kailangang subukang muli ang aksyong iyon:

```mermaid
sequenceDiagram
    participant Client
    participant Tool as MCP tool
    participant Store as Operation store
    participant Tickets as Ticket system

    Client->>Tool: Create (op-login-ticket-0001)
    Tool->>Store: Claim key
    Store-->>Tool: Claimed
    Tool->>Tickets: Create ticket
    Tickets-->>Tool: Committed T-0001
    Tool--xClient: Reply lost
    Client->>Tool: Retry same key
    Tool->>Store: Read claim
    Tool->>Tickets: Find by key
    Tickets-->>Tool: Found T-0001
    Tool->>Store: Save verified result
    Tool-->>Client: Return T-0001
```

Nabigo ang koneksyon matapos maitala ang ticket ngunit bago dumating ang resulta.
Ang alam lang ng kliyente ay nawawala ang tugon. Hindi nito alam kung nawawala ang
ticket. Dahil sa muling paggamit ng operation key, mahahanap at maibabalik ng tool
`T-0001` sa halip na gumawa ng `T-0002`.

## Ang ginagawa ng reliability sidecar

Ang reliability sidecar ay application code na nagpapanatili ng estado ng pagbawi sa paligid ng isang
tool. Maaari itong maging library, middleware, serbisyong gumagamit ng database, o bahagi lang
ng implementasyon ng tool. Hindi ito kailangang hiwalay na proseso,
at hindi ito tampok ng MCP protocol.

May apat na gawain ang sidecar:

1. i-save ang nilalayong aksyon bago tawagin ang panlabas na sistema;
2. payagan lang ang isang worker na angkinin ang aksyong iyon;
3. magpanatili ng sapat na estado para makabawi pagkatapos ng pag-crash; at
4. tingnan ang panlabas na sistema kapag hindi tiyak ang kinalabasan.

Sa MCP `2026-07-28`, walang session sa antas ng protocol ang MCP, kaya ordinaryong argumento ng tool ang operation key
na sinusuportahan ng matibay na estado ng application. Gumagana rin ang parehong pattern sa mga naunang
bersyon ng MCP.
Apat na ID na magkakaiba ang tungkulin

## Magkaugnay ang mga identifier na ito, pero hindi maaaring ipagpalit-palit:

Identifier

| Ano ang tinutukoy nito | Nananatili ba ito sa muling pagsubok? | JSON-RPC ID |
| --- | --- | --- |
| Isang request at tugon | Hindi; gumamit ng bagong request ID | MCP Task ID |
| Isang matagal na task | Oo; panatilihin ito para sa polling | Operation key |
| Isang nilalayong aksyon | Oo; gamitin itong muli para sa aksyong iyon | Ticket ID |
| Ang nakaimbak na resulta | Oo; ibalik ito pagkatapos ng beripikasyon | Tumutulong sa pagsubaybay sa request ang mga notification sa pag-usad at konteksto ng trace. |

Humihiling ang pagkansela na ihinto ang gawain. Wala sa mga ito ang pumipigil sa paggawa ng duplicate na ticket.
Buuin ang pananggalang

## Gumawa ng operation key bago ang unang tawag sa tool at i-save ito kasama ng

workflow. Gamitin ang parehong key sa bawat pagtatangkang gumawa ng parehong nilalayong ticket:
Gumamit ng bagong key para sa ibang nilalayong ticket. Sa production, gumawa ng opaque at

```json
{
  "operation_key": "op-login-ticket-0001",
  "title": "Cannot sign in"
}
```

hindi mahuhulaang value sa halip na ilagay sa key ang datos ng customer.
Narito ang iminungkahing depinisyon ng MCP tool para sa adapter na gumagamit ng helper.

Tumatawag ang pagsasanay sa ibaba ng mga ordinaryong method ng Python: hindi nito nirerehistro ang depinisyong ito,
bineberipika ang mga schema na ito, o inilalantad ang MCP wire endpoint.
Kinukuha ang pagkakakilanlan ng naka-authenticate na tumatawag mula sa konteksto ng server, hindi mula sa

```json
{
  "name": "create_support_ticket",
  "title": "Create support ticket",
  "description": "Creates or recovers one support ticket for an operation key.",
  "inputSchema": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "type": "object",
    "properties": {
      "operation_key": {
        "type": "string",
        "minLength": 16,
        "maxLength": 128,
        "description": "Stable key reused for the same intended action."
      },
      "title": {
        "type": "string",
        "minLength": 1,
        "maxLength": 200
      }
    },
    "required": ["operation_key", "title"],
    "additionalProperties": false
  },
  "outputSchema": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "type": "object",
    "properties": {
      "ticket_id": {
        "type": "string"
      },
      "operation_key": {
        "type": "string"
      },
      "status": {
        "type": "string",
        "const": "verified"
      }
    },
    "required": ["ticket_id", "operation_key", "status"],
    "additionalProperties": false
  }
}
```

input ng tool na ibinigay ng modelo. Ihiwalay ang bawat nakaimbak na operasyon ayon sa:
tumatawag, tenant, o service account na iyon;

- pangalan at bersyon ng tool; at
- hash ng mga naka-normalize na input na tumutukoy sa panlabas na aksyon.
- Sinasagot ng input hash ang simpleng tanong na: “Pareho bang ticket ang hinihiling ng muling pagsubok na ito?”

Kung nakatalaga na ang key sa ibang pamagat, tanggihan ang tawag.
Itatago ng pagbabalik ng naunang resulta para sa binagong input ang error sa kontrata.
I-save ang claim gamit ang iisang atomic na operasyon sa database. Ibig sabihin ng “atomic” ay hindi maaaring

makakita ang dalawang worker ng walang laman na record at kapwa maging may-ari nito. Hindi sapat ang lock na para lang sa proseso
kapag maaaring makatanggap ng muling pagsubok ang isa pang instance ng server.
Ginagawa ng workflow ang key habang ang aksyon ay

. Pagkatapos ay `planned`iniimbak ng halimbawa ang mga estadong ito:
: nagreserba ng operasyon ang isang worker;

- `claimed`: nagbalik ng resulta ang sistema ng ticket; at
- `completed`: kinukumpirma ng pagbasa mula sa sistema ng ticket ang resulta.
- `verified`Maaaring maiwan ng pag-crash ang nakaimbak na estado sa

kahit nagawa na ang `claimed` ticket. Ituring na hindi tiyak ang bawat claim na hindi pa terminal hangga't walang panlabas na ebidensyang
nagbibigay-linaw dito. Huwag ipagpalagay na ang
ay nangangahulugang “walang nangyari.” `claimed` Bumawi bago muling sumubok

## Kapag nabigo ang tawag sa tool, alamin muna kung ano ang tiyak bago magpadala ng panibagong panlabas na

write:
Ang beripikasyong nabigo bago tawagin ang ticket API ay tiyak na kabiguan.

```mermaid
flowchart TD
    A[Tool call failed] --> B{Before the external call?}
    B -- Yes --> C[Fix the cause; retry only when appropriate]
    B -- No or unsure --> D[Check the ticket system]
    D --> E{What was found?}
    E -- One match --> F[Verify and return it]
    E -- Proven absent --> G{Is another attempt safe?}
    G -- Yes --> H[Retry with the same key]
    G -- No --> I[Stop for review]
    E -- Unknown/conflict --> I
```

Huwag muling subukan ang parehong di-wastong input: itama muna ito. Kung babaguhin ng pagwawasto ang
nilalayong ticket, gumawa ng bagong key para sa bagong aksyong iyon.
Kung posibleng nakarating ang request sa sistema ng ticket, itugma muna ito.

Ang pagtutugma ay paghahambing ng nakaimbak na claim sa opisyal na record ng ticket.
Ibalik ang kasalukuyang ticket kapag eksaktong isang katugmang record ang nakita.
Muling sumubok lamang kapag tiyak na wala ang ticket at ligtas ang isa pang pagtatangka ayon sa kontrata
ng downstream na sistema.
Hindi palaging tiyak ang “Hindi nahanap.” Maaaring kailanganin ang limitadong paghihintay at isa pang pagsusuri sa provider na gumagamit ng eventually consistent

na paghahanap. Kung hindi mahahanap ang sistema, magkasalungat ang mga resulta, o hindi ligtas na pigilan ang pagdodoble sa isa pang
pagtatangka, huminto at iulat ang
. Minsan ay tinatawag itong
“pagsasara nang ligtas”: tumatangging manghula ang workflow. `outcome unknown`Ebidensya, Tasks, at pagkansela
Sinasabi ng tugon ng tool kung ano ang iniulat ng tool. Sinasabi ng nakaimbak na checkpoint kung ano ang

## itinala ng workflow. Nagmumula ang pinakamalakas na ebidensya sa sistemang nagmamay-ari ng

resulta: sa halimbawang ito, mula sa pagbasa sa sistema ng ticket na nakakakita ng eksaktong isang
katugmang ticket.
Iangkop ang ebidensya sa panganib. Maaaring sapat na ang message ID ng provider para sa
notification na mababa ang panganib. Maaaring kailanganin sa mga pagbabayad, deployment, at mapanirang aksyon ang ebidensya mula sa status ng provider, ledger, o manu-manong pagsusuri.

Kumukumpleto sa pattern na ito ang MCP Tasks extension para sa matagal na gawain. Hinahayaan ng Task
ID na ipagpatuloy ng kliyente ang polling matapos maputol ang koneksyon, pero hindi nito tinutukoy
o inaalis ang pagdodoble sa ticket mismo. Kapag ginamit ang Tasks, ganito magkaugnay ang

mga pagkakakilanlan:
Kooperatibo ang pagkansela, hindi ito pag-rollback. Maaari pa ring magawa ang ticket
pagkatapos makumpirma ang pagkansela, kaya kailangan pa ring itugma ang hindi tiyak na resulta.
Bumawi sa bawat paraan ng paghihintay

```text
operation key -> Task ID -> ticket ID -> verification evidence
```

Sinasagot ng sidecar ang isang tanong: naganap ba ang aking write? Nagbibigay ang MCP 2026-07-28 sa
kliyente ng tatlo pang paraan ng paghihintay sa gawain, at magkakaiba ang pagkabigo ng bawat isa. Wala
sa mga ito ang sumasagot sa tanong na iyon para sa iyo:

## Pattern

Mekanismo ng MCP
Stream na ginagamit nito
Sino ang nagpapasimula nito

| Ano ang nangyayari kapag pumalya | Ano ang susunod na ginagawa ng kliyente | Pagsasanay | Magtanong muli sa susunod | Ang Tasks extension, | : isang Beta extension na kusang gagamitin mo, hindi bahagi ng core protocol. Nagbabalik ang tawag ng task ID na maaaring i-poll gamit ang | Walang stream na pinananatiling bukas. Sariling request ang bawat poll. |
| --- | --- | --- | --- | --- | --- | --- |
| **Idinedeklara ng kliyente ang extension. Nagpapasya ang server, sa bawat request, kung magbabalik ito ng task.** | Ang isang `io.modelcontextprotocol/tasks`ay kinukumpirma habang `tasks/get`. | Kaugnay ng operation key ang task ID. Pagkatapos magkansela, itugma muna bago muling magsulat. | Laboratoryo ng Tasks | Sabihin mo sa akin kapag nagbago ang catalog `tasks/cancel` Core `working`. | Ang matagal na response stream ng listen request. | [Ang kliyente, sa pamamagitan ng pagtukoy sa mga uri ng notification na gusto nito.](../../05-AdvancedTopics/mcp-tasks/README.md#run-the-lab) |
| **Nagtatapos ang stream nang walang resulta. Hindi muling ipinapadala ang pagbabagong ginawa habang nakababa ito.** | Muling mag-listen gamit ang bagong request ID, at pagkatapos ay basahin muli ang record na kailangan mo. `subscriptions/listen`. | Laboratoryo ng Subscriptions | Sabihin mo sa akin ang pag-usad ng request na ito | Core | para sa | [Response stream ng request na iyon.](../../03-GettingStarted/19-subscriptions/README.md#handle-every-way-a-stream-ends) |
| **Ang kliyente, sa pamamagitan ng pagpapadala ng** | . Pinipili ng server kung mag-uulat ito. `notifications/progress` Nawala ang tugon pagkatapos maisagawa ang write. `progressToken`. | Magpadala ng bagong request na may bagong request ID at parehong | operation key. `progressToken`Laboratoryo ng Subscriptions | Panatilihing magkahiwalay ang dalawang layer: | Tinutukoy ng mga mekanismo ng protocol **kung aling request, stream, o handle ang susunod mong gagamitin.** Hindi maipagpapatuloy ang nawalang tugon: “Nawawala ang kasalukuyang request kapag naputol ang response stream; dapat itong | [ipadala muli ng mga kliyente](../../03-GettingStarted/19-subscriptions/README.md#retry-a-lost-write-without-duplicating-it) |

gamit ang bagong request

- **ID”** tala ng mga pagbabago
  Para patuloy na makatanggap ng mga pagbabago kapag naputol ang listen stream, magbukas ng bago,
  at hinahayaan ka ng task ID na mag-poll muli. **Kasanayan sa engineering ang pagbawi sa lokal na sidecar: ang operation key, ang** atomic na claim, ang pagtutugma sa opisyal na sistema, at paghinto kapag hindi alam ang kinalabasan. Tanging ang layer na ito ang pumipigil sa muling pagsubok na gumawa ng
  . Tumatakbo ito sa code mo, anuman ang gawin ng protocol. ([Galing sa aktuwal na pagpapatakbo ng mga pagsasanay sa mga in-memory na transport ang mga trace sa ibaba, kaya](https://modelcontextprotocol.io/specification/2026-07-28/changelog#major-changes)).
  hindi ipinapakita ng mga ito ang tunay na pagkawala ng network. Ipinapakita ng
  aralin tungkol sa real-time streaming
- **ang bawat isa nang buo, kasama ang mga command na kumukuha at sumusuri sa mga ito.** Ipinapakita ng bawat sipi ang tig-isang linya para sa bawat mensahe, kung saan
  para sa kliyente papunta sa server,
  para sa server papunta sa kliyente,
  `T-0002`para sa tugong nawala dahil sa test relay, at

para sa nakita ng
client app. Hindi kasama sa mga sipi ang
[, metadata ng request, at](../../05-AdvancedTopics/mcp-realtimestreaming/README.md#ask-again-later-tell-me-when-it-changes-or-tell-me-how-its-going)
ilang field ng resulta; nakalista sa araling iyon ang lahat ng hindi isinama.
Hindi pag-rollback ang pagkumpirma sa pagkansela `->` Mula sa `<-`
tasks-ask-again-later.json `XX` kung saan `#` ikinukubli ng
ang random na ID: `jsonrpc`Ipinapakita nito
na kinumpirma ng server ang pagkansela, at ipinakita pa rin ng kasunod na poll ang

### . Sinasabi ng

detalye ng Tasks [na](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/tasks-ask-again-later.json),
MAAARI `<taskId>` manatili

```text
alice -> {"id":3,"method":"tasks/cancel","params":{"taskId":"<taskId>"}}
alice <- {"id":3,"result":{"resultType":"complete"}}
alice -> {"id":4,"method":"tasks/get","params":{"taskId":"<taskId>"}}
alice <- {"id":4,"result":{"resultType":"complete","taskId":"<taskId>","status":"working","statusMessage":"Gathering sources.","pollIntervalMs":250}}
```

**o maging iba pang status na hindi pa terminal:** pagkatapos ng kumpirmasyon, at
MAAARI `working`sa huli ay umabot sa terminal na status na hindi
[kung natapos ang gawain bago magkabisa ang pagkansela.” Kung](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-cancellation)
pagsulat ng ticket ang gawaing iyon, kailangan mo pa rin itong itugma. "**Hindi muling ipinapadala ang napalampas na pagbabago** Mula sa `working` (subscriptions-catalog-changes.json)
pagkatapos maputol ang listen stream ng **:** Ipinapakita nito
`cancelled` na may bagong ID at bagong kumpirmasyon ang bagong stream, pero
dumarating lang sa pamamagitan ng pagbasa ang write na naisagawa habang walang nakabukas na stream.

### Ituring ang notification bilang pahiwatig para basahin ang opisyal na sistema, hindi bilang talaan

ng mga pagbabago. [Kailangan ng nawalang tugon ang parehong operation key](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/subscriptions-catalog-changes.json),
Mula sa `A`progress-request-status.json `listen-1` kung saan inaalis ng test relay ang tugon sa isang naka-key na

```text
writer -> {"id":1,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Missed during disconnect"}}}
B      -> {"id":"listen-2","method":"subscriptions/listen","params":{"notifications":{"resourceSubscriptions":["board://tasks"]}}}
B      <- {"method":"notifications/subscriptions/acknowledged","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-2"},"notifications":{"resourceSubscriptions":["board://tasks"]}}}
B      -> {"id":1,"method":"resources/read","params":{"uri":"board://tasks"}}
B      <- {"id":1,"result":{"contents":[{"text":"{\"revision\": 1, \"tasks\": [\"Missed during disconnect\"]}"}],"resultType":"complete"}}
B      #  app sees no events before the graceful close
```

**Ipinapakita nito:** na ito ang
kuwento sa tunay na mga mensahe ng MCP. Naisagawa ang write
bago mawala ang tugon. Bagong request ang muling pagsubok
ID 4

### na may parehong

operation key, kaya ibinabalik ng server ang orihinal na kinalabasan sa halip na magdagdag ng [ikalawang task.](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/progress-request-status.json),
sariling timeout code ito ng Python SDK, hindi error sa specification. `add_task`:

```text
C -> {"id":3,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Ship","operation_key":"op-ship-0001"}}}
C <- {"method":"notifications/resources/updated","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-1"},"uri":"board://tasks"}}
C XX {"id":3,"result":{"content":[{"text":"Added task 3: Ship"}],"resultType":"complete"}}
C #  app sees MCPError -32001: Request 'tools/call' timed out
C -> {"method":"notifications/cancelled","params":{"requestId":3,"reason":"timed out after 1s"}}
C -> {"id":4,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Ship","operation_key":"op-ship-0001"}}}
C <- {"id":4,"result":{"content":[{"text":"Already applied: Added task 3: Ship"}],"resultType":"complete"}}
```

**Patakbuhin ang pagsasanay sa pag-iniksyon ng pagkabigo:** Gumagamit ang halimbawa ng dalawang SQLite file: kumakatawan ang isa sa imbakan ng operasyon at ang `T-0001` isa naman sa panlabas na sistema ng ticket. Walang transaksyong sumasaklaw sa
dalawang file. Ini-inject ang pagkabigo pagkatapos maitala ang ticket ngunit bago (itala ng sidecar ang pagkumpleto.) Tumatanggap ang tuwirang method ng Python ng
bilang pamalit sa naka-authenticate na
konteksto ng server. Huwag idagdag ang `-32001` sa schema ng input ng MCP na kontrolado ng modelo

## .

Hulaan ang resulta bago patakbuhin ang mga test:
Landas
Resulta pagkatapos ng muling pagsubok
Bilang ng ticket

Muling pagsubok nang walang pananggalang `caller_id` Gumagawa ng
pagkatapos mawala ang tugon para sa `caller_id` 2
Muling pagsubok nang walang pananggalang

Gumagawa ng

| pagkatapos mawala ang tugon para sa | 2 | Blind retry |
| --- | --- | --- |
| Gumagawa ng | pagkatapos mawala ang tugon para sa `T-0002` 2 `T-0001` | 2 |
| Retry na may proteksiyon | Hinahanap at ibinabalik `T-0001` | 1 |

I-install ang Python 3.13 kasama ang karaniwang `sqlite3` module nito. Mula sa
ugat ng repository, patakbuhin ang:

```bash
cd 08-BestPractices/reliability-sidecars/python
python -m unittest discover -p "test_*.py" -v
```

Sa Windows, gumagana rin ang mga parehong command sa PowerShell; kung kinakailangan, palitan ang
`python` ng `py -3.13`. Nagtatapos ang command sa `Ran 6 tests` at `OK`.
Gumagawa ito ng mga pansamantalang SQLite file at inaalis ang mga ito pagkatapos ng mga pagsubok.

Kung hindi makita ang Python, i-install ang Python 3.13 at buksan muli ang terminal. Kung mag-uulat ang
command ng `No module named 'sqlite3'`, gumamit ng instalasyon ng Python na
may kasamang SQLite. Kung walang makitang pagsubok, tiyaking ang kasalukuyang direktoryo ay
`08-BestPractices/reliability-sidecars/python` at patakbuhin muli ang command.

Ipinapakita ng anim na pagsubok na:

1. lumilikha ng duplicate ang bulag na muling pagsubok;
2. nabawi ang isang ticket mula sa isang matibay na claim kapag nawala ang tugon at nag-restart ang system;
3. muling ginagamit ng napatunayang muling pagsubok ang naka-save na resulta;
4. tinatanggihan ang binagong input o magkasalungat na panlabas na ebidensiya;
5. ligtas na humihinto kapag may umiiral na claim ngunit walang panlabas na ebidensiya; at
6. iisang may-ari lang ang pinapahintulutan ng magkakasabay na claim nang hindi binabago ang napatunayang resulta.

Buksan ang halimbawa:

- [Implementasyon sa Python](../../../../08-BestPractices/reliability-sidecars/python/reliability_sidecar.py)
- [Mga deterministikong pagsubok](../../../../08-BestPractices/reliability-sidecars/python/test_reliability_sidecar.py)

Sundan ang `test_guarded_retry_reconciles_after_response_loss` sa file ng pagsubok:
tukuyin kung saan nawawala ang tugon sa unang pagtawag, kung saan muling ginagamit ng na-restart na sidecar
ang key, at ang mga assertion para sa bilang ng ticket at huling estado. Ihambing
ito sa `test_naive_retry_repeats_a_committed_effect`. Pagkatapos, ipaliwanag kung bakit mabibigo ang proteksiyon kapag gumamit ng bagong
key para sa parehong aksiyon.

Suriin ang paliwanag mo: nag-iiwan ang unang pagtawag ng matibay na `claimed` rekord
pagkatapos malikha ang ticket. Hinahanap ng na-restart na sidecar ang ticket gamit ang
parehong key, ibinabalik ang `T-0001`, at itinatala ang `verified`; nananatiling
isa ang bilang ng ticket. Tinutukoy ng bagong key ang ibang operasyon at hindi nito mababawi ang claim na iyon.

Ngayon, sundan ang `test_existing_claim_without_evidence_does_not_repeat_effect` at
`test_same_key_with_different_input_is_rejected`. Para sa bawat isa, itala ang
nakaimbak na estado o binagong input, ang ibinabang exception, at kung may nalilikhang pangalawang
ticket. Ihambing ang mga tala mo sa mga assertion: nagbubunga ng exception ang hindi tiyak na claim
, nagbubunga ng exception ang binagong input `OperationInProgress`at walang alinman sa mga kasong ito ang nagbibigay-katwiran sa paglikha ng isa pang ticket. Sinusuri rin ng pagsubok sa salungatan `OperationKeyConflict`,
na ang hindi magkatugmang panlabas na ebidensiya ay nagbubunga ng exception na
Sa huli, balangkasin kung paano hahanapin ng sarili mong operasyong pagsulat ang `ReconciliationConflict`.

rekord ng destinasyon gamit ang key ng operasyon. Kung hindi matukoy ng destinasyon kung
naisagawa nito ang aksiyon, ilarawan kung paano mo ipaaalam sa
operator ang hindi tiyak na kinalabasan sa halip na manghula.
Sadyang hindi isinama sa halimbawa ang mga lease para sa lipas nang claim. Kailangan ng patakaran sa pagkuha ng kontrol sa produksiyon ng limitadong tagal ng lease, atomikong paglilipat ng pagmamay-ari, at isa pang panlabas na

pagsusuri bago isagawa ang aksiyon.
Opsyonal na implementasyon ng komunidad
Ang Agent Enhancer Utilities ay isang implementasyon ng komunidad ng ganitong padron sa antas ng aplikasyon. Pumipili ang planner nito ng paraan ng pagbawi, samantalang itinatala ng checkpoint nito ang mga estado ng claim at hindi tiyak na resulta. Ang domain tool o MCP

## server pa rin ang nagsasagawa at nagpapatunay sa aktuwal na aksiyon. Hindi bahagi ng espesipikasyon ng MCP ang serbisyong ito at hindi ito kailangan para sa araling ito.

Opsyonal na implementasyon ng komunidad
Ang Agent Enhancer Utilities ay isang implementasyon ng komunidad ng ganitong padron sa antas ng aplikasyon. Pumipili ang planner nito ng paraan ng pagbawi, samantalang itinatala ng checkpoint nito ang mga estado ng claim at hindi tiyak na resulta. Ang domain tool o MCP
server pa rin ang nagsasagawa at nagpapatunay sa aktuwal na aksiyon. Hindi bahagi ng espesipikasyon ng MCP ang serbisyong ito at hindi ito kailangan para sa araling ito.
ng espesipikasyon ng MCP at hindi ito kailangan para sa araling ito.
Konsepto ng aralin

| Bahagi ng Agent Enhancer | Mahalagang limitasyon | Mahalagang limitasyon |
| --- | --- | --- |
| Plano ng pagbawi | `workflow-guard-planner` | Hindi tumatawag sa domain tool |
| Pag-claim at pagbawi | `workflow-checkpoint` | `external_proof` nananatiling `false` |
| Eksaktong replay ng sidecar | `lab.invoke_tool` | Gumagamit ng hiwalay na idempotency key |
| I-verify ang aktuwal na aksyon | paghahanap sa destinasyon/muling pagbasa | Domain MCP ang namamahala rito |

Para sa eksaktong muling pagsubok ng isang tawag sa sidecar, `lab.invoke_tool` tumatanggap ng panlabas na
`idempotency_key`. Tinutukoy ng key na iyon ang pag-invoke sa sidecar; hindi ito ang
pangnegosyong `operation_key` ginagamit para sa ticket.

Available ang may-tag na pampublikong kontrata at isang opsyonal na halimbawang nakakonekta sa network
dito:

- [Kontrata ng Reliability Sidecar v1](https://github.com/artiehinz/Agent-Enhancer-Utilities/blob/v1.6.0/docs/RELIABILITY_SIDECAR_CONTRACT_V1.md)
- [Halimbawa ng Planner at mock-domain](https://github.com/artiehinz/Agent-Enhancer-Utilities/tree/v1.6.0/examples/reliability-sidecar)

Inilalarawan ng mga link na ito ang pattern ng application. Hindi nila ipinahihiwatig na ang
naka-host na serbisyo ay sumusunod sa MCP `2026-07-28`, at hindi kailanman binibilang ang estado ng checkpoint
bilang panlabas na patunay ng ticket.

## Checklist para sa produksyon

- [ ] Gumawa at mag-save ng operation key bago ang unang pagtatangkang makipag-ugnayan sa external system.
- [ ] Iugnay ang key sa tumatawag, bersyon ng tool, at hash ng normalized na input.
- [ ] Tanggihan ang binagong input kapag ginagamit na ang key.
- [ ] Magtalaga ng iisang may-ari sa pamamagitan ng atomic na operasyon sa shared store.
- [ ] Ipasa ang key sa downstream provider kung sinusuportahan nito ang idempotency.
- [ ] Tiyakin ang mga hindi tiyak na resulta bago magsagawa ng isa pang write.
- [ ] Panatilihin ang mga na-verify na resulta at ebidensya sa buong panahon ng muling pagsubok.
- [ ] Itigil at ipasuri kapag hindi matiyak nang ligtas ang kinalabasan sa external system.

## Buod at mga susunod na hakbang

Dahil sa timeout, hindi tiyak ang kinalabasan ng isang write. Panatilihing hindi nagbabago ang operation key,
i-verify ang tala ng destinasyon, at huminto kung wala o
magkasalungat ang ebidensya. Ipinapakita ng lokal na sample ang pagbawi ng application, hindi isang MCP
endpoint o kumpletong implementasyong pangproduksyon.

Nakaraan: [Pinakamahuhusay na kasanayan sa pag-develop ng MCP](../README.md).
Susunod: [Mga case study](../../09-CaseStudy/README.md).

## Mga sanggunian

- [Pagtutukoy ng MCP `2026-07-28`](https://modelcontextprotocol.io/specification/2026-07-28)
- [MCP `2026-07-28` gabay sa tool](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
- [Extension ng MCP Tasks](https://modelcontextprotocol.io/extensions/tasks/overview)
- [MCP `2026-07-28` mga subscription](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
- [MCP `2026-07-28` pagkansela](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/cancellation)
- [MCP `2026-07-28` talaan ng mga pagbabago](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
- [Pagtutukoy ng JSON-RPC 2.0](https://www.jsonrpc.org/specification)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->