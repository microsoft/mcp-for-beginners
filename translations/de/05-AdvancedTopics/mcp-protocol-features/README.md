# Protokollfunktionen in einer zustandslosen MCP-Anwendung

Diese Lektion richtet sich nach [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Alle ausführbaren Python-Beispiele verwenden **3.13.17** und das offizielle `mcp` SDK
**2.3.0**. Installieren Sie [requirements-test.txt](../../../../05-AdvancedTopics/requirements-test.txt) für
`pytest` **9.2.0** und den festgelegten Abhängigkeitssatz.

**Stufe 5 · Fortgeschritten · Geschätzte Dauer: 60–120 Minuten**, ohne Einrichtung, Downloads
und Bereitstellung in der Cloud. Schließen Sie [Modul 09](../../09-CaseStudy/README.md),
ab und bereiten Sie dann die [lokale Testumgebung](../README.md#run-and-validate).
Die Time-to-live-Dauer (TTL) gibt an, wie lange ein zwischengespeichertes Ergebnis wiederverwendet werden darf.
JSON-RPC ist das Nachrichtenformat für Anfragen, Antworten und Fehler.
Server-Sent Events (SSE) übertragen Serverereignisse über HTTP.

## Lernziele

- Serverfunktionen ohne Initialisierungs-Handshake ermitteln.
- Tools, Ressourcen, Ressourcenvorlagen und Prompts testen.
- Anfragebezogenen Fortschritt melden und abgebrochene Vorgänge bereinigen.
- Eine Anfrage mit mehreren Roundtrips (MRTR).
- Protokollfehler von Fehlern bei der Tool-Ausführung unterscheiden.
- Aktuelle Cache-Hinweise, Logging-Regeln und Grenzen von Erweiterungen anwenden.

## Die echten Beispiele ausführen

Aus `05-AdvancedTopics`:

```powershell
python samples\advanced_client.py
python -m pytest tests\test_advanced.py -q
```

Der [Server](../../../../05-AdvancedTopics/samples/advanced_server.py) und der
[Client](../../../../05-AdvancedTopics/samples/advanced_client.py) sind der ausführbare Quellcode für diese
Lektion. Der Client startet einen echten stdio-Unterprozess mit `sys.executable`,
verwendet `Client(..., mode="2026-07-28")`, und ruft Discovery, Tool-Auflistung,
Ressourcenlesen, Prompt-Abruf und ein Tool mit elicitation auf. Er ruft weder
`initialize()` auf noch bewirbt er Roots, Sampling oder Logging.

Der Client gibt `Protocol: 2026-07-28 complete`aus, eine Tool-Liste, die Ressource
sowie Ergebnisse der Kurzfassung- und Beobachtungs-Tools. Der Testbefehl meldet eine
Erfolgs-/Fehler-Zusammenfassung. Falls der `mcp` Import fehlschlägt, aktivieren Sie die Umgebung aus
der [Moduleinrichtung](../README.md#run-and-validate) und führen Sie die Befehle erneut aus.

## Discovery und Metadaten von Anfragen

`server/discover` gibt unterstützte Versionen, Funktionen und die Server-
Identität bekannt. Jede Anfrage enthält unabhängig davon ihre Version und die Client-
Funktionen in `_meta`; die Identifizierung des Clients wird empfohlen. Das SDK
fügt diese Felder hinzu. Discovery ist weder eine authentifizierte Sitzung noch eine Berechtigungs-
erteilung. Vertrauen Sie Client-Identitätsmetadaten nicht als Nachweis dafür, wer der Aufrufer ist.

Der Client ruft explizit `client.session.send_discover("2026-07-28")`,
auf, validiert das zurückgegebene `DiscoverResult`und übernimmt es. In SDK 2.3.0 kann das Erzwingen eines
modernen Modus synthetische Discovery-Daten vorab eintragen; allein der anschließende Aufruf von
`session.discover()` beweist nicht, dass eine Abfrage über die Leitung erfolgt ist.
Durch Übernahme des echten Ergebnisses werden lokale Metadaten aktualisiert, ohne eine Protokoll-
Sitzung zu erstellen.

Erfolgreiche gewöhnliche Ergebnisse enthalten `resultType: "complete"`. Discovery,
Auflistungen, das Lesen von Ressourcen und Auflistungen von Ressourcenvorlagen enthalten ebenfalls `ttlMs`
sowie `cacheScope`. Eine TTL von null bedeutet, dass keine Wiederverwendung aufgrund der Aktualität erfolgt. Private zwischengespeicherte Daten
müssen dem autorisierten Aufrufer zugeordnet bleiben, selbst wenn eine Ressourcen-URI übereinstimmt.
Geben Sie Tools in einer deterministischen Reihenfolge zurück; sie muss nicht alphabetisch sein.

## MRTR

Das `prepare_brief` Tool benötigt eine nicht sensible Zielgruppenauswahl:

1. Der Client ruft das Tool mit einem Thema auf.
2. Der Server prüft die Elicitation-Funktion des Clients und gibt ein
   `InputRequiredResult` mit einer `elicitation/create` Anfrage und einem Objektschema zurück.
3. Der Client ermittelt die Zielgruppe und wiederholt den Aufruf desselben Tools mit
   `inputResponses`, unter Verwendung einer neuen JSON-RPC-Anfrage-ID.
4. Der Server liest `ctx.input_responses`, validiert die Antwort und gibt
   die fertige Kurzfassung zurück.

Das High-Level- `Client` verarbeitet Wiederholungsversuche über seinen Callback. Der Test
verwendet außerdem `client.session.call_tool(..., allow_input_required=True)` , um das
Zwischenergebnis zu untersuchen und die Antwort explizit bereitzustellen. Die Legacy-
`ctx.elicit()` Rückkanal-Hilfsfunktion von SDK 2.3.0 wird bewusst **nicht** vom modernen
Server verwendet. Vor der Validierung der Antwort finden keine Arbeiten mit Nebenwirkungen statt.

Ein opaker `requestState`, falls vorhanden, muss unverändert zurückgegeben werden. Schützen Sie
Serverzustand, der den Zugriff oder die Geschäftslogik beeinflusst, durch Bindung an Integrität, Identität,
Anfrageparameter und Ablaufzeit. Einmalige Aktionen benötigen außerdem einen serverseitigen
Schutz vor Wiederholungsangriffen. Dieses schreibgeschützte Zielgruppenbeispiel benötigt keinen Fortsetzungs-
zustand und behandelt Elicitation weder als Authentifizierung noch als Genehmigung einer Aktion.

## Fortschritt und Abbruch

`stream_observations` verarbeitet einen begrenzten synthetischen Stapel. Für jeden abgeschlossenen
Datensatz wird `ctx.report_progress(...)`erzeugt; das Ergebnis wird erst zurückgegeben, wenn
der Stapel vollständig ist. Ein Client stellt einen Fortschritts-Callback bereit, um diese
anfragebezogenen Benachrichtigungen zu empfangen.

Verwenden Sie abbrechbare asynchrone Wartevorgänge, begrenzte Stapel, Fristen und `finally`
Bereinigung. Fangen Sie `BaseException` nicht ab und unterdrücken Sie es nicht. Der Abbruch einer
MCP-Anfrage macht einen nachgelagerten Schreibvorgang nicht rückgängig. Bevor Sie eine fehlgeschlagene
Anfrage wiederholen, entscheiden Sie, ob die Anwendung einen Idempotenzschlüssel benötigt.

Lang laufende Änderungsbenachrichtigungen gehören zu `subscriptions/listen`, einem optional aktivierten
Stream nach der POST-Antwort, nicht zu einem eigenständigen GET oder einem sitzungsweiten SSE-Kanal.
Der Fortschritt eines Vorgangs bleibt auf dem Antwortstream dieses Vorgangs.

## Ressourcen, Prompts und Fehler

Der Server stellt `lesson://catalog`, die Vorlage
`lesson://documents/{document}`und `review_evidence`bereit. Der Dokumentparameter
ist auf eine Zulassungsliste beschränkt und wird nicht als Dateisystempfad interpretiert. Ein Prompt
erstellt vorgeschlagene Modelleingaben; er ist keine ausführbare Autorisierungsrichtlinie.

| Fehler | Aktuelle Behandlung |
| --- | --- |
| Nicht unterstützte Version | JSON-RPC-Fehler `-32022`, mit unterstützten Versionen |
| HTTP-Routing-/Header stimmt nicht überein | JSON-RPC-Fehler `-32020` |
| Erforderliche Funktion fehlt | JSON-RPC-Fehler `-32021` |
| Ressource fehlt oder ungültige Parameter | JSON-RPC-Fehler `-32602` |
| Unbekannte Methode | JSON-RPC-Fehler `-32601` |
| Tool-Validierungs-/oder Anbieterfehler | Tool-Ergebnis mit `isError: true` |

Bei Streamable HTTP ist der Statuscode Teil der Antwort:

- Eine nicht unterstützte Methode, etwa die entfernte `ping`Methode, gibt HTTP `404` mit
  `-32601`zurück. Das unterscheidet sich von einem bloßen `404` eines Endpunkts, der überhaupt kein
  MCP unterstützt.
- Ein akzeptierter Benachrichtigungs-POST gibt `202 Accepted` ohne Inhalt zurück. Der Core-Stand vom Juli
  definiert keine Client-Benachrichtigung, die ein HTTP-Client senden muss; um eine
  HTTP-Anfrage abzubrechen, schließen Sie ihre Antwort.
- Wenn ein Aufruf vor seinem Abschluss Fortschritt meldet, sendet der Server eine
  `text/event-stream` Antwort. Server SOLLTEN `X-Accel-Buffering: no` senden, damit
  Proxys die Antwort nicht puffern; regelmäßige SSE-Kommentare halten die Verbindung aktiv. Ein Aufruf, der
  nichts ausgibt, gibt einfach JSON zurück.

`test_http_request_contract_and_boundary` und
`test_progress_commits_an_unbuffered_sse_response_and_plain_results_stay_json`
in [tests/test_advanced.py](../../../../05-AdvancedTopics/tests/test_advanced.py) prüfen jeden Fall.

Lösen Sie bei erwarteten Tool-Fehlern die SDK-Ausnahme `ToolError` aus; geben Sie keine
scheinbar erfolgreiche Zeichenfolge zurück, die mit "Error" beginnt. Geben Sie keine Anbieter-
URLs mit Schlüsseln, Tokens oder unverarbeiteten Ausnahmedaten preis.

## Logging und Erweiterungen

Schreiben Sie Betriebsprotokolle bei stdio nach stderr, niemals nach stdout. Verwenden Sie für bereitgestellte Telemetrie vorzugsweise
OpenTelemetry. Das Protokoll-Logging ist veraltet; falls Sie es weiterhin
pflegen, setzen Sie `io.modelcontextprotocol/logLevel` für **jeden** anfragenden
Aufruf und geben Sie für Aufrufe, die es nicht anfordern, keine Protokollnachricht aus. `logging/setLevel`
und `ping` wurden entfernt.

Lang laufende Tasks wurden aus dem Core in die
[Tasks-Erweiterung](https://modelcontextprotocol.io/extensions/tasks).
verlagert. Vereinbaren Sie die Unterstützung von Erweiterungen ausdrücklich. Übernehmen Sie keine früheren experimentellen
`tasks/result` oder `tasks/list` Beispiele in eine aktuelle Implementierung. Dieses
begrenzte Core-Beispiel bewirbt Tasks nicht.

## Übung

Untersuchen Sie das rohe MRTR-Ergebnis im Test. Lehnen Sie die Elicitation ab und bestätigen Sie,
dass keine Kurzfassung zurückgegeben wird. Fügen Sie einen Abbruchtest für einen Anbietervorgang hinzu,
den Sie kontrollieren, einschließlich der Ressourcenbereinigung, statt anzunehmen, dass ein Abbruch
eine externe Aktion rückgängig macht.

## Prüfen und wiederholen

Autorisiert ein `input_required` Ergebnis eine Nebenwirkung? Nein. Es fordert
zusätzliche Eingaben an; Autorisierung und jede erforderliche Genehmigung bleiben davon getrennt.
Discovery beschreibt Funktionen, und jede aktuelle Anfrage enthält ihre eigenen
Metadaten, statt sich auf eine Protokollsitzung zu stützen.

## Referenzen

- [Änderungsprotokoll der Revisionen](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
- [MRTR](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr)
- [Python-SDK-Quellcode für v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)

## Wie geht es weiter?

**Zurück:** [Benutzerdefinierter Transport](../mcp-transport/README.md) ·
**Weiter:** [Adversariales Multi-Agenten-Schlussfolgern](../mcp-adversarial-agents/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->