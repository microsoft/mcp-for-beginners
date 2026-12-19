# MCP-Fortschritt über HTTP streamen

Diese Lektion richtet sich nach [der MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Führe einen lokalen HTTP-Server und Client aus, die während eines Tool-Aufrufs Fortschritt melden.

## Das lernst du

Empfange anfragenbezogene Fortschrittsbenachrichtigungen über Streamable HTTP.
Diese Benachrichtigungen gehören zu der Tool-Anfrage, durch die sie ausgelöst wurden.

## Voraussetzungen

Verwende CPython **3.13.17** und **mcp==2.3.0**.

## Einrichten und ausführen

In diesem Verzeichnis:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python server.py
```

Aktiviere die Umgebung unter macOS oder Linux mit `source .venv/bin/activate`.
Führe in einem zweiten Terminal mit derselben Umgebung Folgendes aus: `python client.py`.
Der Endpunkt ist `http://127.0.0.1:8000/mcp`.
Rechne mit steigenden Fortschrittsmeldungen `1.0/3.0`, `2.0/3.0`, `3.0/3.0`, gefolgt
von den verarbeiteten Dateinamen und der Nachricht `hello`.

## Was du lernst

`process_files` simuliert Arbeit; es liest keine Dateien von der Festplatte.
`ctx.report_progress` sendet Benachrichtigungen als Server-Sent Events (SSE) in der
HTTP-POST-Antwort. Eine reguläre FastAPI `/stream` Route ist keine MCP-
Implementierung und wird hier nicht verwendet. Der alte `welcome.html` wird nicht von
diesem Beispiel bereitgestellt.

Der Server ist zustandslos: Jede Anfrage enthält ihren eigenen Protokollkontext. Er
bindet nur an Loopback ((den lokalen Rechner)) und validiert Host- und Origin-
Header, um einzuschränken, welche Adressen und Browser-Ursprünge er akzeptiert.
Der Client verwendet moderne Discovery und Metadaten pro Anfrage. Er sendet weder
`initialize`, verwendet einen Session-Header noch öffnet er einen eigenständigen GET-Stream.
Aktiviere `json_response=True` nicht, wenn du gestreamten Fortschritt benötigst.
Diese nicht authentifizierte lokale Lektion ist keine Bereitstellung im Internet. Bevor du einen Endpunkt für andere Nutzer freigibst, fahre mit
der Lektion zur Autorisierung fort.

Führe die [gemeinsamen Python-Tests](../../../tests/python/README.md) im
Stammverzeichnis des Repositorys aus. Sie überprüfen echten HTTP-Fortschritt, Routing-Header, Versionsfehler und abgewiesene Host-
und Origin-Werte./Origin-Werte.

Quellcode-Muster: [SDK-Fortschritt](https://py.sdk.modelcontextprotocol.io/handlers/progress/)
und [Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http).

## Fehlerbehebung

Falls der Client keine Verbindung herstellen kann, überprüfe, ob der Server im ersten Terminal noch läuft und ob Port 8000 nicht bereits belegt ist. Falls Importe fehlschlagen,
aktiviere die Umgebung, in der du die Abhängigkeiten installiert hast.
aktiviere die Umgebung, in der du die Abhängigkeiten installiert hast.

## Überprüfe dein Verständnis

Liest `process_files` Dateien von der Festplatte? Nein. Es simuliert Arbeit und meldet
Fortschritt für die angegebenen Namen.

## Zusammenfassung

Der Client empfängt anfragenbezogene Fortschrittsmeldungen, während der lokale HTTP-Server läuft.

## Wie geht es weiter?

Fahre fort mit [MCP Inspector](../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->