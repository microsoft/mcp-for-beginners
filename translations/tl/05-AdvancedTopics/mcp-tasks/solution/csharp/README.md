# Mga Task sa C# (.NET)

Itinutok ang araling ito sa [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ginagamit ng variant na ito ang opisyal na
[`ModelContextProtocol.Extensions.Tasks`](https://www.nuget.org/packages/ModelContextProtocol.Extensions.Tasks/2.4.1)
package sa halip na mano-manong isulat ang extension. Basahin muna ang
[pangkalahatang-ideya ng aralin](../../README.md) pagkatapos. Ang [solusyon sa Python](../python/README.md)
ang buong lab. Mas maliit na halimbawa ito. Ipinapakita nito ang pag-opt in, ang
task handle, pag-poll, pagkansela, at kung paano itali ang bawat task sa caller na
lumikha nito.

## Mga Kinakailangan

| Tool o package | Bersyon |
| --- | --- |
| .NET SDK | 10.0.404 (target `net10.0`) |
| `ModelContextProtocol` | 2.4.1 |
| `ModelContextProtocol.Extensions.Tasks` | 2.4.1 |
| `Microsoft.Extensions.Hosting` | 10.0.15 |

Extension ang Tasks kaya nasa sarili nitong package ito. Hindi kasama rito ang core
`ModelContextProtocol` package.

## Mga File

| File | Gamit nito |
| --- | --- |
| `TasksReport.csproj` | Ang proyekto at mga naka-pin na package nito. |
| `ReportTools.cs` | Ang mabagal na `generate_report` tool. Wala itong alam tungkol sa mga task. |
| `OwnedTaskStore.cs` | Isang `IMcpTaskStore` wrapper na nagtatali sa bawat task sa caller na lumikha nito. |
| `Program.cs` | Ang stdio server. `AddReportServer` nagrerehistro ng tool at tumatawag sa `WithTasks(store)`. |
| `SelfTest.cs` | Limang pagsusuri sa pagtanggap laban sa aktuwal na SDK, na pinapatakbo gamit ang `--self-test`. |

## Patakbuhin ang self-test

Sa direktoryong ito:

```powershell
dotnet run -- --self-test
```

Ang exit code ay `0` kapag pumasa lang ang lahat ng pagsusuri. Asahan ang output na ito. Nag-iiba ang mga task ID
sa bawat pagtakbo.

```text
PASS opt-in required: server advertises the extension, but a request without it gets resultType 'complete' inline and no task
PASS task handle and polling: resultType 'task' handle 122b7836…; tasks/get saw Working -> Completed; result matches the inline report
PASS cancel intent: tasks/cancel acknowledged, status reached cancelled, the tool saw its token fire; a completed task stays completed
PASS different caller denied: Bob's tasks/get and tasks/cancel got -32602 'Request failed (remote): Unknown task: '9760939e3786400d922175c6712c0bce'', same as a missing ID; Alice's task still completed
PASS stdio server: a separate server process created, polled and completed a task; an unknown ID gave -32602
PASS Tasks self-test: 5 checks, protocol 2026-07-28, ModelContextProtocol.Extensions.Tasks 2.4.1.
```

Ikinokonekta ng unang apat na pagsusuri ang dalawang caller, sina Alice at Bob, sa pamamagitan ng mga in-memory
stream. May sarili silang server instance, pero iisa ang task
store na ginagamit nila, gaya ng dalawang naka-sign-in na user sa iisang deployment. Sinisimulan ng huling pagsusuri ang programang ito bilang stdio server sa isang child process.
Ang

bawat client ay nagpi-pin ng `McpClientOptions.ProtocolVersion` sa `2026-07-28`, kaya mabibigo ang pagtakbo kapag mas lumang revision lang ang sinusuportahan ng
server. Hindi ito babalik sa mas lumang bersyon.
Ang

## Patakbuhin ang server

Kung wala ang `--self-test`, stdio MCP server ang program. Ituro rito ang isang MCP host
gaya nito:

```powershell
dotnet run --project 05-AdvancedTopics/mcp-tasks/solution/csharp
```

Napupunta sa stderr ang mga log dahil dala ng stdout ang mga mensaheng JSON-RPC.

## Paano ito gumagana

Isang beses lang nag-o-opt in ang server:

```csharp
services.AddMcpServer()
    .WithTools<ReportTools>()
    .WithTasks(store);
```

`WithTasks` inaanunsyo nito ang `io.modelcontextprotocol/tasks` extension at
nagsisilbi ito ng `tasks/get`, `tasks/update`, at `tasks/cancel`. Bilang default, maaaring patakbuhin bilang task ang bawat tool. Nagiging task lang ang isang tawag kapag nag-opt in ang kahilingan:
hindi nag-o-opt in, kaya direktang ibinabalik ang resulta kasama ng

- `CallToolAsync` idinadagdag ang extension sa kahilingan. Ibinabalik ng server ang
  `resultType: "complete"`.
- `CallToolAsTaskAsync` isang
  na may `CreateTaskResult` , isang task ID, at agwat ng pag-poll na `resultType: "task"`, saka pinapatakbo ang tool sa background.
  ibinabalik ang
- `GetTaskAsync(taskId)` hanggang sa umabot ang task sa `working` , o
  `completed`, `failed`. Maghintay `cancelled`sa pagitan ng mga tawag. `PollIntervalMs` nagsasaad lang na gusto mong ihinto ang task. Patuloy na
- `CancelTaskAsync(taskId)` mag-poll para makita ang huling status. Nanatili ang status ng task na natapos na.
  Hindi tinutukoy ng SDK kung sino ang lumikha ng task. Sa sarili nito, maaaring basahin o kanselahin ng sinumang
  client na nakaaalam ng task ID ang task na iyon.

## Itali ang mga task sa caller

`InMemoryMcpTaskStore` binabalot ang shared store nang isang beses para sa bawat caller:
itinatala nito ang caller bilang may-ari. `OwnedTaskStore`
ibinabalik ang

- `CreateTaskAsync` para sa task ng ibang caller. Pagkatapos, sinasagot ng SDK ang
- `GetTaskAsync` ng ibang caller `null` na may
  , ang kaparehong error na ibinibigay para sa nawawalang ID, kaya `-32602 Unknown task`walang makapagsisiyasat kung ano ang mga task ID ng ibang caller.
  at
- `SetCancelledAsync` nagbubunga ng kaparehong error `ResolveInputRequestsAsync` para sa task ng ibang caller.
  Dapat

ibato ng pagtanggi sa pagkansela ang **throw**. Sa SDK 2.4.1, hindi pinapansin ng `tasks/cancel` handler
ang `bool` ibinabalik ng `SetCancelledAsync` . Pagkatapos, kinakansela nito ang
kasalukuyang gawain kung nasa kaparehong server instance ang gawaing iyon, at palagi itong
nagbibigay-kumpirmasyon. Nabibigo ang `different caller denied` pagsusuri kung hindi pinapansin ng store ang
caller o ibinabalik nito ang `false` sa halip na mag-throw.

## Mga Limitasyon

- **In-memory store.** Hindi nananatili ang mga task kapag nag-restart. Ipinapakita ng
  [solusyon sa Python](../python/README.md) ang isang matibay na SQLite store na
  nagpapatuloy ng task mula sa bagong proseso.
- **Ang pagkakakilanlan ng caller ay isang nakapirming string.** iisa lang ang lokal na user sa stdio, kaya ginagamit ng
  server ang `local:stdio`. Sa HTTP, kunin ang caller mula sa
  na-authenticate na principal. Ang HTTP binding na iyon ay **HINDI BERIPIKADO**: at hindi
  ipinatutupad o sinusubok ng halimbawang ito.
- **Sabay na i-upgrade ang dalawang package.** `ModelContextProtocol.Extensions.Tasks`
  Ang 2.4.1 ay eksaktong nakadepende sa `ModelContextProtocol` 2.4.1 (`[2.4.1]`), kaya i-pin
  ang dalawa sa iisang bersyon. Basahin ang
  [mga tala ng release](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.1)
  bago mag-upgrade.
- **Unahin ang pag-upgrade sa mga client.** Simula sa 2.4.1, palaging kasama sa mga resulta ng Tasks ang
  `ttlMs`, at ipinapadala ang walang limitasyong tagal bilang `"ttlMs": null`. Hindi mabasa ng mga Tasks client
  sa 2.4.0 ang `null`
  ([#2067](https://github.com/modelcontextprotocol/csharp-sdk/pull/2067)).
  Itinatakda ng server na ito ang `DefaultTimeToLive` sa 15 minuto, kaya nagpapadala ito ng numero.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->