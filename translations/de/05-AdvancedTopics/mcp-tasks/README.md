# Tasks-Erweiterung: eine Aufgabe statt eines Promise zurückgeben

Diese Lektion bezieht sich auf die [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Manche Tool-Aufrufe dauern länger, als ein Client warten sollte. Mit der Tasks-
Erweiterung kann ein Server auf ein `tools/call` mit einem Task-Handle antworten, statt
mit einem Ergebnis. Ihr Client speichert dieses Handle, trennt die Verbindung und fragt später erneut nach.
Das geht auch nach einem Neustart.

Stellen Sie sich eine Aufgabe wie einen Garderobenschein vor. Sie geben Ihren Mantel ab und erhalten einen
Schein, statt am Schalter zu warten. Sie können weggehen, nur mit dem Schein
zurückkommen und fragen, ob Ihr Mantel bereit ist. Der Schein beweist allerdings nicht, dass
der Mantel Ihnen gehört, daher prüft die Garderobenaufsicht trotzdem Ihre Identität.

> [!IMPORTANT]
> Tasks ist eine offizielle MCP-**Erweiterung** und kein Teil des Kernprotokolls. Die
> [Übersicht über die Erweiterungen](https://modelcontextprotocol.io/extensions/overview)
> führt sie als **Beta** auf, auf dem Weg zum Kern (überprüft am 2026-12-04; auf der Seite
> ist kein Datum für diese Phase angegeben). Clients und Server verwenden sie nur, nachdem
> sie sie ausgehandelt haben. Das Python SDK 2.3.0 hat keine integrierte Tasks-Implementierung.
> Seine einzigen Task-Typen sind die älteren experimentellen Typen von 2025-11-25. Dieses Lab
> implementiert den Wire-Vertrag der Erweiterung selbst, unter Verwendung der Extension-
> Hooks des SDK: `Extension` und `MethodBinding` auf dem Server sowie `ClientExtension`
> und `ResultClaim` auf dem Client.

## Lernziele

- `io.modelcontextprotocol/tasks` pro Anfrage aktivieren und zeigen, dass ein
  Server Tasks niemals für einen Client verwendet, der dem nicht zugestimmt hat.
- Beide Ergebnisformen eines Tools verarbeiten: ein sofortiges `CallToolResult` und
  ein `CreateTaskResult` mit `resultType: "task"`.
- Ein Task-Handle speichern, Client und Server neu starten und dasselbe
  Handle mit `tasks/get` bis zum Abschluss abfragen.
- Das vom Server vorgeschlagene `pollIntervalMs` beachten und auf Backoff
  mit Jitter zurückgreifen, wenn der Server keines vorschlägt.
- Eine Eingabeanfrage während der Ausführung einer Aufgabe mit `tasks/update` beantworten.
- Abschlussergebnisse und Fehler lesen und `tasks/cancel` als Anfrage
  statt als Garantie behandeln.
- Einem anderen Aufrufer ein Task-Handle verweigern.
- Die allgemeinen Regeln zur Aushandlung von Erweiterungen aus SEP-2133 auf jede
  Erweiterung anwenden, nicht nur auf Tasks.

## Voraussetzungen

Schließen Sie [zustandslose Anfragen](../../03-GettingStarted/17-stateless-core/README.md),
[Anfragen mit mehreren Roundtrips](../../03-GettingStarted/18-multi-round-trip/README.md)
und [erweiterte Protokollfunktionen](../mcp-protocol-features/README.md) ab. In der Lektion zu
Anfragen mit mehreren Roundtrips werden `inputRequests` und `inputResponses` erklärt, die
Tasks wiederverwendet.

| Sprache | Laufzeit | Festgelegte SDK-Version | Anleitung |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python-Lösung](solution/python/README.md) |

Es sind keine Cloud-Ressourcen oder Modell-Anmeldedaten erforderlich. Die Demo verwendet den
stdio-Transport. Die Tests führen den Server außerdem über Streamable HTTP im Arbeitsspeicher
mit zwei Demo-Aufrufern aus. Planen Sie etwa 60 bis 75 Minuten ein.

## Wissen, wann eine Aufgabe verwendet werden sollte

Verschiedene MCP-Funktionen befassen sich mit „Das dauert eine Weile“. Sie beantworten unterschiedliche
Fragen.

| Mechanismus | Welche Frage er beantwortet | Wie lange er gilt |
| --- | --- | --- |
| Fortschrittsbenachrichtigungen | „Wie läuft diese Anfrage?“ | Nur solange der Antwortstream der Anfrage offen ist. Siehe [erweiterte Protokollfunktionen](../mcp-protocol-features/README.md#progress-and-cancellation). |
| Abonnements | „Sag mir Bescheid, wenn sich der Katalog ändert.“ | Nur solange ein `subscriptions/listen`-Stream offen ist. Siehe [Abonnements](../../03-GettingStarted/19-subscriptions/README.md). |
| Tasks | „Ich frage später noch einmal nach.“ | Der Server hält den Zustand der Aufgabe vor, sodass er eine Verbindungsunterbrechung übersteht, bis die TTL abläuft. |
| Idempotenzschlüssel oder Vorgangsschlüssel | „Hast du das bereits erledigt?“ | Solange Ihre Anwendung ihn speichert. Das ist eine Entscheidung beim Anwendungsentwurf und keine MCP-Funktion. |

Ein Idempotenzschlüssel verhindert, dass ein wiederholter Aufruf einen Seiteneffekt erneut auslöst. Eine Job-
-ID, die ein Tool als Text zurückgibt, ist einfach Inhalt in einem gewöhnlichen Ergebnis. In beiden
Fällen kann ein generischer MCP-Client das Ergebnis nicht abfragen, und der Server gibt niemals
`resultType: "task"` zurück. Mit Tasks definiert das Protokoll selbst das
Handle, die Abfragemethode, den Eingabeaustausch und die Endzustände, sodass
jeder Client, der die Erweiterung unterstützt, der Aufgabe folgen kann.

## Eine Erweiterung aushandeln

Für Erweiterungen gelten dieselben Regeln, unabhängig davon, welche Sie verwenden. Auf der
[Versionsseite](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#extension-negotiation)
steht:

- Erweiterungskennungen **MÜSSEN** den Namensregeln für `_meta`-Schlüssel folgen und ein
  obligatorisches Präfix haben. Eine Kennung wie `tasks` allein ist ungültig.
- Wenn eine Partei eine Erweiterung unterstützt und die andere nicht, **MUSS** die unterstützende
  Partei entweder zum Verhalten des Kernprotokolls zurückkehren oder die
  Anfrage mit einem passenden Fehler ablehnen.
- Erweiterungen **SOLLTEN** das erwartete Rückfallverhalten dokumentieren.

[SEP-2133](https://modelcontextprotocol.io/seps/2133-extensions) ergänzt, dass
das Anbieterpräfix **SOLLTE** ein umgekehrter Domänenname sein, zum Beispiel
`io.modelcontextprotocol` oder `com.example`. Offizielle Erweiterungen verwenden das
Präfix `io.modelcontextprotocol`.

In 2026-07-28 gibt es keinen Handshake, daher findet die Aushandlung bei jeder Anfrage statt.
Ein Client deklariert die Erweiterung in `_meta` der Anfrage:

```json
"_meta": {
  "io.modelcontextprotocol/protocolVersion": "2026-07-28",
  "io.modelcontextprotocol/clientCapabilities": {
    "extensions": { "io.modelcontextprotocol/tasks": {} }
  }
}
```

Der Server gibt dieselbe Kennung unter `capabilities.extensions` in
seinem `server/discover`-Ergebnis bekannt. Der Wert `{}` bedeutet „unterstützt, keine Einstellungen“.

Dieses Lab dokumentiert sein Rückfallverhalten so:

| Der Client deklariert Tasks nicht und ruft ... auf | Der Server ... | Warum |
| --- | --- | --- |
| `generate_report` | Führt den Bericht synchron aus und gibt ein gewöhnliches, vollständiges Ergebnis zurück. | Die Rückkehr zum Verhalten des Kernprotokolls funktioniert, sodass der Server geordnet zurückfällt. |
| `generate_report` mit `require_approval: true` | Gibt den Fehler `-32021` mit `data.requiredCapabilities.extensions` zurück. | Eine Genehmigung während der Ausführung erfordert eine Aufgabe, daher muss der Server die Anfrage ablehnen. |
| `tasks/get`, `tasks/update` oder `tasks/cancel` | Gibt den Fehler `-32021` zurück. | Die Tasks-Spezifikation verlangt dies für Clients, die die Erweiterung nicht deklariert haben. |

Das SDK setzt auch die Präfixregel durch. Wenn eine `Extension`-Unterklasse mit
einer Kennung ohne Präfix definiert wird, löst das einen `TypeError` aus, sobald Python die
Klasse einliest.

## Funktionsweise einer Aufgabe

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

Eine Aufgabe befindet sich immer in einem von fünf Zuständen.

| Status | Endzustand | Was `tasks/get` enthält |
| --- | --- | --- |
| `working` | Nein | `pollIntervalMs`, wenn der Server einen Wert vorschlägt |
| `input_required` | Nein | `inputRequests`, mit allen ausstehenden Anfragen |
| `completed` | Ja | `result`, das Ergebnis der ursprünglichen Anfrage, auch wenn es `isError: true` enthält |
| `failed` | Ja | `error`, der JSON-RPC-Fehler, der die Aufgabe beendet hat |
| `cancelled` | Ja | Nichts Zusätzliches |

## Das Lab ausführen

Richten Sie die [Python-Lösung](solution/python/README.md) ein und führen Sie dann Folgendes aus
`solution/python`:

```powershell
python -W error client.py
```

Der Client startet über stdio drei separate Serverprozesse. Alle drei verwenden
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

| Ausgabe | Was sie zeigt |
| --- | --- |
| `protocolVersion` | Client und Server verwendeten 2026-07-28. |
| `withoutExtension` | Ohne Opt-in gab dasselbe Tool ein gewöhnliches Ergebnis zurück. Es wurde keine Aufgabe erstellt. |
| `approvalWithoutExtension` | Ein Aufruf, der ohne eine Aufgabe nicht abgeschlossen werden kann, wurde mit `-32021` abgewiesen. |
| `handle` | Nach dem Opt-in gab der Server einen Aufgaben-Handle zurück. Der Client speicherte ihn und trennte die Verbindung. |
| `input requested` | Ein neuer Client, der mit einem neuen Serverprozess kommunizierte, fragte den gespeicherten Handle ab und stellte fest, dass die Aufgabe eine Genehmigung benötigte. |
| `resumed` | Nach der Genehmigung wurde die Aufgabe mit demselben Berichtstext abgeschlossen. |

### Den Wire-Trace lesen

Ein Lauf über Streamable HTTP ist gespeichert unter
[`fixtures/wire-trace-2026-07-28.json`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/fixtures/wire-trace-2026-07-28.json).
Er zeigt acht Austauschvorgänge: `server/discover`, das `tools/call`, das eine
Aufgabe zurückgibt, vier `tasks/get`-Abfragen, ein `tasks/update` und das abschließende `tasks/get`.
Jede Anfrage enthält `io.modelcontextprotocol/protocolVersion: 2026-07-28`
in `_meta`. Aufgaben-IDs werden durch `<taskId>` ersetzt. Hier ist die Abfrage, bei der festgestellt wird,
dass die Aufgabe auf Eingaben wartet:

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

Dieser Auszug lässt einige Felder aus, etwa `createdAt`, `ttlMs`, das
`requestedSchema` der Elicitation und das `_meta` des Servers. Beachte, dass das
`tasks/get`-Ergebnis `resultType: "complete"` verwendet. Nur das `CreateTaskResult`
von `tools/call` verwendet `"task"`.

Um den eingecheckten Trace zu prüfen, führe `python -W error wire_trace.py --check`
aus `solution/python` aus.

## Die Regeln kennen

Diese Regeln stammen aus der
[Tasks-Spezifikation](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md),
sofern die Tabelle nichts anderes angibt. Die Schlüsselwörter stimmen genau mit der Spezifikation überein.

| Regel | Schlüsselwort | Wo sie im Lab vorkommt | Quelle |
| --- | --- | --- | --- |
| Ein Server gibt `CreateTaskResult` an einen Client zurück, der die Erweiterung in dieser Anfrage nicht angegeben hat | **MUST NOT** | `intercept_tool_call` prüft zuerst die angegebenen Erweiterungen der Anfrage. | [Aushandlung von Fähigkeiten][spec-negotiation] |
| Ein Server gibt nach eigenem Ermessen pro Anfrage `CreateTaskResult` zurück | **MAY** | `word_count` antwortet immer sofort. `generate_report` gibt eine Aufgabe zurück. | [Aushandlung von Fähigkeiten][spec-negotiation] |
| Ein Client, der die Erweiterung angibt, ist darauf vorbereitet, entweder `CallToolResult` oder `CreateTaskResult` zu verarbeiten | **MUST** | `TasksClientExtension` beansprucht `resultType: "task"`. | [Aushandlung von Fähigkeiten][spec-negotiation] |
| Ein Server, der einem Client ohne Angabe der Erweiterung nicht ohne eine Aufgabe dienen kann, gibt `-32021` zurück und benennt die Erweiterung | **MUST** | `require_approval` ohne Opt-in | [Aushandlung von Fähigkeiten][spec-negotiation] |
| `resultType` ist `"task"` bei `CreateTaskResult` und niemals bei einem anderen Ergebnis | **MUST**, **MUST NOT** | Handles verwenden `"task"`. `tasks/*`-Ergebnisse verwenden `"complete"`. | [Polymorphe Ergebnisse][spec-polymorphic] |
| Ein Server gibt `CreateTaskResult` erst zurück, nachdem die Aufgabe dauerhaft erstellt wurde | **MUST NOT** | Der SQLite-Insert wird bestätigt, bevor der Handle zurückgegeben wird. | [Aufgabenerstellung][spec-creation] |
| Clients beachten `pollIntervalMs`, das sich während einer Aufgabe ändern kann | **SHOULD**, **MAY** | `TaskClient.wait` verwendet das aktuelle Intervall: 250 ms während der Ausführung, 1000 ms während des Wartens auf Eingaben. | [Aufgabenabfrage][spec-polling] |
| Clients speichern Aufgaben-IDs dauerhaft, damit die Abfrage nach einem Neustart fortgesetzt werden kann | **SHOULD** | `save_handle` und `load_handle` | [Aufgabenabfrage][spec-polling] |
| Bei `input_required` enthält `inputRequests` jede ausstehende Anfrage | **MUST** | `tasks/get` gibt `approval-1` zurück, bis sie beantwortet wurde. | [Aufgabenabfrage][spec-polling] |
| Clients behandeln jeden `inputRequests`-Eintrag wie die entsprechende eigenständige Anfrage | **MUST** | Die Standardantwortstrategie, `decline_all`, lehnt alles ab, was nicht von einer Person geprüft wurde. | [Anfragen zu Aufgabenaktualisierungen][spec-update] |
| Jeder `inputRequests`-Schlüssel ist während der gesamten Lebensdauer der Aufgabe eindeutig | **MUST** | `approval-1` wird einmal ausgegeben. Der Client beantwortet jeden Schlüssel einmal. | [Anfragen zu Aufgabenaktualisierungen][spec-update] |
| Ein Server bestätigt `tasks/update` mit einem leeren Ergebnis und ignoriert Schlüssel, die nicht ausstehend sind | **MUST**, **SHOULD** | Unbekannte und wiederholte Schlüssel werden bestätigt, haben aber keine Wirkung. | [Anfragen zu Aufgabenaktualisierungen][spec-update] |
| Zum Abbrechen wird `tasks/cancel` verwendet, niemals `notifications/cancelled` | **MUST NOT** | `TaskClient.cancel` | [Aufgabenabbruch][spec-cancel] |
| Nach einer Abbruchbestätigung kann der Status `working` bleiben und in einem anderen Zustand als `cancelled` enden | **MAY** | Eine laufende Aufgabe stoppt beim nächsten Schritt. Eine abgeschlossene Aufgabe bleibt `completed`. | [Aufgabenabbruch][spec-cancel] |
| `failed` wird niemals für ein Tool-Ergebnis mit `isError: true` verwendet. Eine fehlgeschlagene Aufgabe enthält `error` und sollte `statusMessage` enthalten | **MUST NOT**, **MUST**, **SHOULD** | Eine abgelehnte Genehmigung ist `completed` mit `isError`. Ein Renderer-Fehler ist `failed` mit `-32603`. | [Fehler bei der Aufgabenausführung][spec-exec-errors] |
| Bei Streamable HTTP setzt der Client `Mcp-Name` auf `params.taskId` für `tasks/get`, `tasks/update` und `tasks/cancel` | **MUST** | Die Anfragemodelle setzen `name_param = "taskId"`, daher ergänzt das SDK den Header. | [Routing-Header][spec-routing] |
| Ein ungültiges oder unbekanntes `taskId` gibt `-32602` zurück | **MUST** für `tasks/get`, **SHOULD** für Aktualisierung und Abbruch | Alle drei Methoden geben `-32602` „Failed to retrieve task: Task not found“ zurück. | [Protokollfehler][spec-protocol-errors] |
| Ein Client, der die Erweiterung nicht angibt und `tasks/get`, `tasks/update` oder `tasks/cancel` sendet, erhält `-32021` | **MUST** | `_load` ruft `require_client_extension` des SDK auf. | [Protokollfehler][spec-protocol-errors] |
| Aufgaben-IDs verfügen über genügend Entropie, sodass Dritte sie nicht erraten können | **MUST** | `secrets.token_urlsafe(32)` | [Sicherheitsüberlegungen][spec-security] |
| Ein Server authentifiziert und autorisiert jede Aufgabenanfrage | **MUST** | Jede Aufgabe wird mit ihrem Eigentümer gespeichert und nur für diesen geladen. | [Sicherheitsüberlegungen][spec-security] |
| Nach der TTL kann ein Server eine Aufgabe als `failed` markieren und löschen | **MAY** | Das Lab löscht eine abgelaufene Aufgabe und gibt `-32602` „Task has expired“ zurück. | [Aufgabenabfrage][spec-polling] |
| Bei HTTP weist ein Server einen `Mcp-Name`-Header zurück, der nicht mit dem Body übereinstimmt, und gibt HTTP 400 sowie `-32020` zurück | **MUST** (Kern) | `check_routing_header` | [Validierung von Streamable-HTTP-Servern](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) |

### In diesem Lab üben

Diese Entscheidungen sind keine Anforderungen der Spezifikation. Sie sind technische Praktiken, die
das Labor sicherer oder einfacher nachvollziehbar machen.

- **Gleicher Fehler bei der Aufgabe eines anderen Aufrufers.** Die Spezifikation verlangt bei jeder
  Aufgabenanfrage eine Autorisierungsprüfung, definiert aber keinen Fehler für einen
  falschen Aufrufer. Das Labor gibt denselben Fehler `-32602` „Aufgabe nicht gefunden“ zurück wie
  bei einer fehlenden Aufgabe, sodass ein Aufrufer nicht herausfinden kann, ob die Aufgabe
  einer anderen Person existiert.
- **Wartezeit mit Jitter.** Wenn der Server ein Intervall vorschlägt, wartet der Client
  so lange plus bis zu 10 % zufälligen Jitter, wodurch die Anfragen vieler
  Clients zeitlich verteilt werden. Ohne Vorschlag verlängert sich die Wartezeit von 1 Sekunde auf höchstens 30
  Sekunden.
- **`Mcp-Name`-Validierung für `tasks/*`.** Die Tabelle der Kern-Header führt
  `Mcp-Name` nur für `tools/call`, `resources/read` und `prompts/get` auf, und
  das SDK prüft nur diese Methoden. Da die Tasks-Spezifikation verlangt, dass Clients
  `Mcp-Name` zur Weiterleitung senden, wendet das Labor die Kernregel zur Servervalidierung
  auch auf `tasks/*` an, damit Router und Server nie unterschiedlicher Meinung darüber sind,
  für welche Aufgabe eine Anfrage bestimmt ist.
- **Ein verzögerter Worker.** Der simulierte Bericht schreitet bei jedem Laden der
  Aufgabe, basierend auf der Uhr, einen Schritt weiter. Dadurch bleiben die Tests deterministisch.
  Ein echter Server führt die Arbeit im Hintergrund oder in einer Warteschlange aus.
- **SQLite-Speicherung.** SQLite reicht aus, um nachzuweisen, dass eine Aufgabe einen
  Neustart übersteht. Eine Bereitstellung mit mehreren Serverinstanzen benötigt einen gemeinsam genutzten Speicher,
  oder eine Weiterleitung anhand von `Mcp-Name` an die Instanz, in der die Aufgabe gespeichert ist.
- **Ein lokaler Principal über stdio.** stdio bietet keine Authentifizierung, daher gehört jede
  stdio-Aufgabe dem lokalen Benutzer. Über HTTP gehören Aufgaben dem
  authentifizierten Aufrufer.
- **Feste Demo-Tokens.** Die HTTP-Tests akzeptieren `alice-token` und
  `bob-token`. Ein echter Server validiert Tokens, die ein Autorisierungsserver
  ausstellt.

> [!WARNING]
> Eine Aufgaben-ID ist kein Beweis dafür, dass der Aufrufer die Aufgabe sehen darf. Die Spezifikation
> gestattet einem Server, Aufgaben-IDs als Bearer-Tokens für seinen eigenen gespeicherten Zustand zu behandeln, verlangt aber weiterhin
> bei jeder Aufgabenanfrage eine Authentifizierungs- und Autorisierungsprüfung. Verknüpfen Sie jede Aufgabe mit dem Aufrufer,
> der sie erstellt hat.

## Den Server verstehen

[`server.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/server.py) definiert eine Erweiterungsklasse.
`intercept_tool_call` wird vor der normalen Toolverarbeitung des SDK ausgeführt und kann daher
die Ergebnisform auswählen:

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

`methods()` registriert `tasks/get`, `tasks/update` und `tasks/cancel` als
`MethodBinding`-Objekte, die das SDK nur für die Protokollversion
2026-07-28 bereitstellt. Jede Aufgabenmethode lädt die Aufgabe auf dieselbe Weise und in dieser Reihenfolge:

1. Prüfen, ob `Mcp-Name` auf HTTP mit `params.taskId` übereinstimmt.
2. Prüfen, ob diese Anfrage die Erweiterung deklariert hat.
3. Die Aufgabe nur für den Aufrufer laden, dem sie gehört.
4. Die Aufgabe löschen und einen Fehler zurückgeben, wenn ihre TTL abgelaufen ist.
5. Die simulierte Arbeit bis zur aktuellen Zeit fortschreiben.

`tasks/cancel` hält nur die Absicht fest. Eine laufende Aufgabe stoppt an ihrer nächsten
Schrittgrenze. Bei einer Aufgabe, die auf Eingabe wartet, ist keine Arbeit im Gange, daher wird sie
sofort abgebrochen. Eine bereits beendete Aufgabe behält ihren Endzustand bei.

Das Labor implementiert `tasks/result` oder `tasks/list` nicht. Sie gehören zur
älteren experimentellen Tasks-API und sind in der Erweiterung nicht vorhanden.

## Den Client verstehen

[`client.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/client.py) bietet Ihnen zwei Möglichkeiten, eine Aufgabe zu verwenden.

- **Transparent.** `TasksClientExtension` deklariert die Erweiterung und beansprucht
  Ergebnisse mit `resultType: "task"`. `Client.call_tool` fragt dann die Aufgabe
  für Sie wiederholt ab und gibt das endgültige `CallToolResult` zurück, sodass Ihr Code genauso aussieht
  wie bei einem Aufruf ohne Aufgabe.
- **Explizit.** `session.call_tool(..., allow_claimed=True)` gibt den unverarbeiteten
  Handle zurück. Speichern Sie ihn und übergeben Sie ihn später an `TaskClient.wait`, das den Status wiederholt abfragt, jede Eingabeaufforderung einmal beantwortet
  und den Endzustand zurückgibt.

```python
handle = await first.session.call_tool("generate_report", arguments, allow_claimed=True)
save_handle(handle_file, handle)
# ...later, in a new process...
saved = load_handle(handle_file)
state = await TaskClient(second.session, answer=approve_and_show).wait(saved)
```

`final_result` wandelt eine beendete Aufgabe in das um, was `tools/call` zurückgegeben hätte.
Es löst `MCPError` für `failed` und `TaskCancelledError` für
`cancelled` aus.

> [!NOTE]
> Die Demo genehmigt die Eingabeaufforderung automatisch, damit sie ohne
> Sie ausgeführt werden kann. In einem echten Host zeigen Sie die Anfrage einer Person an, genau wie Sie es bei einer direkten
> `elicitation/create`-Anfrage tun würden. Eine Aufgabe ist kein vertrauenswürdigerer Kanal.

## Das Verhalten überprüfen

Führen Sie unter [`solution/python`](solution/python/README.md) die 21 Tests in
`test_tasks.py` aus:

```powershell
python -W error -m unittest -v test_tasks
```

Die meisten Tests prüfen auch einen Negativfall und schlagen daher aus dem richtigen Grund fehl, wenn
das Verhalten nicht mehr funktioniert.

| Test | Was er nachweist |
| --- | --- |
| `test_without_opt_in_same_call_returns_complete_result_and_creates_no_task` | Ohne Opt-in gibt der Aufruf ein vollständiges Ergebnis zurück und der Aufgabenspeicher bleibt leer. Derselbe Aufruf mit Opt-in erstellt eine Aufgabe. |
| `test_tasks_methods_without_negotiation_are_rejected_with_32021` | `tasks/get`, `tasks/update` und `tasks/cancel` geben bei einem Client, der die Erweiterung nicht deklariert, `-32021` zurück und nennen die Erweiterung. Das abgelehnte Abbrechen hat keine Wirkung. |
| `test_call_that_needs_a_task_is_rejected_with_32021_without_opt_in` | Ein Aufruf, der nicht ohne eine Aufgabe ausgeführt werden kann, wird abgelehnt, und es wird keine Aufgabe erstellt. |
| `test_server_advertises_tasks_and_identifiers_need_a_vendor_prefix` | `server/discover` bewirbt die Erweiterung mit 2026-07-28. Eine Kennung ohne Präfix wird abgewiesen. |
| `test_opted_in_client_gets_immediate_result_for_fast_tool_and_task_for_long_tool` | Ein Client mit Opt-in erhält von `word_count` sofort ein Ergebnis und von `generate_report` eine Aufgabe. Ungültige Argumente geben einen Toolfehler zurück, keine Aufgabe. |
| `test_call_tool_resolves_a_task_transparently` | `Client.call_tool` gibt das endgültige Ergebnis einer Aufgabe zurück. |
| `test_task_survives_client_and_server_restart` | Ein neuer Server und ein neuer Client setzen auf derselben SQLite-Datei den gespeicherten Handle bis zum Abschluss fort. Der gespeicherte Handle enthält keinen Besitzer. Ein leerer Speicher gibt „Aufgabe nicht gefunden“ zurück. |
| `test_poll_loop_honours_suggested_interval_and_sends_task_id_in_mcp_name` | Bei ausgeschaltetem Jitter und einer simulierten Uhr wartet der Client genau die vorgeschlagenen Intervalle (250 ms, dann 1000 ms beim Warten auf Eingabe). Jede `tasks/*`-Anfrage enthält ihre Aufgaben-ID in `Mcp-Name`. |
| `test_poll_delay_adds_bounded_jitter_and_backs_off_without_a_suggestion` | Technische Praxis: Jitter verlängert die Wartezeit nur und bleibt unter 10 %. Ohne Vorschlag verdoppelt sich die Verzögerung bis auf 30 Sekunden. |
| `test_tasks_request_with_wrong_mcp_name_is_rejected_with_32020` | Ein falsches oder fehlendes `Mcp-Name` gibt HTTP 400 und `-32020` zurück. Mit dem richtigen Wert wird die Aufgabe zurückgegeben. |
| `test_tasks_update_supplies_requested_input_and_task_resumes` | `tasks/update` beantwortet `approval-1`, und die Aufgabe wird fortgesetzt und abgeschlossen. Unbekannte und wiederholte Schlüssel werden ignoriert. |
| `test_declined_input_completes_with_tool_error_not_failed` | Eine abgelehnte Genehmigung endet als `completed` mit `isError: true`, nicht als `failed`. |
| `test_completed_task_carries_the_tool_result` | Eine abgeschlossene Aufgabe enthält das Toolergebnis. Eine laufende Aufgabe hat noch kein Ergebnis. |
| `test_failed_task_carries_the_json_rpc_error` | Eine fehlgeschlagene Aufgabe enthält `-32603` und eine Statusmeldung. `final_result` löst sie aus. |
| `test_cancel_is_intent_and_task_stops_at_next_step` | Nach der Bestätigung des Abbruchs ist die Aufgabe weiterhin `working`. Sie ist erst nach ihrem nächsten Schritt `cancelled`. |
| `test_cancel_after_completion_keeps_completed_and_waiting_task_cancels_at_once` | Wird eine beendete Aufgabe abgebrochen, bleibt sie `completed`. Eine Aufgabe, die auf Eingabe wartet, wird sofort abgebrochen. |
| `test_different_principal_is_denied_the_handle` | Ein anderer Aufrufer mit der richtigen Task-ID erhält von allen drei Task-Methoden „Task not found“. Der Task des Eigentümers wird dennoch abgeschlossen. |
| `test_unknown_and_expired_task_ids_are_invalid_params` | Für unbekannte und abgelaufene Task-IDs wird `-32602`zurückgegeben, und ein abgelaufener Task wird gelöscht. |
| `test_committed_trace_proves_a_2026_07_28_tasks_run` | Der eingecheckte Trace sendete bei jeder Anfrage 2026-07-28. Eine ältere Version oder ein fehlendes `Mcp-Name` wird erkannt. |
| `test_fresh_capture_matches_the_committed_trace` | Ein neuer Mitschnitt stimmt mit dem eingecheckten Trace überein. |
| `test_documented_client_resumes_in_new_processes` | `client.py` wird in echten Unterprozessen ausgeführt, gibt den zuvor gezeigten Bericht aus und entfernt sein Zustandsverzeichnis. |

## Fehlerbehebung

| Symptom | Ursache und Behebung |
| --- | --- |
| `-32021` „Client did not declare required extension“ | Die Anfrage deklarierte `io.modelcontextprotocol/tasks`nicht. Übergeben Sie `extensions=[TasksClientExtension()]` an `Client`. Die Deklaration gilt pro Anfrage, daher muss jede Task-Anfrage sie enthalten. |
| `-32602` „Failed to retrieve task: Task not found“ | Die ID ist falsch, der Task gehört einem anderen Aufrufer oder der Server wurde mit einer anderen `--db` -Datei gestartet. |
| `-32602` „Failed to retrieve task: Task has expired“ | Die TTL des Tasks von 15 Minuten ist abgelaufen. Starten Sie einen neuen Task. |
| HTTP 400 mit `-32020` | `Mcp-Name` stimmt nicht mit `params.taskId`überein. Senden Sie die Task-Anfragemodelle aus `client.py`, die den Header für Sie setzen. |
| `UnexpectedClaimedResult` | Sie haben `session.call_tool` für ein Task-Ergebnis ohne `allow_claimed=True`aufgerufen. Verwenden Sie `Client.call_tool`oder übergeben Sie `allow_claimed=True` und behandeln Sie das Handle selbst. |
| `test_fresh_capture_matches_the_committed_trace` schlägt nach einem SDK-Upgrade fehl | Der Trace zeichnet den Client-Namen und die Version des SDK auf. Generieren Sie ihn erneut mit `python -W error wire_trace.py` und prüfen Sie den Diff. |

## Was dies ersetzt

Die Spezifikation vom 2025-11-25 enthielt ein experimentelles
[Tasks-Dienstprogramm](https://modelcontextprotocol.io/specification/2025-11-25/basic/utilities/tasks)
im Kernprotokoll. Es verwendete einen `task` -Parameter in der Anfrage, eine blockierende
`tasks/result` -Methode und `tasks/list`.
[SEP-2663](https://modelcontextprotocol.io/seps/2663-tasks-extension) verschob
Tasks in diese Erweiterung und änderte das Design:

- Der Server entscheidet für jede Anfrage, ob er einen Task zurückgibt. Der Client
  deklariert nur, dass er einen solchen verarbeiten kann.
- `tasks/get` gibt das Endergebnis direkt zurück, sodass kein `tasks/result`.
- Es gibt kein `tasks/list`, sodass ein Aufrufer die
  Tasks eines anderen Aufrufers nicht entdecken kann.
- Eingaben während der Ausführung verwenden `inputRequests` und `tasks/update`, dieselben Strukturen
  wie Anfragen mit mehreren Roundtrips.

Die Erweiterung ist auf Protokollebene nicht mit der experimentellen Version kompatibel.
Kopieren Sie keine älteren `tasks/result` - oder `tasks/list` -Beispiele in eine aktuelle
-Implementierung. Der Server dieses Labs beantwortet beide Methoden mit `-32601` Methode
nicht gefunden.

Dieses Lab ist die praktische Fortsetzung des Tasks-Abschnitts in
[Erweiterte Protokollfunktionen](../mcp-protocol-features/README.md#logging-and-extensions),
wo Tasks bewusst nicht angekündigt werden. Weitere Beta-Erweiterungen finden Sie unter
[Beta-Erweiterungen](../mcp-beta-extensions/README.md).

## Einschränkungen

Diese Teile wurden nicht erprobt. Betrachten Sie sie als **NICHT VERIFIZIERT**.

- Andere Sprachen. Hier ist nur die Python-Lösung dokumentiert.
- Echtes OAuth, TLS und Netzwerk-Listener. Die HTTP-Tests verwenden einen speicherinternen
  ASGI-Transport und feste Demo-Token.
- `notifications/tasks` über `subscriptions/listen`. Ein Server **DARF** den
  Task-Status auf diese Weise übertragen, aber dieses Lab verwendet nur Polling.
- Serverseitige Ratenbegrenzung für Clients, die häufiger pollen als
  `pollIntervalMs`.
- Routing anhand von `Mcp-Name` über mehrere Serverinstanzen hinweg.
- Die `-32601` -Antworten für `tasks/result` und `tasks/list` wurden
  mit einer manuellen Anfrage überprüft, nicht durch einen Test.

## Quellenherkunft

- [Übersicht über die Tasks-Erweiterung](https://modelcontextprotocol.io/extensions/tasks/overview)
  und [Übersicht über Erweiterungen](https://modelcontextprotocol.io/extensions/overview),
  die den Beta-Status angibt. Die Statusstufen werden definiert durch
  [SEP-3392](https://modelcontextprotocol.io/seps/3392-extension-lifecycle).
- Tasks-Spezifikation und -Schema, festgelegt auf `modelcontextprotocol/ext-tasks`
  Commit `cc9aaac1047a9440b07486e38f37060bbebeef4c`:
  [`specification/2026-07-28/tasks.md`](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md)
  und
  [`schema/2026-07-28/schema.ts`](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/schema/2026-07-28/schema.ts).
- [SEP-2663: Tasks-Erweiterung](https://modelcontextprotocol.io/seps/2663-tasks-extension)
  und [SEP-2133: Erweiterungen](https://modelcontextprotocol.io/seps/2133-extensions).
- Seiten des Kernprotokolls vom 2026-07-28:
  [Aushandlung von Erweiterungen](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#extension-negotiation),
  [Fehlercodes](https://modelcontextprotocol.io/specification/2026-07-28/basic/index),
  und [Validierung von Streamable HTTP-Servern](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation).
- `mcp==2.3.0` (installiertes Wheel): `mcp/server/extension.py` (`MethodBinding`,
  `Extension`, `intercept_tool_call`), `mcp/client/extension.py`
  (`ResultClaim`, `ClientExtension`), `mcp/server/mcpserver/server.py`
  (`require_client_extension`), `mcp/shared/inbound.py` (`Mcp-Name` Behandlung),
  `mcp/server/request_state.py` (`authenticated_principal`)und
  `mcp_types/_types.py` (die nur in 2025-11-25 enthaltenen Task-Typen).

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