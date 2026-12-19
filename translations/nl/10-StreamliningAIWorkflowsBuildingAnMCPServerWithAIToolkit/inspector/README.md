# De workshopservers inspecteren

Deze les is gericht op [MCP-specificatie 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

MCP Inspector is een optionele client voor het weergeven en aanroepen van de
mogelijkheden van een server. Gebruik deze met [Labs 2–4](../README.md#learning-path) nadat je
de Python-omgeving van de module hebt geïnstalleerd. Je hebt Inspector nodig, **2.18.0**,
Node.js **26.14.0 LTS**, Git en toegang tot de broncoderepository en npm.
Houd Inspector gescheiden van de runtime-afhankelijkheden van de Python-servers.
Deze procedure gebruikt de officiële broncode op de onveranderlijke revisie
`20660ba5501e9a2637f46301782fdb4c595cad7e`, met de tag `2.18.0`.

Met deze broncodebuild ben je niet afhankelijk van de beschikbaarheid in het register van het bijbehorende
Inspector-pakket. Als een afhankelijkheidscontrole of installatie mislukt, los dat
probleem dan op voordat je verdergaat, in plaats van een oudere Inspector te gebruiken.

## De officiële CLI bouwen

Voer dit uit vanuit de map Module 10 in PowerShell. Als je Windows-checkout
de maximale padlengte nadert, gebruik dan een korter checkout-pad:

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

Verwacht `2.18.0`. De broncoderevisie blijft vastgezet. De expliciete lokale
overschrijvingen van afhankelijkheden behouden de onveranderlijke officiële cross-spawn-
broncodepin 7.1.1 en de shell-quote-pin, en werken minimatch bij. De beperkt toegepaste
lock-update registreert de integriteit van de artefacten voordat `npm ci`; behoud het
resulterende lokale lockfile. Installaties schakelen lifecycle-scripts uit; de build is
een expliciete, gecontroleerde stap. Voer niet `npm audit fix` uit en versoepel de integriteitscontroles niet
om de installatie te laten slagen. Een mislukte of niet-beschikbare audit vereist controle; claim niet dat alles in orde is.
Gebruik een goedgekeurd npm-register als het officiële register niet
bereikbaar is.

## Test alle drie de labs via stdio

Stel `$python` in op de [validatieomgeving van de module](../README.md#install-and-test-the-complete-module).
Voer dit uit vanuit Module 10, niet vanuit deze `inspector` documentatiemap:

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

De moderne versie gebruikt `server/discover`, niet `initialize`. Verwacht dat het browser-
resultaat `MCP browser lesson`bevat en dat het weerresultaat
synthetisch weer voor Seattle aangeeft. Inspector normaliseert CLI-resultaten en kan de wire-envelop weglaten die het veld
`resultType: "complete"`bevat; de tests met de echte SDK controleren dat ruwe veld. Het
Git-/editervoorbeeld
geeft bewust tools weer zonder neveneffecten toe te staan. De
[geïsoleerde tests](../lab4/code/github_mcp_server/README.md#debug-and-test)
voeren daadwerkelijk een kloon uit van een tijdelijke fixture en leggen de editorstart vast.

## Streamable HTTP testen

Start telkens één server met de gedocumenteerde `http` opdracht. Ga in een andere
terminal terug naar Module 10 en stel `$inspector` en `$modern` opnieuw in, en
voer vervolgens uit:

```powershell
$inspector = (Resolve-Path .\.inspector\clients\cli\build\index.js).Path
$modern = @("--protocol-era", "modern", "--connect-timeout", "15000")
node $inspector http://127.0.0.1:3001/mcp --transport http `
    --method tools/list @modern
```

Herhaal dit voor de browser-, weer- en Git-/editorservers. Stop elke listener
voordat je de poort opnieuw gebruikt. Controleer de routeringsheaders en metadata in de
[HTTP-tests met de echte SDK](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/tests/test_protocol.py); een HTTP 200-respons op zichzelf
bewijst geen protocolconformiteit.

## Optionele webinterface en visuele foutopsporing

De build met alleen de CLI hierboven bevat de webinterface of launcher niet. Om die
met dezelfde geverifieerde broncode te bouwen, installeer je de subprojecten en voer je de upstream
buildscripts uit:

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

Open de volledige lokale URL die Inspector weergeeft, inclusief eventuele token. Houd de
token en proxy privé, maak verbinding met het loopback-
eindpunt, geef de mogelijkheden weer en roep de fixturetool aan. Schakel de
Inspector-authenticatie niet uit en stel de proxy niet openbaar beschikbaar.

De weboverschrijvingen staan los van de rootoverschrijvingen, omdat npm
die map als een afzonderlijk project behandelt. Als de optionele gebruikersinterface niet beschikbaar is,
gebruik dan de CLI-opdrachten hierboven. Stop de launcher en server wanneer je klaar bent.

## Problemen oplossen

- Als de broncoderevisie afwijkt, stop dan en controleer de tag en netwerkbron.
- Als een installatie of audit mislukt, controleer dan de gemelde afhankelijkheids- of register-
  fout; omzeil de controles niet.
- Als de client geen verbinding kan maken via HTTP, controleer dan of de server actief is op de
  weergegeven URL en of geen ander proces de poort gebruikt.

Ga terug naar [Lab 2](../lab2/README.md), [Lab 3](../lab3/README.md), of
[Lab 4](../lab4/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->