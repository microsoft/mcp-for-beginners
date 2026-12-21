# Ein Modell mit MCP-Tools verbinden

Diese Lektion richtet sich nach der [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Verbinden Sie ein Modell über einen Python-Client mit einem lokalen MCP-Rechner.

## Was Sie lernen werden

Lassen Sie das Modell ein Tool auswählen und dessen Ergebnis für eine abschließende Antwort zurückgeben.

## Voraussetzungen

Verwenden Sie CPython **3.13.17**, **mcp==2.3.0**, und **openai==3.44.0**.
Sie benötigen einen OpenAI-kompatiblen Anbieter und ein konfiguriertes Modell.
Lesen Sie [das Python-Client-Beispiel](../../../02-client/solution/python/README.md)
zur Erkennung und für stdio (Standardeingabe und -ausgabe).

## Einrichten und ausführen

Aus diesem Verzeichnis:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
if (-not (Test-Path .env)) { Copy-Item .env.example .env }
```

Unter macOS oder Linux verwenden Sie `source .venv/bin/activate` und
`[ -e .env ] || cp .env.example .env`. Beim Kopieren bleibt eine vorhandene
`.env` Datei erhalten.
Tragen Sie `OPENAI_BASE_URL`, `OPENAI_API_KEY`, und `OPENAI_MODEL` in `.env`.
Verwenden Sie einen OpenAI-kompatiblen Endpunkt, beispielsweise den Ihrer Azure-OpenAI-Ressource
`https://<resource>.openai.azure.com/openai/v1/`, sowie den Namen Ihres bereitgestellten Modells.
Committen Sie niemals `.env` oder senden Sie die Anmeldedaten des Anbieters an den MCP-Server.
Bewahren Sie die Datei vertraulich auf; Anfragen an den Anbieter können Kosten verursachen.
Der Anbieter erhält den Prompt, die Tool-Beschreibungen und die Tool-Ergebnisse. Verwenden Sie
nicht sensible Beispiele und prüfen Sie die Richtlinien Ihres Anbieters zum Umgang mit Daten.

```powershell
python client.py
```

Prüfen Sie den vorgeschlagenen Tool-Namen und die Argumente und geben Sie dann `y` ein, um den
Aufruf zu genehmigen. Bei einer Ablehnung oder einer nicht interaktiven Eingabe wird sicher abgebrochen, ohne das
Tool aufzurufen. Der Client gibt die endgültige Antwort des Modells auf `Add 2 to 20`. Das korrekte
arithmetische Ergebnis ist `22`, aber die Formulierung und das Verhalten des Modells können variieren.

Der Client startet `server.py` über stdio und ermittelt ausdrücklich den modernen
Server, stellt dem Modell dessen Tool-Schemas bereit und fragt vor der Ausführung des ausgewählten MCP-
Tools nach. Anschließend gibt er das Tool-Ergebnis an den Anbieter zurück, damit dieser eine abschließende Antwort formuliert.
Unbekannte Tool-Namen und fehlerhafte JSON-Argumente führen zu einem expliziten Fehler.

## Fehlerbehebung

Wenn eine erforderliche `OPENAI_` Variable fehlt, prüfen Sie, ob sich `.env` in diesem
Verzeichnis befindet und den Endpunkt, den API-Schlüssel sowie den Namen des bereitgestellten Modells enthält. Wenn
der Anbieter eine Anfrage ablehnt, prüfen Sie diese Werte und die Verfügbarkeit der Bereitstellung,
ohne Ihren Schlüssel weiterzugeben.

## Was Sie lernen und überprüfen

Das Modell wählt das Tool aus; der MCP-Client führt es aus. Ein Tool-Schema beschreibt
dessen Eingabeparameter. Wenn Sie den ursprünglichen Assistenten-Tool-Aufruf und seine
`tool_call_id` ((die Kennung, die ein Ergebnis mit dem Aufruf verknüpft)) in der Anbieter-
Unterhaltung beibehalten, kann das Modell das Ergebnis verwenden, anstatt es zu erraten.

Führen Sie die [gemeinsamen Python-Tests](../../../tests/python/README.md) vom
. Der Offline-Provider-Mock sendet Anfragen `add(2, 20)` über einen
echten SDK-Client und überprüft, dass `22` an den Anbieter zurückgegeben wird.
Für eine Live-Ausführung in der Cloud sind Anbieter-Anmeldedaten und ein bereitgestelltes Modell erforderlich.

Quellmuster: [offizieller SDK-Client](https://py.sdk.modelcontextprotocol.io/client/).

## Überprüfen Sie Ihr Verständnis

Wer führt das vom Modell ausgewählte Tool aus? Der MCP-Client ruft den MCP-Server auf
und gibt dann das Ergebnis an das Modell zurück.

## Zusammenfassung

Der Client führt das vom Modell ausgewählte Tool aus und gibt dessen Ergebnis an das Modell zurück.

## Wie geht es weiter

Fahren Sie fort mit [einem Server in VS Code](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->