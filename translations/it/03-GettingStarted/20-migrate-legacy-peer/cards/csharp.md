# C# scheda di migrazione

> Questa lezione è basata sulla [specifica MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Usa questa scheda per migrare un peer# MCP C dalla revisione 2025-11-25 a
2026-07-28 con l’SDK C ufficiale# 2.4.1. Copre la patch dalla 2.4.0 alla 2.4.1
HTTP senza stato, client che privilegiano la discovery, API deprecate e dove si trova l’estensione
Tasks.

## Scegli la libreria

- **SDK ufficiale.** Usa l’SDK C# 2.4.1 con .NET SDK 10.0.404 (runtime 10.0.15),
  con destinazione `net10.0`. C# è di livello 1 nell’elenco
  [degli SDK](https://modelcontextprotocol.io/docs/sdk).
  - `ModelContextProtocol` 2.4.1: hosting, dependency injection e stdio.
  - `ModelContextProtocol.AspNetCore` 2.4.1: server HTTP Streamable
    (`WithHttpTransport` e `MapMcp`).
  - `ModelContextProtocol.Core` 2.4.1 è disponibile in entrambi i pacchetti.
- **Un solo pacchetto, entrambe le revisioni.** A differenza di Java, non esiste un pacchetto «moderno» separato. Si sceglie la revisione con
  sul server e `ProtocolVersion` le opzioni del client
  del client.

## Dalla 2.4.0 alla 2.4.1

[La versione 2.4.1](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.1)
è stata rilasciata il 2026-12-04. È una patch di serializzazione, non una modifica al protocollo. La
[vista di confronto](https://github.com/modelcontextprotocol/csharp-sdk/compare/v2.4.0...v2.4.1)
non modifica il codice di discovery o negoziazione del client. Le tre modifiche:

- **Contenuti annotati
  ([#2039](https://github.com/modelcontextprotocol/csharp-sdk/pull/2039)).**
  Nella 2.4.0, i contenuti con `annotations` e i collegamenti alle risorse con `icons`
  non venivano serializzati correttamente. Il client riceveva `-32603` «Si è verificato un errore.» La 2.4.1
  risolve il problema.
- **Proprietà null
  ([#2067](https://github.com/modelcontextprotocol/csharp-sdk/pull/2067)).**
  Ora le opzioni predefinite del serializzatore scrivono `null` le proprietà definite dall’utente,
  in `structuredContent` e negli argomenti degli strumenti inviati dai client. I tipi del
  protocollo continuano a omettere i membri null. Un server Tasks ora scrive sempre `ttlMs`
  (`null` significa illimitato), e un client Tasks 2.4.0 non riesce a leggere
  `"ttlMs": null`. Aggiorna prima i client Tasks oppure assegna allo store un
  `DefaultTimeToLive`.
- **numero finito
  ([#2034](https://github.com/modelcontextprotocol/csharp-sdk/pull/2034)).**
  I dati immagine e audio del campionamento non vengono più codificati due volte in base64.

Nessuna di queste modifiche influisce sulle chiamate usate negli esempi della lezione. Ogni esempio C# di esempio
compilato con `0 Warning(s)` e `0 Error(s)` ha superato la propria suite con entrambe le
versioni. I controlli del contratto in
[`SdkContractSmoke.cs`](../../../../../03-GettingStarted/tests/dotnet/SdkContractSmoke.cs) dimostrano le due
correzioni. Con la 2.4.0 falliscono per il motivo previsto:

```text
FAIL contract nullable structured output: ...$.note: required property missing in {"id":"a1"}
FAIL contract annotated content: McpProtocolException: Request failed (remote): An error occurred.
```

## Server: HTTP senza stato è l’impostazione predefinita

`HttpServerTransportOptions.SessionMode` ha come valore predefinito
`HttpServerSessionMode.Stateless` dal 2026-07-28 (SEP-2567). `Stateless` è
una proprietà di praticità basata su `SessionMode`: `Stateless = true` seleziona
`HttpServerSessionMode.Stateless`. Gli esempi della lezione la impostano esplicitamente, così l’
intento è chiaro:

```csharp
builder.Services.AddMcpServer(o => o.ProtocolVersion = "2026-07-28")
    .WithHttpTransport(o => o.Stateless = true)
    .WithTools<BasketTools>();
// ...
app.MapMcp("/mcp");
```

| `SessionMode` | richieste 2026-07-28 | `initialize` client |
| --- | --- | --- |
| `Stateless` (predefinito) | Servito per richiesta. Nessun `Mcp-Session-Id`; GET, DELETE e `/sse` sono disattivati. | Nessuna sessione; ogni richiesta è autonoma. |
| `Stateful` | Rifiutato con `-32022`, quindi un client con doppio percorso esegue il downgrade. | Ottieni una sessione. |
| `StatefulForInitializeClients` | Servito per richiesta sullo stesso endpoint. | Ottieni una sessione. Usalo per migrare gradualmente i client. |

La modalità senza stato non può inviare richieste dal server al client. Usa richieste
con più round trip (`input_required`) invece; vedi la
[lezione 18](../../18-multi-round-trip/README.md). Le opzioni che hanno senso solo
con le sessioni, come `IdleTimeout`, `MaxIdleSessionCount`e
`EventStreamStore`, sono obsolete in `MCP9006`.

`McpServerOptions.ProtocolVersion` decide cosa accetta il server:

- `null`: tutte e cinque le revisioni. `initialize` i client ottengono la versione richiesta
  oppure `2025-11-25`. I client di discovery ricevono `2026-07-28`.
- `"2026-07-28"`: il server rifiuta `initialize`.
- Un valore precedente: il server rifiuta i metadati per richiesta 2026-07-28.

## Client: prima discovery, poi fallback

`McpClientOptions.ProtocolVersion` controlla la negoziazione:

- **`null` (predefinita).** Il client preferisce 2026-07-28 e verifica con
  `server/discover`. Se la verifica genera un errore o scade il timeout, ripiega sul
  `initialize` handshake e passa a una versione offerta dal server.
- **`"2026-07-28"`.** Questa è sia la versione richiesta sia quella minima.
  Il client non esegue mai il fallback; genera invece `McpException` . Ogni
  richiesta include `io.modelcontextprotocol/protocolVersion` in `_meta`.
- **Una versione precedente, ad esempio `"2025-11-25"`.** Il client salta la verifica
  e usa `initialize`.

La verifica attende `DiscoverProbeTimeout`, 5 secondi per impostazione predefinita. Un processo figlio
stdio avviato a freddo, ad esempio `dotnet` che carica una DLL su un agente di compilazione occupato, può non rispondere in tempo.
In tal caso, un client con versione fissata genera «Il server non supporta la versione del protocollo richiesta
'2026-07-28'», mentre un client senza versione fissata passa silenziosamente a
`initialize`. Aumenta il timeout per i peer avviati a freddo:

```csharp
await using var client = await McpClient.CreateAsync(transport, new()
{
    ProtocolVersion = "2026-07-28",
    DiscoverProbeTimeout = TimeSpan.FromSeconds(30),
});
```

È successo durante la convalida della 2.4.1. Con più suite in esecuzione contemporaneamente,
i test del client SDK stdio nelle lezioni 17 e 18 sono falliti con quell’errore. Eseguiti
da soli, entrambi le suite sono passate due volte.

## Le API deprecate generano avvisi in fase di compilazione

Roots, sampling e logging condividono la proprietà diagnostica `MCP9005`. Ogni messaggio recita
«La funzionalità *è deprecata* a partire dalla versione 2026-07-28 della specifica
e potrebbe essere rimossa in una versione futura. Per ulteriori informazioni, consulta SEP-2577.»
I membri interessati:

- Roots: `McpClientHandlers.RootsHandler` e `McpServer.RequestRootsAsync`.
- Sampling: `McpClientHandlers.SamplingHandler`, entrambi gli `McpServer.SampleAsync`
  overload, `McpServer.AsSamplingChatClient`e
  `McpServerOptions.MaxSamplingOutputTokens`.
- Logging: `McpServer.AsClientLoggerProvider`.

Considera ogni avviso un’attività di migrazione. Sposta le richieste dal server al client a
richieste con più round trip, invece di sopprimere l’avviso. Se devi
mantenere una chiamata per i peer meno recenti, sopprimi `MCP9005` solo intorno a quella chiamata. Altre
API obsolete da cercare: `MCP9004` (SSE legacy), `MCP9006` (solo per sessioni
opzioni HTTP)e `MCP9007` (`AuthorizationRedirectDelegate`; usa
`AuthorizationCallbackHandler`). Consulta l’
[elenco delle diagnostiche](https://github.com/modelcontextprotocol/csharp-sdk/blob/main/docs/list-of-diagnostics.md#obsolete-apis).
Gli esempi C# in questo repository vengono compilati senza avvisi, quindi nessuno di essi
chiama queste API.

## Tasks è un pacchetto separato

L’estensione Tasks è distribuita come
[`ModelContextProtocol.Extensions.Tasks` 2.4.1](https://www.nuget.org/packages/ModelContextProtocol.Extensions.Tasks/2.4.1).
Il suo pacchetto dipende esattamente da `ModelContextProtocol [2.4.1]`, quindi aggiorna entrambi
insieme. Non è contrassegnata come sperimentale.

- Server: `WithTasks(store)` annuncia `io.modelcontextprotocol/tasks` e
  fornisce `tasks/get`, `tasks/update`, e `tasks/cancel`.
- Client: `CallToolAsTaskAsync`, `GetTaskAsync`, `CancelTaskAsync`, e
  `CallToolWithPollingAsync`.

Due lacune da colmare autonomamente:

- `InMemoryMcpTaskStore` non associa un task al chiamante.
- Il gestore `tasks/cancel` conferma la richiesta anche quando lo store
  la rifiuta. Per negare una richiesta di annullamento, lo store deve generare un’eccezione.

L’esempio [C# Tasks](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/README.md)
mostra l’abilitazione esplicita, il polling, l’annullamento e uno store che associa ogni task al proprio chiamante.

## Esecuzione

Usa .NET SDK 10.0.404 e Python 3.13.17. I test Python usano solo la
libreria standard. Ogni blocco parte dalla radice del repository.

Nucleo senza stato
([lezione 17](../../17-stateless-core/solution/dotnet/README.md)):

```powershell
cd 03-GettingStarted\17-stateless-core\solution\dotnet
dotnet restore
dotnet build --no-restore
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\Stateless.dll
python -W error ..\..\test_transcript.py -- dotnet bin\Debug\net10.0\Stateless.dll
```

Più round trip
([lezione 18](../../18-multi-round-trip/solution/dotnet/README.md)):

```powershell
cd 03-GettingStarted\18-multi-round-trip\solution\dotnet
dotnet restore
dotnet build --no-restore
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\MultiRoundTrip.dll
```

Test smoke del modulo 03 e controlli del contratto SDK: compila i sette progetti elencati
nella [guida ai test .NET](../../tests/dotnet/README.md), poi esegui:

```powershell
dotnet run --project 03-GettingStarted/tests/dotnet/SmokeTests.csproj
```

Tasks:

```powershell
cd 05-AdvancedTopics\mcp-tasks\solution\csharp
dotnet run -- --self-test
```

Con la 2.4.1 sono previsti questi risultati:

- **Compilazione di:** `0 Warning(s)` e `0 Error(s)` per ciascun progetto.
- **Test del protocollo della lezione 17:** `Ran 5 tests` e `OK`.
- **test della trascrizione della lezione 17:** `Ran 1 test` e `OK`. Il test riproduce tutti i
  nove passaggi della trascrizione condivisa sul wire, da
  `first-request-without-discovery` a `missing-envelope`.
- **Test del protocollo della lezione 18:** `Ran 5 tests` e `OK`.
- **test smoke:** tre `PASS contract` righe (versione del protocollo fissata, output strutturato nullable
  e contenuto annotato), poi
  `PASS Module 03: calculator units and five MCP servers, protocol 2026-07-28.`
- **Tasks:** cinque `PASS` controlli, poi
  `PASS Tasks self-test: 5 checks, protocol 2026-07-28, ModelContextProtocol.Extensions.Tasks 2.4.1.`

Questi controlli coprono la discovery, l’involucro per richiesta e gli errori di versione,
gli hint della cache, gli handle associati al chiamante, le richieste con più round trip e l’estensione Tasks. Non coprono
né `subscriptions/listen` l’autorizzazione.

## Esegui la prova con il peer precedente

L’ [C# autotest di migrazione](../solution/csharp/README.md) esegue i peer Python congelati in
con l’SDK [`solution/python`](../solution/python/README.md) con
2.4.1. Registra il traffico wire e dimostra quale revisione è stata eseguita. Serve Python
3.10 o versione successiva nel tuo `PATH`.

```powershell
cd 03-GettingStarted\20-migrate-legacy-peer\solution\csharp
dotnet restore
dotnet build --no-restore
dotnet run --no-build
```

Sono previsti sette `PASS` controlli, poi
`PASS Migration lab self-test: 7 checks in ...s, protocol 2026-07-28, ModelContextProtocol 2.4.1.`

L’esecuzione conferma il comportamento del client descritto sopra e mostra dettagli che questa scheda altrimenti non tratta:
che non sono trattati altrove:

- **Ogni errore JSON-RPC durante la verifica attiva il fallback,** compresi `-32601`,
  `-32602`, `-32000`, e l’errore di autorizzazione `-32010`. Con stdio, il client
  senza versione fissata invia `initialize` dopo un `-32010`. Il
  `ConnectAsync` wrapper del laboratorio blocca quel `initialize` messaggio prima che raggiunga il wire.
- **Gli errori HTTP 401 e 403 non attivano il fallback.** Vengono restituiti
  `HttpRequestException`e viene inviata solo `server/discover` . Una risposta HTTP 400 vuota attiva il fallback.
  Una risposta HTTP 400 vuota attiva il fallback.
- **Un timeout della verifica invia `notifications/cancelled`,** poi `initialize`.
- **Un client con versione fissata esegue comunque la verifica,** e poi genera `McpException` prima di
  `initialize`. Dopo un `-32010`, il messaggio continua a dire che il server «sembra
  richiedere l’handshake di inizializzazione», quindi consulta la traccia per individuare la vera causa.
- **Una risposta di discovery `{}` vuota genera un errore `JsonException`** invece di eseguire il fallback
  .
- **Il client non convalida `structuredContent` rispetto a `outputSchema`.**
  Convalidalo autonomamente.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->