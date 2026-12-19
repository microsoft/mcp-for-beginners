# Majaribio salama ya kurudia kwa zana za MCP&#58; Muundo wa sidecar wa kutegemewa

Kutopokea jibu hakumaanishi kuwa kitendo hakikufanyika&#46; Zana ya tiketi ya usaidizi
inaweza kuunda tiketi `T-0001` kisha ikapoteza muunganisho kabla mteja hajaona
matokeo&#46; Mteja akijaribu tena bila tahadhari, anaweza kuunda `T-0002`.

Somo hili linaonyesha jinsi ya kutambua matokeo hayo yasiyo na uhakika, kudumisha kitambulisho kimoja thabiti
cha kitendo kilichokusudiwa, na kuangalia mfumo wa tiketi kabla ya kujaribu
tena&#46; Zoezi la Python linaloambatana nalo huendeshwa ndani ya kompyuta kwa kutumia maktaba ya kawaida
na SQLite&#46;

> Somo hili linalenga [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Kiwango:** Cha kati&#46; **Muda:** Dakika 60–120, bila kujumuisha usanidi na vipakuliwa&#46;
Tawi hili la hiari linafuata [mbinu bora za uundaji wa MCP](../README.md);
kukamilisha kwanza utafutaji wake wa hati&#46; Unapaswa kuwa na ujuzi wa kusoma Python,
kutekeleza amri, na kutambua zana za MCP na vitu vya JSON&#46; Akaunti ya wingu
au ufunguo wa API ya modeli hauhitajiki&#46;

## Malengo ya kujifunza

Baada ya somo hili, utaweza&#58;

- Kueleza kwa nini jibu lililopotea halithibitishi kuwa operesheni ya kuandika imeshindwa&#46;
- Kutofautisha ufunguo wa operesheni na kitambulisho cha ombi, kazi au tiketi&#46;
- Kutumia majaribio yaliyotolewa kulinganisha jaribio la kurudia bila ulinzi na jaribio lenye ulinzi&#46;
- Kuamua wakati wa kupatanisha matokeo na wakati wa kusimama badala ya kujaribu tena&#46;
- Kutofautisha urejeshaji wa itifaki kwa kazi, usajili na maendeleo na
  urejeshaji wako wa sidecar&#46;

## Kwa nini muda kuisha humaanisha “matokeo hayajulikani”

Tuseme mteja anaita `create_support_ticket` kwa kutumia ufunguo wa operesheni
`op-login-ticket-0001`&#46; Ufunguo wa operesheni ni kitambulisho thabiti cha kitendo kimoja
kilichokusudiwa, kinachotumiwa tena ikiwa kitendo hicho kinahitaji kujaribiwa tena&#58;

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

Muunganisho unakatika baada ya tiketi kuhifadhiwa lakini kabla matokeo hayajafika&#46;
Mteja anajua tu kuwa jibu halipo&#46; Hajui kama
tiketi haipo&#46; Kutumia tena ufunguo wa operesheni huiruhusu zana kuitafuta na kuirudisha
`T-0001` badala ya kuunda nyingine `T-0002`.

## Kazi ya sidecar ya kutegemewa

Sidecar ya kutegemewa ni msimbo wa programu unaohifadhi hali ya urejeshaji karibu na
zana&#46; Inaweza kuwa maktaba, programu ya kati, huduma inayotumia hifadhidata au
sehemu tu ya utekelezaji wa zana&#46; Si lazima iwe mchakato tofauti,
wala si kipengele cha itifaki ya MCP&#46;

Sidecar ina kazi nne&#58;

1. hifadhi kitendo kilichokusudiwa kabla ya kuita mfumo wa nje;
2. ruhusu mfanyakazi mmoja tu kudai kitendo hicho;
3. kumbuka hali ya kutosha ili kurejesha baada ya hitilafu; na
4. kagua mfumo wa nje wakati matokeo hayana uhakika&#46;

Katika MCP `2026-07-28`, MCP haina
kipindi cha itifaki, kwa hiyo ufunguo wa operesheni ni hoja ya kawaida ya zana
inayoungwa mkono na hali ya programu inayodumu&#46; Muundo huohuo hufanya kazi pia katika
matoleo ya awali ya MCP&#46;

## Vitambulisho vinne vinavyotatua matatizo tofauti

Vitambulisho hivi vinahusiana, lakini haviwezi kutumika badala ya kila kimoja&#58;

| Kitambulisho | Kinachotambulishwa | Hudumu jaribio la kurudia? |
| --- | --- | --- |
| Kitambulisho cha JSON&#45;RPC | Ombi na jibu moja | Hapana; tumia kitambulisho kipya cha ombi |
| Kitambulisho cha MCP Task | Kazi moja ya muda mrefu | Ndiyo; kihifadhi kwa ajili ya kuulizia hali |
| Ufunguo wa operesheni | Kitendo kimoja kilichokusudiwa | Ndiyo; kitumie tena kwa kitendo hicho |
| Kitambulisho cha tiketi | Matokeo yaliyohifadhiwa | Ndiyo; kirudishe baada ya uthibitishaji |

Arifa za maendeleo na muktadha wa ufuatiliaji husaidia kuona ombi&#46;
Kughairi huomba kazi isimame&#46; Hakuna kati ya hivi kinachozuia tiketi kurudiwa&#46;

## Jenga kinga

Unda ufunguo wa operesheni kabla ya wito wa kwanza wa zana na uuhifadhi pamoja na
mchakato&#46; Kila jaribio la kuunda tiketi ileile iliyokusudiwa hutumia ufunguo huohuo&#58;

```json
{
  "operation_key": "op-login-ticket-0001",
  "title": "Cannot sign in"
}
```

Tiketi nyingine iliyokusudiwa hupata ufunguo mpya&#46; Katika uzalishaji, tengeneza thamani isiyoeleweka na
isiyoweza kukisiwa badala ya kuweka data ya mteja kwenye ufunguo&#46;

Huu hapa ufafanuzi unaopendekezwa wa zana ya MCP kwa adapta inayozunguka msaidizi&#46;
Zoezi lililo hapa chini huita mbinu za kawaida za Python&#58; halisajili ufafanuzi huu,
halithibitishi skima hizi wala kufichua mwisho wa mawasiliano wa MCP&#46;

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

Utambulisho wa mpigaji aliyeidhinishwa hutoka kwenye muktadha wa seva, si kutoka kwa
ingizo la zana lililotolewa na modeli&#46; Weka kila operesheni iliyohifadhiwa katika wigo wa&#58;

- mpigaji huyo, mpangaji au akaunti ya huduma;
- jina na toleo la zana; na
- hashi ya ingizo lililosawazishwa linalofafanua kitendo cha nje&#46;

Hashi ya ingizo hujibu swali rahisi&#58; “Je, jaribio hili la kurudia linaomba
tiketi ileile?” Ikiwa ufunguo tayari unahusishwa na kichwa tofauti, kataa wito huo&#46;
Kurudisha matokeo ya awali kwa ingizo lililobadilika kungeficha hitilafu ya mkataba&#46;

Hifadhi dai kwa operesheni moja ya hifadhidata ya atomiki&#46; “Atomiki” humaanisha wafanyakazi wawili
hawawezi kuona rekodi tupu kwa wakati mmoja na wote wawili kuwa wamiliki&#46; Kufunga mchakato wa ndani
hakutoshi ikiwa mfano mwingine wa seva unaweza kupokea jaribio la kurudia&#46;

Mchakato huunda ufunguo wakati kitendo kiko `planned`&#46; Kisha sampuli
huhifadhi hali hizi&#58;

- `claimed`&#58; mfanyakazi mmoja amehifadhi operesheni;
- `completed`&#58; mfumo wa tiketi ulirudisha matokeo; na
- `verified`&#58; usomaji kutoka kwenye mfumo wa tiketi unathibitisha matokeo&#46;

Hitilafu inaweza kuacha hali iliyohifadhiwa kwenye `claimed` hata baada ya tiketi
kuundwa&#46; Chukulia kila dai lisilo la mwisho kuwa halina uhakika hadi ushahidi wa nje
utakapolitatua&#46; Usidhani kuwa `claimed` humaanisha “hakuna kilichotokea&#46;”

## Rejesha kabla ya kujaribu tena

Wito wa zana unaposhindwa, amua kinachojulikana kabla ya kutuma tena
andiko la nje&#58;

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

Uthibitishaji unaoshindwa kabla ya kuitwa kwa API ya tiketi ni hitilafu inayojulikana&#46;
Usijaribu tena ingizo hilo batili&#58; lirekebishe kwanza&#46; Ikiwa marekebisho yatabadilisha
tiketi iliyokusudiwa, unda ufunguo mpya kwa kitendo hicho kipya&#46;

Ikiwa huenda ombi limefika kwenye mfumo wa tiketi, lipatanishe kwanza&#46;
Upatanisho humaanisha kulinganisha dai lililohifadhiwa na rekodi ya tiketi
iliyo mamlaka&#46; Rudisha tiketi iliyopo pale tu rekodi moja inayolingana inapopatikana&#46;
Jaribu tena tu ikiwa imethibitishwa kikamilifu kuwa tiketi haipo na mkataba wa mfumo
wa chini unafanya jaribio jingine kuwa salama&#46;

“Haijapatikana” si uthibitisho wa mwisho kila wakati&#46; Mtoa huduma mwenye utafutaji unaoonyesha
mabadiliko baada ya muda huenda akahitaji kusubiri kwa muda maalum na kukagua tena&#46; Ikiwa mfumo hauwezi
kutafutwa, unatoa matokeo yanayokinzana au hauwezi kuondoa nakala kwa usalama katika
jaribio jingine, simama na uripoti `outcome unknown`&#46; Kusimama hapa wakati mwingine huitwa
“kufeli kwa tahadhari”&#58; mchakato unakataa kukisia&#46;

## Ushahidi, Tasks na kughairi

Jibu la zana husema kilichoripotiwa na zana&#46; Kituo cha ukaguzi kilichohifadhiwa husema kile ambacho
mchakato uliandika&#46; Ushahidi thabiti zaidi hutoka kwenye mfumo unaomiliki
matokeo&#58; katika mfano huu, usomaji kutoka kwenye mfumo wa tiketi unaopata tiketi moja tu
inayolingana&#46;

Linganisha ushahidi na kiwango cha hatari&#46; Kitambulisho cha ujumbe cha mtoa huduma kinaweza kutosha kwa
arifa yenye hatari ndogo&#46; Malipo, uwekaji wa programu na vitendo vya kuharibu data vinaweza
kuhitaji hali ya mtoa huduma, leja au ushahidi wa ukaguzi wa mtu&#46;

Kiendelezi cha MCP Tasks kinakamilisha muundo huu kwa kazi za muda mrefu&#46; Kitambulisho cha Task
humwezesha mteja kuendelea kuulizia hali baada ya kukatika kwa muunganisho, lakini hakitambui
wala kuondoa nakala za tiketi yenyewe&#46; Tasks inapotumika, vitambulisho vinaunganishwa
hivi&#58;

```text
operation key -> Task ID -> ticket ID -> verification evidence
```

Kughairi ni ushirikiano, si kurejesha hali ya awali&#46; Tiketi bado inaweza kuundwa
baada ya kukubaliwa kwa kughairi, kwa hiyo matokeo yasiyo na uhakika bado yanahitaji
upatanisho&#46;

## Rejesha kwa kila njia ya kusubiri

Sidecar hujibu swali moja&#58; je, maandishi yangu yalifanyika? MCP 2026&#45;07&#45;28 humpa
mteja njia nyingine tatu za kusubiri kazi, na kila moja hushindwa kwa namna tofauti&#46; Hakuna
inayokujibu swali hilo&#58;

| Muundo | Mbinu ya MCP | Mtiririko unaotumia | Anayeianzisha | Kinachotokea hitilafu inapotokea | Mteja hufanya nini baadaye | Zoezi |
| --- | --- | --- | --- | --- | --- | --- |
| **Uliza tena baadaye** | Kiendelezi cha Tasks, `io.modelcontextprotocol/tasks`&#58; kiendelezi cha Beta unachochagua kutumia, si sehemu ya msingi ya itifaki&#46; Wito hurudisha kitambulisho cha task cha kuulizia hali kwa kutumia `tasks/get`. | Hakuna mtiririko unaoshikiliwa wazi&#46; Kila kuulizia ni ombi lake lenyewe&#46; | Mteja hutangaza kiendelezi hicho&#46; Seva huamua, kwa kila ombi, kama itarudisha task&#46; | A `tasks/cancel` huthibitishwa wakati task bado iko `working`. | Hifadhi kitambulisho cha task pamoja na ufunguo wa operesheni&#46; Baada ya kughairi, patanisha kabla ya kuandika tena&#46; | [Zoezi la Tasks](../../05-AdvancedTopics/mcp-tasks/README.md#run-the-lab) |
| **Nijulishe katalogi inapobadilika** | Msingi `subscriptions/listen`. | Mtiririko wa majibu wa ombi la kusikiliza unaodumu kwa muda mrefu&#46; | Mteja, kwa kutaja aina za arifa anazotaka&#46; | Mtiririko hukoma bila matokeo&#46; Mabadiliko yaliyotokea wakati haukuwepo hayatumiwi tena&#46; | Sikiliza tena kwa kutumia kitambulisho kipya cha ombi, kisha soma tena rekodi unayoitegemea&#46; | [Zoezi la usajili](../../03-GettingStarted/19-subscriptions/README.md#handle-every-way-a-stream-ends) |
| **Niambie jinsi ombi hili linavyoendelea** | Msingi `notifications/progress` kwa ombi `progressToken`. | Mtiririko wa majibu wa ombi hilo&#46; | Mteja, kwa kutuma `progressToken`&#46; Seva huchagua kama itaripoti&#46; | Jibu hupotea baada ya maandishi kutekelezwa&#46; | Tuma ombi jipya lenye kitambulisho kipya cha ombi na **uleule** ufunguo wa operesheni&#46; | [Zoezi la usajili](../../03-GettingStarted/19-subscriptions/README.md#retry-a-lost-write-without-duplicating-it) |

Tenganisha tabaka hizi mbili&#58;

- **Mbinu za itifaki** huamua ombi, mtiririko au kidhibiti utakachotumia baadaye&#46;
  Jibu lililopotea haliwezi kuendelezwa&#58; “Mtiririko wa majibu uliokatika hupoteza
  ombi linaloendelea; wateja **LAZIMA** wawasilishe tena kama ombi jipya lenye kitambulisho kipya cha ombi
  ID” ([rekodi ya mabadiliko](https://modelcontextprotocol.io/specification/2026-07-28/changelog#major-changes)).
  Ili kuendelea kupokea mabadiliko baada ya mtiririko wa kusikiliza kukatika, unafungua mtiririko mpya,
  na kitambulisho cha task hukuwezesha kuulizia hali tena&#46;
- **Urejeshaji wa sidecar ya ndani** ni mbinu ya uhandisi&#58; ufunguo wa operesheni,
  dai la atomiki, upatanisho na mfumo wa rekodi, na kusimama wakati
  matokeo hayajulikani&#46; Tabaka hili pekee ndilo linalozuia jaribio la kurudia kuunda
  `T-0002`&#46; Hufanyika kwenye msimbo wako, bila kujali itifaki inafanya nini&#46;

Mifuatano ya ujumbe iliyo hapa chini imetokana na utekelezaji halisi wa mazoezi kupitia usafirishaji wa ndani ya kumbukumbu, kwa hiyo
haionyeshi kukatika kwa mtandao halisi&#46; Somo la
[utiririshaji wa wakati halisi](../../05-AdvancedTopics/mcp-realtimestreaming/README.md#ask-again-later-tell-me-when-it-changes-or-tell-me-how-its-going)
linaonyesha kila moja kwa ukamilifu, pamoja na amri zinazozinasa na kuzihakiki&#46;
Kila dondoo linaonyesha mstari mmoja kwa kila ujumbe, huku `->` ikimaanisha kutoka kwa mteja kwenda kwa seva, `<-`
ikimaanisha kutoka kwa seva kwenda kwa mteja, `XX` ikimaanisha jibu lililotupwa na relay ya majaribio, na `#` ikimaanisha kile ambacho
programu ya mteja iliona&#46; Dondoo hazijumuishi `jsonrpc`, metadata ya ombi na
baadhi ya sehemu za matokeo; somo hilo linaorodhesha kila kilichoachwa&#46;

### Uthibitisho wa kughairi si kurejesha hali ya awali

Kutoka kwenye [tasks-ask-again-later.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/tasks-ask-again-later.json),
ambapo `<taskId>` huficha kitambulisho cha nasibu&#58;

```text
alice -> {"id":3,"method":"tasks/cancel","params":{"taskId":"<taskId>"}}
alice <- {"id":3,"result":{"resultType":"complete"}}
alice -> {"id":4,"method":"tasks/get","params":{"taskId":"<taskId>"}}
alice <- {"id":4,"result":{"resultType":"complete","taskId":"<taskId>","status":"working","statusMessage":"Gathering sources.","pollIntervalMs":250}}
```

**Kinachoonyeshwa:** seva ilikubali kughairi, lakini kuulizia hali kulikofuata bado
kulionyesha `working`&#46;
[Maalum ya Tasks](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-cancellation)
inasema hali "**INAWEZA** kubaki `working` (au hali nyingine isiyo ya mwisho)
baada ya uthibitisho, na **INAWEZA** hatimaye kufikia hali ya mwisho ambayo si
`cancelled` ikiwa kazi ilikamilika kabla kughairi hakujaanza kutumika&#46;” Ikiwa
kazi hiyo ingekuwa kuandika tiketi, bado ungelazimika kupatanisha&#46;

### Mabadiliko yaliyokosekana hayatumiwi tena

Kutoka kwenye [subscriptions-catalog-changes.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/subscriptions-catalog-changes.json),
baada ya muunganisho `A`wa mtiririko wa kusikiliza wa `listen-1` kukatikakatika&#58;

```text
writer -> {"id":1,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Missed during disconnect"}}}
B      -> {"id":"listen-2","method":"subscriptions/listen","params":{"notifications":{"resourceSubscriptions":["board://tasks"]}}}
B      <- {"method":"notifications/subscriptions/acknowledged","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-2"},"notifications":{"resourceSubscriptions":["board://tasks"]}}}
B      -> {"id":1,"method":"resources/read","params":{"uri":"board://tasks"}}
B      <- {"id":1,"result":{"contents":[{"text":"{\"revision\": 1, \"tasks\": [\"Missed during disconnect\"]}"}],"resultType":"complete"}}
B      #  app sees no events before the graceful close
```

**Kinachoonyeshwa:** mtiririko mpya una kitambulisho kipya na uthibitisho mpya, lakini
uandishi uliofanyika wakati hakuna mtiririko ulio wazi hupatikana tu kupitia usomaji&#46;
Chukulia arifa kama kidokezo cha kusoma mfumo wa rekodi, si kama
kumbukumbu ya mabadiliko&#46;

### Jibu lililopotea linahitaji ufunguo uleule wa operesheni

Kutoka kwenye [progress-request-status.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/progress-request-status.json),
ambapo relay ya majaribio hutupa jibu la `add_task`:

```text
C -> {"id":3,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Ship","operation_key":"op-ship-0001"}}}
C <- {"method":"notifications/resources/updated","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-1"},"uri":"board://tasks"}}
C XX {"id":3,"result":{"content":[{"text":"Added task 3: Ship"}],"resultType":"complete"}}
C #  app sees MCPError -32001: Request 'tools/call' timed out
C -> {"method":"notifications/cancelled","params":{"requestId":3,"reason":"timed out after 1s"}}
C -> {"id":4,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Ship","operation_key":"op-ship-0001"}}}
C <- {"id":4,"result":{"content":[{"text":"Already applied: Added task 3: Ship"}],"resultType":"complete"}}
```

**Kinachoonyeshwa:** hii ndiyo `T-0001` hadithi kupitia ujumbe halisi wa MCP&#46; Uandishi
ulifanyika kabla jibu halijapotea&#46; Jaribio la kurudia ni ombi jipya lenye (kitambulisho cha ombi 4) na
ufunguo uleule wa operesheni, kwa hiyo seva hurudisha matokeo ya awali badala ya kuongeza
task ya pili&#46; `-32001` ni msimbo wa muda kuisha wa Python SDK yenyewe, si hitilafu ya vipimo&#46;

## Tekeleza zoezi la kuingiza hitilafu

Sampuli hutumia faili mbili za SQLite&#58; moja huwakilisha hifadhi ya operesheni na
nyingine huwakilisha mfumo wa tiketi wa nje&#46; Hakuna muamala unaojumuisha
faili zote mbili&#46; Hitilafu huingizwa baada ya tiketi kuhifadhiwa lakini kabla
sidecar haijahifadhi kukamilika&#46;

Mbinu ya Python ya moja kwa moja hupokea `caller_id` kama mbadala wa muktadha wa seva
ulioidhinishwa&#46; Usiongeze `caller_id` kwenye skima ya ingizo la MCP inayodhibitiwa na modeli&#46;
&#45;

Tabiri matokeo kabla ya kutekeleza majaribio&#58;

| Njia | Matokeo baada ya kujaribu tena | Idadi ya tiketi |
| --- | --- | --- |
| Jaribio la kurudia bila ulinzi | Huunda `T-0002` baada ya kupoteza jibu kwa `T-0001` | 2 |
| Jaribio tena lililolindwa | Hupata na kurejesha `T-0001` | 1 |

Sakinisha Python 3.13 pamoja na `sqlite3` moduli yake ya kawaida. Kutoka kwenye hazina
mzizi, endesha:

```bash
cd 08-BestPractices/reliability-sidecars/python
python -m unittest discover -p "test_*.py" -v
```

Kwenye Windows, amri zilezile hufanya kazi katika PowerShell; ikihitajika, badilisha
`python` kwa `py -3.13`. Amri huishia kwa `Ran 6 tests` na `OK`.
Hutengeneza faili za SQLite za muda na kuziondoa baada ya majaribio.

Ikiwa Python haipatikani, sakinisha Python 3.13 na ufungue tena terminal. Ikiwa
amri itaripoti `No module named 'sqlite3'`, tumia usakinishaji wa Python ambao
unajumuisha SQLite. Ikiwa hakuna majaribio yanayopatikana, hakikisha kuwa saraka yako ya sasa ni
`08-BestPractices/reliability-sidecars/python` kisha endesha tena amri.

Majaribio haya sita yanaonyesha kwamba:

1. jaribio tena lisilo na masharti huunda nakala;
2. kupotea kwa jibu pamoja na kuwashwa upya hurejesha tiketi moja kutoka kwenye dai lililohifadhiwa;
3. jaribio tena lililothibitishwa hutumia tena matokeo yaliyohifadhiwa;
4. ingizo lililobadilika au ushahidi wa nje unaokinzana hukataliwa;
5. dai lililopo bila ushahidi wa nje husitishwa kwa usalama; na
6. madai ya wakati mmoja huruhusu mmiliki mmoja bila kurudisha nyuma matokeo yaliyothibitishwa.

Fungua mfano:

- [Utekelezaji wa Python](../../../../08-BestPractices/reliability-sidecars/python/reliability_sidecar.py)
- [Majaribio yanayoweza kurudiwa](../../../../08-BestPractices/reliability-sidecars/python/test_reliability_sidecar.py)

Fuatilia `test_guarded_retry_reconciles_after_response_loss` kwenye faili ya majaribio:
tambua mahali ambapo jibu la simu ya kwanza linapotea, mahali ambapo sidecar iliyoanzishwa upya
hutumia tena ufunguo, na madai yanayohusu idadi ya tiketi na hali ya mwisho. Linganisha
na `test_naive_retry_repeats_a_committed_effect`. Kisha eleza kwa nini mpya
ufunguo wa kitendo hicho hicho ungeondoa ulinzi.

Kagua maelezo yako: simu ya kwanza huacha `claimed` rekodi
iliyohifadhiwa kwa kudumu baada ya tiketi kuundwa. Sidecar iliyoanzishwa upya hupata tiketi kwa kutumia
ufunguo huohuo, hurejesha `T-0001`, na kurekodi `verified`; idadi ya tiketi hubaki
moja. Ufunguo mpya hutambulisha operesheni tofauti na hauwezi kurejesha dai hilo.

Sasa fuatilia `test_existing_claim_without_evidence_does_not_repeat_effect` na
`test_same_key_with_different_input_is_rejected`. Kwa kila moja, andika
hali iliyohifadhiwa au ingizo lililobadilishwa, hitilafu iliyotolewa, na kama tiketi ya pili
imeundwa. Linganisha maelezo yako na madai: dai lisilo na uhakika
hutoa `OperationInProgress`, ingizo lililobadilishwa hutoa `OperationKeyConflict`,
na hakuna kati ya hali hizi inayohalalisha kuunda tiketi nyingine. Jaribio la mgongano pia
hukagua kuwa ushahidi wa nje usiolingana hutoa `ReconciliationConflict`.

Mwisho, chora muhtasari wa jinsi operesheni yako ya kuandika inavyoweza kutafuta rekodi ya
mahali lengwa kwa kutumia ufunguo wa operesheni. Ikiwa mahali lengwa haliwezi kubaini kama
kitendo kilitekelezwa, eleza jinsi utakavyoonyesha matokeo yasiyo na uhakika kwa
mwendeshaji badala ya kubashiri.

Mfano huu haujumuishi kwa makusudi ukodishaji wa madai yaliyopitwa na wakati. Sera ya kuchukua
usimamizi katika mazingira ya uzalishaji inahitaji ukodishaji wenye muda maalum, uhamisho wa umiliki wa atomiki, na ukaguzi mwingine wa nje
kabla ya kutekeleza.

## Utekelezaji wa hiari wa jumuiya

Agent Enhancer Utilities ni mojawapo ya utekelezaji wa jumuiya wa
muundo huu wa kiwango cha programu tumizi. Mpangaji wake huchagua mbinu ya urejeshaji, huku
kikagua chake cha urejeshaji kikirekodi hali za madai na matokeo yasiyo na uhakika. Zana ya kikoa au seva ya MCP
bado hutekeleza na kuthibitisha kitendo halisi. Huduma hii si sehemu
ya vipimo vya MCP na haihitajiki kwa somo hili.

| Dhana ya somo | Sehemu ya Agent Enhancer | Kikomo muhimu |
| --- | --- | --- |
| Mpango wa urejeshaji | `workflow-guard-planner` | Haiiti zana ya kikoa |
| Dai na urejeshaji | `workflow-checkpoint` | `external_proof` hubaki `false` |
| Uchezaji upya halisi wa sidecar | `lab.invoke_tool` | Hutumia ufunguo tofauti wa idempotency |
| Thibitisha kitendo halisi | Utafutaji kwenye mahali lengwa/usomaji wa kuthibitisha | MCP ya kikoa ndiyo inayomiliki |

Kwa jaribio tena halisi la simu moja ya sidecar, `lab.invoke_tool` hukubali ya nje
`idempotency_key`ufunguo. Ufunguo huo hutambulisha mwito wa sidecar; si
biashara `operation_key` unaotumika kwa tiketi.

Mkataba wa umma wenye lebo na mfano wa hiari unaotumia mtandao vinapatikana
hapa:

- [Mkataba wa Reliability Sidecar v1](https://github.com/artiehinz/Agent-Enhancer-Utilities/blob/v1.6.0/docs/RELIABILITY_SIDECAR_CONTRACT_V1.md)
- [Mfano wa Planner na kikoa bandia](https://github.com/artiehinz/Agent-Enhancer-Utilities/tree/v1.6.0/examples/reliability-sidecar)

Viungo hivi vinaonyesha muundo wa programu tumizi. Havidai kwamba
huduma iliyopangishwa inatii MCP `2026-07-28`, na hali ya kikagua urejeshaji haihesabiki kamwe
kama uthibitisho wa nje wa tiketi.

## Orodha ya ukaguzi wa uzalishaji

- [ ] Unda na uhifadhi ufunguo wa operesheni kabla ya jaribio la kwanza la nje.
- [ ] Funga ufunguo kwenye mpigaji, toleo la zana, na heshi ya ingizo lililosanifishwa.
- [ ] Kataa ingizo lililobadilishwa chini ya ufunguo uliopo.
- [ ] Ruhusu mmiliki mmoja kwa kutumia operesheni ya atomiki ya hifadhi ya pamoja.
- [ ] Pitisha ufunguo kwa mtoa huduma wa chini ikiwa anaunga mkono idempotency.
- [ ] Tatua matokeo yasiyo na uhakika kabla ya kuandika tena.
- [ ] Hifadhi matokeo yaliyothibitishwa na ushahidi kwa kipindi chote cha majaribio tena.
- [ ] Sitisha ili yakaguliwe ikiwa matokeo ya nje hayawezi kuthibitishwa kwa usalama.

## Muhtasari na hatua zinazofuata

Muda kuisha huacha matokeo ya uandishi yakiwa hayajulikani. Dumisha ufunguo uleule wa operesheni,
thibitisha rekodi ya mahali lengwa, na usitishe ikiwa ushahidi haupo au
unakutana na ushahidi unaokinzana. Mfano wa ndani unaonyesha urejeshaji wa programu tumizi, si
mwisho wa MCP wala utekelezaji kamili wa uzalishaji.

Iliyotangulia: [Mbinu bora za ukuzaji wa MCP](../README.md).
Inayofuata: [Uchunguzi kifani](../../09-CaseStudy/README.md).

## Marejeo

- [Vipimo vya MCP `2026-07-28`](https://modelcontextprotocol.io/specification/2026-07-28)
- [MCP `2026-07-28` mwongozo wa zana](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
- [Kiendelezi cha MCP Tasks](https://modelcontextprotocol.io/extensions/tasks/overview)
- [MCP `2026-07-28` usajili](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
- [MCP `2026-07-28` ubatilishaji](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/cancellation)
- [MCP `2026-07-28` rekodi ya mabadiliko](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
- [Vipimo vya JSON-RPC 2.0](https://www.jsonrpc.org/specification)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->