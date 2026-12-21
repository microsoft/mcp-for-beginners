# Inspektera workshopens servrar

Den här lektionen är avsedd för [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

MCP Inspector är en valfri klient för att lista och anropa en servers
funktioner. Använd den med [laborationerna 2–4](../README.md#learning-path) efter
att du har installerat modulens Python-miljö. Du behöver Inspector **2.18.0**,
Node.js **26.14.0 LTS**, Git och åtkomst till källkodsarkivet och npm.
Håll Inspector åtskilt från Python-servrarnas körningsberoenden.
Den här proceduren använder den officiella källkoden vid den oföränderliga revisionen
`20660ba5501e9a2637f46301782fdb4c595cad7e`, taggad `2.18.0`.

Den här källkodsbygget undviker beroende av att det matchande Inspector-paketet finns tillgängligt i registret. Om en beroendegranskning eller installation misslyckas, åtgärda problemet innan du fortsätter i stället för att använda en äldre version av Inspector.
Om en beroendegranskning eller installation misslyckas, åtgärda problemet innan du fortsätter i stället för att använda en äldre version av Inspector.
problemet innan du fortsätter i stället för att använda en äldre version av Inspector.

## Bygg den officiella CLI:n

Kör från katalogen Module 10 i PowerShell. Om din Windows-utcheckning
närmar sig gränsen för maximal sökvägslängd använder du i stället en kort sökväg för utcheckningen:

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

Räkna med `2.18.0`. Källkodsrevisionen förblir oförändrad. De uttryckliga lokala
beroendeöverskrivningarna behåller workshopens oföränderliga officiella källkodslåsning för cross-spawn
7.1.1 och låsningen för shell-quote, samt uppdaterar minimatch. Den snävt avgränsade
låsfiluppdateringen registrerar artefaktens integritet innan `npm ci`; behåll den
resulterande lokala låsfilen. Installationer hoppar över livscykelskript; bygget är
ett uttryckligt granskat steg. Kör inte `npm audit fix` eller lätta på integritetskontrollerna
för att få installationen att lyckas. En misslyckad eller otillgänglig granskning kräver en genomgång, inte ett påstående om att den har godkänts.
Använd ett godkänt npm-register om det officiella registret inte går
att nå.

## Testa alla tre laborationerna via stdio

Ange `$python` som [modulens valideringsmiljö](../README.md#install-and-test-the-complete-module).
Kör från Module 10, inte från den här `inspector` dokumentationskatalogen:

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

Den moderna eran använder `server/discover`, inte `initialize`. Räkna med att webbläsarens
resultat innehåller `MCP browser lesson`, och att väderresultatet identifierar
syntetiskt väder för Seattle. Inspector normaliserar CLI-resultat och kan utelämna trådhöljet
`resultType: "complete"`; testerna med det riktiga SDK:t verifierar det råa fältet. Git-
Git/redigerarexemplet
listar avsiktligt verktyg utan att ge dem rätt att utföra sidoeffekter. Dess
[isolerade tester](../lab4/code/github_mcp_server/README.md#debug-and-test)
testar faktisk kloning av en tillfällig testfixtur och fångar upp starten av redigeraren.

## Testa Streamable HTTP

Starta en server i taget med dess dokumenterade `http` kommando. Gå tillbaka till Module 10 i en annan
terminal och ange `$inspector` och `$modern` igen, och
kör sedan:

```powershell
$inspector = (Resolve-Path .\.inspector\clients\cli\build\index.js).Path
$modern = @("--protocol-era", "modern", "--connect-timeout", "15000")
node $inspector http://127.0.0.1:3001/mcp --transport http `
    --method tools/list @modern
```

Upprepa för webbläsar-, väder- och Git-redigerarservrarna./Stoppa varje lyssnare
innan du återanvänder dess port. Granska routningshuvuden och metadata i de
[HTTP-tester som använder det riktiga SDK:t](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/tests/test_protocol.py); ett HTTP 200-svar i sig
fastställer inte att protokollet följs.

## Valfritt webbgränssnitt och visuell felsökning

CLI-bygget ovan innehåller inte webbgränssnittet eller startprogrammet. Om du vill bygga dem
från samma verifierade källkod installerar du deras delprojekt och kör de uppströms
byggskripten:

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

Öppna den fullständiga lokala URL som Inspector skriver ut, inklusive eventuell token. Håll
token och proxy privata, anslut till loopback-
slutpunkten, lista funktionerna och anropa testfixturens verktyg. Inaktivera inte
Inspector-autentisering och exponera inte proxyn offentligt.

Webböverskrivningarna är oberoende av rotöverskrivningarna eftersom npm behandlar
den katalogen som ett separat projekt. Om det valfria användargränssnittet inte är tillgängligt
använder du CLI-kommandona ovan. Stoppa startprogrammet och servern när du är klar.

## Felsökning

- Om källkodsrevisionen skiljer sig, stoppa och kontrollera taggen och nätverkskällan.
- Om en installation eller granskning misslyckas granskar du det rapporterade beroende- eller registerfelet;
  kringgå inte kontrollerna.
- Om klienten inte kan ansluta via HTTP kontrollerar du att servern körs på den
  visade URL:en och att ingen annan process använder porten.

Gå tillbaka till [laboration 2](../lab2/README.md), [laboration 3](../lab3/README.md)eller
[laboration 4](../lab4/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->