# Python-Tools mit Schemas registrieren

Diese Lektion bezieht sich auf die [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Führen Sie einen Python-Server auf niedriger Ebene aus, der die Argumente eines Tools beschreibt und validiert.
Ein Schema beschreibt die erwarteten Argumentnamen und -typen.

## Das lernen Sie

Registrieren Sie ein Tool mit einem Schema und rufen Sie es von einem MCP-Client aus auf.

## Voraussetzungen

Verwenden Sie CPython **3.13.17** und **mcp==2.3.0**.

## Einrichten und Ausführen

Führen Sie in diesem Verzeichnis Folgendes aus:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python client.py
```

Aktivieren Sie die Umgebung unter macOS oder Linux mit `source .venv/bin/activate`.
Der Client startet den Stdio-Server auf niedriger Ebene und ruft `add(5, 3)`.
Die Ausgabe listet das `add` Tool auf, und der Ergebnisinhalt enthält `8.0`.

## Was Sie lernen

`tools/schema.py` definiert das Eingabemodell mithilfe von Pydantic, einer Python-Daten
validierungsbibliothek;
`tools/add.py` verknüpft das Schema mit seinem Handler. Der Server stellt das
vollständige `model_json_schema()` bereit, statt ein verlustbehaftetes Schema von Hand neu zu erstellen.
Es registriert SDK- `on_*` Handler und gibt bei ungültigen Eingaben Tool-Fehler zurück.

Führen Sie die [gemeinsamen Python-Tests](../../../tests/python/README.md) im
Stammverzeichnis des Repositorys aus. Sie überprüfen die Erkennung, gültige und ungültige Aufrufe sowie die Stabilität der Auflistung
und die Client-Ausführung außerhalb dieses Verzeichnisses.

Quellmuster: [offizieller Leitfaden für Server auf niedriger Ebene](https://py.sdk.modelcontextprotocol.io/advanced/low-level-server/).

## Fehlerbehebung

Wenn Python `mcp` oder `pydantic`nicht importieren kann, aktivieren Sie die virtuelle Umgebung und
führen Sie `python -m pip install -r requirements.txt` in diesem Verzeichnis erneut aus.

## Überprüfen Sie Ihr Verständnis

Warum ein vollständiges Eingabeschema bereitstellen? Es teilt Clients mit, welche Argumente das Tool
akzeptiert, und ermöglicht die Validierung.

## Zusammenfassung

Der Server validiert die Tool-Argumente anhand eines Schemas und verarbeitet jeden Aufruf.

## Wie geht es weiter?

Kehren Sie zur [Lektion zu erweiterten Servern](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->