# Echtzeitdaten über MCP verarbeiten

> Diese Lektion richtet sich nach der [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ausführbare Beispiele verwenden Python **3.13.17** und `mcp` **2.3.0** aus
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Stufe 5 · Fortgeschritten · Geschätzte Dauer: 60–120 Minuten**, ohne Einrichtung, Downloads
und Bereitstellung in der Cloud. Schließe [Modul 09](../../09-CaseStudy/README.md) ab
und richte die [lokale Testumgebung](../README.md#run-and-validate) ein.
Ein Broker ist ein Dienst, der Ereignisse zwischen Anwendungen empfängt und verteilt.
Ein Pulsar-Abonnement legt fest, wie Verbraucher Nachrichten gemeinsam nutzen und bestätigen.
Vom Server gesendete Ereignisse (SSE) sind eine Möglichkeit für einen Server, Ereignisse über HTTP zu senden.

## Lernziele

- Broker-Datenstreaming von MCP-Antwortstreaming unterscheiden.
- Einen begrenzten Ereignisstapel mit anfragebezogenen Fortschrittsmeldungen verarbeiten.
- Richtlinien für Rückstau, Abbruch, Reihenfolge und Wiederholung anwenden.
- Zwischen einem Task-Handle, einem Abonnement und Anfragefortschritt wählen und
  sich von den jeweiligen Fehlern erholen.
- Eine Kafka-/Pulsar-Integration hinter einem interoperablen MCP-Endpunkt entwerfen.

## Beispiel ausführen

Beginne mit `stream_observations` in
[advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py). Es verarbeitet 1–10
synthetische Beobachtungen, meldet nach jeder den Fortschritt und gibt ein abschließendes
strukturiertes Ergebnis zurück. Die synthetischen Werte sind explizite Testdaten und kein
Produktions-Fallback bei einem Broker-Ausfall.

Führe in `05-AdvancedTopics` Folgendes aus:

```powershell
python samples\advanced_client.py
python -m pytest tests\test_advanced.py -q
```

Der Test ruft den offiziellen SDK auf, überprüft die Reihenfolge der Beobachtungen und die
drei Fortschrittsmeldungen und prüft das abschließende `resultType: "complete"`.
Achte in der Clientausgabe auf ein Ergebnis mit drei Beobachtungen und den
Sequenzwerten `0`, `1` und `2`. Falls der Python-Import fehlschlägt, aktiviere die
Umgebung aus der [Moduleinrichtung](../README.md#run-and-validate).
Der [Warteschlangenadapter](../../../../05-AdvancedTopics/samples/queue_transport.py) veranschaulicht begrenzte
Warteschlangen mit einer Nachricht und eine deterministische Bereinigung des Transports.

## Drei verschiedene Streams

| Stream | Zweck | Lebensdauer |
| --- | --- | --- |
| Broker-Topic | Dauerhafte Ereignisse und Prüfpunktmarkierungen | Unabhängig von MCP |
| Tool-Antwort/Fortschritt | Arbeit für einen Vorgang melden | Diese Anfrage |
| `subscriptions/listen` | Benachrichtigungen zu Änderungen, sofern abonniert | Ein POST-Stream |

Sende keine beliebigen Telemetriedaten als MCP-Ressourcenänderungsbenachrichtigungen und halte
keine Tool-Anfrage unbegrenzt als generisches Broker-Abonnement offen. Stelle begrenzte
Abfragen, Momentaufnahmen oder vom Server ausgestellte Cursor-Handles bereit, die für die
Anwendung geeignet sind. Handles müssen ablaufen, widerrufbar sein und bei jeder Verwendung autorisiert werden.

MCP hat keine verbindungsweite Initialisierung oder Protokollsitzung. Bei einem Abbruch des
Antwortstreams geht die gerade laufende Anfrage verloren; das aktuelle Streamable HTTP kann
sie nicht über SSE-Ereignis-IDs oder `Last-Event-ID` fortsetzen. Ein Anwendungscursor kann
eine gezielte Wiederholung ermöglichen, ist aber keine Fortsetzbarkeit des Transports.

## Später noch einmal fragen, bei Änderungen Bescheid sagen oder den Fortschritt melden

Wenn ein Client nicht einfach auf eine Antwort warten kann, stellt er eine von drei
Fragen. MCP 2026-07-28 beantwortet jede davon mit einem anderen Mechanismus, und jeder
fällt auf andere Weise aus. Wähle anhand der Frage, die du stellst, nicht anhand des Wortes
„Streaming“:

| Muster | MCP-Mechanismus | Verwendeter Stream | Wer startet ihn | Was bei einem Fehler geschieht | Was der Client als Nächstes tut | Praktikum |
| --- | --- | --- | --- | --- | --- | --- |
| **Später noch einmal fragen** | Die Tasks-Erweiterung, `io.modelcontextprotocol/tasks`. Sie ist eine Beta-Erweiterung, für die du dich entscheidest, kein Kernprotokoll. Ein Aufruf gibt ein Task-Handle zurück; anschließend verwendest du `tasks/get`, `tasks/update` und `tasks/cancel`. | Kein offen gehaltener Stream. Jede Abfrage ist eine kurze Anfrage mit eigener Antwort. | Der Client gibt die Erweiterung an. Der Server entscheidet für jede Anfrage, ob ein Handle zurückgegeben wird. | `tasks/get` eines anderen Aufrufers ergibt `-32602`. Ein `tasks/cancel` wird bestätigt, während der Task noch `working` ist. | Speichere die Task-ID dauerhaft und frage in `pollIntervalMs`-Abständen ab, bis der Task einen Endstatus erreicht. | [Tasks-Praktikum](../mcp-tasks/README.md#run-the-lab) |
| **Bei Änderungen am Katalog Bescheid sagen** | Kernfunktion `subscriptions/listen` mit Filtern wie `toolsListChanged` oder `resourceSubscriptions`, einer Bestätigung und Benachrichtigungen, die mit der Abonnement-ID versehen sind. | Der eigene, langlebige Antwortstream der Anfrage zum Abhören. | Der Client, indem er die gewünschten Benachrichtigungstypen angibt. | Der Stream endet ohne ein `subscriptions/listen`-Ergebnis. Eine Änderung, die während des Ausfalls erfolgt, wird nicht erneut gesendet. | Starte das Abhören mit einer neuen Anfrage-ID erneut, warte auf die neue Bestätigung und lies dann die benötigten Daten erneut ein. | [Abonnement-Praktikum](../../03-GettingStarted/19-subscriptions/README.md#handle-every-way-a-stream-ends) |
| **Den Fortschritt dieser Anfrage melden** | Kernfunktion `notifications/progress`, abgeglichen mit dem `progressToken`, das die Anfrage in `_meta` gesendet hat. | Der Antwortstream dieser einen Anfrage. | Der Client, indem er ein `progressToken` sendet. Der Server entscheidet, ob er Fortschritt meldet. | Die Antwort geht verloren, nachdem der Fortschritt 2 von 2 erreicht hat. Nichts setzt den Stream fort oder stellt die Antwort erneut zu. | Lies erneut ein, um das Ergebnis zu erfahren, oder sende eine neue Anfrage mit einer neuen Anfrage-ID. Sende bei einem Schreibvorgang einen Operationsschlüssel mit. | [Abonnement-Praktikum, Aufrufstream](../../03-GettingStarted/19-subscriptions/README.md#retry-a-lost-write-without-duplicating-it) |

Du kannst sie gemeinsam verwenden. Im Abonnement-Praktikum bleibt ein Abhörstream offen,
während ein Tool aufgerufen wird, das Fortschritt meldet, und der Client unterscheidet die beiden
anhand von `subscriptionId` und `progressToken`.

### Traces erfassen und prüfen

Jeder Fehler-Trace unten stammt aus einem echten Lauf des jeweiligen Lab-Servercodes
und nicht aus einem handgeschriebenen Beispiel. [capture_traces.py](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/capture_traces.py) führt
jedes Szenario in einem separaten Python-Prozess aus, zeichnet jede Nachricht auf und injiziert
einen Fehler. Führe in `05-AdvancedTopics/mcp-realtimestreaming/traces` Folgendes aus:

```powershell
python -m pip install -r requirements.txt
python -W error capture_traces.py --check
python -W error -m unittest -v test_traces
```

`--check` führt beide Praktika erneut aus und vergleicht eine neue Erfassung mit den gespeicherten
Testdaten. Es gibt `Checked 3 fixtures: a fresh capture of each lab matches.` aus
Führe das Skript ohne `--check` aus, um die Testdaten nach einer Änderung an einem Praktikum neu zu erstellen.
[test_traces.py](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) liest nur die gespeicherten Testdaten und
benötigt daher kein Netzwerk. Es endet mit `Ran 19 tests` und `OK`, und jeder Test ist
nach der überprüften Aussage benannt, zum Beispiel
`test_relisten_uses_a_new_id_and_gets_a_new_acknowledgement`.

Jeder Auszug ist auf eine Zeile pro Nachricht verdichtet:

- `->` geht vom Client zum Server, `<-` vom Server zum Client und `XX` ist eine Servernachricht,
  die das Test-Relay verworfen hat.
- Zeilen mit `#` zeigen, was die Clientanwendung gesehen hat oder welchen Schritt das Praktikum ausgeführt hat.
- In den Auszügen fehlen `jsonrpc`, das anfragebezogene `_meta` (Protokollversion,
  Clientinformationen und Funktionen), Cache-Hinweise, TTLs, Task-Zeitstempel,
  `isError: false`, Inhalts-`type` sowie `uri` und `mimeType` einer Ressource in
  Leseergebnissen. Ebenfalls ausgelassen werden der `server/discover`- und `tools/list`-
  Austausch. `progressToken` und die Abonnement-ID bleiben erhalten. Die Testdaten
  enthalten alle Nachrichten, und `test_readme_excerpts_come_from_the_fixtures`
  prüft jede Zeile der Auszüge anhand dieser Daten.

### Fehler-Trace: später noch einmal fragen

Quelle: [tasks-ask-again-later.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/tasks-ask-again-later.json),
erfasst beim [Python-Tasks-Praktikum](../mcp-tasks/solution/python/README.md)
über Streamable HTTP im Arbeitsspeicher. Jedes Paar aus `->` und `<-` entspricht einem POST und seiner
HTTP-Antwort. Alice und Bob sind separate Clients mit eigenen Bearer-
Tokens, sodass jeder bei Anfrage-ID 1 mit `server/discover`. `<taskId>`
ersetzt die zufällige Task-ID, und die Aufzeichnung erfasst den `Authorization`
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

**Was dies zeigt:** Ein Task-Handle ist kein Berechtigungsnachweis, und eine
Abbruchbestätigung bedeutet nicht das Ende der Arbeit. Bob wird abgewiesen, und Alices Task
bleibt `working` bis eine spätere Abfrage `cancelled`.

In einer `tasks/get` Antwort beschreibt `resultType: "complete"` die Antwort selbst,
und `status` beschreibt den Task. Diese Regeln stammen aus der
[Tasks-Spezifikation](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md):

- [Task-Abbruch](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-cancellation):
  „Bei Erfolg **MUSS** der Server die Anfrage mit einem leeren
  Ergebnis bestätigen.“ Der beobachtbare Status des Tasks "**DARF** nach der Bestätigung weiterhin `working` (oder ein anderer
  nicht endgültiger Status) sein“. „Der Abbruch erfolgt
  **kooperativ**: Die Anfrage signalisiert die Absicht, und der Server entscheidet, ob
  und wann er ihr nachkommt.“
- [Sicherheitsaspekte](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#security-considerations):
  „Server **MÜSSEN** bei jeder taskbezogenen Anfrage Authentifizierungs- und Autorisierungsprüfungen durchführen,
  um sicherzustellen, dass der Client die Berechtigung zum Zugriff auf einen
  Task hat.“
- [Task-Abfrage](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-polling):
  „Clients **SOLLTEN** Task-IDs dauerhaft speichern, damit die Abfrage nach einem
  Absturz oder Neustart fortgesetzt werden kann.“

Für eine „ungültige oder nicht existierende `taskId`“ besagen die
[Protokollfehler](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#protocol-errors)
der Spezifikation: „Server **MÜSSEN** diesen Fehler für `tasks/get`zurückgeben“, womit `-32602`gemeint ist. Die
Spezifikation definiert keinen Fehler für den Task eines anderen Aufrufers. Dieselbe
`-32602` zurückzugeben, ist die
[Vorgehensweise](../mcp-tasks/README.md#practice-in-this-lab)des Labs, damit ein Aufrufer nicht
erfahren kann, ob der Task eines anderen existiert. Die Spezifikation erlaubt einem Client außerdem, die
Abfrage zu beenden, sobald er `tasks/cancel`aufruft. Wenn Ihnen das Ergebnis wichtig ist, fragen Sie
weiterhin ab: Die Arbeit kann immer noch mit folgendem Status enden: `completed`.

### Fehlerablauf: Benachrichtige mich, wenn sich der Katalog ändert

Quelle:
[subscriptions-catalog-changes.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/subscriptions-catalog-changes.json),
aufgezeichnet im [Subscriptions-Lab](../../03-GettingStarted/19-subscriptions/README.md)
über die In-Memory-Streams des offiziellen SDKs, die dieselben Nachrichten wie
stdio übertragen. `A`, `writer`und `B` sind drei Client-Verbindungen zu einem Server und
einem Board. Die Anfrage-IDs stammen vom SDK selbst, und nichts ist maskiert.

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

**Was dies zeigt:** Der neue Listen-Stream erhält eine neue ID und eine neue
Bestätigung, aber nicht die verpasste Änderung. Der Client erfährt von
`Missed during disconnect` nur durch erneutes Lesen des Boards, das von
Revision 0 auf Revision 1 gewechselt hat.

Diese Regeln stammen von der Seite
[Subscriptions](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
:

- [Bestätigung](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#acknowledgment):
  „Der Server **MUSS** folgendes senden: `notifications/subscriptions/acknowledged` als
  erste Nachricht, die die ID des Abonnements in `_meta` unter folgendem Schlüssel trägt:
  `io.modelcontextprotocol/subscriptionId`".
- [Geordnetes Schließen](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#graceful-closure):
  Ein Transport, der ohne das Abschlussergebnis geschlossen wird, „weist auf eine
  unerwartete Verbindungsunterbrechung hin, die der Client **als Anlass für eine erneute** Verbindung betrachten DARF“. Bei stdio „
  MUSS der Client **erneut senden,** um `subscriptions/listen` seine
  Abonnements wiederherzustellen – der Server behält den Abonnementstatus
  nicht über erneute Verbindungen hinweg bei.“

Auf dem neuen Stream wird die verpasste Änderung nicht erneut zugestellt. Durch erneutes Lesen nach
der neuen Bestätigung holt der Client sie daher nach. Das Lab abonniert die
Aktualisierungen einer Ressource. Die Filter `toolsListChanged`, `promptsListChanged`und
`resourcesListChanged` verwenden denselben Listen-Stream, dieselbe Bestätigung und dieselbe
Wiederherstellung, aber dieser Ablauf nutzt sie nicht.

### Fehlerablauf: Informiere mich über den Fortschritt dieser Anfrage

Quelle: [progress-request-status.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/progress-request-status.json),
aufgezeichnet mit den Tools `import_tasks` und `add_task` des Subscriptions-Labs über
dieselben In-Memory-Streams. Verbindung `C` hat den Listen-Stream
`listen-1` bereits geöffnet. Das Relay verwirft zwei Antworten: das `import_tasks` Ergebnis nach
beiden Fortschrittsbenachrichtigungen und die Antwort auf eine mit einem Schlüssel versehene `add_task`. Die
Zeitüberschreitung des SDKs nach einer Sekunde meldet dann `-32001`.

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

**Was dies zeigt:** Der Fortschritt erreichte 2 von 2, aber die Antwort kam nie an. Der
Fortschritt teilte dem Client also mit, dass Arbeit stattfand, nicht aber, wie sie endete. Der Client
erfährt das Ergebnis des Imports durch Lesen und wiederholt den Schreibvorgang als neue Anfrage
(ID 4, nicht 3) mit demselben Operationsschlüssel, den der Server nicht
zweimal anwendet.

Diese Regeln stammen aus der Spezifikation:

- [Changelog, wesentliche Änderung 4](https://modelcontextprotocol.io/specification/2026-07-28/changelog#major-changes):
  „Anfragebezogene Benachrichtigungen wie `notifications/progress` und
  `notifications/message` werden weiterhin auf dem Antwort-Stream der
  Anfrage übertragen, auf die sie sich beziehen, nicht auf dem `subscriptions/listen` Stream“.
- [Changelog, wesentliche Änderung 9](https://modelcontextprotocol.io/specification/2026-07-28/changelog#major-changes):
  „Bei einem unterbrochenen Antwort-Stream geht die laufende Anfrage verloren; Clients **MÜSSEN**
  sie als neue Anfrage mit einer neuen Anfrage-ID erneut stellen“.
- [Fortschritt](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/progress#implementation-notes):
  „Fortschrittsbenachrichtigungen **MÜSSEN** nach dem Abschluss aufhören“.
- [Abbruch](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/cancellation#transport-specific-cancellation):
  Bei stdio: „Der Client **MUSS** eine `notifications/cancelled`
  Benachrichtigung senden, die auf die Anfrage-ID verweist.“ Bei Streamable HTTP: „Das Schließen des
  SSE-Antwort-Streams ist das Abbruchsignal.“

Auf diesen In-Memory-Streams teilen sich, wie bei stdio, die Listen-Aktualisierung und der Fortschritt
einen Kanal; `subscriptionId` und `progressToken` halten sie auseinander. Bei
Streamable HTTP würde der Fortschritt über den eigenen SSE-Antwort-Stream des `tools/call` POSTs
übertragen. `-32001` ist der Zeitüberschreitungscode des Python SDKs, kein Fehler der Spezifikation:
Das Changelog überlässt `-32000` bis `-32019` der Implementierung. Das
`operation_key` Argument ist eine technische Vorgehensweise des Labs, keine Protokollfunktion;
siehe [Zuverlässigkeits-Sidecars](../../08-BestPractices/reliability-sidecars/README.md).

## Kafka oder Pulsar hinter einem Tool anbinden

Behalten Sie den standardmäßigen MCP-Server als öffentliche Schnittstelle bei und verwenden Sie intern einen Broker-
Consumer. Definieren Sie für Kafka die Autorisierung von Topics/Partitionen,
die Zuständigkeit für Consumer-Gruppen, Offset-Commits und die Behandlung von Duplikaten. Definieren Sie für Pulsar
den Abonnementtyp, Bestätigungen, negative Bestätigungen und die
Richtlinie für erneute Zustellungen. Verwenden Sie kein von einem Modell vorgegebenes Topic oder Abonnement, um
eine Zulassungsliste zu umgehen.

Begrenzen Sie interne Warteschlangen und verwenden Sie Backpressure statt unbegrenzten Speicherverbrauchs.
Geben Sie Fristen und Abbrüche weiter und schließen Sie Consumer bei der
Lebenszyklusbereinigung. Trennen Sie die Empfangsbestätigung von der erfolgreichen Verarbeitung.
Speichern Sie einen sicheren Prüfpunkt erst, nachdem Ihre Anwendungsinvariante erfüllt ist.
Weder MCP noch ein Broker sorgt automatisch dafür, dass ein Seiteneffekt genau einmal ausgeführt wird.

Verwenden Sie für IoT die Ereigniszeit und tolerieren Sie verspätete Messwerte. Setzen Sie bei finanziellen oder operativen
Entscheidungen niedrige Latenz nicht mit Korrektheit gleich; definieren Sie Richtlinien für veraltete Daten und
abweichende Reihenfolgen. Trennen Sie bei Analysen Replay-/Backfill-Workloads von
interaktiven Anfragen und schützen Sie gemeinsam genutzte Kontingente.

## Übung und Grenzen der Aussagekraft

Ersetzen Sie den synthetischen Produzenten von Beobachtungen durch einen Broker unter Ihrer Kontrolle und behalten Sie dabei
die begrenzte Tool-Schnittstelle bei. Testen Sie doppelte und nicht in der richtigen Reihenfolge eintreffende Ereignisse, Consumer
Fehler, ein abgelaufener Cursor, Abbruch und eine volle interne Warteschlange. Miss
das Alter der Ereignisse von Ende zu Ende ebenso wie die Anfragelatenz.

Das lokale Beispiel testet die MCP-Grenze; es belegt keine aktive
Kafka/Pulsar-Konnektivität, dauerhafte Wiedergabe, Cloud-Bereitstellung, Durchsatz oder eine
vollständige Ereignisverarbeitungsplattform. Teste dies mit bereitgestellten Brokern.

Die Fehlerabläufe verwenden In-Memory-Transporte und eine simulierte Uhr. Sie zeigen weder
einen echten Netzwerkausfall noch einen Streamable-HTTP-Antwortstream, der mitten im
Ablauf abbricht, noch das C#-Tasks-Lab.

## Überprüfen und zusammenfassen

Ist der Fortschrittsstream eines einzelnen Tool-Aufrufs ein dauerhafter Broker-Abonnement?
Nein. Er gehört zu dieser Anfrage; dauerhafte Wiedergabe und Prüfpunkte sind separate
Anliegen der Anwendung und des Brokers. Das lokale Beispiel verarbeitet einen begrenzten
synthetischen Stapel, keine Live-Ereignisse.

Ein Server hat dein `tasks/cancel` bestätigt. Ist die Arbeit beendet? Nicht
unbedingt. Der Abbruch erfolgt kooperativ; frage also weiter ab, wenn das Ergebnis
wichtig ist. Und wenn dein Listen-Stream abbricht, höre erneut zu und lies die Daten erneut ein: Der neue
Stream gibt nicht wieder, was du verpasst hast.

## Wie geht es weiter

**Zurück:** [Websuche](../web-search-mcp/README.md) ·
**Weiter:** [Echtzeit-Websuche](../mcp-realtimesearch/README.md).


---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->