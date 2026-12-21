# VS Code-Konfigurationsbeispiel

Diese Lektion orientiert sich an der [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Konfiguriere einen lokalen Server für Copilot in VS Code und vergleiche anschließend das ältere
vom Editor verwaltete Konfigurationsformat.

## Was du lernst

Füge einen stdio-Server hinzu und überprüfe das Ergebnis eines Tool-Aufrufs.

## Voraussetzungen

Verwende VS Code mit Copilot und dem [TypeScript-first-Server](../../01-first-server/solution/typescript/README.md)
der in einem vollständigen Repository-Klon erstellt wurde.

## Aktuelle Copilot-Einrichtung

Erstelle den [TypeScript-first-Server](../../01-first-server/solution/typescript/README.md).
Führe in einer Copilot-Sitzung **MCP: Add Server**, wähle **Command (stdio)**,
und gib `node` gefolgt vom absoluten Pfad zum erstellten `build/index.js`.
Nenne ihn `hello-mcp` und wähle **Global** > **Copilot Global**. Bitte Copilot,
sein `add` Tool zu verwenden und überprüfe das Tool-Ergebnis. Siehe die [Lektion](../README.md)
für die vollständigen Schritte.

## Veraltetes Konfigurationsbeispiel

Die folgende Konfiguration ist ein älteres, vom Editor verwaltetes Beispiel für den veralteten
Local-Harness. Geeignete Einträge können an Copilot weitergeleitet werden, aber die
nur für Local spezifische Eingabeaufforderung im .NET-Beispiel kann nicht weitergeleitet werden. Siehe die
[Konfigurationsreferenz](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
bevor du sie wiederverwendest.

### Alte, vom Editor verwaltete mcp.json

Hier ist eine Datei, die du als Referenz verwenden kannst, [mcp.json](../../../../../03-GettingStarted/04-vscode/solution/mcp.json). Kopiere sie in einen `.vscode` Ordner im in VS Code geöffneten Arbeitsbereich.

Ändere den Servereintrag bei Bedarf so, dass er auf deinen Server verweist, einschließlich des vollständigen Befehls zu dessen Ausführung. Verwende einen absoluten Pfad oder `${workspaceFolder}`: einen relativen Pfad wie `build/index.js` funktioniert nur, wenn der geöffnete Arbeitsbereich der eigene Ordner des Servers ist.

In der oben genannten Beispieldatei sieht der Servereintrag so aus. Es wird davon ausgegangen, dass du dieses Repository als Arbeitsbereich geöffnet hast, und der TypeScript-Server wird gestartet aus [01-first-server](../../../../../03-GettingStarted/01-first-server/solution/typescript), also erstelle diesen Server zuerst:

```bash
cd 03-GettingStarted/01-first-server/solution/typescript
npm install
npm run build
```

<details>
<summary>Node.js</summary>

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

Möglicherweise musst du das Stammverzeichnis des GitHub-Repositorys eingeben, das mit dem Befehl abgerufen werden kann, `git rev-parse --show-toplevel`.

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

Der Node.js-Eintrag entspricht dem Ausführen von `node <repository-root>/03-GettingStarted/01-first-server/solution/typescript/build/index.js`. Der .NET-Eintrag funktioniert auch mit `${workspaceFolder}` anstelle von `${input:repository-root}` wenn du das Repository als Arbeitsbereich geöffnet hast.

- Ändere diesen Servereintrag entsprechend dem Speicherort deiner Serverdatei oder den Anforderungen zum Starten deines Servers, abhängig von der gewählten Laufzeitumgebung und dem Speicherort des Servers.

## Die Funktionen des veralteten Servers verwenden

- Klicke auf das `play` Symbol, nachdem du *mcp.json* zum *.vscode* Ordner hinzugefügt hast,

    Beobachte, wie sich das Tooling-Symbol ändert und die Anzahl der verfügbaren Tools erhöht. Das Tooling-Symbol befindet sich direkt über dem Chatfeld in GitHub Copilot.

## Ein Tool in der veralteten Schnittstelle ausführen

- Gib in deinem Chatfenster eine Eingabeaufforderung ein, die zur Beschreibung deines Tools passt. Um beispielsweise das Tool `add` auszulösen, gib etwas wie „add 3 to 20“ ein.

    Über dem Chattexteingabefeld sollte ein Tool angezeigt werden, das du auswählen kannst, um es auszuführen, wie hier zu sehen:

    ![Frühere Chatoberfläche, die um Genehmigung zum Ausführen des add-Tools bittet.](../../../../../translated_images/de/vscode-agent.d5a0e0b897331060.webp)

    Wenn du das Tool auswählst, sollte ein numerisches Ergebnis „23“ lauten, sofern deine Eingabeaufforderung wie oben beschrieben war.

## Fehlerbehebung

Wenn Copilot den Server nicht starten kann, prüfe, ob der Server erstellt wurde und ob der
konfigurierte absolute Pfad auf `build/index.js`.

## Teste dein Verständnis

Worauf bezieht sich `${workspaceFolder}` im vom Editor verwalteten Beispiel? Es ist der
Ordner, den du in VS Code geöffnet hast, daher muss der Serverpfad relativ zu diesem
Ordner sein. Die native Copilot-Konfiguration verwendet ein anderes Format.

## Zusammenfassung

Die aktuelle Copilot-Einrichtung und die ältere, vom Editor verwaltete Konfiguration verwenden unterschiedliche
Formate zum Registrieren eines Servers.

## Wie geht es weiter?

Fahre mit dem [stdio-Transport fort](../../05-stdio-server/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->