# Feladatok C# (.NET)

Ez a lecke az [MCP 2026-07-28-as specifikációt](https://modelcontextprotocol.io/specification/2026-07-28).

Ez a változat a hivatalos
[`ModelContextProtocol.Extensions.Tasks`](https://www.nuget.org/packages/ModelContextProtocol.Extensions.Tasks/2.4.1)
csomagot használja a bővítmény kézi megírása helyett. Először olvassa el a
[lecke áttekintését](../../README.md) először. A [Python-megoldás](../python/README.md)
a teljes laborfeladat. Ez egy kisebb példa. Bemutatja az opt-in működést, a feladat
kezelőjét, a lekérdezést, a megszakítást, valamint azt, hogyan rendelhető hozzá minden feladat ahhoz a hívóhoz, aki
létrehozta.

## Előfeltételek

| Eszköz vagy csomag | Verzió |
| --- | --- |
| .NET SDK | 10.0.404 (célverzió `net10.0`) |
| `ModelContextProtocol` | 2.4.1 |
| `ModelContextProtocol.Extensions.Tasks` | 2.4.1 |
| `Microsoft.Extensions.Hosting` | 10.0.15 |

A Tasks egy bővítmény, ezért külön csomagban érhető el. Az alapvető
`ModelContextProtocol` csomag nem tartalmazza.

## Fájlok

| Fájl | Mire szolgál |
| --- | --- |
| `TasksReport.csproj` | A projekt és a csomagverziók rögzítései. |
| `ReportTools.cs` | A lassú `generate_report` eszköz. Nem ismeri a feladatokat. |
| `OwnedTaskStore.cs` | Egy `IMcpTaskStore` burkoló, amely minden feladatot a létrehozó hívóhoz rendel. |
| `Program.cs` | A stdio-kiszolgáló. `AddReportServer` regisztrálja az eszközt, és meghívja `WithTasks(store)`. |
| `SelfTest.cs` | Öt elfogadási ellenőrzés a valódi SDK-val, a következővel futtatva: `--self-test`. |

## Önteszt futtatása

Ebben a könyvtárban:

```powershell
dotnet run -- --self-test
```

A kilépési kód `0` csak akkor 0, ha minden ellenőrzés sikeres. Ilyen kimenetre számítson. A feladatazonosítók
minden futtatáskor eltérnek.

```text
PASS opt-in required: server advertises the extension, but a request without it gets resultType 'complete' inline and no task
PASS task handle and polling: resultType 'task' handle 122b7836…; tasks/get saw Working -> Completed; result matches the inline report
PASS cancel intent: tasks/cancel acknowledged, status reached cancelled, the tool saw its token fire; a completed task stays completed
PASS different caller denied: Bob's tasks/get and tasks/cancel got -32602 'Request failed (remote): Unknown task: '9760939e3786400d922175c6712c0bce'', same as a missing ID; Alice's task still completed
PASS stdio server: a separate server process created, polled and completed a task; an unknown ID gave -32602
PASS Tasks self-test: 5 checks, protocol 2026-07-28, ModelContextProtocol.Extensions.Tasks 2.4.1.
```

Az első négy ellenőrzés két hívót, Alice-t és Bobot kapcsol össze memóriabeli
adatfolyamokon keresztül. Mindkét hívó saját kiszolgálópéldányt kap, de egyetlen feladattárolót
használnak közösen, ahogy egy telepítés két bejelentkezett felhasználója. Az utolsó ellenőrzés ezt a
programot indítja el stdio-kiszolgálóként egy gyermekfolyamatban.

Minden kliens a `McpClientOptions.ProtocolVersion` verzióhoz rögzíti magát `2026-07-28`, ezért egy
kiszolgáló, amely csak egy régebbi verziót támogat, megbukik a futtatás során. Nem áll vissza
egy régebbi verzióra.

## A kiszolgáló futtatása

Enélkül `--self-test`a program stdio MCP-kiszolgálóként működik. Irányítson rá egy MCP-gazdagépet:
erre:

```powershell
dotnet run --project 05-AdvancedTopics/mcp-tasks/solution/csharp
```

A naplók a stderr kimenetre kerülnek, mert a stdout az JSON-RPC-üzeneteket továbbítja.

## Működése

A kiszolgáló egyszer engedélyezi a bővítményt:

```csharp
services.AddMcpServer()
    .WithTools<ReportTools>()
    .WithTasks(store);
```

`WithTasks` hirdeti meg a `io.modelcontextprotocol/tasks` bővítményt, és
kiszolgálja a `tasks/get`, `tasks/update`és a `tasks/cancel`végpontot. Alapértelmezés szerint minden eszköz
futtatható feladatként. A hívás csak akkor válik feladattá, ha a kérés kifejezetten ezt kéri:

- `CallToolAsync` nem kéri ezt, ezért az eredmény beágyazva érkezik vissza a
  `resultType: "complete"`.
- `CallToolAsTaskAsync` hozzáadja a bővítményt a kéréshez. A kiszolgáló egy
  állapotú `CreateTaskResult` választ ad vissza, amely tartalmazza a `resultType: "task"`értéket, a feladatazonosítót és a lekérdezési
  időközt, majd a háttérben futtatja az eszközt.
- `GetTaskAsync(taskId)` mindaddig ezt adja vissza, `working` amíg a feladat el nem éri a
  `completed`, `failed`állapotot, vagy a `cancelled`állapotot. A hívások között `PollIntervalMs` várjon.
- `CancelTaskAsync(taskId)` csak azt jelzi, hogy le szeretné állítani a feladatot. A végső állapot megtekintéséhez folytassa a
  lekérdezést. A már befejeződött feladat megőrzi az
  állapotát.

## Feladatok hozzárendelése a hívóhoz

`InMemoryMcpTaskStore` nem tartja nyilván, hogy ki hozott létre egy feladatot. Önmagában bármely
olyan kliens, amely megtudja a feladatazonosítót, elolvashatja vagy megszakíthatja a feladatot. `OwnedTaskStore`
egyszer, hívónként burkolja be a közös tárolót:

- `CreateTaskAsync` rögzíti a hívót tulajdonosként.
- `GetTaskAsync` választ ad vissza `null` egy másik hívó feladatára. Az SDK ezután
  a `-32602 Unknown task`válasszal reagál — ugyanazzal a hibával, mint hiányzó azonosító esetén —, így
  senki sem tudja felderíteni más hívók feladatazonosítóit.
- `SetCancelledAsync` és a `ResolveInputRequestsAsync` ugyanazt a hibát dobja
  egy másik hívó feladata esetén.

A megszakítás megtagadásának **hibát kell dobnia**. Az SDK 2.4.1-ben a `tasks/cancel` kezelő
figyelmen kívül hagyja a `bool` által `SetCancelledAsync` visszaadott értéket. Ezután megszakítja a
futó műveletet, ha az ugyanazon a kiszolgálópéldányon fut, és mindig
nyugtázza a kérést. Az `different caller denied` ellenőrzés sikertelen, ha a tároló figyelmen kívül hagyja
a hívót, vagy dobás helyett `false` értéket ad vissza.

## Korlátozások

- **Memóriabeli tároló.** A feladatok nem maradnak meg újraindítás után. A
  [Python-megoldás](../python/README.md) egy tartós SQLite-tárolót mutat be, amely
  új folyamatból folytatja a feladatot.
- **A hívóazonosító egy rögzített karakterlánc.** A stdio esetén egyetlen helyi felhasználó van, ezért a
  kiszolgáló a következőt használja: `local:stdio`. HTTP-n keresztül a hívót a
  hitelesített felhasználó alapján kell meghatározni. Ez a HTTP-s hozzárendelés **NINCS ELLENŐRIZVE**: ezt a mintát
  nem valósítja meg és nem is teszteli.
- **A két csomagot együtt frissítse.** `ModelContextProtocol.Extensions.Tasks`
  A 2.4.1 pontosan ettől függ: `ModelContextProtocol` 2.4.1 (`[2.4.1]`), ezért rögzítse
  mindkét csomagot ugyanarra a verzióra. Frissítés előtt olvassa el a
  [kiadási megjegyzéseket](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.1)
  .
- **Először a klienseket frissítse.** A 2.4.1-es verziótól kezdve a Tasks eredményei mindig tartalmazzák a
  `ttlMs`értéket, a korlátlan élettartamot pedig `"ttlMs": null`értékként küldik. A Tasks-kliensek
  a 2.4.0-s verzióban nem tudják beolvasni ezt `null`
  ([#2067](https://github.com/modelcontextprotocol/csharp-sdk/pull/2067)).
  A kiszolgáló a következő értéket állítja be: `DefaultTimeToLive` 15 perc, ezért számot küld.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->