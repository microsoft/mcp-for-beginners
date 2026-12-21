# Workshop-Server prüfen

Diese Lektion richtet sich nach der [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

MCP Inspector ist ein optionaler Client zum Auflisten und Aufrufen der
Fähigkeiten eines Servers. Verwenden Sie ihn mit [Labs 2–4](../README.md#learning-path) nach
der Installation der Python-Umgebung des Moduls. Sie benötigen Inspector **2.18.0**,
Node.js **26.14.0 LTS**, Git und Zugriff auf das Quellrepository und npm.
Halten Sie Inspector getrennt von den Laufzeitabhängigkeiten der Python-Server.
Dieses Verfahren verwendet die offizielle Quelle bei der unveränderlichen Revision
`20660ba5501e9a2637f46301782fdb4c595cad7e`, mit dem Tag `2.18.0`.

Dieser Quellbuild vermeidet eine Abhängigkeit davon, dass das passende
Inspector-Paket in der Registry verfügbar ist. Wenn eine Abhängigkeitsprüfung oder Installation fehlschlägt, beheben Sie das
Problem, bevor Sie fortfahren, statt einen älteren Inspector einzusetzen.

## Die offizielle CLI erstellen

Führen Sie dies im Verzeichnis Module 10 in PowerShell aus. Wenn Ihr Windows-Checkout
sich der maximalen Pfadlänge nähert, verwenden Sie stattdessen einen kurzen Checkout-Pfad:

```powershell
node --version
git clone --branch 2.18.0 --depth 1 `
    https://github.com/modelcontextprotocol/inspector.git .inspector
$revision = git -C .inspector rev-parse HEAD
if ($revision -ne "20660ba5501e9a2637f46301782fdb4c595cad7e") {
    throw "Unexpected Inspector source revision"
}
Push-Location .inspector
$crossSpawn = "https://codeload.github.com/moxystudio/node-cross-spawn/tar.gz/f408280b07671b1c24d22c7282259016da80403a"
npm pkg set "overrides.cross-spawn=$crossSpawn" `
    overrides.shell-quote=1.8.4 overrides.minimatch=11.0.10
if ($LASTEXITCODE -ne 0) { throw "Inspector overrides failed" }
npm install --package-lock-only --ignore-scripts
if ($LASTEXITCODE -ne 0) { throw "Inspector lock update failed" }
npm ci --ignore-scripts
if ($LASTEXITCODE -ne 0) { throw "Inspector root install failed" }
npm audit --audit-level=low
if ($LASTEXITCODE -ne 0) { throw "Inspector dependency review required" }
Push-Location .\clients\cli
npm ci --ignore-scripts
if ($LASTEXITCODE -ne 0) { throw "Inspector CLI install failed" }
npm run build
if ($LASTEXITCODE -ne 0) { throw "Inspector CLI build failed" }
Pop-Location
Pop-Location
$inspector = (Resolve-Path .\.inspector\clients\cli\build\index.js).Path
node $inspector --version
```

Erwarten Sie `2.18.0`. Die Quellrevision bleibt unverändert. Die expliziten lokalen
Abhängigkeitsüberschreibungen behalten den unveränderlichen offiziellen cross-spawn-Quell-Pin
7.1.1 und den shell-quote-Pin des Workshops bei und aktualisieren minimatch. Die eng begrenzte
Aktualisierung der Sperrdatei zeichnet ihre Artefaktintegrität auf, bevor `npm ci`; behalten Sie die
resultierende lokale Sperrdatei bei. Bei Installationen werden Lifecycle-Skripte unterdrückt; der Build ist ein
ausdrücklich geprüfter Schritt. Führen Sie nicht `npm audit fix` aus oder lockern Sie nicht die Integritätsprüfungen,
um die Einrichtung erfolgreich abzuschließen. Ein fehlgeschlagenes oder nicht verfügbares Audit erfordert eine Prüfung, keinen Anspruch auf ein einwandfreies
Ergebnis. Verwenden Sie eine genehmigte npm-Registry, wenn die offizielle Registry nicht
erreichbar ist.

## Alle drei Labs über stdio testen

Setzen Sie `$python` auf die [Modulvalidierungsumgebung](../README.md#install-and-test-the-complete-module).
Führen Sie dies in Module 10 aus, nicht in diesem `inspector` Dokumentationsverzeichnis:

```powershell
$modern = @("--protocol-era", "modern", "--connect-timeout", "15000")
$browser = ".\lab2\code\browser_server.py"
$weather = ".\lab3\code\weather_mcp\src\__init__.py"
$github = ".\lab4\code\github_mcp_server\src\__init__.py"
node $inspector $python $browser stdio --method tools/list @modern
node $inspector $python $browser stdio --method tools/call `
    --tool-name inspect_lesson_page @modern
node $inspector $python $weather stdio --method tools/call `
    --tool-name get_weather --tool-arg location=Seattle @modern
node $inspector $python $weather stdio --method resources/list @modern
node $inspector $python $weather stdio --method resources/read `
    --uri weather://guide @modern
node $inspector $python $weather stdio --method prompts/list @modern
node $inspector $python $weather stdio --method prompts/get `
    --prompt-name weather_report --prompt-args location=Seattle @modern
node $inspector $python $github stdio --method tools/list @modern
```

Die moderne Ära verwendet `server/discover`, nicht `initialize`. Das Browser-
Ergebnis sollte enthalten `MCP browser lesson`, und das Wetterergebnis sollte
synthetisches Wetter für Seattle ausweisen. Inspector normalisiert CLI-Ergebnisse und kann den Wire-Umschlag von
`resultType: "complete"`auslassen; die Tests mit dem echten SDK prüfen dieses Rohfeld. Das
Git-/Editor-Beispiel
listet absichtlich Tools auf, ohne Nebenwirkungen zu erlauben. Seine
[isolierten Tests](../lab4/code/github_mcp_server/README.md#debug-and-test)
testen das tatsächliche Klonen eines temporären Fixtures und erfassen den Start des Editors.

## Streamable HTTP testen

Starten Sie jeweils einen Server mit seinem dokumentierten `http` Befehl. Kehren Sie in einem anderen
Terminal zu Module 10 zurück und setzen Sie `$inspector` und `$modern` erneut, und
führen Sie Folgendes aus:

```powershell
$inspector = (Resolve-Path .\.inspector\clients\cli\build\index.js).Path
$modern = @("--protocol-era", "modern", "--connect-timeout", "15000")
node $inspector http://127.0.0.1:3001/mcp --transport http `
    --method tools/list @modern
```

Wiederholen Sie dies für die Browser-, Wetter- und Git-/Editor-Server. Stoppen Sie jeden Listener,
bevor Sie dessen Port erneut verwenden. Prüfen Sie Routing-Header und Metadaten in den
[HTTP-Tests mit dem echten SDK](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/tests/test_protocol.py); eine HTTP-200-Antwort allein
belegt keine Protokollkonformität.

## Optionale Web-UI und visuelles Debugging

Der CLI-only-Build oben enthält weder die Web-UI noch den Launcher. Um diese
aus derselben verifizierten Quelle zu erstellen, installieren Sie deren Unterprojekte und führen Sie die Upstream-
Buildskripte aus:

```powershell
Push-Location .inspector
Push-Location .\clients\web
npm pkg set "overrides.cross-spawn=$crossSpawn" overrides.minimatch=11.0.10 `
    overrides.glob=14.0.7 overrides.ws=8.23.0
if ($LASTEXITCODE -ne 0) { throw "Inspector web overrides failed" }
npm install --package-lock-only --ignore-scripts
if ($LASTEXITCODE -ne 0) { throw "Inspector web lock update failed" }
npm ci --ignore-scripts
if ($LASTEXITCODE -ne 0) { throw "Inspector web install failed" }
npm audit --audit-level=low
if ($LASTEXITCODE -ne 0) { throw "Inspector web dependency review required" }
Pop-Location
npm --prefix .\clients\launcher ci --ignore-scripts
if ($LASTEXITCODE -ne 0) { throw "Inspector launcher install failed" }
npm run build:web
if ($LASTEXITCODE -ne 0) { throw "Inspector web build failed" }
npm run build:launcher
if ($LASTEXITCODE -ne 0) { throw "Inspector launcher build failed" }
node .\clients\launcher\build\index.js --web --protocol-era modern `
    --transport http --server-url http://127.0.0.1:3001/mcp
Pop-Location
```

Öffnen Sie die vollständige lokale URL, die Inspector ausgibt, einschließlich eines etwaigen Tokens. Halten Sie das
Token und den Proxy geheim, verbinden Sie sich mit dem Loopback-
Endpunkt, listen Sie die Fähigkeiten auf und rufen Sie das Fixture-Tool auf. Deaktivieren Sie nicht
die Inspector-Authentifizierung und machen Sie den Proxy nicht öffentlich zugänglich.

Die Web-Überschreibungen sind unabhängig von den Überschreibungen im Stammverzeichnis, da npm
dieses Verzeichnis als separates Projekt behandelt. Wenn die optionale UI nicht verfügbar ist,
verwenden Sie die CLI-Befehle oben. Stoppen Sie den Launcher und Server, wenn Sie fertig sind.

## Fehlerbehebung

- Wenn die Quellrevision abweicht, halten Sie an und überprüfen Sie den Tag und die Netzwerkquelle.
- Wenn eine Installation oder ein Audit fehlschlägt, überprüfen Sie die gemeldete Abhängigkeit oder den Registry-
  Fehler; umgehen Sie die Prüfungen nicht.
- Wenn der Client keine HTTP-Verbindung herstellen kann, überprüfen Sie, ob der Server unter der angezeigten
  URL läuft und kein anderer Prozess den Port belegt.

Kehren Sie zurück zu [Lab 2](../lab2/README.md), [Lab 3](../lab3/README.md)oder
[Lab 4](../lab4/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->