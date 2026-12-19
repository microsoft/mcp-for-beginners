# Undersøg workshopserverne

Denne lektion er målrettet [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

MCP Inspector er en valgfri klient til at vise og kalde en servers
funktioner. Brug den sammen med [Lab 2–4](../README.md#learning-path) efter
at have installeret modulets Python-miljø. Du skal bruge Inspector **2.18.0**,
Node.js **26.14.0 LTS**, Git og adgang til kildekodelageret og npm.
Hold Inspector adskilt fra Python-servernes runtime-afhængigheder.
Denne procedure bruger den officielle kildekode ved den uforanderlige revision
`20660ba5501e9a2637f46301782fdb4c595cad7e`, tagget `2.18.0`.

Dette kildekodebuild undgår at være afhængigt af, om den tilsvarende
Inspector-pakke er tilgængelig i registreringsdatabasen. Hvis en afhængighedsgennemgang eller installation mislykkes, skal du løse problemet
før du fortsætter i stedet for at erstatte den med en ældre Inspector-version.

## Byg den officielle CLI

Kør fra mappen Module 10 i PowerShell. Hvis din Windows-arbejdskopi
nærmer sig grænsen for maksimal stilengde, skal du i stedet bruge en kort sti til arbejdskopien:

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

Forvent `2.18.0`. Kilderevisionen forbliver fast. De eksplicitte lokale
afhængighedstilsidesættelser bevarer workshoppenes uforanderlige officielle kildekodebinding til cross-spawn
7.1.1 og bindingen til shell-quote og opdaterer minimatch. Den snævert afgrænsede
lock-opdatering registrerer integriteten af deres artefakter, før `npm ci`; behold den
resulterende lokale lockfil. Installationer undertrykker livscyklusscripts; buildet er
et eksplicit trin, der skal gennemgås. Kør ikke `npm audit fix` eller lemp integritetskontroller
for at få opsætningen til at lykkes. En mislykket eller utilgængelig audit kræver gennemgang, ikke en påstand om et fejlfrit
resultat. Brug et godkendt npm-register, hvis det officielle register ikke er
tilgængeligt.

## Afprøv alle tre labs via stdio

Indstil `$python` til [modulets valideringsmiljø](../README.md#install-and-test-the-complete-module).
Kør fra Module 10, ikke fra denne `inspector` dokumentationsmappe:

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

Den moderne tilgang bruger `server/discover`, ikke `initialize`. Forvent, at browserresultatet
indeholder `MCP browser lesson`, og at vejrresultatet angiver
syntetiske vejrdata for Seattle. Inspector normaliserer CLI-resultater og kan udelade wire-konvoluttens
`resultType: "complete"`; testene med det rigtige SDK verificerer dette rå felt. Git-
Git/editor-eksemplet
viser med vilje værktøjer uden at give dem tilladelse til at udføre bivirkninger. Dets
[isolerede tests](../lab4/code/github_mcp_server/README.md#debug-and-test)
afprøver faktisk kloning af en midlertidig fixture og registrerer opstarten af editoren.

## Afprøv Streamable HTTP

Start én server ad gangen med den dokumenterede `http` kommando. Åbn en anden
terminal, gå tilbage til Module 10, og indstil `$inspector` og `$modern` igen, og
kør:

```powershell
$inspector = (Resolve-Path .\.inspector\clients\cli\build\index.js).Path
$modern = @("--protocol-era", "modern", "--connect-timeout", "15000")
node $inspector http://127.0.0.1:3001/mcp --transport http `
    --method tools/list @modern
```

Gentag for browser-, vejr- og Git-/editorserverne. Stop hver lytter
før du genbruger dens port. Undersøg routing-headere og metadata i de
[rigtige SDK HTTP-tests](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/tests/test_protocol.py); et HTTP 200-svar i sig selv
fastslår ikke, at protokollen er overholdt.

## Valgfri webbrugerflade og visuel fejlfinding

CLI-buildet ovenfor omfatter ikke webbrugerfladen eller startprogrammet. Hvis du vil bygge dem
fra den samme verificerede kildekode, skal du installere deres underprojekter og køre de overordnede
buildscripts:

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

Åbn den fulde lokale URL, som Inspector viser, inklusive eventuelle tokens. Hold
tokenet og proxyen private, opret forbindelse til loopback-
endepunktet, vis funktionerne, og start fixture-værktøjet. Deaktiver ikke
Inspector-godkendelse, og eksponér ikke proxyen offentligt.

Tilsidesættelserne for webdelen er uafhængige af rodt projektets tilsidesættelser, fordi npm behandler
den mappe som et separat projekt. Hvis den valgfrie brugerflade ikke er tilgængelig,
skal du bruge CLI-kommandoerne ovenfor. Stop startprogrammet og serveren, når du er færdig.

## Fejlfinding

- Hvis kildekoderevisionen er en anden, skal du stoppe og kontrollere tagget og netværkskilden.
- Hvis en installation eller audit mislykkes, skal du gennemgå den rapporterede afhængigheds- eller register-
  fejl; omgå ikke kontrollerne.
- Hvis klienten ikke kan oprette forbindelse via HTTP, skal du kontrollere, at serveren kører på den viste
  URL, og at ingen anden proces bruger porten.

Vend tilbage til [Lab 2](../lab2/README.md), [Lab 3](../lab3/README.md)eller
[Lab 4](../lab4/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->