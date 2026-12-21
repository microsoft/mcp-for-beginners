# Aufgaben in C# (.NET)

Diese Lektion richtet sich an [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Diese Variante verwendet das offizielle
[`ModelContextProtocol.Extensions.Tasks`](https://www.nuget.org/packages/ModelContextProtocol.Extensions.Tasks/2.4.1)
Paket statt die Erweiterung von Hand zu schreiben. Lies zuerst die
[Lektionsübersicht](../../README.md) zuerst. Die [Python-Lösung](../python/README.md)
ist das vollständige Lab. Dies ist ein kleineres Beispiel. Es zeigt Opt-in, den Task-
Handle, Polling, Abbruch und wie jeder Task an den Aufrufer gebunden wird, der ihn
erstellt hat.

## Voraussetzungen

| Tool oder Paket | Version |
| --- | --- |
| .NET SDK | 10.0.404 (Ziel `net10.0`) |
| `ModelContextProtocol` | 2.4.1 |
| `ModelContextProtocol.Extensions.Tasks` | 2.4.1 |
| `Microsoft.Extensions.Hosting` | 10.0.15 |

Tasks ist eine Erweiterung und wird daher in einem eigenen Paket ausgeliefert. Das Core-
`ModelContextProtocol` Paket enthält sie nicht.

## Dateien

| Datei | Funktion |
| --- | --- |
| `TasksReport.csproj` | Das Projekt und seine Paketversionen. |
| `ReportTools.cs` | Das langsame `generate_report` Tool. Es weiß nichts über Tasks. |
| `OwnedTaskStore.cs` | Ein `IMcpTaskStore` Wrapper, der jeden Task an den Aufrufer bindet, der ihn erstellt hat. |
| `Program.cs` | Der stdio-Server. `AddReportServer` registriert das Tool und ruft `WithTasks(store)`. |
| `SelfTest.cs` | Fünf Abnahmetests mit dem echten SDK, ausgeführt mit `--self-test`. |

## Selbsttest ausführen

In diesem Verzeichnis:

```powershell
dotnet run -- --self-test
```

Der Exitcode ist `0` nur dann 0, wenn alle Prüfungen bestanden werden. Diese Ausgabe wird erwartet. Task-IDs
unterscheiden sich bei jedem Lauf.

```text
PASS opt-in required: server advertises the extension, but a request without it gets resultType 'complete' inline and no task
PASS task handle and polling: resultType 'task' handle 122b7836…; tasks/get saw Working -> Completed; result matches the inline report
PASS cancel intent: tasks/cancel acknowledged, status reached cancelled, the tool saw its token fire; a completed task stays completed
PASS different caller denied: Bob's tasks/get and tasks/cancel got -32602 'Request failed (remote): Unknown task: '9760939e3786400d922175c6712c0bce'', same as a missing ID; Alice's task still completed
PASS stdio server: a separate server process created, polled and completed a task; an unknown ID gave -32602
PASS Tasks self-test: 5 checks, protocol 2026-07-28, ModelContextProtocol.Extensions.Tasks 2.4.1.
```

Die ersten vier Prüfungen verbinden zwei Aufrufer, Alice und Bob, über In-Memory-
Streams. Jeder Aufrufer erhält eine eigene Serverinstanz, aber beide verwenden denselben Task-
Speicher, wie zwei angemeldete Benutzer einer Bereitstellung. Die letzte Prüfung startet dieses
Programm als stdio-Server in einem untergeordneten Prozess.

Jeder Client setzt `McpClientOptions.ProtocolVersion` auf `2026-07-28`, sodass ein
Server, der nur eine ältere Revision unterstützt, den Lauf fehlschlagen lässt. Es gibt keinen
Rückfall auf eine ältere Version.

## Server starten

Ohne `--self-test`ist das Programm ein stdio-MCP-Server. Verweise einen MCP-Host
darauf:

```powershell
dotnet run --project 05-AdvancedTopics/mcp-tasks/solution/csharp
```

Protokolle gehen an stderr, da stdout die JSON-RPC-Nachrichten überträgt.

## Funktionsweise

Der Server aktiviert es einmal:

```csharp
services.AddMcpServer()
    .WithTools<ReportTools>()
    .WithTasks(store);
```

`WithTasks` kündigt die `io.modelcontextprotocol/tasks` Erweiterung an und
stellt `tasks/get`, `tasks/update`bereit, und `tasks/cancel`. Standardmäßig kann jedes Tool
als Task ausgeführt werden. Ein Aufruf wird nur dann zu einem Task, wenn die Anfrage dies aktiviert:

- `CallToolAsync` aktiviert es nicht, daher wird das Ergebnis inline mit
  `resultType: "complete"`.
- `CallToolAsTaskAsync` fügt die Erweiterung der Anfrage hinzu. Der Server gibt
  ein `CreateTaskResult` mit `resultType: "task"`, einer Task-ID und einem Polling-
  Intervall zurück und führt das Tool dann im Hintergrund aus.
- `GetTaskAsync(taskId)` gibt `working` zurück, bis der Task
  `completed`, `failed`erreicht, oder `cancelled`. Warte `PollIntervalMs` zwischen den Aufrufen.
- `CancelTaskAsync(taskId)` sagt nur aus, dass der Task angehalten werden soll. Führe weiterhin
  Polling aus, um den endgültigen Status zu sehen. Ein bereits abgeschlossener Task behält seinen
  Status.

## Tasks an den Aufrufer binden

`InMemoryMcpTaskStore` verfolgt nicht, wer einen Task erstellt hat. Für sich genommen kann jeder
Client, der eine Task-ID erfährt, diesen Task lesen oder abbrechen. `OwnedTaskStore`
umschließt den gemeinsam genutzten Speicher einmal pro Aufrufer:

- `CreateTaskAsync` zeichnet den Aufrufer als Eigentümer auf.
- `GetTaskAsync` gibt `null` für den Task eines anderen Aufrufers zurück. Das SDK
  antwortet dann mit `-32602 Unknown task`, demselben Fehler wie bei einer fehlenden ID, sodass
  niemand die Task-IDs anderer Aufrufer herausfinden kann.
- `SetCancelledAsync` und `ResolveInputRequestsAsync` lösen denselben Fehler aus
  für den Task eines anderen Aufrufers.

Die Ablehnung des Abbruchs muss **auslösen**. In SDK 2.4.1 ignoriert der `tasks/cancel` Handler
das `bool` , das er `SetCancelledAsync` zurückgibt. Danach bricht er die
laufende Arbeit ab, falls sie auf derselben Serverinstanz ausgeführt wird, und bestätigt den Vorgang immer
. Die `different caller denied` Prüfung schlägt fehl, wenn der Speicher
den Aufrufer ignoriert oder `false` statt eine Ausnahme auszulösen zurückgibt.

## Einschränkungen

- **In-Memory-Speicher.** Tasks überstehen keinen Neustart. Die
  [Python-Lösung](../python/README.md) zeigt einen dauerhaften SQLite-Speicher, der
  einen Task in einem neuen Prozess fortsetzt.
- **Die Aufruferidentität ist eine festgelegte Zeichenfolge.** stdio hat einen lokalen Benutzer, daher verwendet der
  Server `local:stdio`. Über HTTP wird der Aufrufer aus dem
  authentifizierten Prinzipal abgeleitet. Diese HTTP-Bindung ist **NICHT VERIFIZIERT**: dieses Beispiel
  implementiert oder testet sie nicht.
- **Beide Pakete gemeinsam aktualisieren.** `ModelContextProtocol.Extensions.Tasks`
  2.4.1 hängt genau von `ModelContextProtocol` 2.4.1 (`[2.4.1]`)ab, daher pinne
  beide auf dieselbe Version. Lies vor dem Upgrade die
  [Versionshinweise](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.1)
  bevor du aktualisierst.
- **Clients zuerst aktualisieren.** Ab 2.4.1 enthalten Task-Ergebnisse immer
  `ttlMs`, und eine unbegrenzte Lebensdauer wird als `"ttlMs": null`gesendet. Task-Clients
  mit Version 2.4.0 können das nicht lesen `null`
  ([#2067](https://github.com/modelcontextprotocol/csharp-sdk/pull/2067)).
  Dieser Server setzt `DefaultTimeToLive` auf 15 Minuten, daher sendet er eine Zahl.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->