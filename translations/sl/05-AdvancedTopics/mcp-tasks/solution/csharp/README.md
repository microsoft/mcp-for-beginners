# Opravila v C# (.NET)

Ta lekcija sledi [specifikaciji MCP z dne 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ta različica uporablja uradni
[`ModelContextProtocol.Extensions.Tasks`](https://www.nuget.org/packages/ModelContextProtocol.Extensions.Tasks/2.4.1)
paket namesto ročnega pisanja razširitve. Najprej preberite
[pregled lekcije](../../README.md) . Celotna [rešitev v Pythonu](../python/README.md)
je celotna praktična vaja. Ta različica je krajši primer. Prikazuje izrecno vključitev, ročico opravila, preverjanje stanja, preklic in povezovanje vsakega opravila s klicateljem, ki ga je
ustvaril
.

## Predpogoji

| Orodje ali paket | Različica |
| --- | --- |
| SDK za .NET | 10.0.404 (cilj `net10.0`) |
| `ModelContextProtocol` | 2.4.1 |
| `ModelContextProtocol.Extensions.Tasks` | 2.4.1 |
| `Microsoft.Extensions.Hosting` | 10.0.15 |

Opravila so razširitev, zato so na voljo v ločenem paketu. Osnovni
`ModelContextProtocol` paket jih ne vključuje.

## Datoteke

| Datoteka | Kaj počne |
| --- | --- |
| `TasksReport.csproj` | Projekt in njegove zaklenjene različice paketov. |
| `ReportTools.cs` | Počasno `generate_report` orodje. O opravilih ne ve ničesar. |
| `OwnedTaskStore.cs` | Ovojni `IMcpTaskStore` program, ki vsako opravilo poveže s klicateljem, ki ga je ustvaril. |
| `Program.cs` | Strežnik stdio. `AddReportServer` registrira orodje in kliče `WithTasks(store)`. |
| `SelfTest.cs` | Pet preverjanj sprejemljivosti glede na pravi SDK, izvedenih z ukazom `--self-test`. |

## Zaženite samotestiranje

V tem imeniku:

```powershell
dotnet run -- --self-test
```

Izhodna koda je `0` 0 samo, če so vsa preverjanja uspešna. Pričakujte ta izpis. ID-ji opravil
se ob vsakem zagonu razlikujejo.

```text
PASS opt-in required: server advertises the extension, but a request without it gets resultType 'complete' inline and no task
PASS task handle and polling: resultType 'task' handle 122b7836…; tasks/get saw Working -> Completed; result matches the inline report
PASS cancel intent: tasks/cancel acknowledged, status reached cancelled, the tool saw its token fire; a completed task stays completed
PASS different caller denied: Bob's tasks/get and tasks/cancel got -32602 'Request failed (remote): Unknown task: '9760939e3786400d922175c6712c0bce'', same as a missing ID; Alice's task still completed
PASS stdio server: a separate server process created, polled and completed a task; an unknown ID gave -32602
PASS Tasks self-test: 5 checks, protocol 2026-07-28, ModelContextProtocol.Extensions.Tasks 2.4.1.
```

Prva štiri preverjanja povežejo dve stranki, Alice in Boba, prek tokov v pomnilniku. Vsaka stranka dobi svoj primerek strežnika, vendar obe uporabljata isto shrambo opravil, kot dva prijavljena uporabnika v eni namestitvi. Zadnje preverjanje zažene ta
program kot strežnik stdio v podrejenem procesu.
Vsak odjemalec zaklene različico na
zato strežnik, ki podpira samo starejšo revizijo, ne prestane zagona. Ne preide

na starejšo različico. `McpClientOptions.ProtocolVersion` Zaženite strežnik `2026-07-28`Brez
je program strežnik MCP stdio. Usmerite gostitelja MCP
nanj:

## Dnevniki se zapisujejo v stderr, ker stdout prenaša sporočila JSON-RPC.

Kako deluje `--self-test`Strežnik enkrat izrecno omogoči podporo:
oglašuje razširitev in

```powershell
dotnet run --project 05-AdvancedTopics/mcp-tasks/solution/csharp
```

jo ponuja

## , ter

. Privzeto se lahko vsako orodje

```csharp
services.AddMcpServer()
    .WithTools<ReportTools>()
    .WithTasks(store);
```

`WithTasks` izvaja kot opravilo. Klic postane opravilo samo, če zahteva to izrecno določa: `io.modelcontextprotocol/tasks` ne zahteva izrecne vključitve, zato se rezultat vrne neposredno skupaj z
razširitev doda zahtevi. Strežnik vrne `tasks/get`, `tasks/update`a `tasks/cancel`z ID-jem opravila in intervalom preverjanja stanja, nato pa orodje zažene v ozadju.
se vrne

- `CallToolAsync` dokler opravilo ne doseže
  `resultType: "complete"`.
- `CallToolAsTaskAsync` ali
  . Med klici počakajte. `CreateTaskResult` samo določa, da želite ustaviti opravilo. Še naprej `resultType: "task"`preverjajte stanje, da vidite končno stanje. Opravilo, ki se je že končalo, ohrani svoje
  stanje.
- `GetTaskAsync(taskId)` ne določa izrecne vključitve, zato se rezultat vrne neposredno skupaj z `working` razširitev doda zahtevi. Strežnik vrne
  `completed`, `failed`a `cancelled`z ID-jem opravila in intervalom preverjanja stanja, nato pa orodje zažene v ozadju. `PollIntervalMs` se vrne
- `CancelTaskAsync(taskId)` dokler opravilo ne doseže
  ali
  . Med klici počakajte.

## samo določa, da želite ustaviti opravilo. Še naprej

`InMemoryMcpTaskStore` preverjajte stanje, da vidite končno stanje. Opravilo, ki se je že končalo, ohrani svoje
stanje. `OwnedTaskStore`
Povežite opravila s klicateljem

- `CreateTaskAsync` ne beleži, kdo je ustvaril opravilo. Če je ne ovijemo, lahko vsak
- `GetTaskAsync` odjemalec, ki izve ID opravila, to opravilo prebere ali prekliče. `null` enkrat ovije skupno shrambo za vsakega klicatelja:
  zabeleži klicatelja kot lastnika. `-32602 Unknown task`vrne
  za opravilo drugega klicatelja. SDK nato
- `SetCancelledAsync` odgovori z `ResolveInputRequestsAsync` , enako napako kot pri neobstoječem ID-ju, zato
  nihče ne more preverjati, ali obstajajo ID-ji opravil drugih klicateljev.

in **sprožita isto napako**. za opravilo drugega klicatelja. `tasks/cancel` Zavrnitev preklica mora
sprožiti izjemo `bool` V SDK-ju 2.4.1 `SetCancelledAsync` obravnavalnik
prezre
ki jo `different caller denied` vrne. Nato prekliče
tekoče opravilo, če se to izvaja v istem primerku strežnika, in vedno `false` potrdi prejem. Preverjanje

## spodleti, če shramba prezre

- **klicatelja ali vrne.** namesto da bi sprožila izjemo.
  [Omejitve](../python/README.md) Shramba v pomnilniku
  Opravila se po ponovnem zagonu ne ohranijo. Rešitev v
- **Pythonu.** prikazuje trajno shrambo SQLite, ki
  nadaljuje opravilo v novem procesu. `local:stdio`Identiteta klicatelja je fiksen niz
  stdio ima enega lokalnega uporabnika, zato **strežnik uporablja**: . Pri HTTP določite klicatelja na podlagi
  preverjene identitete. Ta vezava HTTP ima status
- **UNVERIFIED.** `ModelContextProtocol.Extensions.Tasks`
  in v tem primeru ni implementirana niti preizkušena. `ModelContextProtocol` 2.4.1 (`[2.4.1]`)Oba paketa nadgradite hkrati
  2.4.1 je odvisen natanko od
  [, zato zaklenite](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.1)
  oba na isto različico. Pred nadgradnjo preberite
- **opombe ob izdaji.** .
  `ttlMs`Najprej nadgradite odjemalce `"ttlMs": null`Od različice 2.4.1 naprej rezultati opravil vedno vključujejo
  , neomejena življenjska doba pa je poslana kot `null`
  ([#2067](https://github.com/modelcontextprotocol/csharp-sdk/pull/2067)).
  . Odjemalci opravil `DefaultTimeToLive` v različici 2.4.0 tega ne morejo prebrati. Ta strežnik nastavi vrednost na 15 minut, zato pošlje število.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->