# MCP-Workflows mit dem Microsoft Foundry Toolkit erstellen

Vorherige Lektion des Lernpfads: [Modul 07: Erkenntnisse aus der frühen Einführung](../07-LessonsfromEarlyAdoption/README.md).
Wenden Sie die MCP-Konzepte auf einen Browser-Agenten, einen Wetterserver und einen
autorisierten Git-/Editor-Workflow an.
Diese Lektion richtet sich nach [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Dies ist eine **mittelschwere** Erweiterung des Einsteigerpfads. Schließen Sie zuerst die
vorherigen Lektionen zu MCP-Clients, -Servern und -Tools ab. Jedes Lab dauert
**45–90 Minuten**, ohne Softwareeinrichtung, Downloads und etwaige Cloud-
Bereitstellung. Die Labs bauen aufeinander auf; die Inspector-Seite ist eine
optionale Referenz für die Labs 2–4.

Ein **Agent** ist eine Anwendung, die ein Modell und Tools nutzt, um eine
Aufgabe auszuführen. Der **Host** führt den Agenten aus, ein MCP- **Client** verbindet ihn mit einem
**Server**, und der Server stellt Funktionen wie Tools bereit. Ein Tool führt
einen Vorgang aus; eine Ressource stellt Daten bereit; ein Prompt liefert eine wiederverwendbare Nachrichtenvorlage. Eine
Bereitstellung **ist die benannte Instanz eines Modells bei Ihrem Anbieter.** Zum Beispiel ist der Python-Agent im Browser-Lab der Host,
ist der Host, `mcp.Client` ist der
Client, und der Browseradapter ist der Server.
**stdio** verbindet einen lokalen Client und Server über Standardeingabe und -ausgabe.
Streamable HTTP verwendet stattdessen HTTP-Anfragen; `127.0.0.1` ist die aktuelle
Loopback-Adresse des Computers und keine öffentliche Netzwerkadresse.

## Lernpfad

| Lab | Das lernen Sie | Ausführbares Beispiel |
| --- | --- | --- |
| [1: Modelle und Agenten erkunden](lab1/README.md) | Bereitstellungen vergleichen, Prompts entwerfen und die Grenze zwischen Host,/Client und/Server erkennen | Kein MCP-Server in dieser reinen UI-Übung |
| [2: Einen Browser-Agenten verbinden](lab2/README.md) | Tools entdecken, Chromium automatisieren und Tool-Aufrufe an einen Modellanbieter weiterleiten | [Browseradapter und Agent](lab2/code/README.md) |
| [3: Einen Wetterserver erstellen](lab3/README.md) | Typisierte Tools, Ressourcen und Prompts bereitstellen; stdio und HTTP debuggen | [Wetterbeispiel](lab3/code/weather_mcp/README.md) |
| [4: Einen Entwicklungs-Workflow automatisieren](lab4/README.md) | Das Klonen von GitHub und das Starten des Editors autorisieren; ohne externe Schreibvorgänge testen | [Git-/Editor-Beispiel](lab4/code/github_mcp_server/README.md) |

Das ursprüngliche [Workshop-Video](https://youtu.be/r34Csn3rkeQ) und die Screenshots
stammen aus der Zeit vor dieser Migration. Verwenden Sie den eingecheckten Code und die Befehle, statt
alte Toolkit-Vorlagendateien nachzubilden.

## Versionen und Voraussetzungen

Die reproduzierbare Basisversion ist CPython **3.13.17**, MCP-Python-SDK **2.3.0**,
OpenAI-Python-SDK **3.65.0**, Playwright **1.65.2**, debugpy **1.8.22**,
pytest **9.2.0**, und optional Inspector **2.18.0** mit Node.js **26.14.0 LTS**.
Die festgelegten Versionen des Modellanbieters und der Browserbibliothek sind getestete verfügbare Versionen,
keine Behauptung, dass es sich um die neuesten veröffentlichten Pakete handelt.

Installieren Sie zuerst Python und Git. Installieren Sie für die visuellen Übungen VS Code,
die Erweiterungen Python und Python Debugger sowie
[Microsoft Foundry Toolkit](https://github.com/microsoft/foundry-dev-tools).
GitHub Copilot ist optional. Für die standardmäßigen Browser- und
Wetter-/Abläufe oder die automatisierten Tests sind keine Azure-Ressource und keine Anmeldedaten erforderlich.

**Microsoft Foundry** ist der aktuelle Produktname. Die Beschriftungen in der Toolkit-Benutzeroberfläche und die
Verfügbarkeit der Anbieter hängen von der Erweiterungsversion und dem Konto ab. Ein Modell-
Bereitstellungsname gehört zu Ihrer Ressource; ersetzen Sie ihn nicht durch einen Modellnamen aus
einem alten Screenshot. Der optionale Agent verwendet
[die v1-API von Azure OpenAI in Microsoft Foundry Models](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
unter `/openai/v1/`, nicht den eingestellten GitHub-Models-Endpunkt oder eine veraltete Vorschau-API.

## Das vollständige Modul installieren und testen

Führen Sie diese PowerShell-Befehle in diesem Verzeichnis aus. Ein kurzer Pfad zur virtuellen Umgebung
vermeidet die alte Windows-Beschränkung für die maximale Pfadlänge bei der `pywin32` Abhängigkeit.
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

Es wird eine von null verschiedene Anzahl an Tests und es werden keine Fehler erwartet. Beim Standardlauf des Agenten wird
Chromium gestartet, eine mitgelieferte Seite aufgerufen und `resultType: "complete"` ausgegeben, mit
`structuredContent.title` gleich `MCP browser lesson`. Es wird kein Modell aufgerufen.
Unter macOS/und Linux verwenden Sie `python3`einen kurzen Pfad wie `/tmp/mcp10-env`und den
zugehörigen `bin/python`; für die Systemvoraussetzungen von Playwright unter Linux sind möglicherweise
`python -m playwright install --with-deps chromium`.

Die eingecheckten Lock-Dateien enthalten exakte Abhängigkeitsversionen und Hashes. Alternativ zu pip können Sie
uv installieren **0.13.10** und Folgendes ausführen:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-uv"
uv sync --frozen --extra dev --python 3.13.17
uv run --frozen python -m playwright install chromium
uv run --frozen python -m pytest -q tests
```

Dies sind Lektionen, die direkt aus dem Quellcode ausgeführt werden, keine installierten Python-Distributionen. Falls ein
Paket-Host nicht verfügbar ist, verwenden Sie einen genehmigten Mirror oder beheben Sie das TLS-
Problem; deaktivieren Sie nicht die Zertifikatsprüfung. Siehe
[Inspector-Einrichtung](inspector/README.md) für den optionalen Weg zum Erstellen aus dem Quellcode.

### Abhängigkeiten ändern

Halten Sie `pyproject.toml`, `uv.lock`, und `requirements.lock` synchron. Nach einer
bewussten Änderung der Abhängigkeiten verwenden Sie die dokumentierte uv-Version, um beide Lock-Dateien aus diesem Verzeichnis neu zu erstellen:
Aktualisieren Sie bei Bedarf die oben angegebene Versionsbasis. Der Sample-Validierungsworkflow

```powershell
uv lock
uv export --frozen --extra dev --no-emit-project -o requirements.lock
```

prüft, ob das Manifest mit
übereinstimmt und ob die per Hash geprüften `uv.lock` Anforderungen mit einem eingefrorenen Export übereinstimmen. Anschließend testet er beide dokumentierten Installations-
Pfade in separaten, sauberen Umgebungen, einschließlich der Tests des lokalen HTTP-Client-
Servers und des standardmäßigen Ablaufs des Browser-Agenten mit einer lokalen Seite. Diese Prüfungen/überprüfen weder den optionalen Zugriff auf ein Live-Modell noch die Azure-Anmeldung oder externe Schreibvorgänge auf GitHub.
Die Verbindung verstehen
In diesen Beispielen kann ein Client durch die Erkennung die Identität, unterstützten Versionen und Fähigkeiten des Servers ermitteln. Der Client verwendet

## gefolgt von

, überprüft die typisierte Antwort,
und übernimmt sie. Dadurch wird der synthetische Erkennungscache umgangen, der im Modus mit expliziter Version befüllt wird. Dieser Vorgang überprüft die angekündigte Version und greift niemals zurück auf
`Client(..., mode="2026-07-28")` . SDK 2.3.0 verarbeitet Metadaten zu Version, Client-Fähigkeiten
`client.session.send_discover("2026-07-28")`und Identität pro Anfrage sowie HTTP-
Header, Serveridentität,
Cache-Hinweise und
. Jede HTTP-Anfrage ist eigenständig; die `initialize`Beispiele verwenden weder
, fortsetzbares SSE noch einen impliziten Verbindungszustand. `Mcp-Method`/`Mcp-Name` Die Tests prüfen SDK-Routen für Tools, Ressourcen und Prompts. Sie verwenden
synthetische Wetterdaten, ein temporäres lokales Git-Repository, einen aufgezeichneten Editor-Aufruf `resultType`und simulierte Anbieterantworten. Sie erstellen keine GitHub-
Repositories, öffnen keinen Editor, stellen nichts in Azure bereit und verursachen keine Modellkosten. `Mcp-Session-Id`Sicher verbinden und bereitstellen

Bevorzugen Sie stdio für Desktop-Tools. HTTP bindet nur an
; die Host-
Origin-Zulassungsliste ist aktiviert. Ein in der Cloud gehosteter Agent kann nicht auf Ihre lokale Loopback-Adresse zugreifen. Die HTTP-Server in den Labs verfügen über keine Authentifizierung und sind keine Produktionsdienste. Machen Sie sie nicht über öffentliche Tunnel zugänglich und ändern Sie die Bind-Adresse nicht
zu

## als Abkürzung.

Implementieren Sie für die Produktion TLS, MCP-Autorisierung mit an die Zielgruppe gebundenen Tokens, `127.0.0.1`Tool-Berechtigungen pro Benutzer, eine explizite Origin-Zulassungsliste, Kontingente, Timeouts/und isolierte Worker. Leiten Sie keine Anmeldedaten von Anbietern an MCP-Server weiter und
akzeptieren Sie keinen Seitentext eines Servers als maßgebliche Anweisung für Änderungen. Lesen Sie vor der Bereitstellung die
MCP-Sicherheits-Best-Practices
.
Fehlerbehebung `0.0.0.0` Falls

nicht 3.13.17 ist, installieren Sie diese Version und erstellen Sie die Umgebung neu,
bevor Sie die Lock-Datei installieren.
Falls Chromium nicht installiert ist, führen Sie den Befehl
erneut aus/und verwenden Sie dabei denselben
[Interpreter, mit dem Sie den Agenten ausführen.](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices)
Falls Port 3001 bereits verwendet wird, beenden Sie den anderen Server, bevor Sie den nächsten starten, oder legen Sie

## fest

- und aktualisieren Sie die Client-URL. `python --version` Falls
  eine Zeitüberschreitung verursacht, prüfen Sie die Python-Version, die Umgebung und die
- Serverfehler. Der Lauf war erst erfolgreich, wenn die Erkennung abgeschlossen ist. `playwright install chromium` Ein Test mit einer Fixture belegt nicht, dass ein Live-Anbieter, ein GitHub-Klon oder ein Desktop-Host funktioniert. Führen Sie die optionalen Live-Schritte jedes Labs separat aus.
  Nächste Schritte `$python` Beginnen Sie mit
- Lab 1
  . Fahren Sie nach Lab 4 fort mit `PORT` Modul 11: Praktische MCP-Server-Labs
- MCP-Workflows mit dem Microsoft Foundry Toolkit erstellen `server/discover` Vorherige Lektion des Lernpfads:
  Modul 07: Erkenntnisse aus der frühen Einführung
- Wenden Sie die MCP-Konzepte auf einen Browser-Agenten, einen Wetterserver und einen
  autorisierten Git-

## Editor-Workflow an.

Diese Lektion richtet sich nach [MCP-Spezifikation 2026-07-28](lab1/README.md)Dies ist eine
[mittelschwere](../11-MCPServerHandsOnLabs/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->