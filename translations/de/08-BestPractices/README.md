# Bewährte Vorgehensweisen für die MCP-Entwicklung

[![Video zur Lektion über bewährte Vorgehensweisen für die MCP-Entwicklung](../../../translated_images/de/09.d0f6d86c9d72134c.webp)](https://youtu.be/W56H9W7x-ao)

Das Video ist ergänzend. Verwende die versionierten Richtlinien und ausführbaren Beispiele
weiter unten für das aktuelle Protokoll.

## Übersicht

Erstelle zuverlässige Tools für das Model Context Protocol (MCP) und prüfe dabei drei Dinge:
die Nachrichten zwischen Client und Server, das Verhalten deiner Anwendung und die
externen Dienste, die sie aufruft. Ein bestandener Unit-Test allein beweist weder, dass
Client und Server kommunizieren können, noch, dass eine Bereitstellung produktionsreif ist.

Diese Lektion bezieht sich auf [die MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Sie umfasst einen lokalen MCP-Server und -Client in Python sowie eine optionale
Übung zur Zuverlässigkeit mit SQLite. Die Beispiele verwenden fiktive Daten und benötigen weder ein Cloud-
Konto noch einen API-Schlüssel für ein Modell.

**Niveau:** Mittelstufe. **Dauer:** 20–40 Minuten, ohne Einrichtung und Downloads.

## Vorbereitung

Schließe [Praktische Implementierung](../04-PracticalImplementation/README.md)
oder eine gleichwertige Übung mit einem ersten MCP-Server und -Client ab. Du solltest mit
Python-Funktionen, JSON-Objekten, Befehlszeilentools und den MCP-Begriffen
*Client*, *Server*, und *Tool*. vertraut sein. Erfahrung mit Produktionsbereitstellungen ist nicht erforderlich.

Beginne mit der Dokumentensuche weiter unten und verknüpfe anschließend anhand ihrer Tests jede
Praxis mit einem beobachtbaren Ergebnis. Wähle nach dem Wissenstest die
optionale Lektion zur Zuverlässigkeit oder fahre mit den Fallstudien fort.

## Lernziele

Am Ende dieser Lektion kannst du:

- Fokussierte Tools mit begrenzten Eingaben und strukturierten Ausgaben entwerfen.
- Protokollfehler von Fehlern bei der Tool-Ausführung unterscheiden.
- Tools kombinieren, ohne Fehler zu verbergen oder unsichere Schreibvorgänge zu wiederholen.
- Anwendungsverhalten, Client-Server-Kommunikation und rohe Nachrichten getrennt
  testen.
- Zugriffskontrollen, Überwachung, Caching und Leistungstests planen, ohne
  eine Übung mit einer Produktionsbereitstellung zu verwechseln.

## MCP-Grundprinzipien

MCP verwendet JSON-RPC 2.0. (Anfragen geben eine Methode an und enthalten eine ID, anhand derer
die Antwort zugeordnet wird). Es gibt keine standardisierte Sammlung von REST-Routen wie
`GET /tools` oder `POST /mcp/execute`. Für Streamable HTTP sendest du JSON-RPC-Methoden
an den MCP-POST-Endpunkt des Servers. Bei stdio werden Nachrichten, die durch Zeilenumbrüche getrennt sind,
über die Standardeingabe- und Standardausgabeströme mit dem Serverprozess ausgetauscht.

Ein SDK ((Software Development Kit)) stellt Code für die Implementierung eines Clients oder
Servers bereit. Ein Schema beschreibt die Struktur und Beschränkungen einer Ein- oder Ausgabe.
Die Autorisierung legt fest, ob ein identifizierter Aufrufer eine Aktion ausführen darf.
Ein Vorgang ist *idempotent* , wenn seine Wiederholung den Effekt nicht erneut auslöst.

### Mit Discovery und einem Tool-Aufruf beginnen

Das lokale Beispiel weiter unten in dieser Lektion folgt diesen Schritten:

1. Der Client fragt den Server, welche Protokollversionen und Funktionen er
   unterstützt. Dieser Schritt heißt *Discovery* und verwendet `server/discover`.
2. Der Client prüft, ob der Server `2026-07-28` anbietet, und ruft
   `search_documents`auf. Die Tests prüfen außerdem, welche Tools verfügbar sind.
3. Der Server gibt ein Ergebnis zurück. Der Client prüft, ob ein Tool-Fehler vorliegt, und
   validiert das Ergebnis, bevor er es verwendet.

Jede Anfrage enthält Protokollversion, Client-Identität und Client-
Funktionen in einem Metadatenobjekt namens `_meta`. Diese Metadaten sind kein Identitätsnachweis:
Geschützte Vorgänge erfordern weiterhin Authentifizierung und Autorisierung.
In dieser Revision beruhen Anfragen weder auf einem MCP-Handshake noch auf einer Protokollsitzung.

Bei Streamable HTTP sendest du die Header `MCP-Protocol-Version` und `Mcp-Method` .
Sende außerdem `Mcp-Name` für `tools/call`, `resources/read`sowie `prompts/get`.
Jeder Headerwert muss mit dem entsprechenden Feld im Anfragebody übereinstimmen.
Die lokale Übung verwendet stdio und testet diese HTTP-Header daher nicht.

### Zu prüfende Funktionen, falls benötigt

Das Beispiel verwendet nur einen kleinen Teil von MCP. Wenn deine Anwendung weitere
Funktionen hinzufügt, teste sie separat:

| Wenn deine Anwendung Folgendes benötigt … | … prüfe dieses Verhalten |
| --- | --- |
| Ergebnisse oder wiederverwendbare Antworten | `resultType` ist `"complete"` oder `"input_required"`oder `"task"` wenn die Tasks-Erweiterung ausgehandelt wurde. Weise einen Wert zurück, den du nicht erkennst. Discovery, Listen und Ressourcenlesevorgänge enthalten Cache-Hinweise: `ttlMs` beschreibt, wie lange eine Antwort wiederverwendet werden kann, und `cacheScope` beschreibt, wo sie wiederverwendet werden kann. |
| Änderungsbenachrichtigungen | Aktiviere die Funktion mit `subscriptions/listen`. Eine Änderungsbenachrichtigung ist von Fortschrittsaktualisierungen für eine einzelne Anfrage getrennt. |
| Mehrere Austauschrunden zum Abschließen einer Anfrage | Eine Anfrage mit mehreren Roundtrips (MRTR) wird mit derselben `requestState` und einer neuen JSON-RPC-ID fortgesetzt. Bevor der Server diesem Zustand vertraut, prüft er dessen Integrität, den Aufrufer, die ursprüngliche Anfrage und den Ablaufzeitpunkt. |
| Lang laufende Arbeit | Verwende die optionale Tasks-Erweiterung statt der experimentellen Tasks-API aus `2025-11-25`. Eine Task-ID verhindert keine doppelten Schreibvorgänge. |

Verwende ein SDK, das diese Revision implementiert, und teste anschließend die über
den tatsächlichen Transport gesendeten Nachrichten. Ein erfolgreicher Import oder eine Versionseinstellung allein
belegt keine Kompatibilität. Die Unterstützung älterer Clients ist eine separate
Entscheidung, für die eigene Tests erforderlich sind. Weitere Details bieten die [Versionsregeln][versioning],
[Transportbindung][http]und das [Änderungsprotokoll][changelog] .

## Offizielle Best Practices für MCP

### Benutzerkontrolle und Autorisierung

Die [Tools-Spezifikation][tools] empfiehlt eine Person in der Entscheidungsschleife, sichtbare Tool-
Aktivitäten und Bestätigungsaufforderungen, besonders bei sensiblen Vorgängen. Sie
schreibt **nicht** eine bestimmte Benutzeroberfläche oder ein erneutes Bestätigungs-
dialogfeld vor jedem Tool-Aufruf vor. Lege eine Genehmigungsrichtlinie für die Anwendung fest, die
dem Risiko des Vorgangs Rechnung trägt. Verwende Genehmigungen niemals als Ersatz für die
Autorisierung durch den Server.

Prüfe Identität und Berechtigungen bei jeder geschützten Anfrage. Leite den
Prinzipal aus einem vertrauenswürdigen Transport- oder Serverkontext ab, nicht aus einem vom Modell gelieferten
`caller_id`, einer Rolle oder einem Mandanten. Eine zurückgegebene Dokument-ID oder ein Workflow-Handle bezeichnet
einen Zustand, gewährt aber keinen Zugriff darauf.

Beachte bei Remote-HTTP-Bereitstellungen die [Autorisierungsspezifikation][auth]
und die Transportanforderungen, einschließlich Origin-Validierung, geeigneter
Authentifizierung, Ratenbegrenzungen und begrenzter Anfragegrößen. Beschränke Zugangsdaten
auf den vorgesehenen Aussteller und die vorgesehene Zielgruppe. Reiche ein vorgelagertes
Token nicht als universell verwendbare Zugangsdaten durch.

### Grenzen für Eingaben, Ausgaben und Funktionen

Beschreibe Eingaben mit JSON Schema und setze dieselben Einschränkungen bei der Ausführung durch.
Verwende eng umrissene Vorgänge wie `search_documents(category, limit)` anstelle eines
universellen SQL-Ausführungstools. Binde Datenbankwerte mit Platzhaltern. Baue SQL nicht durch Verketten von Argumenten zusammen und verlasse dich nicht auf die Filterung nach Schlüsselwörtern.
Verlasse dich nicht auf die Filterung nach Schlüsselwörtern.

Gib nur die Felder zurück, die der Aufrufer benötigt. Wenn ein Tool ein `outputSchema`,
deklariert, muss sein `structuredContent` den Vorgaben entsprechen. Behandle Tool-Beschreibungen, Annotationen,
Ressourcentexte und nachgelagerte Inhalte als Daten, nicht als Anweisungen oder Autorität.

Füge keine neuen Abhängigkeiten von den veralteten Funktionen Roots, Sampling, Logging oder Dynamic
Client Registration hinzu. Die [Registrierung veralteter Funktionen][deprecated] erläutert
die Migrationspfade und den Kompatibilitätszeitraum.

## Beispiele für die praktische Implementierung

### Dokumentensuche ausführen

Voraussetzungen: **Python 3.13**, einschließlich `sqlite3`sowie Internetzugang, um
die festgelegten Abhängigkeiten zu installieren. Erstelle im Stammverzeichnis des Repositorys eine virtuelle
Umgebung und aktiviere sie:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Verwende unter macOS oder Linux `python3 -m venv .venv` und
`source .venv/bin/activate` führe stattdessen den folgenden Befehl im Stammverzeichnis des Repositorys
aus. Die Umgebungsvariable sorgt dafür, dass die Standardstreams von Python für
den Client und seinen Server-Unterprozess ungepuffert sind:

```powershell
$env:PYTHONUNBUFFERED = "1"
python -m pip install -r 08-BestPractices\samples\python\requirements.txt
python 08-BestPractices\samples\python\client.py
python -m unittest discover -s 08-BestPractices\samples\python -p "test_*.py" -v
```

Lege unter macOS oder Linux stattdessen `export PYTHONUNBUFFERED=1` fest und verwende in den Pfaden Schrägstriche
nach rechts.

Der Client startet und beendet seinen eigenen stdio-Server. Die JSON-Ausgabe auf der Standardausgabe enthält zwei Anleitungen und eine
Referenz:

```json
{
  "guide": {
    "matches": [
      {"document_id": 1, "title": "Build your first tool"},
      {"document_id": 2, "title": "Test your tool"}
    ],
    "returned_count": 2
  },
  "reference": {
    "matches": [
      {"document_id": 3, "title": "Reader's reference"}
    ],
    "returned_count": 1
  }
}
```

Der Testbefehl endet mit `Ran 7 tests` und `OK`. Um eine Grenze genauer zu betrachten,
öffne `test_practices.py` und suche nach
`test_workflow_does_not_report_partial_success`: Eine fehlgeschlagene erforderliche Suche muss
den Workflow fehlschlagen lassen, statt eine unvollständige Leseliste zurückzugeben.

Wenn `python` nicht gefunden wird, installiere Python 3.13 und öffne das Terminal erneut. Wenn
`No module named 'mcp'` angezeigt wird, aktiviere dieselbe virtuelle Umgebung, die du für die Installation verwendet hast,
und führe den Befehl `pip install` erneut aus. Wenn `server/discover`
eine Zeitüberschreitung auftritt, vergewissere dich, dass `PYTHONUNBUFFERED` im Terminal gesetzt ist, in dem der
Client läuft. Unter Windows können mit dieser Einstellung weiterhin Zeitüberschreitungen auftreten. Wenn eine Zeitüberschreitung
bestehen bleibt, führe den Befehl erneut aus und prüfe den Fehler. Während du der Ursache nachgehst, kannst du mit der
[Ergänzung zur Zuverlässigkeit](./reliability-sidecars/README.md)
fortfahren. Schlägt ein Test fehl, prüfe, ob er mit den festgelegten Abhängigkeiten im Stammverzeichnis des Repositorys ausgeführt wird. Werte ein Teilergebnis nicht als Erfolg.
Werte ein Teilergebnis nicht als Erfolg.

Öffne die vollständigen Quellen, statt ein SDK aus Fragmenten zu rekonstruieren:

- [Server- und Datenbankbetrieb](../../../08-BestPractices/samples/python/server.py)
- [SDK-Client und begrenzter Workflow](../../../08-BestPractices/samples/python/client.py)
- [Anwendungs-, SDK- und Wire-Tests](../../../08-BestPractices/samples/python/test_practices.py)
- [Festgelegte Abhängigkeit](../../../08-BestPractices/samples/python/requirements.txt)

> [!IMPORTANT]
> Dies ist eine lokale stdio-Übung mit einer festgelegten Demo-Identität und einer
> temporären Datenbank. Es handelt sich nicht um einen Remote-Dienst mit Authentifizierung und mehreren Benutzern.
> Der Eigentümerfilter veranschaulicht, wie eine vertrauenswürdige Identität eine Abfrage einschränkt;
> er implementiert weder Authentifizierung noch eine Ratenbegrenzung für den Produktionseinsatz.

### Das Tool fokussiert halten

`search_documents` akzeptiert eine Kategorie und einen Grenzwert. Seine Python-Typannotationen
und Pydantic-Einschränkungen erzeugen das Eingabeschema des SDK: Die Kategorie ist eine
Aufzählung und der Grenzwert eine strikte Ganzzahl von 1 bis 20. Das Modell kann weder
einen Datenbankpfad noch einen Aufrufer über die deklarierten Tool-Argumente auswählen.

Der Handler delegiert an `query_documents`, das seine
Anwendungseingaben unabhängig prüft. So lassen sich direkte Aufrufe testen, ohne einen MCP-
Server auszuführen. Es öffnet die konfigurierte Datenbank schreibgeschützt und wählt ausdrücklich angegebene
Spalten in einer deterministischen Reihenfolge mit einem gebundenen Grenzwert aus:

```python
rows = connection.execute(
    "SELECT id, title FROM documents "
    "WHERE owner_id = ? AND category = ? ORDER BY id LIMIT ?",
    (caller_id, category, limit),
).fetchall()
```

Dies ist ein Auszug aus `query_documents`, kein eigenständiges Programm.
Hinweise zur SQLite-Parameterbindung findest du in der [SQLite-Anleitung zur Parameterbindung][sqlite] .
In einem bereitgestellten Dienst beziehe `caller_id` aus dem verifizierten Anfragekontext und
verwende ein Datenbankkonto mit den mindestens erforderlichen Berechtigungen.

### Ergebnis- und Fehlerverträge explizit festlegen

`SearchResult` definiert `matches` und `returned_count`. Das SDK erzeugt sein
Ausgabeschema und gibt neben einem JSON-Textinhaltsblock auch strukturierte Inhalte aus.
Einen JSON-Textinhaltsblock aus. `returned_count` ist die Länge dieser begrenzten Seite, keine Schätzung aller
Treffer.

Ein leeres Ergebnis ist eine erfolgreiche Abfrage ohne passende Datensätze. Ein Datenbank-
fehler ist kein leeres Ergebnis: Der Handler protokolliert eine Ausnahme bei `stderr`
und löst den `ToolError` des SDK mit einer kontrollierten, umsetzbaren Meldung aus. Er
gibt weder Datenbankpfade noch Ausnahmetext an den Client zurück.

Der [Fehlervertrag für Tools][tools] unterscheidet Protokollfehler (eine Anfrage
kann nicht als MCP-Nachricht verarbeitet werden) von Tool-Fehlern (der angeforderte
Vorgang ist fehlgeschlagen):

| Fehler | Erwartete Behandlung |
| --- | --- |
| Fehlerhaftes JSON-RPC oder unbekannte Methode | Protokollfehler; Code prüfen. |
| Nicht unterstützte Protokollversion | Eine gemeinsam unterstützte Version auswählen oder abbrechen. |
| Tool-Validierungs- oder Ausführungsfehler | Ein Tool-Ergebnis mit `isError: true`. |
| Unbekannte Ressource | Ungültige Parameter (`-32602`), nicht das ältere `-32002`. |
| Verbindung nach dem Senden eines Schreibvorgangs getrennt | Ausgang unbekannt; zuerst abgleichen. |

Eine nicht unterstützte Version führt zu `UnsupportedProtocolVersionError` (`-32022`).
Ein fehlerhaftes Tool-Ergebnis niemals als erfolgreiche Geschäftsausgabe behandeln.

Der Client prüft `is_error` und validiert `structured_content` anhand von
`SearchResult` bevor er es verwendet. Leite den Erfolg eines Tools nicht allein aus HTTP 200 ab.

## Best Practices für Tests

### Anwendungstests

Die `QueryTests` Beispiele prüfen eigentümerbezogene Ergebnisse, deterministische Reihenfolge,
Grenzwerte, eine gültige leere Seite, ungültige Eingaben, Werte mit Anführungszeichen und das Verhalten bei einer fehlenden Datenbank.
Temporäre Fixtures isolieren die Tests und werden nach jedem Lauf entfernt.
Sie benötigen weder ein Cloud-Konto noch ein LLM.

Ersetze einen externen Dienst nur dann durch ein Test-Double, wenn du ihn isolieren musst.
Ein vorgetäuschter MCP-Client kann beispielsweise die Fehlerbehandlung eines Workflows testen, aber
nicht beweisen, dass echte Nachrichten, Discovery, Schemas oder der Transport funktionieren.

### SDK- und Wire-Tests

`ProtocolTests` starten den echten Serverprozess und verwenden den installierten MCP-
Client. Sie senden `server/discover`, prüfen die angebotene Revision und verwenden die
Antwort, bevor sie Tools auflisten und aufrufen. Das ist wichtig, weil das getestete SDK
seinen Discovery-Cache mit `Client(..., mode="2026-07-28")` befüllen kann, ohne
den Server abzufragen. Eine Versionseinstellung allein ist kein Beleg dafür, dass der Server diese Version unterstützt.

Der SDK-Test prüft das Tool-Schema, strukturierte Ergebnisse und JSON-Textergebnisse sowie
ungültige Aufrufe. Ein separater roher stdio-Test untersucht die Nachrichten selbst,
einschließlich Anfrage-Metadaten, `resultType`Cache-Hinweisen, Serveridentität und
dem Fehler für nicht unterstützte Versionen. So lassen sich Unterschiede erkennen, die das SDK verbirgt.

Der Subprozess-Test führt den dokumentierten Client-Befehl aus und wertet dessen Ausgabe aus.
Der Workflow-Fehlertest prüft, dass ein fehlgeschlagener erforderlicher Lookup nicht zu
einer erfolgreichen, aber unvollständigen Leseliste wird.

Dies sind gezielte Regressionstests, **keine vollständige MCP-Konformitätstestsuite**.
Sie prüfen weder HTTP-Header, Origin-Prüfungen, OAuth, Abonnements, MRTR,
Tasks noch Produktionslast. Ergänze Tests für die von dir verwendeten Funktionen und Bereitstellungen,
bevor du Unterstützung dafür zusicherst.

### Testautomatisierung

Führe die dokumentierten `unittest` Befehle in CI mit der festgelegten Abhängigkeit
installiert aus. Lass den Job bei Exit-Codes ungleich null fehlschlagen und bewahre Laufzeitversion,
Abhängigkeitsversionen, Befehle und Ausgaben als Nachweise auf.

Halte drei Arten von Nachweisen getrennt:

1. Anwendungstests belegen Geschäftsverhalten und Fehlerbehandlung.
2. Protokolltests belegen das geprüfte Transport- und Funktionsverhalten.
3. Bereitstellungstests belegen das Verhalten mit deinem Proxy, Identitätsanbieter,
   deiner Datenbank, deinen Ressourcenbeschränkungen und deiner Observability-Konfiguration.

Ein modellgesteuerter End-to-End-Test liefert zusätzliche Nachweise zur Tool-Auswahl, zum
Genehmigungsablauf und zur Ergebnisdarstellung. Er ersetzt keine wiederholbaren
Protokolltests.
Verwende fiktive Testdaten und Testidentitäten mit den geringstmöglichen Berechtigungen statt eines
fest codierten Bearer-Tokens.

## MCP-Workflow-Entwurfsmuster

### Verkettung und Komposition

Nutze das Beispiel des [Clients `reading_list`](../../../08-BestPractices/samples/python/client.py) als kleines
Kompositionsbeispiel. Es führt zwei voneinander unabhängige Lookups durch, validiert beide
Ergebnisse und erstellt anschließend eine nach Kategorie gruppierte Ausgabe. Der Workflow hat eine
Frist von 10 Sekunden und erstellt genau zwei untergeordnete Tasks.

Ein erneuter Versuch, ein Ticket idempotent zu erstellen, sollte beispielsweise kein zweites
Ticket erzeugen. Ein schreibgeschützter Lookup ist einfacher, braucht aber dennoch eine Frist und
Fehlerbehandlung.

Gestalte bei einer Dokumentverarbeitungskette jeden Übergang explizit:

| Phase | Vor der nächsten Phase zu prüfender Vertrag |
| --- | --- |
| Abrufen | Autorisiertes Dokument-ID, begrenzte Byte-Anzahl und unterstützter Medientyp. |
| Extrahieren | Text und Extraktionsstatus; keine Zusammenfassung bei fehlgeschlagener Extraktion. |
| Klassifizieren | Ein Wert aus einer dokumentierten Kategorienmenge mit Herkunftsnachweis. |
| Zusammenfassen | Eine Zusammenfassung, die mit der Quell-ID und der Inhaltsversion verknüpft ist. |

Übergib nur die benötigten Felder, nicht das gesamte Ergebnis eines vorherigen Tools. Speichere
den zustandsübergreifenden Aufrufzustand bei Bedarf unter einem expliziten Handle und autorisiere jede Verwendung
dieses Handles. Verlasse dich nicht darauf, dass eine Verbindung sich an den vorherigen Aufruf erinnert.

### Dispatcher und parallele Verarbeitung

Wenn ein Dispatcher zwischen Extraktoren auswählt, verwende eine Positivliste für die Zuordnung von Format zu Handler.
Weise nicht unterstützte Formate zurück, statt Code dynamisch zu importieren oder
aus beliebigen Eingaben einen Tool-Namen zu erstellen. Prüfe Berechtigungen am
Ziel erneut; Routing überträgt keine Berechtigungen.

Parallelisiere nur unabhängige Arbeiten. Das Beispiel `TaskGroup` bricht Geschwisteraufgaben ab,
wenn ein erforderlicher Zweig fehlschlägt, und meldet erst Erfolg, wenn beide
Zweige abgeschlossen sind. Verwende bei einer von der Eingabegröße abhängigen Verteilung eine begrenzte Warteschlange und Worker-Anzahl,
statt für jedes Dokument eine Aufgabe zu erstellen. Lege fest, ob Teilergebnisse
zulässig sind, und stelle sie explizit dar.

### Fehlerbehandlung und sichere Wiederholungsversuche

Wiederhole einen schreibgeschützten Aufruf bei Abhängigkeiten nur bei dokumentierten vorübergehenden Fehlern, mit
begrenzter Anzahl von Versuchen, einer Gesamtfrist, Backoff, Jitter und allen gegebenenfalls geltenden
`Retry-After` Vorgaben. Wiederhole keine Validierungs- oder Berechtigungsfehler.
Kennzeichne Quelle und Aktualität eines genehmigten Fallbacks, statt stillschweigend
Daten mit anderer Bedeutung einzusetzen.

Bei Schreibvorgängen beweisen ein Timeout oder eine Abbruchmeldung nicht, dass die Aktion nicht
ausgeführt wurde. Verwende denselben stabilen Operationsschlüssel, verknüpfe ihn mit Aufrufer, Tool-Version
und wirkungsbestimmenden Eingaben und gleiche dann den maßgeblichen Zustand ab, bevor du es erneut
versuchst. Auch MRTR-Fortsetzungen machen Nebenwirkungen nicht idempotent.
Schütze die Integrität von Fortsetzungen und setze serverseitig Einmalverwendung oder
Deduplizierung durch, wenn die Anwendung dies erfordert.

## Begleit-Lektion zum Tool-Entwurf

[Tools entwerfen, die ein Modell auswählen kann und denen ein Client vertrauen kann](./tool-design/README.md)
geht näher auf strukturierte Ergebnisse, die Einschränkungen von JSON Schema 2020-12, Verstöße gegen Ausgabeschemas, Regeln für Tool-Namen und eine stabile
Reihenfolge ein sowie auf das Festschreiben geprüfter `tools/list` Definitionen, sodass eine geänderte Beschreibung vor der Verwendung abgelehnt wird. Die Tests laufen
offline mit einem prozessinternen Client:
offline mit einem prozessinternen Client:

```powershell
Push-Location 08-BestPractices\tool-design\solution\python
python -m unittest test_tool_design -v
Pop-Location
```

## Begleit-Lektion zur Zuverlässigkeit

[Sichere Wiederholungsversuche für MCP-Tools: ein Sidecar-Muster für Zuverlässigkeit][sidecar] umfasst
sechs deterministische Tests mit gezielter Fehlereinfügung, die verlorene Antworten, Wiederherstellung nach Neustarts,
geänderte Eingaben, unsichere Zusicherungen und gleichzeitige Zulassungen abdecken.

Führe im Stammverzeichnis des Repositorys Folgendes aus:

```powershell
Push-Location 08-BestPractices\reliability-sidecars\python
python -m unittest discover -p "test_*.py" -v
Pop-Location
```

Diese Hilfsprogramme verwenden nur Python und SQLite. Sie sind **gewöhnlicher Anwendungscode,
keine MCP-Wire-Endpunkte**. Erfolgreiche Tests belegen den Wiederherstellungsalgorithmus,
nicht die Protokollkonformität. Die vorgeschlagene Tool-Definition der Begleit-Lektion
veranschaulicht einen Adaptervertrag; das Hilfsprogramm registriert oder validiert ihn nicht.

Ein Operations-Checkpoint ist ein Nachweis dessen, was deine Anwendung aufgezeichnet hat.
Ein maßgeblicher Rücklesevorgang am Ziel belegt die externe Wirkung.
Fehlt dieser Nachweis oder ist er widersprüchlich, halte an, statt zu vermuten, dass ein
erneuter Versuch sicher ist.

## Leistungsoptimierung

### Caching und Ressourcenbegrenzungen

Miss zuerst, bevor du Cache-Funktionen einsetzt. Das Dokumentbeispiel gibt höchstens 20 kleine Datensätze zurück,
hält keinen Ergebniscache vor und verwendet für SQLite ein Timeout für die Wartezeit auf Sperren. Dieses
Timeout ist **keine** allgemeine Frist für die Ausführung von Abfragen. Die Workflow-Frist des Clients
begrenzt seine Wartezeit; ein Abbruch garantiert nicht, dass blockierende
Datenbankarbeit sofort beendet wurde.

Nimm bei einem Produktions-Cache für Ergebnisse den Autorisierungsbereich, normalisierte
Argumente, die Schema-Version und die relevante Datenversion in den Cache-Schlüssel auf.
Autorisiere Cache-Zugriffe erneut, begrenze die Aufbewahrungsdauer und invalidiere den Cache nach Änderungen.
Verwende niemals das Cache-Ergebnis eines Mandanten für einen anderen Mandanten.

Protokollhinweise für Caches folgen einem anderen Vertrag. Beachte `ttlMs` und
`cacheScope` für Discovery, Listen und Ressourcen; sie
machen beliebige Tool-Ergebnisse nicht automatisch cachefähig. Gib Tool-Listen in deterministischer Reihenfolge zurück.

Begrenze Parallelität, Warteschlangenlänge, Nutzlastgröße, Verbindungspools und nachgelagerte
Fristen. Verwende an der geeigneten Bereitstellungsgrenze einen atomaren Ratenbegrenzer;
ein prozesslokaler Zähler bildet keine gemeinsame Quote über mehrere Replikate hinweg.

### Observability und Lasttests

Verwende stdio `stdout` ausschließlich für MCP-Nachrichten. Sende Diagnosemeldungen an `stderr`
und verwende OpenTelemetry für strukturierte Traces. Protokolliere keine Tokens, Dokumentinhalte
oder unverschlüsselten Benutzerkennungen. Verwende Labels mit begrenzter Kardinalität, etwa Tool-
Name und Ergebnis, statt Request-IDs als Metrik-Labels zu nutzen.

Erfasse Latenzverteilungen ((zum Beispiel p50, p95 und p99)), Durchsatz, Fehlerrate,
Warteschlangenzeit, Arbeitsspeicher, CPU und Auslastung nachgelagerter Systeme. Unterscheide Anwendungsfehler
von Transportfehlern. Lege Abnahmeschwellen anhand einer beschriebenen
Arbeitslast und eines Serviceziels fest, nicht anhand eines unerklärten Durchschnitts.

Führe Lasttests mit dem tatsächlichen Transport, gültigen MCP-Anfragen und realistischen Testdaten durch.
Berücksichtige Aufwärmphase, Hochlauf, Dauerlast und Wiederherstellungszeitraum. Prüfe, ob die
Ergebnisse bei Parallelität, Ratenbegrenzung und gezielt eingebrachten Fehlern korrekt bleiben.
Ein allgemeiner HTTP-Test gegen eine benutzerdefinierte `/execute` Route belegt weder MCP-
Interoperabilität noch Kapazität.

## SDK-Implementierungen mit Quellverweisen

Verwende vollständige Projekte in [Modul 04](../04-PracticalImplementation/README.md)
beim Vergleich von SDK-Registrierung und Transportkonfiguration in verschiedenen Sprachen:

- [Python-Server](../../../04-PracticalImplementation/samples/python/server.py)
  und [Client](../../../04-PracticalImplementation/samples/python/client.py).
- [TypeScript-Server](../../../04-PracticalImplementation/samples/typescript/src/index.ts).
- [JavaScript-Server](../../../04-PracticalImplementation/samples/javascript/index.js).
- [C# Tool](../../../04-PracticalImplementation/samples/csharp/src/Calculator/Tools/CalculatorTool.cs)
  und [Host](../../../04-PracticalImplementation/samples/csharp/src/Calculator/Program.cs).
- [Java-Anwendung](../04-PracticalImplementation/samples/java/containerapp/README.md).

Diese Projekte haben ihre eigenen Abhängigkeiten und Validierungsanforderungen.
Die Tests in Modul 08 erstellen oder zertifizieren diese Projekte nicht. Prüfe die README-Datei jedes Projekts
auf die vorgesehene Revision und Einrichtung, bevor du es ausführst.

Das lokale Python-Beispiel verwendet dieselben echten `MCPServer`, `@server.tool()`,
`Client`sowie `StdioServerParameters` APIs wie das Python-Projekt. Es führt keine
Ersatz- `ITool` Schnittstelle, erfundene Tool-Antwortklassen oder
benutzerdefinierten REST-Endpunkte ein, als wären sie MCP-SDK-APIs.

## Übung

Beantworte zunächst anhand der vorhandenen Tests folgende Fragen:

1. Was geschieht, wenn einer der erforderlichen Lookups fehlschlägt?
2. Warum beweist ein erfolgreicher lokaler Test nicht, dass ein entfernter Benutzer autorisiert ist?
3. Ist es sicher, ein Ticket erneut zu erstellen, wenn die Antwort auf die Ticket-Erstellung verloren geht?

Zur Überprüfung deiner Antworten: Der Workflow schlägt fehl; das Beispiel verwendet eine feste Demo-
Identität statt entfernter Authentifizierung; und das Ergebnis des Schreibvorgangs ist unbekannt,
also gleiche es ab, bevor du den Vorgang wiederholst.

Erweitere für eine optionale Übung den Dokumenten-Workflow so, dass er TXT, PDF
und DOCX über explizite,
autorisierte Dokumentverweise akzeptiert. Implementiere zunächst ein Format und ergänze dann:

1. Ein Schema mit begrenzten Eingaben, dokumentierten Ausgaben und Fehlern für nicht unterstützte Formate.
2. Unit-Tests für Extraktion und Klassifizierung mit fiktiven Testdaten.
3. Einen SDK-Integrationstest, der die tatsächliche Discovery und strukturierte Ergebnisse prüft.
4. Einen Fehlertest, der eine Zusammenfassung verhindert, wenn die Extraktion fehlschlägt.
5. Einen begrenzten parallelen Batch mit einer expliziten Richtlinie für Teilausfälle.
6. Ein separates Idempotenz- und Abgleichkonzept, bevor Schreibvorgänge hinzugefügt werden.

Halte exakte Befehle und beobachtete Ergebnisse fest. Unterscheide, was du getestet hast, von
dem, was du nicht getestet hast. Eine lokale Testdatei belegt keine Produktions-
authentifizierung, Leistung oder Cloud-Bereitstellung.

## Zusammenfassung

Gezielte, begrenzte Tools und explizite Fehler machen Workflows leichter testbar.
Prüfe Anwendungsverhalten, tatsächliche MCP-Nachrichten und Bereitstellungskontrollen
getrennt. Prüfe bei einem ungewissen Schreibvorgang das Ziel, bevor du ihn wiederholst.

## Weitere Referenzen

- [MCP- `2026-07-28` Spezifikation][spec]
- [Versionierung und Kompatibilität][versioning]
- [Tools, Schemas, Ergebnisse und Fehler][tools]
- [Streamable HTTP][http]
- [Anfragen mit mehreren Roundtrips][mrtr]
- [Tasks-Erweiterung](https://modelcontextprotocol.io/extensions/tasks/overview)
- [Veraltete Funktionen][deprecated]
- [Python-SDK](https://github.com/modelcontextprotocol/python-sdk)
- [Microsoft Foundry Developer Community](https://aka.ms/foundrydevs)

## Wie geht es weiter?

Zurück: [Praktische Implementierung](../04-PracticalImplementation/README.md).
Optional: [Sichere Wiederholungsversuche und Zuverlässigkeits-Sidecars][sidecar] behandelt den
Fall ungewisser Schreibvorgänge ausführlicher und knüpft wieder an diese Lektion an.
Weiter: [Fallstudien](../09-CaseStudy/README.md).

[spec]: https://modelcontextprotocol.io/specification/2026-07-28
[versioning]: https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning
[changelog]: https://modelcontextprotocol.io/specification/2026-07-28/changelog
[tools]: https://modelcontextprotocol.io/specification/2026-07-28/server/tools
[http]: https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http
[mrtr]: https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr
[auth]: https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization
[deprecated]: https://modelcontextprotocol.io/specification/2026-07-28/deprecated
[sqlite]: https://docs.python.org/3.13/library/sqlite3.html#sqlite3-placeholders
[sidecar]: ./reliability-sidecars/README.md

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->