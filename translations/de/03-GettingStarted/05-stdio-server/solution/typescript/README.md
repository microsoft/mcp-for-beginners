# TypeScript-stdio-Server

Diese Lektion orientiert sich an der [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Führen Sie einen lokalen MCP-Server aus, der über Standardeingabe und -ausgabe kommuniziert.
Der Host startet den Server als Unterprozess und tauscht strukturierte JSON-RPC-
Anfragen und Antworten über diese Datenströme aus.

## Was Sie lernen

Tools über den stdio-Transport entdecken und aufrufen.

## Voraussetzungen

Verwenden Sie Node.js 26.14.0 LTS und das modulare SDK 2.4.0.
Dieses Beispiel begleitet die [stdio-Lektion](../../README.md).

## Einrichten und ausführen

In diesem Verzeichnis:

```sh
npm ci
npm run build
npm run inspector
```

Wählen Sie in Inspector die moderne Protokollära aus. Für eine reine CLI-Prüfung:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/index.js --protocol-era modern --method tools/list
```

Die Tool-Liste enthält `add`, `multiply`, `get_greeting`und `get_server_info`.
Zum Beispiel, `add` mit `a` auf `2` und `b` auf `3` ergibt
`2 + 3 = 5`.

Wenn Ihre Paketregistrierung Inspector 2.18.0 nicht findet, verwenden Sie die
[Anweisungen zum Erstellen aus dem Quellcode](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
als reine CLI-Alternative.

Rufen Sie `add(a,b)`, `multiply(a,b)`, `get_greeting(name)`, und `get_server_info()`.
`serveStdio(createServer)` übernimmt die Erkennung und moderne Anfrageumschläge
((die jeder Anfrage beigefügten Informationen)). Das SDK ergänzt das Wire-Feld `resultType`
sowie Cache-Felder, um die Vollständigkeit und Wiederverwendung von Antworten zu beschreiben; Aufrufer
initialisieren keine MCP-Sitzung. Startdiagnosen werden an stderr ausgegeben, niemals an stdout.

`npm start` wartet auf JSON-RPC-Eingaben und öffnet keinen HTTP-Port. Ein Host
startet diesen Prozess normalerweise selbst. Verwenden Sie einen Host, der `2026-07-28`
die Erkennung unterstützt, und legen Sie diese Version fest, statt die SDK-Standardeinstellung vorauszusetzen.

## Fehlerbehebung

Wenn Inspector den Server nicht starten kann, prüfen Sie, ob `npm ci` und `npm run build`
in diesem Verzeichnis abgeschlossen wurden, bevor Sie es erneut versuchen.

## Überprüfen Sie Ihr Verständnis

Öffnet `npm start` einen HTTP-Port? Nein. Der Server wartet auf stdio-Nachrichten.

## Zusammenfassung

Ein MCP-Host startet den Server als Unterprozess und tauscht Nachrichten über stdio aus.

## Wie geht es weiter

Fahren Sie fort mit [Streamable HTTP](../../../06-http-streaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->