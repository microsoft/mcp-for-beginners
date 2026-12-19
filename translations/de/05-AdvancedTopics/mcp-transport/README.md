# Einen Transport anpassen, ohne MCP zu ändern

Diese Lektion bezieht sich auf die [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Verwenden Sie Python **3.13.17** und das offizielle `mcp` SDK **2.3.0**, festgelegt in
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Stufe 5 · Fortgeschritten · Geschätzte 60–120 Minuten**, ohne Einrichtung, Downloads
und Cloud-Bereitstellung. Schließen Sie [Modul 09](../../09-CaseStudy/README.md)
ab und bereiten Sie die [lokale Testumgebung vor](../README.md#run-and-validate).
Ein Transport überträgt MCP-Nachrichten zwischen Client und Server.
Eine fehlerhafte Nachricht schlägt wiederholt bei der Verarbeitung fehl und erfordert eine gezielte
Behandlungsrichtlinie statt einer endlosen Wiederholungsschleife.
Ein idempotenter Vorgang kann wiederholt werden, ohne eine zusätzliche Wirkung zu verursachen.
Server-Sent Events (SSE) sind eine Möglichkeit für einen Server, Ereignisse über HTTP zu senden.
JSON-RPC ist das Nachrichtenformat für Anfragen und Antworten.
Eine Anfrage mit mehreren Roundtrips (MRTR) ermöglicht einem Server, Eingaben anzufordern, bevor der Client
den Vorgang mit einer Antwort erneut versucht.

## Lernziele

- JSON-RPC/MCP-Semantik vom Übermittlungsmechanismus eines Transports trennen.
- Begrenzte Warteschlangen, Antwortzuordnung und Bereinigung bei Abbruch implementieren.
- Metadaten pro Anfrage und das aktuelle Erkennungsverhalten bewahren.
- Event Grid//Event Hubs-Entwürfe bewerten, ohne SDK-Schnittstellen zu erfinden.
- Standardtransporte bevorzugen, wenn ein interoperabler Client eine Verbindung herstellen muss.

## Das Beispiel ausführen

Der [Warteschlangentransport](../../../../05-AdvancedTopics/samples/queue_transport.py) veranschaulicht
die Adaptergrenze. Er verwendet öffentliche Callbacks auf niedriger Ebene, `Server` Callbacks,
Speicherstreams des offiziellen SDK und `ClientSession`.

Von `05-AdvancedTopics`:

```powershell
python samples\queue_transport.py
python -m pytest tests\test_advanced.py -q
```

Das Warteschlangenbeispiel listet ein `echo` Tool auf und gibt `Bounded queue transport`.
Die Tests geben ihre Zusammenfassung der/bestanden/nicht bestanden-Ergebnisse aus. Wenn `mcp` nicht importiert werden kann, aktivieren Sie
die Umgebung aus der [Moduleinrichtung](../README.md#run-and-validate).

Zwei begrenzte Warteschlangen mit jeweils einem Nachrichtenplatz übertragen `SessionMessage` Objekte zwischen
Client und Server. Das SDK verwaltet Anfrage-IDs, Erkennung, Versionsmetadaten,
Schemas und Antwortumschläge. Der Adapter startet den Server in einer Task-Gruppe
und bricht ihn ab und wartet auf seinen Abschluss,/wenn die Verbindung geschlossen wird. Die Nutzdatenvalidierung
begrenzt die Echo-Eingabe auf 1.000 Zeichen.

Dies ist ein **In-Process-Transport zu Lehrzwecken,**, kein Broker-Drahtformat,
keine dauerhafte Warteschlange und kein verteiltes Autorisierungsverfahren. Er beansprucht keine
Konnektivität mit Event Grid, Event Hubs, Kafka oder Pulsar. Ein echter Netzwerkadapter
muss Frames serialisieren und validieren sowie seine Gegenstellen unabhängig authentifizieren.

## Den aktuellen Vertrag bewahren

Jede Anfrage ist eigenständig; die Erkennung erstellt keine Sitzung.
Verwenden Sie `server/discover`, Versions- und Clientfunktionen pro Anfrage sowie
`resultType` bei Ergebnissen. Stabile Listen enthalten aktuelle Cache-Hinweise. Die
Nachrichtenidentität des Transports muss von der JSON-RPC-Anfrage-ID getrennt bleiben.

Anfragebezogene Fortschritts- und Diagnosebenachrichtigungen zusammen mit dem
auslösenden Vorgang übermitteln. MRTR `input_required` Ergebnisse zurückgeben und den
Wiederholungsversuch des Clients verarbeiten, statt unaufgeforderte umgekehrte RPC-Aufrufe zu tätigen. Jeden
Fortsetzungszustand validieren und aus einer Warteschlangenpartition keine Autorisierung ableiten.

Die Zustellung mindestens einmal durch einen dauerhaften Broker macht ein Tool mit Seiteneffekten nicht
zu einem exakt-einmaligen Vorgang. Anwendungsseitige Idempotenz, Unterdrückung von Duplikaten, begrenzte
Aufbewahrungsdauer, Fristen, Abbruch und Umgang mit fehlerhaften Nachrichten festlegen. Eine erneute Zustellung
nach einem ungewissen Ergebnis darf einen kostenpflichtigen Vorgang nicht unbemerkt zweimal ausführen.

## Standardalternative mit HTTP

Das [HTTP-Beispiel](../../../../05-AdvancedTopics/samples/http_server.py) verwendet den offiziellen Streamable-HTTP-
Transport sowie Loopback-Host-/und -Origin-Prüfungen. Führen Sie es aus dem Modulverzeichnis aus:

```powershell
python samples\http_server.py
```

Aktuelle POST-Anfragen enthalten `Mcp-Method` und `Mcp-Name` wo erforderlich.
`MCP-Protocol-Version` Metadaten im Body müssen übereinstimmen. GET-Streams, SSE-Ereignis-
IDs, `Last-Event-ID` erneute Zustellung und Protokoll-Session-Header gehören nicht zum
aktuellen Transport. Lang laufende Änderungsbenachrichtigungen verwenden einen explizit aktivierten
`subscriptions/listen` POST-Stream.

Der lokale Arithmetikserver ist absichtlich nicht authentifiziert und enthält keine
geschützten Daten. Verwenden Sie das [OAuth-Beispiel](../mcp-oauth2-demo/README.md) bevor Sie
eine geschützte Remote-Bereitstellung entwerfen.

## Entwurfsübung zu Event Grid und Event Hubs

Einen standardmäßigen MCP-Endpunkt am Rand beibehalten und den Broker hinter einem Tool verwenden,
es sei denn, Client und Server implementieren absichtlich denselben benutzerdefinierten
Transport. Dadurch bleibt die Client-Interoperabilität erhalten und die Zustellungssemantik des Brokers
wird vom Protokollverhalten getrennt.

Legen Sie für Event Grid fest, wie ein Webhook den Empfang getrennt vom
Abschluss des Tools bestätigt, wie doppelte Ereignisse erkannt werden und wo eine Antwort
abgerufen werden kann. Legen Sie für Event Hubs Partitionsschlüssel, Checkpoints der Consumer,
Reihenfolge und Aufbewahrungsdauer fest. Verwenden Sie in beiden Entwürfen verwaltete Anmeldedaten, das Prinzip der geringsten
Berechtigung, Verschlüsselung, sichere Telemetrie und Autorisierung pro Vorgang.

Testen Sie Zustellungen außerhalb der Reihenfolge, doppelte Zustellungen, übergroße Nachrichten,
Abbruch, abgelaufene Anfragen und verlorene Antworten. Messen Sie Latenz und Warteschlangentiefe
unter einer begrenzten Arbeitslast. Die Tests des Warteschlangenbeispiels belegen keine Live-Zustellung durch
Azure-Broker, keine Bereitstellung und keine Leistung; dafür sind bereitgestellte
Ressourcen und separate Tests erforderlich.

## Überprüfen und zusammenfassen

Bietet das In-Process-Warteschlangenbeispiel eine dauerhafte Zustellung? Nein. Seine begrenzten
Warteschlangen veranschaulichen den Nachrichtenaustausch und die Bereinigung innerhalb eines Prozesses. Ein verteilter
Adapter benötigt unabhängig verifizierte Authentifizierung, Zustellung und Wiederholungsverhalten
und muss dabei den MCP-Vertrag für Anfragen und Antworten bewahren.

## Referenzen

- [Transportanforderungen](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports)
- [Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [Python-SDK v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)

## Wie geht es weiter?

**Zurück:** [Kontext-Engineering](../mcp-contextengineering/README.md) ·
**Weiter:** [Protokollfunktionen](../mcp-protocol-features/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->