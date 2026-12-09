# Eine zustandslose MCP-Anwendung skalieren

Diese Lektion bezieht sich auf [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Ausführbare Beispiele verwenden Python **3.13.17**, `mcp` **2.3.0** und die
[festgelegten Abhängigkeiten](../../../../05-AdvancedTopics/requirements.txt) des Moduls.

**Stufe 5 · Fortgeschritten · Geschätzte Dauer: 60–120 Minuten**, ohne Einrichtung, Downloads
und Bereitstellung von Cloud-Ressourcen. Schließen Sie [Modul 09](../../09-CaseStudy/README.md) ab
und richten Sie die [lokale Testumgebung](../README.md#run-and-validate) ein.
Skalierung erhöht die Kapazität durch Hinzufügen von Ressourcen oder Dienstkopien (Replikaten).
Beispielsweise ist die p95-Latenz die Antwortzeit, die höchstens 95 % der
gemessenen Anfragen benötigten.
Die Gültigkeitsdauer (TTL) ist der Zeitraum, in dem ein zwischengespeichertes Ergebnis wiederverwendet werden kann.
Ein idempotenter Vorgang kann wiederholt werden, ohne einen zusätzlichen Effekt zu verursachen.
Server-Sent Events (SSE) übertragen Serverereignisse über HTTP. JSON-RPC ist das
Nachrichtenformat für Anfragen und Antworten.

## Lernziele

- Replikate skalieren, ohne auf den MCP-Verbindungszustand angewiesen zu sein.
- CPU, I/O, Nebenläufigkeit und Anbieterkosten begrenzen.
- Cache-Hinweise verwenden, ohne Autorisierungsgrenzen zu überschreiten.
- Fehlerbehandlung entwerfen und Durchsatz sowie Tail-Latenz messen.

## Mit dem tatsächlichen Protokoll beginnen

Verwenden Sie [http_server.py](../../../../05-AdvancedTopics/samples/http_server.py). Es stellt ein arithmetisches
Tool bereit, verwendet Streamable HTTP und
bindet ausschließlich an Loopback mit Host- und Origin-Prüfungen.

Von `05-AdvancedTopics` aus:

```powershell
python samples\http_server.py
```

Der Server lauscht auf `http://127.0.0.1:8000` und läuft weiter, bis Sie
Strg+C drücken. Ein laufender Prozess allein belegt keine Skalierbarkeit. Wenn der
Port bereits belegt ist, beenden Sie den anderen lokalen Dienst oder wählen Sie in
einer Kopie des Beispiels einen freien Port, bevor Sie es erneut versuchen.

Dies ist eine **lokale Testkonfiguration** mit öffentlichen Daten, keine authentifizierte Bereitstellung.
Beginnen Sie bei geschützten Workloads mit dem
[OAuth-Beispiel](../mcp-oauth2-demo/README.md) und den
[Sicherheitsanforderungen](../mcp-security/README.md), bevor Sie einen Dienst öffentlich zugänglich machen.

## Horizontale und vertikale Skalierung

Jede aktuelle Anfrage enthält die Protokollversion und Client-Funktionen;
es gibt weder einen Initialisierungs-Handshake noch `Mcp-Session-Id`. Zustandslose
Replikate können unabhängige Anfragen bearbeiten. Discovery erzeugt keine Sticky Sessions,
und Kataloglisten unterscheiden sich nicht je nach Verbindung.

Speichern Sie den Anwendungszustand in einem autorisierten gemeinsamen Dienst und verweisen Sie darauf über
explizite, vom Server ausgestellte Handles. Die
[Kontext-Testkonfiguration](../../../../05-AdvancedTopics/samples/advanced_server.py) speichert ihre
kurzlebigen Handles absichtlich in einem Prozess: Sie demonstriert Besitzverhältnisse und Ablauf,
**nicht** einen verteilten Speicher. Würde man sie hinter einen Load Balancer verschieben, ohne
diesen Speicher zu ersetzen, wären Handles auf anderen Replikaten nicht verfügbar.

Bei vertikaler Skalierung sollten Sie Provider-Verbindungen wiederverwenden, I/O-Abbrüche berücksichtigen,
den Event-Loop nicht blockieren und die Arbeit pro Aufruf begrenzen. Der Suchserver
verwendet einen HTTP-Client wieder; `stream_observations` akzeptiert nur 1–10 Datensätze.
Verwenden Sie für CPU-intensive Arbeit einen begrenzten Worker-Pool, statt unbegrenzt viele
Tasks zu erstellen.

## Caching

Discovery, Listen und Ressourcenabrufe enthalten `ttlMs` und `cacheScope`.
Berücksichtigen Sie eine TTL von null und den Unterschied zwischen öffentlichen und privaten Cache-Daten.
Cache-Schlüssel für geschützte Inhalte müssen den Autorisierungskontext und
relevante Parameter enthalten; eine gemeinsame URI allein reicht nicht aus.

Geben Sie Tools in einer stabilen Reihenfolge zurück und invalidieren Sie zwischengespeicherte Daten bewusst.
Speichern Sie niemals einen Upstream-Timeout oder Autorisierungsfehler als leeres,
erfolgreiches Ergebnis zwischen. Beachten Sie die Aktualitäts- und Lizenzvorgaben des Providers.

## Zuverlässigkeit und Beobachtbarkeit

Legen Sie End-to-End-Deadlines und Timeouts pro Provider fest. Begrenzen Sie Wiederholungsversuche, fügen Sie gegebenenfalls Jitter hinzu
und verlangen Sie für wiederholte Seiteneffekte Idempotenz auf Anwendungsebene. Eine getrennte Antwort beweist nicht,
dass ein Vorgang nicht ausgeführt wurde.
SSE-Ereignis-IDs und die erneute Zustellung von `Last-Event-ID` gehören nicht zum aktuellen
Transport; senden Sie eine passende Anfrage mit einer neuen JSON-RPC-ID erneut.

Messen Sie Anfragerate, Fehlerrate, Warteschlangentiefe, Ressourcennutzung und p50-/p95-/p99-
Latenz. Halten Sie Tokens und private Tool-Daten aus Telemetriedaten heraus. Unterscheiden Sie
zwischen Zulassungsfehlern, Provider-Fehlern und Protokollfehlern.

## Übung und Nachweise

```powershell
python -m pytest tests\test_advanced.py tests\test_search.py -q
```

Dies sind Funktionstests, kein Kapazitätsbenchmark. Entwerfen Sie einen Lasttest
mit einer festen Workload, einer Nebenläufigkeitsgrenze, einer Ziel-Latenz und einem Fehlerbudget.
Führen Sie ihn mit zwei geschützten Replikaten und einem gemeinsamen Kontextspeicher aus. Die lokalen
Prüfungen belegen weder verteilte Last noch Autoskalierung oder Cloud-Failover; dafür
sind eine bereitgestellte Deployment-Umgebung und Messungen erforderlich.

## Überprüfen und zusammenfassen

Können zwei Replikate die Kontext-Handles dieser Testkonfiguration wie geschrieben sicher gemeinsam nutzen? Nein.
Die Handles befinden sich in einem Prozess. Für ein Deployment mit mehreren Replikaten ist ein
autorisierter gemeinsamer Speicher, eine Prüfung bei jeder Verwendung und eine gemessene Kapazität erforderlich, statt
anzunehmen, dass Funktionstests ein Durchsatzziel belegen.

## Wie geht es weiter?

**Zurück:** [ein Modell direkt aufrufen](../mcp-sampling/README.md) ·
**Weiter:** [Sicherheit](../mcp-security/README.md).


---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->