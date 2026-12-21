# Browser-Agent-Beispiel

Verwenden Sie CPython **3.13.17**, MCP-SDK **2.3.0**, Playwright **1.65.2**,
OpenAI-SDK **3.59.0**, und optional debugpy **1.8.22**.
Diese Lektion richtet sich nach [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Der Server bindet Playwright direkt ein, statt einen nicht auf eine Version festgelegten externen
MCP-Server zu starten.

Dies ist die ausführbare Begleitübung zu [Lab 2](../README.md). Sie startet einen MCP
Server für eine mitgelieferte Seite und einen Client, der dessen einziges schreibgeschütztes Tool aufruft.
Installieren Sie Python 3.13.17, bevor Sie die folgenden Befehle ausführen.

## Installieren und ausführen

In diesem Verzeichnis in PowerShell:

```powershell
python -m venv "$env:TEMP\mcp10-browser"
$python = "$env:TEMP\mcp10-browser\Scripts\python.exe"
& $python -m pip install --require-hashes -r requirements.lock
& $python -m playwright install chromium
& $python .\agent.py
```

Die standardmäßige Konfiguration ohne Anmeldedaten verwendet stdio. Sie erkennt den Server explizit
und gibt die Protokollversion `2026-07-28`aus. Außerdem gibt sie eine Seitenzusammenfassung mit dem Titel
`MCP browser lesson` und drei Überschriften zurück. Chromium navigiert
`https://lesson.invalid/`, aber Playwright erfüllt diese Anfrage aus
`lesson.html`; alle anderen Netzwerkanfragen werden abgebrochen.

Legen Sie für uv `UV_PROJECT_ENVIRONMENT` auf den kurzen, eigens dafür vorgesehenen Pfad fest
`$env:TEMP\mcp10-browser-uv` bevor Sie die Abhängigkeiten synchronisieren. Führen Sie diese Befehle aus:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-browser-uv"
uv sync --frozen --extra dev --python 3.13.17
uv run --frozen python -m playwright install chromium
uv run --frozen python agent.py
```

Siehe die
[Einrichtungs- und Plattformhinweise des Moduls](../../README.md#install-and-test-the-complete-module).

## Streamable HTTP verwenden

Kehren Sie in einem Terminal zu diesem Beispielverzeichnis zurück und setzen Sie `$python` auf den
Interpreter der erstellten Umgebung. Für pip:

```powershell
$python = "$env:TEMP\mcp10-browser\Scripts\python.exe"
```

Legen Sie für uv die Projektumgebung auf denselben Pfad fest, den Sie für `uv sync`:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-browser-uv"
$python = "$env:UV_PROJECT_ENVIRONMENT\Scripts\python.exe"
```

den Server starten:

```powershell
& $python .\browser_server.py http
```

Kehren Sie in einem zweiten Terminal zu diesem Beispielverzeichnis zurück und setzen Sie `$python` auf
den Interpreter der erstellten Umgebung. Für pip:

```powershell
$python = "$env:TEMP\mcp10-browser\Scripts\python.exe"
```

Legen Sie für uv die Projektumgebung auf denselben Pfad fest, den Sie für `uv sync`:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-browser-uv"
$python = "$env:UV_PROJECT_ENVIRONMENT\Scripts\python.exe"
```

Starten Sie anschließend den Client mit einer der beiden Umgebungen:

```powershell
& $python .\agent.py --url http://127.0.0.1:3001/mcp
```

`PORT` ändert Listener und Host/sowie die Origin-Allowlist gemeinsam. Aktualisieren Sie auch die
Client-URL. Der Server bindet sich ausschließlich an die Loopback-Adresse. Machen Sie diesen
nicht authentifizierten Lernserver nicht öffentlich zugänglich. Beenden Sie ihn anschließend mit Ctrl+C.

## Optionale Inferenz mit Microsoft Foundry

Verwenden Sie ein vorhandenes, toolfähiges Deployment. Der Endpunkt muss die HTTPS-Basis-URL der
Ressource sein, keine Projekt-URL und keine URL, die bereits auf `/openai/v1/`.
endet. Legen Sie Anmeldedaten in Ihrem Terminal oder einem genehmigten Secret-Manager ab, niemals im Quellcode
oder in der Versionsverwaltung. Zum Beispiel:

```powershell
$env:AZURE_OPENAI_ENDPOINT = "https://YOUR-RESOURCE.openai.azure.com"
$env:AZURE_OPENAI_DEPLOYMENT = "YOUR-DEPLOYMENT-NAME"
# Set AZURE_OPENAI_API_KEY through your approved secret-injection mechanism.
$question = "Inspect the lesson page and summarize its headings."
& $python .\agent.py --model --question $question
```

Damit wird kostenpflichtige Inferenz aktiviert. Der Client ruft die
[v1-Chat-Completions-API](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
mit Ihrem Deployment-Namen, asynchronen Aufrufen, ohne automatische Inferenzwiederholungen
und einer begrenzten Tool-Schleife auf. MCP Sampling oder einen veralteten GitHub-Models-Endpunkt
verwendet er nicht. Melden Sie Anbieterfehler, statt fehlende Anmeldedaten
oder nicht verfügbare Deployments durch ein fest codiertes Modell zu ersetzen.

## Untersuchen, debuggen und testen

Verwenden Sie die [gemeinsame Anleitung für den Inspector](../../inspector/README.md) mit
`browser_server.py stdio` oder dem HTTP-Endpunkt. Rufen Sie `inspect_lesson_page`
mit `{}`auf. Fehlt Chromium, gibt das Tool einen Fehler aus: Führen Sie den Browser-Installationsbefehl aus,
statt davon auszugehen, dass ein Systembrowser kompatibel ist.

Für Python-Haltepunkte wählen Sie diese virtuelle Umgebung in VS Code aus und
starten Sie das Skript über Python Debugger oder führen Sie Folgendes aus:

```powershell
& $python -m debugpy --listen 127.0.0.1:5678 --wait-for-client `
    .\browser_server.py http
```

Verbinden Sie den Debugger mit Port 5678 und den Client separat.
Ein vorkonfiguriertes Toolkit-Debugprofil ist nicht enthalten.

Erstellen Sie für alle Tests die [Validierungsumgebung im Modulstammverzeichnis](../../README.md#install-and-test-the-complete-module),
und führen Sie dann im Modulverzeichnis Folgendes aus:

```powershell
& $python -m pytest -q tests
```

Damit werden die tatsächliche Browserausführung, die moderne stdio-/und HTTP-Erkennung sowie Wire-
Metadaten, typisierte Tool-Nachrichten des Anbieters und ungültige Anbieteraufrufe abgedeckt. Live-
Inferenz mit Foundry und visuelle Hosts erfordern eine separate interaktive Validierung.

## Fehlerbehebung

- Wenn das Browser-Tool meldet, dass Chromium fehlt, führen Sie
  `& $python -m playwright install chromium` in derselben Umgebung aus.
- Wenn keine Verbindung über HTTP hergestellt werden kann, starten Sie zuerst den Server, überprüfen Sie URL und Port
  und beenden Sie alle anderen Server, die diesen Port verwenden.
- Wenn `server/discover` eine Zeitüberschreitung auftritt, überprüfen Sie die ausgewählte Python-Version und die
  Umgebung und achten Sie auf Serverfehler. Bei einer Zeitüberschreitung wurde die Erkennung nicht
  abgeschlossen. Werten Sie dies nicht als erfolgreichen Lauf und verwenden Sie nicht stillschweigend ein älteres
  Protokoll. Wenn stdio weiterhin nicht verfügbar ist, versuchen Sie stattdessen die lokalen
  [Schritte für Streamable HTTP](#use-streamable-http) .
- Wenn `--model` meldet, dass Umgebungsvariablen fehlen, legen Sie die drei
  `AZURE_OPENAI_...` oben beschriebenen Werte fest. Überprüfen Sie den Zugriff auf das Deployment und die
  Fehlerdetails des Anbieters, statt Anmeldedaten in Quelldateien abzulegen.

Zurück zu [Lab 2](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->