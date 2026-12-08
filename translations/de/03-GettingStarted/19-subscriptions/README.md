# Abonnements und Änderungsereignisse

Diese Lektion bezieht sich auf [die MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Erfahre von Änderungen, statt sie ständig abzufragen. Ein Client öffnet einen
`subscriptions/listen`-Stream, gibt an, welche Änderungen ihn interessieren, und ruft
Daten nur dann erneut ab, wenn der Server eine Änderung meldet. Du erfährst auch, was zu tun ist, wenn der
Stream endet, denn verpasste Ereignisse werden niemals erneut gesendet.

Stell dir ein Abonnement wie eine Zustellbenachrichtigung vor. Du kontrollierst nicht ständig
deine Haustür. Du wartest auf die Nachricht und holst dann das Paket ab. Wenn dein
Telefon ausgeschaltet war, prüfst du die Haustür einmal, sobald es wieder eingeschaltet ist.

## Lernziele

- Einen `subscriptions/listen`-Stream mit einem Benachrichtigungsfilter öffnen.
- Den bestätigten Filter und die Abonnement-ID überprüfen.
- Eine Ressource erneut abrufen, wenn ein `ResourceUpdated`-Ereignis eintrifft, und verstehen, warum
  das SDK zuerst die zwischengespeicherte Kopie entfernt.
- Einen ordnungsgemäßen Abschluss von einem abgebrochenen Stream unterscheiden.
- Nach dem Ende eines Streams erneut lauschen und Daten erneut abrufen.
- Den Listen-Stream von einem separaten Aufruf unterscheiden, der den Fortschritt meldet,
  indem ein aufgezeichneter Wire-Trace verwendet wird.
- Einen Schreibvorgang, dessen Antwort verloren ging, erneut versuchen, ohne ihn doppelt anzuwenden, mithilfe eines
  Operationsschlüssels auf Anwendungsebene.

## Voraussetzungen

Schließe [die Client-Lektion](../02-client/README.md) und
[zustandslose Anfragen](../17-stateless-core/README.md) ab. Das
[Caching-Lab](../../04-PracticalImplementation/caching/README.md) erklärt
`ttlMs` und `cache_mode`, die in dieser Lektion verwendet werden.

| Sprache | Laufzeitumgebung | Festgelegte SDK-Version | Anweisungen |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python-Lösung](solution/python/README.md) |

Cloud-Ressourcen oder Modellanmeldedaten sind nicht erforderlich. Das Lab verwendet ausschließlich
den stdio-Transport. TypeScript- und C#-Versionen sind hier nicht implementiert; ihre
Abwesenheit ist kein Beleg für eine Einschränkung des SDK.

## Funktionsweise eines Abonnements

```mermaid
sequenceDiagram
    participant C as Client
    participant S as Server
    C->>S: subscriptions/listen (id: listen-1, resourceSubscriptions: [board://tasks])
    S-->>C: notifications/subscriptions/acknowledged (subscriptionId: listen-1)
    C->>S: tools/call add_task
    S-->>C: notifications/resources/updated (subscriptionId: listen-1)
    S-->>C: tools/call result
    C->>S: resources/read board://tasks
    S-->>C: fresh board
    Note over S: Server shuts down or drains
    S-->>C: subscriptions/listen result (resultType: complete)
```

Der Client wählt mit diesen Filterfeldern die gewünschten Ereignisse aus. Alle sind
optional; wenn du eines weglässt, erhältst du das entsprechende Ereignis nicht.

| Filterfeld | Ereignis, das der Client erhält |
| --- | --- |
| `toolsListChanged` | `notifications/tools/list_changed` |
| `promptsListChanged` | `notifications/prompts/list_changed` |
| `resourcesListChanged` | `notifications/resources/list_changed` |
| `resourceSubscriptions` | `notifications/resources/updated` für die aufgeführten URIs |

Die [Spezifikation für Abonnements](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
legt folgende Regeln fest:

- Der Server **darf keine** Ereignisbenachrichtigung senden, die der Client nicht angefordert hat.
- Der Server **muss** zuerst `notifications/subscriptions/acknowledged` senden.
  Der Filter darin ist die Teilmenge, deren Einhaltung der Server zugesagt hat. Der Client **sollte**
  sie mit seiner Anfrage vergleichen.
- Jede Nachricht im Stream enthält
  `io.modelcontextprotocol/subscriptionId` in `_meta`. Sein Wert ist die
  JSON-RPC-ID der Anfrage `subscriptions/listen`. Bei stdio müssen Clients
  sie **verwenden**, um Benachrichtigungen ihrem Abonnement zuzuordnen.
- Ein Client **darf** mehrere Abonnements gleichzeitig halten.
- Ein Server, der ein Abonnement selbst beendet, **sollte** auf die ursprüngliche
  Anfrage `subscriptions/listen` mit einem Ergebnis `complete` antworten. Das ist ein ordnungsgemäßer
  Abschluss.
- Bei stdio muss der Client nach einer erneuten Verbindung
  `subscriptions/listen` erneut senden. Der Server speichert keinen Abonnementstatus.

## Das Lab ausführen

Folge der [README-Datei zur Python-Lösung](solution/python/README.md). Der Client
startet den Server als Unterprozess und führt dann Folgendes aus:

1. Liest das leere Board.
2. Lauscht auf Aktualisierungen von `board://tasks`.
3. Fügt eine Aufgabe hinzu, wartet auf das Ereignis und liest das Board erneut.
4. Ruft `import_tasks` mit einem Fortschritts-Callback auf, während der Listen-Stream geöffnet bleibt.
   Der Fortschritt wird mit dem Aufruf gemeldet; ein Änderungsereignis trifft im
   Listen-Stream ein.
5. Ruft `drain_subscriptions` auf, wodurch der Server alle geöffneten
   Streams ordnungsgemäß schließt, wie es etwa während einer Bereitstellung passieren könnte.
6. Fügt eine weitere Aufgabe hinzu, während niemand lauscht.
7. Lauscht erneut und liest dann das Board zweimal: einmal aus dem Cache und einmal
   mit `cache_mode="refresh"`.

Erwartete Ausgabe mit zusammengefassten Leerzeichen. Der Wert `revision` eines Boards ist seine Anzahl an
Aufgaben:

```json
{
  "initial_board": {"revision": 0, "tasks": []},
  "first_listen": {
    "subscription_id": "listen-1",
    "honored": {"resourceSubscriptions": ["board://tasks"]}
  },
  "event": {"type": "ResourceUpdated", "uri": "board://tasks"},
  "board_after_event": {"revision": 1, "tasks": ["Draft the lesson"]},
  "import_progress": [[1.0, 2.0], [2.0, 2.0]],
  "import_event": {"type": "ResourceUpdated", "uri": "board://tasks"},
  "board_after_import": 3,
  "events_after_close": [],
  "first_stream_end": "graceful",
  "second_listen": {"subscription_id": "listen-2"},
  "cached_board_revision": 3,
  "refetched_board": {
    "revision": 4,
    "tasks": ["Draft the lesson", "Edit", "Publish", "Review the lesson"]
  }
}
```

| Ausgabe | Aussage |
| --- | --- |
| `honored` | Der Server hat den gesamten Filter akzeptiert. Vergleiche ihn mit deiner Anfrage. |
| `board_after_event` | `ttlMs` des Boards beträgt 60 Sekunden, trotzdem lieferte der Lesevorgang aktuelle Daten. Das SDK entfernte das zwischengespeicherte Board, bevor es dir das Ereignis übergab. |
| `import_progress` | `[done, total]`-Paare von `notifications/progress`. Sie gehören zum Aufruf `import_tasks`, nicht zum Abonnement. |
| `import_event` | Der Stapelverarbeitungsvorgang erzeugte ein Änderungsereignis im Listen-Stream. |
| `first_stream_end` | Die Schleife endete ohne Fehler, also hat der Server den Stream absichtlich geschlossen. |
| `cached_board_revision` | Die vierte Aufgabe wurde hinzugefügt, während niemand lauschte. Es traf kein Ereignis ein, daher enthält der Cache weiterhin Revision 3. |
| `refetched_board` | Wenn du nach dem erneuten Lauschen Daten erneut abrufst, erhältst du die verpasste Änderung. |

## Den Listen-Stream vom Aufruf-Stream unterscheiden

Ein Abonnement und ein Aufruf, der den Fortschritt meldet, sind separate Anfragen, und jede
hat ihre eigenen Nachrichten. Verwechsle sie nicht:

| Was du wissen möchtest | Anfrage mit | Nachrichten enthalten |
| --- | --- | --- |
| „Sag mir, wenn sich das Board ändert“ | `subscriptions/listen` | `_meta["io.modelcontextprotocol/subscriptionId"]`, gleich der ID der Listen-Anfrage |
| „Sag mir, wie dieser Anfragevorgang läuft“ | Eine beliebige Anfrage mit `_meta.progressToken` | `params.progressToken`, gleich dem Token, das diese Anfrage gesendet hat |

Zeichne den tatsächlichen Datenverkehr auf, um den Unterschied zu sehen. `--record` startet den Server hinter
[`wire_recorder.py`](../../../../03-GettingStarted/19-subscriptions/solution/python/wire_recorder.py), einem stdio-Proxy, der
pro Nachricht ein JSON-Objekt schreibt:

```powershell
python -W error client.py --record trace.jsonl
python -W error wire_recorder.py --check trace.jsonl
```

Dieser Auszug aus einer aufgezeichneten Ausführung zeigt die beiden Streams, die über eine stdio-Verbindung ineinandergreifen,
zusammengefasst auf eine Zeile pro Nachricht:

```text
client  id=listen-1  subscriptions/listen                      resourceSubscriptions=[board://tasks]
server               notifications/subscriptions/acknowledged  subscriptionId=listen-1
client  id=3         tools/call add_task
server               notifications/resources/updated           subscriptionId=listen-1
server  id=3         result
client  id=6         tools/call import_tasks                   progressToken=6
server               notifications/progress (1 of 2)           progressToken=6
server               notifications/progress (2 of 2)           progressToken=6
server               notifications/resources/updated           subscriptionId=listen-1
server  id=6         result
```

Die Prüfroutine lässt den Trace fehlschlagen, wenn bei einer anderen Anfrage als `server/discover` die
Protokollversion `2026-07-28` fehlt, die Bestätigung keine Abonnement-ID enthält, eine
Aktualisierung nicht der Listen-Anfrage zugeordnet ist, der Aufruf zur Fortschrittsmeldung
dieselbe ID wie der Listen-Aufruf verwendet, der Fortschritt eine Abonnement-ID enthält oder der
Aufruf nie ein Ergebnis zurückgibt. Die letzte Zeile eines vollständigen Traces ist oft ein Fehler
für die offene Anfrage `listen-2`, `-32000 Connection closed`: Der Client hat
die Verbindung geschlossen, ohne zuvor diesen Listen-Aufruf zu beenden.

Der Recorder funktioniert mit jeder Sprache. Setze ihn vor den Serverbefehl,
den dein Client startet:

```powershell
python wire_recorder.py --out trace.jsonl -- <your server command>
```

## Einen verlorenen Schreibvorgang wiederholen, ohne ihn zu duplizieren

Die Transporte vom 2026-07-28 setzen eine verlorene Antwort nicht fort. Wenn eine Antwort nie
eintrifft, kann der Client die Anfrage nur erneut senden, und ein Wiederholungsversuch ist eine **neue
Anfrage mit einer neuen JSON-RPC-ID**. Das Protokoll kann dem Client nicht mitteilen, ob
der erste Versuch bereits ausgeführt wurde. Bei einem Lesevorgang ist das harmlos. Bei einem Schreibvorgang kann
die Änderung zweimal angewendet werden.

`add_task` akzeptiert optional ein `operation_key` mit 8 bis 128 Zeichen. Der
Client erstellt für jede beabsichtigte Änderung einen Schlüssel und sendet bei
jedem Wiederholungsversuch derselben Änderung denselben Schlüssel. Der Server speichert das Ergebnis für jeden Schlüssel. Eine
Wiederholung gibt `Already applied: <original message>` zurück und schreibt oder
veröffentlicht nicht erneut.

Die Tests simulieren eine verlorene Antwort: Das aufzeichnende Relay verwirft die erste
Antwort auf `add_task`, sodass beim Client nach einer Sekunde ein Timeout mit
`MCPError(-32001, "Request 'tools/call' timed out")` eintritt und das SDK
`notifications/cancelled` sendet. Der Schreibvorgang wurde bereits ausgeführt. Der Client versucht es dann erneut:

| Wiederholungsversuch | Board danach | Aktualisierungen auf der Leitung | Antwort auf den Wiederholungsversuch |
| --- | --- | --- | --- |
| Mit `operation_key` | `["Ship"]` | 1 | `Already applied: Added task 1: Ship` |
| Ohne Schlüssel | `["Ship", "Ship"]` | 2 | `Added task 2: Ship` |

> [!NOTE]
> Das Python-SDK führt identische Ereignisse zusammen, die du noch nicht gelesen hast. Deshalb
> lieferte der Listen-Stream in **beiden** Durchläufen ein Ereignis, obwohl der Server ohne Schlüssel zwei
> gesendet hat. Betrachte ein Ereignis als Hinweis, Daten erneut abzurufen, nicht als Änderungsprotokoll.
> Zähle Änderungen anhand der Daten oder des Datenverkehrs auf der Leitung, niemals anhand der gelieferten Ereignisse.

Dies sind bewährte Vorgehensweisen der Entwicklung, keine Protokollregeln:

- Wiederhole Anfragen nach Timeouts und Verbindungsabbrüchen mit demselben Schlüssel. Wiederhole Authentifizierungs- oder
  Autorisierungsfehler nicht stillschweigend. Ein Tool-Ergebnis mit
  `isError: true` bedeutet, dass der Aufruf ausgeführt wurde; wiederhole ihn nicht blind.
- Eine Abbruchanforderung ist keine Garantie. Der Server könnte den Schreibvorgang abschließen,
  bevor er `notifications/cancelled` empfängt.
- Dieses Board hat einen einzelnen Benutzer, daher gelten die Schlüssel für das gesamte Board. Ein echter Dienst ordnet
  Schlüssel dem Aufrufer und dem Tool zu, lässt sie nach einer Aufbewahrungsfrist ablaufen und
  speichert jeden Schlüssel in derselben Transaktion wie den Schreibvorgang.

## Alle Arten beenden, wie ein Stream enden kann, behandeln

Ereignisse werden nie erneut gesendet, daher führt jedes Ende zur gleichen Wiederherstellung: erneut lauschen
und anschließend alles erneut abrufen, wovon du abhängig bist, wobei eine zwischengespeicherte Kopie umgangen wird. Der
Unterschied besteht nur darin, wie du erfährst, dass der Stream beendet wurde.

| Wie er endet | Verhalten des Python-SDK | Deine Aufgabe |
| --- | --- | --- |
| Ordnungsgemäßer Abschluss: Der Server sendet ein Ergebnis `complete` | Die `async for`-Schleife endet normal | Höre wieder zu, sobald du bereit bist, und rufe die Daten anschließend erneut ab |
| Abgebrochener Stream: Die Verbindung schlägt fehl, ohne ein Ergebnis zu liefern | Die Schleife löst `SubscriptionLost` aus | Stelle bei Bedarf die Verbindung wieder her, höre erneut zu und rufe die Daten anschließend erneut ab |
| Dein Code verlässt den `async with`-Block | Das SDK bricht die Anfrage `subscriptions/listen` ab | Nichts, es sei denn, du benötigst weiterhin Ereignisse |
| Mehr als 1.024 ungelesene Ereignisse | Das SDK beendet den Stream als verloren und löst `SubscriptionLost` aus | Lies Ereignisse zeitnah; höre erneut zu und rufe die Daten erneut ab |

Rufe `listen()` nicht wiederholt auf einem getrennten Client auf. Der
[Test für eine unterbrochene Verbindung](../../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) demonstriert
die Wiederherstellungssequenz:

1. Beobachte `SubscriptionLost`, wenn die Transportausgabe des Servers geschlossen wird, ohne
   ein abschließendes Ergebnis `subscriptions/listen` zu liefern.
2. Verlasse die alten Abonnement- und Client-Kontexte, damit ihre Aufgaben bereinigt werden.
3. Öffne einen **neuen Transport und Client**. Ein gemeinsam genutzter Antwort-Cache kann weiterhin
   ein aktuell wirkendes, aber veraltetes Board enthalten; die erneute Verbindung macht es nicht aktuell.
4. Sende `subscriptions/listen` erneut und überprüfe die neue Bestätigung und den Filter.
5. Lies das Board mit `cache_mode="refresh"`, um verpasste Änderungen abzugleichen.
6. Behandle nachfolgende Ereignisse wie gewohnt. Das SDK entfernt den passenden Eintrag, bevor
   es dir jedes Ereignis übergibt, sodass diese Lesevorgänge `refresh` nicht benötigen.

Der Test hält das Board im Speicher, während die Verbindung ersetzt wird. Er schließt
einen Memory-Stream-Transport des SDK, um EOF auszulösen, statt
`SubscriptionLost` einzuschleusen oder das Tool zum ordnungsgemäßen Beenden beim ersten Stream aufzurufen.
Anschließend nimmt er eine Änderung vor, während die Verbindung getrennt ist, weist nach, dass kein verpasstes Ereignis
erneut gesendet wird, und empfängt nach der Wiederherstellung eine neue Aktualisierung. Dies ist ein deterministischer
Test für Transportverlust, kein Test für einen TCP-Fehler oder den Neustart eines Unterprozesses.

Eine Wiederherstellungsschleife für den Produktionseinsatz sollte die Trennung melden, eine begrenzte
Wartezeit mit Zufallsabweichung verwenden und Abbruchanforderungen beachten. Authentifizierungs- oder
Autorisierungsfehler nicht stillschweigend erneut versuchen. Überprüfe den Autorisierungskontext erneut, bevor du
einen gemeinsam genutzten Cache wiederverwendest; [die Cache-Aufteilung](../../04-PracticalImplementation/caching/README.md#share-a-cache-store-safely)
gilt auch nach einer erneuten Verbindung.

> [!TIP]
> Rufe die Daten *nachdem* der neue Stream bestätigt wurde erneut ab, nicht vorher. Eine Änderung,
> die zwischen dem erneuten Abruf und der Bestätigung vorgenommen wird, würde sonst verpasst.

## Den Server verstehen

[`server.py`](../../../../03-GettingStarted/19-subscriptions/solution/python/server.py) verwendet das Low-Level-`Server`, damit es
einen Verweis auf seinen Listen-Handler behalten kann:

- `InMemorySubscriptionBus` überträgt Ereignisse innerhalb eines Prozesses. `add_task`
  veröffentlicht darauf `ResourceUpdated(uri="board://tasks")`, nachdem das
  Board geändert wurde.
- `ListenHandler(bus)` stellt `subscriptions/listen` bereit. Es sendet die
  Bestätigung, filtert Ereignisse pro Stream und versieht jeden Frame mit der
  Abonnement-ID. `drain_subscriptions` ruft dessen Methode `close()` auf, die
  den ordnungsgemäßen Abschluss aller Streams einleitet und nicht wartet, bis sie beendet sind.
- Das Board-Ergebnis hat `ttlMs: 60000`. Zugestellte Aktualisierungsereignisse entfernen die Kopie des Clients
  vor Ablauf aus dem Cache, verpasste Ereignisse können das jedoch nicht. Nach erneutem Lauschen aktualisieren.

`MCPServer` erstellt für dich einen Bus und Handler. Veröffentliche von einem Tool aus mit
`await ctx.notify_resource_updated(uri)` oder
`await ctx.notify_tools_changed()`. Übergib `subscriptions=False`, um
`subscriptions/listen` auszuschalten.

Board und Bus befinden sich im Arbeitsspeicher: Ein Neustart des Beispiel-Unterprozesses löscht dessen
Aufgaben. Verwende persistenten Anwendungsspeicher, wenn du den Zustand nach einem
Serverneustart wiederherstellen musst; allein durch erneutes Verbinden werden Daten nicht dauerhaft gespeichert.

Ein Bus im Arbeitsspeicher erreicht nur Clients, die mit demselben Prozess verbunden sind. Wenn du
mehrere Replikate hinter einem Load Balancer ausführst, übergib `MCPServer` oder
`ListenHandler` einen `SubscriptionBus`, der von einem gemeinsam genutzten Publish-Subscribe-
Dienst unterstützt wird, damit jedes Replikat jedes Ereignis erhält.

## Verhalten überprüfen

Führe unter [`solution/python`](solution/python/README.md) die 14 Tests in
`test_subscriptions.py` aus. Sie verwenden echte SDK-Clients und überprüfen Folgendes:

- Die Bestätigung enthält eine Abonnement-ID und den angeforderten Filter.
- Ein Aktualisierungsereignis entfernt das zwischengespeicherte Board, sodass der nächste Lesezugriff den Server erreicht.
- Ohne Abonnement bleibt das zwischengespeicherte Board veraltet, bis seine TTL abläuft
  oder du es aktualisierst.
- Ein Ereignis erreicht nur Streams, deren Filter darauf zutrifft.
- Ein ordnungsgemäßes Schließen beendet die Schleife ohne Fehler; ein zweiter Listen-Aufruf erhält eine neue
  ID, und ein erneutes Abrufen liefert die verpasste Änderung zurück.
- Ein EOF beim Transport löst `SubscriptionLost` aus. Ein neuer Client und Transport
  lauschen erneut mit einer neuen ID, aktualisieren das weiterhin zwischengespeicherte Board, erhalten keine Wiedergabe
  verpasster Ereignisse und empfangen nachfolgende Aktualisierungen wie gewohnt.
- Fortschrittsmeldungen von `import_tasks` enthalten das Fortschrittstoken des Aufrufs und keine
  Abonnement-ID, während sein Änderungsereignis im Listen-Stream eintrifft.
- Bei einem Wiederholungsversuch nach einer verlorenen Antwort wird eine neue JSON-RPC-ID verwendet. Mit einem Operationsschlüssel
  enthält das Board eine Aufgabe und die Verbindung eine Aktualisierung. Ohne Schlüssel enthält das
  Board zwei Aufgaben und die Verbindung zwei Aktualisierungen.
- Der Trace-Prüfer weist eine nicht zugeordnete Aktualisierung, Fortschrittsmeldungen mit einer
  Abonnement-ID und eine Anfrage, die `2025-11-25` deklariert, zurück.
- `add_task` weist einen leeren Titel und einen Operationsschlüssel zurück, der kürzer als acht
  Zeichen ist; `import_tasks` weist einen leeren Stapel zurück.
- Der dokumentierte Client gibt die zuvor gezeigte Ausgabe aus, und sein aufgezeichneter
  stdio-Trace besteht die Prüfung.

## Was dadurch ersetzt wird

`subscriptions/listen` ersetzt `resources/subscribe`,
`resources/unsubscribe` und den eigenständigen HTTP-GET-Ereignisstream. Über HTTP
erhält jede Listen-Anfrage ihren eigenen Antwortstream, und der Client bricht sie durch
Schließen ab. Bei einer Verbindung, die eine ältere Protokollversion ausgehandelt hat, löst das
Python-SDK `ListenNotSupportedError` aus und verweist auf die ältere
API `subscribe_resource()`. Siehe das
[Änderungsprotokoll vom 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
und [Was sich am 2026-07-28 geändert hat](../../01-CoreConcepts/mcp-2026-07-28.md).

## Herkunft des Quellcodes

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/server/subscriptions.py`,
  `src/mcp/client/subscriptions.py`, `src/mcp/client/client.py` und
  `src/mcp/server/mcpserver/context.py`.
- Die Fixture für den Transportverlust verwendet
  `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/shared/memory.py`.
- [Spezifikation für Abonnements](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions).

Zurück zum [Lernpfad des Moduls](../README.md#your-learning-path).


---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->