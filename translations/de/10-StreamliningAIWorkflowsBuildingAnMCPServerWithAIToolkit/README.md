# MCP-Workflows mit Microsoft Foundry Toolkit erstellen

Vorherige Lektion der Lernreise: [Modul 07: Erkenntnisse aus der frühen Einführung](../07-LessonsfromEarlyAdoption/README.md).
Wenden Sie die dortigen MCP-Konzepte auf einen Browser-Agenten, einen Wetterserver und einen
autorisierten Git-/Editor-Workflow an.
Diese Lektion bezieht sich auf die [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Dies ist eine Erweiterung des Einsteigerpfads für **Fortgeschrittene**. Schließen Sie zuerst die
vorherigen Lektionen zu MCP-Clients, -Servern und -Tools ab. Jedes Lab dauert
**45–90 Minuten**, ohne Softwareeinrichtung, Downloads und gegebenenfalls
Cloud-Bereitstellung. Die Labs bauen aufeinander auf; die Inspector-Seite ist eine
optionale Referenz für die Labs 2–4.

Ein **Agent** ist eine Anwendung, die ein Modell und Tools verwendet, um eine
Aufgabe auszuführen. Der **Host** führt den Agenten aus, ein MCP-**Client** verbindet ihn mit einem
**Server**, und der Server stellt Funktionen wie Tools bereit. Ein Tool führt
eine Operation aus; eine Ressource stellt Daten bereit; ein Prompt liefert eine wiederverwendbare Nachrichten-
vorlage. Ein **Deployment** ist die benannte Instanz eines Modells bei Ihrem Anbieter.
Beispielsweise ist der Python-Agent des Browser-Labs der Host, `mcp.Client` ist der
Client und der Browseradapter der Server.
**stdio** verbindet einen lokalen Client und Server über Standardeingabe und -ausgabe.
Streamable HTTP verwendet stattdessen HTTP-Anfragen; `127.0.0.1` ist die Loopback-Adresse
des aktuellen Computers, keine öffentliche Netzwerkadresse.

## Lernpfad

| Lab | Lerninhalte | Ausführbares Beispiel |
| --- | --- | --- |
| [1: Modelle und Agenten erkunden](lab1/README.md) | Deployments vergleichen, Prompts gestalten und die Grenzen zwischen Host, Client und Server erkennen | Kein MCP-Server in dieser reinen UI-Übung |
| [2: Einen Browser-Agenten verbinden](lab2/README.md) | Tools entdecken, Chromium automatisieren und Tool-Aufrufe für einen Modellanbieter übersetzen | [Browseradapter und Agent](lab2/code/README.md) |
| [3: Einen Wetterserver erstellen](lab3/README.md) | Typisierte Tools, Ressourcen und Prompts veröffentlichen; stdio und HTTP debuggen | [Wetterbeispiel](lab3/code/weather_mcp/README.md) |
| [4: Einen Entwicklungsworkflow automatisieren](lab4/README.md) | GitHub-Klonvorgänge und Editorstarts autorisieren; ohne externe Schreibzugriffe testen | [Git-/Editor-Beispiel](lab4/code/github_mcp_server/README.md) |

Das ursprüngliche [Workshop-Video](https://youtu.be/r34Csn3rkeQ) und die Screenshots
stammen aus der Zeit vor dieser Migration. Verwenden Sie den eingecheckten Code und die Befehle, statt
alte Toolkit-Vorlagendateien zu rekonstruieren.

## Versionen und Voraussetzungen

Die reproduzierbare Basis umfasst CPython **3.13.17**, MCP Python SDK **2.3.0**,
OpenAI Python SDK **3.59.0**, Playwright **1.65.2**, debugpy **1.8.22**,
pytest **9.2.0** und optional Inspector **2.17.0** mit Node.js **26.14.0 LTS**.
Die festgelegten Versionen des Modellanbieters und der Browserbibliothek sind getestete, verfügbare Versionen,
nicht notwendigerweise die neuesten veröffentlichten Pakete.

Installieren Sie zuerst Python und Git. Installieren Sie für die visuellen Übungen VS Code,
die Erweiterungen Python und Python Debugger sowie
[Microsoft Foundry Toolkit](https://github.com/microsoft/foundry-dev-tools).
GitHub Copilot ist optional. Für die standardmäßigen Browser-/Wetterabläufe und automatisierten Tests sind
weder eine Azure-Ressource noch Anmeldedaten erforderlich.

**Microsoft Foundry** ist der aktuelle Produktname. UI-Bezeichnungen des Toolkits und die
Verfügbarkeit von Anbietern hängen von der Erweiterungsversion und dem Konto ab. Ein Modell-
Deploymentname gehört zu Ihrer Ressource; ersetzen Sie ihn nicht durch einen Modellnamen aus
einem alten Screenshot. Der optionale Agent verwendet
[die v1-API von Azure OpenAI in Microsoft Foundry Models](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
unter `/openai/v1/`, nicht den eingestellten GitHub Models-Endpunkt oder eine datierte Vorschau-API.

## Das vollständige Modul installieren und testen

Führen Sie diese PowerShell-Befehle aus diesem Verzeichnis aus. Ein kurzer Pfad für die virtuelle
Umgebung vermeidet die ältere maximale Pfadlänge von Windows in der Abhängigkeit `pywin32`.
Verwenden Sie eine neue Umgebung, statt den Interpreter eines anderen Projekts wiederzuverwenden.

```powershell
python --version
python -m venv "$env:TEMP\mcp10-env"
$python = "$env:TEMP\mcp10-env\Scripts\python.exe"
& $python -m pip install --require-hashes -r requirements.lock
& $python -m playwright install chromium
& $python -m pytest -q tests
& $python .\lab2\code\agent.py
```

Es sollte eine Anzahl von Tests größer als null und keine Fehler geben. Der Standardlauf des Agenten startet
Chromium, navigiert zu einer mitgelieferten Seite und gibt `resultType: "complete"` aus, wobei
`structuredContent.title` gleich `MCP browser lesson` ist. Er ruft kein Modell auf.
Verwenden Sie unter macOS/Linux `python3`, einen kurzen Pfad wie `/tmp/mcp10-env` und den
`bin/python` dieser Umgebung; die Linux-Systemvoraussetzungen von Playwright erfordern möglicherweise
`python -m playwright install --with-deps chromium`.

Die eingecheckten Lock-Dateien enthalten genaue Abhängigkeitsversionen und Hashes. Als
Alternative zu pip installieren Sie uv **0.13.10** und führen Sie Folgendes aus:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-uv"
uv sync --frozen --extra dev --python 3.13.17
uv run --frozen python -m playwright install chromium
uv run --frozen python -m pytest -q tests
```

Diese Lektionen werden aus dem Quellcode ausgeführt und sind keine installierten Python-Distributionen. Wenn ein
Paketserver nicht verfügbar ist, verwenden Sie einen genehmigten Spiegelserver oder beheben Sie das TLS-
Problem; deaktivieren Sie nicht die Zertifikatsprüfung. Informationen zum optionalen Erstellen aus dem Quellcode finden Sie unter
[Inspector-Einrichtung](inspector/README.md).

## Die Verbindung verstehen

In diesen Beispielen kann ein Client durch Discovery die Identität,
unterstützten Versionen und Fähigkeiten des Servers ermitteln. Der Client verwendet
`Client(..., mode="2026-07-28")` gefolgt von
`client.session.send_discover("2026-07-28")`, validiert die typisierte Antwort
und übernimmt sie. Dadurch wird der synthetische Discovery-Cache umgangen, der im
Modus mit expliziter Version gefüllt wird. Der Client prüft die angekündigte Version und greift niemals
auf `initialize` zurück. SDK 2.3.0 verwaltet Version, Client-Fähigkeiten und Identitätsmetadaten
pro Anfrage, HTTP-Header `Mcp-Method`/`Mcp-Name`, Serveridentität,
Cache-Hinweise und `resultType`. Jede HTTP-Anfrage ist eigenständig; die
Beispiele verwenden weder `Mcp-Session-Id` noch fortsetzbare SSE oder impliziten Verbindungszustand.

Die Tests prüfen SDK-Routen für Tools, Ressourcen und Prompts. Sie verwenden
synthetische Wetterdaten, ein temporäres lokales Git-Repository, einen aufgezeichneten Editor-
Aufruf und simulierte Anbieterantworten. Sie erstellen keine GitHub-
Repositories, öffnen keinen Editor, stellen nichts in Azure bereit und verursachen keine Modellkosten.

## Sicher verbinden und bereitstellen

Bevorzugen Sie stdio für Desktop-Tools. HTTP bindet nur an `127.0.0.1`; die Host-/Origin-
Zulassungsliste ist aktiviert. Ein in der Cloud gehosteter Agent kann Ihre lokale Loopback-
Adresse nicht erreichen. Die HTTP-Server der Labs haben keine Authentifizierung und sind keine
Produktionsdienste. Geben Sie sie nicht über öffentliche Tunnel frei und ändern Sie die Bindungsadresse
nicht als Abkürzung auf `0.0.0.0`.

Implementieren Sie für den Produktivbetrieb TLS, MCP-Autorisierung mit an die Zielgruppe gebundenen Tokens,
benutzerspezifische Tool-Berechtigungen, eine explizite Origin-Zulassungsliste, Quoten, Zeitlimits
und isolierte Worker. Leiten Sie keine Anbieter-Anmeldedaten an MCP-Server weiter und
akzeptieren Sie Server-/Seitentext nicht als Autorisierung für Änderungen. Lesen Sie vor der Bereitstellung die
[MCP-Sicherheitsbest Practices](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices)
.

## Fehlerbehebung

- Wenn `python --version` nicht 3.13.17 ist, installieren Sie diese Version und erstellen Sie die
  Umgebung neu, bevor Sie die Lock-Datei installieren.
- Wenn Chromium nicht installiert ist, führen Sie den Befehl `playwright install chromium` erneut aus
  und verwenden Sie dabei denselben `$python`-Interpreter wie für den Agenten.
- Wenn Port 3001 bereits belegt ist, stoppen Sie den anderen Server, bevor Sie den
  nächsten starten, oder setzen Sie `PORT` und aktualisieren Sie die Client-URL.
- Wenn bei `server/discover` eine Zeitüberschreitung auftritt, prüfen Sie die Python-Version, die Umgebung und
  Serverfehler. Der Lauf ist erst erfolgreich, wenn die Discovery abgeschlossen ist.
- Ein Test mit einer Fixture belegt nicht, dass ein Live-Anbieter, ein GitHub-Klonvorgang
  oder ein Desktop-Host funktioniert. Führen Sie die optionalen Live-Schritte jedes Labs separat aus.

## Nächste Schritte

Beginnen Sie mit [Lab 1](lab1/README.md). Fahren Sie nach Lab 4 mit
[Modul 11: Praxis-Labs zu MCP-Servern](../11-MCPServerHandsOnLabs/README.md) fort.


---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->