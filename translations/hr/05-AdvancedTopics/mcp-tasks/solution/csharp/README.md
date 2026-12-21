# Zadaci u C# (.NET)

Ova lekcija namijenjena je za [MCP specifikaciju 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ova varijanta koristi službeni paket
[`ModelContextProtocol.Extensions.Tasks`](https://www.nuget.org/packages/ModelContextProtocol.Extensions.Tasks/2.4.1)
umjesto ručno napisane ekstenzije. Najprije pročitajte
[pregled lekcije](../../README.md) . [Rješenje u Pythonu](../python/README.md)
cijeli je laboratorijski zadatak. Ovo je manji primjer. Prikazuje uključivanje,
referencu na zadatak, provjeru statusa, otkazivanje i povezivanje svakog zadatka s klijentom koji
ga je stvorio.

## Preduvjeti

| Alat ili paket | Verzija |
| --- | --- |
| .NET SDK | 10.0.404 (ciljna verzija `net10.0`) |
| `ModelContextProtocol` | 2.4.1 |
| `ModelContextProtocol.Extensions.Tasks` | 2.4.1 |
| `Microsoft.Extensions.Hosting` | 10.0.15 |

Tasks je ekstenzija pa se isporučuje u zasebnom paketu. Osnovni paket
`ModelContextProtocol` ne uključuje je.

## Datoteke

| Datoteka | Svrha |
| --- | --- |
| `TasksReport.csproj` | Projekt i fiksirane verzije njegovih paketa. |
| `ReportTools.cs` | Spori alat `generate_report` . On ne zna za zadatke. |
| `OwnedTaskStore.cs` | Omotač `IMcpTaskStore` koji povezuje svaki zadatak s klijentom koji ga je stvorio. |
| `Program.cs` | Stdio poslužitelj. `AddReportServer` registrira alat i poziva `WithTasks(store)`. |
| `SelfTest.cs` | Pet provjera prihvatljivosti sa stvarnim SDK-om, koje se pokreću naredbom `--self-test`. |

## Pokretanje samoprovjere

U ovom direktoriju:

```powershell
dotnet run -- --self-test
```

Izlazni kod je `0` samo ako sve provjere prođu. Očekivani izlaz prikazan je u nastavku. ID-jevi zadataka
razlikuju se pri svakom pokretanju.

```text
PASS opt-in required: server advertises the extension, but a request without it gets resultType 'complete' inline and no task
PASS task handle and polling: resultType 'task' handle 122b7836…; tasks/get saw Working -> Completed; result matches the inline report
PASS cancel intent: tasks/cancel acknowledged, status reached cancelled, the tool saw its token fire; a completed task stays completed
PASS different caller denied: Bob's tasks/get and tasks/cancel got -32602 'Request failed (remote): Unknown task: '9760939e3786400d922175c6712c0bce'', same as a missing ID; Alice's task still completed
PASS stdio server: a separate server process created, polled and completed a task; an unknown ID gave -32602
PASS Tasks self-test: 5 checks, protocol 2026-07-28, ModelContextProtocol.Extensions.Tasks 2.4.1.
```

Prve četiri provjere povezuju dva klijenta, Alice i Boba, putem tokova
u memoriji. Svaki klijent dobiva vlastitu instancu poslužitelja, ali oba dijele jednu pohranu
zadataka, poput dva prijavljena korisnika iste instalacije. Posljednja provjera pokreće ovaj
program kao stdio poslužitelj u podređenom procesu.

Svaki klijent fiksira `McpClientOptions.ProtocolVersion` na `2026-07-28`, pa
poslužitelj koji podržava samo stariju reviziju uzrokuje neuspjeh izvođenja. Ne prelazi
se na stariju verziju.

## Pokretanje poslužitelja

Bez `--self-test`program je stdio MCP poslužitelj. Usmjerite MCP host
na njega:

```powershell
dotnet run --project 05-AdvancedTopics/mcp-tasks/solution/csharp
```

Zapisnici se šalju na stderr jer se poruke JSON-RPC prenose putem stdouta.

## Kako funkcionira

Poslužitelj jednom uključuje podršku:

```csharp
services.AddMcpServer()
    .WithTools<ReportTools>()
    .WithTasks(store);
```

`WithTasks` oglašava ekstenziju `io.modelcontextprotocol/tasks` i
poslužuje `tasks/get`, `tasks/update`, i `tasks/cancel`. Prema zadanim postavkama svaki se alat
može izvoditi kao zadatak. Poziv postaje zadatak samo kada zahtjev izričito uključi tu mogućnost:

- `CallToolAsync` ne uključuje je pa se rezultat vraća izravno s
  `resultType: "complete"`.
- `CallToolAsTaskAsync` dodaje ekstenziju zahtjevu. Poslužitelj vraća
  objekt `CreateTaskResult` s `resultType: "task"`, ID-jem zadatka i intervalom
  provjere statusa, a zatim pokreće alat u pozadini.
- `GetTaskAsync(taskId)` vraća `working` dok zadatak ne dosegne
  `completed`, `failed`ili `cancelled`. Pričekajte `PollIntervalMs` između poziva.
- `CancelTaskAsync(taskId)` samo izražava želju da se zadatak zaustavi. Nastavite
  provjeravati status da biste vidjeli konačno stanje. Zadatak koji je već završio zadržava svoj
  status.

## Povezivanje zadataka s klijentom

`InMemoryMcpTaskStore` ne prati tko je stvorio zadatak. Sam po sebi, bilo koji
klijent koji sazna ID zadatka može ga pročitati ili otkazati. `OwnedTaskStore`
omata zajedničku pohranu zasebno za svakog klijenta:

- `CreateTaskAsync` bilježi klijenta kao vlasnika.
- `GetTaskAsync` vraća `null` za zadatak drugog klijenta. SDK zatim
  odgovara s `-32602 Unknown task`, istom pogreškom kao za nepostojeći ID, pa
  nitko ne može ispitivanjem otkriti ID-jeve zadataka drugih klijenata.
- `SetCancelledAsync` i `ResolveInputRequestsAsync` bacaju istu pogrešku
  za zadatak drugog klijenta.

Pri odbijanju otkazivanja pogrešku treba **baciti**. U SDK-u 2.4.1 obrađivač `tasks/cancel` zanemaruje
vrijednost `bool` koju `SetCancelledAsync` vraća. Zatim otkazuje
rad u tijeku ako se taj rad odvija na istoj instanci poslužitelja i uvijek
potvrđuje zahtjev. Provjera `different caller denied` ne uspijeva ako pohrana zanemaruje
klijenta ili vraća `false` umjesto da baci pogrešku.

## Ograničenja

- **Pohrana u memoriji.** Zadaci ne preživljavaju ponovno pokretanje.
  [Rješenje u Pythonu](../python/README.md) prikazuje trajnu pohranu SQLite koja
  nastavlja zadatak iz novog procesa.
- **Identitet klijenta fiksni je niz.** Stdio ima jednog lokalnog korisnika pa
  poslužitelj koristi `local:stdio`. Preko HTTP-a izvedite identitet klijenta iz
  autentificiranog identiteta. To povezivanje putem HTTP-a **NIJE PROVJERENO**: ovaj primjer
  niti ga implementira niti testira.
- **Nadogradite oba paketa zajedno.** `ModelContextProtocol.Extensions.Tasks`
  2.4.1 ovisi točno o verziji `ModelContextProtocol` 2.4.1 (`[2.4.1]`), pa fiksirajte
  oba na istu verziju. Prije nadogradnje pročitajte
  [napomene o izdanju](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.1)
  .
- **Najprije nadogradite klijente.** Od verzije 2.4.1 rezultati Tasks uvijek uključuju
  `ttlMs`, a neograničeno trajanje šalje se kao `"ttlMs": null`. Klijenti za Tasks
  na verziji 2.4.0 ne mogu pročitati taj `null`
  ([#2067](https://github.com/modelcontextprotocol/csharp-sdk/pull/2067)).
  Ovaj poslužitelj postavlja `DefaultTimeToLive` na 15 minuta pa šalje broj.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->