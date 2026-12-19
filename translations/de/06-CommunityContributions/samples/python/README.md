# Beitragsbeispiel für lokales CSV

Diese Lektion richtet sich an [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Niveau:** Mittelstufe. **Geschätzte Dauer:** 45–90 Minuten, Setup und
Abhängigkeitsdownloads nicht eingerechnet.

Dieser im Rahmen des Lehrplans erstellte Server verwendet das offizielle Python-SDK, um
einen nützlichen Beitrag ohne Datenbank, Modell, API-Schlüssel oder Netzwerkdienst zu demonstrieren.
Er verwendet `mcp==2.3.0` und CPython `3.13.17`. Die Mindestversion von Python für das SDK
ist 3.10; andere Laufzeitumgebungen wurden für dieses Beispiel nicht vollständig geprüft.

## Das werden Sie tun

Starten Sie einen Client, der einen lokalen Server startet, dessen Tool entdeckt und ihn bittet,
CSV zusammenzufassen, zu filtern und umzuwandeln (durch Kommas getrennte Werte) Text. Ändern Sie dann
den Filter des Clients und sagen Sie das Ergebnis voraus. Sie benötigen grundlegende Kenntnisse in Python, JSON,
Terminal und MCP-Tool-Aufrufen aus der
[Community-Lektion](../../README.md).

Sie benötigen eine lokale Kopie dieses Repositorys, CPython `3.13.17`, ein Terminal
und Netzwerkzugriff, um die festgelegten Pakete zu installieren. Ein Konto oder API-Schlüssel ist
nicht erforderlich. Verwenden Sie synthetische Daten: Geben Sie keine persönlichen oder vertraulichen CSV-Daten in
Beispielcode, öffentlichen Issues oder Protokollen an.

## Einrichten und ausführen

Wechseln Sie im Stammverzeichnis des Repositorys in das Beispielverzeichnis und erstellen Sie eine isolierte
Python-Umgebung. Für die Paketinstallation ist Netzwerkzugriff erforderlich; zum Ausführen des
Beispiels nicht.

In Windows PowerShell mit dem ausgewählten CPython auf `PATH`:

```powershell
Set-Location 06-CommunityContributions\samples\python
python --version
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe -m pytest -q
.\.venv\Scripts\python.exe client.py
```

Unter macOS oder Linux:

```bash
cd 06-CommunityContributions/samples/python
python3.13 --version
python3.13 -m venv .venv
.venv/bin/python -m pip install -r requirements-test.txt
.venv/bin/python -m pytest -q
.venv/bin/python client.py
```

Prüfen Sie die Versionsausgabe, bevor Sie fortfahren. Die Tests und der Client wurden unter
Linux mit CPython `3.13.17`ausgeführt. Die genauen Schritte zum Erstellen einer frischen virtuellen Umgebung und
CPython `3.13.17` unter macOS und Windows sind **NICHT VERIFIZIERT** worden, da sie nicht
ausgeführt wurden. Unter Windows mit CPython `3.13.14`traten gelegentlich Zeitüberschreitungen bei der Erkennung und beim
Herunterfahren auf; diese deuten nicht zwangsläufig auf einen Einrichtungsfehler hin.
Für die reine Laufzeitnutzung installieren Sie `requirements.txt` stattdessen; der Testbefehl
benötigt `requirements-test.txt`.

Der Client startet `csv_server.py` mit demselben Interpreter und sendet echte
`server/discover`, überprüft und übernimmt dessen Ergebnis, listet das Tool auf und ruft alle
drei Vorgänge auf. Er verwendet die aktuelle Revision; er fällt nicht auf einen
veralteten Initialisierungs-Handshake zurück. Fehler werden weitergegeben und nicht
als erfolgreiche Ergebnisse ausgegeben. Der Server schreibt Protokollnachrichten nur nach stdout;
SDK-Diagnosen werden nach stderr geschrieben.

Die JSON-Ausgabe enthält `protocol: "2026-07-28"`, ein Tool namens
`csv_processor`, eine Zusammenfassung mit `rowCount: 2`, einen Filter, der Grace in
New York zurückgibt, sowie zwei umgewandelte Datensätze. `supported_versions` ist die tatsächliche
vom Server angekündigte Liste und nicht die fest codierte Annahme, dass er
nur eine Revision unterstützt.

## Einen anderen Filter ausprobieren

1. Öffnen Sie `client.py` in einem Texteditor. Suchen Sie nach `filter_value="York"` und ändern Sie
   `York` in `London`. Speichern Sie die Datei.
2. Führen Sie den Client im Beispielverzeichnis mit demselben Interpreter erneut aus:
   `.\.venv\Scripts\python.exe client.py` in PowerShell oder
   `.venv/bin/python client.py` unter macOS/und Linux.
3. Erwarten Sie in `results.filter`, dass `filteredRowCount` den Wert `1` und `data` den Wert
   enthält: Ada in London statt Grace in New York. Die Zusammenfassung und
   die Umwandlung enthalten weiterhin beide Datensätze.
4. Ändern Sie `London` zurück in `York` und speichern Sie die Datei. Führen Sie den Client und die Tests erneut aus, um
   das ursprüngliche Beispiel wiederherzustellen und zu überprüfen.

Warum stimmte der Filter mit London überein? Er prüft, ob der Filterwert
als literale, groß-/kleinschreibungssensitive Teilzeichenfolge im Feld `city` vorkommt.

## Fehlerbehebung

- **Die Python-Version weicht ab oder der Befehl wurde nicht gefunden:** Installieren Sie CPython
  `3.13.17` und stellen Sie sicher, dass sich der Interpreter mit Versionsangabe im PATH Ihres Terminals befindet.
  Erstellen Sie die virtuelle Umgebung mit diesem Interpreter neu.
- **Die Paketinstallation schlägt fehl:** Prüfen Sie den Netzwerkzugriff und führen Sie den Installationsbefehl
  in diesem Verzeichnis erneut aus. Die Testanforderungen installieren ebenfalls das SDK.
- **`No module named mcp` oder `pytest`:** Verwenden Sie Python aus der virtuellen Umgebung
  wie oben gezeigt, und installieren Sie `requirements-test.txt` in dieser Umgebung.
- **`server/discover` läuft in eine Zeitüberschreitung:** Prüfen Sie, ob die virtuelle Umgebung die
  dokumentierte Python-Version und die dokumentierten Abhängigkeiten verwendet, und versuchen Sie es erneut. Der Client wartet
  zehn Sekunden auf eine Antwort; ein langsamer Serverstart kann diese Grenze überschreiten.
- **Ein Fehler zu CSV-Kopfzeilen oder zur Zeilenbreite:** Verwenden Sie eindeutige, nicht leere Kopfzeilen
  und dieselbe Anzahl von Feldern in jeder Zeile. Beachten Sie die unten aufgeführten Grenzwerte.
- **Der Client oder die Tests schlagen nach dem Filterexperiment fehl:** Stellen Sie `York` in
  `client.py`wieder her; der Test für den dokumentierten Client erwartet das ursprüngliche Beispiel.

## Tool-Vertrag

Für alle Aufrufe sind `csv_data` (CSV-Text) und `operation`.

| Vorgang | Zusätzliche Argumente | Strukturiertes Ergebnis |
| --- | --- | --- |
| `summary` | Keine | Spalten, Anzahl und die ersten fünf Beispielzeilen |
| `filter` | `filter_column`, `filter_value` | Anzahl und passende Datensätze |
| `convert` | Keine | `columns`, `rowCount`, alle Zeilen in `data` |

Die Zusammenfassungsfelder sind `columns`, `columnCount`, `rowCount`und `sampleRows`.
Die Filterfelder sind `originalRowCount`, `filteredRowCount`und `data`.

Die Filterung sucht nach einer groß-/kleinschreibungssensitiven **literalen Teilzeichenfolge** Übereinstimmung, nicht nach einem regulären
Ausdruck. Ein leerer Filterwert stimmt mit jeder Zeile überein. Filterargumente bei
anderen Vorgängen führen zu Fehlern. Bei der Umwandlung bleiben Werte Zeichenfolgen,
auch Bezeichner wie `"001"`. Eine CSV-Datei, die nur eine Kopfzeile enthält, ist gültig und liefert
keine Datenzeilen zurück.

Der Server akzeptiert höchstens 16.384 UTF-8-Bytes, 100 Datenzeilen und 32 Spalten.
Kopfzeilen müssen nicht leer und eindeutig sein, und jeder Datensatz muss dieselbe Breite wie die Kopfzeile haben.
Kommas und Zeilenumbrüche in Anführungszeichen werden unterstützt. Leere Datensätze ohne Felder
werden als Abweichung von der erwarteten Breite abgelehnt. Fehlende Eingaben, nicht unterstützte Vorgänge,
fehlerhafte CSV-Daten und überschrittene Grenzwerte führen zu sichtbaren Fehlerergebnissen des Tools.

Der Server akzeptiert keine URLs, öffnet keine Dateien, wertet keine Formeln aus und leitet
keine numerischen Datentypen ab. Die Umwandlung gibt JSON-kompatible Datensätze zurück; sie
exportiert keine Tabellenkalkulation. Dies sind Grenzwerte auf Anwendungsebene, keine Grenzwerte für
Nachrichtengröße oder Transportrate. Ein Host sollte weiterhin eingehende Nachrichten, Parallelität und
Gesamtressourcen des Prozesses begrenzen. Diese lokale Übung
demonstriert weder die Remote-Bereitstellung über HTTP noch Authentifizierung, Veröffentlichung im Registry-Verzeichnis
oder die Integration in eine Host-Benutzeroberfläche.

## Tests

`python -m pytest -q` prüft das installierte offizielle SDK mit echten Unterprozessen über
stdio statt mit einem simulierten Transport. Die Tests decken die Erkennung, das generierte Eingabeschema,
alle drei Vorgänge, literale Filterung, Felder in Anführungszeichen, beibehaltene
Zeichenfolgenwerte, leere Ergebnisse, fehlerhafte Eingaben, exakte Grenzwerte und deren
Überschreitung sowie den dokumentierten Client ab. Ein Raw-Wire-Test überprüft moderne
Metadaten, vollständige Ergebnisumschläge und die Ablehnung nicht unterstützter Versionen,
ohne `initialize`.

Es gibt keinen Kompilierungs-/oder Build-Schritt für diese Python-Quelldateien. Installation,
Imports, Tests und ein End-to-End-Clientlauf sind die relevanten ausführbaren
Prüfungen; dies ist kein Build einer paketierten Distribution.

## Referenzen

Das CSV-Verhalten ist Lehrplancode und keine integrierte MCP-Standardbibliothek.
Weitere Informationen zu den hier verwendeten SDK-APIs finden Sie unter:

- [`README.md`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/README.md):
  `MCPServer`, `@mcp.tool()`, schemabasierten Typen und dem offiziellen Paketnamen.
- [`src/mcp/server/mcpserver/server.py`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/server/mcpserver/server.py):
  Toolregistrierung und Bereitstellung über stdio.
- [`src/mcp/server/mcpserver/exceptions.py`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/server/mcpserver/exceptions.py):
  `ToolError` für sichtbare Anwendungsfehler.
- [`src/mcp/client/client.py`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/client/client.py):
  festgelegter Clientmodus und typisierte Erkennung/Auflistungs-/Aufrufergebnisse.
- [`src/mcp/client/session.py`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/client/session.py):
  `send_discover` und `adopt`.

Protokollreferenz:
[MCP-Versionierung und Kompatibilität](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning).

## Wichtigste Erkenntnisse

Der Client erkennt ein lokales Tool und ruft es mit CSV-Text auf. Der Server
gibt strukturierte Ergebnisse zurück, bewahrt Zeichenfolgen und weist ungültige Eingaben zurück.

## Wie geht es weiter?

Kehren Sie zur [Community-Lektion](../../README.md)zurück oder fahren Sie fort mit
[Lektionen aus der frühen Einführung](../../../07-LessonsfromEarlyAdoption/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->