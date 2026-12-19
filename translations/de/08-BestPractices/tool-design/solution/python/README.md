# Tooldesign in Python

> Diese Lektion orientiert sich an der [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Erstelle einen Bestellschalter mit Tools, zwischen denen ein Modell wählen und die ein Client
überprüfen kann, bevor er ihnen vertraut. Lies zuerst die [Lektionsübersicht](../../README.md) durch.

## Voraussetzungen und Einrichtung

Verwende Python 3.13.17. In diesem Verzeichnis:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Unter macOS/Linux aktivierst du die virtuelle Umgebung mit `source .venv/bin/activate` stattdessen.
`requirements.txt` fixiert MCP SDK 2.3.0 sowie die Pydantic- und `jsonschema`
Versionen, die dadurch festgelegt werden, damit generierte Schemas und die Hashes in
`tool_pins.json` stabil bleiben.

## Ausführen

```powershell
python -W error demo.py
python pin_tools.py --check
```

Die Demo verbindet sich prozessintern mit `server.py` und `untrusted_server.py` und gibt
einen JSON-Bericht aus. Vergleiche ihn mit der [erwarteten Ausgabe](../../README.md#run-the-lab).
Die Pin-Prüfung gibt `All 4 tool definitions match their pins.` aus und beendet sich mit
Code 0. Bei Änderungen an einer Tooldefinition oder der Toolreihenfolge beendet sie sich mit Code 1.

Um den Bestellschalter über stdio auszuführen, zum Beispiel mit MCP Inspector, verwende:

```powershell
python server.py
```

Wenn du den Namen, Titel, die Beschreibung, Schemas oder Annotationen eines Tools absichtlich
änderst, überprüfe die neue Definition und führe dann `python pin_tools.py` aus, um
`tool_pins.json`.

## Überprüfen

```powershell
python -W error -m unittest -v test_tool_design
```

Erwarte 37 erfolgreich durchlaufende Tests. Die meisten verbinden sich direkt mit einem prozessinternen Server. Einer
startet `server.py` zweimal als stdio-Unterprozess, um zu prüfen, ob die Toolliste
nach einem Neustart gleich bleibt. Der Netzwerktest blockiert DNS-Abfragen, Socketverbindungen außerhalb des Loopback-Bereichs und URL-Abrufe, während er entfernte
Werte überprüft. `$ref` Werte überprüft.

Wenn du `pytest` installiert hast, führt es dieselbe Testsuite aus:

```powershell
python -m pytest -q test_tool_design.py
```

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->