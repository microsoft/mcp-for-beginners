# Siyasatin ang mga server ng workshop

Tinatarget ng araling ito ang [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ang MCP Inspector ay isang opsyonal na client para maglista at tumawag sa mga
kakayahan ng server. Gamitin ito kasama ng [Labs 2–4](../README.md#learning-path) pagkatapos
i-install ang Python environment ng module. Kailangan mo ang Inspector **2.18.0**,
Node.js **26.14.0 LTS**, Git, at access sa source repository at npm.
Panatilihing hiwalay ang Inspector sa mga runtime dependency ng mga Python server.
Ginagamit ng pamamaraang ito ang opisyal na source sa immutable na rebisyon
`20660ba5501e9a2637f46301782fdb4c595cad7e`, na naka-tag `2.18.0`.

Iniiwasan ng source build na ito ang pagdepende sa availability sa registry ng katugmang
Inspector package. Kung mabigo ang pagsusuri o pag-install ng dependency, lutasin ang
problemang iyon bago magpatuloy sa halip na gumamit ng mas lumang Inspector.

## Buuin ang opisyal na CLI

Patakbuhin mula sa direktoryo ng Module 10 sa PowerShell. Kung ang Windows checkout mo
ay malapit na sa maximum-path limit, gumamit na lang ng maikling checkout path:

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

Asahan ang `2.18.0`. Nananatiling nakapirmi ang source revision. Pinananatili ng tahasang local
dependency override ang immutable na opisyal na cross-spawn
7.1.1 source pin at shell-quote pin ng workshop, at ina-update ang minimatch. Ang makitid na saklaw na
lock update ay nagtatala ng artifact integrity ng mga ito bago `npm ci`; panatilihin ang
nabuo nitong local lockfile. Pinipigilan ng mga install ang lifecycle script; isang
tahasang hakbang na sinuri ang build. Huwag patakbuhin ang `npm audit fix` o luwagan ang mga pagsusuri sa integrity
para magtagumpay ang setup. Nangangailangan ng pagsusuri ang nabigo o hindi available na audit; huwag magpahayag na malinis ang
resulta. Gumamit ng aprubadong npm registry kung hindi
maaabot ang opisyal na registry.

## Subukan ang lahat ng tatlong lab gamit ang stdio

Itakda ang `$python` sa [kapaligiran ng pagpapatunay ng module](../README.md#install-and-test-the-complete-module).
Patakbuhin mula sa Module 10, hindi mula sa direktoryo ng `inspector` dokumentasyong ito:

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

Gumagamit ang modernong bersyon ng `server/discover`, hindi ng `initialize`. Asahang kasama sa resulta ng browser ang
resulta `MCP browser lesson`, at matukoy sa resulta ng weather ang
sintetikong lagay ng panahon para sa Seattle. Pina-normalize ng Inspector ang mga resulta ng CLI at maaaring alisin ang
`resultType: "complete"`wire envelope; bineberipika ng mga real-SDK test ang raw field na iyon. Ang
Git/halimbawa ng editor
ay sadyang naglilista ng mga tool nang hindi nagbibigay ng pahintulot sa mga side effect. Sinusubok ng mga
[nakahiwalay na test](../lab4/code/github_mcp_server/README.md#debug-and-test)
ang aktuwal na pag-clone ng pansamantalang fixture at kinukuha ang paglulunsad ng editor.

## Subukan ang Streamable HTTP

Magsimula ng tig-iisang server gamit ang nakadokumentong `http` command nito. Sa isa pang
terminal, bumalik sa Module 10 at itakda ang `$inspector` at `$modern` muli, pagkatapos ay
patakbuhin:

```powershell
$inspector = (Resolve-Path .\.inspector\clients\cli\build\index.js).Path
$modern = @("--protocol-era", "modern", "--connect-timeout", "15000")
node $inspector http://127.0.0.1:3001/mcp --transport http `
    --method tools/list @modern
```

Ulitin para sa mga server ng browser, weather, at Git/editor. Ihinto ang bawat listener
bago muling gamitin ang port nito. Siyasatin ang mga routing header at metadata sa
[mga real-SDK HTTP test](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/tests/test_protocol.py); hindi sapat na patunay ng pagsunod sa protocol ang HTTP 200 response lamang
.

## Opsyonal na web UI at visual debugging

Hindi kasama sa build na CLI lang sa itaas ang web UI o launcher. Para buuin ang mga iyon
mula sa parehong beripikadong source, i-install ang mga subproject ng mga ito at patakbuhin ang upstream
build script:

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

Buksan ang buong lokal na URL na ipinakita ng Inspector, kasama ang anumang token. Panatilihing
pribado ang token at proxy, at kumonekta sa loopback
endpoint, ilista ang mga kakayahan, at tawagin ang fixture tool. Huwag i-disable ang
authentication ng Inspector o ilantad sa publiko ang proxy.

Hiwalay ang mga web override sa mga root override dahil itinuturing ng npm na
hiwalay na proyekto ang direktoryong iyon. Kung hindi available ang opsyonal na UI,
gamitin ang mga CLI command sa itaas. Ihinto ang launcher at server kapag tapos na.

## Pag-troubleshoot

- Kung naiiba ang source revision, huminto at tingnan ang tag at network source.
- Kung mabigo ang pag-install o audit, suriin ang iniulat na dependency o error sa
  registry; huwag lampasan ang mga pagsusuri.
- Kung hindi makakonekta ang client sa HTTP, tiyaking tumatakbo ang server sa
  ipinakitang URL at walang ibang prosesong gumagamit sa port.

Bumalik sa [Lab 2](../lab2/README.md), [Lab 3](../lab3/README.md), o
[Lab 4](../lab4/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->