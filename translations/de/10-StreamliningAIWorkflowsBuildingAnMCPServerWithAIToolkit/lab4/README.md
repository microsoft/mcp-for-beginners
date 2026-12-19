# Lab 4: Einen GitHub- und VS-Code-Workflow automatisieren

Erstellen Sie MCP-Tools, die ein ausdrücklich autorisiertes GitHub-Repository klonen und
den resultierenden Ordner in VS Code mit dem MCP SDK **2.3.0**.
Diese Lektion basiert auf [der MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
**Niveau:** Mittelstufe. **Dauer:** 45–90 Minuten, ohne Einrichtung, Downloads
und Cloud-Bereitstellung.

## Lernziele

- Die Absicht des Modells von der Autorisierung durch den Betreiber trennen.
- Dateisystem- und Prozesszugriff einschränken, bevor einem Agenten Tools hinzugefügt werden.
- Typisierte Ergebnisse und explizite Ausführungsfehler zurückgeben.
- Tools mit Seiteneffekten über echte MCP-Routen und isolierte Test-Fixtures testen.
- Lokalen Beispielcode von einem authentifizierten Produktionsdienst unterscheiden.

## Voraussetzungen

Schließen Sie [die Labs 1–3](../README.md#learning-path)ab. Installieren Sie CPython **3.13.17**
und Git. Zum tatsächlichen Starten des Editors sind außerdem VS Code oder VS Code
Insiders sowie die ausdrückliche Zustimmung des Betreibers erforderlich. Zum Debuggen wird optional debugpy
**1.8.22** und [Inspector **2.18.0**](../inspector/README.md).
Für die Tests ist kein Modellabonnement erforderlich.

## Die Tools entwerfen

Lesen Sie [src/server.py](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/src/server.py). Es stellt
`git_clone_repo` und `open_in_vscode`bereit; das kopierte Wetter-Tool wurde entfernt.
Die Tools geben Pydantic-Modelle zurück, damit Clients maschinenlesbare Ausgaben erhalten.

Der Betreiber (die Person, die den Server ausführt,) konfiguriert ein dediziertes, vorhandenes
`MCP_WORKSPACE`. Eine Allowlist ist eine explizite Liste zulässiger Werte.
Jeder angeforderte Ordner muss sich nach strikter Pfadauflösung innerhalb davon befinden. Zum Klonen ist zusätzlich
eine exakte HTTPS-GitHub-URL in `MCP_ALLOWED_REPOSITORIES`.
erforderlich. Vorhandene Ziele werden abgelehnt. Der Git-Prozess ruft keine Submodule rekursiv ab
und hat ein begrenztes Zeitlimit. Es wird keine Shell verwendet.

Ein Projekt zu öffnen ist ein separater Vorgang mit Seiteneffekt. Erfordert werden `MCP_ALLOW_EDITOR=1`
und eine vertrauenswürdige native ausführbare Datei in `MCP_VSCODE_EXE` oder
`MCP_VSCODE_INSIDERS_EXE`. Die Tools wandeln einen vom Modell vorgegebenen Pfad nicht in
einen Shell-Befehl um und verlassen sich nicht auf Windows-Dateizuordnungen.

Eine Anmerkung wie `destructiveHint: false` ist beschreibende Metadaten, keine
Autorisierung. Für eine authentifizierte Bereitstellung sind weiterhin benutzerspezifische
Berechtigungen und ein Bestätigungsablauf vor dem Klonen oder Starten eines Editors erforderlich.

## Das Beispiel ausführen

Folgen Sie [den genauen Einrichtungsanweisungen und Befehlen des Beispiels](code/github_mcp_server/README.md).
Standardmäßig funktioniert die Erkennung, aber beide Tools verweigern Vorgänge mit Seiteneffekten. Behalten Sie diese
Standardeinstellung bei, während Sie Schemas und Fehlerausgaben im Inspector erkunden.
Versuchen Sie `git_clone_repo` mit einer HTTPS-GitHub-URL und einem neuen relativen Ordner
ohne eine Allowlist zu konfigurieren. Es sollte eine Fehlermeldung erscheinen, dass sich das Repository nicht
in `MCP_ALLOWED_REPOSITORIES`befindet; das Klonen sollte nicht gestartet werden.

Fügen Sie für den Desktop-Agent-Builder oder den Copilot-Agent-Modus den lokalen
Streamable-HTTP-Endpunkt manuell hinzu oder konfigurieren Sie den stdio-Prozess. Verwenden Sie nur eine Host-
Version, die das Zielprotokoll unterstützt, und genehmigen Sie nur die vorgesehenen Tools.
Wählen Sie ein verfügbares Modell in Ihrem Konto aus; verlassen Sie sich nicht auf einen Modellnamen aus
dem alten Workshop.

Nachdem der Betreiber den Workspace, die Repository-Allowlist und den Editor konfiguriert hat,
lautet ein Beispiel-Prompt:

```text
Clone the approved repository into a new lesson-project folder.
Show the result and ask before opening that folder in the editor.
Don't change, commit, push, or deploy anything in the cloned repository.
```

Tool-Prompts ersetzen keine vom Host erzwungene Bestätigung. Geben Sie keine
Anmeldedaten an und führen Sie diesen Prompt bei der automatisierten
Validierung nicht für ein echtes Repository aus.

## Ohne externe Änderungen testen

Aus der [Validierungsumgebung im Modulstammverzeichnis](../README.md#install-and-test-the-complete-module):

```powershell
& $python -m pytest -q tests\test_tools.py tests\test_protocol.py
```

Der Git-Test erstellt und klont ein temporäres lokales Repository. Er ersetzt nur
die externe GitHub-Quelle, sodass das tatsächliche Verhalten von Git und Dateisystem innerhalb
des Fixtures ausgeführt wird. Beim Editor-Test wird der genaue Aufruf des nativen Prozesses aufgezeichnet,
ohne eine Anwendung zu öffnen. Wiederholte Ziele, ungültige URLs, Pfadüberschreitungen,
Berechtigungs- und Zeitüberschreitungsfälle geben explizite Fehler über MCP zurück.

Diese Tests belegen weder einen echten GitHub-Klonvorgang noch eine Desktop-GUI. Führen Sie solche
Prüfungen nur mit gesonderter Genehmigung in einem eigens dafür vorgesehenen Verzeichnis aus. Lesen Sie vor der Bereitstellung
[die Produktionsgrenzen](../README.md#connect-and-deploy-safely) durch
eines Dienstes, der Prozesse startet.

## Prüfen und Fehler beheben

Warum ist der Beispiel-Prompt keine ausreichende Autorisierung? Das Modell kann ein Tool anfordern,
aber der Server setzt den Workspace, die URL-Allowlist und den Editor-Schalter durch;
ein Produktions-Host benötigt außerdem eine benutzerspezifische Bestätigung. Wenn ein Aufruf
trotz Genehmigung abgelehnt wird, überprüfen Sie anhand der
relativen Ordner und die Angaben [Beispielanweisungen](code/github_mcp_server/README.md#troubleshooting).

## Ergebnisse des Workshops

Sie haben die Modellauswahl, die moderne Tool-Erkennung, Browser-Automatisierung,
typisierte Wetterfunktionen und autorisierungsbewusste Workflow-Tools praktisch erprobt.
Zurück: [Lab 3: Einen Wetterserver erstellen und debuggen](../lab3/README.md).
Weiter zu
[Modul 11](../../11-MCPServerHandsOnLabs/README.md), oder kehren Sie zur
[Übersicht zu Modul 10](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->