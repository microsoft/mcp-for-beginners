# Sichere Wiederholungsversuche für MCP-Tools: ein Sidecar-Muster für Zuverlässigkeit

Eine fehlende Antwort bedeutet nicht, dass die Aktion nicht ausgeführt wurde. Ein Tool für Support-Tickets
kann ein Ticket erstellen `T-0001` und dann die Verbindung verlieren, bevor der Client
das Ergebnis sieht. Wiederholt der Client den Aufruf blind, erstellt er möglicherweise `T-0002`.

In dieser Lektion erfahren Sie, wie Sie dieses ungewisse Ergebnis erkennen, eine stabile
Identität für die beabsichtigte Aktion beibehalten und das Ticketsystem prüfen, bevor Sie es
erneut versuchen. Die begleitende Python-Übung läuft lokal mit der Standardbibliothek
und SQLite.

> Diese Lektion richtet sich nach [der MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Niveau:** Mittelstufe. **Dauer:** 60–120 Minuten, ohne Einrichtung und Downloads.
Dieser optionale Abschnitt folgt den [Best Practices für die MCP-Entwicklung](../README.md);
und schließt zunächst die Dokumentensuche ab. Sie sollten mit dem Lesen von Python-Code,
dem Ausführen von Befehlen und dem Erkennen von MCP-Tools und JSON-Objekten vertraut sein. Ein Cloud-Konto
oder ein API-Schlüssel für ein Modell ist nicht erforderlich.

## Lernziele

Nach dieser Lektion können Sie:

- erklären, warum eine verlorene Antwort nicht beweist, dass ein Schreibvorgang fehlgeschlagen ist;
- einen Operationsschlüssel von einer Anfrage-, Task- oder Ticket-ID unterscheiden;
- anhand der bereitgestellten Tests einen blinden mit einem abgesicherten Wiederholungsversuch vergleichen;
- entscheiden, wann ein Ergebnis abgeglichen werden sollte und wann Sie abbrechen, statt den Aufruf zu wiederholen;
- die Protokollwiederherstellung für Tasks, Abonnements und Fortschrittsmeldungen von
  Ihrer eigenen Sidecar-Wiederherstellung unterscheiden.

## Warum ein Timeout bedeutet: „Ergebnis unbekannt“

Angenommen, der Client ruft `create_support_ticket` mit dem Operationsschlüssel
`op-login-ticket-0001`auf. Ein Operationsschlüssel ist eine stabile Kennung für eine
beabsichtigte Aktion, die bei einem erneuten Versuch derselben Aktion wiederverwendet wird:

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
Ticket fehlt. Durch die Wiederverwendung des Operationsschlüssels kann das Tool das Ticket finden und zurückgeben,
`T-0001` statt ein weiteres zu erstellen `T-0002`.

## Aufgaben eines Sidecars für Zuverlässigkeit

Ein Sidecar für Zuverlässigkeit ist Anwendungscode, der Wiederherstellungszustand für ein
Tool verwaltet. Es kann eine Bibliothek, Middleware, ein datenbankgestützter Dienst oder einfach
Teil der Tool-Implementierung sein. Es muss kein separater Prozess sein
und ist kein Merkmal des MCP-Protokolls.

Das Sidecar hat vier Aufgaben:

1. die beabsichtigte Aktion speichern, bevor das externe System aufgerufen wird;
2. sicherstellen, dass nur ein Worker die Aktion für sich beansprucht;
3. genügend Zustand speichern, um nach einem Absturz wiederherzustellen; und
4. das externe System prüfen, wenn das Ergebnis ungewiss ist.

In MCP `2026-07-28`, gibt es kein
protokollweites Sitzungskonzept; der Operationsschlüssel ist daher ein gewöhnliches Tool-Argument,
das durch dauerhaften Anwendungszustand abgesichert wird. Dasselbe Muster funktioniert auch mit früheren
MCP-Versionen.

## Vier IDs für unterschiedliche Aufgaben

Diese Kennungen hängen zusammen, sind aber nicht austauschbar:

| Kennung | Was sie kennzeichnet | Bei Wiederholungsversuch erhalten? |
| --- | --- | --- |
| JSON-RPC-ID | Eine Anfrage und Antwort | Nein; eine neue Anfrage-ID verwenden |
| MCP-Task-ID | Ein lang laufender Task | Ja; zum Abfragen beibehalten |
| Operationsschlüssel | Eine beabsichtigte Aktion | Ja; für diese Aktion wiederverwenden |
| Ticket-ID | Das gespeicherte Ergebnis | Ja; nach der Überprüfung zurückgeben |

Fortschrittsbenachrichtigungen und Trace-Kontext helfen Ihnen, eine Anfrage zu beobachten.
Durch Abbrechen wird angefordert, die Arbeit zu beenden. Nichts davon verhindert doppelte Tickets.

## Die Absicherung einrichten

Erstellen Sie den Operationsschlüssel vor dem ersten Tool-Aufruf und speichern Sie ihn zusammen mit dem
Workflow. Bei jedem Versuch, dasselbe beabsichtigte Ticket zu erstellen, wird derselbe Schlüssel verwendet:

```json
{
  "operation_key": "op-login-ticket-0001",
  "title": "Cannot sign in"
}
```

Für ein anderes beabsichtigtes Ticket wird ein neuer Schlüssel benötigt. Erzeugen Sie in der Produktion einen undurchsichtigen,
nicht erratbaren Wert, statt Kundendaten in den Schlüssel aufzunehmen.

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
vom Modell bereitgestellten Tool-Eingaben. Ordnen Sie jeden gespeicherten Vorgang folgenden Angaben zu:

- diesem Aufrufer, Mandanten oder Dienstkonto;
- dem Toolnamen und der Version; und
- einem Hash der normalisierten Eingaben, die die externe Aktion festlegen.

Der Eingabe-Hash beantwortet eine einfache Frage: „Wird mit diesem Wiederholungsversuch dasselbe
Ticket angefordert?“ Gehört der Schlüssel bereits zu einem anderen Titel, weisen Sie den Aufruf zurück.
Ein früheres Ergebnis für geänderte Eingaben zurückzugeben, würde einen Vertragsfehler verschleiern.

Speichern Sie die Reservierung mit einer einzigen atomaren Datenbankoperation. „Atomar“ bedeutet, dass nicht zwei Worker
gleichzeitig einen leeren Datensatz sehen und beide zu dessen Eigentümer werden können. Eine prozesslokale
Sperre reicht nicht aus, wenn eine andere Serverinstanz den Wiederholungsversuch empfangen kann.

Der Workflow erstellt den Schlüssel, während die Aktion `planned`läuft. Das Beispiel
speichert dann folgende Zustände dauerhaft:

- `claimed`: Ein Worker hat den Vorgang reserviert;
- `completed`: das Ticketsystem hat ein Ergebnis zurückgegeben; und
- `verified`: ein Lesezugriff auf das Ticketsystem bestätigt das Ergebnis.

Ein Absturz kann den gespeicherten Zustand bei `claimed` belassen, selbst nachdem das Ticket
erstellt wurde. Behandeln Sie jede nicht abgeschlossene Reservierung als ungewiss, bis externe Belege
Klarheit schaffen. Gehen Sie nicht davon aus, dass `claimed` bedeutet: „Es ist nichts passiert.“

## Vor dem Wiederholungsversuch den Zustand klären

Wenn ein Tool-Aufruf fehlschlägt, klären Sie zunächst, was bekannt ist, bevor Sie einen weiteren externen
Schreibvorgang senden:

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
Wiederholen Sie denselben Aufruf nicht mit ungültigen Eingaben: Korrigieren Sie sie zuerst. Ändert die Korrektur
das beabsichtigte Ticket, erstellen Sie für diese neue Aktion einen neuen Schlüssel.

Möglicherweise hat die Anfrage das Ticketsystem erreicht? Dann gleichen Sie den Zustand zuerst ab.
Beim Abgleich wird die gespeicherte Reservierung mit dem maßgeblichen Ticketdatensatz
verglichen. Gibt es genau einen passenden Datensatz, geben Sie das bestehende Ticket zurück.
Wiederholen Sie den Aufruf nur, wenn das Ticket nachweislich nicht vorhanden ist und der Vertrag des nachgelagerten Systems
einen weiteren Versuch sicher macht.

„Nicht gefunden“ ist nicht immer ein eindeutiges Ergebnis. Bei einem Anbieter mit letztlich konsistenter
Suche müssen Sie möglicherweise begrenzt warten und erneut prüfen. Lässt sich das System nicht
durchsuchen, liefert es widersprüchliche Ergebnisse oder kann ein weiterer Versuch nicht sicher dedupliziert werden,
brechen Sie ab und melden Sie `outcome unknown`den Fehler. Dieser Abbruch wird manchmal als
„Fail-Closed“ bezeichnet: Der Workflow weigert sich zu raten.

## Belege, Tasks und Abbrechen

Eine Tool-Antwort gibt wieder, was das Tool gemeldet hat. Ein gespeicherter Prüfpunkt gibt wieder, was der
Workflow protokolliert hat. Die stärksten Belege kommen vom System, dem das
Ergebnis gehört: In diesem Beispiel ein Lesezugriff auf das Ticketsystem, der genau ein
passendes Ticket findet.

Passen Sie die Belege an das Risiko an. Bei einer
Benachrichtigung mit geringem Risiko reicht möglicherweise die Nachrichten-ID des Anbieters. Für Zahlungen, Bereitstellungen und destruktive Aktionen sind möglicherweise
Belege zum Anbieterstatus, Hauptbuch oder eine manuelle Prüfung nötig.

Die MCP-Tasks-Erweiterung ergänzt dieses Muster bei lang laufenden Vorgängen. Eine Task-ID
ermöglicht dem Client, nach einer Verbindungsunterbrechung die Abfrage fortzusetzen, kennzeichnet oder
dedupliziert aber nicht das Ticket selbst. Werden Tasks verwendet, hängen die Kennungen
folgendermaßen zusammen:

```text
operation key -> Task ID -> ticket ID -> verification evidence
```

Abbrechen erfolgt kooperativ und ist kein Rollback. Das Ticket kann auch nach bestätigtem Abbruch noch erstellt
werden; ein ungewisses Ergebnis muss daher weiterhin
abgeglichen werden.

## Jede Art des Wartens absichern

Ein Sidecar beantwortet eine Frage: Wurde mein Schreibvorgang ausgeführt? MCP 2026-07-28 bietet dem
Client drei weitere Möglichkeiten, auf Arbeit zu warten, und jede kann anders fehlschlagen. Keine
davon beantwortet diese Frage für Sie:

| Muster | MCP-Mechanismus | Verwendeter Stream | Wer startet ihn | Was bei einem Fehler geschieht | Was der Client als Nächstes tut | Übung |
| --- | --- | --- | --- | --- | --- | --- |
| **Später erneut abfragen** | Die Tasks-Erweiterung, `io.modelcontextprotocol/tasks`: eine optionale Beta-Erweiterung, kein Bestandteil des Kernprotokolls. Ein Aufruf gibt eine Task-ID zurück, die abgefragt wird mit `tasks/get`. | Kein Stream wird offengehalten. Jede Abfrage ist eine eigene Anfrage. | Der Client deklariert die Erweiterung. Der Server entscheidet für jede Anfrage, ob er eine Task zurückgibt. | Ein `tasks/cancel` wird bestätigt, während die Task noch `working`. | läuft. Bewahren Sie die Task-ID zusammen mit dem Operationsschlüssel auf. Gleichen Sie nach einem Abbruch den Zustand ab, bevor Sie erneut schreiben. | [Tasks-Übung](../../05-AdvancedTopics/mcp-tasks/README.md#run-the-lab) |
| **Benachrichtigen, wenn sich der Katalog ändert** | Kernprotokoll `subscriptions/listen`. | Der lang laufende Antwort-Stream der Listen-Anfrage. | Der Client, indem er die gewünschten Benachrichtigungstypen angibt. | Der Stream endet ohne Ergebnis. Eine Änderung, die während der Unterbrechung erfolgt, wird nicht erneut gesendet. | Erneut mit einer neuen Anfrage-ID lauschen und dann den Datensatz erneut lesen, von dem Sie abhängig sind. | [Abonnements-Übung](../../03-GettingStarted/19-subscriptions/README.md#handle-every-way-a-stream-ends) |
| **Mir den Fortschritt dieser Anfrage mitteilen** | Kernprotokoll `notifications/progress` für die Anfrage `progressToken`. | Der Antwort-Stream dieser Anfrage. | Der Client, indem er eine `progressToken`sendet. Der Server entscheidet, ob er Meldungen sendet. | Die Antwort geht verloren, nachdem der Schreibvorgang ausgeführt wurde. | Eine neue Anfrage mit einer neuen Anfrage-ID und demselben **Operations-** schlüssel senden. | [Abonnements-Übung](../../03-GettingStarted/19-subscriptions/README.md#retry-a-lost-write-without-duplicating-it) |

Halten Sie die beiden Ebenen auseinander:

- **Protokollmechanismen** legen fest, welche Anfrage, welchen Stream oder welches Handle Sie als Nächstes verwenden.
  Eine verlorene Antwort lässt sich nicht fortsetzen: „Ein unterbrochener Antwort-Stream verliert die laufende
  Anfrage; Clients **MÜSSEN** sie als neue Anfrage mit einer neuen Anfrage-
  ID erneut senden“ ([Änderungsprotokoll](https://modelcontextprotocol.io/specification/2026-07-28/changelog#major-changes)).
  Um nach dem Abbruch eines Listen-Streams weiterhin Änderungen zu empfangen, öffnen Sie einen neuen Stream,
  und anhand einer Task-ID können Sie erneut abfragen.
- **Die lokale Sidecar-Wiederherstellung** ist eine technische Praxis: Operationsschlüssel,
  atomare Reservierung, Abgleich mit dem maßgeblichen System und Abbruch, wenn
  das Ergebnis unbekannt ist. Nur diese Ebene verhindert, dass ein Wiederholungsversuch
  `T-0002`ein weiteres Ticket erstellt. Sie läuft in Ihrem Code, unabhängig vom Verhalten des Protokolls.

Die folgenden Ablaufprotokolle stammen aus tatsächlichen Übungsläufen mit In-Memory-Transporten;
sie zeigen also keinen echten Netzwerkausfall. Die
[Lektion zum Echtzeit-Streaming](../../05-AdvancedTopics/mcp-realtimestreaming/README.md#ask-again-later-tell-me-when-it-changes-or-tell-me-how-its-going)
zeigt jeden Ablauf vollständig, einschließlich der Befehle zum Erfassen und Prüfen.
Jeder Auszug enthält eine Zeile pro Nachricht, wobei `->` für Client an Server steht, `<-`
für Server an Client, `XX` für eine vom Test-Relay verworfene Antwort und `#` für das, was
die Client-App gesehen hat. In den Auszügen fehlen `jsonrpc`, Anfragemetadaten und
einige Ergebnisfelder; in jener Lektion sind alle Auslassungen aufgeführt.

### Eine Abbruchbestätigung ist kein Rollback

Aus [tasks-ask-again-later.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/tasks-ask-again-later.json),
wobei `<taskId>` eine zufällige ID verdeckt:

```text
alice -> {"id":3,"method":"tasks/cancel","params":{"taskId":"<taskId>"}}
alice <- {"id":3,"result":{"resultType":"complete"}}
alice -> {"id":4,"method":"tasks/get","params":{"taskId":"<taskId>"}}
alice <- {"id":4,"result":{"resultType":"complete","taskId":"<taskId>","status":"working","statusMessage":"Gathering sources.","pollIntervalMs":250}}
```

**Was es zeigt:** Der Server hat den Abbruch bestätigt, und die nächste Abfrage zeigte weiterhin
den Status `working`. Die
[Tasks-Spezifikation](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-cancellation)
besagt, dass der Status "**DARF** weiterhin `working` (oder einen anderen nicht terminalen Status haben)
nach der Bestätigung, und **DARF** schließlich einen anderen terminalen Status als
`cancelled` erreichen, wenn die Arbeit abgeschlossen wurde, bevor der Abbruch wirksam werden konnte.“ Wäre
diese Arbeit ein Schreibvorgang für ein Ticket, müssten Sie den Zustand weiterhin abgleichen.

### Eine verpasste Änderung wird nicht erneut gesendet

Aus [subscriptions-catalog-changes.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/subscriptions-catalog-changes.json),
nachdem der Listen-Stream von `A`aufgrund eines Verbindungsabbruchs `listen-1` beendet wurde:

```text
writer -> {"id":1,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Missed during disconnect"}}}
B      -> {"id":"listen-2","method":"subscriptions/listen","params":{"notifications":{"resourceSubscriptions":["board://tasks"]}}}
B      <- {"method":"notifications/subscriptions/acknowledged","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-2"},"notifications":{"resourceSubscriptions":["board://tasks"]}}}
B      -> {"id":1,"method":"resources/read","params":{"uri":"board://tasks"}}
B      <- {"id":1,"result":{"contents":[{"text":"{\"revision\": 1, \"tasks\": [\"Missed during disconnect\"]}"}],"resultType":"complete"}}
B      #  app sees no events before the graceful close
```

**Was es zeigt:** Der neue Stream hat eine neue ID und eine neue Bestätigung, aber
der Schreibvorgang, der erfolgte, während kein Stream geöffnet war, wird nur über das Lesen sichtbar.
Behandeln Sie eine Benachrichtigung als Hinweis, das maßgebliche System zu lesen, nicht als
Änderungsprotokoll.

### Bei einer verlorenen Antwort denselben Operationsschlüssel verwenden

Aus [progress-request-status.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/progress-request-status.json),
wobei das Test-Relay die Antwort auf einen mit einem Schlüssel versehenen `add_task`:

```text
C -> {"id":3,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Ship","operation_key":"op-ship-0001"}}}
C <- {"method":"notifications/resources/updated","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-1"},"uri":"board://tasks"}}
C XX {"id":3,"result":{"content":[{"text":"Added task 3: Ship"}],"resultType":"complete"}}
C #  app sees MCPError -32001: Request 'tools/call' timed out
C -> {"method":"notifications/cancelled","params":{"requestId":3,"reason":"timed out after 1s"}}
C -> {"id":4,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Ship","operation_key":"op-ship-0001"}}}
C <- {"id":4,"result":{"content":[{"text":"Already applied: Added task 3: Ship"}],"resultType":"complete"}}
```

**Aufruf verwirft::** Was es zeigt `T-0001` den Ablauf in echten MCP-Nachrichten. Der Schreibvorgang
wurde ausgeführt, bevor die Antwort verloren ging. Der Wiederholungsversuch ist eine neue Anfrage mit der (ID 4) und demselben
Operationsschlüssel; daher gibt der Server das ursprüngliche Ergebnis zurück, statt eine
zweite Task hinzuzufügen. `-32001` ist der Timeout-Code des Python-SDK selbst, kein Spezifikationsfehler.

## Die Übung mit Fehler-Injektion ausführen

Das Beispiel verwendet zwei SQLite-Dateien: eine repräsentiert den Operationsspeicher, die
andere das externe Ticketsystem. Es gibt keine Transaktion, die beide Dateien umfasst.
Der Fehler wird injiziert, nachdem das Ticket gespeichert wurde, aber bevor das
Sidecar den Abschluss vermerkt.

Die direkte Python-Methode akzeptiert `caller_id` als Ersatz für den authentifizierten
Serverkontext. Fügen Sie `caller_id` nicht zum vom Modell gesteuerten MCP-Eingabe-
Schema hinzu.

Sagen Sie das Ergebnis voraus, bevor Sie die Tests ausführen:

| Pfad | Ergebnis nach dem Wiederholungsversuch | Anzahl der Tickets |
| --- | --- | --- |
| Blinder Wiederholungsversuch | Erstellt `T-0002` nachdem die Antwort verloren ging `T-0001` | 2 |
| Abgesicherter Wiederholungsversuch | Findet und gibt zurück `T-0001` | 1 |

Installiere Python 3.13 mit seinem Standard `sqlite3` Modul. Führe im Repository-Root Folgendes aus:
Stammverzeichnis ausführen:

```bash
cd 08-BestPractices/reliability-sidecars/python
python -m unittest discover -p "test_*.py" -v
```

Unter Windows funktionieren dieselben Befehle in PowerShell. Ersetze bei Bedarf
`python` durch `py -3.13`. Der Befehl endet mit `Ran 6 tests` und `OK`.
Dabei werden temporäre SQLite-Dateien erstellt und nach den Tests wieder entfernt.

Wenn Python nicht gefunden wird, installiere Python 3.13 und öffne das Terminal erneut. Falls der
Befehl `No module named 'sqlite3'`meldet, verwende eine Python-Installation, die
SQLite enthält. Wenn keine Tests gefunden werden, prüfe, ob dein aktuelles Verzeichnis
`08-BestPractices/reliability-sidecars/python` ist, und führe den Befehl erneut aus.

Die sechs Tests zeigen, dass:

1. ein blinder Wiederholungsversuch ein Duplikat erzeugt;
2. nach einem Antwortverlust und einem Neustart ein Ticket aus einem dauerhaft gespeicherten Claim wiederhergestellt wird;
3. ein verifizierter Wiederholungsversuch das gespeicherte Ergebnis wiederverwendet;
4. geänderte Eingaben oder widersprüchliche externe Nachweise zurückgewiesen werden;
5. ein vorhandener Claim ohne externe Nachweise sicher zum Abbruch führt; und
6. konkurrierende Claims genau einen Eigentümer zulassen, ohne ein verifiziertes Ergebnis zurückzusetzen.

Öffne das Beispiel:

- [Python-Implementierung](../../../../08-BestPractices/reliability-sidecars/python/reliability_sidecar.py)
- [Deterministische Tests](../../../../08-BestPractices/reliability-sidecars/python/test_reliability_sidecar.py)

Nachverfolgen `test_guarded_retry_reconciles_after_response_loss` in der Testdatei:
Finde heraus, an welcher Stelle der erste Aufruf seine Antwort verliert, wo die neu gestartete Sidecar-Komponente
den Schlüssel wiederverwendet und welche Assertions die Ticketanzahl und den Endzustand prüfen. Vergleiche
es mit `test_naive_retry_repeats_a_committed_effect`. Erkläre dann, warum ein neuer
Schlüssel für dieselbe Aktion die Absicherung zunichtemachen würde.

Prüfe deine Erklärung: Der erste Aufruf hinterlässt einen dauerhaft gespeicherten `claimed` Eintrag, nachdem das Ticket erstellt wurde. Die neu gestartete Sidecar-Komponente findet das Ticket anhand desselben Schlüssels, gibt
aus
zurück `T-0001`und speichert `verified`; die Ticketanzahl bleibt bei
eins. Ein neuer Schlüssel kennzeichnet einen anderen Vorgang und kann diesen Claim nicht wiederherstellen.

Verfolge nun `test_existing_claim_without_evidence_does_not_repeat_effect` und
`test_same_key_with_different_input_is_rejected`nach. Notiere für jeden Fall den
gespeicherten Zustand oder die geänderte Eingabe, die ausgelöste Ausnahme und ob ein zweites
Ticket erstellt wird. Vergleiche deine Notizen mit den Assertions: Ein unsicherer Claim
löst `OperationInProgress`aus, eine geänderte Eingabe löst `OperationKeyConflict`,
aus, und keiner der beiden Fälle rechtfertigt die Erstellung eines weiteren Tickets. Der Konflikttest
prüft außerdem, ob widersprüchliche externe Nachweise `ReconciliationConflict`.

Skizziere abschließend, wie dein eigener Schreibvorgang den Eintrag des Ziels anhand eines Vorgangsschlüssels
nachschlagen könnte. Wenn sich beim Ziel nicht feststellen lässt, ob die Aktion
ausgeführt wurde, beschreibe, wie du das unsichere Ergebnis einem
Operator meldest, statt zu raten.

Das Beispiel lässt bewusst Leases für veraltete Claims aus. Eine Übernahmerichtlinie für
den Produktiveinsatz benötigt eine begrenzte Lease-Dauer, eine atomare Übertragung der Zuständigkeit und eine weitere externe
Prüfung vor der Ausführung.

## Optionale Community-Implementierung

Agent Enhancer Utilities ist eine Community-Implementierung dieses
Musters auf Anwendungsebene. Der Planer wählt einen Wiederherstellungsansatz, während der
Checkpoint Claim- und Zustände mit unsicherem Ergebnis speichert. Das Domänen-Tool oder der MCP-
Server führt die tatsächliche Aktion weiterhin aus und verifiziert sie. Dieser Dienst ist kein Bestandteil der
MCP-Spezifikation und für diese Lektion nicht erforderlich.

| Lektionskonzept | Bestandteil von Agent Enhancer | Wichtige Einschränkung |
| --- | --- | --- |
| Wiederherstellungsplan | `workflow-guard-planner` | Ruft das Domänen-Tool nicht auf |
| Claim und Wiederherstellung | `workflow-checkpoint` | `external_proof` bleiben `false` |
| Exakte Sidecar-Wiederholung | `lab.invoke_tool` | Verwendet einen separaten Idempotenzschlüssel |
| Tatsächliche Aktion verifizieren | Suche beim Ziel/Rücklesen | Wird vom Domänen-MCP verwaltet |

Für die exakte Wiederholung eines Sidecar-Aufrufs `lab.invoke_tool` akzeptiert
`idempotency_key`. Dieser Schlüssel kennzeichnet den Sidecar-Aufruf; er ist nicht der
geschäftliche `operation_key` Schlüssel, der für das Ticket verwendet wird.

Der gekennzeichnete öffentliche Vertrag und ein optionales Beispiel mit Netzwerkzugriff sind
hier verfügbar:

- [Reliability Sidecar Contract v1](https://github.com/artiehinz/Agent-Enhancer-Utilities/blob/v1.6.0/docs/RELIABILITY_SIDECAR_CONTRACT_V1.md)
- [Beispiel für Planer und Mock-Domäne](https://github.com/artiehinz/Agent-Enhancer-Utilities/tree/v1.6.0/examples/reliability-sidecar)

Diese Links veranschaulichen das Anwendungsmuster. Sie behaupten nicht, dass der
gehostete Dienst MCP `2026-07-28`entspricht und der Checkpoint-Zustand gilt niemals
als externer Nachweis für das Ticket.

## Checkliste für den Produktiveinsatz

- [ ] Erstelle den Vorgangsschlüssel und speichere ihn, bevor du den ersten externen Versuch unternimmst.
- [ ] Verknüpfe den Schlüssel mit dem Aufrufer, der Tool-Version und dem Hash der normalisierten Eingabe.
- [ ] Weise geänderte Eingaben unter einem vorhandenen Schlüssel zurück.
- [ ] Lasse mithilfe eines atomaren Vorgangs im gemeinsamen Speicher genau einen Eigentümer zu.
- [ ] Leite den Schlüssel an den nachgelagerten Anbieter weiter, wenn dieser Idempotenz unterstützt.
- [ ] Gleiche unsichere Ergebnisse ab, bevor du einen weiteren Schreibvorgang ausführst.
- [ ] Bewahre verifizierte Ergebnisse und Nachweise für den gesamten Wiederholungszeitraum auf.
- [ ] Brich zur Überprüfung ab, wenn sich das externe Ergebnis nicht zuverlässig feststellen lässt.

## Zusammenfassung und nächste Schritte

Bei einem Timeout bleibt das Ergebnis eines Schreibvorgangs unbekannt. Verwende weiterhin denselben Vorgangsschlüssel,
verifiziere den Eintrag beim Ziel und brich ab, wenn Nachweise fehlen oder
widersprüchlich sind. Das lokale Beispiel veranschaulicht die Wiederherstellung auf Anwendungsebene, nicht aber einen MCP-
Endpunkt oder eine vollständige Implementierung für den Produktiveinsatz.

Zurück: [Best Practices für die MCP-Entwicklung](../README.md).
Weiter: [Fallstudien](../../09-CaseStudy/README.md).

## Referenzen

- [MCP-Spezifikation `2026-07-28`](https://modelcontextprotocol.io/specification/2026-07-28)
- [MCP- `2026-07-28` Anleitungen zu Tools](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
- [MCP-Tasks-Erweiterung](https://modelcontextprotocol.io/extensions/tasks/overview)
- [MCP- `2026-07-28` Abonnements](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
- [MCP- `2026-07-28` Abbruch](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/cancellation)
- [MCP- `2026-07-28` Änderungsprotokoll](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
- [JSON-RPC-2.0-Spezifikation](https://www.jsonrpc.org/specification)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->