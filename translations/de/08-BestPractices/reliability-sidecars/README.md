# Sichere Wiederholungsversuche für MCP-Tools: ein Reliability-Sidecar-Muster

Eine fehlende Antwort bedeutet nicht, dass die Aktion nicht ausgeführt wurde. Ein Support-Ticket-Tool
kann das Ticket `T-0001` erstellen und dann die Verbindung verlieren, bevor der Client
das Ergebnis sieht. Wenn der Client blind einen Wiederholungsversuch unternimmt, kann er `T-0002`.

Diese Lektion zeigt, wie Sie dieses ungewisse Ergebnis erkennen, eine stabile
Identität für die beabsichtigte Aktion beibehalten und das Ticketsystem prüfen, bevor Sie es
erneut versuchen. Die zugehörige Python-Übung läuft lokal mit der Standardbibliothek
und SQLite.

> Diese Lektion bezieht sich auf die [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Niveau:** Mittelstufe. **Zeit:** 60–120 Minuten, ohne Einrichtung und Downloads.
Dieser optionale Zweig baut auf [Best Practices für die MCP-Entwicklung](../README.md);
auf; schließen Sie zunächst die dortige Dokumentensuche ab. Sie sollten mit dem Lesen von Python,
dem Ausführen von Befehlen und dem Erkennen von MCP-Tools und JSON-Objekten vertraut sein. Ein Cloud-Konto
oder ein Modell-API-Schlüssel ist nicht erforderlich.

## Lernziele

Nach dieser Lektion können Sie:

- Erklären, warum eine verlorene Antwort nicht beweist, dass ein Schreibvorgang fehlgeschlagen ist.
- Einen Operationsschlüssel von einer Anfrage-, Aufgaben- oder Ticket-ID unterscheiden.
- Mithilfe der bereitgestellten Tests einen blinden mit einem abgesicherten Wiederholungsversuch vergleichen.
- Entscheiden, wann ein Ergebnis abgeglichen werden sollte und wann man statt eines Wiederholungsversuchs aufhören sollte.
- Die Protokollwiederherstellung für Aufgaben, Abonnements und Fortschrittsmeldungen von
  der eigenen Sidecar-Wiederherstellung unterscheiden.

## Warum ein Timeout „Ergebnis unbekannt“ bedeutet

Angenommen, der Client ruft `create_support_ticket` mit dem Operationsschlüssel
`op-login-ticket-0001`auf. Ein Operationsschlüssel ist ein stabiler Identifikator für eine
beabsichtigte Aktion, der wiederverwendet wird, falls diese Aktion erneut versucht werden muss:

```mermaid
sequenceDiagram
    participant Client
    participant Tool as MCP tool
    participant Store as Operation store
    participant Tickets as Ticket system

    Client->>Tool: Create (op-login-ticket-0001)
    Tool->>Store: Claim key
    Store-->>Tool: Claimed
    Tool->>Tickets: Create ticket
    Tickets-->>Tool: Committed T-0001
    Tool--xClient: Reply lost
    Client->>Tool: Retry same key
    Tool->>Store: Read claim
    Tool->>Tickets: Find by key
    Tickets-->>Tool: Found T-0001
    Tool->>Store: Save verified result
    Tool-->>Client: Return T-0001
```

Die Verbindung bricht ab, nachdem das Ticket gespeichert wurde, aber bevor das Ergebnis eintrifft.
Der Client weiß nur, dass die Antwort fehlt. Er weiß nicht, ob auch das
Ticket fehlt. Durch die Wiederverwendung des Operationsschlüssels kann das Tool
`T-0001` finden und zurückgeben, statt `T-0002`.

## Was ein Reliability-Sidecar tut

Ein Reliability-Sidecar ist Anwendungscode, der Wiederherstellungszustände rund um ein
Tool verwaltet. Es kann eine Bibliothek, Middleware, ein datenbankgestützter Dienst oder einfach
Teil der Tool-Implementierung sein. Es muss kein separater Prozess sein
und ist keine Funktion des MCP-Protokolls.

Das Sidecar hat vier Aufgaben:

1. die beabsichtigte Aktion vor dem Aufruf des externen Systems speichern;
2. sicherstellen, dass nur ein Worker diese Aktion beansprucht;
3. genügend Zustand speichern, um sich nach einem Absturz wiederherstellen zu können; und
4. Prüfen Sie das externe System, wenn das Ergebnis ungewiss ist.

In MCP `2026-07-28` verfügt MCP über keine
sitzungsbezogenen Protokollebene, daher ist der Vorgangsschlüssel ein gewöhnliches Tool-Argument,
das durch einen dauerhaften Anwendungszustand gestützt wird. Dasselbe Muster funktioniert auch mit früheren
MCP-Versionen.

## Vier IDs, die unterschiedliche Probleme lösen

Diese Kennungen hängen zusammen, sind aber nicht austauschbar:

| Kennung | Was sie identifiziert | Bleibt sie bei einem Wiederholungsversuch erhalten? |
| --- | --- | --- |
| JSON-RPC-ID | Eine Anfrage und Antwort | Nein; verwenden Sie eine neue Anfrage-ID |
| MCP-Task-ID | Eine lang laufende Aufgabe | Ja; behalten Sie sie für das Abfragen bei |
| Vorgangsschlüssel | Eine beabsichtigte Aktion | Ja; verwenden Sie ihn für diese Aktion erneut |
| Ticket-ID | Das gespeicherte Ergebnis | Ja; geben Sie sie nach der Überprüfung zurück |

Fortschrittsbenachrichtigungen und Trace-Kontext helfen Ihnen, eine Anfrage zu beobachten.
Durch eine Stornierung wird die Beendigung der Arbeit angefordert. Nichts davon verhindert ein doppeltes Ticket.

## Die Schutzmaßnahme erstellen

Erstellen Sie den Vorgangsschlüssel vor dem ersten Tool-Aufruf und speichern Sie ihn mit dem
Workflow. Für jeden Versuch, dasselbe beabsichtigte Ticket zu erstellen, wird derselbe Schlüssel verwendet:

```json
{
  "operation_key": "op-login-ticket-0001",
  "title": "Cannot sign in"
}
```

Für ein anderes beabsichtigtes Ticket wird ein neuer Schlüssel verwendet. Erzeugen Sie in der Produktion einen undurchsichtigen,
nicht erratbaren Wert, anstatt Kundendaten in den Schlüssel zu schreiben.

Hier ist eine vorgeschlagene MCP-Tooldefinition für einen Adapter um den Helfer.
Die folgende Übung ruft gewöhnliche Python-Methoden auf: Sie registriert diese
Definition nicht, validiert diese Schemas nicht und stellt keinen MCP-Wire-Endpunkt bereit.

```json
{
  "name": "create_support_ticket",
  "title": "Create support ticket",
  "description": "Creates or recovers one support ticket for an operation key.",
  "inputSchema": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "type": "object",
    "properties": {
      "operation_key": {
        "type": "string",
        "minLength": 16,
        "maxLength": 128,
        "description": "Stable key reused for the same intended action."
      },
      "title": {
        "type": "string",
        "minLength": 1,
        "maxLength": 200
      }
    },
    "required": ["operation_key", "title"],
    "additionalProperties": false
  },
  "outputSchema": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "type": "object",
    "properties": {
      "ticket_id": {
        "type": "string"
      },
      "operation_key": {
        "type": "string"
      },
      "status": {
        "type": "string",
        "const": "verified"
      }
    },
    "required": ["ticket_id", "operation_key", "status"],
    "additionalProperties": false
  }
}
```

Die Identität des authentifizierten Aufrufers stammt aus dem Serverkontext, nicht aus
vom Modell bereitgestellten Tool-Eingaben. Beschränken Sie jeden gespeicherten Vorgang auf:

- diesen Aufrufer, Mandanten oder dieses Dienstkonto;
- den Tool-Namen und die Version; und
- einen Hash der normalisierten Eingaben, die die externe Aktion definieren.

Der Eingabe-Hash beantwortet eine einfache Frage: „Fragt dieser Wiederholungsversuch nach demselben
Ticket?“ Wenn der Schlüssel bereits zu einem anderen Titel gehört, weisen Sie den Aufruf zurück.
Ein früheres Ergebnis für geänderte Eingaben zurückzugeben, würde einen Vertragsfehler verschleiern.

Speichern Sie den Anspruch mit einem atomaren Datenbankvorgang. „Atomar“ bedeutet, dass zwei Worker
nicht beide einen leeren Datensatz sehen und beide zum Eigentümer werden können. Eine prozesslokale
Sperre reicht nicht aus, wenn eine andere Serverinstanz den Wiederholungsversuch empfangen kann.

Der Workflow erstellt den Schlüssel, während die Aktion `planned` ist. Das Beispiel
speichert dann diese Zustände dauerhaft:

- `claimed`: Ein Worker hat den Vorgang reserviert;
- `completed`: Das Ticketsystem hat ein Ergebnis zurückgegeben; und
- `verified`: Ein Lesevorgang beim Ticketsystem bestätigt das Ergebnis.

Ein Absturz kann den gespeicherten Zustand bei `claimed` belassen, selbst nachdem das Ticket
erstellt wurde. Betrachte jeden nichtterminalen Anspruch als ungewiss, bis externe Belege
Klarheit schaffen. Gehe nicht davon aus, dass `claimed` „nichts passiert“ bedeutet.

## Erst wiederherstellen, dann erneut versuchen

Wenn ein Tool-Aufruf fehlschlägt, kläre vor einem weiteren externen
Schreibvorgang, was bekannt ist:

```mermaid
flowchart TD
    A[Tool call failed] --> B{Before the external call?}
    B -- Yes --> C[Fix the cause; retry only when appropriate]
    B -- No or unsure --> D[Check the ticket system]
    D --> E{What was found?}
    E -- One match --> F[Verify and return it]
    E -- Proven absent --> G{Is another attempt safe?}
    G -- Yes --> H[Retry with the same key]
    G -- No --> I[Stop for review]
    E -- Unknown/conflict --> I
```

Eine Validierung, die fehlschlägt, bevor die Ticket-API aufgerufen wird, ist ein bekannter Fehler.
Wiederhole nicht dieselbe ungültige Eingabe: Korrigiere sie zuerst. Wenn die Korrektur
das beabsichtigte Ticket ändert, erstelle für diese neue Aktion einen neuen Schlüssel.

Wenn die Anfrage das Ticketsystem erreicht haben könnte, gleiche sie zuerst ab.
Beim Abgleich wird der gespeicherte Anspruch mit dem maßgeblichen Ticketdatensatz
verglichen. Gib das bestehende Ticket zurück, wenn genau ein passender Datensatz gefunden wird.
Wiederhole den Versuch nur, wenn das Ticket nachweislich nicht vorhanden ist und der Vertrag des nachgelagerten Systems
einen weiteren Versuch sicher macht.

„Nicht gefunden“ ist nicht immer eindeutig. Bei einem Anbieter mit letztlich konsistenter
Suche können eine begrenzte Wartezeit und eine weitere Prüfung erforderlich sein. Wenn das System nicht
durchsucht werden kann, widersprüchliche Ergebnisse liefert oder einen weiteren
Versuch nicht sicher deduplizieren kann, halte an und melde `outcome unknown`. Hier anzuhalten wird manchmal
als „fail closed“ bezeichnet: Der Workflow weigert sich zu raten.

## Belege, Tasks und Abbruch

Eine Tool-Antwort gibt wieder, was das Tool gemeldet hat. Ein gespeicherter Prüfpunkt gibt wieder, was der
Workflow aufgezeichnet hat. Die stärksten Belege stammen aus dem System, dem
das Ergebnis gehört: In diesem Beispiel eine Abfrage des Ticketsystems, bei der genau ein
passendes Ticket gefunden wird.

Stimme die Belege auf das Risiko ab. Eine Nachrichten-ID des Anbieters kann für eine
Benachrichtigung mit geringem Risiko ausreichen. Bei Zahlungen, Bereitstellungen und destruktiven Aktionen können
der Status des Anbieters, ein Kontobuch oder Belege für eine manuelle Prüfung erforderlich sein.

Die MCP-Tasks-Erweiterung ergänzt dieses Muster bei lang laufenden Arbeiten. Eine Task-
ID ermöglicht es dem Client, nach einer Unterbrechung das Abrufen des Status fortzusetzen, identifiziert aber nicht
das Ticket selbst und dedupliziert es auch nicht. Wenn Tasks verwendet wird, sind die Identitäten
wie folgt verknüpft:

```text
operation key -> Task ID -> ticket ID -> verification evidence
```

Ein Abbruch erfolgt kooperativ und ist kein Rollback. Das Ticket kann auch nach bestätigtem
Abbruch noch erstellt werden, daher muss ein ungewisses Ergebnis weiterhin
abgeglichen werden.

## Wiederherstellung nach den verschiedenen Wartearten

Ein Sidecar beantwortet eine Frage: Wurde mein Schreibvorgang ausgeführt? MCP 2026-07-28 bietet einem
Client drei weitere Möglichkeiten, auf Arbeit zu warten, und jede davon schlägt anders fehl. Keine
davon beantwortet diese Frage für dich:

| Muster | MCP-Mechanismus | Verwendeter Stream | Wer ihn startet | Was bei einem Fehler passiert | Was der Client als Nächstes tut | Labor |
| --- | --- | --- | --- | --- | --- | --- |
| **Später erneut fragen** | Die Tasks-Erweiterung, `io.modelcontextprotocol/tasks`: eine Beta-Erweiterung, für die du dich entscheidest, kein Kernprotokoll. Ein Aufruf gibt eine Task-ID zurück, die du mit `tasks/get` abfragen kannst. | Nichts bleibt offen. Jede Abfrage ist eine eigene Anfrage. | Der Client deklariert die Erweiterung. Der Server entscheidet für jede Anfrage, ob er eine Task zurückgibt. | Ein `tasks/cancel` wird bestätigt, während die Task noch `working` ist. | Speichere die Task-ID zusammen mit dem Operationsschlüssel. Gleiche nach einem Abbruch den Status ab, bevor du erneut schreibst. | [Tasks-Labor](../../05-AdvancedTopics/mcp-tasks/README.md#run-the-lab) |
| **Sag mir Bescheid, wenn sich der Katalog ändert** | Core-`subscriptions/listen`. | Der langlebige Antwortstream der Listen-Anfrage. | Der Client, indem er die gewünschten Benachrichtigungstypen angibt. | Der Stream endet ohne Ergebnis. Eine Änderung, die währenddessen erfolgt, wird nicht nachträglich übermittelt. | Starte das Listening mit einer neuen Anfrage-ID erneut und lies dann den Datensatz, von dem du abhängig bist, noch einmal ein. | [Subscriptions-Labor](../../03-GettingStarted/19-subscriptions/README.md#handle-every-way-a-stream-ends) |
| **Sag mir, wie diese Anfrage läuft** | Core-`notifications/progress` für das `progressToken` der Anfrage. | Der Antwortstream dieser Anfrage. | Der Client, indem er ein `progressToken` sendet. Der Server entscheidet, ob er Statusmeldungen sendet. | Die Antwort geht verloren, nachdem der Schreibvorgang ausgeführt wurde. | Sende eine neue Anfrage mit einer neuen Anfrage-ID und **demselben** Operationsschlüssel. | [Subscriptions-Labor](../../03-GettingStarted/19-subscriptions/README.md#retry-a-lost-write-without-duplicating-it) |

Halte die beiden Ebenen auseinander:

- **Protokollmechanismen** legen fest, welche Anfrage, welchen Stream oder welches Handle du als Nächstes verwendest.
  Eine verlorene Antwort kann nicht fortgesetzt werden: „Ein abgebrochener Antwortstream verliert die laufende
  Anfrage; Clients **MÜSSEN** sie als neue Anfrage mit einer neuen Anfrage-
  ID erneut senden“ ([Änderungsprotokoll](https://modelcontextprotocol.io/specification/2026-07-28/changelog#major-changes)).
  Damit du nach dem Abbruch eines Listen-Streams weiterhin Änderungen empfängst, öffnest du einen neuen,
  und mit einer Task-ID kannst du erneut abfragen.
- **Wiederherstellung durch lokale Sidecars** ist eine technische Praxis: der Operationsschlüssel, die
  atomare Reservierung, der Abgleich mit dem führenden System und das Anhalten, wenn
  das Ergebnis unbekannt ist. Nur diese Ebene verhindert, dass ein erneuter Versuch
  `T-0002` erstellt. Sie läuft in deinem Code, unabhängig davon, was das Protokoll tut.

Die folgenden Abläufe stammen aus echten Durchläufen der Labore über In-Memory-Transporte; daher
zeigen sie keinen echten Netzwerkausfall. Das
[Lektion zum Echtzeit-Streaming](../../05-AdvancedTopics/mcp-realtimestreaming/README.md#ask-again-later-tell-me-when-it-changes-or-tell-me-how-its-going)
zeigt jedes davon vollständig, einschließlich der Befehle, mit denen sie erfasst und überprüft werden.
Jeder Auszug zeigt eine Zeile pro Nachricht, mit `->` für Client-zu-Server-Nachrichten, `<-`
für Server-zu-Client-Nachrichten, `XX` für eine Antwort, die das Test-Relay verworfen hat, und `#` für das, was
die Client-App gesehen hat. Die Auszüge lassen `jsonrpc`, Anfragemetadaten und
einige Ergebnisfelder aus; in dieser Lektion werden alle Auslassungen aufgeführt.

### Eine Stornierungsbestätigung bedeutet nicht, dass etwas rückgängig gemacht wurde

Aus [tasks-ask-again-later.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/tasks-ask-again-later.json),
wo `<taskId>` eine zufällige ID maskiert wird:

```text
alice -> {"id":3,"method":"tasks/cancel","params":{"taskId":"<taskId>"}}
alice <- {"id":3,"result":{"resultType":"complete"}}
alice -> {"id":4,"method":"tasks/get","params":{"taskId":"<taskId>"}}
alice <- {"id":4,"result":{"resultType":"complete","taskId":"<taskId>","status":"working","statusMessage":"Gathering sources.","pollIntervalMs":250}}
```

**Was es zeigt:** der Server die Stornierung bestätigt hat und die nächste Abfrage weiterhin
anzeigte `working`. Die
[Tasks-Spezifikation](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-cancellation)
besagt, dass der Status "**MAY** verbleiben `working` ((oder ein anderer nicht-terminaler Status))
nach der Bestätigung, und **MAY** letztlich einen terminalen Status erreichen, der nicht
`cancelled` ist, wenn die Arbeit abgeschlossen wurde, bevor die Stornierung wirksam werden konnte.“ Wenn
diese Arbeit das Schreiben eines Tickets wäre, müsstest du dennoch einen Abgleich durchführen.

### Eine verpasste Änderung wird nicht erneut gesendet

Aus [subscriptions-catalog-changes.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/subscriptions-catalog-changes.json),
nach dem Verbindungsaufbau `A`-Listen-Stream `listen-1` ausfiel:

```text
writer -> {"id":1,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Missed during disconnect"}}}
B      -> {"id":"listen-2","method":"subscriptions/listen","params":{"notifications":{"resourceSubscriptions":["board://tasks"]}}}
B      <- {"method":"notifications/subscriptions/acknowledged","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-2"},"notifications":{"resourceSubscriptions":["board://tasks"]}}}
B      -> {"id":1,"method":"resources/read","params":{"uri":"board://tasks"}}
B      <- {"id":1,"result":{"contents":[{"text":"{\"revision\": 1, \"tasks\": [\"Missed during disconnect\"]}"}],"resultType":"complete"}}
B      #  app sees no events before the graceful close
```

**Was es zeigt:** der neue Stream eine neue ID und eine neue Bestätigung hat, aber
der Schreibvorgang, der ausgeführt wurde, während kein Stream geöffnet war, nur über das Auslesen eintrifft.
Betrachte eine Benachrichtigung als Hinweis, das führende System auszulesen, nicht als Änderungs
protokoll.

### Für eine verlorene Antwort braucht es denselben Operationsschlüssel

Aus [progress-request-status.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/progress-request-status.json),
bei der das Test-Relay die Antwort auf eine Anfrage mit `add_task`:

```text
C -> {"id":3,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Ship","operation_key":"op-ship-0001"}}}
C <- {"method":"notifications/resources/updated","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-1"},"uri":"board://tasks"}}
C XX {"id":3,"result":{"content":[{"text":"Added task 3: Ship"}],"resultType":"complete"}}
C #  app sees MCPError -32001: Request 'tools/call' timed out
C -> {"method":"notifications/cancelled","params":{"requestId":3,"reason":"timed out after 1s"}}
C -> {"id":4,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Ship","operation_key":"op-ship-0001"}}}
C <- {"id":4,"result":{"content":[{"text":"Already applied: Added task 3: Ship"}],"resultType":"complete"}}
```

**Was es zeigt:** dies ist die `T-0001` Geschichte in echten MCP-Nachrichten. Der Schreibvorgang
wurde ausgeführt, bevor die Antwort verloren ging. Der Wiederholungsversuch ist eine neue Anfrage (ID 4) mit demselben
Operationsschlüssel, sodass der Server das ursprüngliche Ergebnis zurückgibt, statt eine
zweite Aufgabe hinzuzufügen. `-32001` ist der Timeout-Code des Python-SDK selbst, kein Spezifikationsfehler.

## Führe die Übung zur Fehlereinjektion aus

Das Beispiel verwendet zwei SQLite-Dateien: Eine davon bildet den Operationsspeicher und den
Die andere repräsentiert das externe Ticketsystem. Es gibt keine Transaktion, die sich über
beide Dateien erstreckt. Der Fehler wird ausgelöst, nachdem das Ticket festgeschrieben wurde, aber bevor der
Sidecar den Abschluss protokolliert.

Die direkte Python-Methode akzeptiert `caller_id` als Ersatz für den authentifizierten
Serverkontext. Fügen Sie `caller_id` nicht zum vom Modell gesteuerten MCP-Eingabeschema
hinzu.

Sagen Sie das Ergebnis voraus, bevor Sie die Tests ausführen:

| Vorgehen | Ergebnis nach erneutem Versuch | Ticketanzahl |
| --- | --- | --- |
| Blinder erneuter Versuch | Erstellt `T-0002` nach Verlust der Antwort für `T-0001` | 2 |
| Abgesicherter erneuter Versuch | Findet und gibt zurück: `T-0001` | 1 |

Installieren Sie Python 3.13 mit seinem Standardmodul `sqlite3` . Führen Sie im Stammverzeichnis des Repositorys
Folgendes aus:

```bash
cd 08-BestPractices/reliability-sidecars/python
python -m unittest discover -p "test_*.py" -v
```

Unter Windows funktionieren dieselben Befehle in PowerShell; ersetzen Sie bei Bedarf
`python` durch `py -3.13`. Der Befehl endet mit `Ran 6 tests` und `OK`.
Er erstellt temporäre SQLite-Dateien und entfernt sie nach den Tests.

Falls Python nicht gefunden wird, installieren Sie Python 3.13 und öffnen Sie das Terminal erneut. Falls der
Befehl `No module named 'sqlite3'`meldet, verwenden Sie eine Python-Installation, die
SQLite enthält. Falls keine Tests gefunden werden, prüfen Sie, ob Ihr aktuelles Verzeichnis
`08-BestPractices/reliability-sidecars/python` ist, und führen Sie den Befehl erneut aus.

Die sechs Tests zeigen, dass:

1. ein blinder erneuter Versuch ein Duplikat erstellt;
2. nach einem Antwortverlust und einem Neustart ein Ticket anhand eines dauerhaften Anspruchs wiederhergestellt wird;
3. ein verifizierter erneuter Versuch das gespeicherte Ergebnis wiederverwendet;
4. geänderte Eingaben oder widersprüchliche externe Nachweise abgelehnt werden;
5. ein bestehender Anspruch ohne externe Nachweise sicher gestoppt wird; und
6. bei konkurrierenden Ansprüchen nur ein Eigentümer zugelassen wird, ohne ein verifiziertes Ergebnis zurückzusetzen.

Öffnen Sie das Beispiel:

- [Python-Implementierung](../../../../08-BestPractices/reliability-sidecars/python/reliability_sidecar.py)
- [Deterministische Tests](../../../../08-BestPractices/reliability-sidecars/python/test_reliability_sidecar.py)

Verfolgen Sie `test_guarded_retry_reconciles_after_response_loss` in der Testdatei:
Ermitteln Sie, wo der erste Aufruf seine Antwort verliert, wo der neu gestartete Sidecar
den Schlüssel wiederverwendet und wo die Prüfungen für Ticketanzahl und Endzustand stehen. Vergleichen
Sie dies mit `test_naive_retry_repeats_a_committed_effect`. Erklären Sie dann, warum ein neuer
Schlüssel für dieselbe Aktion die Absicherung aushebeln würde.

Überprüfen Sie Ihre Erklärung: Der erste Aufruf hinterlässt einen dauerhaften `claimed` Datensatz
nachdem das Ticket erstellt wurde. Der neu gestartete Sidecar findet das Ticket anhand desselben
Schlüssels, gibt `T-0001`zurück und protokolliert `verified`; die Ticketanzahl bleibt
eins. Ein neuer Schlüssel identifiziert einen anderen Vorgang und kann diesen Anspruch nicht wiederherstellen.

Verfolgen Sie nun `test_existing_claim_without_evidence_does_not_repeat_effect` und
`test_same_key_with_different_input_is_rejected`. Notieren Sie für jeden den
gespeicherten Zustand oder die geänderte Eingabe, die ausgelöste Ausnahme und ob ein zweites
Ticket erstellt wird. Vergleichen Sie Ihre Notizen mit den Assertionen: Ein ungewisser Anspruch
löst `OperationInProgress` aus, eine geänderte Eingabe löst `OperationKeyConflict` aus,
und keiner der beiden Fälle rechtfertigt die Erstellung eines weiteren Tickets. Der Konflikttest
prüft außerdem, ob nicht übereinstimmende externe Nachweise `ReconciliationConflict` auslösen.

Skizzieren Sie abschließend, wie Ihre eigene Schreiboperation den
Datensatz des Ziels anhand eines Operationsschlüssels nachschlagen könnte. Wenn das Ziel nicht feststellen kann, ob es
die Aktion ausgeführt hat, beschreiben Sie, wie Sie das ungewisse Ergebnis einem
Operator melden, anstatt zu raten.

Das Beispiel lässt Leases für veraltete Ansprüche absichtlich aus. Eine Übernahmerichtlinie für den Produktionseinsatz
benötigt ein begrenztes Lease, eine atomare Eigentumsübertragung und eine weitere externe
Prüfung vor der Ausführung.

## Optionale Implementierung aus der Community

Agent Enhancer Utilities ist eine Implementierung dieses
Anwendungsmusters aus der Community. Der Planer wählt einen Wiederherstellungsansatz aus, während sein
Checkpoint die Zustände „Anspruch“ und „ungewisses Ergebnis“ erfasst. Das Domänen-Tool oder der MCP-
Server führt die eigentliche Aktion weiterhin aus und überprüft sie. Dieser Dienst ist nicht Teil
der MCP-Spezifikation und wird für diese Lektion nicht benötigt.

| Konzept der Lektion | Komponente von Agent Enhancer | Wichtige Einschränkung |
| --- | --- | --- |
| Wiederherstellungsplan | `workflow-guard-planner` | Ruft das Domänen-Tool nicht auf |
| Anspruch und Wiederherstellung | `workflow-checkpoint` | `external_proof` bleibt `false` |
| Exakte Sidecar-Wiederholung | `lab.invoke_tool` | Verwendet einen separaten Idempotenzschlüssel |
| Tatsächliche Aktion überprüfen | Suche/Rücklesen im Ziel | Zuständigkeit der Domänen-MCP |

Für eine exakte Wiederholung eines Sidecar-Aufrufs akzeptiert `lab.invoke_tool` einen äußeren
`idempotency_key`. Dieser Schlüssel identifiziert den Sidecar-Aufruf; er ist nicht der
geschäftliche `operation_key`, der für das Ticket verwendet wird.

Der versionierte öffentliche Vertrag und ein optionales Beispiel mit Netzwerkzugriff sind hier
verfügbar:

- [Reliability Sidecar Contract v1](https://github.com/artiehinz/Agent-Enhancer-Utilities/blob/v1.6.0/docs/RELIABILITY_SIDECAR_CONTRACT_V1.md)
- [Planer- und Mock-Domänen-Beispiel](https://github.com/artiehinz/Agent-Enhancer-Utilities/tree/v1.6.0/examples/reliability-sidecar)

Diese Links veranschaulichen das Anwendungsmuster. Sie behaupten nicht, dass der
gehostete Dienst MCP `2026-07-28` entspricht, und der Checkpoint-Zustand gilt niemals
als externer Nachweis für das Ticket.

## Checkliste für den Produktionseinsatz

- [ ] Erstellen und speichern Sie den Operationsschlüssel vor dem ersten externen Versuch.
- [ ] Den Schlüssel an Aufrufer, Werkzeugversion und normalisierten Eingabe-Hash binden.
- [ ] Geänderte Eingaben unter einem bestehenden Schlüssel ablehnen.
- [ ] Mit einer atomaren Operation im gemeinsamen Speicher genau einen Besitzer zulassen.
- [ ] Den Schlüssel an den nachgelagerten Anbieter weitergeben, sofern dieser Idempotenz unterstützt.
- [ ] Ungewisse Ergebnisse vor einem weiteren Schreibvorgang abgleichen.
- [ ] Verifizierte Ergebnisse und Nachweise während des gesamten Wiederholungsfensters aufbewahren.
- [ ] Eine Überprüfung veranlassen, wenn sich das externe Ergebnis nicht sicher feststellen lässt.

## Zusammenfassung und nächste Schritte

Bei einem Timeout bleibt das Ergebnis eines Schreibvorgangs unbekannt. Den Operationsschlüssel stabil halten,
den Datensatz am Ziel überprüfen und abbrechen, wenn Nachweise fehlen oder
widersprüchlich sind. Das lokale Beispiel demonstriert die Wiederherstellung auf Anwendungsebene, nicht einen MCP-
Endpunkt oder eine vollständige Produktionsimplementierung.

Vorherige Seite: [Bewährte Verfahren für die MCP-Entwicklung](../README.md).
Nächste Seite: [Fallstudien](../../09-CaseStudy/README.md).

## Referenzen

- [MCP-Spezifikation `2026-07-28`](https://modelcontextprotocol.io/specification/2026-07-28)
- [MCP-Leitfaden zu `2026-07-28`-Werkzeugen](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
- [MCP-Tasks-Erweiterung](https://modelcontextprotocol.io/extensions/tasks/overview)
- [MCP-`2026-07-28`-Abonnements](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
- [MCP-`2026-07-28`-Abbruch](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/cancellation)
- [MCP-`2026-07-28`-Änderungsprotokoll](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
- [JSON-RPC-2.0-Spezifikation](https://www.jsonrpc.org/specification)


---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->