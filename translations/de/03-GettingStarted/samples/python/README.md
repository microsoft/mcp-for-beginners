# Python-Rechner-MCP-Beispiel

Diese Lektion orientiert sich an der [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Verwenden Sie CPython **3.13.17** und **mcp==2.3.0**.

Dieses optionale Beispiel ergänzt [Ihren ersten Server](../../01-first-server/README.md).
Es stellt vier arithmetische Tools über eine lokale stdio-Verbindung bereit; es
benötigt keinen KI-Dienst und keinen API-Schlüssel.

## Was Sie lernen werden

Führen Sie einen lokalen Rechner aus und ermitteln Sie, wie er eine ungültige Division meldet.

## Voraussetzungen

Lesen Sie die Lektion zum ersten Server oben durch und verwenden Sie CPython 3.13.17 mit dem MCP
Python-SDK.

## Einrichten und ausführen

In diesem Verzeichnis:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python mcp_calculator_server.py
```

Unter macOS oder Linux aktivieren Sie mit `source .venv/bin/activate`.
Der Server wartet auf JSON-RPC über stdin. Konfigurieren Sie einen modernen MCP-Host mit
dem Python-Interpreter dieser Umgebung und dem absoluten Skriptpfad.
Es ist normal, dass der Prozess auf einen Client wartet, anstatt eine Webseite anzuzeigen.
Drücken Sie Strg+C, um ihn zu beenden.

## Was Sie lernen und überprüfen

Das SDK generiert Schemas für `add`, `subtract`, `multiply`, und `divide`.
Jedes Schema beschreibt die erwarteten Eingaben des Tools. Bei stdio kommunizieren Client und
Server über die Standardeingabe und -ausgabe.
Eine Division durch null erzeugt `isError: true`; es handelt sich nicht um eine Zeichenfolge, die wie ein Erfolg aussieht.
Das Beispiel verwendet die native Erkennung und Metadaten des SDK, keine benutzerdefinierten Stream-
Wrapper, die Versionen einschleusen oder Fehlermeldungen umschreiben.

Vom Repository-Stammverzeichnis aus:

```powershell
python -m pip install -r 03-GettingStarted/tests/python/requirements.txt
python -m pytest -q 03-GettingStarted/tests/python 03-GettingStarted/samples/python
```

Siehe die [gemeinsame Testmatrix](../../tests/python/README.md) zur Abdeckung der Wire-Kommunikation
und Einschränkungen. `test_calculator.py` läuft auch unabhängig mit pytest.

## Fehlerbehebung

Wenn Python nicht importieren kann `mcp`, aktivieren Sie die virtuelle Umgebung und installieren Sie
`requirements.txt` aus diesem Beispielverzeichnis. Wenn `pytest` fehlt, installieren Sie
die oben angegebenen Testanforderungen. Ein Host sollte den Server als stdio-
Unterprozess starten, statt sich mit einem HTTP-Port zu verbinden.

Quellmuster: [offizielle SDK-Tools](https://py.sdk.modelcontextprotocol.io/servers/tools/).

## Überprüfen Sie Ihr Verständnis

Was passiert, wenn der Divisor null ist? Das Tool gibt ein Fehlerergebnis zurück.

## Zusammenfassung

Der lokale Server stellt vier arithmetische Tools bereit und weist Divisionen durch null zurück.

## Wie geht es weiter?

Fahren Sie fort mit [Ihrem ersten Client](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->