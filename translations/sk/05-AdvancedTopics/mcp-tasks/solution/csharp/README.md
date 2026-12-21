# Úlohy v jazyku C# (.NET)

Táto lekcia je určená pre [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Tento variant používa oficiálny
[`ModelContextProtocol.Extensions.Tasks`](https://www.nuget.org/packages/ModelContextProtocol.Extensions.Tasks/2.4.1)
balík namiesto ručného písania rozšírenia. Najprv si prečítajte
[prehľad lekcie](../../README.md) ako prvé. Riešenie v jazyku [Python](../python/README.md)
predstavuje kompletné laboratórne cvičenie. Toto je menší príklad. Ukazuje zapnutie na požiadanie, obslužný prvok úlohy, kontrolovanie stavu, zrušenie a spôsob naviazania každej úlohy na volajúceho, ktorý
vytvoril
ju.

## Požiadavky

| Nástroj alebo balík | Verzia |
| --- | --- |
| Súprava SDK pre .NET | 10.0.404 (cieľová verzia `net10.0`) |
| `ModelContextProtocol` | 2.4.1 |
| `ModelContextProtocol.Extensions.Tasks` | 2.4.1 |
| `Microsoft.Extensions.Hosting` | 10.0.15 |

Tasks je rozšírenie, preto sa dodáva vo vlastnom balíku. Základný
`ModelContextProtocol` balík ho neobsahuje.

## Súbory

| Súbor | Čo robí |
| --- | --- |
| `TasksReport.csproj` | Projekt a jeho pripnuté verzie balíkov. |
| `ReportTools.cs` | Pomalý `generate_report` nástroj. O úlohách nič nevie. |
| `OwnedTaskStore.cs` | Obalový `IMcpTaskStore` prvok, ktorý naviaže každú úlohu na volajúceho, ktorý ju vytvoril. |
| `Program.cs` | Server stdio. `AddReportServer` registruje nástroj a volá `WithTasks(store)`. |
| `SelfTest.cs` | Päť akceptačných kontrol voči skutočnej súprave SDK, spúšťaných pomocou `--self-test`. |

## Spustenie samotestu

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

Prvé štyri kontroly prepájajú dvoch volajúcich, Alicu a Boba, cez prúdy v pamäti.
Každý volajúci dostane vlastnú inštanciu servera, ale obaja zdieľajú jedno úložisko
úloh, podobne ako dvaja prihlásení používatelia jednej nasadenej aplikácie. Posledná kontrola spustí tento
program ako server stdio v podriadenom procese.

Každý klient pripína `McpClientOptions.ProtocolVersion` k `2026-07-28`, takže
server, ktorý podporuje iba staršiu revíziu, spôsobí zlyhanie spustenia. Neprepne sa
späť na staršiu verziu.

## Spustenie servera

Bez `--self-test`je program serverom MCP stdio. Nasmerujte naň hostiteľa MCP
:

```powershell
dotnet run --project 05-AdvancedTopics/mcp-tasks/solution/csharp
```

Záznamy sa zapisujú na stderr, pretože stdout prenáša správy JSON-RPC.

## Ako to funguje

Server zapne podporu jediný raz:

```csharp
services.AddMcpServer()
    .WithTools<ReportTools>()
    .WithTasks(store);
```

`WithTasks` inzeruje `io.modelcontextprotocol/tasks` rozšírenie a
poskytuje `tasks/get`, `tasks/update`a `tasks/cancel`. Predvolene môže každý nástroj
bežať ako úloha. Volanie sa zmení na úlohu, iba ak to požaduje požiadavka:

- `CallToolAsync` podporu nezapne, takže výsledok sa vráti priamo spolu s
  `resultType: "complete"`.
- `CallToolAsTaskAsync` pridá do požiadavky rozšírenie. Server vráti
  odpoveď `CreateTaskResult` obsahujúcu `resultType: "task"`, ID úlohy a interval medzi kontrolami stavu, a potom spustí nástroj na pozadí.
  intervalom medzi kontrolami stavu, a potom spustí nástroj na pozadí.
- `GetTaskAsync(taskId)` vráti `working` až kým úloha nedosiahne stav
  `completed`, `failed`alebo `cancelled`. Medzi volaniami `PollIntervalMs` počkajte.
- `CancelTaskAsync(taskId)` iba vyjadruje požiadavku na zastavenie úlohy. Pokračujte
  v kontrolovaní stavu, kým sa nezobrazí konečný stav. Už dokončená úloha si ponechá svoj
  stav.

## Naviazanie úloh na volajúceho

`InMemoryMcpTaskStore` nesleduje, kto úlohu vytvoril. Samostatne môže každý
klient, ktorý pozná ID úlohy, túto úlohu čítať alebo zrušiť. `OwnedTaskStore`
raz obalí zdieľané úložisko pre každého volajúceho:

- `CreateTaskAsync` zaznamená volajúceho ako vlastníka.
- `GetTaskAsync` vráti `null` pre úlohu iného volajúceho. Súprava SDK potom
  odpovie `-32602 Unknown task`, čo je rovnaká chyba ako pri chýbajúcom ID, takže
  nikto nemôže zisťovať ID úloh iných volajúcich.
- `SetCancelledAsync` a `ResolveInputRequestsAsync` vyvolajú rovnakú chybu
  pri úlohe iného volajúceho.

Odmietnutie zrušenia musí **vyvolať výnimku**. V SDK 2.4.1 `tasks/cancel` obslužná rutina
ignoruje `bool` ktorú `SetCancelledAsync` vráti. Potom zruší
prebiehajúcu prácu, ak táto práca beží na tej istej inštancii servera, a vždy
potvrdí prijatie. Kontrola `different caller denied` zlyhá, ak úložisko ignoruje
volajúceho alebo vráti `false` namiesto vyvolania výnimky.

## Obmedzenia

- **Úložisko v pamäti.** Úlohy sa po reštarte nezachovajú. Riešenie v jazyku
  [Python](../python/README.md) ukazuje trvalé úložisko SQLite, ktoré
  obnoví úlohu v novom procese.
- **Identita volajúceho je pevne zadaný reťazec.** stdio má jedného lokálneho používateľa, preto
  server používa `local:stdio`. Pri HTTP odvoďte volajúceho z
  overenej identity. Toto naviazanie pri HTTP je **NEOVERENÉ**: táto ukážka
  ho ani neimplementuje, ani netestuje.
- **Aktualizujte oba balíky súčasne.** `ModelContextProtocol.Extensions.Tasks`
  2.4.1 závisí presne od `ModelContextProtocol` 2.4.1 (`[2.4.1]`), preto pripnite
  oba balíky na rovnakú verziu. Pred aktualizáciou si prečítajte
  [poznámky k vydaniu](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.1)
  .
- **Najprv aktualizujte klientov.** Od verzie 2.4.1 výsledky Tasks vždy obsahujú
  `ttlMs`a neobmedzená životnosť sa odosiela ako `"ttlMs": null`. Klienti Tasks
  vo verzii 2.4.0 nedokážu prečítať `null`
  ([#2067](https://github.com/modelcontextprotocol/csharp-sdk/pull/2067)).
  Tento server nastavuje `DefaultTimeToLive` na 15 minút, takže odosiela číselnú hodnotu.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->