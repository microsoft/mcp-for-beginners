# Tasks katika C## (.NET)

Somo hili linalenga [Vipimo vya MCP vya 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Toleo hili linatumia
[`ModelContextProtocol.Extensions.Tasks`](https://www.nuget.org/packages/ModelContextProtocol.Extensions.Tasks/2.4.1)
kifurushi rasmi badala ya kuandika kiendelezi mwenyewe. Soma
[muhtasari wa somo](../../README.md) kwanza. Suluhisho la [Python](../python/README.md)
ndilo maabara kamili. Huu ni mfano mdogo zaidi. Unaonyesha kuwezesha kwa hiari, kishikio cha task,
uchunguzi wa hali, kughairi, na jinsi ya kuhusisha kila task na mpigaji simu ambaye
aliunda.

## Mahitaji ya awali

| Zana au kifurushi | Toleo |
| --- | --- |
| SDK ya .NET | 10.0.404 (lengwa `net10.0`) |
| `ModelContextProtocol` | 2.4.1 |
| `ModelContextProtocol.Extensions.Tasks` | 2.4.1 |
| `Microsoft.Extensions.Hosting` | 10.0.15 |

Tasks ni kiendelezi, kwa hiyo husafirishwa katika kifurushi chake chenyewe. Kifurushi cha msingi
`ModelContextProtocol` hakikijumuishi.

## Faili

| Faili | Kazi yake |
| --- | --- |
| `TasksReport.csproj` | Mradi na matoleo maalumu ya vifurushi vyake. |
| `ReportTools.cs` | zana ya `generate_report` polepole. Haina ufahamu wa Tasks. |
| `OwnedTaskStore.cs` | Kifurushi cha `IMcpTaskStore` kufunga kila task kwa mpigaji simu aliyeiunda. |
| `Program.cs` | Seva ya stdio `AddReportServer` husajili zana na kuita `WithTasks(store)`. |
| `SelfTest.cs` | ukaguzi tano wa kukubali dhidi ya SDK halisi, unaoendeshwa kwa kutumia `--self-test`. |

## Endesha jaribio la kujipima

Katika saraka hii:

```powershell
dotnet run -- --self-test
```

Msimbo wa kutoka ni `0` tu ikiwa kila ukaguzi utafaulu. Tarajia matokeo haya. Vitambulisho vya Task
hutofautiana katika kila utekelezaji.

```text
PASS opt-in required: server advertises the extension, but a request without it gets resultType 'complete' inline and no task
PASS task handle and polling: resultType 'task' handle 122b7836…; tasks/get saw Working -> Completed; result matches the inline report
PASS cancel intent: tasks/cancel acknowledged, status reached cancelled, the tool saw its token fire; a completed task stays completed
PASS different caller denied: Bob's tasks/get and tasks/cancel got -32602 'Request failed (remote): Unknown task: '9760939e3786400d922175c6712c0bce'', same as a missing ID; Alice's task still completed
PASS stdio server: a separate server process created, polled and completed a task; an unknown ID gave -32602
PASS Tasks self-test: 5 checks, protocol 2026-07-28, ModelContextProtocol.Extensions.Tasks 2.4.1.
```

Ukaguzi minne ya kwanza huunganisha wapigaji simu wawili, Alice na Bob, kupitia mitiririko ya kumbukumbu ya ndani.
Kila mpigaji simu hupata mfano wake wa seva, lakini wote wanatumia hifadhi moja ya
tasks, kama watumiaji wawili walioingia kwenye utumaji mmoja. Ukaguzi wa mwisho huanzisha programu hii
kama seva ya stdio katika mchakato tanzu.

Kila mteja hufunga toleo lake la `McpClientOptions.ProtocolVersion` kwa `2026-07-28`, kwa hiyo seva
inayozungumza toleo la zamani pekee itafanya utekelezaji ushindwe. Haitatumia
toleo la zamani kama mbadala.

## Endesha seva

Bila `--self-test`, programu ni seva ya MCP ya stdio. Ielekeze seva pangishi ya MCP
kwenye seva hiyo:

```powershell
dotnet run --project 05-AdvancedTopics/mcp-tasks/solution/csharp
```

Kumbukumbu huandikwa kwenye stderr, kwa sababu stdout hubeba ujumbe wa JSON-RPC.

## Jinsi inavyofanya kazi

Seva hujiunga na kiendelezi mara moja:

```csharp
services.AddMcpServer()
    .WithTools<ReportTools>()
    .WithTasks(store);
```

`WithTasks` hutangaza kiendelezi cha `io.modelcontextprotocol/tasks` na
hutoa huduma ya `tasks/get`, `tasks/update`, na `tasks/cancel`Kwa chaguomsingi, kila zana
inaweza kuendeshwa kama task. Wito huwa task tu pale ombi linapochagua hilo:

- `CallToolAsync` haichagui kujiunga, kwa hiyo matokeo hurudishwa moja kwa moja pamoja na
  `resultType: "complete"`.
- `CallToolAsTaskAsync` huongeza kiendelezi kwenye ombi. Seva hurudisha
  jibu la `CreateTaskResult` lililo na `resultType: "task"`, kitambulisho cha task na muda wa kusubiri kabla ya kupiga kura tena, kisha huendesha zana chinichini.
  Muda wa kusubiri kati ya ukaguzi unaofuata, kisha huendesha zana chinichini.
- `GetTaskAsync(taskId)` hurudisha `working` mpaka task ifikie hali ya
  `completed`, `failed`, au `cancelled`. Subiri `PollIntervalMs` kati ya miito.
- `CancelTaskAsync(taskId)` huonyesha tu kwamba unataka task isimamishwe. Endelea
  kupiga kura ili kuona hali ya mwisho. Task ambayo tayari imekamilika hudumisha
  hali yake.

## Husisha Tasks na mpigaji simu

`InMemoryMcpTaskStore` haifuatilii aliyeunda task. Ikiwa itatumika peke yake, mteja yeyote
anayepata kitambulisho cha task anaweza kusoma au kughairi task hiyo. `OwnedTaskStore`
hufunga hifadhi ya pamoja mara moja kwa kila mpigaji simu:

- `CreateTaskAsync` humrekodi mpigaji simu kama mmiliki.
- `GetTaskAsync` hurudisha `null` kwa task ya mpigaji simu mwingine. Kisha SDK
  hujibu `-32602 Unknown task`, kosa lilelile kama kwa kitambulisho kisichopatikana, kwa hiyo
  hakuna anayeweza kuchunguza vitambulisho vya task vya wapigaji simu wengine.
- `SetCancelledAsync` na `ResolveInputRequestsAsync` hutupa kosa hilo hilo
  kwa task ya mpigaji simu mwingine.

Kukataa kughairi lazima **kutupwe**. Katika SDK 2.4.1, kidhibiti cha `tasks/cancel` handler
hupuuza `bool` kile ambacho `SetCancelledAsync` hurudisha. Kisha hughairi kazi
inayoendelea ikiwa kazi hiyo iko kwenye mfano huo wa seva, na daima
hukubali ombi. Ukaguzi wa `different caller denied` hushindwa ikiwa hifadhi inapuuza
mpigaji simu au hurudisha `false` badala ya kutupa kosa.

## Vikwazo

- **Hifadhi ya kumbukumbu.** Tasks haziendelei baada ya kuwasha upya. Suluhisho la
  [Python](../python/README.md) linaonyesha hifadhi ya SQLite inayodumu ambayo
  huendeleza task kutoka kwenye mchakato mpya.
- **Utambulisho wa mpigaji simu ni mfuatano usiobadilika.** stdio ina mtumiaji mmoja wa ndani, kwa hiyo
  seva hutumia `local:stdio`. Kupitia HTTP, pata mpigaji simu kutoka kwa
  mhusika aliyethibitishwa. Ufungamanisho huo wa HTTP **HAJATHIBITISHWA**: sampuli hii
  haiutekelezi wala kuujaribu.
- **Boresha vifurushi vyote viwili pamoja.** `ModelContextProtocol.Extensions.Tasks`
  2.4.1 inategemea hasa `ModelContextProtocol` 2.4.1 (`[2.4.1]`), kwa hiyo funga
  vyote kwenye toleo lilelile. Soma
  [maelezo ya toleo](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.1)
  kabla ya kuboresha.
- **Boresha wateja kwanza.** Kuanzia 2.4.1, matokeo ya Tasks hujumuisha kila wakati
  `ttlMs`, na muda usio na kikomo hutumwa kama `"ttlMs": null`. Wateja wa Tasks
  wa 2.4.0 hawawezi kusoma hiyo `null`
  ([#2067](https://github.com/modelcontextprotocol/csharp-sdk/pull/2067)).
  Seva hii huweka `DefaultTimeToLive` kuwa dakika 15, kwa hiyo hutuma nambari.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->