# MCP-Tool-Anfragen weiterleiten

Diese Lektion richtet sich an [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Verwenden Sie Python **3.13.17** und `mcp` **2.3.0** aus den
[requirements](../../../../05-AdvancedTopics/requirements.txt).

**Stufe 5 · Fortgeschritten · Geschätzte Dauer: 60–120 Minuten**, ohne Einrichtung, Downloads
und Cloud-Bereitstellung. Schließen Sie [Modul 09](../../09-CaseStudy/README.md)
ab und bereiten Sie die [lokale Testumgebung](../README.md#run-and-validate).
Beim Routing wird das Ziel ausgewählt, das eine Anfrage bearbeitet.
Backpressure verlangsamt oder lehnt neue Arbeit ab, wenn ein Dienst seine Kapazitätsgrenze erreicht.
Ein idempotenter Vorgang kann wiederholt werden, ohne eine zusätzliche Wirkung auszulösen.

## Lernziele

- Implementieren Sie inhaltsbasiertes Routing zu bekannten Diensten.
- Unterscheiden Sie Anwendungsrouting von HTTP-Methoden/Namensrouting.
- Planen Sie Lastverteilung mit Fristen, Zustandsprüfungen und Backpressure.
- Wenden Sie die Autorisierung an, bevor Sie ein Backend auswählen.

## Beispiel ausführen

Der [fortgeschrittene Server](../../../../05-AdvancedTopics/samples/advanced_server.py) stellt das
`route_query` Tool über das offizielle MCP-SDK bereit. Sein Themen-Enum wählt
eines von zwei bekannten Backends aus, `weather` oder `security`, und gibt sowohl Text als auch
eine Quellenkennung zurück. Nicht unterstützte Ziele scheitern an der Schemaüberprüfung.

Führen Sie `05-AdvancedTopics`:

```powershell
python samples\advanced_client.py
python -m pytest tests\test_advanced.py -q
```

Der Client gibt die Protokollerkennung und die Fixture-Dokumente aus; er
ruft `route_query`nicht auf. Der Test ruft dieses Tool mit `security` auf und überprüft, dass
das Ergebnisfeld `source` den Wert `security`hat; außerdem wird geprüft, dass eine beliebige URL
abgelehnt wird. Es wird eine Zusammenfassung der/Bestanden-/Fehlgeschlagen-Tests von pytest erwartet. Falls `mcp` nicht importiert werden kann,
aktivieren Sie die Umgebung gemäß der [Moduleinrichtung](../README.md#run-and-validate).

Die [Foundry-Brücke](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py)
zeigt, wie ein Modell dieses Tool auswählt, wobei eine explizite Zulassungsliste und eine Genehmigung vorgesehen sind,
bevor der Host den Aufruf ausführt. Das Modell kann keine beliebige
Ziel-URL angeben oder ändern, welche Tools zulässig sind.

## Routing-Ebenen

| Ebene | Zuständigkeit |
| --- | --- |
| MCP-HTTP-Transport | Ordnet `Mcp-Method`/`Mcp-Name` dem Vorgang zu |
| Anwendungsrichtlinie | Identität, Berechtigungen, Eingaben und Ziele überprüfen |
| Inhaltsrouter | Ein geeignetes Backend für das angeforderte Thema auswählen |
| Lastverteiler | Ein gesundes Replikat innerhalb des autorisierten Backends auswählen |
| Provider-Client | Anfragen begrenzen; dienstspezifische Anmeldedaten verwenden |

Routing-Header sind keine Identitätsnachweise. Verwenden Sie keine vom Modell generierten Header,
um Richtlinien zu umgehen. Ein Thema oder Dokumentname wählt den Kontext, nicht die Berechtigungen.

## Die Entscheidung sicher skalieren

Verwenden Sie explizite Routing-Regeln, bevor Sie einen modellbasierten Klassifikator einführen.
Messen Sie Fehlerquote, Latenz und Kosten des Klassifikators anhand gekennzeichneter Anfragen. Wenn ein
Klassifikator keine sichere Entscheidung treffen kann, geben Sie eine explizite Meldung über eine nicht unterstützte Anfrage zurück
oder bitten Sie über eine
[Anfrage mit mehreren Roundtrips (MRTR)](../mcp-protocol-features/README.md). Bei einer
MRTR bittet der Server um Eingaben, und der Client versucht es mit der Antwort erneut.
Senden Sie sensible Daten nicht stillschweigend an einen anderen Anbieter.

Verwenden Sie innerhalb eines autorisierten Backends die gemessene Warteschlangentiefe, Latenz und den Zustand
für die Lastverteilung. Begrenzen Sie Parallelität und Wiederholungsversuche; ein Tool-Aufruf mit externen
Nebenwirkungen erfordert vor einem Failover Idempotenz. Schutzschalter müssen
den nicht verfügbaren Dienst melden und dürfen keine erfundenen Ergebnisse zurückgeben.

MCP stellt für Affinität keine Protokollsitzung mehr bereit. Speichern Sie erforderliche
Zustände zwischen Aufrufen in einem autorisierten gemeinsamen Backend und übergeben Sie einen
[vom Server erstellten Handle](../mcp-root-contexts/README.md). Die Erkennung und die Tool-
Kataloge dürfen sich nicht je nach Verbindung unterscheiden.

## Übung

Fügen Sie ein drittes Thema zur Zulassungsliste hinzu und testen Sie anschließend dessen Route sowie die Zurückweisung einer
beliebigen URL. Entwerfen Sie ein Backend mit zwei Replikaten und legen Sie dessen Frist,
Parallelitätsgrenze, Zustandsrichtlinie und Wiederholungsregeln fest. Das lokale Beispiel
misst keine Last und testet kein verteiltes Failover; testen Sie diese Aspekte in Ihrer
Bereitstellung, bevor Sie sich darauf verlassen.

## Überprüfen und zusammenfassen

Kann ein Modell in diesem Beispiel eine beliebige Backend-URL auswählen? Nein. Das Tool
akzeptiert nur die `weather` und `security` Themen. Das Routing wählt nach Richtlinienprüfungen ein
Ziel aus; die Routing-Entscheidung selbst ist keine Autorisierung.

## Wie geht es weiter?

**Zurück:** [expliziter Kontext](../mcp-root-contexts/README.md) ·
**Weiter:** [ein Modell direkt aufrufen](../mcp-sampling/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->