# Echtzeitdaten über MCP verarbeiten

> Diese Lektion richtet sich an [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ausführbare Beispiele verwenden Python **3.13.17** und `mcp` **2.3.0** aus
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Stufe 5 · Fortgeschritten · Geschätzte Dauer: 60–120 Minuten**, ohne Setup, Downloads,
und Cloud-Bereitstellung. Schließe [Modul 09](../../09-CaseStudy/README.md)
ab und bereite die [lokale Testumgebung](../README.md#run-and-validate).
Ein Broker ist ein Dienst, der Ereignisse zwischen Anwendungen empfängt und verteilt.
Ein Pulsar-Abonnement legt fest, wie Consumer Nachrichten gemeinsam nutzen und bestätigen.
Server-Sent Events (SSE) sind eine Möglichkeit für einen Server, Ereignisse über HTTP zu senden.

## Lernziele

- Broker-Datenstreaming von MCP-Antwortstreaming unterscheiden.
- Einen begrenzten Ereignisbatch mit anfragebezogenem Fortschritt verarbeiten.
- Richtlinien für Backpressure, Abbruch, Reihenfolge und Replay anwenden.
- Zwischen einem Task-Handle, einem Abonnement und Anfragefortschritt wählen und
  sich von den jeweiligen Fehlern erholen.
- Eine Kafka-/Pulsar-Integration hinter einem interoperablen MCP-Endpunkt entwerfen.

## Das Beispiel ausführen

Beginne mit `stream_observations` in
[advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py). Es verarbeitet 1–10
synthetische Beobachtungen, meldet nach jeder den Fortschritt und gibt ein abschließendes
strukturiertes Ergebnis zurück. Die synthetischen Werte sind explizite Testdaten und kein
Fallback für den Produktivbetrieb bei einem Broker-Ausfall.

Aus `05-AdvancedTopics`:

```powershell
python samples\advanced_client.py
python -m pytest tests\test_advanced.py -q
```

Der Test ruft den offiziellen SDK auf, überprüft die Reihenfolge der Beobachtungen und die
drei Fortschrittsmeldungen und prüft das abschließende `resultType: "complete"`.
Achte in der Client-Ausgabe auf ein Ergebnis mit drei Beobachtungen und
Sequenzwerten `0`, `1`sowie `2`. Falls der Python-Import fehlschlägt, aktiviere die
Umgebung aus der [Moduleinrichtung](../README.md#run-and-validate).
Der [Warteschlangenadapter](../../../../05-AdvancedTopics/samples/queue_transport.py) demonstriert begrenzte
Warteschlangen mit einer Nachricht und ein deterministisches Aufräumen des Transports.

## Drei verschiedene Streams

| Stream | Zweck | Lebensdauer |
| --- | --- | --- |
| Broker-Thema | Dauerhafte Ereignisse und Checkpoints | Unabhängig von MCP |
| Tool-Antwort/Fortschritt | Arbeit für einen Vorgang melden | Diese Anfrage |
| `subscriptions/listen` | Benachrichtigungen über abonnierte Änderungen | Ein POST-Stream |

Sende keine beliebigen Telemetriedaten als MCP-Ressourcenänderungsbenachrichtigungen und lasse
keine Tool-Anfrage unbegrenzt als allgemeines Broker-Abonnement offen. Stelle begrenzte
Abfragen, Snapshots oder vom Server ausgestellte Cursor-Handles bereit, die zur
Anwendung passen. Handles müssen ablaufen können, widerrufbar sein und bei jeder Nutzung autorisiert werden.

MCP hat keine verbindungsweite Initialisierung oder Protokollsitzung. Ein unterbrochener
Antwortstream verliert seine laufende Anfrage; das aktuelle Streamable HTTP kann nicht über SSE-Ereignis-IDs oder
fortgesetzt werden `Last-Event-ID`. Ein Anwendungscursor kann
ein bewusstes Replay ermöglichen, aber keine Wiederaufnahme des Transports.

## Frag später noch einmal, sag mir Bescheid, wenn sich etwas ändert, oder sag mir, wie es läuft

Wenn ein Client nicht einfach auf eine Antwort warten kann, stellt er eine von drei
Fragen. MCP 2026-07-28 beantwortet jede davon mit einem anderen Mechanismus, und jeder
Mechanismus versagt anders. Wähle anhand der Frage, die du stellst, nicht anhand des Wortes
„Streaming“:

| Muster | MCP-Mechanismus | Verwendeter Stream | Wer startet ihn | Was bei einem Fehler geschieht | Was der Client als Nächstes tut | Übung |
| --- | --- | --- | --- | --- | --- | --- |
| **Frag später noch einmal** | Die Tasks-Erweiterung, `io.modelcontextprotocol/tasks`. Sie ist eine Beta-Erweiterung, für die du dich ausdrücklich entscheidest, und kein Bestandteil des Kernprotokolls. Ein Aufruf gibt ein Task-Handle zurück; anschließend verwendest du `tasks/get`, `tasks/update`, und `tasks/cancel`. | Es wird kein Stream offengehalten. Jede Abfrage ist eine kurze Anfrage mit eigener Antwort. | Der Client deklariert die Erweiterung. Der Server entscheidet für jede Anfrage, ob er ein Handle zurückgibt. | Der Task eines anderen Aufrufers `tasks/get` wird mit `-32602`beantwortet. Ein `tasks/cancel` wird bestätigt, während der Task noch `working`. | Speichere die Task-ID dauerhaft und frage mit `pollIntervalMs` ab, bis der Task einen Endstatus erreicht. | [Tasks-Übung](../mcp-tasks/README.md#run-the-lab) |
| **Sag mir Bescheid, wenn sich der Katalog ändert** | Kernfunktion `subscriptions/listen`mit Filtern wie `toolsListChanged` oder `resourceSubscriptions`, einer Bestätigung und Benachrichtigungen, die mit der Abonnement-ID gekennzeichnet sind. | Der eigene, langlebige Antwortstream der Listen-Anfrage. | Der Client, indem er die gewünschten Benachrichtigungstypen angibt. | Der Stream endet ohne ein `subscriptions/listen` Ergebnis. Eine Änderung, die während der Unterbrechung auftrat, wird nicht erneut zugestellt. | Starte das Abhören mit einer neuen Anfrage-ID erneut, warte auf die neue Bestätigung und lies anschließend die benötigten Daten erneut ein. | [Abonnements-Übung](../../03-GettingStarted/19-subscriptions/README.md#handle-every-way-a-stream-ends) |
| **Sag mir, wie diese Anfrage läuft** | Kernfunktion `notifications/progress`mit dem `progressToken` abgeglichen, das die Anfrage in `_meta`. | Der Antwortstream dieser einen Anfrage. | Der Client, indem er ein `progressToken`sendet. Der Server entscheidet, ob er Fortschritt meldet. | Die Antwort geht verloren, nachdem der Fortschritt 2 von 2 erreicht hat. Nichts setzt den Stream fort oder stellt die Antwort erneut zu. | Lies die Daten erneut ein, um das Ergebnis zu erfahren, oder sende eine neue Anfrage mit einer neuen Anfrage-ID. Sende bei Schreibvorgängen einen Operationsschlüssel mit. | [Abonnements-Übung, Aufrufstream](../../03-GettingStarted/19-subscriptions/README.md#retry-a-lost-write-without-duplicating-it) |

Du kannst sie gemeinsam verwenden. In der Abonnements-Übung bleibt ein Listen-Stream geöffnet,
während ein Tool aufgerufen wird, das Fortschritt meldet; der Client unterscheidet die beiden
anhand von `subscriptionId` und `progressToken`.

### Traces erfassen und überprüfen

Jeder der folgenden Fehler-Traces stammt aus einer echten Ausführung des eigenen Servercodes der Übungen,
nicht aus einem von Hand geschriebenen Beispiel. [capture_traces.py](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/capture_traces.py) führt
jedes Szenario in einem separaten Python-Prozess aus, zeichnet jede Nachricht auf und injiziert
einen Fehler. Führe Folgendes aus: `05-AdvancedTopics/mcp-realtimestreaming/traces`:

```powershell
python -m pip install -r requirements.txt
python -W error capture_traces.py --check
python -W error -m unittest -v test_traces
```

`--check` führt beide Übungen erneut aus und vergleicht eine neue Aufzeichnung mit den gespeicherten
Testdaten. Das Skript gibt `Checked 3 fixtures: a fresh capture of each lab matches.`
Führe das Skript ohne `--check` aus, um die Testdaten nach einer Änderung an einer Übung neu zu schreiben.
[test_traces.py](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) liest nur die gespeicherten Testdaten und
benötigt daher kein Netzwerk. Das Skript endet mit `Ran 19 tests` und `OK`; jeder Test ist
nach der überprüften Aussage benannt, zum Beispiel
`test_relisten_uses_a_new_id_and_gets_a_new_acknowledgement`.

Jeder Auszug ist auf eine Zeile pro Nachricht gekürzt:

- `->` steht für Client an Server, `<-` für Server an Client und `XX` für eine Servernachricht,
  die das Test-Relay verworfen hat.
- `#` Zeilen zeigen, was die Client-App gesehen hat, oder einen Schritt, den die Übung ausgeführt hat.
- In den Auszügen fehlen `jsonrpc`, die protokollversionsbezogenen Angaben pro Anfrage, `_meta` (die Protokollversion,
  Client-Informationen und Funktionen), Cache-Hinweise, TTLs, Task-Zeitstempel,
  `isError: false`, Inhalte `type`und die `uri` einer Ressource sowie `mimeType` in
  Leseergebnissen. Außerdem fehlen die `server/discover` und `tools/list`
  Austausche. Enthalten bleiben `progressToken` und die Abonnement-ID. Die Testdaten
  enthalten jede Nachricht, und `test_readme_excerpts_come_from_the_fixtures`
  überprüft jede Zeile jedes Auszugs anhand dieser Daten.

### Fehler-Trace: Frag später noch einmal

Quelle: [tasks-ask-again-later.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/tasks-ask-again-later.json),
aufgezeichnet aus der [Python-Tasks-Übung](../mcp-tasks/solution/python/README.md)
über Streamable HTTP im Arbeitsspeicher. Jedes `->` und `<-` Paar besteht aus einem POST und seiner
HTTP-Antwort. Alice und Bob sind getrennte Clients mit eigenen Bearer-Tokens,
sodass jede Person bei Anfrage-ID 1 beginnt. Das `server/discover`. `<taskId>`
ersetzt die zufällige Task-ID, und die Testdaten speichern den `Authorization`
Header nie.

```text
alice -> {"id":2,"method":"tools/call","params":{"name":"generate_report","arguments":{"topic":"quarterly incidents"}}}
alice <- {"id":2,"result":{"resultType":"task","taskId":"<taskId>","status":"working","statusMessage":"Gathering sources.","pollIntervalMs":250}}
bob   -> {"id":2,"method":"tasks/get","params":{"taskId":"<taskId>"}}
bob   <- {"id":2,"error":{"code":-32602,"message":"Failed to retrieve task: Task not found"}}
bob   #  HTTP 400
alice -> {"id":3,"method":"tasks/cancel","params":{"taskId":"<taskId>"}}
alice <- {"id":3,"result":{"resultType":"complete"}}
alice -> {"id":4,"method":"tasks/get","params":{"taskId":"<taskId>"}}
alice <- {"id":4,"result":{"resultType":"complete","taskId":"<taskId>","status":"working","statusMessage":"Gathering sources.","pollIntervalMs":250}}
lab   #  advance the fake clock 1000 ms: the worker reaches its next step and sees the cancel
alice -> {"id":5,"method":"tasks/get","params":{"taskId":"<taskId>"}}
alice <- {"id":5,"result":{"resultType":"complete","taskId":"<taskId>","status":"cancelled","statusMessage":"Cancelled at the client's request."}}
```

**Was das zeigt:** Ein Task-Handle ist keine Zugangsdaten, und eine Abbruch-
bestätigung bedeutet nicht, dass die Arbeit beendet ist. Bob wird abgewiesen, und Alices Task
bleibt `working` bis eine spätere Abfrage `cancelled`.

In einer `tasks/get` Antwort `resultType: "complete"` bezeichnet
die Antwort selbst, `status` und
[bezeichnet den Task. Diese Regeln stammen aus der](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md):

- [Tasks-Spezifikation](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-cancellation):
  Task-Abbruch **„Bei Erfolg MUSS der Server** die Anfrage mit einem leeren
  bestätigen.“ Der beobachtbare Status des Tasks "**KANN** „ `working` (oder einen anderen
  nicht endgültigen Status) nach der Bestätigung beibehalten“. „Der Abbruch erfolgt
  **kooperativ**: Die Anfrage signalisiert die Absicht, und der Server entscheidet, ob
  und wann er ihr nachkommt.“
- [Sicherheitsaspekte](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#security-considerations):
  „Server MÜSSEN **MÜSSEN** bei jeder Anfrage im Zusammenhang mit einem Task Authentifizierungs- und Autorisierungsprüfungen
  durchführen, um sicherzustellen, dass der Client auf einen
  Task zugreifen darf.“
- [Task-Abfrage](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-polling):
  „Clients SOLLTEN **SOLLTEN** Task-IDs dauerhaft speichern, damit die Abfrage nach einem Absturz oder Neustart
  fortgesetzt werden kann.“

Bei einem „Ungültigen oder nicht vorhandenen `taskId`“ legen die
[Protokollfehler](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#protocol-errors)
fest: „Server MÜSSEN **MÜSSEN** diesen Fehler für `tasks/get`zurückgeben“, das heißt `-32602`. Die
Spezifikation definiert keinen Fehler für den Task eines anderen Aufrufers. Diesen
`-32602` Fehler zurückzugeben, ist die
[Vorgehensweise](../mcp-tasks/README.md#practice-in-this-lab)der Übung, damit ein Aufrufer nicht
herausfinden kann, ob der Task einer anderen Person existiert. Die Spezifikation erlaubt einem Client außerdem, die Abfrage zu beenden, sobald er
aufruft. Wenn das Ergebnis für dich wichtig ist, fahre mit der `tasks/cancel`Abfrage fort: Die Arbeit kann weiterhin als
abgeschlossen werden `completed`.

### Fehler-Trace: Sag mir Bescheid, wenn sich der Katalog ändert

Quelle:
[subscriptions-catalog-changes.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/subscriptions-catalog-changes.json),
aufgezeichnet aus der [Abonnements-Übung](../../03-GettingStarted/19-subscriptions/README.md)
über die In-Memory-Streams des offiziellen SDK, die dieselben Nachrichten wie
stdio übertragen. `A`, `writer`, und `B` sind drei Client-Verbindungen zu einem Server und
einem Board. Die Anfrage-IDs stammen vom SDK selbst, und nichts wird unkenntlich gemacht.

```text
A      -> {"id":"listen-1","method":"subscriptions/listen","params":{"notifications":{"resourceSubscriptions":["board://tasks"]}}}
A      <- {"method":"notifications/subscriptions/acknowledged","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-1"},"notifications":{"resourceSubscriptions":["board://tasks"]}}}
A      -> {"id":1,"method":"resources/read","params":{"uri":"board://tasks"}}
A      <- {"id":1,"result":{"contents":[{"text":"{\"revision\": 0, \"tasks\": []}"}],"resultType":"complete"}}
A      #  server-to-client stream closed before any subscriptions/listen result
A      #  app sees SubscriptionLost: subscription 'listen-1' ended without the server's graceful close; re-listen and refetch
writer -> {"id":1,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Missed during disconnect"}}}
writer <- {"id":1,"result":{"content":[{"text":"Added task 1: Missed during disconnect"}],"resultType":"complete"}}
B      -> {"id":"listen-2","method":"subscriptions/listen","params":{"notifications":{"resourceSubscriptions":["board://tasks"]}}}
B      <- {"method":"notifications/subscriptions/acknowledged","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-2"},"notifications":{"resourceSubscriptions":["board://tasks"]}}}
B      -> {"id":1,"method":"resources/read","params":{"uri":"board://tasks"}}
B      <- {"id":1,"result":{"contents":[{"text":"{\"revision\": 1, \"tasks\": [\"Missed during disconnect\"]}"}],"resultType":"complete"}}
B      -> {"id":2,"method":"tools/call","params":{"name":"drain_subscriptions","arguments":{}}}
B      <- {"id":2,"result":{"content":[{"text":"Asked every open subscription stream to close gracefully"}],"resultType":"complete"}}
B      <- {"id":"listen-2","result":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-2"},"resultType":"complete"}}
B      #  app sees no events before the graceful close
```

**Was das zeigt:** Der neue Listen-Stream erhält eine neue ID und eine neue
Bestätigung, aber nicht die Änderung, die er verpasst hat. Der Client erfährt von
`Missed during disconnect` ihr nur, indem er das Board erneut einliest, dessen
Revision von 0 auf 1 gestiegen ist.

Diese Regeln stammen von der Seite
[Abonnements](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
:

- [Bestätigung](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#acknowledgment):
  „Der Server **MUSS** senden `notifications/subscriptions/acknowledged` als erste Nachricht mit der Abonnement-ID in
  unter `_meta` “
  `io.modelcontextprotocol/subscriptionId`".
- [Geordnetes Schließen](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#graceful-closure):
  Ein Transport, der ohne das Abschlussergebnis geschlossen wird, „weist auf eine
  unerwartete Verbindungsunterbrechung hin, die der Client **KANN** als Anlass zum
  Wiederverbinden behandeln kann“. Bei stdio „MUSS der Client **MUSS** erneut senden, `subscriptions/listen` um
  seine Abonnements wiederherzustellen – der Server behält über Verbindungsabbrüche hinweg keinen Abonnementstatus.“
  “

Auf dem neuen Stream wird die verpasste Änderung nicht erneut zugestellt. Der Client holt daher auf, indem er nach der
neuen Bestätigung erneut einliest. Die Übung abonniert Aktualisierungen einer einzelnen
Ressource. Die `toolsListChanged`, `promptsListChanged`und
`resourcesListChanged` Filter verwenden denselben Listen-Stream, dieselbe Bestätigung und dieselbe
Wiederherstellung, aber dieser Trace prüft sie nicht.

### Fehler-Trace: Sag mir, wie diese Anfrage läuft

Quelle: [progress-request-status.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/progress-request-status.json),
aufgezeichnet aus den `import_tasks` und `add_task` Tools der Abonnements-Übung über
dieselben In-Memory-Streams. Verbindung `C` hat bereits einen geöffneten Listen-Stream
`listen-1` . Das Relay verwirft zwei Antworten: das `import_tasks` Ergebnis nach
beiden Fortschrittsmeldungen und die Antwort auf einen mit Schlüssel versehenen `add_task`. Das
einsekündige Timeout des SDK meldet daraufhin `-32001`.

```text
C -> {"id":1,"method":"tools/call","params":{"name":"import_tasks","arguments":{"titles":["Plan","Build"]},"_meta":{"progressToken":1}}}
C <- {"method":"notifications/progress","params":{"progressToken":1,"progress":1,"total":2,"message":"Imported Plan"}}
C <- {"method":"notifications/progress","params":{"progressToken":1,"progress":2,"total":2,"message":"Imported Build"}}
C <- {"method":"notifications/resources/updated","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-1"},"uri":"board://tasks"}}
C XX {"id":1,"result":{"content":[{"text":"Imported 2 tasks"}],"resultType":"complete"}}
C #  app sees MCPError -32001: Request 'tools/call' timed out
C -> {"method":"notifications/cancelled","params":{"requestId":1,"reason":"timed out after 1s"}}
C -> {"id":2,"method":"resources/read","params":{"uri":"board://tasks"}}
C <- {"id":2,"result":{"contents":[{"text":"{\"revision\": 2, \"tasks\": [\"Plan\", \"Build\"]}"}],"resultType":"complete"}}
C -> {"id":3,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Ship","operation_key":"op-ship-0001"}}}
C <- {"method":"notifications/resources/updated","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-1"},"uri":"board://tasks"}}
C XX {"id":3,"result":{"content":[{"text":"Added task 3: Ship"}],"resultType":"complete"}}
C #  app sees MCPError -32001: Request 'tools/call' timed out
C -> {"method":"notifications/cancelled","params":{"requestId":3,"reason":"timed out after 1s"}}
C -> {"id":4,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Ship","operation_key":"op-ship-0001"}}}
C <- {"id":4,"result":{"content":[{"text":"Already applied: Added task 3: Ship"}],"resultType":"complete"}}
```

**Was das zeigt:** Der Fortschritt erreichte 2 von 2, aber die Antwort kam nie an, also
Der Fortschritt teilte dem Client mit, dass die Arbeit im Gange war, nicht, wie sie endete. Der Client
erfährt das Ergebnis des Imports durch Abfragen und wiederholt den Schreibvorgang als neue Anfrage
(ID 4, nicht 3) mit demselben Operationsschlüssel, den der Server nicht erneut anwendet
zweimal.

Diese Regeln stammen aus der Spezifikation:

- [Änderungsprotokoll, größere Änderung 4](https://modelcontextprotocol.io/specification/2026-07-28/changelog#major-changes):
  „Anfragengebundene Benachrichtigungen wie `notifications/progress` und
  `notifications/message` fließen weiterhin über den Antwortstream der
  Anfrage, auf die sie sich beziehen, nicht über den `subscriptions/listen` Stream.“
- [Änderungsprotokoll, größere Änderung 9](https://modelcontextprotocol.io/specification/2026-07-28/changelog#major-changes):
  „Bei einem unterbrochenen Antwortstream geht die laufende Anfrage verloren; Clients **MÜSSEN**
  sie als neue Anfrage mit einer neuen Anfrage-ID erneut senden.“
- [Fortschritt](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/progress#implementation-notes):
  „Fortschrittsbenachrichtigungen **MÜSSEN** nach Abschluss beendet werden.“
- [Abbruch](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/cancellation#transport-specific-cancellation):
  bei stdio: „Der Client **MUSS** eine `notifications/cancelled`
  Benachrichtigung mit Verweis auf die Anfrage-ID senden.“ Bei Streamable HTTP ist „Das Schließen des
  SSE-Antwortstreams das Abbruchsignal.“

Bei diesen In-Memory-Streams nutzen wie bei stdio das Listen-Update und die Fortschrittsmeldung
denselben Kanal; `subscriptionId` und `progressToken` halten sie getrennt. Bei
Streamable HTTP würde der Fortschritt über den `tools/call` eigenen SSE-Stream des POST
der Antwort laufen. `-32001` ist der Timeout-Code des Python-SDKs, kein Spezifikationsfehler:
das Änderungsprotokoll überlässt `-32000` der `-32019` Implementierung. Das
`operation_key` Argument ist technische Praxis des Labs, kein Protokollmerkmal; siehe
zuverlässigkeitsbezogene Sidecars [Zuverlässigkeits-Sidecars](../../08-BestPractices/reliability-sidecars/README.md).

## Kafka oder Pulsar hinter einem Tool anbinden

Behalten Sie den standardmäßigen MCP-Server als öffentliche Schnittstelle bei und verwenden Sie intern einen Broker-
Consumer. Definieren Sie für Kafka Topic/Partitionsautorisierung,
Consumer-Group-Zuordnung, Offset-Commits und den Umgang mit Duplikaten. Definieren Sie für Pulsar den
Abonnementtyp, Bestätigungen, negative Bestätigungen und die
Wiederzustellungsrichtlinie. Verwenden Sie kein vom Modell angegebenes Topic oder Abonnement, um eine
Zulassungsliste zu umgehen.

Begrenzen Sie interne Warteschlangen und setzen Sie auf Backpressure statt auf unbegrenzte Speichernutzung.
Leiten Sie Deadlines und Abbruchsignale weiter und schließen Sie Consumer bei der Bereinigung des
Lebenszyklus. Trennen Sie Empfangsbestätigung von erfolgreicher Verarbeitung.
Speichern Sie einen sicheren Prüfpunkt erst, wenn die Invariante Ihrer Anwendung erfüllt ist.
Weder MCP noch ein Broker garantieren automatisch, dass ein Seiteneffekt genau einmal ausgeführt wird.

Verwenden Sie für IoT die Ereigniszeit und berücksichtigen Sie verspätete Messwerte. Bei finanziellen oder betrieblichen
Entscheidungen sollten Sie geringe Latenz nicht mit Korrektheit gleichsetzen; legen Sie Richtlinien für veraltete Daten und
Ereignisse in falscher Reihenfolge fest. Trennen Sie bei Analysen Replay-/und Backfill-Workloads von
interaktiven Anfragen und schützen Sie gemeinsam genutzte Kontingente.

## Grenzen erproben und belegen

Ersetzen Sie den synthetischen Beobachtungsproduzenten durch einen Broker, den Sie kontrollieren, und behalten Sie dabei
die begrenzte Tool-Schnittstelle bei. Testen Sie doppelte und falsch geordnete Ereignisse, den Ausfall eines Consumers,
einen abgelaufenen Cursor, einen Abbruch und eine volle interne Warteschlange. Messen Sie
neben der Anfragelatenz auch das Alter der Ereignisse von Ende zu Ende.

Das lokale Beispiel erprobt die MCP-Grenze; es belegt weder eine Live-
Kafka-/oder Pulsar-Verbindung noch dauerhaftes Replay, Cloud-Bereitstellung, Durchsatz oder eine
vollständige Ereignisverarbeitungsplattform. Testen Sie dies mit bereitgestellten Brokern.

Die Fehlerspuren verwenden In-Memory-Transporte und eine gefälschte Uhr. Sie zeigen weder
einen echten Netzwerkausfall noch einen Streamable-HTTP-Antwortstream, der mitten im
Fortschritt abbricht, noch das C-# Tasks-Lab.

## Überprüfen und zusammenfassen

Ist der Fortschrittsstream eines einzelnen Tool-Aufrufs ein dauerhafter Broker-Abonnementstream?
Nein. Er gehört zu dieser Anfrage; dauerhaftes Replay und Prüfpunkte sind separate
Anwendungs- und Broker-Themen. Das lokale Beispiel verarbeitet einen begrenzten
synthetischen Batch, keine Live-Ereignisse.

Ein Server hat Ihre `tasks/cancel`. Ist die Arbeit beendet? Nicht
unbedingt. Der Abbruch erfolgt kooperativ. Fragen Sie also weiter ab, wenn das Ergebnis wichtig ist. Und wenn Ihr Listen-Stream abreißt, starten Sie das Lauschen erneut und lesen Sie die Daten erneut: Der neue
Stream spielt nicht ab, was Sie verpasst haben.
Der Stream spielt nicht ab, was Sie verpasst haben.

## Wie geht es weiter?

**Zurück:** [Websuche](../web-search-mcp/README.md) ·
**Weiter:** [Echtzeit-Websuche](../mcp-realtimesearch/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->