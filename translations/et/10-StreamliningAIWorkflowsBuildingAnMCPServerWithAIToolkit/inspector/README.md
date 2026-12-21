# Tööktoa serverite kontrollimine

See õppetund on mõeldud [MCP spetsifikatsioonile 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

MCP Inspector on valikuline klient serveri
võimaluste loetlemiseks ja kasutamiseks. Kasutage seda koos [laboritega 2–4](../README.md#learning-path) pärast
mooduli Pythoni keskkonna installimist. Vajate Inspectorit **2.18.0**,
Node.js-i **26.14.0 LTS-i**, Giti ja juurdepääsu lähtekoodihoidlale ning npm-ile.
Hoidke Inspector Pythoni serverite käitusaegsetest sõltuvustest eraldi.
Selles juhendis kasutatakse ametlikku lähtekoodi muutumatul redaktsioonil
`20660ba5501e9a2637f46301782fdb4c595cad7e`, mille silt on `2.18.0`.

See lähtekoodist ehitamine väldib sõltuvust vastava Inspectori paketi
registris saadaval olemisest. Kui sõltuvuste ülevaatus või installimine nurjub, lahendage see
probleem enne jätkamist, selle asemel et kasutada vanemat Inspectori versiooni.

## Ametliku CLI ehitamine

Käivitage PowerShellis mooduli 10 kataloogist. Kui teie Windowsi töökoopia
läheneb maksimaalsele teepikkusele, kasutage selle asemel lühikest töökoopia teed:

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

Eeldatav tulemus on `2.18.0`. Lähtekoodi redaktsioon jääb samaks. Selgesõnalised kohalikud
sõltuvuste ülekirjutused säilitavad töötoa muutumatu ametliku cross-spawn-i
7.1.1 lähtekoodipiirangu ja shell-quote'i piirangu ning uuendavad minimatchi. Piiratud ulatusega
lukufaili uuendus talletab nende artefaktide tervikluse enne `npm ci`; säilitage
saadud kohalik lukufail. Installimisel jäetakse elutsükli skriptid käivitamata; ehitamine on
selgesõnaline ja üle vaadatud samm. Ärge käivitage `npm audit fix` ega leevendage tervikluskontrolle
seadistamise õnnestumiseks. Nurjunud või kättesaamatu audit vajab ülevaatust, mitte väidet, et tulemus on korras.
Kui ametlik register pole
kättesaadav, kasutage heakskiidetud npm-i registrit.

## Kontrollige kõiki kolme laborit stdio kaudu

Määrake `$python` väärtuseks [mooduli valideerimiskeskkond](../README.md#install-and-test-the-complete-module).
Käivitage mooduli 10 kataloogist, mitte sellest `inspector` dokumentatsiooni kataloogist:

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

Uuem ajastu kasutab `server/discover`, mitte `initialize`. Brauseri
tulemus peaks sisaldama `MCP browser lesson`ning ilma tulemus kirjeldama
Seattle'i sünteetilist ilma. Inspector normaliseerib CLI tulemused ja võib juhtümbrise välja jätta:
`resultType: "complete"`; päris SDK testid kontrollivad seda toorvälja. Näide
Giti/redaktorist
loetleb tahtlikult tööriistu kõrvalmõjusid lubamata. Selle
[isoleeritud testid](../lab4/code/github_mcp_server/README.md#debug-and-test)
kontrollivad ajutise näidise tegelikku kloonimist ja salvestavad redaktori käivitamise.

## Streamable HTTP kontrollimine

Käivitage korraga üks server, kasutades selle dokumenteeritud `http` käsku. Teises
terminalis minge tagasi mooduli 10 kataloogi ja määrake `$inspector` ning `$modern` uuesti, seejärel
käivitage:

```powershell
$inspector = (Resolve-Path .\.inspector\clients\cli\build\index.js).Path
$modern = @("--protocol-era", "modern", "--connect-timeout", "15000")
node $inspector http://127.0.0.1:3001/mcp --transport http `
    --method tools/list @modern
```

Korrake seda brauseri-, ilma- ja Giti/redaktori serveritega. Peatage iga kuulaja
enne selle pordi uuesti kasutamist. Kontrollige marsruutimise päiseid ja metaandmeid
[päris SDK HTTP-testides](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/tests/test_protocol.py); HTTP 200 vastus üksi
ei tõenda protokollile vastavust.

## Valikuline veebiliides ja visuaalne silumine

Eespool kirjeldatud ainult CLI-ga ehitus ei sisalda veebiliidest ega käivitajat. Nende ehitamiseks
samast kontrollitud lähtekoodist installige alamprojektide sõltuvused ja käivitage ülesvoolu
ehitusskriptid:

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

Avage Inspectori kuvatud täielik kohalik URL koos võimaliku tokeniga. Hoidke
token ja proksi privaatsena, ühenduge loopback-
lõpp-punktiga, loetlege võimalused ja käivitage näidistööriist. Ärge keelake
Inspectori autentimist ega tehke proksit avalikult kättesaadavaks.

Veebi ülekirjutused ei sõltu juurkataloogi ülekirjutustest, sest npm käsitleb
seda kataloogi eraldi projektina. Kui valikuline kasutajaliides pole saadaval,
kasutage eespool toodud CLI-käske. Kui olete lõpetanud, peatage käivitaja ja server.

## Tõrkeotsing

- Kui lähtekoodi redaktsioon erineb, peatuge ning kontrollige silti ja võrguallikat.
- Kui installimine või audit nurjub, vaadake üle teatatud sõltuvuse või registri
  tõrge; ärge kontrollidest mööda minge.
- Kui klient ei saa HTTP kaudu ühendust, kontrollige, kas server töötab näidatud
  URL-il ja kas mõni teine protsess ei kasuta sama porti.

Naaske [labori 2](../lab2/README.md), [labori 3](../lab3/README.md)või
[labori 4 juurde](../lab4/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->