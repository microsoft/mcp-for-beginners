# Úlohy v C# (.NET)

Tato lekce se zaměřuje na [specifikaci MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Tato varianta používá oficiální
[`ModelContextProtocol.Extensions.Tasks`](https://www.nuget.org/packages/ModelContextProtocol.Extensions.Tasks/2.4.1)
balíček namísto ručního psaní rozšíření. Nejprve si přečtěte
[přehled lekce](../../README.md) . Řešení v [Pythonu](../python/README.md)
je kompletní praktické cvičení. Toto je menší příklad. Ukazuje výslovné zapnutí, obsluhu úlohy
task handle, dotazování na stav, zrušení a navázání každé úlohy na volajícího, který ji
vytvořil.

## Požadavky

| Nástroj nebo balíček | Verze |
| --- | --- |
| Sada .NET SDK | 10.0.404 (cíl `net10.0`) |
| `ModelContextProtocol` | 2.4.1 |
| `ModelContextProtocol.Extensions.Tasks` | 2.4.1 |
| `Microsoft.Extensions.Hosting` | 10.0.15 |

Tasks je rozšíření, takže se dodává ve vlastním balíčku. Základní
`ModelContextProtocol` balíček ho neobsahuje.

## Soubory

| Soubor | K čemu slouží |
| --- | --- |
| `TasksReport.csproj` | Projekt a jeho připnuté verze balíčků. |
| `ReportTools.cs` | Pomalý `generate_report` nástroj. O úlohách nic neví. |
| `OwnedTaskStore.cs` | Obal `IMcpTaskStore` který naváže každou úlohu na volajícího, který ji vytvořil. |
| `Program.cs` | Server stdio. `AddReportServer` registruje nástroj a volá `WithTasks(store)`. |
| `SelfTest.cs` | Pět akceptačních testů proti skutečné sadě SDK, spouštěných pomocí `--self-test`. |

## Spuštění autotestu

V tomto adresáři:

```powershell
dotnet run -- --self-test
```

Ukončovací kód je `0` pouze tehdy, když projdou všechny testy. Očekávejte tento výstup. ID úloh
se při každém spuštění liší.

```text
PASS opt-in required: server advertises the extension, but a request without it gets resultType 'complete' inline and no task
PASS task handle and polling: resultType 'task' handle 122b7836…; tasks/get saw Working -> Completed; result matches the inline report
PASS cancel intent: tasks/cancel acknowledged, status reached cancelled, the tool saw its token fire; a completed task stays completed
PASS different caller denied: Bob's tasks/get and tasks/cancel got -32602 'Request failed (remote): Unknown task: '9760939e3786400d922175c6712c0bce'', same as a missing ID; Alice's task still completed
PASS stdio server: a separate server process created, polled and completed a task; an unknown ID gave -32602
PASS Tasks self-test: 5 checks, protocol 2026-07-28, ModelContextProtocol.Extensions.Tasks 2.4.1.
```

První čtyři testy propojí dva volající, Alice a Boba, pomocí streamů
v paměti. Každý volající dostane vlastní instanci serveru, ale oba sdílejí jedno úložiště
úloh, podobně jako dva přihlášení uživatelé jedné instalace. Poslední test spustí tento
program jako server stdio v podřízeném procesu.

Každý klient připíná `McpClientOptions.ProtocolVersion` na `2026-07-28`, takže
server, který podporuje pouze starší revizi, při spuštění selže. Nevrací se
ke starší verzi.

## Spuštění serveru

Bez `--self-test`je program serverem MCP stdio. Připojte k němu hostitele MCP:
k němu:

```powershell
dotnet run --project 05-AdvancedTopics/mcp-tasks/solution/csharp
```

Protokolové zprávy JSON-RPC se posílají přes stdout, takže protokoly se zapisují na stderr.

## Jak to funguje

Server zapne rozšíření jednou:

```csharp
services.AddMcpServer()
    .WithTools<ReportTools>()
    .WithTasks(store);
```

`WithTasks` oznamuje `io.modelcontextprotocol/tasks` rozšíření a
obsluhuje `tasks/get`, `tasks/update`a `tasks/cancel`. Ve výchozím nastavení může každý nástroj běžet jako úloha. Volání se změní v úlohu pouze tehdy, když to požadavek výslovně vyžaduje:
můžete spustit jako úlohu. Volání se změní v úlohu pouze tehdy, když to požadavek výslovně vyžaduje:

- `CallToolAsync` nezapíná úlohu, takže se výsledek vrátí přímo spolu s
  `resultType: "complete"`.
- `CallToolAsTaskAsync` přidá rozšíření do požadavku. Server vrátí
  odpověď `CreateTaskResult` obsahující `resultType: "task"`, ID úlohy a interval dotazování na stav, a poté nástroj spustí na pozadí.
  interval dotazování na stav, a poté nástroj spustí na pozadí.
- `GetTaskAsync(taskId)` vrací `working` dokud úloha nedosáhne stavu
  `completed`, `failed`, nebo `cancelled`. Mezi voláními vyčkejte `PollIntervalMs` mezi voláními.
- `CancelTaskAsync(taskId)` pouze vyjadřuje požadavek na zastavení úlohy. Pokračujte v
  dotazování na stav, dokud nezískáte konečný stav. Již dokončená úloha si svůj stav
  zachová.

## Navázání úloh na volajícího

`InMemoryMcpTaskStore` nesleduje, kdo úlohu vytvořil. Samo o sobě umožňuje každému
klientovi, který zjistí ID úlohy, tuto úlohu přečíst nebo zrušit. `OwnedTaskStore`
obalí sdílené úložiště jednou pro každého volajícího:

- `CreateTaskAsync` zaznamenává volajícího jako vlastníka.
- `GetTaskAsync` vrací `null` pro úlohu jiného volajícího. SDK pak
  odpovídá `-32602 Unknown task`, což je stejná chyba jako u neexistujícího ID, takže
  nikdo nemůže zjišťovat ID úloh jiných volajících.
- `SetCancelledAsync` a `ResolveInputRequestsAsync` vyvolají stejnou chybu
  pro úlohu jiného volajícího.

Odmítnutí zrušení musí **vyvolat výjimku**. V SDK 2.4.1 obsluha `tasks/cancel` ignoruje
hodnotu `bool` , kterou `SetCancelledAsync` vrací. Poté zruší
probíhající práci, pokud běží ve stejné instanci serveru, a vždy
potvrdí přijetí. Test `different caller denied` selže, pokud úložiště ignoruje
volajícího nebo místo vyvolání výjimky vrátí `false` výsledek.

## Omezení

- **Úložiště v paměti.** Úlohy nepřežijí restart. Řešení v
  [Pythonu](../python/README.md) ukazuje trvalé úložiště SQLite, které
  obnoví úlohu v novém procesu.
- **Identita volajícího je pevně daný řetězec.** stdio má jednoho místního uživatele, takže
  server používá `local:stdio`. Přes HTTP odvozujte volajícího z
  ověřené identity. Tato vazba přes HTTP je **NEOVĚŘENÁ**: tato ukázka
  ji neimplementuje ani netestuje.
- **Aktualizujte oba balíčky současně.** `ModelContextProtocol.Extensions.Tasks`
  2.4.1 závisí přesně na verzi `ModelContextProtocol` 2.4.1 (`[2.4.1]`), proto připněte
  oba balíčky ke stejné verzi. Před aktualizací si přečtěte
  [poznámky k vydání](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.1)
  .
- **Nejprve aktualizujte klienty.** Od verze 2.4.1 výsledky Tasks vždy obsahují
  `ttlMs`, přičemž neomezená doba platnosti se odesílá jako `"ttlMs": null`. Klienti Tasks
  ve verzi 2.4.0 tuto hodnotu nedokážou přečíst `null`
  ([#2067](https://github.com/modelcontextprotocol/csharp-sdk/pull/2067)).
  Tento server nastavuje `DefaultTimeToLive` na 15 minut, takže odesílá číselnou hodnotu.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->