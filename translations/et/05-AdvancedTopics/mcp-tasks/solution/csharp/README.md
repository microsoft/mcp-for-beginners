# Ülesanded C#-is# (.NET)

See õppetund kasutab sihtmärgina [MCP spetsifikatsiooni 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

See variant kasutab ametlikku
[`ModelContextProtocol.Extensions.Tasks`](https://www.nuget.org/packages/ModelContextProtocol.Extensions.Tasks/2.4.1)
paketti laienduse käsitsi kirjutamise asemel. Lugege kõigepealt
[õppetunni ülevaadet](../../README.md) . [Pythoni lahendus](../python/README.md)
on kogu praktiline ülesanne. See näide on väiksem. See näitab lubamist, ülesande
käepidet, küsitlust, tühistamist ning seda, kuidas siduda iga ülesanne selle kutsujaga, kes selle
lõi.

## Eeltingimused

| Tööriist või pakett | Versioon |
| --- | --- |
| .NET SDK | 10.0.404 (sihtmärk `net10.0`) |
| `ModelContextProtocol` | 2.4.1 |
| `ModelContextProtocol.Extensions.Tasks` | 2.4.1 |
| `Microsoft.Extensions.Hosting` | 10.0.15 |

Tasks on laiendus, seega tarnitakse seda eraldi paketina. Põhi-
`ModelContextProtocol` pakett seda ei sisalda.

## Failid

| Fail | Funktsioon |
| --- | --- |
| `TasksReport.csproj` | Projekt ja selle pakettide fikseeritud versioonid. |
| `ReportTools.cs` | Aeglane `generate_report` tööriist. See ei tea ülesannetest midagi. |
| `OwnedTaskStore.cs` | Ülesande `IMcpTaskStore` ümbris, mis seob iga ülesande selle loonud kutsujaga. |
| `Program.cs` | stdio-server. `AddReportServer` registreerib tööriista ja kutsub välja `WithTasks(store)`. |
| `SelfTest.cs` | Viis vastuvõtukontrolli päris SDK vastu, käivitatakse käsuga `--self-test`. |

## Käivitage enesetest

Selles kataloogis:

```powershell
dotnet run -- --self-test
```

Väljumiskood on `0` ainult siis, kui kõik kontrollid läbivad. Oodatav väljund. Ülesannete ID-d
on igal käivitusel erinevad.

```text
PASS opt-in required: server advertises the extension, but a request without it gets resultType 'complete' inline and no task
PASS task handle and polling: resultType 'task' handle 122b7836…; tasks/get saw Working -> Completed; result matches the inline report
PASS cancel intent: tasks/cancel acknowledged, status reached cancelled, the tool saw its token fire; a completed task stays completed
PASS different caller denied: Bob's tasks/get and tasks/cancel got -32602 'Request failed (remote): Unknown task: '9760939e3786400d922175c6712c0bce'', same as a missing ID; Alice's task still completed
PASS stdio server: a separate server process created, polled and completed a task; an unknown ID gave -32602
PASS Tasks self-test: 5 checks, protocol 2026-07-28, ModelContextProtocol.Extensions.Tasks 2.4.1.
```

Esimesed neli kontrolli ühendavad kaks kutsujat, Alice'i ja Bobi, mälusiseste
voogude kaudu. Kumbki kutsuja saab oma serveri eksemplari, kuid mõlemad kasutavad üht ülesannete
hoidlat, nagu kaks sama juurutuse sisse logitud kasutajat. Viimane kontroll käivitab selle
programmi alamprotsessis stdio-serverina.

Iga klient fikseerib versiooni `McpClientOptions.ProtocolVersion` väärtusele `2026-07-28`, seega
server, mis toetab ainult vanemat redaktsiooni, põhjustab käivituse nurjumise. See ei lähe
tagasi vanemale versioonile.

## Käivitage server

Ilma `--self-test`-ta on programm stdio MCP-server. Suunake MCP host
sellele:

```powershell
dotnet run --project 05-AdvancedTopics/mcp-tasks/solution/csharp
```

Logid väljastatakse standardveavoogu, sest standardväljund kannab JSON-RPC-sõnumeid.

## Kuidas see töötab

Server lubab laienduse ühe korra:

```csharp
services.AddMcpServer()
    .WithTools<ReportTools>()
    .WithTasks(store);
```

`WithTasks` annab teada laiendusest `io.modelcontextprotocol/tasks` ja
pakub `tasks/get`, `tasks/update`ning `tasks/cancel`. Vaikimisi saab iga tööriista käivitada ülesandena. Väljakutsest saab ülesanne ainult siis, kui päring selle lubab:
ei luba seda, seega tagastatakse tulemus otse koos

- `CallToolAsync` ei luba seda, seega tagastatakse tulemus otse koos
  `resultType: "complete"`.
- `CallToolAsTaskAsync` lisab laienduse päringusse. Server tagastab
  ülesande `CreateTaskResult` koos `resultType: "task"`ning ülesande ID ja küsitlusintervalli
  ning käivitab seejärel tööriista taustal.
- `GetTaskAsync(taskId)` tagastab `working` kuni ülesanne jõuab olekusse
  `completed`, `failed`või `cancelled`. Oodake `PollIntervalMs` päringute vahel.
- `CancelTaskAsync(taskId)` annab ainult teada, et soovite ülesande peatada. Jätkake
  küsitlemist, et näha lõplikku olekut. Juba lõpetanud ülesande olek jääb
  alles.

## Siduge ülesanded kutsujaga

`InMemoryMcpTaskStore` ei jälgi, kes ülesande lõi. Iseenesest saab iga
klient, kes saab teada ülesande ID, seda ülesannet lugeda või tühistada. `OwnedTaskStore`
mähistab jagatud hoidla iga kutsuja jaoks eraldi:

- `CreateTaskAsync` salvestab kutsuja omanikuna.
- `GetTaskAsync` tagastab `null` teise kutsuja ülesande korral. SDK seejärel
  vastab veaga `-32602 Unknown task`, mis on sama viga nagu puuduva ID puhul, nii et
  keegi ei saa teiste kutsujate ülesannete ID-sid tuvastada.
- `SetCancelledAsync` ja `ResolveInputRequestsAsync` viskavad sama vea
  teise kutsuja ülesande korral.

Tühistamisest keeldumine peab **viskama erindi**. SDK versioonis 2.4.1 eirab `tasks/cancel` käsitleja
tagastatud `bool` väärtust `SetCancelledAsync` . Seejärel tühistab see
töös oleva ülesande, kui see töö käib samas serveri eksemplaris, ning alati
kinnitab päringu. Kontroll `different caller denied` nurjub, kui hoidla eirab
kutsujat või tagastab `false` erindi viskamise asemel.

## Piirangud

- **Mälusisene hoidla.** Ülesanded ei jää pärast taaskäivitust alles. The
  [Pythoni lahendus](../python/README.md) näitab püsivat SQLite'i hoidlat, mis
  jätkab ülesannet uues protsessis.
- **Kutsuja identiteet on fikseeritud string.** stdio-l on üks kohalik kasutaja, seega
  server kasutab `local:stdio`. HTTP puhul tuletage kutsuja autenditud identiteedi põhjal. Seda HTTP-sidumist
  see näidis **EI KONTROLLITA**: selles näites
  ei rakendata ega testita.
- **Uuendage mõlemad paketid koos.** `ModelContextProtocol.Extensions.Tasks`
  2.4.1 sõltub täpselt versioonist `ModelContextProtocol` 2.4.1 (`[2.4.1]`), seega fikseerige
  mõlemad samale versioonile. Lugege enne uuendamist
  [väljalaskemärkmeid](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.1)
  .
- **Uuendage kliendid esmalt.** Alates versioonist 2.4.1 sisaldavad Tasks-tulemused alati
  `ttlMs`ning piiramatu kehtivusaeg saadetakse väärtusena `"ttlMs": null`. Tasks-kliendid
  versioonis 2.4.0 ei saa seda lugeda `null`
  ([#2067](https://github.com/modelcontextprotocol/csharp-sdk/pull/2067)).
  See server seab `DefaultTimeToLive` 15 minutile, seega saadab see arvu.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->