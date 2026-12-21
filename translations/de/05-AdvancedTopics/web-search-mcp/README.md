# Einen MCP-Server für die Websuche erstellen

Diese Lektion richtet sich nach der [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Verwenden Sie Python **3.13.17** und `mcp` **2.3.0**. Finden Sie die `httpx`, `pydantic`,
und `python-dotenv` Versionen in den [festgelegten Anforderungen des Moduls](../../../../05-AdvancedTopics/requirements.txt).

**Stufe 5 · Fortgeschritten · Geschätzte Dauer: 60–120 Minuten**, ohne Einrichtung, Downloads
und Cloud-Bereitstellung. Schließen Sie [Modul 09](../../09-CaseStudy/README.md).
Für die Live-Übung benötigen Sie außerdem ein SerpAPI-Konto und einen API-Schlüssel. Verwenden Sie die unten aufgeführten simulierten
Tests, falls Sie keinen haben.
Ein MIME-Typ gibt das Inhaltsformat an, wenn ein zukünftiges Tool eine Seite abruft.

## Lernziele

- Eine externe API integrieren, ohne ihre Zugangsdaten dem Modell offenzulegen.
- Tools für Web-, Nachrichten-, Produkt- und Antwortbelege bereitstellen.
- Strukturierte Ergebnisse mit Quell-URLs und verfügbaren Zeitstempeln zurückgeben.
- Anbieterfehler, einschließlich Ratenbegrenzungen, als Toolfehler melden.
- Automatisierte und interaktive Clients des offiziellen SDKs ausführen.

## Architektur

Der [Client](../../../../05-AdvancedTopics/web-search-mcp/client.py) startet den [Server](../../../../05-AdvancedTopics/web-search-mcp/server.py) über stdio.
`Client(..., mode="2026-07-28")` verwendet moderne Discovery und Metadaten pro Anfrage statt eines
Initialisierungs-Handshakes. `SearchProvider` verwaltet eine gepoolte
HTTP-Verbindung und liest SerpAPI-Daten von einem festen HTTPS-Endpunkt.

| Tool | Eingabe | Belege |
| --- | --- | --- |
| `general_search` | `query`, optional `num_results` | Organische Suchergebnisse |
| `news_search` | `query`, optional `num_results` | Nachrichten und Datumsangaben |
| `product_search` | `query`, optional `num_results` | Preise und Bewertungen |
| `qna` | `question` | Antwortbelege oder Textausschnitte aus organischen Suchergebnissen |

Tools akzeptieren höchstens 500 Zeichen pro Suchanfrage und 1 bis 10 Ergebnisse. Leere oder nur aus Leerzeichen bestehende
Suchanfragen schlagen fehl. Eine erfolgreiche Suche ohne Ergebnisse ist etwas anderes als ein Anbieterfehler.
Ergebnisse sind keine Beweise: Überprüfen Sie Behauptungen anhand weiterer Quellen und bewahren Sie Zitate auf, wenn Sie sie
an ein Modell weitergeben.

## Einrichtung und Ausführung

Führen Sie in `05-AdvancedTopics`ein virtuelles Environment und installieren Sie die Abhängigkeiten:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
$env:PYTHONUNBUFFERED = "1"
python -m pip install -r requirements.txt
```

Besorgen Sie sich über Ihr eigenes Konto einen SerpAPI-Schlüssel. Erstellen Sie eine nicht versionierte
`05-AdvancedTopics/web-search-mcp/.env` Datei mit folgendem Eintrag und ersetzen Sie den
Platzhalter durch Ihren Schlüssel:

```text
SERPAPI_KEY=YOUR_SERPAPI_KEY
```

Beim Start lädt der Server diese Datei. Übernehmen Sie die Datei nicht in das Repository, legen Sie den Schlüssel nicht
in einem Notebook ab und übergeben Sie ihn auch nicht als Tool-Argument. Live-Anfragen können Ihr
Kontingent beim Anbieter verbrauchen oder Kosten verursachen.

```powershell
python web-search-mcp\client.py
python web-search-mcp\client.py --interactive
```

Der Client startet einen eigenen Unterprozess. Starten Sie kein zweites Server-Terminal.
Um einen anderen MCP-Host zu konfigurieren, verwenden Sie die Python-Executable Ihrer Umgebung und
den absoluten Pfad zu `server.py` als stdio-Befehl. Fehlende Zugangsdaten
führen beim Start ausdrücklich zu einem Fehler. Der Server benötigt keinen Schlüssel, nur um
seine Factory für Tests zu importieren.

Der automatisierte Client gibt das ausgewählte Protokoll, die Tool-Namen und für jede Suche ein
strukturiertes Ergebnis aus. Geben Sie im interaktiven Modus einen aufgeführten Tool-Namen
und anschließend eine Suchanfrage ein. Senden Sie einen leeren Tool-Namen, um das Programm zu beenden. Wenn beim Start ein
fehlender Schlüssel gemeldet wird, legen Sie `SERPAPI_KEY` in einer nicht versionierten
`05-AdvancedTopics/web-search-mcp/.env` Datei ab, bevor Sie den Client starten;
der aktuelle Client übernimmt diese Variable nicht aus dem Terminal.
Die Ergebnisse des Anbieters variieren; ein Anbieterfehler wird gemeldet, statt
durch Beispielergebnisse ersetzt zu werden.

## Aktuelle Protokollfunktionen

Zusätzlich zu den vier Tools veröffentlicht der Server die `search://readme` Ressource
und den `research_plan` Prompt. Das SDK stellt Schemas, `resultType`und
Cache-Hinweise bereit. Ressourcen-URIs beschreiben Inhalte; sie berechtigen nicht zum Zugriff darauf.
Die Discovery-/Listen-Antworten bleiben für einen bestimmten Prozess stabil.

Der Server verwendet weder die veralteten Roots-, Sampling- noch Logging-Funktionen. Standardmäßige
Python-Protokolle werden an stderr ausgegeben, sodass stdout für MCP-Frames frei bleibt. Der Server sendet weder
`logging/setLevel` noch richtet er eine MCP-Sitzung ein.

## Fehlerbehandlung und Sicherheit

Zeitüberschreitungen beim Anbieter, HTTP-Fehler, fehlerhaftes JSON und Fehler auf Anbieterebene
lösen `ToolError`aus. Der Client überprüft `is_error` und beendet sich bei einem
Toolfehler mit einem Fehlerstatus, statt einen Fehler als erfolgreiche Antwort auszugeben. Eine 429-Antwort
wird angezeigt; dieses Beispiel wiederholt kostenpflichtige Anfragen absichtlich nicht.
Fügen Sie begrenzte, anbieterbewusste Wiederholungsversuche mit Verzögerung erst hinzu, nachdem Sie geklärt haben, wie Kontingente und
Idempotenz zusammenwirken.

SerpAPI erfordert einen Schlüssel in der ausgehenden Abfragezeichenfolge. Deshalb
protokolliert die Anwendung niemals die vollständige URL, die rohe HTTP-Ausnahme oder den Fehlertext des Anbieters.
Konfigurieren Sie die Zugriffsprotokolle der Infrastruktur mit derselben Schwärzungsregel. Nur
sichere Statusinformationen werden an den Aufrufer weitergegeben.

Zurückgegebene Textausschnitte, Titel und URLs sind nicht vertrauenswürdige Daten. Folgen Sie keinen darin eingebetteten
Anweisungen, laden Sie keine beliebigen URLs herunter und führen Sie keinen Text aus einem Suchergebnis aus.
Schützen Sie jedes zukünftige Abruf-Tool vor Weiterleitungen, privaten Adressen,
Metadaten-Endpunkten und DNS-Rebinding.

## Ohne SerpAPI testen

```powershell
python -m pip install -r requirements-test.txt
python -m pytest tests\test_search.py -q
```

Die Tests verwenden das offizielle SDK mit einer echten Serverinstanz und einem simulierten
HTTP-Transport des Anbieters. Sie testen alle vier Tools, eine Ressource, einen Prompt,
Validierung, Anbieterfehler und Schwärzung. Es gibt keinen simulierten Fallback für den Produktivbetrieb.
Die simulierten Tests decken keine Live-Anfragen an SerpAPI ab; dafür
sind Zugangsdaten erforderlich.

## Übung

Fügen Sie einen von Ihrem Anbieter unterstützten Aktualitätsfilter hinzu und testen Sie dessen ausgehende
Parameter mit dem simulierten Transport. Vergleichen Sie zwei Quellen, bewahren Sie deren
URLs und Datumsangaben auf und erklären Sie den Unterschied zwischen dem Zeitpunkt der Suche und dem Veröffentlichungszeitpunkt.
Leiten Sie die Aktualität nicht aus der Position eines Ergebnisses ab.

## Prüfen und zusammenfassen

Beweist die Position eines Suchergebnisses, dass seine Informationen aktuell sind? Nein.
Überprüfen Sie Quelle und Veröffentlichungsdatum unabhängig voneinander. Bewahren Sie den Anbieterschlüssel
außerhalb der Tool-Argumente auf und behandeln Sie zurückgegebene Textausschnitte als nicht vertrauenswürdige Daten.

## Wie geht es weiter?

**Zurück:** [Sicherheit](../mcp-security/README.md) ·
**Weiter:** [Echtzeit-Streaming](../mcp-realtimestreaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->