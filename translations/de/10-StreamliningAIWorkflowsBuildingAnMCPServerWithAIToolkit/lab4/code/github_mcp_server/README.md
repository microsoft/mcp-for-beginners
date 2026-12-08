# GitHub-Workflow-MCP-Server

Lernen Sie die ausdrückliche Autorisierung für Git-Klonvorgänge und Editorstarts kennen.
Diese Lektion richtet sich an [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Verwenden Sie CPython **3.13.17**, MCP-SDK **2.3.0**, das optionale debugpy **1.8.22**,
und den optionalen Inspector **2.17.0**. Diese lokalen Lehrtools sind kein
authentifizierter Produktionsdienst.

Dies ist die ausführbare Begleitung zu [Lab 4](../../README.md). Der Server stellt
zwei Tools bereit, aber der Operator muss deren Nebenwirkungen ausdrücklich autorisieren.
Eine Allowlist ist die Menge der Repository-URLs, die der Operator zulässt.

## Installieren und ausführen

Führen Sie in PowerShell in diesem Verzeichnis Folgendes aus:

```powershell
python -m venv "$env:TEMP\mcp10-github"
$python = "$env:TEMP\mcp10-github\Scripts\python.exe"
& $python -m pip install --require-hashes -r requirements.lock
& $python .\src\__init__.py http
```

Der Endpunkt ist `http://127.0.0.1:3001/mcp`. Verwenden Sie für stdio-Clients denselben
Interpreter mit `src\__init__.py stdio`. Beide Tools werden sofort aufgelistet,
aber Nebenwirkungen werden abgelehnt, bis der Operator Berechtigungen konfiguriert.
Beenden Sie den HTTP-Server nach Abschluss mit Ctrl+C.

Legen Sie für uv `UV_PROJECT_ENVIRONMENT` auf einen kurzen, eigens dafür vorgesehenen Pfad fest, zum Beispiel
`$env:TEMP\mcp10-github-uv`. Führen Sie für die festgeschriebene transitive Auflösung
`uv sync --frozen --extra dev
--python 3.13.17`aus und anschließend `uv run --frozen python src/__init__.py http`.
Siehe die Einrichtungs- und Plattformhinweise des [Moduls](../../../README.md#install-and-test-the-complete-module).

## Einen bestimmten Workflow autorisieren

Beenden Sie den Listener, bevor Sie seine Umgebung ändern. Wählen Sie in Ihrem eigenen Terminal
einen vorhandenen, eigens dafür vorgesehenen Arbeitsbereich aus, der nicht der Curriculum-Checkout ist.
Verwenden Sie ein HTTPS-GitHub-Repository, für das Sie Leseberechtigung haben:

```powershell
$env:MCP_WORKSPACE = "C:\mcp-workshop"
$env:MCP_ALLOWED_REPOSITORIES = "https://github.com/YOUR-OWNER/YOUR-REPOSITORY"
# Optional, only after approving desktop launches:
$env:MCP_ALLOW_EDITOR = "1"
$env:MCP_VSCODE_EXE = "C:\PATH-TO-TRUSTED-VSCODE\Code.exe"
& $python .\src\__init__.py http
```

Erstellen Sie `C:\mcp-workshop` zuerst selbst; der Server wählt keinen Arbeitsbereich
macOS/Linux verwenden Sie einen absoluten nativen Pfad zur VS-Code-Programmdatei, keinen
Shell-Wrapper. Für Insiders verwenden Sie `MCP_VSCODE_INSIDERS_EXE` und das
`use_insiders: true` Tool-Argument.

| Tool | Argumente | Erfolgreiches strukturiertes Ergebnis |
| --- | --- | --- |
| `git_clone_repo` | `repo_url`, `target_folder` | Ordner und URL |
| `open_in_vscode` | `folder_path`, `use_insiders` | Ordner und Editor |

Verwenden Sie zum Klonen eine exakte URL aus der Allowlist und einen neuen relativen Zielordner.
Zum Starten des Editors ist ein vorhandener relativer Ordner erforderlich; optional kann `use_insiders`.
Mehrere genehmigte Repository-URLs können durch Kommas getrennt werden. Platzhalter,
Anmeldedaten in URLs, lokale Git-URLs und beliebige Hosts werden nicht akzeptiert.
Submodule werden nicht rekursiv geklont. Ordnerargumente müssen sich strikt
innerhalb des Arbeitsbereichs auflösen. Gewähren Sie nicht vertrauenswürdigen lokalen Benutzern keinen Schreibzugriff auf diesen
Arbeitsbereich: Pfadprüfungen bieten keinen Schutz vor gleichzeitigen Änderungen am Dateisystem.

Testen Sie zuerst die Tool-Erkennung und das Ablehnungsverhalten anhand der
[gemeinsamen Inspector-Anleitung](../../../inspector/README.md). Ein echter Klonvorgang
erfordert die Genehmigung des Operators und Netzwerkzugriff. Ein Tool-Ergebnis, das den Start des Editors bestätigt,
beweist nicht, dass dessen GUI angezeigt wurde oder dass das Projekt vertrauenswürdig ist.
Überprüfen Sie geklonten Code und verwenden Sie VS Code Workspace Trust, bevor Sie Erweiterungen,
Tasks oder Projektskripte aktivieren.

## Debuggen und testen

Beenden Sie den Listener und starten Sie ihn unter debugpy:

```powershell
& $python -m debugpy --listen 127.0.0.1:5678 --wait-for-client `
    .\src\__init__.py http
```

Wählen Sie in VS Code die Umgebung aus und verbinden Sie den Python Debugger mit Port 5678.
Verbinden Sie den MCP-Client separat; es gibt kein automatisches Toolkit-Startprofil.

Um die Tools ohne externe GitHub- oder Desktop-Aktionen zu testen, verwenden Sie die
[Validierungsumgebung im Modulstammverzeichnis](../../../README.md#install-and-test-the-complete-module).
Führen Sie im Modulverzeichnis Folgendes aus:

```powershell
& $python -m pytest -q tests\test_tools.py tests\test_protocol.py
```

Die Tests verwenden ein temporäres Git-Repository, einen abgefangenen Editorprozess und den echten MCP-
Tool-Aufruf. Sie klonen nichts von GitHub, ändern nicht den Curriculum-Checkout
und starten keinen tatsächlichen Editor.

## Einsatzgrenzen

HTTP bindet an Loopback mit einer exakten Host/Origin-Allowlist. Legen Sie `PORT` fest, um sie zu ändern,
und aktualisieren Sie alle Client-URLs. Veröffentlichen Sie den nicht authentifizierten Listener nicht.
Bevorzugen Sie für Desktop-Anwendungen stdio. Für den Produktionseinsatz sind die
[Autorisierungs- und Isolierungskontrollen](../../../README.md#connect-and-deploy-safely)
erforderlich, die in der Modulübersicht beschrieben sind.

## Fehlerbehebung

- Wenn das Klonen abgelehnt wird, prüfen Sie, ob die URL genau mit einem Eintrag in
  `MCP_ALLOWED_REPOSITORIES`übereinstimmt und ob `MCP_WORKSPACE` vorhanden ist. Starten Sie den
  Server neu, nachdem Sie Umgebungsvariablen geändert haben.
- Wenn das Ziel bereits existiert, wählen Sie einen anderen relativen Ordner. Prüfen Sie nach einem
  Timeout ein eventuell teilweise angelegtes Ziel, bevor Sie es erneut versuchen.
- Wenn der Editorstart abgelehnt wird, überprüfen Sie Ihre Genehmigung, `MCP_ALLOW_EDITOR`,
  den nativen Programmpfad und den vorhandenen Ordner. Ein Startversuch
  beweist nicht, dass ein Editorfenster geöffnet wurde.
- Wenn Port 3001 belegt ist, beenden Sie den anderen Listener oder legen Sie `PORT` fest und aktualisieren Sie die
  Client-URL.

Zurück zu [Lab 4](../../README.md).


---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->