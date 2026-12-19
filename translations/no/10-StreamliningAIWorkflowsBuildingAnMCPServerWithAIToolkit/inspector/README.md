# Undersøk verkstedserverne

Denne leksjonen retter seg mot [MCP-spesifikasjonen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

MCP Inspector er en valgfri klient for å vise og kalle serverens
funksjoner. Bruk den med [lab 2–4](../README.md#learning-path) etter
at du har installert modulens Python-miljø. Inspector krever **2.18.0**,
Node.js **26.14.0 LTS**, Git og tilgang til kildekodelageret og npm.
Hold Inspector atskilt fra Python-servernes kjøretidsavhengigheter.
Denne prosedyren bruker den offisielle kilden ved den uforanderlige revisjonen
`20660ba5501e9a2637f46301782fdb4c595cad7e`, merket `2.18.0`.

Dette kildebygget unngår å være avhengig av at den tilsvarende Inspector-pakken er tilgjengelig i registeret. Hvis en gjennomgang av avhengigheter eller en installasjon mislykkes, må du løse problemet
før du fortsetter, i stedet for å erstatte den med en eldre Inspector.
før du fortsetter, i stedet for å erstatte den med en eldre Inspector.

## Bygg den offisielle CLI-en

Kjør fra Module 10-katalogen i PowerShell. Hvis Windows-uttrekket ditt
nærmer seg grensen for maksimal banelengde, bør du bruke en kortere uttrekksbane i stedet:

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

Forvent `2.18.0`. Kilderevisjonen forblir fastlåst. De eksplisitte lokale
avhengighetsoverstyringene beholder verkstedets uforanderlige offisielle cross-spawn
7.1.1-kildepin og shell-quote-pinnen, og oppdaterer minimatch. Den snevert avgrensede
låsefiloppdateringen registrerer artefaktintegriteten før `npm ci`; behold den
resulterende lokale låsefilen. Installasjoner undertrykker livssyklusskript; byggingen er et eksplisitt gjennomgått trinn. Ikke kjør
som et eksplisitt gjennomgått trinn. Ikke kjør `npm audit fix` eller svekk integritetskontrollene
for å få oppsettet til å lykkes. En mislykket eller utilgjengelig kontroll krever gjennomgang, ikke en påstand om at resultatet er feilfritt. Bruk et godkjent npm-register hvis det offisielle registeret ikke er
tilgjengelig.
tilgjengelig.

## Test alle tre labbene via stdio

Angi `$python` til [valideringsmiljøet for modulen](../README.md#install-and-test-the-complete-module).
Kjør fra Module 10, ikke fra denne `inspector` dokumentasjonskatalogen:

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

Den moderne løsningen bruker `server/discover`, ikke `initialize`. Forvent at nettleserens
resultat inneholder `MCP browser lesson`, og at værresultatet identifiserer
syntetisk vær for Seattle. Inspector normaliserer CLI-resultater og kan utelate feltet i ledningens konvolutt; testene med den faktiske SDK-en verifiserer dette råfeltet. Eksemplet med
`resultType: "complete"`; testene med den faktiske SDK-en verifiserer dette råfeltet. Eksemplet med
Git/redigeringsverktøyet
viser med hensikt verktøy uten å gi tilgang til sideeffekter. De tilhørende
[isolerte testene](../lab4/code/github_mcp_server/README.md#debug-and-test)
tester faktisk kloning av en midlertidig fixture og fanger opp oppstarten av redigeringsverktøyet.

## Test Streamable HTTP

Start én server om gangen med den dokumenterte `http` kommandoen. I en annen
terminal går du tilbake til Module 10 og angir `$inspector` og `$modern` på nytt, og
kjør:

```powershell
$inspector = (Resolve-Path .\.inspector\clients\cli\build\index.js).Path
$modern = @("--protocol-era", "modern", "--connect-timeout", "15000")
node $inspector http://127.0.0.1:3001/mcp --transport http `
    --method tools/list @modern
```

Gjenta for nettleser-, vær- og Git/redigeringsserverne. Stopp hver lytter
før du bruker porten på nytt. Undersøk rutingsoverskrifter og metadata i
[HTTP-testene med den faktiske SDK-en](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/tests/test_protocol.py); et HTTP 200-svar alene
fastslår ikke at protokollen er fulgt.

## Valgfritt webgrensesnitt og visuell feilsøking

CLI-bygget ovenfor inkluderer ikke webgrensesnittet eller oppstarteren. Hvis du vil bygge disse
fra den samme verifiserte kilden, installerer du delprosjektene og kjører skriptene for
oppstrømsbyggingen:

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

Åpne hele den lokale URL-en som Inspector skriver ut, inkludert eventuelle tokener. Hold
tokenet og proxyen private, og koble til endepunktet på loopback-adressen
endepunktet, vis funksjonene og kall fixture-verktøyet. Ikke deaktiver
Inspector-autentisering eller eksponer proxyen offentlig.

Overstyringene for webgrensesnittet er uavhengige av overstyringene på rotnivå, fordi npm behandler
den katalogen som et eget prosjekt. Hvis det valgfrie brukergrensesnittet ikke er tilgjengelig,
bruker du CLI-kommandoene ovenfor. Stopp oppstarteren og serveren når du er ferdig.

## Feilsøking

- Hvis kilderevisjonen er forskjellig, må du stoppe og kontrollere merket og nettverkskilden.
- Hvis en installasjon eller kontroll mislykkes, må du undersøke den rapporterte avhengighets- eller register
  feilen; ikke omgå kontrollene.
- Hvis klienten ikke kan koble til via HTTP, må du kontrollere at serveren kjører på
  den viste URL-en, og at ingen annen prosess bruker porten.

Gå tilbake til [lab 2](../lab2/README.md), [lab 3](../lab3/README.md), eller
[lab 4](../lab4/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->