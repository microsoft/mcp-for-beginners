# GitHub-Workflow-MCP-Server

Lerne die explizite Autorisierung für Git-Klonvorgänge und Editorstarts kennen.
Diese Lektion richtet sich nach [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Verwende CPython **3.13.17**, MCP SDK **2.3.0**, optional debugpy **1.8.22**,
und optional Inspector **2.18.0**. Diese lokalen Lernwerkzeuge sind kein
authentifizierter Produktionsdienst.

Dies ist die ausführbare Begleitversion zu [Lab 4](../../README.md). Der Server stellt
zwei Tools bereit, aber der Operator muss deren Nebenwirkungen ausdrücklich autorisieren.
Eine Allowlist ist die Menge der Repository-URLs, die der Operator zulässt.

## Installieren und ausführen

In diesem Verzeichnis in PowerShell:

```powershell
python -m venv "$env:TEMP\mcp10-github"
$python = "$env:TEMP\mcp10-github\Scripts\python.exe"
& $python -m pip install --require-hashes -r requirements.lock
& $python .\src\__init__.py http
```

Der Endpunkt ist `http://127.0.0.1:3001/mcp`. Verwende für stdio-Clients denselben
Interpreter mit `src\__init__.py stdio`. Beide Tools werden sofort aufgelistet,
aber Nebenwirkungen werden verweigert, bis der Operator Berechtigungen konfiguriert.
Beende den HTTP-Server nach Abschluss mit Ctrl+C.

Setze für uv `UV_PROJECT_ENVIRONMENT` auf einen kurzen, dedizierten Pfad wie
`$env:TEMP\mcp10-github-uv`. Führe für die eingecheckte transitive Auflösung
`uv sync --frozen --extra dev
--python 3.13.17`aus und dann `uv run --frozen python src/__init__.py http`.
Siehe die [Einrichtungs- und Plattformhinweise des Moduls](../../../README.md#install-and-test-the-complete-module).

## Einen bestimmten Workflow autorisieren

Stoppe den Listener, bevor du seine Umgebung änderst. Wähle in deinem eigenen Terminal
einen dedizierten, vorhandenen Arbeitsbereich aus, der nicht der Curriculum-Checkout ist.
Verwende ein HTTPS-GitHub-Repository, für das du Leseberechtigung hast:

```powershell
$env:MCP_WORKSPACE = "C:\mcp-workshop"
$env:MCP_ALLOWED_REPOSITORIES = "https://github.com/YOUR-OWNER/YOUR-REPOSITORY"
# Optional, only after approving desktop launches:
$env:MCP_ALLOW_EDITOR = "1"
$env:MCP_VSCODE_EXE = "C:\PATH-TO-TRUSTED-VSCODE\Code.exe"
& $python .\src\__init__.py http
```

Erstelle `C:\mcp-workshop` zuerst selbst; der Server wählt keinen Arbeitsbereich
aus. Unter macOS/und Linux verwende einen absoluten nativen VS-Code-Programmdateipfad, keinen
Shell-Wrapper. Insiders verwendet `MCP_VSCODE_INSIDERS_EXE` und das
`use_insiders: true` Tool-Argument.

| Tool | Argumente | Erfolgreiches strukturiertes Ergebnis |
| --- | --- | --- |
| `git_clone_repo` | `repo_url`, `target_folder` | Ordner und URL |
| `open_in_vscode` | `folder_path`, `use_insiders` | Ordner und Editor |

Verwende zum Klonen eine exakt übereinstimmende URL aus der Allowlist und einen neuen relativen Zielordner.
Der Editorstart benötigt einen vorhandenen relativen Ordner und optional `use_insiders`.
Mehrere genehmigte Repository-URLs können durch Kommas getrennt werden. Keine Platzhalter,
Zugangsdaten in URLs, lokalen Git-URLs oder beliebigen Hosts werden akzeptiert.
Submodule werden nicht rekursiv geklont. Ordnerargumente müssen strikt
innerhalb des Arbeitsbereichs aufgelöst werden. Gewähre nicht vertrauenswürdigen lokalen Benutzern keinen Schreibzugriff auf diesen
Arbeitsbereich: Pfadprüfungen sind kein Schutz vor gleichzeitigen Änderungen am Dateisystem.

Teste zuerst die Tool-Erkennung und das Ablehnungsverhalten mit den
[gemeinsamen Inspector-Anweisungen](../../../inspector/README.md). Ein echter Klon
erfordert die Genehmigung des Operators und Netzwerkzugriff. Ein Tool-Ergebnis, das den Editorstart bestätigt,
beweist nicht, dass dessen GUI gerendert wurde oder das Projekt vertrauenswürdig ist.
Überprüfe geklonten Code und verwende VS-Code-Workspace-Trust, bevor du Erweiterungen,
Aufgaben oder Projektskripte aktivierst.

## Debuggen und testen

Stoppe den Listener und starte ihn unter debugpy:

```powershell
& $python -m debugpy --listen 127.0.0.1:5678 --wait-for-client `
    .\src\__init__.py http
```

Wähle in VS Code die Umgebung aus und verbinde den Python Debugger mit Port 5678.
Verbinde den MCP-Client separat; es gibt kein automatisches Toolkit-Startprofil.

Um die Tools ohne externe GitHub- oder Desktop-Aktionen auszuüben, verwende die
[Validierungsumgebung im Modulstammverzeichnis](../../../README.md#install-and-test-the-complete-module).
Im Modulverzeichnis:

```powershell
& $python -m pytest -q tests\test_tools.py tests\test_protocol.py
```

Die Tests verwenden ein temporäres Git-Repository, einen abgefangenen Editorprozess und den echten MCP-
Tool-Aufruf. Sie klonen nicht von GitHub, ändern nicht den Curriculum-Checkout
und starten keinen tatsächlichen Editor.

## Einsatzgrenzen

HTTP bindet an Loopback mit einer exakten Host-/Origin-Allowlist. Setze `PORT` um sie zu ändern
und aktualisiere alle Client-URLs. Veröffentliche den nicht authentifizierten Listener nicht.
Bevorzuge stdio für Desktopanwendungen. Für den Produktionseinsatz sind die
[Autorisierungs- und Isolationskontrollen](../../../README.md#connect-and-deploy-safely)
erforderlich, die in der Modulübersicht beschrieben sind.

## Fehlerbehebung

- Wenn das Klonen verweigert wird, prüfe, ob die URL exakt einem Eintrag in
  `MCP_ALLOWED_REPOSITORIES`entspricht und ob `MCP_WORKSPACE` vorhanden ist. Starte den
  Server neu, nachdem du Umgebungsvariablen geändert hast.
- Wenn das Ziel bereits existiert, wähle einen anderen relativen Ordner. Prüfe nach einer
  Zeitüberschreitung ein etwaiges unvollständiges Ziel, bevor du es erneut versuchst.
- Wenn der Editorstart verweigert wird, bestätige deine Genehmigung, `MCP_ALLOW_EDITOR`,
  den nativen Programmdateipfad und den vorhandenen Ordner. Ein Startversuch
  beweist nicht, dass sich ein Editorfenster geöffnet hat.
- Wenn Port 3001 belegt ist, stoppe den anderen Listener oder setze `PORT` und aktualisiere die
  Client-URL.

Zurück zu [Lab 4](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->