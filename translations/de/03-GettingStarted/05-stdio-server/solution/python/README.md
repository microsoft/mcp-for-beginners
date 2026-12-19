# Low-Level-Python-stdio-Server

Diese Lektion orientiert sich an der [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Entdecken Sie einen Server, der MCP-Tool-Anfragen über die Standardeingabe und -ausgabe verarbeitet.
Der Host startet den Server als Unterprozess und tauscht JSON-RPC-Nachrichten aus
(strukturierte Anfragen und Antworten) über diese Datenströme aus.

## Das lernen Sie

Verwenden Sie Low-Level-Handler, um Tools aufzulisten und Aufrufe zu validieren.

## Voraussetzungen

Verwenden Sie CPython **3.13.17** und **mcp==2.3.0**.

## Einrichten und ausführen

Führen Sie Folgendes in diesem Verzeichnis aus:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python server.py
```

Aktivieren Sie die Umgebung unter macOS oder Linux mit `source .venv/bin/activate`.
Der Server wartet auf stdin. Verbinden Sie einen modernen MCP-Host mithilfe der ausführbaren Datei dieser Umgebung
Python-Ausführungsdatei und der absolute Pfad zu `server.py`.
Geben Sie Diagnoseausgaben auf stderr aus: stdout enthält ausschließlich JSON-RPC.
Der Server protokolliert die übermittelten Namen und Zahlen auf stderr. Verwenden Sie nicht sensible
Beispielwerte und überprüfen Sie die Protokolle, bevor Sie sie weitergeben.

## Was Sie lernen

Der Low-Level- `Server` empfängt `on_list_tools` und `on_call_tool` Handler, keine veralteten Decorators.
Er stellt `add`, `multiply`, `get_greeting`, und
`get_server_info`. `MCPServer`, muss der Low-Level-Handler
Argumente validieren; dieses Beispiel prüft jeden Aufruf anhand des angekündigten JSON-Schemas.
Das Schema beschreibt die erwarteten Argumentnamen und -typen.
Ungültige Argumente und unbekannte Tools führen zu expliziten Fehlerergebnissen.
Wenn Sie beispielsweise `add` mit `{"a": 5, "b": 3}` aufrufen, wird Text zurückgegeben `8`.

Führen Sie die [gemeinsam genutzten Python-Tests](../../../tests/python/README.md) im
Stammverzeichnis des Repositorys aus. Sie starten den tatsächlichen Unterprozess, rufen jedes Tool auf und
prüfen moderne Ergebnis-Metadaten sowie Fehler für nicht unterstützte Versionen.

Quellcode-Beispiel: [offizieller Leitfaden für Low-Level-Server](https://py.sdk.modelcontextprotocol.io/advanced/low-level-server/).

## Server ausprobieren

Nachdem Sie die gemeinsam genutzten Testanforderungen installiert haben, führen Sie dies im
Stammverzeichnis des Repositorys in derselben Python-Umgebung aus:

```sh
python -m pytest -q 03-GettingStarted/tests/python/test_protocol.py -k 05-stdio-server
```

Die ausgewählten Tests sollten erfolgreich sein. Sie starten einen eigenen Server-Unterprozess. Beenden Sie daher
den Server im ersten Terminal, wenn Sie fertig sind.

## Fehlerbehebung

Falls Importe fehlschlagen, aktivieren Sie die Umgebung, die das Beispiel und die gemeinsam genutzten
Testanforderungen enthält. Falls die Erkennung unter Windows eine Zeitüberschreitung verursacht, versuchen Sie,
`PYTHONUNBUFFERED=1` im Test-Terminal festzulegen, bevor Sie den Befehl erneut ausführen.
Legen Sie den Wert in PowerShell mit `$env:PYTHONUNBUFFERED = "1"`.

## Überprüfen Sie Ihr Verständnis

Was muss dieser Low-Level-Handler mit den Tool-Argumenten tun? Sie anhand
des angekündigten Schemas validieren, bevor das Tool ausgeführt wird.

## Zusammenfassung

Der Server validiert Tool-Eingaben und tauscht MCP-Nachrichten über stdio aus.

## Wie geht es weiter?

Fahren Sie fort mit [Streamable HTTP](../../../06-http-streaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->