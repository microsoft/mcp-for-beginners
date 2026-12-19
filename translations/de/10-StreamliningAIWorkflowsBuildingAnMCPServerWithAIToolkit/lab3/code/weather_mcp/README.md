# Weather-MCP-Server

Lernen Sie typisierte Tools, Ressourcen und Prompts kennen.
Diese Lektion richtet sich nach der [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Verwenden Sie CPython **3.13.17**, das MCP-SDK **2.3.0**, optional debugpy **1.8.22**,
und optional den Inspector **2.18.0**. Die Wetterdaten sind ein deterministisches Fixture,
keine aktuelle Vorhersage; ein externes Wetterkonto ist nicht erforderlich.

Dies ist die ausführbare Begleitversion zu [Labor 3](../../README.md). Ein Tool führt
die Wetterabfrage aus, eine Ressource erläutert das Fixture, und ein Prompt liefert eine
wiederverwendbare Anfrage an ein Modell.

## Installieren und ausführen

Führen Sie in diesem Verzeichnis in PowerShell Folgendes aus:

```powershell
python -m venv "$env:TEMP\mcp10-weather"
$python = "$env:TEMP\mcp10-weather\Scripts\python.exe"
& $python -m pip install --require-hashes -r requirements.lock
& $python .\src\__init__.py http
```

Lassen Sie den Server laufen. Sein Endpunkt ist `http://127.0.0.1:3001/mcp`.
Für stdio führen Sie stattdessen `& $python .\src\__init__.py stdio` über einen MCP-
Client aus; stdout ist für Protokollnachrichten reserviert. Beenden Sie den HTTP-Server mit
Ctrl+C, wenn Sie fertig sind.

Legen Sie für uv `UV_PROJECT_ENVIRONMENT` einen kurzen, eigens dafür vorgesehenen Pfad fest, zum Beispiel
`$env:TEMP\mcp10-weather-uv`. Um die festgeschriebene transitive Auflösung zu verwenden, führen Sie
`uv sync --frozen --extra dev
--python 3.13.17`aus und anschließend `uv run --frozen python src/__init__.py http`.
Weitere Informationen finden Sie in den Einrichtungs- und Plattformhinweisen des [Moduls](../../../README.md#install-and-test-the-complete-module).

## Alle Funktionen ausprobieren

Folgen Sie der [gemeinsamen Inspector-Einrichtung](../../../inspector/README.md) anstatt
das alte Inspector-2.0-Abhängigkeitspaket zu installieren. Es ist optional und gehört nicht
zu den Laufzeitabhängigkeiten des Servers.

| Vorgang | Eingabe | Erwartetes Ergebnis |
| --- | --- | --- |
| `server/discover` | Keine Argumente | Enthält `2026-07-28` sowie die Serveridentität |
| `tools/list` | Keine Argumente | `get_weather` mit Eingabe- und Ausgabeschemas |
| `tools/call` | `get_weather`, Seattle | `temperature_c: 21`, `condition: Sunny`und eine Quelle mit synthetischen Daten |
| `resources/read` | `weather://guide` | Erläutert Fixture-Daten |
| `prompts/get` | `weather_report`, Seattle | Hinweis zu synthetischen Daten |

Listen Sie Ressourcen und Prompts auf, bevor Sie sie lesen. Leere Standorte ergeben ein
Tool-Ergebnis mit `isError: true`; bei fehlenden Ressourcen wird ein JSON-RPC-Fehler
`-32602`. Das SDK stellt die erforderlichen `resultType`, Identitätsmetadaten und
Cache-Hinweise ohne benutzerdefinierte Protokollserialisierung bereit.

Fügen Sie für Agent Builder den lokalen Streamable-HTTP-Endpunkt manuell hinzu und
wählen Sie eine verfügbare Bereitstellung Ihrer Wahl aus. Es wird keine `.aitk` Konfiguration oder automatische
Verbindung bereitgestellt. Ein cloudgehosteter Agent kann nicht auf Ihren Loopback-Server zugreifen.

## Debuggen und testen

Beenden Sie den vorhandenen Listener, wählen Sie diese Umgebung in VS Code aus und starten Sie:

```powershell
& $python -m debugpy --listen 127.0.0.1:5678 --wait-for-client `
    .\src\__init__.py http
```

Python-Debugger an `127.0.0.1:5678`anfügen, einen Haltepunkt in `get_weather`,
setzen und Inspector separat verbinden. Es gibt kein vorkonfiguriertes zusammengesetztes Startprofil. Für eine automatisierte Validierung installieren Sie die
Testumgebung im Modulstammverzeichnis
[und führen Sie anschließend im Modulverzeichnis Folgendes aus:](../../../README.md#install-and-test-the-complete-module),
Die Tests prüfen das Wetter-Tool, die Ressource und den Prompt über das echte SDK.

```powershell
& $python -m pytest -q tests\test_protocol.py tests\test_tools.py
```

Visuelles Debugging und Verbindungen mit Agent Builder müssen interaktiv überprüft werden.
HTTP sicher konfigurieren

## Legen Sie

vor dem Start fest, um einen anderen Port auszuwählen, und aktualisieren Sie die Client-URL. `PORT` Der Server akzeptiert nur den entsprechenden Loopback-Host
Origin. Er bietet keine/Authentifizierung: Veröffentlichen Sie ihn nicht über einen Tunnel und binden Sie ihn nicht öffentlich.
Informationen zu Autorisierung, TLS, Isolierung und benutzerspezifischen Berechtigungen für den Produktionseinsatz finden Sie unter
der
Bereitstellungsgrenze [Fehlerbehebung](../../../README.md#connect-and-deploy-safely).

## Wenn der Listener nicht starten kann, weil Port 3001 belegt ist, beenden Sie den anderen

- Server oder setzen Sie
  und aktualisieren Sie die Client-URL. `PORT` Wenn Inspector keine Verbindung herstellen kann, überprüfen Sie, ob der Server läuft und ob Sie
- HTTP für die Loopback-URL oder stdio für den Python-Befehl ausgewählt haben.
  Wenn ein Tool einen ungültigen Standort meldet, geben Sie eine nicht leere Zeichenfolge mit höchstens
- 120 Zeichen an. Eine fehlende Ressource ist ein Protokollfehler, keine Wetterangabe.
  Kehren Sie zurück zu

Labor 3 [Labor 3](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->