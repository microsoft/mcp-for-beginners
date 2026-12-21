# Praktischer JavaScript-Server

Diese Lektion richtet sich an [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Verwenden Sie Node.js `26.14.0`, `@modelcontextprotocol/server` und den Testclient `2.4.0`,
und Zod `4.6.7`. Dies ist eine Option in der
[praktischen Implementierungslektion](../../README.md), geschätzt auf 60–120
Minuten, Setup und Downloads nicht eingerechnet. Grundkenntnisse in JavaScript und MCP-Tools werden vorausgesetzt.
Sie starten den Server, testen ein Tool und eine Ressource und erkennen, welche
Antworten simuliert sind.
Das SDK ist die Bibliothek, mit der der Server erstellt wird. Eine Ressourcenvorlage definiert
Adressen mit einem variablen Teil; die Schema-Validierung prüft, ob die Argumente des Tools
die erwartete Form haben. Ein Monitoring-Ereignis ist eine vom Programm ausgegebene Nachricht,
die festhält, was passiert ist.

[index.js](../../../../../04-PracticalImplementation/samples/javascript/index.js) demonstriert ein Vervollständigungstool, eine parametrisierte
`search://{query}` Ressource, Schema-Validierung und lokale Monitoring-Ereignisse.
Die Modellkennung lautet `demo-model`: Antworten, Tokenzahlen und Verzögerungen werden
simuliert. Es wird kein KI- oder Suchanbieter kontaktiert, und dies ist kein Beispiel für Streaming-
Generierung. Tokens sind Textbestandteile, die von einem Modell verwendet werden; die Tokenzahlen in diesem Beispiel
sind simuliert und keine Messwerte zur Modellnutzung.

## Installieren und ausführen

In diesem Verzeichnis:

```powershell
npm ci
npm start
```

Der Server wartet auf einen Client über Standard-Ein-/Ausgabe (stdio). Geben Sie keine
Shell-Befehle darin ein. Protokolle werden auf die Standardfehlerausgabe ((stderr))geschrieben; die Standardausgabe
((stdout)) ist MCP-Nachrichten vorbehalten.
Drücken Sie Strg+C, um den Server zu stoppen. Um ihn ohne Inspector zu testen, stoppen Sie ihn
und führen Sie die untenstehende gemeinsame Testsuite aus; die Suite startet ihren eigenen Server.

Die Implementierung verwendet die `registerTool` und `registerResource`
Methoden. `serveStdio` startet die Kommunikation mit dem aktuellen Protokoll und
lehnt ältere Verbindungsaufbauten ab. Allein eine Liste unterstützter Versionen
legt nicht fest, wie Nachrichten gesendet werden.

## Gemeinsame Protokolltests ausführen

Die Suite startet sowohl diesen Server als auch die kompilierte TypeScript-Variante:

```powershell
npm ci
Push-Location ..\typescript
npm ci
npm run build
Pop-Location
npm test
```

Die Erkennung ermöglicht es einem Client, zu erfahren, was der Server unterstützt. Die vier Tests
prüfen die tatsächliche Erkennung, das Vervollständigungstool, ungültige Modell-
eingaben, Ressourcenvorlagen und -abrufe, eine konsistente Tool-Auflistung, Anfrage- und
Cache-Metadaten, nicht unterstützte Versionen sowie das Fehlen älterer Handshakes. Cache-
Metadaten beschreiben, ob ein Ergebnis gespeichert und wiederverwendet werden darf.
Sie verwenden das echte offizielle SDK und rohe stdio-Nachrichten, kein nachgebildetes Protokoll.
Es werden vier bestandene Tests und keine Fehler erwartet. Falls `npm ci` fehlschlägt, überprüfen Sie die Node-
Version und die Verbindung zur Paketregistrierung. Wenn die Suite den
TypeScript-Build nicht findet, wiederholen Sie vor dem Ausführen die Installations- und Build-Schritte `npm test`.

## Server untersuchen

Richten Sie zunächst die [Inspector-CLI-Einrichtung](../../README.md#inspector-cli-setup) ein.
In diesem Verzeichnis:

```powershell
node $env:INSPECTOR_CLI node index.js `
  --method tools/list --protocol-era modern --connect-timeout 15000
node $env:INSPECTOR_CLI node index.js `
  --method tools/call --tool-name completion --protocol-era modern `
  --tool-arg model=demo-model prompt=Hello
```

Ad-hoc-Inspector-Befehle verwenden ansonsten standardmäßig die ältere Protokollgeneration.
Dieses Beispiel verfügt weder über einen Remote-Listener noch eine OAuth-Implementierung. OAuth ist ein
Framework zur Gewährung des Zugriffs auf Dienste; hier bildet der lokale Prozess, der den Server startet,
die Vertrauensgrenze.

## Prüfen und fortfahren

Suchen Sie die `completion` Registrierung in [index.js](../../../../../04-PracticalImplementation/samples/javascript/index.js). Was gibt sie
zurück, ohne ein Modell zu kontaktieren?

Der Server validiert Tool-Eingaben und stellt eine Ressourcenvorlage bereit; sowohl seine
Vervollständigungs- als auch seine Suchantworten sind simuliert. Kehren Sie zur
[Übung der Lektion](../../README.md#exercise) zurück oder probieren Sie
[Paginierung](../../pagination/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->