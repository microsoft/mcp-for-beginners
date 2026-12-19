# Python-MCP-Client

Diese Lektion richtet sich nach der [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Führen Sie einen Client aus, der einen lokalen MCP-Server startet und mit ihm kommuniziert.

## Was Sie lernen werden

Serverfunktionen ermitteln, eine Ressource lesen und ein Tool aufrufen.

## Voraussetzungen

Verwenden Sie CPython **3.13.17** und **mcp==2.3.0**.

## Einrichten und Ausführen

In diesem Verzeichnis:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python client.py
```

Unter macOS oder Linux aktivieren Sie die Umgebung mit `source .venv/bin/activate`.
Der Client startet `server.py` über stdio mit `sys.executable`, ermittelt
den Server, listet Tools und Ressourcen auf, liest `greeting://World`und ruft
`add(1, 7)`. Das Tool-Ergebnis ist `{"result": 8}`.
Stdio bedeutet, dass die Prozesse Nachrichten über die Standardeingabe und -ausgabe austauschen;
`sys.executable` identifiziert den Python-Interpreter, der den Client ausführt.

## Was Sie lernen

`Client(..., mode="2026-07-28")` verhindert den automatischen Rückfall auf einen veralteten
Handshake (einen anfänglichen Protokoll-Aushandlungsaustausch). Im fixierten Modus wird ein
synthetisches Discovery-Ergebnis zwischengespeichert: ein Wert, der
lokal statt vom Server erzeugt wird. Daher
`session.discover()` kann ohne Kontakt zum Server zurückgegeben werden. Der Client
verwendet explizit `send_discover("2026-07-28")`, validiert `DiscoverResult`und
übernimmt das zurückgegebene Ergebnis für nachfolgende Anfragen.
Typisierte Ergebnisobjekte stellen `.tools`, `.resources`, sowie `.resource_templates`;
sie sind keine einfachen Listen.

Führen Sie vom Stammverzeichnis des Repositorys aus die
[gemeinsam genutzten Python-Tests](../../../tests/python/README.md).
Sie führen den Client auch aus einem anderen Arbeitsverzeichnis aus.

Eine optionale lokale Code-Suchübung finden Sie unter
[Codesuche über stdio](./code-lookup/README.md). Dabei wird der Unterschied untersucht
zwischen der Auswahl eines Ordners, Prozessberechtigungen und der Offenlegung von Modelldaten.

Quellmuster: [Client-Transporte des offiziellen SDK](https://py.sdk.modelcontextprotocol.io/client/transports/).

## Fehlerbehebung

Wenn der Client `mcp`nicht importieren kann, aktivieren Sie die Umgebung, in der Sie
die Anforderungen installiert haben. Wenn die Ermittlung fehlschlägt, überprüfen Sie die Fehlerausgabe und vergewissern Sie sich, dass die
Client- und Serverdateien in diesem Lösungsverzeichnis vorhanden sind.

## Überprüfen Sie Ihr Verständnis

Warum sendet dieser Client eine explizite Discovery-Anfrage? Der fixierte Modus allein kann
ein zwischengespeichertes synthetisches Ergebnis zurückgeben, anstatt den Server zu kontaktieren.

## Zusammenfassung

Der Client startet einen Server, ermittelt dessen Funktionen und ruft ein Tool auf.

## Wie geht es weiter?

Fahren Sie mit der [Lektion zum LLM-Client](../../../03-llm-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->