# Low-Level-Tool-Handler

Diese Lektion richtet sich nach der [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Führen Sie einen lokalen Server mit einer typisierten Tool-Registrierung und Low-Level-Request-Handlern aus.

## Das lernen Sie

Tools auflisten und ihre Argumente validieren, bevor ein Handler aufgerufen wird.

## Voraussetzungen

Verwenden Sie Node.js 26.14.0 LTS und das modulare SDK 2.4.0. Dieses Beispiel enthält eine typisierte
Tool-Registrierung und installiert Low-Level-Handler für String-Methoden für `tools/list`
und `tools/call` bis `McpServer.server`. Zod validiert die Argumente, bevor
Callbacks ausgeführt werden; das SDK ergänzt den modernen Request- und Response-Umschlag.
Sehen Sie sich zuerst die [Lektion für fortgeschrittene Server](../../README.md) an.

## Installieren, erstellen und ausführen

Führen Sie in diesem Verzeichnis Folgendes aus:

```sh
npm ci
npm run build
npm start
```

Der Server schreibt Startdiagnosen auf stderr und wartet auf JSON-RPC auf
stdin. Dass auf stdout nichts ausgegeben wird, bedeutet nicht, dass ein Fehler vorliegt. Beenden Sie ihn mit **Strg+C**.

## Testen

```sh
npm test
```

Der Test erstellt das Beispiel, überprüft arithmetische Callbacks und JSON-Schemas
und ruft beide Tools über den offiziellen SDK-Client auf, der fest auf `2026-07-28`.

Mit Inspector 2.18.0:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/app.js \
  --protocol-era modern --method tools/list
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/app.js \
  --protocol-era modern --method tools/call --tool-name add --tool-arg a=1 b=2
```

Die Liste enthält `add` und `subtract`, für die jeweils numerische Werte erforderlich sind: `a` und `b`.
Der Aufruf gibt ein Textergebnis mit der Antwort des Callbacks zurück `3`.
Das Tool-Ergebnis enthält auch die übergebenen Argumente. Verwenden Sie beim
Ausprobieren des Beispiels keine sensiblen Werte.

Verwenden Sie `--tool-name add2` um ein unbekanntes Tool auszuprobieren oder `--tool-arg a=1 c=2`
um erforderliche Argumente wegzulassen `b`. Inspector kann unbekannte Namen bereits vor der Weiterleitung ablehnen;
ein direkter Aufruf erreicht das `isError: true` des Servers. Ungültige
Argumente führen zu einem Tool-Fehler mit der Zod-Diagnose, nicht zu einem erfolgreichen
arithmetischen Ergebnis.

Weitere Informationen finden Sie in der [gemeinsamen Protokolltestsuite](../../../tests/javascript/README.md) für
Prüfungen der rohen Übertragung und den Inspector-Fallback mit offiziellen Quellen, falls eine Registrierung
die festgelegte Version nicht enthält.

## Fehlerbehebung

Wenn ein Befehl eine erstellte Datei oder ein Paket nicht findet, führen Sie `npm ci` und
`npm run build` in diesem Verzeichnis aus, bevor Sie es erneut versuchen.

## Überprüfen Sie Ihr Verständnis

Was passiert, wenn ein Aufrufer ein erforderliches Argument weglässt? Der Validator meldet
einen Tool-Fehler, statt ein arithmetisches Ergebnis zurückzugeben.

## Zusammenfassung

Die Registrierung beschreibt Tools und validiert ihre Argumente vor der Weiterleitung.

## Wie geht es weiter?

Kehren Sie zur [Lektion für fortgeschrittene Server](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->