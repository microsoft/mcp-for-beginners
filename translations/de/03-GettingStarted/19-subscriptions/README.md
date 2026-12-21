# Abonnements und Änderungsereignisse

Diese Lektion richtet sich nach [der MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Lerne, Änderungen mitzubekommen, statt sie ständig abzufragen. Ein Client öffnet einen
`subscriptions/listen` Datenstrom, gibt an, welche Änderungen ihn interessieren, und ruft
Daten nur dann erneut ab, wenn der Server eine Änderung meldet. Außerdem lernst du, was zu tun ist, wenn der
Datenstrom endet, denn verpasste Ereignisse werden nie erneut gesendet.

Stell dir ein Abonnement wie eine Zustellbenachrichtigung vor. Du kontrollierst nicht ständig
deine Haustür. Du wartest auf die Nachricht und holst dann das Paket ab. Wenn dein
Telefon ausgeschaltet war, prüfst du die Haustür einmal, sobald es wieder eingeschaltet ist.

## Lernziele

- Einen `subscriptions/listen` Datenstrom mit einem Benachrichtigungsfilter öffnen.
- Den bestätigten Filter und die Abonnement-ID prüfen.
- Eine Ressource erneut abrufen, wenn ein `ResourceUpdated` Ereignis eintrifft, und verstehen, warum
  das SDK zuerst die zwischengespeicherte Kopie entfernt.
- Ein ordnungsgemäßes Schließen von einem abgebrochenen Datenstrom unterscheiden.
- Erneut lauschen und nach dem Ende eines Datenstroms Daten erneut abrufen.
- Den Lauschdatenstrom von einem separaten Aufruf unterscheiden, der Fortschritt meldet,
  anhand eines aufgezeichneten Netzwerkprotokolls.
- Einen Schreibvorgang, dessen Antwort verloren ging, erneut versuchen, ohne ihn doppelt auszuführen, und dabei einen
  anwendungsseitigen Operationsschlüssel verwenden.

## Voraussetzungen

Schließe [die Client-Lektion](../02-client/README.md) und
[zustandslose Anfragen](../17-stateless-core/README.md)ab. Das
[Caching-Lab](../../04-PracticalImplementation/caching/README.md) erklärt
`ttlMs` und `cache_mode`, was in dieser Lektion verwendet wird.

| Sprache | Laufzeitumgebung | SDK-Version | Anleitungen |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python-Lösung](solution/python/README.md) |

Es sind keine Cloud-Ressourcen oder Modellanmeldedaten erforderlich. Das Lab verwendet ausschließlich den
stdio-Transport. TypeScript- und C-# Versionen sind hier nicht implementiert; ihr
Fehlen ist kein Beleg für eine Einschränkung des SDK.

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

Der Client wählt mit diesen Filterfeldern die gewünschten Ereignisse aus. Alle Felder sind
optional; lässt du eines weg, erhältst du das entsprechende Ereignis nicht.

| Filterfeld | Ereignis, das der Client empfängt |
| --- | --- |
| `toolsListChanged` | `notifications/tools/list_changed` |
| `promptsListChanged` | `notifications/prompts/list_changed` |
| `resourcesListChanged` | `notifications/resources/list_changed` |
| `resourceSubscriptions` | `notifications/resources/updated` für die angegebenen URIs |

Die [Abonnementspezifikation](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
legt folgende Regeln fest:

- Der Server **darf keine** Benachrichtigungstypen senden, die der Client nicht angefordert hat.
- Der Server **muss** zuerst `notifications/subscriptions/acknowledged` senden.
  Der Filter enthält die Teilmenge, deren Berücksichtigung der Server zugesagt hat. Der Client **sollte**
  ihn mit seiner Anfrage vergleichen.
- Jede Nachricht im Datenstrom enthält
  `io.modelcontextprotocol/subscriptionId` in `_meta`. Sein Wert ist die
  JSON-RPC-ID der `subscriptions/listen` Anfrage. Bei stdio müssen Clients
  **sie** verwenden, um Benachrichtigungen ihrem Abonnement zuzuordnen.
- Ein Client **kann** mehrere Abonnements gleichzeitig halten.
- Ein Server, der ein Abonnement selbst beendet, **sollte** die ursprüngliche Anfrage mit einem
  `subscriptions/listen` Ergebnis beantworten. Das ist ein ordnungsgemäßes `complete` Schließen.
  der Verbindung.
- Bei stdio muss der Client nach einer erneuten Verbindung **das Abonnement** erneut senden. Der Server speichert keinen Abonnementstatus.
  `subscriptions/listen` erneut senden. Der Server speichert keinen Abonnementstatus.

## Lab durchführen

Folge der [README-Datei zur Python-Lösung](solution/python/README.md). Der Client
startet den Server als Unterprozess und führt dann folgende Schritte aus:

1. Liest das leere Spielbrett.
2. Lauscht auf Aktualisierungen von `board://tasks`.
3. Fügt eine Aufgabe hinzu, wartet auf das Ereignis und liest das Spielbrett erneut.
4. Ruft `import_tasks` mit einem Fortschritts-Callback auf, während der Lauschdatenstrom
   geöffnet bleibt. Der Fortschritt kommt mit dem Aufruf; ein Änderungsereignis kommt auf dem
   Lauschdatenstrom an.
5. Ruft `drain_subscriptions`auf, wodurch der Server alle
   offenen Datenströme ordnungsgemäß schließt, etwa bei einer Bereitstellung.
6. Fügt eine weitere Aufgabe hinzu, während niemand lauscht.
7. Lauscht erneut und liest dann das Spielbrett zweimal: einmal aus dem Cache und einmal
   mit `cache_mode="refresh"`.

Erwartete Ausgabe, mit zusammengefasstem Leerraum. Der Wert `revision` eines Spielbretts entspricht seiner Anzahl an Aufgaben:
Anzahl der Aufgaben:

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

| Ausgabe | Was sie zeigt |
| --- | --- |
| `honored` | Der Server hat dem gesamten Filter zugestimmt. Vergleiche ihn mit deiner Anfrage. |
| `board_after_event` | Der Wert `ttlMs` des Spielbretts beträgt 60 Sekunden, dennoch lieferte der Lesezugriff aktuelle Daten. Das SDK entfernte das zwischengespeicherte Spielbrett, bevor es dir das Ereignis übergab. |
| `import_progress` | `[done, total]` gehören zu `notifications/progress`. Sie gehören zum `import_tasks` Aufruf, nicht zum Abonnement. |
| `import_event` | Der Stapelaufruf erzeugte ein Änderungsereignis im Lauschdatenstrom. |
| `first_stream_end` | Die Schleife endete ohne Fehler, also hat der Server den Datenstrom absichtlich geschlossen. |
| `cached_board_revision` | Die vierte Aufgabe wurde hinzugefügt, während niemand lauschte. Es traf kein Ereignis ein, daher enthält der Cache weiterhin Version 3. |
| `refetched_board` | Wenn du nach dem erneuten Lauschen Daten erneut abrufst, erhältst du die verpasste Änderung. |

## Lauschdatenstrom und Aufrufdatenstrom unterscheiden

Ein Abonnement und ein Aufruf mit Fortschrittsmeldungen sind separate Anfragen, und jede
hat ihre eigenen Nachrichten. Verwechsle sie nicht:

| Du möchtest wissen | Anfrage mit | Nachrichten enthalten |
| --- | --- | --- |
| „Informiere mich, wenn sich das Spielbrett ändert“ | `subscriptions/listen` | `_meta["io.modelcontextprotocol/subscriptionId"]`, gleich der ID der Lausch-Anfrage |
| „Informiere mich über den Fortschritt dieser Anfrage“ | Eine beliebige Anfrage mit `_meta.progressToken` | `params.progressToken`, gleich dem Token, das diese Anfrage gesendet hat |

Zeichne den tatsächlichen Datenverkehr auf, um ihn zu sehen. `--record` führt den Server hinter
[`wire_recorder.py`](../../../../03-GettingStarted/19-subscriptions/solution/python/wire_recorder.py)aus, einem stdio-Proxy, der
pro Nachricht ein JSON-Objekt schreibt:

```powershell
python -W error client.py --record trace.jsonl
python -W error wire_recorder.py --check trace.jsonl
```

Dieser Ausschnitt aus einem aufgezeichneten Lauf zeigt die beiden Datenströme, die über eine einzelne
stdio-Verbindung ineinandergreifen, zusammengefasst auf eine Zeile pro Nachricht:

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

Der Prüfer weist die Aufzeichnung zurück, wenn einer anderen Anfrage als `server/discover` die
Protokollversion fehlt `2026-07-28`, wenn die Bestätigung keine Abonnement-ID enthält, wenn
ein Update nicht der Lausch-Anfrage zugeordnet ist, wenn der Aufruf mit Fortschrittsmeldungen
dieselbe ID wie die Lausch-Anfrage wiederverwendet, wenn der Fortschritt eine Abonnement-ID enthält oder wenn der
Aufruf kein Ergebnis zurückgibt. Die letzte Zeile einer vollständigen Aufzeichnung ist oft ein Fehler für die noch offene
Anfrage `listen-2` : Der Client hat `-32000 Connection closed`die Verbindung geschlossen,
ohne zuvor diesen Lauschvorgang zu beenden.

Der Recorder funktioniert mit jeder Sprache. Schalte ihn vor den Serverbefehl,
den dein Client startet:

```powershell
python wire_recorder.py --out trace.jsonl -- <your server command>
```

## Einen verlorenen Schreibvorgang wiederholen, ohne ihn zu duplizieren

Die Transporte vom 2026-07-28 setzen eine verlorene Antwort nicht fort. Wenn keine Antwort
eintrifft, kann der Client die Anfrage nur erneut senden, und ein Wiederholungsversuch ist eine **neue
Anfrage mit einer neuen JSON-RPC-ID**. Das Protokoll kann dem Client nicht mitteilen, ob
der erste Versuch bereits ausgeführt wurde. Bei einem Lesezugriff ist das harmlos. Bei einem Schreibvorgang kann
die Änderung zweimal angewendet werden.

`add_task` akzeptiert optional einen `operation_key` Wert mit 8 bis 128 Zeichen. Der
Client erstellt für jede beabsichtigte Änderung einen Schlüssel und sendet bei
jedem Wiederholungsversuch für diese Änderung denselben Schlüssel. Der Server speichert das Ergebnis für jeden Schlüssel. Eine
Wiederholung gibt `Already applied: <original message>` zurück und schreibt oder
veröffentlicht nicht erneut.

Die Tests simulieren eine verlorene Antwort: Das Aufzeichnungs-Relay verwirft die erste
`add_task` Antwort, sodass der Client nach einer Sekunde mit
`MCPError(-32001, "Request 'tools/call' timed out")`eine Zeitüberschreitung erhält und das SDK
`notifications/cancelled`sendet. Der Schreibvorgang wurde bereits ausgeführt. Anschließend wiederholt der Client ihn:

| Wiederholungsversuch | Spielbrett danach | Updates auf dem Transport | Antwort auf den Wiederholungsversuch |
| --- | --- | --- | --- |
| Mit `operation_key` | `["Ship"]` | 1 | `Already applied: Added task 1: Ship` |
| Ohne Schlüssel | `["Ship", "Ship"]` | 2 | `Added task 2: Ship` |

> [!NOTE]
> Das Python-SDK führt identische Ereignisse zusammen, die du noch nicht gelesen hast. Daher
> lieferte der Lauschdatenstrom in **beiden** Durchläufen ein Ereignis, obwohl der Server ohne Schlüssel
> zwei gesendet hat. Betrachte ein Ereignis als Hinweis, Daten erneut abzurufen, nicht als Änderungsprotokoll.
> Ermittle Änderungen anhand der Daten oder des Netzwerkverkehrs, niemals anhand der ausgegebenen Ereignisse.

Dies sind bewährte Vorgehensweisen, keine Protokollregeln:

- Wiederhole Zeitüberschreitungen und Verbindungsabbrüche mit demselben Schlüssel. Wiederhole Authentifizierungs- oder Autorisierungsfehler nicht stillschweigend. Ein Tool-Ergebnis mit
  bedeutet, dass der Aufruf ausgeführt wurde; wiederhole ihn nicht blind.
  `isError: true` bedeutet, dass der Aufruf ausgeführt wurde; wiederhole ihn nicht blind.
- Eine Abbruchanforderung ist keine Garantie. Der Server könnte den Schreibvorgang abschließen,
  bevor er `notifications/cancelled`.
- erhält. Dieses Spielbrett hat einen Benutzer, deshalb gelten seine Schlüssel für das gesamte Spielbrett. Ein realer Dienst bindet
  Schlüssel an den Aufrufer und das Tool, lässt sie nach einer Aufbewahrungsfrist ablaufen und
  speichert jeden Schlüssel zusammen mit dem Schreibvorgang in derselben Transaktion.

## Jede Art von Datenstromende behandeln

Ereignisse werden nie erneut gesendet; daher führt jedes Ende zur gleichen Wiederherstellung: erneut lauschen
und anschließend alles, wovon du abhängst, erneut abrufen und dabei eine zwischengespeicherte Kopie umgehen. Der
Unterschied besteht nur darin, wie du erfährst, dass der Datenstrom beendet wurde.

| Art des Endes | Verhalten des Python-SDK | Deine Aktion |
| --- | --- | --- |
| Ordnungsgemäßes Schließen: Der Server sendet ein `complete` Ergebnis | Die `async for` Schleife endet normal | Lausche erneut, wenn du bereit bist, und rufe die Daten dann erneut ab |
| Abgebrochener Datenstrom: Die Verbindung schlägt ohne Ergebnis fehl | Die Schleife löst eine Ausnahme aus `SubscriptionLost` | Stelle bei Bedarf die Verbindung wieder her, lausche erneut und rufe die Daten dann erneut ab |
| Dein Code verlässt den `async with` Block | Das SDK bricht die `subscriptions/listen` Anfrage ab | Nichts, außer wenn du weiterhin Ereignisse benötigst |
| Mehr als 1.024 ungelesene Ereignisse | Das SDK beendet den Datenstrom als verloren und löst eine Ausnahme aus `SubscriptionLost` | Lies Ereignisse zeitnah; lausche erneut und rufe die Daten erneut ab |

Rufe nicht wiederholt `listen()` bei einem getrennten Client auf. Der
[Test für abgebrochene Verbindungen](../../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) zeigt
die Wiederherstellungssequenz:

1. Erkenne `SubscriptionLost` wenn die Transportausgabe des Servers ohne
   abschließendes `subscriptions/listen` Ergebnis endet.
2. Verlasse die alten Abonnement- und Client-Kontexte, damit ihre Tasks aufgeräumt werden.
3. Öffne einen **neuen Transport und Client**. Ein gemeinsam genutzter Antwort-Cache kann weiterhin ein aktuell wirkendes, aber veraltetes Spielbrett enthalten; eine erneute Verbindung
   macht es nicht aktuell.
4. Sende `subscriptions/listen` erneut und prüfe die neue Bestätigung und den Filter.
5. Lies das Spielbrett mit `cache_mode="refresh"` aus, um verpasste Änderungen abzugleichen.
6. Behandle nachfolgende Ereignisse wie gewohnt. Das SDK entfernt den passenden Eintrag, bevor es
   dir jedes Ereignis übergibt, daher benötigen diese Lesezugriffe kein `refresh`.

Der Test hält das Spielbrett im Speicher, während die Verbindung ersetzt wird. Er schließt
einen SDK-Speicherstream-Transport, um EOF zu erzeugen, statt
`SubscriptionLost` einzuschleusen oder das Tool zum ordnungsgemäßen Beenden des ersten Datenstroms aufzurufen.
Anschließend nimmt er eine Änderung vor, während die Verbindung getrennt ist, weist nach, dass kein verpasstes Ereignis
erneut gesendet wird, und empfängt nach der Wiederherstellung ein neues Update. Dies ist ein deterministischer
Test für Transportverlust, kein Test für einen TCP-Fehler oder den Neustart eines Unterprozesses.

Eine Wiederherstellungsschleife in einer Produktionsumgebung sollte die Verbindungsunterbrechung melden, begrenztes
Backoff mit Jitter anwenden und Abbruchanforderungen beachten. Authentifizierungs- oder Autorisierungsfehler nicht stillschweigend
wiederholen. Prüfe den Autorisierungskontext erneut, bevor du einen gemeinsam genutzten Cache verwendest;
die [Cache-Partitionierung](../../04-PracticalImplementation/caching/README.md#share-a-cache-store-safely)
gilt auch nach einer erneuten Verbindung.

> [!TIP]
> Rufe die Daten erneut ab, *nachdem* der neue Datenstrom bestätigt wurde, nicht davor. Eine Änderung zwischen dem erneuten Abrufen und der Bestätigung würde
> sonst verpasst.

## Den Server verstehen

[`server.py`](../../../../03-GettingStarted/19-subscriptions/solution/python/server.py) verwendet die Low-Level-API `Server` damit er
eine Referenz auf seinen Lausch-Handler behalten kann:

- `InMemorySubscriptionBus` transportiert Ereignisse innerhalb eines Prozesses. `add_task`
  veröffentlicht `ResourceUpdated(uri="board://tasks")` darauf Ereignisse, nachdem das
  Spielbrett geändert wurde.
- `ListenHandler(bus)` stellt `subscriptions/listen`bereit. Er sendet die
  Bestätigung, filtert Ereignisse für jeden Datenstrom und kennzeichnet jeden Frame mit der
  Abonnement-ID. `drain_subscriptions` ruft seine `close()` Methode auf, die
  ein ordnungsgemäßes Schließen aller Datenströme einleitet, ohne auf deren Beendigung zu warten.
- Das Board-Ergebnis enthält `ttlMs: 60000`. Von zugestellten Aktualisierungsereignissen wird die
  Kopie des Clients vor Ablauf der Gültigkeitsdauer entfernt, bei verpassten Ereignissen jedoch nicht. Aktualisieren Sie die Daten nach erneutem Abonnieren.

`MCPServer` erstellt für Sie einen Bus und einen Handler. Veröffentlichen Sie aus einem Tool mit
`await ctx.notify_resource_updated(uri)` oder
`await ctx.notify_tools_changed()`. Übergeben Sie `subscriptions=False` , um
`subscriptions/listen` zu deaktivieren.

Das Board und der Bus befinden sich im Arbeitsspeicher: Beim Neustart des Beispiel-Unterprozesses gehen dessen
Aufgaben verloren. Verwenden Sie persistenten Anwendungsspeicher, wenn Sie den Zustand nach einem
Neustart des Servers wiederherstellen müssen; durch erneutes Verbinden allein werden Daten nicht dauerhaft gespeichert.

Ein In-Memory-Bus erreicht nur Clients, die mit demselben Prozess verbunden sind. Wenn Sie
mehrere Replikate hinter einem Load Balancer ausführen, übergeben Sie `MCPServer` oder
`ListenHandler` einen `SubscriptionBus` gestützt auf einen gemeinsam genutzten Publish-Subscribe-
Dienst, damit jedes Replikat jedes Ereignis empfängt.

## Verhalten überprüfen

Führen Sie von [`solution/python`](solution/python/README.md)aus die 14 Tests in
`test_subscriptions.py`aus. Sie verwenden echte SDK-Clients und überprüfen Folgendes:

- Die Bestätigung enthält eine Abonnement-ID und den angeforderten Filter.
- Ein Aktualisierungsereignis entfernt das Board aus dem Cache, sodass beim nächsten Lesezugriff der Server abgefragt wird.
- Ohne Abonnement bleibt das zwischengespeicherte Board veraltet, bis seine TTL abläuft
  oder Sie die Daten aktualisieren.
- Ein Ereignis erreicht nur Streams, deren Filter darauf zutrifft.
- Ein ordnungsgemäßes Schließen beendet die Schleife ohne Fehler; ein zweiter Listenaufruf erhält eine neue
  ID, und beim erneuten Abruf wird die verpasste Änderung zurückgegeben.
- Ein Transport-EOF führt zu `SubscriptionLost`. Ein neuer Client und Transport abonnieren
  sich mit einer neuen ID erneut, aktualisieren das weiterhin zwischengespeicherte Board, erhalten keine Wiedergabe
  verpasster Ereignisse und empfangen nachfolgende Aktualisierungen wie gewohnt.
- Der Fortschritt von `import_tasks` enthält das Fortschrittstoken des Aufrufs und keine
  Abonnement-ID, während sein Änderungsereignis im Listenstream eintrifft.
- Bei einem erneuten Versuch nach einer verlorenen Antwort wird eine neue JSON-RPC-ID verwendet. Mit einem Operationsschlüssel enthält das
  Board eine Aufgabe und über die Leitung wird eine Aktualisierung übertragen. Ohne Schlüssel enthält das
  Board zwei Aufgaben und über die Leitung werden zwei Aktualisierungen übertragen.
- Der Trace-Prüfer weist ein nicht zugeordnetes Update, Fortschritt mit einer Abonnement-ID und eine Anfrage zurück, die
  deklariert `2025-11-25`.
- `add_task` weist einen leeren Titel und einen Operationsschlüssel mit weniger als acht
  Zeichen zurück; `import_tasks` weist einen leeren Batch zurück.
- Der dokumentierte Client gibt die zuvor gezeigte Ausgabe aus, und sein aufgezeichneter
  stdio-Trace besteht die Prüfung.

## Was dadurch ersetzt wird

`subscriptions/listen` ersetzt `resources/subscribe`,
`resources/unsubscribe`sowie den eigenständigen HTTP-GET-Ereignisstream. Bei HTTP
erhält jede Listenanfrage ihren eigenen Antwortstream, und der Client bricht sie ab, indem er
ihn schließt. Bei einer Verbindung, für die eine ältere Protokollversion ausgehandelt wurde, löst das
Python-SDK `ListenNotSupportedError` aus und verweist auf die ältere
`subscribe_resource()` API. Siehe den
[Changelog vom 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
und [die Änderungen vom 2026-07-28](../../01-CoreConcepts/mcp-2026-07-28.md).

## Herkunft der Quellen

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/server/subscriptions.py`,
  `src/mcp/client/subscriptions.py`, `src/mcp/client/client.py`, sowie
  `src/mcp/server/mcpserver/context.py`.
- Das Fixture für den Transportverlust verwendet
  `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/shared/memory.py`.
- [Spezifikation für Abonnements](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions).

Zurück zum [Lernpfad des Moduls](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->