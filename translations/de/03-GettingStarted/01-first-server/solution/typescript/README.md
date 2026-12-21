# Dieses Beispiel ausführen

Diese Lektion richtet sich nach der [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

## Das lernst du

Einen Server starten und sein Tool, seine Ressource und seine Eingabeaufforderung untersuchen.

## Voraussetzungen

Du benötigst [Node.js](https://nodejs.org/) 26.14.0 LTS, das `npm` und `npx`. Verwende eine unterstützte LTS-Version.
Dieses Beispiel begleitet [deinen ersten Server](../../README.md). Es stellt ein
Additions-Tool, eine Begrüßungsressource und eine Code-Review-Eingabeaufforderung bereit. Führe die Befehle
unten in diesem Verzeichnis aus.

## Konzepte

Ein Tool führt eine Aktion aus, eine Ressource stellt Daten bereit und eine Eingabeaufforderung liefert eine
wiederverwendbare Nachricht. Stdio überträgt MCP-Nachrichten über die Standardeingabe und -ausgabe eines
Prozesses.

## -1- Abhängigkeiten installieren

```bash
npm ci
```

## -2- Beispiel erstellen

```bash
npm run build
```

Dadurch wird `src/index.ts` kompiliert. `build/index.js`.

## -3- Beispiel ausführen

```bash
npm start
```

Der Server verwendet den Stdio-Transport, gibt daher nichts aus und wartet auf einen Client über stdin. Drücke `Ctrl+C` um ihn zu beenden.

## -4- Beispiel testen

Der Server aus Schritt 3 muss nicht weiterlaufen: Der Inspector startet eine eigene Kopie des Servers. Führe den folgenden Befehl aus:

```bash
npm run inspector
```

Dadurch sollte ein Webserver mit einer visuellen Oberfläche gestartet werden, über die du das Beispiel testen kannst.

Sobald die Verbindung zum Server hergestellt ist:

- Versuche, die Tools aufzulisten, und führe `add`mit den Argumenten 2 und 4 aus. Als Ergebnis solltest du 6 erhalten.
- Gehe zu den Ressourcen und Ressourcenvorlagen und wähle `greeting`aus. Gib einen Namen ein. Daraufhin solltest du eine Begrüßung mit dem von dir angegebenen Namen sehen.
- Gehe zu den Eingabeaufforderungen und wähle `review-code`aus. Gib etwas Code ein. Daraufhin solltest du eine Eingabeaufforderung sehen, in der du gebeten wirst, ihn zu überprüfen.

### Testen im CLI-Modus

Der Inspector, den du ausgeführt hast, ist eine Node.js-App. Du kannst ihn auch im CLI-Modus starten, indem du den folgenden Befehl ausführst:

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli node ./build/index.js --protocol-era modern --method tools/list
```

Damit werden die Tools des Servers aufgelistet. Die Ausgabe enthält ein `add` Tool mit numerischen
`a` und `b` Eingaben, ähnlich wie im folgenden Beispiel; es können zusätzliche Metadaten angezeigt werden:

```text
{
  "tools": [
    {
      "name": "add",
      "inputSchema": {
        "type": "object",
        "properties": {
          "a": {
            "type": "number"
          },
          "b": {
            "type": "number"
          }
        },
        "required": [
          "a",
          "b"
        ],
        "$schema": "https://json-schema.org/draft/2020-12/schema"
      }
    }
  ]
}
```

Gib zum Aufrufen eines Tools Folgendes ein:

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli node ./build/index.js --protocol-era modern --method tools/call --tool-name add --tool-arg a=1 b=2
```

Der zurückgegebene Text enthält `3`, ähnlich wie im folgenden Beispiel; es können zusätzliche Metadaten
angezeigt werden:

```text
{
  "content": [
    {
      "type": "text",
      "text": "3"
    }
  ]
}
```

Gib zum Lesen der Begrüßungsressource Folgendes ein:

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli node ./build/index.js --protocol-era modern --method resources/read --uri greeting://Alice
```

Der zurückgegebene Inhalt enthält eine Begrüßung, ähnlich wie im folgenden Beispiel; es können zusätzliche
Metadaten angezeigt werden:

```text
{
  "contents": [
    {
      "uri": "greeting://Alice",
      "text": "Hello, Alice!"
    }
  ]
}
```

> [!TIP]
> Weitere Informationen zum [MCP Inspector](https://github.com/modelcontextprotocol/inspector).

## Fehlerbehebung

Wenn deine npm-Registry Inspector 2.18.0 nicht finden kann, verwende die
[Anleitung zum Erstellen aus dem Quellcode](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
um stattdessen die CLI zu erstellen. Die aus dem Quellcode erstellte CLI ist von der Weboberfläche unabhängig.

## Überprüfe dein Verständnis

Muss der Server aus Schritt 3 weiterlaufen, damit Inspector funktioniert? Nein. Inspector
startet einen eigenen Server.

## Zusammenfassung

Der Server stellt über stdio ein Tool, eine Ressourcenvorlage und eine Eingabeaufforderung bereit.

## Wie geht es weiter?

Fahre fort mit [deinem ersten Client](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->