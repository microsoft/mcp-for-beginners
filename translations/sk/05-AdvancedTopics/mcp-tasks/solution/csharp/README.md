# Úlohy v C# (.NET)

Táto lekcia sa zameriava na [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Tento variant používa oficiálny
[`ModelContextProtocol.Extensions.Tasks`](https://www.nuget.org/packages/ModelContextProtocol.Extensions.Tasks/2.4.1)
balík namiesto ručného vytvárania rozšírenia. Najprv si prečítajte
[prehľad lekcie](../../README.md) ako prvý. Riešenie v jazyku [Python](../python/README.md)
je celé laboratórne cvičenie. Tento príklad je menší. Ukazuje aktiváciu na požiadanie, identifikátor úlohy
kontrolu stavu, zrušenie a spôsob naviazania každej úlohy na volajúceho, ktorý
ju vytvoril.

## Predpoklady

| Nástroj alebo balík | Verzia |
| --- | --- |
| .NET SDK | 10.0.404 (cieľ `net10.0`) |
| `ModelContextProtocol` | 2.4.1 |
| `ModelContextProtocol.Extensions.Tasks` | 2.4.1 |
| `Microsoft.Extensions.Hosting` | 10.0.15 |

Tasks je rozšírenie, preto sa dodáva vo vlastnom balíku. Základný
`ModelContextProtocol` balík ho neobsahuje.

## Súbory

| Súbor | Na čo slúži |
| --- | --- |
| `TasksReport.csproj` | Projekt a verzie jeho závislostí. |
| `ReportTools.cs` | Pomalý `generate_report` nástroj. O úlohách nevie. |
| `OwnedTaskStore.cs` | Obalový `IMcpTaskStore` obal, ktorý naviaže každú úlohu na volajúceho, ktorý ju vytvoril. |
| `Program.cs` | Server štandardného vstupu/výstupu. `AddReportServer` zaregistruje nástroj a zavolá `WithTasks(store)`. |
| `SelfTest.cs` | Päť akceptačných testov so skutočným SDK, spustených pomocou `--self-test`. |

## Spustenie autotestu

V tomto adresári:

```powershell
dotnet run -- --self-test
```

Kód ukončenia je `0` iba vtedy, keď prejdú všetky kontroly. Očakávajte tento výstup. ID úloh
sa pri každom spustení líšia.

```text
PASS opt-in required: server advertises the extension, but a request without it gets resultType 'complete' inline and no task
PASS task handle and polling: resultType 'task' handle 122b7836…; tasks/get saw Working -> Completed; result matches the inline report
PASS cancel intent: tasks/cancel acknowledged, status reached cancelled, the tool saw its token fire; a completed task stays completed
PASS different caller denied: Bob's tasks/get and tasks/cancel got -32602 'Request failed (remote): Unknown task: '9760939e3786400d922175c6712c0bce'', same as a missing ID; Alice's task still completed
PASS stdio server: a separate server process created, polled and completed a task; an unknown ID gave -32602
PASS Tasks self-test: 5 checks, protocol 2026-07-28, ModelContextProtocol.Extensions.Tasks 2.4.1.
```

Prvé štyri kontroly prepájajú dvoch volajúcich, Alice a Boba, cez prúdy v pamäti. Každý volajúci má vlastnú inštanciu servera, ale obaja zdieľajú jedno úložisko úloh
ako dvaja prihlásení používatelia jednej inštalácie. Posledná kontrola spustí tento
program ako server štandardného vstupu/výstupu v podriadenom procese.
Každý klient nastavuje

na `McpClientOptions.ProtocolVersion` verziu, takže `2026-07-28`server, ktorý podporuje iba staršiu revíziu, zlyhá. Neskúsi
použiť staršiu verziu.
Spustenie servera

## Bez

, program funguje ako MCP server štandardného vstupu/výstupu. Nasmerujte naň hostiteľa MCP `--self-test`takto:
Záznamy sa zapisujú na štandardný chybový výstup, pretože štandardný výstup prenáša správy JSON-RPC.

```powershell
dotnet run --project 05-AdvancedTopics/mcp-tasks/solution/csharp
```

Ako to funguje

## Server sa aktivuje raz:

sprístupňuje

```csharp
services.AddMcpServer()
    .WithTools<ReportTools>()
    .WithTasks(store);
```

`WithTasks` rozšírenie a `io.modelcontextprotocol/tasks` obsluhuje
a `tasks/get`, `tasks/update`. Predvolene možno každý nástroj `tasks/cancel`spustiť ako úlohu. Volanie sa zmení na úlohu iba vtedy, keď požiadavka výslovne požiada o aktiváciu:
nepožiada o aktiváciu, takže výsledok sa vráti priamo spolu s

- `CallToolAsync` pridá rozšírenie do požiadavky. Server vráti
  `resultType: "complete"`.
- `CallToolAsTaskAsync` objekt
  so stavom `CreateTaskResult` , ID úlohy a interval kontroly, potom `resultType: "task"`spustí nástroj na pozadí.
  vracia
- `GetTaskAsync(taskId)` kým úloha nedosiahne stav `working` , alebo
  `completed`, `failed`. Medzi volaniami počkajte. `cancelled`iba vyjadruje, že chcete úlohu zastaviť. Pokračujte `PollIntervalMs` v kontrolovaní stavu, kým sa nezobrazí konečný stav. Úloha, ktorá sa už dokončila, si zachová svoj
- `CancelTaskAsync(taskId)` stav.
  Naviazanie úloh na volajúceho
  nesleduje, kto vytvoril úlohu. Každý

## klient, ktorý sa dozvie ID úlohy, si ju môže prečítať alebo zrušiť.

`InMemoryMcpTaskStore` obalí zdieľané úložisko raz pre každého volajúceho:
zaznamená volajúceho ako vlastníka. `OwnedTaskStore`
vráti

- `CreateTaskAsync` v prípade úlohy iného volajúceho. SDK potom
- `GetTaskAsync` odpovie `null` , rovnakou chybou ako pri chýbajúcom ID, takže
  nikto nemôže zisťovať ID úloh iných volajúcich. `-32602 Unknown task`a
  vyvolajú rovnakú chybu
- `SetCancelledAsync` v prípade úlohy iného volajúceho. `ResolveInputRequestsAsync` Zamietnutie zrušenia musí
  vyvolať výnimku

V SDK 2.4.1 obslužný kód **ignoruje**. chybu, ktorú `tasks/cancel` vráti. Potom zruší
prebiehajúcu prácu, ak táto práca beží na tej istej inštancii servera, a vždy `bool` potvrdí prijatie. Kontrola `SetCancelledAsync` zlyhá, ak úložisko ignoruje
volajúceho alebo vráti
namiesto vyvolania výnimky. `different caller denied` Obmedzenia
Úložisko v pamäti `false` Úlohy sa po reštarte nezachovajú. Riešenie v jazyku

## Python

- **ukazuje trvalé úložisko SQLite, ktoré.** obnoví úlohu v novom procese.
  [Identita volajúceho je pevne stanovený reťazec](../python/README.md) Server štandardného vstupu/výstupu má jedného lokálneho používateľa, preto
  server používa
- **. Pri HTTP odvodzujte volajúceho z.** overenej identity. Toto naviazanie HTTP je
  NEOVERENÉ `local:stdio`v tomto príklade
  ho tento príklad neimplementuje ani netestuje. **Aktualizujte oba balíky spoločne**: Verzia 2.4.1 závisí presne od
  , preto pripnite
- **oba balíky na rovnakú verziu. Pred aktualizáciou si prečítajte.** `ModelContextProtocol.Extensions.Tasks`
  poznámky k vydaniu `ModelContextProtocol` 2.4.1 (`[2.4.1]`).
  Najprv aktualizujte klientov
  [Od verzie 2.4.1 výsledky Tasks vždy obsahujú](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.1)
  , pričom neobmedzená životnosť sa odosiela ako
- **. Klienti Tasks.** vo verzii 2.4.0 nedokážu prečítať túto hodnotu
  `ttlMs`Tento server nastavuje `"ttlMs": null`na 15 minút, takže odosiela číselnú hodnotu.
  2.4.1 závisí presne od `null`
  ([#2067](https://github.com/modelcontextprotocol/csharp-sdk/pull/2067)).
  2.4.1 `DefaultTimeToLive` na 15 minút, takže odosiela číselnú hodnotu.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->