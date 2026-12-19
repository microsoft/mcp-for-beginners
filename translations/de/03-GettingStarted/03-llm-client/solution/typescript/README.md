# Dieses Beispiel ausführen

Diese Lektion bezieht sich auf die [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Dieser Client verwendet ein großes Sprachmodell (LLM) eines Anbieters: Es listet die
Tools des MCP-Servers auf, übergibt sie an das Modell und ruft das vom Modell ausgewählte Tool auf.

## Was du lernen wirst

MCP-Tooldefinitionen an ein Modell übergeben und das ausgewählte Tool ausführen.

## Voraussetzungen

Sie benötigen [Node.js](https://nodejs.org/) 26.14.0 LTS und eine Modellbereitstellung in
Microsoft Foundry (Azure OpenAI). Verwenden Sie eine unterstützte Node.js-LTS-Version.
Führen Sie die folgenden Befehle aus diesem Verzeichnis aus. Für Anbieteranfragen können Gebühren anfallen.

## -1- Abhängigkeiten installieren

```bash
npm ci
```

## -2- Microsoft Foundry konfigurieren

Für eine Offline-Prüfung führen Sie `npm test`. Es erstellt das Beispiel und simuliert den Modellendpunkt
auf localhost und testet die Genehmigung und die nicht interaktive Ablehnung. Dies
überprüft keine aktive Microsoft Foundry-Bereitstellung.

Stellen Sie ein aktives Modell bereit, zum Beispiel `gpt-5.1` in Microsoft Foundry, und legen Sie dann Folgendes fest:

```bash
export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
export AZURE_OPENAI_API_KEY="<api-key>"
export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
```

Legen Sie in PowerShell dieselben Werte mit Folgendem fest:

```powershell
$env:AZURE_OPENAI_ENDPOINT = "https://<resource-name>.openai.azure.com"
$env:AZURE_OPENAI_API_KEY = "<api-key>"
$env:AZURE_OPENAI_DEPLOYMENT = "gpt-5.1"
```

Ersetzen Sie die Platzhalter durch Ihre eigenen Werte. `AZURE_OPENAI_DEPLOYMENT` ist
der Bereitstellungsname, der vom Modellnamen abweichen kann. Committen Sie keine Schlüssel.
Der Anbieter erhält den Prompt und die Toolbeschreibungen. Verwenden Sie nicht sensible
Beispiele und prüfen Sie die Richtlinien Ihres Anbieters zum Umgang mit Daten.

## -3- Beispiel erstellen

```bash
npm run build
```

## -4- Client ausführen

```sh
npm run client
```

Der Client startet den Server (`build/index.js`) über die Standardeingabe und
Standardausgabe (stdio) und wird nach Abschluss beendet. Die Ausgabe sollte etwa so aussehen:
Wenn das Modell ein Tool auswählt, überprüfen Sie dessen Namen und Argumente und geben Sie `y` ein,
um es zu genehmigen. Eine Ablehnung oder nicht interaktive Eingabe führt zu einem sicheren Abbruch. Das Modell kann
antworten, ohne ein Tool auszuwählen.

```text
MCPClient started on stdin/stdout
Asking server for available tools
Querying LLM:  What is the sum of 2 and 3?
Making tool call
Approve tool call {"tool":"add","arguments":{"a":2,"b":3}}? [y/N] y
Tool result:  { content: [ { type: 'text', text: '5' } ] }
```

Dieses Beispiel gibt das Toolergebnis aus; es sendet dieses Ergebnis nicht an das
Modell zurück, um eine endgültige Antwort zu erhalten. Protokolle enthalten Toolargumente und Ergebnisse. Verwenden Sie daher
nicht sensible Eingaben und prüfen Sie die Protokolle, bevor Sie sie weitergeben.

## Fehlerbehebung

Wenn der Client meldet, dass `AZURE_OPENAI_ENDPOINT` und
`AZURE_OPENAI_API_KEY` erforderlich sind, legen Sie beide im Terminal fest, in dem Sie
den Client ausführen. Wenn die Bereitstellung nicht gefunden wird, überprüfen Sie den Endpunkt und
`AZURE_OPENAI_DEPLOYMENT` für Ihre Foundry-Bereitstellung.

## Überprüfen Sie Ihr Verständnis

Beweist der Offline-Test, dass Ihre Foundry-Bereitstellung funktioniert? Nein. Er simuliert den
Modellendpunkt und überprüft die Cloudautorisierung nicht.

## Zusammenfassung

Das Modell wählt ein Tool aus, und der MCP-Client führt es aus.

## Wie geht es weiter

Fahren Sie fort mit [einem Server in VS Code](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->