# Apžiūrėkite dirbtuvių serverius

Ši pamoka skirta [MCP specifikacijai 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

MCP Inspector yra pasirenkamas klientas, skirtas serverio
galimybėms išvardyti ir iškviesti. Naudokite jį su [2–4 laboratorijomis](../README.md#learning-path) įdiegę
modulio Python aplinką. Jums reikia Inspector **2.18.0**,
Node.js **26.14.0 LTS**, Git ir prieigos prie šaltinio kodo saugyklos bei npm.
Inspector laikykite atskirai nuo Python serverių vykdymo priklausomybių.
Šioje procedūroje naudojamas oficialus šaltinis, nurodytas nekintama revizija
`20660ba5501e9a2637f46301782fdb4c595cad7e`, pažymėta `2.18.0`.

Ši šaltinio kodo versija leidžia išvengti priklausomybės nuo atitinkamo Inspector paketo prieinamumo registre. Jei priklausomybių peržiūra arba diegimas nepavyksta, prieš tęsdami išspręskite šią
problemą, o ne pakeiskite Inspector senesne versija.
problemą, o ne pakeiskite Inspector senesne versija.

## Sukurkite oficialų CLI

PowerShell lange vykdykite iš Module 10 katalogo. Jei jūsų Windows saugyklos kelias
artėja prie didžiausio leidžiamo ilgio, naudokite trumpesnį saugyklos kelią:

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

Tikėkitės `2.18.0`. Šaltinio revizija lieka nekintama. Aiškiai nurodyti vietiniai
priklausomybių perrašymai išsaugo nekintamą oficialų dirbtuvių cross-spawn
7.1.1 šaltinio prisegimą ir shell-quote prisegimą bei atnaujina minimatch. Siaurai apribotas
užrakto failo atnaujinimas įrašo jų artefaktų vientisumą prieš `npm ci`; išsaugokite
gautą vietinį užrakto failą. Diegiant gyvavimo ciklo scenarijai nevykdomi; kūrimas yra
aiškiai peržiūrimas žingsnis. Nepaleiskite `npm audit fix` ir neatlaisvinkite vientisumo patikrų
kad diegimas pavyktų. Nepavykęs arba neprieinamas auditas reikalauja peržiūros, o ne teiginio, kad viskas tvarkoje.
Jei oficialus registras nepasiekiamas, naudokite patvirtintą npm registrą.
Jei oficialus registras nepasiekiamas, naudokite patvirtintą npm registrą.

## Išbandykite visas tris laboratorines užduotis naudodami stdio

Nustatykite `$python` į [modulio validavimo aplinką](../README.md#install-and-test-the-complete-module).
Vykdykite iš Module 10, o ne iš šio `inspector` dokumentacijos katalogo:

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

Šiuolaikinė versija naudoja `server/discover`, o ne `initialize`. Tikėkitės, kad naršyklės
rezultate bus `MCP browser lesson`, o orų rezultatas nurodys
sintetinius orus Sietle. Inspector normalizuoja CLI rezultatus ir gali praleisti perdavimo apvalkalą
`resultType: "complete"`; tikrojo SDK testai patikrina šį neapdorotą lauką. Pavyzdys
Git/redaktoriaus
sąmoningai pateikia įrankius jų nesuteikdamas šalutinio poveikio galimybių. Jo
[izoliuoti testai](../lab4/code/github_mcp_server/README.md#debug-and-test)
išbando tikrą laikino bandomojo pavyzdžio klonavimą ir fiksuoja redaktoriaus paleidimą.

## Išbandykite Streamable HTTP

Paleiskite po vieną serverį, naudodami jo dokumentuotą `http` komandą. Kitame
terminale grįžkite į Module 10 ir nustatykite `$inspector` bei `$modern` dar kartą, tada
paleiskite:

```powershell
$inspector = (Resolve-Path .\.inspector\clients\cli\build\index.js).Path
$modern = @("--protocol-era", "modern", "--connect-timeout", "15000")
node $inspector http://127.0.0.1:3001/mcp --transport http `
    --method tools/list @modern
```

Pakartokite su naršyklės, orų ir Git/redaktoriaus serveriais. Prieš vėl naudodami jų prievadą, sustabdykite kiekvieną klausytoją
apžiūrėkite maršrutizavimo antraštes ir metaduomenis
[tikrojo SDK HTTP testuose](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/tests/test_protocol.py); vien HTTP 200 atsakas savaime
neįrodo atitikties protokolui.

## Pasirenkama žiniatinklio sąsaja ir vizualinis derinimas

Pirmiau aprašytoje tik CLI skirtoje versijoje nėra žiniatinklio sąsajos ar paleidimo priemonės. Norėdami jas sukurti
iš to paties patikrinto šaltinio, įdiekite jų subprojektus ir paleiskite pirminio projekto
kūrimo scenarijus:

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

Atidarykite visą Inspector išspausdintą vietinį URL, įskaitant bet kokį prieigos raktą. Saugokite
prieigos raktą ir tarpinį serverį privačiai, prisijunkite prie loopback
galinio taško, išvardykite galimybes ir iškvieskite bandomąjį įrankį. Neišjunkite
Inspector autentifikavimo ir neatskleiskite tarpinio serverio viešai.

Žiniatinklio perrašymai nepriklauso nuo šakninio katalogo perrašymų, nes npm šį
katalogą laiko atskiru projektu. Jei pasirenkama sąsaja nepasiekiama,
naudokite pirmiau pateiktas CLI komandas. Baigę sustabdykite paleidimo priemonę ir serverį.

## Trikčių šalinimas

- Jei šaltinio revizija skiriasi, sustokite ir patikrinkite žymą bei tinklo šaltinį.
- Jei diegimas arba auditas nepavyksta, peržiūrėkite nurodytą priklausomybės arba registro
  klaidą; neapeikite patikrų.
- Jei klientui nepavyksta prisijungti per HTTP, patikrinkite, ar serveris veikia nurodytu
  URL ir ar prievado nenaudoja kitas procesas.

Grįžkite į [2 laboratoriją](../lab2/README.md), [3 laboratoriją](../lab3/README.md)arba
[4 laboratoriją](../lab4/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->