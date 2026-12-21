# Tasks-Erweiterung: eine Task statt eines Promise zurückgeben

Diese Lektion richtet sich nach der [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Manche Tool-Aufrufe dauern länger, als ein Client warten sollte. Mit der Tasks-
Erweiterung kann ein Server mit einer `tools/call` Task-Referenz statt mit
einem Ergebnis antworten. Dein Client speichert diese Referenz, trennt die Verbindung und fragt später erneut nach.
Er kann auch nach einem Neustart erneut nachfragen.

Stell dir eine Task wie einen Garderobenbon vor. Du gibst deinen Mantel ab und erhältst einen
Bon, statt am Schalter zu warten. Du kannst gehen, später nur mit
dem Bon zurückkommen und fragen, ob dein Mantel fertig ist. Der Bon beweist allerdings nicht, dass
der Mantel dir gehört – die Garderobe prüft also weiterhin, wer du bist.

> [!IMPORTANT]
> Tasks ist eine offizielle MCP- **Erweiterung**, und gehört nicht zum Kernprotokoll. Die
> [Übersicht zu Erweiterungen](https://modelcontextprotocol.io/extensions/overview)
> führt sie als **Beta**, auf dem Weg zum Core ((Stand: 2026-12-04; auf der Seite
> wird kein Datum für diese Stufe genannt)). Clients und Server verwenden sie nur, nachdem
> sie die Unterstützung dafür ausgehandelt haben. Das Python-SDK 2.3.0 bietet keine integrierte Tasks-Implementierung.
> Es kennt nur die älteren experimentellen Task-Typen von 2025-11-25. Dieses Lab
> implementiert den Wire-Vertrag der Erweiterung selbst und verwendet dafür die Extension-
> Hooks des SDKs: `Extension` und `MethodBinding` auf dem Server sowie `ClientExtension`
> und `ResultClaim` auf dem Client.

## Lernziele

- Tasks für `io.modelcontextprotocol/tasks` jede Anfrage aktivieren und zeigen, dass ein
  Server Tasks niemals für einen Client verwendet, der sie nicht aktiviert hat.
- Beide Ergebnisformen eines Tools verarbeiten: ein unmittelbares `CallToolResult` Ergebnis
  und eine `CreateTaskResult` Task mit `resultType: "task"`.
- einer Task-Referenz speichern, Client und Server neu starten und dieselbe
  Referenz mit `tasks/get`.
- der vom Server vorgeschlagenen Wartezeit `pollIntervalMs`abfragen und andernfalls auf Backoff
  mit Jitter zurückgreifen.
- Eine Anfrage nach Eingaben während einer Task mit `tasks/update`.
- beantworten. Abschließende Ergebnisse und Fehler lesen und `tasks/cancel` als Anfrage
  statt als Garantie verstehen.
- Einem anderen Aufrufer den Zugriff auf eine Task-Referenz verweigern.
- Die allgemeinen Regeln zur Aushandlung von Erweiterungen aus SEP-2133 auf jede
  Erweiterung anwenden, nicht nur auf Tasks.

## Voraussetzungen

Schließe [zustandslose Anfragen](../../03-GettingStarted/17-stateless-core/README.md),
[Anfragen mit mehreren Roundtrips](../../03-GettingStarted/18-multi-round-trip/README.md),
und [erweiterte Protokollfunktionen](../mcp-protocol-features/README.md)ab. In der
Lektion zu Anfragen mit mehreren Roundtrips werden `inputRequests` und `inputResponses`erläutert, die
Tasks wiederverwendet.

| Sprache | Laufzeit | Festgelegtes SDK | Anleitung |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python-Lösung](solution/python/README.md) |

Es sind weder Cloud-Ressourcen noch Modellzugangsdaten erforderlich. Die Demo verwendet den
stdio-Transport. Die Tests führen den Server außerdem über Streamable HTTP im
Speicher mit zwei Demo-Aufrufern aus. Plane etwa 60 bis 75 Minuten ein.

## Wann du eine Task verwenden solltest

Mehrere MCP-Funktionen behandeln das Thema „Das dauert eine Weile“. Sie beantworten unterschiedliche
Fragen.

| Mechanismus | Beantwortete Frage | Gültigkeitsdauer |
| --- | --- | --- |
| Fortschrittsbenachrichtigungen | „Wie läuft diese Anfrage?“ | Nur solange der Antwort-Stream der Anfrage geöffnet ist. Siehe [erweiterte Protokollfunktionen](../mcp-protocol-features/README.md#progress-and-cancellation). |
| Abonnements | „Sag mir Bescheid, wenn sich der Katalog ändert.“ | Nur solange ein `subscriptions/listen` Stream geöffnet ist. Siehe [Abonnements](../../03-GettingStarted/19-subscriptions/README.md). |
| Tasks | „Ich frage später noch einmal nach.“ | Der Server hält den Zustand der Task vor, sodass er eine Verbindungsunterbrechung überdauert – bis ihre TTL abläuft. |
| Idempotenzschlüssel oder Vorgangsschlüssel | „Hast du das bereits erledigt?“ | Solange deine Anwendung den Schlüssel speichert. Das ist eine Designentscheidung auf Anwendungsebene, keine MCP-Funktion. |

Ein Idempotenzschlüssel verhindert, dass ein wiederholter Aufruf einen Seiteneffekt erneut auslöst. Eine Job-
ID, die ein Tool als Text zurückgibt, ist lediglich Inhalt eines gewöhnlichen Ergebnisses. In beiden
Fällen kann ein allgemeiner MCP-Client den Ausgang nicht abfragen, und der Server
gibt niemals `resultType: "task"`zurück. Bei Tasks definiert das Protokoll selbst die
Referenz, die Abfragemethode, den Austausch von Eingaben und die Endzustände, sodass
jeder Client, der die Erweiterung unterstützt, der Task folgen kann.

## Eine Erweiterung aushandeln

Für Erweiterungen gelten unabhängig davon, welche du verwendest, dieselben Regeln. Die
[Versionsverwaltungsseite](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#extension-negotiation)
besagt:

- Erweiterungskennungen **MÜSSEN** den `_meta` Regeln für die Benennung von Schlüsseln folgen und ein
  obligatorisches Präfix haben. Eine Kennung wie `tasks` allein ist ungültig.
- Wenn eine Partei eine Erweiterung unterstützt und die andere nicht, muss die unterstützende
  Partei **ENTWEDER** zum Verhalten des Kernprotokolls zurückkehren oder die
  Anfrage mit einem geeigneten Fehler ablehnen.
- Erweiterungen **SOLLTEN** ihr erwartetes Fallback-Verhalten dokumentieren.

[SEP-2133](https://modelcontextprotocol.io/seps/2133-extensions) ergänzt, dass
das Herstellerpräfix **EIN** umgekehrter Domainname sein SOLLTE, zum Beispiel
`io.modelcontextprotocol` oder `com.example`. Offizielle Erweiterungen verwenden das Präfix
`io.modelcontextprotocol` .

In 2026-07-28 gibt es keinen Handshake, daher erfolgt die Aushandlung bei jeder Anfrage.
Ein Client gibt die Erweiterung in der Anfrage unter `_meta`:

```json
"_meta": {
  "io.modelcontextprotocol/protocolVersion": "2026-07-28",
  "io.modelcontextprotocol/clientCapabilities": {
    "extensions": { "io.modelcontextprotocol/tasks": {} }
  }
}
```

an. Der Server gibt dieselbe Kennung unter `capabilities.extensions` in
seinem `server/discover` Ergebnis an. Der Wert `{}` bedeutet „unterstützt, ohne Einstellungen“.

Dieses Lab dokumentiert sein Fallback-Verhalten wie folgt:

| Der Client gibt Tasks nicht an und ruft … auf | Der Server … | Grund |
| --- | --- | --- |
| `generate_report` | führt den Bericht synchron aus und gibt ein gewöhnliches, vollständiges Ergebnis zurück. | Die Rückkehr zum Kernverhalten funktioniert, sodass der Server ordnungsgemäß auf die eingeschränkte Funktionalität zurückfällt. |
| `generate_report` mit `require_approval: true` | gibt den Fehler `-32021` mit `data.requiredCapabilities.extensions`. | Eine Genehmigung während der Ausführung erfordert eine Task, daher muss der Server die Anfrage ablehnen. |
| `tasks/get`, `tasks/update`, oder `tasks/cancel` | gibt den Fehler `-32021`. | Die Tasks-Spezifikation verlangt dies für Clients, die die Erweiterung nicht angegeben haben. |

Das SDK setzt auch die Präfixregel durch. Eine `Extension` Unterklasse von
mit einer Kennung ohne Präfix löst einen `TypeError` aus, sobald Python die
Klasse einliest.

## Funktionsweise einer Task

```mermaid
sequenceDiagram
    autonumber
    participant C1 as Client, first run
    participant S as Server
    participant DB as SQLite task store
    participant C2 as Client, after restart

    C1->>S: tools/call generate_report, _meta declares io.modelcontextprotocol/tasks
    S->>DB: Insert the task and its owner, then commit
    S-->>C1: resultType task, taskId, status working, pollIntervalMs 250
    C1->>C1: Save handle.json and exit
    C2->>S: tasks/get with taskId, Mcp-Name header set to taskId
    S->>DB: Load the task for this caller only
    S-->>C2: status input_required, inputRequests approval-1
    C2->>S: tasks/update with inputResponses approval-1
    S-->>C2: Empty acknowledgment
    C2->>S: tasks/get with taskId
    S-->>C2: status completed, result holds the CallToolResult
```

Eine Task befindet sich immer in einem von fünf Zuständen.

| Status | Abschließend | Was `tasks/get` umfasst |
| --- | --- | --- |
| `working` | Nein | `pollIntervalMs` wenn der Server eine vorschlägt |
| `input_required` | Nein | `inputRequests`, enthält jede noch ausstehende Anfrage |
| `completed` | Ja | `result`, das Ergebnis der ursprünglichen Anfrage, auch wenn es `isError: true` |
| `failed` | Ja | `error`, den JSON-RPC-Fehler, der die Task beendet hat |
| `cancelled` | Ja | Keine zusätzlichen Informationen |

## Das Lab ausführen

Richte die [Python-Lösung](solution/python/README.md)ein und führe dann Folgendes aus
`solution/python`:

```powershell
python -W error client.py
```

Der Client startet drei separate Serverprozesse über stdio. Alle drei verwenden
dieselbe SQLite-Datei. Die Ausgabe sieht etwa so aus:

```text
1. Call without opting in to Tasks
2. Call with Tasks, save the handle, and disconnect
3. New client and new server process resume from the saved handle
  input requested (approval-1): Publish the report on 'quarterly incidents'? -> approve
{
  "protocolVersion": "2026-07-28",
  "withoutExtension": {
    "resultType": "complete",
    "text": "Report on quarterly incidents: 3 findings, 0 blockers."
  },
  "approvalWithoutExtension": {
    "code": -32021,
    "message": "Client did not declare required extension 'io.modelcontextprotocol/tasks'"
  },
  "handle": {
    "resultType": "task",
    "status": "working"
  },
  "resumed": {
    "status": "completed",
    "text": "Report on quarterly incidents: 3 findings, 0 blockers."
  }
}
```

| Ausgabe | Bedeutung |
| --- | --- |
| `protocolVersion` | Client und Server haben 2026-07-28 verwendet. |
| `withoutExtension` | Ohne Aktivierung gab dasselbe Tool ein gewöhnliches Ergebnis zurück. Es wurde keine Task erstellt. |
| `approvalWithoutExtension` | Ein Aufruf, der ohne Task nicht abgeschlossen werden kann, wurde mit `-32021`. |
| `handle` | abgelehnt. Nach der Aktivierung gab der Server eine Task-Referenz zurück. Der Client speicherte sie und trennte die Verbindung. |
| `input requested` | Ein neuer Client kommunizierte mit einem neuen Serverprozess, fragte die gespeicherte Referenz ab und stellte fest, dass die Task eine Genehmigung benötigte. |
| `resumed` | Nach der Genehmigung wurde die Task mit demselben Berichtstext abgeschlossen. |

### Den Wire-Trace lesen

Ein Lauf über Streamable HTTP ist gespeichert in
[`fixtures/wire-trace-2026-07-28.json`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/fixtures/wire-trace-2026-07-28.json).
Er zeigt acht Austausche: `server/discover`, die `tools/call` eine
Task zurückgibt, vier `tasks/get` Abfragen, eine `tasks/update`und das abschließende `tasks/get`.
Jede Anfrage enthält `io.modelcontextprotocol/protocolVersion: 2026-07-28`
in `_meta`. Task-IDs wurden durch `<taskId>`ersetzt. Hier ist die Abfrage, bei der festgestellt wird, dass
die Task auf Eingaben wartet:

```json
{
  "request": {
    "headers": {
      "mcp-protocol-version": "2026-07-28",
      "mcp-method": "tasks/get",
      "mcp-name": "<taskId>"
    },
    "body": {
      "jsonrpc": "2.0",
      "id": 6,
      "method": "tasks/get",
      "params": {
        "taskId": "<taskId>",
        "_meta": {
          "io.modelcontextprotocol/protocolVersion": "2026-07-28",
          "io.modelcontextprotocol/clientInfo": { "name": "mcp", "version": "0.1.0" },
          "io.modelcontextprotocol/clientCapabilities": {
            "extensions": { "io.modelcontextprotocol/tasks": {} }
          }
        }
      }
    }
  },
  "response": {
    "status": 200,
    "body": {
      "jsonrpc": "2.0",
      "id": 6,
      "result": {
        "resultType": "complete",
        "taskId": "<taskId>",
        "status": "input_required",
        "statusMessage": "Waiting for approval to publish.",
        "pollIntervalMs": 1000,
        "inputRequests": {
          "approval-1": {
            "method": "elicitation/create",
            "params": { "mode": "form", "message": "Publish the report on 'quarterly incidents'?" }
          }
        }
      }
    }
  }
}
```

In diesem Auszug fehlen einige Felder, etwa `createdAt`, `ttlMs`, die
der Elicitation `requestedSchema`und die `_meta`des Servers. Beachte, dass das
`tasks/get` Ergebnis `resultType: "complete"`verwendet. Nur die `CreateTaskResult`
aus `tools/call` verwendet `"task"`.

Um den gespeicherten Trace zu überprüfen, führe `python -W error wire_trace.py --check`
aus `solution/python`.

## Die Regeln kennen

Diese Regeln stammen aus der
[Tasks-Spezifikation](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md)
, sofern in der Tabelle nichts anderes angegeben ist. Die Schlüsselwörter entsprechen genau denen der Spezifikation.

| Regel | Schlüsselwort | Verwendung im Lab | Quelle |
| --- | --- | --- | --- |
| Ein Server gibt `CreateTaskResult` an einen Client zurück, der die Erweiterung in dieser Anfrage nicht angegeben hat | **DARF NICHT** | `intercept_tool_call` prüft zuerst die in der Anfrage angegebenen Erweiterungen. | [Aushandlung von Funktionen][spec-negotiation] |
| Ein Server gibt `CreateTaskResult` nach eigenem Ermessen und pro Anfrage zurück | **DARF** | `word_count` antwortet stets sofort. `generate_report` gibt eine Task zurück. | [Aushandlung von Funktionen][spec-negotiation] |
| Ein Client, der die Erweiterung angibt, ist darauf vorbereitet, entweder `CallToolResult` oder `CreateTaskResult` | **MUSS** | `TasksClientExtension` gibt an `resultType: "task"`. | [Aushandlung von Funktionen][spec-negotiation] |
| Ein Server, der einen Client ohne Aktivierung nicht ohne Task bedienen kann, gibt `-32021` zurück und nennt die Erweiterung | **MUSS** | `require_approval` ohne Aktivierung | [Aushandlung von Funktionen][spec-negotiation] |
| `resultType` ist `"task"` in `CreateTaskResult` enthalten und niemals in einem anderen Ergebnis | **MUSS**, **DARF NICHT** | Referenzen verwenden `"task"`. `tasks/*` Ergebnisse verwenden `"complete"`. | [Polymorphe Ergebnisse][spec-polymorphic] |
| Ein Server gibt `CreateTaskResult` erst zurück, nachdem die Task dauerhaft erstellt wurde | **DARF NICHT** | Der SQLite-Eintrag wird festgeschrieben, bevor die Referenz zurückgegeben wird. | [Task-Erstellung][spec-creation] |
| Clients beachten `pollIntervalMs`, die sich während einer Task ändern kann | **SOLLTE**, **DARF** | `TaskClient.wait` verwendet das jeweils aktuelle Intervall: 250 ms während der Verarbeitung, 1000 ms während des Wartens auf Eingaben. | [Task-Abfrage][spec-polling] |
| Clients speichern Task-IDs dauerhaft, damit die Abfrage nach einem Neustart fortgesetzt werden kann | **SOLLTE** | `save_handle` und `load_handle` | [Task-Abfrage][spec-polling] |
| Für `input_required`, `inputRequests` enthält jede noch ausstehende Anfrage | **MUSS** | `tasks/get` gibt `approval-1` zurück, bis sie beantwortet wurde. | [Task-Abfrage][spec-polling] |
| Clients behandeln jeden Eintrag `inputRequests` wie die entsprechende eigenständige Anfrage | **MÜSSEN** | Die standardmäßige Antwortregelung `decline_all`lehnt alles ab, was nicht von einer Person geprüft wurde. | [Aktualisierungsanfragen für Tasks][spec-update] |
| Jeder `inputRequests` Schlüssel ist während der gesamten Lebensdauer der Task eindeutig | **MUSS** | `approval-1` wird einmal ausgegeben. Der Client beantwortet jeden Schlüssel einmal. | [Aktualisierungsanfragen für Tasks][spec-update] |
| Ein Server bestätigt `tasks/update` mit einem leeren Ergebnis und ignoriert Schlüssel, für die keine offenen Anfragen vorliegen | **MUSS**, **SOLLTE** | Unbekannte und wiederholte Schlüssel werden bestätigt, haben aber keine Wirkung. | [Anfragen zur Aktualisierung von Tasks][spec-update] |
| Zum Abbrechen wird `tasks/cancel`verwendet, niemals `notifications/cancelled` | **DARF NICHT** | `TaskClient.cancel` | [Task-Abbruch][spec-cancel] |
| Nach einer Abbruchbestätigung kann der Status bei `working` bleiben und in einem anderen Zustand als `cancelled` | **DARF** | Ein laufender Task wird beim nächsten Schritt angehalten. Ein abgeschlossener Task bleibt `completed`. | [Task-Abbruch][spec-cancel] |
| `failed` wird niemals für ein Tool-Ergebnis mit `isError: true`verwendet. Ein fehlgeschlagener Task enthält `error`und sollte `statusMessage` | **DARF NICHT**, **MUSS**, **SOLLTE** | Eine abgelehnte Genehmigung hat den Zustand `completed` mit `isError`. Ein Rendererfehler hat den Zustand `failed` mit `-32603`. | [Fehler bei der Task-Ausführung][spec-exec-errors] |
| Bei Streamable HTTP setzt der Client `Mcp-Name` auf `params.taskId` für `tasks/get`, `tasks/update`und `tasks/cancel` | **MUSS** | Die Request-Modelle setzen `name_param = "taskId"`, sodass das SDK den Header ausfüllt. | [Routing-Header][spec-routing] |
| Ein ungültiger oder unbekannter `taskId` liefert `-32602` | **MUSS** für `tasks/get`, **SOLLTE** für Aktualisierungen und Abbrüche | Alle drei Methoden liefern `-32602` "Failed to retrieve task: Task not found". | [Protokollfehler][spec-protocol-errors] |
| Ein Client, der die Erweiterung nicht deklariert und `tasks/get`, `tasks/update`oder `tasks/cancel` sendet, erhält `-32021` | **MUSS** | `_load` die SDK- `require_client_extension`. | [Protokollfehler][spec-protocol-errors] |
| Task-IDs haben genügend Entropie, damit Dritte sie nicht erraten können | **MUSS** | `secrets.token_urlsafe(32)` | [Sicherheitsüberlegungen][spec-security] |
| Ein Server authentifiziert und autorisiert jede Task-Anfrage | **MUSS** | Jeder Task wird zusammen mit seinem Besitzer gespeichert und nur für diesen geladen. | [Sicherheitsüberlegungen][spec-security] |
| Nach Ablauf der TTL kann ein Server einen Task als `failed` markieren und ihn löschen | **DARF** | Das Lab löscht einen abgelaufenen Task und gibt `-32602` "Task has expired" zurück. | [Task-Abfragen][spec-polling] |
| Über HTTP weist ein Server einen `Mcp-Name` Header zurück, der nicht mit dem Body übereinstimmt, und antwortet mit HTTP 400. Das `-32020` | **MUSS** (Core) | `check_routing_header` | [Validierung durch den Streamable-HTTP-Server](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) |

### Übung in diesem Lab

Diese Entscheidungen sind keine Anforderungen der Spezifikation. Es handelt sich um technische Vorgehensweisen, die
das Lab sicherer oder leichter nachvollziehbar machen.

- **Gleicher Fehler bei Tasks anderer Aufrufer.** Die Spezifikation verlangt eine
  Autorisierungsprüfung bei jeder Task-Anfrage, legt aber keinen Fehler für einen
  falschen Aufrufer fest. Das Lab gibt denselben Fehler `-32602` "Task not found" aus wie
  bei einem nicht vorhandenen Task, sodass ein Aufrufer nicht herausfinden kann, ob ein Task eines anderen
  existiert.
- **Wartezeit mit Jitter.** Wenn der Server ein Intervall vorgibt,
  wartet der Client so lange zuzüglich eines zufälligen Jitters von bis zu 10 %, wodurch viele
  Clients zeitlich verteilt werden. Ohne Vorgabe erhöht sich die Wartezeit von 1 Sekunde auf höchstens 30
  Sekunden.
- **`Mcp-Name` Validierung für `tasks/*`.** In der Core-Header-Tabelle ist
  `Mcp-Name` nur für `tools/call`, `resources/read`, und `prompts/get`, aufgeführt
  und das SDK prüft nur diese Methoden. Da die Tasks-Spezifikation Clients auffordert,
  zur Weiterleitung zu senden, wendet `Mcp-Name` das Lab die Core-Regel zur Servervalidierung auch auf
  an, `tasks/*` damit Router und Server nicht unterschiedlicher Auffassung darüber sind,
  für welchen Task eine Anfrage bestimmt ist.
- **Ein Worker mit verzögerter Ausführung.** Der simulierte Bericht wird bei jedem Laden des
  Tasks anhand der Uhr um einen Schritt weitergeführt. So bleiben die Tests deterministisch.
  Ein echter Server führt die Arbeit im Hintergrund oder über eine Warteschlange aus.
- **SQLite-Speicherung.** SQLite reicht aus, um nachzuweisen, dass ein Task einen
  Neustart übersteht. Bei einer Bereitstellung mit mehreren Serverinstanzen ist ein gemeinsamer Speicher erforderlich
  oder ein Routing anhand von `Mcp-Name` an die Instanz, auf der der Task gespeichert ist.
- **Ein lokaler Principal über stdio.** Stdio bietet keine Authentifizierung, daher gehört jeder
  stdio-Task dem lokalen Benutzer. Über HTTP gehören Tasks dem
  authentifizierten Aufrufer.
- **Fest codierte Demo-Tokens.** Die HTTP-Tests akzeptieren `alice-token` und
  `bob-token`. Ein echter Server validiert die Tokens, die ein Autorisierungsserver
  ausstellt.

> [!WARNING]
> Eine Task-ID ist kein Beweis dafür, dass der Aufrufer den Task sehen darf. Die Spezifikation
> erlaubt einem Server zwar, Task-IDs als Bearer-Tokens für seinen gespeicherten Zustand zu behandeln,
> verlangt aber dennoch bei jeder Task-Anfrage eine Authentifizierungs- und Autorisierungsprüfung.
> Jeder Task muss an den Aufrufer gebunden sein, der ihn erstellt hat.

## Den Server verstehen

[`server.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/server.py) definiert eine Erweiterungsklasse.
`intercept_tool_call` wird vor der normalen Toolverarbeitung des SDK ausgeführt und kann daher
die Form des Ergebnisses auswählen:

```python
if not client_declared_tasks(ctx):
    if arguments.require_approval:
        # Mid-flight approval needs a task, so reject with -32021.
        require_client_extension(ctx, TASKS_EXTENSION)
    # Graceful degradation: run synchronously and return a core result.
    return await call_next(ctx)
record = self._create(principal_of(ctx), arguments)
return {"resultType": "task", **self._task_view(record)}
```

`methods()` registriert `tasks/get`, `tasks/update`und `tasks/cancel` als
`MethodBinding` Objekte, die das SDK nur für die Protokollversion
2026-07-28 bereitstellt. Jede Task-Methode lädt den Task auf dieselbe Weise und in dieser Reihenfolge:

1. Prüfen, ob `Mcp-Name` mit `params.taskId` über HTTP übereinstimmt.
2. Prüfen, ob diese Anfrage die Erweiterung deklariert hat.
3. Den Task nur für den Aufrufer laden, dem er gehört.
4. Den Task löschen und einen Fehler zurückgeben, wenn seine TTL abgelaufen ist.
5. Die simulierte Arbeit bis zur aktuellen Zeit fortschreiben.

`tasks/cancel` zeichnet lediglich die Absicht auf. Ein laufender Task wird an seiner nächsten
Schrittgrenze angehalten. Bei einem Task, der auf Eingaben wartet, ist keine Arbeit im Gang, daher wird er
sofort abgebrochen. Ein Task, der bereits beendet wurde, behält seinen Endzustand.

Das Lab implementiert weder `tasks/result` noch `tasks/list`. Diese gehören zur
älteren experimentellen Tasks-API und sind in der Erweiterung nicht enthalten.

## Den Client verstehen

[`client.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/client.py) bietet zwei Möglichkeiten, einen Task zu verwenden.

- **Transparent.** `TasksClientExtension` deklariert die Erweiterung und fordert
  Ergebnisse mit `resultType: "task"`. `Client.call_tool` an und fragt anschließend den Task
  für Sie ab und gibt das endgültige `CallToolResult`zurück, sodass Ihr Code genauso aussieht
  wie bei einem Aufruf ohne Task.
- **Explizit.** `session.call_tool(..., allow_claimed=True)` gibt das unverarbeitete
  Handle zurück. Speichern Sie es und übergeben Sie es später an `TaskClient.wait`, das den Task abfragt, jede Eingabe
  einmal beantwortet und den Endzustand zurückgibt.

```python
handle = await first.session.call_tool("generate_report", arguments, allow_claimed=True)
save_handle(handle_file, handle)
# ...later, in a new process...
saved = load_handle(handle_file)
state = await TaskClient(second.session, answer=approve_and_show).wait(saved)
```

`final_result` wandelt einen beendeten Task in das um, was `tools/call` der Aufruf
zurückgegeben hätte. Bei `MCPError` löst es `failed` und bei `TaskCancelledError` aus.
`cancelled`.

> [!NOTE]
> In der Demo wird die Eingabeanfrage automatisch genehmigt, damit sie ohne
> Sie ausgeführt werden kann. In einem echten Host zeigen Sie die Abfrage einer Person, genau wie bei einer direkten
> Anfrage. `elicitation/create` Ein Task ist kein Kanal mit höherem Vertrauensniveau.

## Das Verhalten überprüfen

Führen Sie im Verzeichnis [`solution/python`](solution/python/README.md)die 21 Tests in
`test_tasks.py`:

```powershell
python -W error -m unittest -v test_tasks
```

Die meisten Tests prüfen auch einen negativen Fall und schlagen daher aus dem richtigen Grund fehl, wenn
das Verhalten nicht mehr stimmt.

| Test | Was damit nachgewiesen wird |
| --- | --- |
| `test_without_opt_in_same_call_returns_complete_result_and_creates_no_task` | Ohne Opt-in gibt der Aufruf ein vollständiges Ergebnis zurück und der Task-Speicher bleibt leer. Derselbe Aufruf mit Opt-in erstellt einen Task. |
| `test_tasks_methods_without_negotiation_are_rejected_with_32021` | `tasks/get`, `tasks/update`, und `tasks/cancel` von einem Client, der die Erweiterung nicht deklariert hat, geben `-32021` zurück und nennen die Erweiterung. Der abgelehnte Abbruch hat keine Wirkung. |
| `test_call_that_needs_a_task_is_rejected_with_32021_without_opt_in` | Ein Aufruf, der nicht ohne einen Task ausgeführt werden kann, wird abgelehnt und es wird kein Task erstellt. |
| `test_server_advertises_tasks_and_identifiers_need_a_vendor_prefix` | `server/discover` bewirbt die Erweiterung für 2026-07-28. Eine Kennung ohne Präfix wird zurückgewiesen. |
| `test_opted_in_client_gets_immediate_result_for_fast_tool_and_task_for_long_tool` | Ein Client mit Opt-in erhält sofort ein Ergebnis von `word_count` und einen Task von `generate_report`. Ungültige Argumente führen zu einem Toolfehler, nicht zu einem Task. |
| `test_call_tool_resolves_a_task_transparently` | `Client.call_tool` gibt das endgültige Ergebnis eines Tasks zurück. |
| `test_task_survives_client_and_server_restart` | Ein neuer Server und ein neuer Client setzen den gespeicherten Handle anhand derselben SQLite-Datei bis zum Abschluss fort. Der gespeicherte Handle enthält keinen Besitzer. Ein leerer Speicher gibt "Task not found" zurück. |
| `test_poll_loop_honours_suggested_interval_and_sends_task_id_in_mcp_name` | Bei deaktiviertem Jitter und einer simulierten Uhr wartet der Client genau die vorgegebenen Intervalle (250 ms und dann 1000 ms, während er auf Eingaben wartet). Jede `tasks/*` Anfrage enthält ihre Task-ID in `Mcp-Name`. |
| `test_poll_delay_adds_bounded_jitter_and_backs_off_without_a_suggestion` | Technische Vorgehensweise: Jitter verlängert die Wartezeit nur und bleibt unter 10 %. Ohne Vorgabe verdoppelt sich die Verzögerung bis auf 30 Sekunden. |
| `test_tasks_request_with_wrong_mcp_name_is_rejected_with_32020` | Ein falscher oder fehlender `Mcp-Name` führt zu HTTP 400 und `-32020`. Der richtige Header liefert den Task zurück. |
| `test_tasks_update_supplies_requested_input_and_task_resumes` | `tasks/update` beantwortet `approval-1`, und der Task wird fortgesetzt und abgeschlossen. Unbekannte und wiederholte Schlüssel werden ignoriert. |
| `test_declined_input_completes_with_tool_error_not_failed` | Eine abgelehnte Genehmigung endet mit dem Status `completed` und `isError: true`, nicht mit `failed`. |
| `test_completed_task_carries_the_tool_result` | Ein abgeschlossener Task enthält das Tool-Ergebnis. Ein laufender Task hat noch kein Ergebnis. |
| `test_failed_task_carries_the_json_rpc_error` | Ein fehlgeschlagener Task enthält `-32603` und eine Statusmeldung. `final_result` löst den Fehler aus. |
| `test_cancel_is_intent_and_task_stops_at_next_step` | Nach der Abbruchbestätigung befindet sich der Task weiterhin im Zustand `working`. Erst `cancelled` nach seinem nächsten Schritt wird er abgebrochen. |
| `test_cancel_after_completion_keeps_completed_and_waiting_task_cancels_at_once` | Das Abbrechen eines beendeten Tasks lässt ihn im Zustand `completed`. Ein Task, der auf Eingaben wartet, wird sofort abgebrochen. |
| `test_different_principal_is_denied_the_handle` | Ein anderer Aufrufer mit der richtigen Task-ID erhält von allen drei Task-Methoden "Task not found". Der Task des Besitzers wird weiterhin abgeschlossen. |
| `test_unknown_and_expired_task_ids_are_invalid_params` | Unbekannte und abgelaufene Task-IDs geben `-32602`zurück, und ein abgelaufener Task wird gelöscht. |
| `test_committed_trace_proves_a_2026_07_28_tasks_run` | Der aufgezeichnete Trace enthielt bei jeder Anfrage 2026-07-28. Eine herabgestufte Version oder ein fehlendes `Mcp-Name` wird erkannt. |
| `test_fresh_capture_matches_the_committed_trace` | Eine neue Aufzeichnung stimmt mit dem gespeicherten Trace überein. |
| `test_documented_client_resumes_in_new_processes` | `client.py` wird in echten Unterprozessen ausgeführt, gibt den zuvor gezeigten Bericht aus und entfernt sein Zustandsverzeichnis. |

## Fehlerbehebung

| Symptom | Ursache und Behebung |
| --- | --- |
| `-32021` "Client did not declare required extension" | Die Anfrage hat `io.modelcontextprotocol/tasks`nicht deklariert. Übergeben Sie `extensions=[TasksClientExtension()]` an `Client`. Die Deklaration gilt pro Anfrage, daher muss sie in jeder Task-Anfrage enthalten sein. |
| `-32602` "Failed to retrieve task: Task not found" | Die ID ist falsch, der Task gehört einem anderen Aufrufer oder der Server wurde mit einer anderen `--db` Datei gestartet. |
| `-32602` "Failed to retrieve task: Task has expired" | Die TTL des Tasks von 15 Minuten ist abgelaufen. Starten Sie einen neuen Task. |
| HTTP 400 mit `-32020` | `Mcp-Name` stimmt nicht überein mit `params.taskId`. Senden Sie die Task-Request-Modelle aus `client.py`, die den Header für Sie setzen. |
| `UnexpectedClaimedResult` | Sie haben `session.call_tool` für ein Task-Ergebnis ohne `allow_claimed=True`aufgerufen. Verwenden Sie `Client.call_tool`, oder übergeben Sie `allow_claimed=True` und verwalten Sie das Handle selbst. |
| `test_fresh_capture_matches_the_committed_trace` schlägt nach einem SDK-Upgrade fehl | Der Trace protokolliert den Clientnamen und die Version des SDK. Generiere ihn erneut mit `python -W error wire_trace.py` und überprüfe den Diff. |

## Was dies ersetzt

Die Spezifikation vom 2025-11-25 enthielt ein experimentelles
[Tasks-Hilfsprogramm](https://modelcontextprotocol.io/specification/2025-11-25/basic/utilities/tasks)
im Kernprotokoll. Es verwendete einen `task` Parameter in der Anfrage, eine blockierende
`tasks/result` Methode und `tasks/list`.
[SEP-2663](https://modelcontextprotocol.io/seps/2663-tasks-extension) verschob
Tasks in diese Erweiterung und änderte das Design:

- Der Server entscheidet für jede Anfrage, ob er eine Task zurückgibt. Der Client
  gibt lediglich an, dass er eine verarbeiten kann.
- `tasks/get` gibt das Endergebnis direkt zurück, sodass es keine `tasks/result`.
- Es gibt keine `tasks/list`, sodass ein Aufrufer die
  Tasks eines anderen Aufrufers nicht entdecken kann.
- Eingaben während der Ausführung verwenden `inputRequests` und `tasks/update`, dieselben Formen
  wie Anfragen mit mehreren Roundtrips.

Die Erweiterung ist nicht drahtkompatibel mit der experimentellen Version. Kopiere keine
älteren `tasks/result` oder `tasks/list` Beispiele in eine aktuelle
Implementierung. Der Server dieses Labs beantwortet beide Methoden mit `-32601` Methode
nicht gefunden.

Dieses Lab ist die praktische Fortsetzung des Absatzes zu Tasks in
[erweiterte Protokollfunktionen](../mcp-protocol-features/README.md#logging-and-extensions),
das Tasks bewusst nicht bewirbt. Weitere Beta-Erweiterungen findest du unter
[Beta-Erweiterungen](../mcp-beta-extensions/README.md).

## Einschränkungen

Diese Aspekte wurden nicht getestet. Behandle sie als **NICHT VERIFIZIERT**.

- Andere Sprachen. Hier ist nur die Python-Lösung dokumentiert.
- Echte OAuth-, TLS- und Netzwerk-Listener. Die HTTP-Tests verwenden einen speicherinternen
  ASGI-Transport und festgelegte Demo-Tokens.
- `notifications/tasks` über `subscriptions/listen`. Ein Server **DARF** den
  Taskstatus auf diese Weise übertragen, aber dieses Lab verwendet nur Polling.
- Serverseitige Ratenbegrenzung für Clients, die häufiger pollen als
  `pollIntervalMs`.
- Weiterleitung anhand von `Mcp-Name` über mehrere Serverinstanzen hinweg.
- Die `-32601` Antworten für `tasks/result` und `tasks/list` wurden geprüft
  durch eine manuelle Anfrage, nicht durch einen Test.

## Herkunft der Quellen

- [Überblick über die Tasks-Erweiterung](https://modelcontextprotocol.io/extensions/tasks/overview)
  und [Überblick über Erweiterungen](https://modelcontextprotocol.io/extensions/overview),
  der die Beta-Stufe angibt. Die Stufen werden definiert von
  [SEP-3392](https://modelcontextprotocol.io/seps/3392-extension-lifecycle).
- Tasks-Spezifikation und Schema, festgelegt auf `modelcontextprotocol/ext-tasks`
  Commit `cc9aaac1047a9440b07486e38f37060bbebeef4c`:
  [`specification/2026-07-28/tasks.md`](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md)
  und
  [`schema/2026-07-28/schema.ts`](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/schema/2026-07-28/schema.ts).
- [SEP-2663: Tasks-Erweiterung](https://modelcontextprotocol.io/seps/2663-tasks-extension)
  und [SEP-2133: Erweiterungen](https://modelcontextprotocol.io/seps/2133-extensions).
- Core-Seiten vom 2026-07-28:
  [Aushandlung von Erweiterungen](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#extension-negotiation),
  [Fehlercodes](https://modelcontextprotocol.io/specification/2026-07-28/basic/index),
  und [Validierung des Streamable-HTTP-Servers](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation).
- `mcp==2.3.0` (installierten Wheel): `mcp/server/extension.py` (`MethodBinding`,
  `Extension`, `intercept_tool_call`), `mcp/client/extension.py`
  (`ResultClaim`, `ClientExtension`), `mcp/server/mcpserver/server.py`
  (`require_client_extension`), `mcp/shared/inbound.py` (`Mcp-Name` Behandlung),
  `mcp/server/request_state.py` (`authenticated_principal`), und
  `mcp_types/_types.py` (die Tasktypen, die nur in der Spezifikation vom 2025-11-25 enthalten waren).

Zurück zum [Lernpfad des Moduls](../README.md#lessons-and-sample-projects).

[spec-negotiation]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#capability-negotiation
[spec-polymorphic]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#polymorphic-results
[spec-creation]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-creation
[spec-polling]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-polling
[spec-update]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-update-requests
[spec-cancel]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-cancellation
[spec-exec-errors]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-execution-errors
[spec-routing]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#streamable-http-routing-headers
[spec-protocol-errors]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#protocol-errors
[spec-security]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#security-considerations

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->