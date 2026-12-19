# MCP-Server-Implementierung

Diese Lektion orientiert sich an [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Verwenden Sie CPython **3.13.17**, **mcp 2.3.0**, und den optionalen Inspector **2.18.0**.
Die [gemeinsame Quelle](../../../../11-MCPServerHandsOnLabs/solution/server.py) verwendet die
High-Level- `MCPServer` Klasse des offiziellen SDKs.
Planen Sie 45–90 Minuten ohne Einrichtungszeit ein. Schließen Sie [Lab 04](../04-Database/README.md)
ab und konfigurieren Sie den eingeschränkten Datenbank-Login, um den echten Client auszuführen. Die
Offline-Protokolltests benötigen lediglich die [lokale Einrichtung](../solution/README.md#run-without-external-services).

## Lernziele

- Erstellen Sie mit dem aktuellen offiziellen SDK einen übersichtlich strukturierten MCP-Server.
- Integrieren Sie Verbindungspooling und eine explizite Fehlerbehandlung.
- Erstellen Sie Tools zur Schema-Introspektion und Abfrageausführung.
- Beschränken Sie den RLS-Kontext auf eine einzelne Operation.
- Fügen Sie Healthchecks und Observability hinzu.
- Testen Sie lokal und verbinden Sie einen kompatiblen VS-Code-Host.

## Die Composition Roots verstehen

Die [Server-Factory](../../../../11-MCPServerHandsOnLabs/solution/server.py) akzeptiert ein `Repository`, ein
`Embedder`und ein vertrauenswürdiges `Principal`. Sie registriert fünf Tools in einer stabilen Reihenfolge.
Die Produktions- `main` erstellt diese Abhängigkeiten innerhalb des SDK-Lifespans;
Tests injizieren externe Schnittstellen, verwenden aber weiterhin den echten SDK-Router.

Die beiden zentralen Importe aus der getesteten Quelle sind:

```python
from mcp import types
from mcp.server.mcpserver import Context, MCPServer
```

`Context` ist auf die jeweilige Anfrage beschränkt. Sie stellt aktuelle Protokollmetadaten und MRTR
Eingabenantworten bereit. Sie ist kein Ort, um eine Benutzerauswahl für den/Speicher für zukünftige
Aufrufe aufzubewahren, und ihre Hilfsfunktionen für Protokoll-Logbenachrichtigungen sind seit
dem 2026-07-28 veraltet; protokollieren Sie stattdessen über Pythons `logging` Modul nach stderr.

`dependencies` In [retail.py](../../../../11-MCPServerHandsOnLabs/solution/retail.py) wird der asyncpg-
Pool, die Entra-Anmeldedaten und der HTTP-Client geöffnet und geschlossen. Beim Start werden Superuser- und
`BYPASSRLS` Laufzeitrollen abgewiesen. Folgen Sie [Lab 04](../04-Database/README.md) um sicherzustellen, dass
die Rolle außerdem kein Eigentümer ist und nur über die vorgesehenen Berechtigungen verfügt.

## Erst entdecken, dann Tools aufrufen

Führen Sie [client.py](../../../../11-MCPServerHandsOnLabs/solution/client.py)aus, keine veraltete Initialisierungssequenz.
Es verwendet `Client(..., mode="2026-07-28")` und sendet explizit
`client.session.send_discover("2026-07-28")` bevor `client.call_tool`.
Es validiert die Antwort mit `types.DiscoverResult.model_validate`, übernimmt
dieses Ergebnis und prüft, ob `client.session.protocol_version` ist `2026-07-28`.
Im SDK 2.3.0 lädt der feste Modus synthetische Discovery-Daten vorab: Ein alleiniger Aufruf von
`client.session.discover()` kann diesen Cache zurückgeben, ohne den
Server zu kontaktieren. Durch das explizite Senden der Anfrage wird die tatsächliche Unterstützung durch den Server festgestellt.

Das SDK erstellt reservierte Metadaten für jede Anfrage und serialisiert Python-
snake_case Felder in Protokollnamen. Erfolgreiche Wire-Antworten enthalten
`resultType: "complete"`; MRTR-Antworten enthalten `resultType: "input_required"`.
Nicht unterstützte Versionen schlagen mit `-32022`fehl, wie der Wire-Test zeigt.

Fügen Sie keine Verbindungs-/oder Sitzungsinitialisierungsoptionen hinzu. Argumente für Store und Datum
gehören zu jeder einzelnen Anfrage. Die App verwendet für diese lokale Übung bewusst stdio;
für Remote Streamable HTTP ist die separate
[Autorisierungsgrenze](../02-Security/README.md#design-a-remote-http-authorization-boundary).

## Anwendung ausführen

Schließen Sie die [Einrichtung](../solution/README.md) ab und richten Sie zuerst eine Datenbank ein.
Führen Sie aus `solution`, wobei vertrauenswürdige Umgebungswerte bereitgestellt werden:

```powershell
.\.venv\Scripts\python.exe client.py
```

Dadurch wird der Server als untergeordneter Prozess gestartet, die Verbindung hergestellt und der
Seattle-Bericht für `[2026-01-01, 2027-01-01)`angefordert. Mit den synthetischen Seed-Daten
enthält der Bericht Rain jacket, zwei Einheiten und einen Umsatz von `"160.00"`. Bei Fehlern
schlägt der Client fehl, anstatt ein leeres „erfolgreiches“ Ergebnis auszugeben.

Damit ein anderer Host den Prozess starten kann, konfigurieren Sie ihn so, dass er `server.py`
mit derselben virtuellen Umgebung ausführt. Geben Sie keine Banner oder Diagnose-
daten manuell auf stdout aus; stdout gehört dem stdio-Transport. Protokolliert wird nach stderr.

## Healthchecks und Fehler untersuchen

`health(store_id)` autorisiert den Store und prüft die Datenbank über denselben
transaktionsgebundenen Pfad wie die Datentools. Es ist kein öffentlich zugänglicher, nicht authentifizierter
Administrationsendpunkt. `schema(store_id)` gibt Tabellen-/und Spaltenmetadaten
zurück, die für die eingeschränkte Rolle sichtbar sind, nicht aber den Inhalt von Kundendatensätzen.

Führen Sie die Offline-Protokolltests aus, bevor Sie externe Dienste verbinden:

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_protocol.py tests\test_stdio.py
```

Die Tests führen jedes Tool über das offizielle SDK-Routing aus und prüfen unabhängig davon das rohe
stdio-Protokoll. Sie bestätigen nicht, dass eine Live-Datenbank bereit ist.

## Übung

Verfolgen Sie den `sales_summary` Decorator, das Schema, die Argumentvalidierung, die Principal-
prüfung, den Repository-Aufruf und das serialisierte Ergebnis. Führen Sie von `solution`aus den
vorhandenen Test für ungültige Anfragen aus:

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_protocol.py -k invalid_or_unauthorized
```

Untersuchen Sie den Fall mit dem Datumsbereich und vergewissern Sie sich, dass der Test keine Aufrufe von Abhängigkeiten erwartet.
Vergleichen Sie einen Toolfehler mit einem Protokollfehler für eine nicht unterstützte Revision.

Prüfen Sie Ihr Verständnis: Ein ungültiger Datumsbereich ist ein Toolfehler; eine nicht unterstützte
Protokollversion wird an der Protokollgrenze mit `-32022`.

## Das haben Sie gelernt

Das SDK stellt die Protokollmechanismen bereit; der Anwendungscode stellt begrenzte
Operationen und Autorisierung bereit. [Zurück: Datenbankdesign](../04-Database/README.md) |
[Weiter: Toolentwicklung](../06-Tools/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->