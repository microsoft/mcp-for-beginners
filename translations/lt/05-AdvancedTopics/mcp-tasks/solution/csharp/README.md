# Užduotys C# (.NET)

Ši pamoka skirta [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Šiame variante naudojamas oficialusis
[`ModelContextProtocol.Extensions.Tasks`](https://www.nuget.org/packages/ModelContextProtocol.Extensions.Tasks/2.4.1)
paketas, o ne rankiniu būdu rašomas plėtinys. Pirmiausia perskaitykite
[pamokos apžvalgą](../../README.md) pirmiausia. Visas [Python sprendimas](../python/README.md)
yra visas laboratorinis darbas. Šis pavyzdys mažesnis. Jame parodoma, kaip įjungti naudojimą, gauti užduoties
rankeną, atlikti apklausą, atšaukti užduotį ir susieti kiekvieną užduotį su ją
sukūrusiu kvietėju.

## Būtinosios sąlygos

| Įrankis arba paketas | Versija |
| --- | --- |
| .NET SDK | 10.0.404 (paskirties `net10.0`) |
| `ModelContextProtocol` | 2.4.1 |
| `ModelContextProtocol.Extensions.Tasks` | 2.4.1 |
| `Microsoft.Extensions.Hosting` | 10.0.15 |

Tasks yra plėtinys, todėl jis pateikiamas atskirame pakete. Pagrindiniame
`ModelContextProtocol` pakete jo nėra.

## Failai

| Failas | Paskirtis |
| --- | --- |
| `TasksReport.csproj` | Projektas ir jame fiksuotos paketų versijos. |
| `ReportTools.cs` | Lėtas `generate_report` įrankis. Jis nieko nežino apie užduotis. |
| `OwnedTaskStore.cs` | Apvalkalas, `IMcpTaskStore` susiejantis kiekvieną užduotį su ją sukūrusiu kvietėju. |
| `Program.cs` | stdio serveris. `AddReportServer` užregistruoja įrankį ir iškviečia `WithTasks(store)`. |
| `SelfTest.cs` | Penki priėmimo testai su tikruoju SDK, vykdomi naudojant `--self-test`. |

## Paleiskite savitikrą

Šiame kataloge:

```powershell
dotnet run -- --self-test
```

Išeities kodas yra `0` tik tada, kai visi testai sėkmingi. Tikėkitės tokios išvesties. Užduočių ID
kiekvieną kartą skiriasi.

```text
PASS opt-in required: server advertises the extension, but a request without it gets resultType 'complete' inline and no task
PASS task handle and polling: resultType 'task' handle 122b7836…; tasks/get saw Working -> Completed; result matches the inline report
PASS cancel intent: tasks/cancel acknowledged, status reached cancelled, the tool saw its token fire; a completed task stays completed
PASS different caller denied: Bob's tasks/get and tasks/cancel got -32602 'Request failed (remote): Unknown task: '9760939e3786400d922175c6712c0bce'', same as a missing ID; Alice's task still completed
PASS stdio server: a separate server process created, polled and completed a task; an unknown ID gave -32602
PASS Tasks self-test: 5 checks, protocol 2026-07-28, ModelContextProtocol.Extensions.Tasks 2.4.1.
```

Pirmieji keturi testai sujungia du kvietėjus – Alice ir Bob – per atmintyje
esančius srautus. Kiekvienas kvietėjas gauna atskirą serverio egzempliorių, tačiau abu naudoja tą pačią užduočių
saugyklą, kaip du prie vieno diegimo prisijungę naudotojai. Paskutinis testas paleidžia šią
programą kaip stdio serverį antriniame procese.

Kiekvienas klientas fiksuoja versiją `McpClientOptions.ProtocolVersion` iki `2026-07-28`, todėl
serveris, palaikantis tik senesnę versiją, testavimo metu sukels klaidą. Jis negrįžta
prie senesnės versijos.

## Paleiskite serverį

Be `--self-test`, programa yra stdio MCP serveris. Nukreipkite į jį MCP pagrindinę programą
:

```powershell
dotnet run --project 05-AdvancedTopics/mcp-tasks/solution/csharp
```

Žurnalai rašomi į stderr, nes stdout perduodami JSON-RPC pranešimai.

## Kaip tai veikia

Serveris vieną kartą įjungia šią funkciją:

```csharp
services.AddMcpServer()
    .WithTools<ReportTools>()
    .WithTasks(store);
```

`WithTasks` skelbia `io.modelcontextprotocol/tasks` plėtinį ir
teikia `tasks/get`, `tasks/update`, ir `tasks/cancel`. Pagal numatytuosius nustatymus kiekvienas įrankis
gali būti vykdomas kaip užduotis. Iškvietimas tampa užduotimi tik tada, kai užklausoje įjungiama ši funkcija:

- `CallToolAsync` neįjungia šios funkcijos, todėl rezultatas grąžinamas tiesiogiai kartu su
  `resultType: "complete"`.
- `CallToolAsTaskAsync` prideda plėtinį prie užklausos. Serveris grąžina
  užduoties `CreateTaskResult` su `resultType: "task"`, užduoties ID ir apklausos
  intervalą, tada vykdo įrankį fone.
- `GetTaskAsync(taskId)` grąžina `working` tol, kol užduotis pasiekia būseną
  `completed`, `failed`, arba `cancelled`. Tarp iškvietimų `PollIntervalMs` palaukite.
- `CancelTaskAsync(taskId)` tik nurodo, kad norite sustabdyti užduotį. Toliau
  atlikite apklausą, kad pamatytumėte galutinę būseną. Jau užbaigtos užduoties būsena
  nepakinta.

## Susiekite užduotis su kvietėju

`InMemoryMcpTaskStore` neseka, kas sukūrė užduotį. Jei naudojama viena, bet kuris
klientas, sužinojęs užduoties ID, gali ją perskaityti arba atšaukti. `OwnedTaskStore`
vieną kartą apgaubia bendrinamą saugyklą kiekvienam kvietėjui:

- `CreateTaskAsync` įrašo kvietėją kaip savininką.
- `GetTaskAsync` grąžina `null` kito kvietėjo užduočiai. Tada SDK
  atsako `-32602 Unknown task`, taip pat kaip ir nesamo ID atveju, todėl
  niekas negali tikrinti kitų kvietėjų užduočių ID.
- `SetCancelledAsync` ir `ResolveInputRequestsAsync` išmeta tą pačią klaidą
  kito kvietėjo užduočiai.

Atsisakymas atšaukti turi **išmesti išimtį**. SDK 2.4.1 versijoje `tasks/cancel` apdorojimo tvarkyklė
ignoruoja `bool` , kurią grąžina `SetCancelledAsync` . Tada ji atšaukia
vykdomą darbą, jei jis vykdomas tame pačiame serverio egzemplioriuje, ir visada
patvirtina užklausą. Testas `different caller denied` nepavyksta, jei saugykla ignoruoja
kvietėją arba vietoj išimties grąžina `false` .

## Apribojimai

- **Atmintyje esanti saugykla.** Užduotys neišlieka paleidus programą iš naujo. Sprendime, skirtame
  [Python](../python/README.md) parodyta patvari SQLite saugykla, kuri
  tęsia užduotį naujame procese.
- **Kvietėjo tapatybė yra fiksuota eilutė.** stdio atveju yra vienas vietinis naudotojas, todėl
  serveris naudoja `local:stdio`. Naudodami HTTP, nustatykite kvietėją pagal
  autentifikuotą subjektą. Šis HTTP susiejimas yra **NEPATIKRINTAS**: šiame pavyzdyje
  jis nei įgyvendinamas, nei išbandomas.
- **Atnaujinkite abu paketus kartu.** `ModelContextProtocol.Extensions.Tasks`
  2.4.1 versija priklauso tiksliai nuo `ModelContextProtocol` 2.4.1 (`[2.4.1]`), todėl fiksuokite
  abiem tą pačią versiją. Prieš atnaujindami perskaitykite
  [versijos leidimo pastabas](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.1)
  .
- **Pirmiausia atnaujinkite klientus.** Nuo 2.4.1 versijos Tasks rezultatuose visada pateikiama
  `ttlMs`, o neribota trukmė nurodoma kaip `"ttlMs": null`. Tasks klientai
  2.4.0 versijoje negali perskaityti šio `null`
  ([#2067](https://github.com/modelcontextprotocol/csharp-sdk/pull/2067)).
  Šis serveris nustato `DefaultTimeToLive` 15 minučių trukmę, todėl siunčia skaičių.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->