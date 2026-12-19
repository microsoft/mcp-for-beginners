# Einen Server im GitHub Copilot-Agent-Modus verwenden

Diese Lektion bezieht sich auf [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Niveau:** Anfänger. **Geschätzte Dauer:** 45–90 Minuten, ohne Einrichtungszeit.
**Voraussetzung:** [Einen Client erstellen](../02-client/README.md), einen lokalen MCP
Server, Visual Studio Code und die GitHub-Copilot-Erweiterung.
Für die Übung werden Node.js 26.14.0 LTS und ein vollständiger Repository-Klon verwendet.

**Lernpfad:** [Zurück: Client mit einem LLM](../03-llm-client/README.md) |
[Weiter: stdio-Transport](../05-stdio-server/README.md).

Visual Studio Code mit GitHub Copilot ist ein MCP-Host. Der Host erstellt für jeden Server einen
MCP-Client und stellt so die Tools dieses Servers in deinem
Editor bereit. Ein GitHub-MCP-Server kann dir beispielsweise ermöglichen, über
Prompts mit GitHub zu arbeiten, anstatt jeden Befehl in ein Terminal einzugeben.

## Überblick

In dieser Lektion geht es darum, wie du einen MCP-Server mit einer Copilot-Sitzung in
Visual Studio Code verbindest.

## Lernziele

Am Ende dieser Lektion kannst du:

- Einen MCP-Server über Visual Studio Code verwenden.
- Funktionen wie Tools über GitHub Copilot ausführen.
- Visual Studio Code so konfigurieren, dass es deinen MCP-Server findet und verwaltet.

## Verwendung

Verwende die VS-Code-Oberfläche, um den Server zu einer Copilot-Sitzung hinzuzufügen. Überprüfe vor dem Start den
Befehl und die Berechtigungen des Servers.

### Frühere Beispiele der Benutzeroberfläche

Diese Screenshots zeigen eine frühere Benutzeroberfläche. Befolge die aktuellen Schritte
weiter unten für Copilot-Sitzungen.

![Früheres Chatmodus-Menü mit ausgewähltem Agent-Modus.](../../../../translated_images/de/chat-mode-agent.729a22473f822216.webp)
![Frühere Toolauswahl mit den Tools der fetch- und memory-Server.](../../../../translated_images/de/agent-mode-select-tools.522c7ba5df0848f8.webp)
![Frühere Serverliste mit angehaltenen fetch- und memory-Servern.](../../../../translated_images/de/mcp-list-servers.fce89eefe3f30032.webp)

In den nächsten Abschnitten sehen wir uns genauer an, wie wir die visuelle Benutzeroberfläche verwenden.

## Vorgehensweise

So gehen wir auf hoher Ebene vor:

- Eine Datei konfigurieren, damit sie unseren MCP-Server findet.
- Den Server starten/Eine Verbindung zum Server herstellen, damit er seine Funktionen auflistet.
- Diese Funktionen über die GitHub-Copilot-Chatoberfläche verwenden.

Nachdem wir nun den Ablauf kennen, wollen wir in einer Übung einen MCP-Server über Visual Studio Code verwenden.

## Übung: Einen Server verwenden

In dieser Übung konfigurieren wir Visual Studio Code so, dass es deinen MCP-Server findet und dieser über die GitHub-Copilot-Chatoberfläche verwendet werden kann.

### -1- Den Server erstellen

In diesem Beispiel wird vorausgesetzt, dass du dieses Repository in VS Code geöffnet hast. Es beginnt mit dem
[ersten TypeScript-Server](../01-first-server/solution/typescript/README.md).
Erstelle diesen Server zunächst in seinem eigenen Projektordner:

```bash
cd 03-GettingStarted/01-first-server/solution/typescript
npm install
npm run build
```

### -2- Den Server zu Copilot hinzufügen

1. Wähle in einer VS-Code-Chatsitzung **Copilot** als Sitzungsziel aus.
1. Öffne die Befehlspalette, führe **MCP: Add Server**, aus und wähle **Command
   (stdio)**.
1. Gib `node` gefolgt vom absoluten Pfad zur erstellten
   `01-first-server/solution/typescript/build/index.js` Datei in deinem Checkout ein.
   Setze den Pfad in Anführungszeichen, wenn er Leerzeichen enthält.
1. Benenne den Server `hello-mcp`und wähle **Global** > **Copilot Global**.
   Überprüfe die Vertrauensabfrage für den Server, bevor du sie bestätigst.

Die geführte Einrichtung verwendet die native Copilot-Konfiguration. Das ältere
`.vscode/mcp.json` `servers` Format wird vom Editor verwaltet und gehört zum
veralteten Local-Harness. Geeignete vorhandene Einträge können weitergeleitet werden, sollten aber
nicht als Standardeinstellung für eine neue Copilot-Einrichtung verwendet werden. Siehe die
[Konfigurationsreferenz](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
zu gemeinsamer Nutzung im Arbeitsbereich und Kompatibilität.

### -3- Ein Tool ausführen

1. Bitte Copilot, das `hello-mcp` addition-Tool zu verwenden, um 22 und 1 zu addieren.
1. Überprüfe den Toolaufruf und genehmige ihn gegebenenfalls. Sieh dir die Details des Toolaufrufs an,
   um zu bestätigen, dass das `add` Tool verwendet wurde und 23 zurückgegeben hat.

Wenn der Server nicht startet, überprüfe den absoluten Pfad, vergewissere dich, dass `node` sich in deinem
PATH befindet, und sieh dir die Serverausgabe über **MCP: List Servers**. an. Weitere
Hilfe findest du unter [MCP troubleshooting](https://code.visualstudio.com/docs/agents/run/manage-mcp-servers).

## Aufgabe

Füge den Server zu Copilot hinzu, rufe sein `add` Tool auf und überprüfe das Ergebnis.
Deaktiviere anschließend den Server, wenn du ihn nicht mehr benötigst.

## Lösung

[Lösung](./solution/README.md)

## Wichtigste Erkenntnisse

Die wichtigsten Erkenntnisse aus diesem Kapitel sind:

- Visual Studio Code mit GitHub Copilot ist ein Host, der für jeden verbundenen MCP-Server einen Client erstellt.
  Über die GitHub-Copilot-Chatoberfläche interagierst du mit den Servern.
- Die native Copilot-Konfiguration unterscheidet sich vom älteren, vom Editor verwalteten Format.
- Lege keine API-Schlüssel in gemeinsam genutzten Konfigurationsdateien ab.
  Überprüfe dein Verständnis

## Warum solltest du neben der Chatantwort auch den Toolaufruf überprüfen? Die Details des Toolaufrufs

zeigen, welches MCP-Tool aufgerufen wurde und was es zurückgegeben hat.
Beispiele

## Java-Rechner

- [.NET-Rechner](../samples/java/calculator/README.md)
- [JavaScript-Rechner](../samples/csharp/README.md)
- [TypeScript-Rechner](../samples/javascript/README.md)
- [Python-Rechner](../samples/typescript/README.md)
- [Zusätzliche Ressourcen](../samples/python/README.md)

## Visual-Studio-Dokumentation

- [Wie geht es weiter?](https://code.visualstudio.com/docs/copilot/chat/mcp-servers)

## Weiter

- Weiter: [Einen stdio-Server erstellen](../05-stdio-server/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->