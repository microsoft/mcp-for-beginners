# Praktischer TypeScript-Server

Diese Lektion richtet sich nach der [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Verwende Node.js `26.14.0`, `@modelcontextprotocol/server` `2.4.0`, und Zod
`4.6.7`. Dies ist eine Option in der
[praktischen Implementierungslektion](../../README.md), die auf 60–120
Minuten ohne Setup und Downloads ausgelegt ist. Grundkenntnisse in TypeScript und MCP-Tools werden vorausgesetzt.
Du erstellst und startest den Server, probierst sein typisiertes Tool und seine Ressource aus und
stellst fest, welche Antworten simuliert sind.
Eine Ressourcenvorlage definiert Adressen mit einem variablen Bestandteil, und die Validierung prüft die Typen von Tool-Argumenten.
Überwachungsereignisse sind Meldungen, die das Programm ausgibt, um festzuhalten, was passiert ist.
Die Überwachung

[src/index.ts](../../../../../04-PracticalImplementation/samples/typescript/src/index.ts) zeigt die typisierte Registrierung von Tools, die Validierung,
Überwachungsereignisse und die `test://{query}` Ressourcenvorlage. Die `demo-model`
Vervollständigung und Suchergebnisse sind simuliert; Zugangsdaten eines Anbieters sind nicht
erforderlich. Vervollständigungsoptionen stellen keine echte Streaming- oder Modellgenerierungs
implementierung dar.

## Installieren, erstellen und ausführen

In diesem Verzeichnis:

```powershell
npm ci
npm run build
npm start
```

Der Server wartet auf einen Client über die Standardeingabe/Standardausgabe (stdio). Er verwendet
`serveStdio` um das aktuelle Protokoll zu starten und ältere Verbindungs
aufbauten abzulehnen. Protokollmeldungen werden an (Standardfehlerausgabe), nicht an die Standardausgabe (Standardausgabe),
über die Protokollnachrichten übertragen werden.
Drücke Strg+C, um den Server zu stoppen. Um ihn ohne Inspector auszuprobieren, stoppe ihn und führe die gemeinsamen Tests unten aus; sie starten ihren eigenen Server.
die gemeinsamen Tests unten aus; sie starten ihren eigenen Server.

## Beide Node-Implementierungen testen

Die gemeinsame Testsuite befindet sich in
[../javascript/protocol.test.mjs](../../../../../04-PracticalImplementation/samples/javascript/protocol.test.mjs).
Installiere auch die Client-Abhängigkeit:

```powershell
Push-Location ..\javascript
npm ci
Pop-Location
npm ci
npm run build
npm test
```

Die Ermittlung ermöglicht einem Client herauszufinden, was der Server unterstützt. Die vier Prüfungen starten
beide Server und decken Ermittlung, Tool- und Ressourcenvorgänge, ungültige Modelle
und nicht unterstützte Versionen ab. Außerdem prüfen sie
Ergebnis- und Cache-Metadaten: Cache-Metadaten beschreiben, ob ein Ergebnis
gespeichert und wiederverwendet werden darf.
Erwarte vier erfolgreiche Tests und keine Fehlschläge. Falls eine Abhängigkeit fehlt, prüfe
ob `npm ci` in beiden Verzeichnissen erfolgreich ausgeführt wurde. Falls der Build fehlt, führe
`npm run build` ihn in diesem Verzeichnis erneut aus.

## Den kompilierten Server untersuchen

Richte zuerst die [Inspector-CLI-Einrichtung](../../README.md#inspector-cli-setup) ein:

```powershell
node $env:INSPECTOR_CLI node build\index.js `
  --method tools/list --protocol-era modern --connect-timeout 15000
node $env:INSPECTOR_CLI node build\index.js `
  --method tools/call --tool-name completion --protocol-era modern `
  --tool-arg model=demo-model prompt=Hello
```

Das Beispiel enthält weder einen HTTP-Listener noch eine OAuth-Implementierung. OAuth ist ein
Framework zur Vergabe des Zugriffs auf Dienste. Mache diesen Subprozess-Transport nicht als nicht authentifizierten Remote-Dienst verfügbar.
Dieser Subprozess-Transport sollte nicht als nicht authentifizierter Remote-Dienst verfügbar gemacht werden.

## Prüfen und fortfahren

Finde die typisierte `completion` Registrierung in [src/index.ts](../../../../../04-PracticalImplementation/samples/typescript/src/index.ts).
Was gibt er zurück, ohne ein Modell abzufragen?

Der Server verwendet eine typisierte Tool-Registrierung und validiert Eingaben. Seine Vervollständigungs
und Ressourcenergebnisse sind simuliert; es wird kein Anbieter abgefragt. Kehre zur
[Lektionsübung](../../README.md#exercise) zurück oder probiere
[Paginierung aus.](../../pagination/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->