# Beispiel für die VS-Code-Konfiguration

Diese Lektion bezieht sich auf die [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Konfigurieren Sie einen lokalen Server für Copilot in VS Code und vergleichen Sie anschließend
das Legacy-Konfigurationsformat, das vom Editor verwaltet wird.

## Das lernen Sie

Fügen Sie einen stdio-Server hinzu und überprüfen Sie das Ergebnis eines Tool-Aufrufs.

## Voraussetzungen

Verwenden Sie VS Code mit Copilot und den [TypeScript-first-Server](../../01-first-server/solution/typescript/README.md),
der in einem vollständigen Klon des Repositorys erstellt wurde.

## Aktuelle Copilot-Einrichtung

Erstellen Sie den [TypeScript-first-Server](../../01-first-server/solution/typescript/README.md).
Führen Sie in einer Copilot-Sitzung **MCP: Add Server** aus, wählen Sie **Command (stdio)**
und geben Sie `node` gefolgt vom absoluten Pfad zur erstellten Datei `build/index.js` ein.
Geben Sie ihm den Namen `hello-mcp` und wählen Sie **Global** > **Copilot Global**. Bitten Sie Copilot,
sein Tool `add` zu verwenden, und überprüfen Sie das Tool-Ergebnis. Die vollständigen Schritte finden Sie in der [Lektion](../README.md)
.

## Beispiel für eine Legacy-Konfiguration

Die folgende Konfiguration ist ein älteres, vom Editor verwaltetes Beispiel für den veralteten
Local-Harness. Geeignete Einträge können an Copilot weitergeleitet werden, der
Local-spezifische Eingabe-Prompt im .NET-Beispiel jedoch nicht. Lesen Sie die
[Konfigurationsreferenz](https://code.visualstudio.com/docs/agents/reference/mcp-configuration),
bevor Sie sie wiederverwenden.

### Vom Editor verwaltete Legacy-mcp.json

Hier ist eine Datei als Referenz, [mcp.json](../../../../../03-GettingStarted/04-vscode/solution/mcp.json). Kopieren Sie sie in einen `.vscode`-Ordner im Workspace, den Sie in VS Code öffnen.

Ändern Sie den Servereintrag nach Bedarf, damit er auf Ihren Server verweist, einschließlich des vollständigen Befehls zum Ausführen. Verwenden Sie einen absoluten Pfad oder `${workspaceFolder}`: Ein relativer Pfad wie `build/index.js` funktioniert nur, wenn der geöffnete Workspace der eigene Ordner des Servers ist.

In der oben genannten Beispieldatei sieht der Servereintrag folgendermaßen aus. Er setzt voraus, dass Sie dieses Repository als Workspace geöffnet haben, und startet den TypeScript-Server aus [01-first-server](../../../../../03-GettingStarted/01-first-server/solution/typescript). Erstellen Sie diesen Server daher zuerst:

```bash
cd 03-GettingStarted/01-first-server/solution/typescript
npm install
npm run build
```

<details>
<summary>node.js</summary>

```json
{
    "servers": {
        "hello-mcp": {
            "type": "stdio",
            "command": "node",
            "args": [
                "${workspaceFolder}/03-GettingStarted/01-first-server/solution/typescript/build/index.js"
            ]
        }
    }
}
```

</details>

<details>
<summary>.NET</summary>

Möglicherweise müssen Sie das Stammverzeichnis des GitHub-Repositorys eingeben. Dieses lässt sich mit dem Befehl `git rev-parse --show-toplevel` abrufen.

```jsonc
{
  "inputs": [
    {
      "type": "promptString",
      "id": "repository-root",
      "description": "The absolute path to the repository root"
    }
  ],
  "servers": {
    "calculator-mcp-dotnet": {
      "type": "stdio",
      "command": "dotnet",
      "args": [
        "run",
        "--project",
        "${input:repository-root}/03-GettingStarted/02-client/solution/server/server.csproj"
      ]
    }
  }
}
```

</details>

Der node.js-Eintrag entspricht der Ausführung von `node <repository-root>/03-GettingStarted/01-first-server/solution/typescript/build/index.js`. Der .NET-Eintrag funktioniert auch mit `${workspaceFolder}` anstelle von `${input:repository-root}`, wenn Sie das Repository als Workspace geöffnet haben.

- Ändern Sie diesen Servereintrag passend zum Speicherort Ihrer Serverdatei oder den Anforderungen zum Starten Ihres Servers, abhängig von der gewählten Laufzeitumgebung und dem Speicherort des Servers.

## Features im Legacy-Server verwenden

- Klicken Sie auf das Symbol `play`, nachdem Sie *mcp.json* zum Ordner *.vscode* hinzugefügt haben,

    Beachten Sie, dass sich das Tooling-Symbol ändert und die Anzahl der verfügbaren Tools steigt. Das Tooling-Symbol befindet sich direkt über dem Chat-Eingabefeld in GitHub Copilot.

## Ein Tool in der Legacy-Oberfläche ausführen

- Geben Sie in Ihrem Chatfenster einen Prompt ein, der zur Beschreibung Ihres Tools passt. Um beispielsweise das Tool `add` auszulösen, geben Sie etwas wie „add 3 to 20“ ein.

    Über dem Chat-Textfeld sollte ein Tool angezeigt werden, das Sie auswählen können, um es wie in dieser Abbildung auszuführen:

    ![Frühere Chat-Oberfläche mit der Aufforderung, die Ausführung des Add-Tools zu genehmigen.](../../../../../translated_images/de/vscode-agent.d5a0e0b897331060.webp)

    Bei Auswahl des Tools sollte ein numerisches Ergebnis „23“ ausgegeben werden, wenn Ihr Prompt dem zuvor genannten Beispiel entsprach.

## Fehlerbehebung

Wenn Copilot den Server nicht starten kann, überprüfen Sie, ob der Server erstellt wurde und ob der
konfigurierte absolute Pfad auf `build/index.js` verweist.

## Überprüfen Sie Ihr Verständnis

Worauf bezieht sich `${workspaceFolder}` im vom Editor verwalteten Beispiel? Es ist der
Ordner, den Sie in VS Code geöffnet haben. Daher muss der Serverpfad relativ zu diesem
Ordner sein. Die native Copilot-Konfiguration verwendet ein anderes Format.

## Zusammenfassung

Die aktuelle Copilot-Einrichtung und die vom Editor verwaltete Legacy-Konfiguration verwenden unterschiedliche
Formate zum Registrieren eines Servers.

## Wie geht es weiter?

Fahren Sie mit dem [stdio-Transport](../../05-stdio-server/README.md) fort.


---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->