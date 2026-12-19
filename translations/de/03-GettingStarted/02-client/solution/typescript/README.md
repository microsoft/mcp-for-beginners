# Dieses Beispiel ausführen

Diese Lektion richtet sich nach der [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Führe einen Client aus, der einen lokalen MCP-Server startet und mit ihm kommuniziert.

## Das lernst du

Eine Eingabeaufforderung abrufen, eine Ressource lesen und ein Tool aufrufen.

## Voraussetzungen

Du benötigst [Node.js](https://nodejs.org/) 26.14.0 LTS. Verwende eine unterstützte LTS-Version.
Dieses Beispiel gehört zur [Client-Lektion](../../README.md).
Führe die folgenden Befehle in diesem Verzeichnis aus.

## -1- Abhängigkeiten installieren

```bash
npm ci
```

## -2- Beispiel erstellen

```bash
npm run build
```

Damit werden der Server (`src/index.ts`) und der Client (`src/client.ts`)
in `build/`.

## -3- Client ausführen

```sh
npm run client
```

Der Client startet den Server über die Standardein- und -ausgabe (stdio)sodass du
kein separates Serverterminal benötigst. Er erhält eine Eingabeaufforderung (eine wiederverwendbare Nachricht),
listet Ressourcenvorlagen auf (Muster für Ressourcenadressen), liest die
`greeting://hello` Ressource und ruft das `add` Tool auf und wird dann beendet.

Die Ausgabe sollte etwa so aussehen:

```text
Prompt:  {
  type: 'text',
  text: 'Please review this code:\n\nconsole.log("hello");'
}
Resource template:  greeting
Resource:  Hello, hello!
Tool result:  { content: [ { type: 'text', text: '9' } ] }
```

Das Tool-Ergebnis kann zusätzliche Metadaten enthalten.

## Fehlerbehebung

Wenn der Client den Server nicht findet, führe `npm ci` und `npm run build` zuerst in diesem
Verzeichnis aus. Der Client startet `build/index.js` selbst.

## Überprüfe dein Verständnis

Brauchst du ein separates Serverterminal? Nein. Der Client startet den stdio-Server.

## Zusammenfassung

Der Client startet einen Server, verwendet dessen Eingabeaufforderung, Ressource und Tool und beendet ihn anschließend.

## Wie geht es weiter?

Fahre mit der [Lektion zum LLM-Client fort](../../../03-llm-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->