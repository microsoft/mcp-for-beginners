# Attività in C# (.NET)

Questa lezione è destinata alla [specifica MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Questa variante usa il
[`ModelContextProtocol.Extensions.Tasks`](https://www.nuget.org/packages/ModelContextProtocol.Extensions.Tasks/2.4.1)
pacchetto ufficiale invece di scrivere l'estensione a mano. Leggi prima la
[panoramica della lezione](../../README.md) per prima. La [soluzione Python](../python/README.md)
è il laboratorio completo. Questa è un esempio più piccolo. Mostra l'abilitazione esplicita, l'handle dell'attività
il polling, l'annullamento e come associare ogni attività al chiamante che l'ha
creata.

## Prerequisiti

| Strumento o pacchetto | Versione |
| --- | --- |
| SDK .NET | 10.0.404 (destinazione `net10.0`) |
| `ModelContextProtocol` | 2.4.1 |
| `ModelContextProtocol.Extensions.Tasks` | 2.4.1 |
| `Microsoft.Extensions.Hosting` | 10.0.15 |

Tasks è un'estensione, quindi viene distribuita nel proprio pacchetto. Il pacchetto principale
`ModelContextProtocol` non la include.

## File

| File | Funzione |
| --- | --- |
| `TasksReport.csproj` | Il progetto e le versioni dei pacchetti bloccate. |
| `ReportTools.cs` | Lo strumento lento `generate_report` Non sa nulla delle attività. |
| `OwnedTaskStore.cs` | Un `IMcpTaskStore` wrapper che associa ogni attività al chiamante che l'ha creata. |
| `Program.cs` | Il server stdio. `AddReportServer` registra lo strumento e lo chiama `WithTasks(store)`. |
| `SelfTest.cs` | Cinque verifiche di accettazione sull'SDK reale, eseguite con `--self-test`. |

## Esegui l'autotest

In questa directory:

```powershell
dotnet run -- --self-test
```

Il codice di uscita è `0` solo se tutte le verifiche vengono superate. È previsto questo output. Gli ID delle attività
cambiano a ogni esecuzione.

```text
PASS opt-in required: server advertises the extension, but a request without it gets resultType 'complete' inline and no task
PASS task handle and polling: resultType 'task' handle 122b7836…; tasks/get saw Working -> Completed; result matches the inline report
PASS cancel intent: tasks/cancel acknowledged, status reached cancelled, the tool saw its token fire; a completed task stays completed
PASS different caller denied: Bob's tasks/get and tasks/cancel got -32602 'Request failed (remote): Unknown task: '9760939e3786400d922175c6712c0bce'', same as a missing ID; Alice's task still completed
PASS stdio server: a separate server process created, polled and completed a task; an unknown ID gave -32602
PASS Tasks self-test: 5 checks, protocol 2026-07-28, ModelContextProtocol.Extensions.Tasks 2.4.1.
```

Le prime quattro verifiche connettono due chiamanti, Alice e Bob, tramite flussi
in memoria. Ogni chiamante ha la propria istanza del server, ma entrambi condividono un archivio
di attività, come due utenti autenticati della stessa distribuzione. L'ultima verifica avvia questo
programma come server stdio in un processo figlio.

Ogni client fissa `McpClientOptions.ProtocolVersion` a `2026-07-28`, quindi un
server che supporta solo una revisione precedente non supera l'esecuzione. Non effettua il
ripiego su una versione precedente.

## Avvia il server

Senza `--self-test`, il programma è un server MCP stdio. Indirizza un host MCP
verso di esso:

```powershell
dotnet run --project 05-AdvancedTopics/mcp-tasks/solution/csharp
```

I log vengono inviati a stderr, perché stdout trasporta i messaggi JSON-RPC.

## Funzionamento

Il server abilita l'estensione una sola volta:

```csharp
services.AddMcpServer()
    .WithTools<ReportTools>()
    .WithTasks(store);
```

`WithTasks` dichiara `io.modelcontextprotocol/tasks` l'estensione e
gestisce `tasks/get`, `tasks/update`, e `tasks/cancel`. Per impostazione predefinita ogni strumento
può essere eseguito come attività. Una chiamata diventa un'attività solo quando la richiesta lo richiede esplicitamente:

- `CallToolAsync` non richiede l'estensione, quindi il risultato viene restituito direttamente con
  `resultType: "complete"`.
- `CallToolAsTaskAsync` aggiunge l'estensione alla richiesta. Il server restituisce
  un `CreateTaskResult` con `resultType: "task"`, un ID attività e un intervallo di polling, poi esegue lo strumento in background.
  intervallo di polling, poi esegue lo strumento in background.
- `GetTaskAsync(taskId)` restituisce `working` finché l'attività non raggiunge
  `completed`, `failed`, oppure `cancelled`. Attendi `PollIntervalMs` tra una chiamata e l'altra.
- `CancelTaskAsync(taskId)` indica soltanto che vuoi interrompere l'attività. Continua a
  eseguire il polling per vedere lo stato finale. Un'attività già completata conserva il proprio
  stato.

## Associa le attività al chiamante

`InMemoryMcpTaskStore` non tiene traccia di chi ha creato un'attività. Da solo, qualsiasi
client che conosca un ID attività può leggere o annullare l'attività corrispondente. `OwnedTaskStore`
avvolge l'archivio condiviso una volta per chiamante:

- `CreateTaskAsync` registra il chiamante come proprietario.
- `GetTaskAsync` restituisce `null` per l'attività di un altro chiamante. L'SDK quindi
  risponde `-32602 Unknown task`, lo stesso errore usato per un ID mancante, così
  nessuno può sondare gli ID delle attività di altri chiamanti.
- `SetCancelledAsync` e `ResolveInputRequestsAsync` generano lo stesso errore
  per l'attività di un altro chiamante.

Il rifiuto dell'annullamento deve **generare un'eccezione**. Nell'SDK 2.4.1, l' `tasks/cancel` handler
ignora il `bool` che `SetCancelledAsync` restituisce. Quindi annulla il
lavoro in corso se viene eseguito sulla stessa istanza del server e conferma sempre
la richiesta. La `different caller denied` verifica fallisce se l'archivio ignora
il chiamante o restituisce `false` invece di generare un'eccezione.

## Limitazioni

- **Archivio in memoria.** Le attività non sopravvivono a un riavvio. La
  [soluzione Python](../python/README.md) mostra un archivio SQLite persistente che
  riprende un'attività da un nuovo processo.
- **L'identità del chiamante è una stringa fissa.** stdio ha un solo utente locale, quindi il
  server usa `local:stdio`. Su HTTP, ricava il chiamante dal
  principal autenticato. Questo binding HTTP è **NON VERIFICATO**: Questo esempio
  non lo implementa né lo verifica.
- **Aggiorna entrambi i pacchetti insieme.** `ModelContextProtocol.Extensions.Tasks`
  2.4.1 dipende esattamente da `ModelContextProtocol` 2.4.1 (`[2.4.1]`), quindi blocca
  entrambi alla stessa versione. Leggi le
  [note di rilascio](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.1)
  prima di aggiornare.
- **Aggiorna prima i client.** A partire dalla versione 2.4.1, i risultati di Tasks includono sempre
  `ttlMs`, mentre una durata illimitata viene inviata come `"ttlMs": null`. I client Tasks
  della versione 2.4.0 non possono leggere quel valore `null`
  ([#2067](https://github.com/modelcontextprotocol/csharp-sdk/pull/2067)).
  Questo server imposta `DefaultTimeToLive` a 15 minuti, quindi invia un numero.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->