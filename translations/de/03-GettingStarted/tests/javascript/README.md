# JavaScript- und TypeScript-Protokollprüfungen

Diese Lektion orientiert sich an der [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

## Was du lernen wirst

Verwende diese optionale Referenz für Fortgeschrittene zusammen mit
[Testen und Debuggen](../../08-testing/README.md).
Sie ist Teil der für diese Lektion veranschlagten 45–90 Minuten, Setup ausgenommen.
Du führst die Beispieltests aus und prüfst dann, ob die Server korrekt antworten
auf einen echten MCP-Client.

## Voraussetzungen

Schließe zunächst den [Ersten TypeScript-Server](../../01-first-server/solution/typescript/README.md).
Zur Auffrischung von Tools, Ressourcen und Prompts siehe
[Kernkonzepte](../../../01-CoreConcepts/README.md).
Verwende Node.js 26.14.0 LTS und npm. Die folgenden Befehle verwenden Bash (Git Bash unter
Windows) aus dem Repository-Stammverzeichnis. Lies [Modul 02](../../../02-Security/README.md)
bevor du mit den Authentifizierungsbeispielen arbeitest. Die Tests benötigen keine echten Anmeldedaten.

## So funktionieren die Prüfungen

Jedes Beispiel hat seine eigenen Abhängigkeiten. Der gemeinsame Runner importiert SDK 2.4.0
aus dem first-server-Beispiel, statt eine weitere Kopie zu installieren. Der Node
Adapter ist 2.1.2; Beispiele, die die MCP-Apps-Erweiterung verwenden, pinnen Version 2.0.4.

## Schritt 1: Installieren und erstellen

Installiere die exakten Pakete aus jeder Lockdatei, bevor du den Build ausführst. Der übergeordnete
[MCP Apps](../../15-mcp-apps/README.md) Launcher wird ebenfalls erstellt `my-app` auch, daher benötigen beide
zuerst ihre Pakete. Führe diesen Block in Bash aus:

```bash
(
set -e
cd 03-GettingStarted
projects=(
01-first-server/solution/typescript
02-client/solution/typescript
03-llm-client/solution/typescript
05-stdio-server/solution/typescript
10-advanced/code/typescript
11-simple-auth/code/basic/typescript
11-simple-auth/code/jwt-lab/typescript
11-simple-auth/solution/typescript
15-mcp-apps/assignment/typescript/my-app
15-mcp-apps/code/typescript
15-mcp-apps/code/typescript/my-app
15-mcp-apps/ext-apps/examples/basic-host
samples/javascript
samples/typescript
)
for project in "${projects[@]}"; do
  npm --prefix "$project" ci
done
for project in "${projects[@]}"; do
  if [ "$project" = samples/javascript ]; then
    node --check "$project/index.js"
  else
    npm --prefix "$project" run build
  fi
done
)
```

## Schritt 2: Einzelne Beispiele testen

Führe die eigenen Tests der Beispiele vom Repository-Stammverzeichnis aus:

```bash
(
set -e
cd 03-GettingStarted
projects=(
03-llm-client/solution/typescript
10-advanced/code/typescript
11-simple-auth/solution/typescript
15-mcp-apps/code/typescript/my-app
15-mcp-apps/ext-apps/examples/basic-host
samples/javascript
samples/typescript
)
for project in "${projects[@]}"; do
  npm --prefix "$project" test
done
)
```

## Schritt 3: Server gemeinsam testen

Führe die gemeinsame Protokolltestsuite einmalig vom Repository-Stammverzeichnis aus:

```sh
node --test 03-GettingStarted/tests/javascript/protocol.test.mjs
```

Achte auf null Fehlschläge in der abschließenden Testzusammenfassung von Node. Wenn der Runner ein fehlendes
SDK-Paket oder `build/index.js`, prüfe, welches Beispiel in der Fehlermeldung genannt wird.
Schließe beide Schleifen in Schritt 1 ab, bevor du Schritt 3 erneut ausführst.

Der Runner startet neun Server, die über Standardeingabe und -ausgabe kommunizieren (stdio),
drei HTTP-Ziele und einen Testhost für MCP Apps. Seine Clients verwenden die
`2026-07-28` Protokollrevision, ohne auf eine ältere Version zurückzufallen. Sie erkennen
Funktionen, listen Tools auf und rufen sie auf sowie lesen Ressourcen, Vorlagen und Prompts
sofern verfügbar. Andere Prüfungen untersuchen die Nachrichten direkt: Beispielsweise
führt eine nicht unterstützte Version zu `-32022` und eine fehlende Ressource zu `-32602`.

Dieselbe Suite transpiliert und führt das tatsächliche eigenständige
`02-client/client_example_typescript.ts`aus und führt außerdem den erstellten einfachen
Client aus.

HTTP-Prüfungen decken Routing-Header, lokale Host- und Origin-Prüfungen,
Authentifizierungsfehler und die Tokenprüfungen aus
[Einfache Authentifizierung](../../11-simple-auth/README.md):
Bereich, Benutzer, Aussteller, Zielgruppe und Ablauf. Sie prüfen außerdem das
Fehlen von Protokollsitzungs-Headern und bestätigen, dass es keinen eigenständigen
GET-Stream gibt.
Die JWT-Übung verwendet ausdrücklich angegebene Dateinamen, keinen Verbindungsstatus.
Das eigenständige JWT-Lab ist eine Übung zum Signieren von Tokens, kein MCP-Server.

Die Modell-Client-Tests simulieren den Anbieter, während sie den echten MCP
Server ausführen. Cloud-Anmeldedaten, Bereitstellung oder kostenpflichtige Dienste sind nicht erforderlich.
Browser-Rendering, Live-Aufrufe des Anbieters, externe Editorintegrationen und
Container/Cloud-Bereitstellung erfordern eine separate Überprüfung.

## Inspector

Verwende Inspector 2.18.0 mit `--protocol-era modern`. Wenn eine Registry für diese Version 404 zurückgibt,
erstelle den
[offiziellen Release](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0)
statt ein älteres Paket einzusetzen. SDK-Tests sind keine Inspector-Läufe.

Inspector vereinfacht die angezeigte Ausgabe. Die gemeinsamen Tests prüfen außerdem
Felder in den ursprünglichen Protokollnachrichten.

## Überprüfe dein Verständnis

Bedeutet ein erfolgreicher Modell-Client-Test, dass dein Live-Anbieter konfiguriert ist?
Nein. Die Modellantwort wird simuliert; der Client ruft trotzdem einen echten lokalen
MCP-Server auf.

## Zusammenfassung und nächster Schritt

Die gezielten Tests prüfen einzelne Beispiele. Die gemeinsame Suite prüft die
Nachrichten, die Clients und Server austauschen. Kehre zurück zu
[Testen und Debuggen](../../08-testing/README.md) um deinen eigenen Test zu planen.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->